# Lab Assistant

由 lxy 持续改造和维护的个人 Agent 应用，支持长期记忆、角色协作、持久化任务 DAG、文件交付和资料研究。Python 标准库 HTTP 服务 + SQLite + 原生 HTML/CSS/JavaScript，无需另装数据库。

## 在另一台 Windows 电脑启动

先安装 **Python 3.13**（勾选 Add Python to PATH）和 Git。也可以在 GitHub 的 Code 菜单下载 ZIP 并解压。

```powershell
git clone https://github.com/Twistc/lab-assistant.git
cd lab-assistant
.\setup.bat
```

安装完成后，编辑新生成的 `model_config.json`：填写自己的 `api_key`；`model` 填写你的模型服务实际支持的名称，`base_url` 填写对应 API 地址。默认模板使用 DeepSeek。然后：

```powershell
.\start.bat
```

浏览器打开 <http://127.0.0.1:9890>。以后直接双击 `start.bat`。端口被占用时可运行 `.venv\Scripts\python.exe app.py --port 9891 --open`。

## Linux / macOS

安装 Python 3.13 和 Git，下载后在项目目录运行 `bash setup.sh`，编辑 `model_config.json`，再运行 `bash start.sh`。Debian/Ubuntu 可能需要先安装 `python3-venv`。支持 Python 3.11+，锁定依赖以 Python 3.13 验证为准。

## Docker 方式

安装 Docker Desktop（Linux containers）或 Docker Engine + Compose v2。在项目根目录复制 `.env.example` 为 `.env`，填入自己的 `DEEPSEEK_API_KEY`，然后：

```bash
docker compose up -d --build --wait
```

打开 <http://127.0.0.1:9890>。可在应用设置中调整模型名称。聊天和文件在 `lab-data` 卷，模型及预算配置在 `lab-config` 卷；重建容器保留数据。`.env` 的环境变量在启动时生效，变更后重新执行 `docker compose up -d`。

默认仅绑定本机回环地址，是个人开发环境。容器中的文件工具操作容器工作区。本机工具要访问宿主文件时，优先使用上面的 Python 启动方式。共享访问模式与其边界见 [共享部署说明](docs/code/15-shared-deployment.md)。

## 配置与数据

| 文件 | 作用 |
| --- | --- |
| `model_config.example.json` | 空白模型配置模板 |
| `personal_config.example.json` | 聊天预算 |
| `lab_config.example.json` | 研究任务预算 |
| `intelligence_config.example.json` | 可选模型路由、验收与经验设置 |
| `requirements.lock.txt` | 此次全新环境安装所用的确切依赖版本 |
| `data/` | 启动时创建的 SQLite、聊天、文件与记忆 |

仓库不含个人聊天、真实密钥、虚拟环境或旧电脑数据库。未填 API Key 时仍可启动界面、管理本地数据，模型聊天和研究生成需要有效 Key。研究检索使用 BM25；旧记忆模块的可选向量模型未打包，没有额外模型时使用现有回退逻辑。

可选 GEPA 优化依赖通过 `python -m pip install -r requirements-intelligence.txt` 安装。启动本身不执行付费模型调用，离线示例不代表真实模型质量。

## 更新与停止

本机 Python 方式：先停止服务，`git pull`，重新运行 `setup.bat` / `bash setup.sh`，再启动。安装脚本不会覆盖已有配置。

Docker 方式：`git pull` 后运行 `docker compose up -d --build --wait`。停止用 `docker compose down`；不要添加 `-v`，除非明确要删除自己的全部容器数据。备份前停止应用，再备份 `data/` 和本地配置，或 Docker 的两个数据卷。

## 验证与源码说明

```bash
python -m pip install -r requirements-dev.txt
python -m unittest discover -s tests -q
node --test tests/chat_identity.test.js tests/money.test.js
```

GitHub Actions 会在全新 Linux 环境安装依赖、运行回归测试并启动 Docker 容器。任务记录见仓库 Actions 页；付费模型生成需要自行配置 Key，自动检查不会上传或使用个人凭据。

- [架构与模块](docs/TECHNICAL.md)
- [源码技术手册](docs/code/README.md)
- [评测记录与范围](docs/EVALUATION.md)

历史文档中的本机评测结果、目录和旧的服务器部署记录仅作为开发记录；新电脑以本 README 的启动方法为准。
