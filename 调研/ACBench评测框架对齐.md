# ACBench 评测框架对齐

> 更新日期：2026-08-14
> 来源：[Can Compressed LLMs Truly Act? An Empirical Evaluation of Agentic Capabilities in LLM Compression](https://arxiv.org/abs/2505.19433)（ICML 2025）

## 1. 这篇论文在做什么

ACBench 是**第一个专门测"压缩（量化/剪枝）对 LLM **agent 能力**影响"**的 benchmark。它和我们课题的目标几乎同构，差别只在：

| | ACBench | 我们的课题 |
|---|---|---|
| 变量 | 量化/剪枝（压缩） | 量化（6 种 PTQ 方法） |
| 任务域 | 通用 AI agent | **软工代码 agent** |
| 模型 | 15 个（含 7B） | Qwen2.5-Coder-7B / CodeLlama-7B |

老师第二周的指示正是"参考这篇量化 for AI benchmark，我们搞成量化 for 软工 agent benchmark"。所以 ACBench 是**方法学模板**，不是直接可搬的 benchmark。

## 2. 四个能力维度

ACBench 把 agent 能力拆成 4 个维度，每个维度用不同子 benchmark：

| 维度 | 测什么 | 子 benchmark（任务量） |
|---|---|---|
| **Action Execution** | 工具调用 / function calling | T-Eval（Plan/Reason/Retrieve/Understand/Instruct/Review，共约 8 万条） |
| **Workflow Generation** | 多步任务分解 | WorfBench（Function Call/Embodied/Problem-Solving/Open-Grounded，约 1.2 万条） |
| **Long-Context Understanding** | 长上下文理解 | LongBench（约 5600）+ LongGenBench（约 2.4 万）+ Needle-in-Haystack |
| **Real-World Application** | 端到端真实部署 | AgentBoard（ScienceWorld/Jericho/PDDL/Tool-Query/Tool-Operation，270 个环境） |

**维度强度递增**：Action Execution（最浅）→ Workflow → Long-Context → Real-World（最重）。**量化退化也递增**：1–3% → <5% → 几乎无 → 10–15%。

## 3. 三个诊断指标（"为什么退化"，不是"掉多少分"）

ACBench 除了任务成功率，还用三个指标解释退化机理：

1. **ERank（有效秩）**：logits 矩阵的奇异值熵，量化压缩后的结构/表征损失；
2. **Top-K 一致性**：压缩前后 top-k token 集合的 Jaccard 相似度（+ Kendall τ / Spearman）；
3. **Energy 差**：ΔE = |E(x; f_原) − E(x; f_压)|，logit 能量/置信度的分布偏移。

这三个指标是**模型层**的诊断（不看任务，只看 logits），可以直接复用到任何模型/量化方法上。

## 4. 模型与量化方法覆盖

- **模型**（15 个）：7B 档有 Qwen2.5-7B、InternLM2.5-7B、Mistral-7B、Llama-3.1-8B；还有蒸馏推理模型（DeepSeek-R1-Distill 系列）和更小的（1.5B–4B）。
- **量化**：GPTQ、AWQ、SmoothQuant，位宽 INT4/INT8/FP8（ERank 分析里还有 W2/W3/W4/W8/W16 + KV4/KV8/KV16）。
- **剪枝**：SparseGPT、Wanda（非结构 + 2:4 半结构）、Magnitude。

**与我们方法的重叠与缺口**：我们有的 GPTQ、AWQ 是 ACBench 也用的；但 **QuIP#、AQLM、BitsAndBytes、GGUF 是 ACBench 没覆盖的**——这是明确的贡献点（老师要的"分类 + 对比"就落在这里）。

## 5. 关键发现（可直接指导我们的预期）

1. **工具调用/工作流**：4-bit 只掉 1–3%（GPTQ/AWQ）；**JSON 结构化输出比纯字符串退化更严重**。
2. **长上下文**：≥7B 几乎不掉，但所有压缩模型在 ~32K token 处有性能边界（40K 的 Needle-in-Haystack 测出）。
3. **现实世界应用**：4-bit 掉 10–15%，**只有 AWQ 和 Wanda 保持可接受**。
4. **蒸馏推理模型在 agent 任务上大幅退步**（DeepSeek-R1-Distill-7B 平均准确率 70%→43.6%），说明"推理强 ≠ agent 强"。
5. **小模型（<7B）在压缩后崩溃更快**（Qwen2.5-3B GSM8K 61%→11%），7B 是相对安全的档位。

## 6. 对齐结论：哪些直接搬、哪些换成软工维度

| ACBench 组件 | 怎么对齐到我们课题 | 动作 |
|---|---|---|
| **Action Execution（工具调用）** | 对应 agent 的动作生成：InterCode 的"生成代码动作"、debug-gym 的 `view/edit/bash/submit` 工具调用 | **直接搬**：这正是我们 Phase 1/2 的核心度量 |
| **Workflow Generation** | 对应多轮修复的规划（改→测→再改） | 部分搬：用"多轮修复成功率/回退率"替代 WorfBench 的 embodied 任务 |
| **Long-Context** | 对应仓库级理解（debug-gym/SWE-bench 的大代码库） | 换成"仓库探索是否退化"（轨迹指标），不单测 token 长度 |
| **Real-World Application** | 对应端到端软工任务（debug-gym 真 agent） | **直接搬，且预期退化最明显**（10–15%） |
| **ERank / Top-K / Energy** | 模型层诊断，与任务无关 | **直接搬**：叠加在 Success Rate 之上，解释"为什么掉" |
| **Success Rate（核心）** | 我们已有的指标 | 保留，作为主结果 |

## 7. 我们的两阶段 ↔ ACBench 四维度的映射

- **Phase 1（ConvCodeWorld / InterCode-Python）≈ Action Execution**：预期量化退化 **1–3%**，可能不显著——若只做这一阶段，可能测不出差异。
- **Phase 2（debug-gym 真 agent）≈ Real-World Application**：预期量化退化 **10–15%**，这才是量化真正暴露的地方。

**这直接印证了前面对两个候选 benchmark 的判断**：真正的量化差异信号在 Phase 2，Phase 1 主要用来建立受控链路和"首轮生成"基线。

## 8. 落地建议

1. **主结果**：Success Rate（成功/首轮通过/多轮修复成功）+ 轨迹指标（工具调用错误率、回退率、无效操作比例）。
2. **诊断层**：把 ACBench 的 ERank / Top-K 一致性 / Energy 差加到"量化方法为什么退化"的分析里，让论文从"掉不掉分"升级到"在哪掉、为什么掉"——呼应老师"心里要有论文框架"。
3. **方法覆盖的贡献点**：强调 QuIP# / AQLM / bnb / GGUF 是 ACBench 未覆盖的，做一份"6 种方法 × 2 阶段"的完整对比。
