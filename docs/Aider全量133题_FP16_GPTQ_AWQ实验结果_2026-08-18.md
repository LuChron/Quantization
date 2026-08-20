# Aider 全量 133 题 FP16、GPTQ 与 AWQ 实验结果

## 实验设置

| 项目 | 设置 |
| --- | --- |
| 基座模型 | Qwen2.5-Coder-7B-Instruct |
| 模型配置 | FP16；GPTQ-Int4；AWQ-Int4 |
| Benchmark | Aider legacy code editing benchmark，全部 133 题 |
| Aider | `0.59.2.dev`，commit `7729974253e5064d88fbc13d6c7228f3a98ec31a` |
| Exercism Python | commit `c230448e3f9a2aefd3b0198c9fad8d6efc3b09c2` |
| 编辑协议 | `whole` |
| 尝试次数 | 每题最多两次 |
| 解码 | temperature 0，贪心解码 |
| 硬件 | NVIDIA GeForce RTX 4090 24 GB |

GPTQ 使用官方 4 bit、group size 128、symmetric checkpoint，通过 GPTQModel 5.6.12 的 Triton 后端推理。AWQ 使用官方 4 bit、group size 128、GEMM、zero-point checkpoint，通过 Transformers 4.51.3、AutoAWQ 0.2.9 和 Triton 后端推理。三组实验使用同一份任务、Aider 代码、prompt、编辑格式、尝试次数和评分器。

## 总体结果

| 模型 | 首次通过 | 两次内通过 | 第二次恢复 | 条件恢复率 | 可解析编辑 | 错误输出 | 测试超时 | 平均用时/题 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| FP16 | 69/133（51.9%） | 81/133（60.9%） | 12 | 12/64（18.8%） | 100% | 0 | 3 | 17.7 s |
| GPTQ-Int4 | 62/133（46.6%） | 74/133（55.6%） | 12 | 12/71（16.9%） | 100% | 0 | 2 | 39.0 s |
| AWQ-Int4 | 65/133（48.9%） | 70/133（52.6%） | 5 | 5/68（7.4%） | 100% | 0 | 2 | 32.4 s |

条件恢复率的分母是首次失败的题数，分子是第二次尝试修复成功的题数。AWQ 的首次通过率介于 FP16 与 GPTQ 之间，但第二次只恢复 5 题，明显少于 FP16 和 GPTQ 的 12 题。

FP16 首次通过率 51.9% 与 Aider 公开结果一致。三种后端的速度不能直接作为量化算法本身的速度排名：FP16、GPTQModel Triton 和 AutoAWQ Triton 使用了不同推理实现。

## 逐题成对检验

| 对比 | 首次通过差值 | McNemar `p` | 两次内通过差值 | McNemar `p` |
| --- | ---: | ---: | ---: | ---: |
| GPTQ 相对 FP16 | -7 题（-5.3 pp） | 0.0654 | -7 题（-5.3 pp） | 0.0923 |
| AWQ 相对 FP16 | -4 题（-3.0 pp） | 0.2891 | -11 题（-8.3 pp） | **0.0074** |
| AWQ 相对 GPTQ | +3 题（+2.3 pp） | 0.6072 | -4 题（-3.0 pp） | 0.4240 |

AWQ 与 FP16 的首次结果没有显著差异，但两次尝试后的差异达到 0.05 显著水平。下降主要不是来自第一次编辑，而是来自测试反馈后的第二次修复能力。

### FP16 与 AWQ 的失败迁移

首次尝试：

- FP16 成功、AWQ 失败：`darts`、`pascals-triangle`、`rational-numbers`、`robot-name`、`run-length-encoding`、`secret-handshake`。
- AWQ 成功、FP16 失败：`killer-sudoku-helper`、`series`。

两次尝试后：

- FP16 成功、AWQ 失败：`atbash-cipher`、`darts`、`error-handling`、`house`、`pascals-triangle`、`proverb`、`rational-numbers`、`robot-name`、`robot-simulator`、`run-length-encoding`、`saddle-points`、`satellite`、`secret-handshake`。
- AWQ 成功、FP16 失败：`killer-sudoku-helper`、`series`。

### 第二次恢复题目

- FP16（12 题）：`atbash-cipher`、`dnd-character`、`error-handling`、`high-scores`、`house`、`markdown`、`octal`、`proverb`、`resistor-color-trio`、`robot-simulator`、`saddle-points`、`satellite`。
- GPTQ（12 题）：`atbash-cipher`、`bank-account`、`dnd-character`、`high-scores`、`isbn-verifier`、`isogram`、`octal`、`resistor-color-trio`、`saddle-points`、`series`、`tournament`、`triangle`。
- AWQ（5 题）：`dnd-character`、`high-scores`、`markdown`、`octal`、`resistor-color-trio`。

## 结果解释

目前最明确的现象是量化方法对 Agent 的不同阶段影响不同。GPTQ 的首次和最终通过率都比 FP16 低 5.3 个百分点，表现为较稳定的整体下降趋势。AWQ 首次仅下降 3.0 个百分点，但最终下降扩大到 8.3 个百分点，且成对检验显著。换言之，AWQ 保留了较多首次代码编辑能力，却较难根据失败测试继续修复。

这个结果支持后续从反馈轨迹入手，而不是只比较最终通过率。下一步应优先分析 FP16 能在第二次修复、AWQ 不能修复的任务，检查测试报错利用、第二次修改范围和错误类型；之后再进行对齐 token 的 Top-K、Energy、KL/JS 与 ERank 诊断。

上述结论限定在一个 7B 模型、一个 Aider benchmark 和当前三种推理后端上。AWQ 的反馈恢复退化仍需通过轨迹分析、重复运行或第二个执行反馈 benchmark 验证，不能直接推广到所有 AWQ 模型或代码 Agent。

## 完整性检查

- 三组均包含 133 份结果，任务集合完全一致。
- 模型 ID、Aider commit 和编辑格式均通过自动校验。
- AWQ 权重分片、索引、配置和 tokenizer 已与本地官方副本进行 SHA-256 核验。
- AWQ 运行无模型服务错误、HTTP 5xx、OOM、CUDA 错误、格式解析错误或错误输出。
- AWQ 的两次测试超时都来自 `two-bucket`；FP16 和 GPTQ 在同一题也分别超时两次，因此不属于 AWQ 服务故障。

## 原始结果

- [FP16](../outputs/aider/2026-08-17-17-03-26--aider059-qwen25coder7b-fp16-full133/)
- [GPTQ-Int4](../outputs/aider/2026-08-17-23-59-35--aider059-qwen25coder7b-gptq-int4-full133/)
- [AWQ-Int4](../outputs/aider/2026-08-18-17-47-22--aider059-qwen25coder7b-awq-int4-full133/)
- [单组汇总脚本](../scripts/summarize_aider_run.py)
- [逐题成对检验脚本](../scripts/compare_aider_runs.py)
- [结果完整性校验脚本](../scripts/validate_aider_run.py)
