# R0：基线快照

日期 2026-10-17。当前项目使用 Python 3.13.6，本地 Windows；原有大量未提交修改保留。正式服务 127.0.0.1:9890 未运行；本次评测使用隔离副本，不借用正式实例。

全量命令：`.\.venv\Scripts\python.exe -X utf8 -m unittest discover -s tests`。**293 项通过，40.349 秒，退出码 0**。完整日志：`artifacts/eval/campaign-20261017/round-00/baseline.log`。

配置只读核对：路由 active，千问 qwen3.7-flash 已配置；DeepSeek Flash/Pro 复用主凭据；Jev 开启并有凭据。该检查不代表供应商实时可用性，R3 才进行真实请求。可选 ONNX embedding 未配置的日志保留，它不影响本次 BM25/工具流程。

修改前源码 SHA256 清单保存在 R1 的 `manifest.json`，冻结题集在 `frozen-dataset.json`。R0 到 R1 之间仅新增评测脚本和文档，没有改动产品逻辑。
