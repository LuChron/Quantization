# 量化代码 Agent 实验

研究主题：量化对软件工程代码 Agent 最终正确性、交互过程和工具使用稳定性的影响。

## 当前状态

已完成 Aider 旧版代码编辑 benchmark 全部 133 题的 FP16、GPTQ-Int4 和 AWQ-Int4 正式对照。

当前结果的用途如下：

| 实验 | 结果 | 定位 |
| --- | --- | --- |
| InterCode-Python 固定 50 题 | 7B GPTQ：首轮 44%，三轮 46% | 有效难度门禁，待补 FP16 |
| ConvCodeWorld 20 题首轮 | 7B FP16/GPTQ 均为 50% | 链路检查，不是完整 ConvCodeWorld 实验 |
| debug-gym 20 题 | 7B FP16 10%，GPTQ 0% | 工具协议失配诊断，不作为量化结论 |
| Aider 固定 20 题 | FP16 55%/60%，GPTQ 55%/70% | 早期难度门禁，不作为最终量化结论 |
| Aider 全部 133 题 | FP16 51.9%/60.9%，GPTQ 46.6%/55.6%，AWQ 48.9%/52.6% | AWQ 首次接近 FP16，但两次内通过率低 8.3 pp，`p=0.0074`；第二次恢复仅 5 题 |

debug-gym 轨迹中约 82%～91% 的步骤是空工具响应。该组 debug-gym 运行与 Aider 旧版 133 题的任务、Agent 和编辑协议均不同，不与 Aider 公开结果横向比较。后续完成的 Aider 133 题实验使用了固定的官方旧版 harness 和 Exercism 数据提交。

完整审计、benchmark 筛选依据和下一步门禁见：

- [实验审计与下一步方案_2026-08-16.md](./docs/实验审计与下一步方案_2026-08-16.md)
- [Aider基准门禁实验结果_2026-08-17.md](./docs/Aider基准门禁实验结果_2026-08-17.md)
- [Aider全量133题_FP16_GPTQ_AWQ实验结果_2026-08-18.md](./docs/Aider全量133题_FP16_GPTQ_AWQ实验结果_2026-08-18.md)
- [研究方向与下一步实验方案.md](./docs/研究方向与下一步实验方案.md)
- [权重与数据下载清单.md](./docs/权重与数据下载清单.md)

## 下一步

1. 对 FP16/GPTQ/AWQ 失败迁移题做编辑行为分类，重点分析 AWQ 的第二次修复退化；
2. 实现 Top-K、Energy、KL/JS 和 ERank 最小诊断实验；
3. 补 InterCode-Python 固定 50 题 FP16 对照，作为执行反馈补充；
4. 实现反馈感知层敏感度与混合精度 EditQ 原型；
5. 再扩展 BitsAndBytes、GGUF，并对 QuIP#/AQLM 做兼容性门禁。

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
