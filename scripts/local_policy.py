"""Local Transformers policy for InterCode — load local (quantized) weights.

This is the shared adapter that plugs a *local* model (FP16 / GPTQ / AWQ /
BitsAndBytes 4-bit) into the InterCode agent loop, replacing the OpenAI-only
``ChatGPTPolicy`` in ``experiments/policies.py``.

It mirrors the ``ChatGPTPolicy`` interface exactly (``reset`` /
``add_to_dialogue`` / ``forward``) so it can be dropped into the same eval
harness. The only difference is that generation goes through
``transformers`` on local weights instead of a hosted API.

Environment note: the system ``python3`` here has no ``torch``. Run this from
the conda env used for the Phase A reproduction (the one with ``torch`` +
``transformers`` + the quantization backends). GGUF is *not* loadable via
``transformers`` — see ``load_local_model``.
"""

from __future__ import annotations

import json
import importlib.util
import re
import sys
from pathlib import Path
from typing import Optional, Tuple

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

# Make `experiments.utils` (PROMPT_MAP / ACTION_PARSER_MAP) importable.
PROJECT_ROOT = Path(__file__).resolve().parents[1]
INTERCODE_ROOT = PROJECT_ROOT / "benchmarks" / "intercode"
if str(INTERCODE_ROOT) not in sys.path:
    sys.path.insert(0, str(INTERCODE_ROOT))

EXPERIMENT_UTILS_ROOT = INTERCODE_ROOT / "experiments" / "utils"


def _load_intercode_module(name: str, filename: str):
    """Load a utility file without importing InterCode's optional API clients."""
    spec = importlib.util.spec_from_file_location(
        name, EXPERIMENT_UTILS_ROOT / filename
    )
    if spec is None or spec.loader is None:
        raise ImportError(f"cannot load InterCode utility: {filename}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


_parser_module = _load_intercode_module("_execquant_intercode_utils", "utils.py")
_prompt_module = _load_intercode_module("_execquant_intercode_prompts", "prompts.py")
ACTION_PARSER_MAP = _parser_module.ACTION_PARSER_MAP
PROMPT_MAP = _prompt_module.PROMPT_MAP


# --------------------------------------------------------------------------- #
# Model loading
# --------------------------------------------------------------------------- #
def detect_quant_method(model_path: str) -> str:
    """Return one of fp16 / gptq / awq / bnb / gguf.

    Prefer the model's ``config.json`` ``quantization_config.quant_method``;
    fall back to path-name heuristics so this works for the Phase A directory
    layout (``*-GPTQ-Int4``, ``*-AWQ``, ``*-bnb-4bit``, ``*-GGUF``).
    """
    cfg_path = Path(model_path) / "config.json"
    if cfg_path.exists():
        cfg = json.loads(cfg_path.read_text())
        qc = cfg.get("quantization_config") or {}
        if isinstance(qc, dict):
            method = str(qc.get("quant_method", "")).lower()
            if "gptq" in method:
                return "gptq"
            if "awq" in method:
                return "awq"
            if "bitsandbytes" in method:
                return "bnb"

    name = Path(model_path).name.lower()
    if "gguf" in name:
        return "gguf"
    if "gptq" in name:
        return "gptq"
    if "awq" in name:
        return "awq"
    if "bnb" in name or "4bit" in name:
        return "bnb"
    return "fp16"


def load_local_model(model_path: str, device_map: str = "auto"):
    """Load tokenizer + model, dispatching on quantization method.

    Returns ``(tokenizer, model)``. ``model`` is already in ``.eval()`` mode.
    """
    tokenizer = AutoTokenizer.from_pretrained(model_path, trust_remote_code=True)

    method = detect_quant_method(model_path)

    if method == "gguf":
        raise NotImplementedError(
            "GGUF weights cannot be loaded by transformers. Load "
            f"{model_path!r} with llama-cpp-python (Llama) instead, or use one "
            "of the GPTQ / AWQ / bnb-4bit variants."
        )

    if method == "gptq":
        try:
            from gptqmodel import GPTQModel
            from gptqmodel.utils.backend import BACKEND
        except ImportError as exc:
            raise RuntimeError(
                "GPTQ weights require the project's GPTQModel environment"
            ) from exc
        loaded = GPTQModel.load(
            model_path,
            device="cuda:0",
            backend=BACKEND.TRITON,
            trust_remote_code=True,
        )
        model = loaded.model
    elif method == "bnb":
        try:
            from transformers import BitsAndBytesConfig
        except ImportError as e:  # pragma: no cover
            raise ImportError("bitsandbytes not installed") from e
        quant_config = BitsAndBytesConfig(
            load_in_4bit=True,
            bnb_4bit_compute_dtype=torch.float16,
            bnb_4bit_use_double_quant=True,
        )
        model = AutoModelForCausalLM.from_pretrained(
            model_path,
            quantization_config=quant_config,
            device_map=device_map,
            trust_remote_code=True,
        )
    else:
        # FP16 and AWQ are auto-detected by Transformers when the matching
        # backend is installed. GPTQ is handled above through GPTQModel because
        # the AutoGPTQ/AutoAWQ packages in the legacy reproduction environment
        # are not mutually compatible with the same Transformers release.
        model = AutoModelForCausalLM.from_pretrained(
            model_path,
            torch_dtype=torch.float16,
            device_map=device_map,
            trust_remote_code=True,
        )

    model.eval()
    return tokenizer, model


# --------------------------------------------------------------------------- #
# Policy
# --------------------------------------------------------------------------- #
class LocalTransformersPolicy:
    """Chat-style policy backed by local transformer weights.

    Parameters mirror ``ChatGPTPolicy``; ``model`` is replaced by
    ``model_path`` + generation knobs.
    """

    def __init__(
        self,
        language: str,
        setting: str,
        template: str,
        model_path: str,
        dialogue_limit: Optional[int] = None,
        response_limit: int = 1000,
        max_new_tokens: int = 512,
        repetition_penalty: float = 1.1,
        device_map: str = "auto",
    ):
        self.language = language.upper()
        self.setting = setting
        self.dialogue_limit = dialogue_limit
        self.template = PROMPT_MAP[template](self.language, self.setting)
        self.action_parser = ACTION_PARSER_MAP[language]
        self.response_limit = response_limit
        self.max_new_tokens = max_new_tokens
        self.repetition_penalty = repetition_penalty

        self.tokenizer, self.model = load_local_model(model_path, device_map=device_map)

    def reset(self) -> None:
        self.dialogue = [{"role": "system", "content": self.template.get_init_msg()}]
        self.last_raw_output = ""
        self.last_format_repaired = False
        self.last_input_tokens = 0
        self.last_output_tokens = 0

    def add_to_dialogue(self, handicap: str) -> None:
        self.dialogue.append({"role": "system", "content": handicap})

    def _generate(self) -> str:
        prompt = self.tokenizer.apply_chat_template(
            self.dialogue, tokenize=False, add_generation_prompt=True
        )
        inputs = self.tokenizer(prompt, return_tensors="pt").to(self.model.device)
        self.last_input_tokens = int(inputs["input_ids"].shape[1])
        with torch.no_grad():
            outputs = self.model.generate(
                **inputs,
                max_new_tokens=self.max_new_tokens,
                do_sample=False,  # greedy — reproducible
                repetition_penalty=self.repetition_penalty,
                pad_token_id=(
                    self.tokenizer.pad_token_id
                    if self.tokenizer.pad_token_id is not None
                    else self.tokenizer.eos_token_id
                ),
            )
        new_ids = outputs[0][inputs["input_ids"].shape[1]:]
        self.last_output_tokens = int(new_ids.shape[0])
        return self.tokenizer.decode(new_ids, skip_special_tokens=True).strip()

    def forward(self, query, observation, reward, available_actions) -> Tuple[str, bool]:
        if self.dialogue[-1]["role"] == "system":
            # First turn: only the query is appended.
            self.dialogue.append(
                {"role": "user", "content": self.template.get_query_msg(query)}
            )
        else:
            obs = observation
            if isinstance(obs, str) and len(obs) > self.response_limit:
                obs = obs[: self.response_limit]
            elif isinstance(obs, list) and len(obs) > 50:
                obs = obs[:50]
            self.dialogue.append(
                {"role": "user", "content": self.template.get_obs_msg(obs, reward)}
            )
            if self.dialogue_limit and len(self.dialogue) - 2 > self.dialogue_limit:
                self.dialogue = self.dialogue[:2] + self.dialogue[-self.dialogue_limit:]

        raw = self._generate()
        parser_input = raw
        if self.language == "PYTHON":
            fenced = re.search(
                # Accept both a complete Markdown fence and a fence whose
                # closing delimiter was truncated by max_new_tokens.
                r"```(?:python|py)?[^\S\r\n]*\r?\n?(.*?)(?:```|\Z)",
                raw,
                flags=re.IGNORECASE | re.DOTALL,
            )
            if fenced is not None:
                parser_input = fenced.group(1).strip()

        action, is_code = self.action_parser(parser_input)
        self.last_raw_output = raw
        self.last_format_repaired = parser_input.strip() != raw.strip()
        self.dialogue.append({"role": "assistant", "content": raw})
        return action, is_code
