# 量化代码 Agent 实验

研究主题：量化对软件工程代码 Agent 最终正确性、交互过程和工具使用稳定性的影响。

## 当前状态

已完成 Aider 旧版代码编辑 benchmark 全部 133 题的 FP16—GPTQ 正式对照。

当前结果的用途如下：

| 实验 | 结果 | 定位 |
| --- | --- | --- |
| InterCode-Python 固定 50 题 | 7B GPTQ：首轮 44%，三轮 46% | 有效难度门禁，待补 FP16 |
| ConvCodeWorld 20 题首轮 | 7B FP16/GPTQ 均为 50% | 链路检查，不是完整 ConvCodeWorld 实验 |
| debug-gym 20 题 | 7B FP16 10%，GPTQ 0% | 工具协议失配诊断，不作为量化结论 |
| Aider 固定 20 题 | FP16 55%/60%，GPTQ 55%/70% | 早期难度门禁，不作为最终量化结论 |
| Aider 全部 133 题 | FP16 51.9%/60.9%，GPTQ 46.6%/55.6% | GPTQ 两个口径均下降 5.3 pp；成对检验尚未达 0.05 显著水平 |

debug-gym 轨迹中约 82%～91% 的步骤是空工具响应。当前运行也不是 Aider 官方旧版 133 题 benchmark，因此不能与 Aider 排行榜上的 Qwen2.5-Coder-7B `57.9%` 横向比较。

完整审计、benchmark 筛选依据和下一步门禁见：

- [实验审计与下一步方案_2026-08-16.md](./docs/实验审计与下一步方案_2026-08-16.md)
- [Aider基准门禁实验结果_2026-08-17.md](./docs/Aider基准门禁实验结果_2026-08-17.md)
- [Aider全量133题_FP16与GPTQ实验结果_2026-08-18.md](./docs/Aider全量133题_FP16与GPTQ实验结果_2026-08-18.md)
- [权重与数据下载清单.md](./docs/权重与数据下载清单.md)

## 下一步

1. 使用同一 Aider 133 题链路增加 AWQ-4bit；
2. 补 InterCode-Python 固定 50 题 FP16 对照，作为执行反馈补充实验；
3. 在 AWQ 结果稳定后，对失败迁移题目做代码类型和编辑行为分析；
4. debug-gym 仅保留为工具协议退化案例，不继续做主 benchmark。

## 目录

```text
量化Agent实验/
├── benchmarks/    # benchmark 源码与任务清单（第三方源码 gitignore，仅 manifests/ 入版本）
├── configs/       # 实验配置（InterCode Dockerfile 等）
├── docs/          # 进度 / 结果 / 方案 / 清单文档
├── outputs/       # 原始轨迹与逐题结果
├── scripts/       # 服务、运行和分析脚本
├── 调研/          # benchmark 与相关工作调研
└── 论文/          # 论文材料
```
