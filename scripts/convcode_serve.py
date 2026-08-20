"""OpenAI-compatible thin server for ConvCodeWorld (local quantized weights).

Serves a locally-loaded GPTQ model behind the two endpoints the pipeline
needs, so it can stand in for a vLLM OpenAI server:

  * ``POST /v1/chat/completions``   — used by ``bigcodebench``'s
    ``OpenAIChatDecoder`` (Turn-0 generation) and by ``dspy.HFClientVLLM``
    (model_type="chat", the default) during CF/EF refinement.
  * ``POST /v1/completions``        — used if a client selects the raw
    ``text`` mode.
  * ``GET  /v1/models``             — some OpenAI clients probe this first.

Run from the Phase A GPTQModel environment, e.g.::

    .venv-gptqmodel/bin/python scripts/convcode_serve.py \
        --model 论文复现/Quantize_with_Confidence_Code_Generation/models/Qwen2.5-Coder-7B-Instruct-GPTQ-Int4 \
        --port 7777
"""

from __future__ import annotations

import argparse
import ast
import copy
import json
import os
from pathlib import Path
import re
import threading
import time
import uuid

import torch
from fastapi import FastAPI, Request
from transformers import AutoTokenizer, StoppingCriteria, StoppingCriteriaList

_GLOBAL = {
    "model": None,
    "tokenizer": None,
    "model_name": None,
    "generation_kwargs": {},
}
_LOCK = threading.Lock()


# --------------------------------------------------------------------------- #
# Model loading
# --------------------------------------------------------------------------- #
def load_model(
    model_path: str,
    fp16: bool = False,
    awq: bool = False,
    bnb: bool = False,
    hqq_bits: int | None = None,
    quanto_bits: int | None = None,
    kv_backend: str | None = None,
    kv_bits: int | None = None,
    cpu_offload_head: bool = False,
    served_model_name: str | None = None,
) -> None:
    config_path = Path(model_path) / "config.json"
    if not config_path.is_file():
        raise FileNotFoundError(f"missing model config: {config_path}")
    config = json.loads(config_path.read_text(encoding="utf-8"))
    quant_method = (config.get("quantization_config") or {}).get("quant_method")

    runtime_quant = bnb or hqq_bits is not None or quanto_bits is not None
    expected_method = None if (fp16 or runtime_quant) else ("awq" if awq else "gptq")
    if quant_method != expected_method:
        if fp16:
            mode = "FP16"
        elif bnb:
            mode = "BNB"
        elif hqq_bits is not None:
            mode = f"HQQ{hqq_bits}"
        elif quanto_bits is not None:
            mode = f"QUANTO{quanto_bits}"
        else:
            mode = expected_method.upper()
        raise ValueError(
            f"refusing to load {model_path!r} in {mode} mode: "
            f"config.json quant_method={quant_method!r}"
        )
    if cpu_offload_head and (fp16 or awq or runtime_quant):
        raise ValueError("--cpu-offload-head is only supported for GPTQ mode")

    tokenizer = AutoTokenizer.from_pretrained(model_path, trust_remote_code=True)
    if tokenizer.pad_token_id is None:
        tokenizer.pad_token_id = tokenizer.eos_token_id

    if fp16:
        # Plain (unquantized) fp16 weights. On a 24 GB card there is plenty of
        # headroom for the ~15 GB weights plus a growing multi-turn KV cache, so
        # no CPU offload is needed (unlike the 8 GB GPTQ path below).
        from transformers import AutoModelForCausalLM

        print(f"[serve] loading FP16 model from {model_path!r} ...", flush=True)
        model = AutoModelForCausalLM.from_pretrained(
            model_path,
            torch_dtype=torch.float16,
            device_map="cuda:0",
            trust_remote_code=True,
        )
        model.eval()
    elif awq:
        # AutoAWQ registers the AWQ implementation used internally by
        # Transformers. Keep it in a dedicated environment because AutoAWQ
        # pins a different Transformers release than GPTQModel.
        from awq import AutoAWQForCausalLM  # noqa: F401
        from transformers import AutoModelForCausalLM

        print(f"[serve] loading AWQ model from {model_path!r} ...", flush=True)
        model = AutoModelForCausalLM.from_pretrained(
            model_path,
            # The official checkpoint stores AWQ scales and unquantized
            # modules in FP16. Being explicit also avoids backend-dependent
            # dtype inference across Transformers releases.
            torch_dtype=torch.float16,
            device_map="cuda:0",
            trust_remote_code=True,
        )
        model.eval()
    elif bnb:
        from transformers import AutoModelForCausalLM, BitsAndBytesConfig

        quantization_config = BitsAndBytesConfig(
            load_in_4bit=True,
            bnb_4bit_quant_type="nf4",
            bnb_4bit_use_double_quant=True,
            bnb_4bit_compute_dtype=torch.float16,
        )
        print(
            f"[serve] loading BNB NF4 + double-quant model from {model_path!r} ...",
            flush=True,
        )
        model = AutoModelForCausalLM.from_pretrained(
            model_path,
            quantization_config=quantization_config,
            dtype=torch.float16,
            device_map="cuda:0",
            trust_remote_code=True,
        )
        model.eval()
    elif hqq_bits is not None:
        from transformers import AutoModelForCausalLM, HqqConfig

        quantization_config = HqqConfig(nbits=hqq_bits, group_size=64)
        print(
            f"[serve] quantizing {model_path!r} on load with HQQ {hqq_bits}-bit "
            "(group_size=64) ...",
            flush=True,
        )
        model = AutoModelForCausalLM.from_pretrained(
            model_path,
            quantization_config=quantization_config,
            # Match the APR replication package: HQQ uses its default FP32
            # compute path. Forcing only the surrounding model to FP16 creates
            # a Half/Float matmul mismatch in hqq 0.2.8.post1.
            device_map="cuda:0",
            trust_remote_code=True,
        )
        model.eval()
    elif quanto_bits is not None:
        from transformers import AutoModelForCausalLM, QuantoConfig

        quantization_config = QuantoConfig(weights=f"int{quanto_bits}")
        print(
            f"[serve] quantizing {model_path!r} on load with Quanto int{quanto_bits} ...",
            flush=True,
        )
        model = AutoModelForCausalLM.from_pretrained(
            model_path,
            quantization_config=quantization_config,
            dtype=torch.float16,
            device_map="cuda:0",
            trust_remote_code=True,
        )
        model.eval()
    else:
        from gptqmodel import GPTQModel
        from gptqmodel.utils.backend import BACKEND

        print(f"[serve] loading GPTQ model from {model_path!r} ...", flush=True)
        loaded = GPTQModel.load(
            model_path,
            device="cuda:0",
            backend=BACKEND.TRITON,
            trust_remote_code=True,
        )
        model = loaded.model
        model.eval()

        if cpu_offload_head:
            # Optional compatibility mode for the local 8 GB GPU. On the 24 GB
            # experiment server, leave all modules on CUDA so FP16/GPTQ timing is
            # not confounded by unnecessary PCIe transfers.
            from accelerate import cpu_offload_with_hook

            model.lm_head, _ = cpu_offload_with_hook(
                model.lm_head, execution_device="cuda:0"
            )
            print("[serve] offloaded lm_head to CPU (frees ~1.1 GB VRAM).", flush=True)
            in_emb = model.get_input_embeddings()
            if in_emb is not None and in_emb is not model.lm_head:
                cpu_offload_with_hook(in_emb, execution_device="cuda:0")
                print(
                    "[serve] offloaded embed_tokens to CPU (frees ~1.1 GB VRAM).",
                    flush=True,
                )

    _GLOBAL["model"] = model
    _GLOBAL["tokenizer"] = tokenizer
    _GLOBAL["model_name"] = (
        served_model_name or model_path.rstrip("/").split("/")[-1]
    )
    if kv_backend:
        _GLOBAL["generation_kwargs"] = {
            "cache_implementation": "quantized",
            "cache_config": {
                "backend": kv_backend,
                "nbits": kv_bits,
                "axis_key": 0,
                "axis_value": 0,
                "q_group_size": 64,
                "residual_length": 128,
            },
        }
    else:
        _GLOBAL["generation_kwargs"] = {}
    print(f"[serve] model '{_GLOBAL['model_name']}' loaded.", flush=True)


# --------------------------------------------------------------------------- #
# Stop-on-strings criterion (dspy passes stop=["\n\n---\n\n"])
# --------------------------------------------------------------------------- #
class StopOnStrings(StoppingCriteria):
    def __init__(self, tokenizer, stop_strings, input_len: int):
        self.tokenizer = tokenizer
        self.stop_strings = [s for s in stop_strings if s]
        self.input_len = input_len

    def __call__(self, input_ids, scores, **kwargs) -> bool:
        if not self.stop_strings:
            return False
        # decode only the tail; stop strings are short
        tail = input_ids[0, max(self.input_len, input_ids.shape[1] - 50) :]
        text = self.tokenizer.decode(tail, skip_special_tokens=True)
        return any(text.endswith(s) for s in self.stop_strings)


# --------------------------------------------------------------------------- #
# Generation
# --------------------------------------------------------------------------- #
def _generate(prompt: str, max_tokens: int, temperature: float, top_p: float,
              n: int, stop, repetition_penalty: float) -> tuple[list[str], int, int]:
    tokenizer = _GLOBAL["tokenizer"]
    model = _GLOBAL["model"]

    inputs = tokenizer(prompt, return_tensors="pt").to("cuda:0")
    input_len = int(inputs["input_ids"].shape[1])

    do_sample = temperature > 0.0
    if not do_sample:
        n = 1  # greedy decoding yields a single sequence

    gen_kwargs = dict(
        max_new_tokens=max_tokens,
        do_sample=do_sample,
        top_p=top_p if do_sample else 1.0,
        repetition_penalty=repetition_penalty,
        pad_token_id=tokenizer.pad_token_id,
        eos_token_id=tokenizer.eos_token_id,
        num_return_sequences=n,
    )
    # GenerationConfig consumes/mutates nested cache_config fields (including
    # ``backend``). Reusing the same dict would make later requests silently
    # fall back to the default Quanto cache even when HQQ was requested.
    gen_kwargs.update(copy.deepcopy(_GLOBAL["generation_kwargs"]))
    if do_sample:
        gen_kwargs["temperature"] = temperature

    stopping = None
    if stop:
        stop_list = stop if isinstance(stop, (list, tuple)) else [stop]
        stopping = StoppingCriteriaList(
            [StopOnStrings(tokenizer, stop_list, input_len)]
        )
        gen_kwargs["stopping_criteria"] = stopping

    with torch.no_grad():
        outputs = model.generate(**inputs, **gen_kwargs)

    texts = []
    completion_tokens = 0
    for i in range(outputs.shape[0]):
        new_ids = outputs[i][input_len:]
        completion_tokens += int(new_ids.shape[0])
        texts.append(tokenizer.decode(new_ids, skip_special_tokens=True))
    return texts, input_len, completion_tokens


def _parse_stop(stop):
    """Accept either a string or a list of strings (both arrive via JSON)."""
    if stop is None:
        return None
    if isinstance(stop, list):
        return [str(s) for s in stop if s]
    return [str(stop)]


# --------------------------------------------------------------------------- #
# OpenAI tool-calling (function calling) support for Qwen2.5
# --------------------------------------------------------------------------- #
# Qwen2.5's chat template, when given ``tools``, injects a ``<tools>`` block and
# instructs the model to answer with ``<tool_call>{"name": ..., "arguments": ...}
# </tool_call>``. In practice Qwen2.5-Coder often emits its native format instead:
# ``<function name="..." arguments='{...}'/>`` (sometimes fenced in ```xml). We
# parse all of these back into the OpenAI ``tool_calls`` wire format that
# debug-gym's OpenAILLM parses (openai.py: `message.tool_calls[0].function.{name,arguments}`).
TOOL_CALL_RE = re.compile(r"<tool_call>\s*(.*?)\s*</tool_call>", re.DOTALL)
FUNCTION_CALL_RE = re.compile(
    r"<function\s+name\s*=\s*[\"']([^\"']+)[\"']\s+arguments\s*=\s*[\"'](.*)[\"']\s*/?>",
    re.DOTALL,
)
_FENCE_RE = re.compile(r"```[a-zA-Z]*\s*")
# Qwen2.5-Coder also emits XML-style tool calls that are NOT JSON:
#   <function-call><name>bash</name><arguments><command>ls</command>...</arguments></function-call>
#   <edit><arguments><path>...</path>...</arguments></edit>
XML_FUNCTION_CALL_RE = re.compile(
    r"<function-call>\s*<name>\s*([^<]+)\s*</name>\s*<arguments>\s*(.*?)\s*</arguments>\s*</function-call>",
    re.DOTALL,
)
XML_TOOL_RE = re.compile(
    r"<\s*([A-Za-z_][\w.-]*)\s*>\s*<arguments>\s*(.*?)\s*</arguments>",
    re.DOTALL,
)
_KV_RE = re.compile(r"<\s*(\w+)\s*>(.*?)</\s*\1\s*>", re.DOTALL)
# <tools>{...}</tools> — the model sometimes echoes the <tools> wrapper around a
# {"name": ..., "arguments": {...}} object (with Python triple-quoted strings).
TOOLS_RE = re.compile(r"<tools>\s*(.*?)\s*</tools>", re.DOTALL)
# <function name="view">...<arguments><path>..</path>...</arguments></function>
# (possibly wrapped in a <tool>...</tool> element) — the element-bodied form of
# Qwen2.5-Coder's native format, which uses nested XML tags instead of the
# arguments='{...}' attribute.
XML_FUNCTION_ELEM_RE = re.compile(
    r"<function\s+name\s*=\s*[\"']([^\"']+)[\"']\s*>\s*<arguments>\s*(.*?)\s*</arguments>\s*</function>",
    re.DOTALL,
)
# {"name": "edit", "arguments": {...}} embedded inside prose / a ```json fence.
# Only the "name"/"arguments" prefix is located here; the full object is
# recovered by brace matching in _extract_json_object.
JSON_TOOL_CALL_RE = re.compile(
    r"\{\s*\"name\"\s*:\s*\"([A-Za-z_][\w.-]*)\"\s*,\s*\"arguments\"\s*:",
    re.DOTALL,
)


def _normalize_tool_call_messages(messages):
    """Rewrite assistant ``tool_calls`` so Qwen's template renders them correctly.

    The Qwen template emits ``tool_call.arguments | tojson``, which expects a
    dict. The OpenAI protocol (and debug-gym's ``convert_response_to_message``)
    sends ``function.arguments`` as a JSON *string*, so we convert it back to a
    dict here — otherwise multi-turn history would be double-encoded.
    """
    out = []
    for msg in messages:
        msg = dict(msg)
        tool_calls = msg.get("tool_calls")
        if msg.get("role") == "assistant" and tool_calls:
            fixed = []
            for tc in tool_calls:
                tc = dict(tc)
                fn = dict(tc.get("function") or {})
                args = fn.get("arguments")
                if isinstance(args, str) and args.strip():
                    try:
                        fn["arguments"] = json.loads(args)
                    except (json.JSONDecodeError, TypeError):
                        pass  # keep the raw string if it isn't valid JSON
                tc["function"] = fn
                fixed.append(tc)
            msg["tool_calls"] = fixed
        out.append(msg)
    return out


def _coerce_arguments(raw) -> dict:
    """Normalize a raw ``arguments`` value (dict, JSON str, or single-quoted
    dict str) into a dict."""
    if isinstance(raw, dict):
        return raw
    if isinstance(raw, str):
        s = raw.strip()
        for loader in (json.loads, ast.literal_eval):
            try:
                parsed = loader(s)
            except Exception:
                continue
            if isinstance(parsed, dict):
                return parsed
    return {}


def _tool_call_from_obj(obj):
    if not isinstance(obj, dict) or "name" not in obj:
        return None
    return {
        "name": str(obj["name"]),
        "arguments": _coerce_arguments(obj.get("arguments")),
    }


def _tool_call_from_json_str(raw):
    try:
        obj = json.loads(raw)
    except (json.JSONDecodeError, TypeError):
        return None
    return _tool_call_from_obj(obj)


def _extract_json_object(text, start):
    """Return the substring from ``text[start]`` (an opening ``{``) through its
    matching closing brace, honouring nested braces and quoted strings."""
    depth = 0
    in_str = False
    esc = False
    i = start
    while i < len(text):
        c = text[i]
        if in_str:
            if esc:
                esc = False
            elif c == "\\":
                esc = True
            elif c == '"':
                in_str = False
        else:
            if c == '"':
                in_str = True
            elif c == "{":
                depth += 1
            elif c == "}":
                depth -= 1
                if depth == 0:
                    return text[start : i + 1]
        i += 1
    return None


def _parse_xml_args_block(block):
    """Parse ``<k>v</k><k2>v2</k2>...`` into a dict, coercing scalar values.

    XML has no native types, so bare integers/floats (e.g. ``<start>2</start>``,
    ``<timeout>30</timeout>``), booleans (``true``/``false``) and nulls are
    converted; everything else stays a string.
    """
    args = {}
    for m in _KV_RE.finditer(block):
        key = m.group(1)
        val = m.group(2).strip()
        if val in ("true", "True"):
            args[key] = True
        elif val in ("false", "False"):
            args[key] = False
        elif val in ("null", "None", "none"):
            args[key] = None
        else:
            try:
                args[key] = int(val)
            except (ValueError, TypeError):
                try:
                    args[key] = float(val)
                except (ValueError, TypeError):
                    args[key] = val
    return args


def _parse_tool_calls(text):
    """Parse tool-call output emitted by Qwen2.5 models.

    Handles, in order: ``<tool_call>{json}</tool_call>`` (the template-instructed
    format), ``<function name="..." arguments='{...}'/>`` (Qwen2.5-Coder's native
    format), and a bare JSON object. Returns ``(content, tool_calls)`` where
    ``content`` is the reasoning text preceding the first tool call and
    ``tool_calls`` is a list of ``{"name": str, "arguments": dict}``.
    """
    text = text or ""

    # 1. <tool_call>{json}</tool_call>
    matches = list(TOOL_CALL_RE.finditer(text))
    if matches:
        content = _FENCE_RE.sub("", text[: matches[0].start()]).strip()
        tcs = []
        for m in matches:
            tc = _tool_call_from_json_str(m.group(1))
            if tc:
                tcs.append(tc)
        return content, tcs

    # 2. <function name="..." arguments='{...}'/>
    matches = list(FUNCTION_CALL_RE.finditer(text))
    if matches:
        content = _FENCE_RE.sub("", text[: matches[0].start()]).strip()
        tcs = []
        for m in matches:
            tcs.append(
                {"name": m.group(1).strip(), "arguments": _coerce_arguments(m.group(2))}
            )
        return content, tcs

    # 2b. <function name="X"><arguments><k>v</k>...</arguments></function>
    #     (element-bodied arguments, possibly wrapped in <tool>...</tool>)
    matches = list(XML_FUNCTION_ELEM_RE.finditer(text))
    if matches:
        content = _FENCE_RE.sub("", text[: matches[0].start()]).strip()
        tcs = []
        for m in matches:
            tcs.append(
                {"name": m.group(1).strip(),
                 "arguments": _parse_xml_args_block(m.group(2))}
            )
        return content, tcs

    # 3. <function-call><name>X</name><arguments>...</arguments></function-call>
    m = XML_FUNCTION_CALL_RE.search(text)
    if m:
        content = _FENCE_RE.sub("", text[: m.start()]).strip()
        return content, [{"name": m.group(1).strip(),
                          "arguments": _parse_xml_args_block(m.group(2))}]

    # 4. <TOOL><arguments>...</arguments> (tool name is the root tag)
    m = XML_TOOL_RE.search(text)
    if m:
        content = _FENCE_RE.sub("", text[: m.start()]).strip()
        return content, [{"name": m.group(1).strip(),
                          "arguments": _parse_xml_args_block(m.group(2))}]

    # 5. <tools>{"name": ..., "arguments": ...}</tools>
    m = TOOLS_RE.search(text)
    if m:
        inner = m.group(1).strip()
        obj = None
        try:
            obj = json.loads(inner)
        except (json.JSONDecodeError, TypeError):
            # Lenient fallback: the model may use Python triple-quoted strings
            # and JSON null/true/false keywords inside the block.
            py = inner.replace("null", "None").replace("true", "True").replace("false", "False")
            try:
                obj = ast.literal_eval(py)
            except Exception:
                obj = None
        tc = _tool_call_from_obj(obj)
        if tc:
            content = _FENCE_RE.sub("", text[: m.start()]).strip()
            return content, [tc]

    # 5b. {"name": "edit", "arguments": {...}} embedded in prose / ```json fence
    m = JSON_TOOL_CALL_RE.search(text)
    if m:
        obj_str = _extract_json_object(text, m.start())
        obj = None
        if obj_str is not None:
            try:
                obj = json.loads(obj_str)
            except (json.JSONDecodeError, TypeError):
                obj = None
        tc = _tool_call_from_obj(obj)
        if tc:
            content = _FENCE_RE.sub("", text[: m.start()]).strip()
            return content, [tc]

    # 6. bare JSON object (possibly wrapped in a markdown fence)
    cleaned = _FENCE_RE.sub("", text).strip()
    obj = None
    try:
        obj = json.loads(cleaned)
    except (json.JSONDecodeError, TypeError):
        start, end = cleaned.find("{"), cleaned.rfind("}")
        if 0 <= start < end:
            try:
                obj = json.loads(cleaned[start : end + 1])
            except (json.JSONDecodeError, TypeError):
                obj = None
    tc = _tool_call_from_obj(obj)
    if tc:
        return "", [tc]

    return text, []



# --------------------------------------------------------------------------- #
# App
# --------------------------------------------------------------------------- #
app = FastAPI()


@app.get("/v1/models")
async def models():
    return {
        "object": "list",
        "data": [
            {
                "id": _GLOBAL["model_name"],
                "object": "model",
                "created": int(time.time()),
                "owned_by": "local",
            }
        ],
    }


@app.post("/v1/chat/completions")
async def chat_completions(request: Request):
    body = await request.json()
    messages = body.get("messages", [])
    tools = body.get("tools")
    if os.environ.get("CONVCODE_DEBUG"):
        print(
            f"[debug] {len(messages)} msgs: "
            + ", ".join(
                f"{m.get('role')}:{len(str(m.get('content', '')))}"
                + (f"+tc={len(m.get('tool_calls', []))}" if m.get('tool_calls') else "")
                for m in messages
            )
            + f" | tools={len(tools) if tools else 0}",
            flush=True,
        )
    tool_choice = body.get("tool_choice", "auto")
    model = body.get("model", _GLOBAL["model_name"])
    max_tokens = int(body.get("max_tokens", body.get("max_new_tokens", 2048)))
    temperature = float(body.get("temperature", 1.0))
    top_p = float(body.get("top_p", 1.0))
    n = int(body.get("n", 1))
    stop = _parse_stop(body.get("stop"))
    repetition_penalty = float(body.get("repetition_penalty", 1.1))
    seed = body.get("seed")

    tokenizer = _GLOBAL["tokenizer"]

    # Resolve tool_choice into (tools on/off, optional forced tool name).
    # OpenAI accepts "auto" | "none" | "required" | {"type":"function",
    # "function":{"name": ...}}. Qwen's template has no dedicated "required"
    # knob, so "required" is enforced with a prompt-level hint below (same as
    # a forced function name, but without pinning a specific tool).
    tools_enabled = bool(tools)
    forced_name = None
    required = False
    if isinstance(tool_choice, dict):
        forced_name = (tool_choice.get("function") or {}).get("name")
        tools_enabled = True
    elif isinstance(tool_choice, str):
        tc = tool_choice.strip().lower()
        if tc in ("none", "null", "off", "no"):
            tools_enabled = False
        elif tc == "required":
            tools_enabled = True
            required = True
        # "auto" also injects the <tools> block (tools_enabled stays True)

    if tools_enabled:
        messages = _normalize_tool_call_messages(messages)
        prompt = tokenizer.apply_chat_template(
            messages, tools=tools, tokenize=False, add_generation_prompt=True
        )
    else:
        prompt = tokenizer.apply_chat_template(
            messages, tokenize=False, add_generation_prompt=True
        )

    if forced_name and tools_enabled:
        prompt += (
            f"\nYou must respond with a single tool call to `{forced_name}` "
            f"and nothing else.\n"
        )
    elif required and tools_enabled:
        prompt += (
            "\nYou must respond with a single tool call and nothing else. "
            "Choose the most appropriate tool from the available tools.\n"
        )

    if seed is not None:
        torch.manual_seed(int(seed))

    if os.environ.get("CONVCODE_DEBUG"):
        print(f"[debug] prompt_chars={len(prompt)}", flush=True)
        with open(f"/tmp/prompt_debug_{int(time.time()*1000)}.txt", "w") as f:
            f.write(prompt)

    with _LOCK:
        texts, prompt_tokens, completion_tokens = _generate(
            prompt, max_tokens, temperature, top_p, n, stop, repetition_penalty
        )

    created = int(time.time())
    choices = []
    for i, t in enumerate(texts):
        content, tool_calls = _parse_tool_calls(t)
        message = {"role": "assistant", "content": content or ""}
        finish_reason = "stop"
        if tool_calls:
            message["tool_calls"] = [
                {
                    "id": f"call_{uuid.uuid4().hex[:24]}",
                    "type": "function",
                    "function": {
                        "name": tc["name"],
                        "arguments": json.dumps(tc["arguments"], ensure_ascii=False),
                    },
                }
                for tc in tool_calls
            ]
            finish_reason = "tool_calls"
        choices.append(
            {"index": i, "message": message, "finish_reason": finish_reason}
        )

    return {
        "id": f"chatcmpl-{uuid.uuid4().hex[:24]}",
        "object": "chat.completion",
        "created": created,
        "model": model,
        "choices": choices,
        "usage": {
            "prompt_tokens": prompt_tokens,
            "completion_tokens": completion_tokens,
            "total_tokens": prompt_tokens + completion_tokens,
        },
    }


@app.post("/v1/completions")
async def completions(request: Request):
    body = await request.json()
    prompt = body.get("prompt", "")
    if isinstance(prompt, list):
        # some clients send a list of token ids / str; take the last str
        prompt = next((p for p in reversed(prompt) if isinstance(p, str)), "")
    model = body.get("model", _GLOBAL["model_name"])
    max_tokens = int(body.get("max_tokens", body.get("max_new_tokens", 2048)))
    temperature = float(body.get("temperature", 1.0))
    top_p = float(body.get("top_p", 1.0))
    n = int(body.get("n", 1))
    stop = _parse_stop(body.get("stop"))
    repetition_penalty = float(body.get("repetition_penalty", 1.1))

    with _LOCK:
        texts, prompt_tokens, completion_tokens = _generate(
            prompt, max_tokens, temperature, top_p, n, stop, repetition_penalty
        )

    created = int(time.time())
    choices = [
        {"index": i, "text": t, "finish_reason": "stop", "logprobs": None}
        for i, t in enumerate(texts)
    ]
    return {
        "id": f"cmpl-{uuid.uuid4().hex[:24]}",
        "object": "text_completion",
        "created": created,
        "model": model,
        "choices": choices,
        "usage": {
            "prompt_tokens": prompt_tokens,
            "completion_tokens": completion_tokens,
            "total_tokens": prompt_tokens + completion_tokens,
        },
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", required=True)
    parser.add_argument("--port", type=int, default=7777)
    parser.add_argument("--host", default="127.0.0.1")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument(
        "--fp16",
        action="store_true",
        help="load plain fp16 weights via transformers (no quantization, no CPU offload)",
    )
    mode.add_argument(
        "--awq",
        action="store_true",
        help="load AWQ weights via Transformers/AutoAWQ",
    )
    mode.add_argument(
        "--bnb",
        action="store_true",
        help="quantize plain weights at load time with BNB NF4 + double quantization",
    )
    mode.add_argument(
        "--hqq-bits",
        type=int,
        choices=(3, 4, 8),
        help="quantize plain weights at load time with HQQ and group_size=64",
    )
    mode.add_argument(
        "--quanto-bits",
        type=int,
        choices=(4, 8),
        help="quantize plain weights at load time with Quanto int4 or int8",
    )
    parser.add_argument(
        "--kv-backend",
        choices=("hqq", "quanto"),
        help="quantize only the generation KV cache with this backend",
    )
    parser.add_argument(
        "--kv-bits",
        type=int,
        choices=(2, 4, 8),
        help="KV-cache bit width; valid choices depend on --kv-backend",
    )
    parser.add_argument(
        "--served-model-name",
        help="model id exposed by /v1/models (defaults to the model directory name)",
    )
    parser.add_argument(
        "--cpu-offload-head",
        action="store_true",
        help="offload GPTQ embeddings/output head for an 8 GB GPU (slower)",
    )
    args = parser.parse_args()

    if (args.kv_backend is None) != (args.kv_bits is None):
        parser.error("--kv-backend and --kv-bits must be specified together")
    if args.kv_backend == "quanto" and args.kv_bits not in (2, 4):
        parser.error("Quanto KV cache supports only 2-bit and 4-bit")
    if args.kv_backend == "hqq" and args.kv_bits not in (2, 4, 8):
        parser.error("HQQ KV cache supports only 2-bit, 4-bit and 8-bit")

    load_model(
        args.model,
        fp16=args.fp16,
        awq=args.awq,
        bnb=args.bnb,
        hqq_bits=args.hqq_bits,
        quanto_bits=args.quanto_bits,
        kv_backend=args.kv_backend,
        kv_bits=args.kv_bits,
        cpu_offload_head=args.cpu_offload_head,
        served_model_name=args.served_model_name,
    )

    import uvicorn

    uvicorn.run(app, host=args.host, port=args.port, log_level="info")


if __name__ == "__main__":
    main()
