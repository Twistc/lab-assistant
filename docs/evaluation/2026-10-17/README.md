# Lab Assistant 多轮评测档案

日期：2026-10-17。开发者：lxy。当前本地代码为依据，全部写入实验在隔离副本或临时数据库中执行。

先读 [评测结论与面试讲解](SUMMARY.md)，再根据追问进入各轮记录：

| 文档 | 内容 |
|---|---|
| [PLAN](PLAN.md) | 预注册题集、基线、指标、重复、预算及 R5 追加理由 |
| [R0](ROUND-00.md) | 源码/环境与 293 项原始回归 |
| [R1](ROUND-01.md) | 四类确定性机制对照，保留最初失败 |
| [R2](ROUND-02.md) | 明确上下界解析修复、同组/预留组和故障注入 |
| [R3](ROUND-03.md) | 64 次真实主聊天/研究配对结果，含负结果 |
| [R4](ROUND-04.md) | 否定条件、审阅协议和评分器修复，4 次真实定向复测 |
| [R5](ROUND-05.md) | 流式 usage 结算修复、完整路由复测与最终回归 |
| [PROGRESS](PROGRESS.md) | 完成状态、可接续工作和未验证边界 |

原始材料：[实验根目录](../../../artifacts/eval/campaign-20261017/)、[自动汇总表](../../../artifacts/eval/campaign-20261017/TABLES.md)、[机器可读汇总](../../../artifacts/eval/campaign-20261017/aggregate.json)。

## 怎么找到一条结论的证据

1. 先找到其轮次、题目 ID 和分母；不要把多次重复说成多个独立题目。
2. 查看 manifest 的源码 SHA256、脱敏配置、预算及冻结题集 hash，再看 schedule。
3. 机制实验逐例见 cases.jsonl；真实任务逐例目录里有 input/result、run 或 task、执行日志、实际产物。
4. 对比最终客观检查与系统状态。`done`、文件可读、契约通过、模型审阅通过不是同一个概念。
5. 若分数修正，查看 rescored-v3.json 的变化与文件 hash；原始 result/summary 未覆盖。
6. 若涉及 Token，先检查 usage 是否完整。预算账本含估算时不能冒充提供方实测；费用缺报价时记未知。

## 复现入口

```powershell
# 在项目根目录执行；输出目录需未存在。
.\.venv\Scripts\python.exe -X utf8 scripts/eval_feature_matrix.py --output artifacts/eval/new-mechanism
.\.venv\Scripts\python.exe -X utf8 scripts/eval_feature_matrix.py --output artifacts/eval/new-holdout --split holdout --suites contracts
.\.venv\Scripts\python.exe -X utf8 scripts/eval_regression_round.py --output artifacts/eval/new-regression

# 以下命令会调用已配置模型。预算限制是估算与实测共用的软停止边界。
.\.venv\Scripts\python.exe -X utf8 scripts/eval_live_matrix.py --live --suite routing --output artifacts/eval/new-routing --token-limit 1000000
.\.venv\Scripts\python.exe -X utf8 scripts/eval_live_matrix.py --live --suite research --output artifacts/eval/new-research --token-limit 1250000

# 只读取本次已保存结果，不产生模型费用。
.\.venv\Scripts\python.exe -X utf8 scripts/eval_campaign_report.py
```

前置依赖为项目虚拟环境、requirements-dev 中的测试依赖与本机 Edge。真实运行还需要本地模型配置；评测脚本不提供或公开凭据。没有更新公网部署。复杂真实联网报告、生产并发、用户满意度、模型事实正确率和 GEPA/经验学习的端到端增益仍需专门评测。
