# 涉及到的论文整理

本文件整理「量化 Agent 实验」方向涉及到的论文，按作用分类。PDF 下载后与本文件放在同一目录。

---

## 一、已复现的三篇论文（背景与起点）

这三篇是前期已完成的复现工作，是本方向的方法和结论起点。

### 1. Quantize with Confidence? An Empirical Study of Quantization for Code Generation

- arXiv:2607.14181
- 内容：在 McEval（Python + Java）上系统评测 6 种 4-bit 量化方法（GPTQ/AWQ/QuIP#/AQLM/BitsAndBytes/GGUF）对代码生成正确性的影响，含 RQ2（SonarCloud 代码质量）和 RQ3（prompt 复杂度）。
- 对本方向的意义：提供了「多种量化方法 × 代码任务」的成对比较范本，以及量化方法分类的来源。其结论（代码任务对量化敏感性与输入复杂度有关）是 Agent 方向的自然延伸。
- 复现状态：已完成 McEval 16 组实验，见 `论文复现/Quantize_with_Confidence_Code_Generation/`。

### 2. Smaller Models, Unexpected Costs: Trade-offs in LLM Quantization for Automated Program Repair

- ICSME 2026
- 内容：在 APR 中比较多种权重量化（AQLM/AWQ/BNB/HQQ/Quanto）与 KV cache 量化，记录修复率、时间、能耗和修复集合（JCR）。
- 对本方向的意义：直接的软件工程量化基线，但其任务不是工具调用 Agent，没有轨迹分析。本方向要补上「Agent」这一环。
- 复现状态：HumanEval-Java 已完成，见 `论文复现/Smaller_Models_Unexpected_Costs_LLM_Quantization_APR/`。

### 3. Compiling Code LLMs into Lightweight Executables

- FSE 2026（DOI: 10.1145/3808196），方法名 Ditto
- 内容：把 code LLM 编译成单文件 CPU 可执行文件，INT4/INT8 均匀量化，消除 Python/PyTorch 运行时。
- 对本方向的意义：说明量化 × 部署是另一个维度（不是权重精度，而是交付形态）。与 Agent 方向关系较弱，主要作为量化方法分类中的一个补充视角。
- 复现状态：官方实现已固定在 `论文复现/Compiling_Code_LLMs_Lightweight_Executables/third_party/ditto`，功能链路已跑通。

---

## 二、Agent benchmark（导师讨论中涉及）

### 4. SWE-bench: Can Language Models Resolve Real-World GitHub Issues?

- ICLR 2024（Oral），arXiv:2310.06770，作者 Carlos E. Jimenez 等（Princeton）
- 内容：2,294 个真实 GitHub issue 的补丁生成 benchmark，12 个 Python 仓库。是最难的软件工程 Agent benchmark 之一。
- 导师判断：**否定**。7B 模型解决率只有百分之几，量化后更差，无法观测量化方法之间的差异。
- 相关子集：SWE-bench Verified（500 题）、SWE-bench Lite（约 300 题）、swebench_verified_mini（随机筛 50 题，非论文，仅链接 https://hal.cs.princeton.edu/swebench_verified_mini）。

### 5. The Berkeley Function Calling Leaderboard (BFCL): From Tool Use to Agentic Evaluation of Large Language Models

- ICML 2025，Patil et al.，UC Berkeley
- 内容：函数调用 / 工具调用 benchmark，含 BFCL-Agent（8 个 API 套件，约 1000 条多轮 query），覆盖 web search、memory、multi-turn 等。
- 导师判断：**偏传统 AI / 函数调用任务，不是代码领域**。若要继续做，需另找代码领域 benchmark。
- 对本方向的意义：它代表「量化 × Agent benchmark」要避免的方向（非代码、非软工），以及导师提到的「量化 for AI benchmark」那类工作的参照对象。

---

## 三、分类范本（导师明确要求参考）

### 6. Don't Use a Cannon to Kill a Fly: Lightweight Model Editing for LLMs to Correct Deprecated API Recommendations

- ISSTA 2026，arXiv:2511.21022，作者 Guancheng Lin、Xiao Yu、Jacky Keung、Xing Hu、Xin Xia、Alex X. Liu
- 内容：用 10 种模型编辑技术修正 LLM 的废弃 API 推荐，提出 AdaLoRA-L（把层分为 Common API Layers 和 Specific API Layers）。
- 对本方向的意义：**导师要求我们照它的分类方式，给量化方法做一个 taxonomy**——即「某一量化方法属于哪个大类、大类下有哪些其他方法、为什么选这几个、哪些论文拿它们当 baseline」。它是写论文「介绍量化方法」那一节的结构范本，不是方法范本。

---

## 四、量化 × Agent 已有工作（需阅读，判断差异化空间）

以下论文已在 `论文阅读/量化在软件工程领域相关论文/` 收录，是本方向必须对比的「不撞车」依据：

| 论文 | 已做内容 | 与本方向关系 |
|---|---|---|
| **Flat Score, Amplified Failures**（arXiv:2607.27275） | 在 τ²-bench 多轮工具调用 Agent 上比较 16/8/4-bit，发现任务分数可不显著变化但工具调用错误放大 ~2.5× | 最直接相关工作，但非软工任务、未利用仓库状态/测试反馈 |
| **TriAxialKV**（arXiv:2605.17170） | 为 Agent KV cache 按时间/模态/token 语义角色分配 INT2/INT4 | 说明 Agent 需区别对待工具调用与普通文本，但依赖 14B/32B + Triton |
| **Harness-Bench**（arXiv:2605.27922） | 比较不同 harness 配置对 Agent 效果影响 | 说明 harness 本身是能力一部分，不研究量化 |
| **Retrospective Harness Optimization (RHO)**（arXiv:2606.05922） | 从轨迹分析失败、自动改进 harness | 利用轨迹优化 harness 已有研究，不研究量化 |
| **Agentic Harness Engineering (AHE)**（arXiv:2604.25850） | 可观测性驱动的 coding-agent harness 自动进化 | 同上 |

这些工作共同说明：本方向若只做「记录量化 Agent 轨迹 / 统计错误」创新不足，需要面向**代码 Agent + 仓库状态 + 测试反馈**找差异化。

---

## 五、下一步需要补的论文

- 待定 benchmark 的原始论文（确定 benchmark 后补入）。
- 量化方法 taxonomy 需要覆盖的方法原始论文（GPTQ / AWQ / AQLM / QuIP# / BNB / GGUF / HQQ / Quanto 等，按分类框架补全）。
