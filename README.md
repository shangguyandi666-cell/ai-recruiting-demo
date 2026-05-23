# AI 求职招聘双边匹配系统 Demo

本项目是一个本地运行的 Streamlit 演示应用，使用预置模拟数据，不调用外部 API。

## 方式一：直接双击启动

Windows 用户可以双击：

```text
run_app.bat
```

脚本会自动使用项目内的 `.venv`，如果没有 `.venv`，会尝试创建虚拟环境并安装依赖。

## 方式二：命令行启动

```bash
pip install -r requirements.txt
python -m streamlit run BS.py
```

浏览器打开终端显示的地址，通常是：

```text
http://localhost:8501
```

## 公网访问

如果要让任何人用电脑或手机打开，请部署成公网 Web App。

推荐使用 Streamlit Community Cloud：

```text
https://share.streamlit.io
```

部署入口文件选择：

```text
BS.py
```

详细步骤见：

```text
DEPLOY.md
```

## 可选：打包为 exe

在本机已安装 Python 的情况下，运行：

```text
build_exe.bat
```

生成结果会放在：

```text
dist\AI-Recruiting-Demo\
```

说明：Streamlit 本质是 Web 应用，exe 版本仍会在本地启动服务并打开浏览器。

## 演示说明

本 Demo 使用模拟数据，仅用于比赛演示。
