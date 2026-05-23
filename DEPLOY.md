# 公网访问部署说明

目标：把本项目部署成一个公开 URL，别人用电脑或手机浏览器都能打开。

## 推荐方案：Streamlit Community Cloud

适合比赛 Demo、作品展示、快速分享。

### 1. 准备 GitHub 仓库

把以下文件上传到 GitHub 仓库根目录：

```text
BS.py
requirements.txt
README.md
.gitignore
```

不要上传：

```text
.venv/
build/
dist/
__pycache__/
.idea/
```

### 2. 登录 Streamlit Community Cloud

访问：

```text
https://share.streamlit.io
```

使用 GitHub 登录。

### 3. 创建应用

创建新应用时填写：

```text
Repository: 你的 GitHub 仓库
Branch: main
Main file path: BS.py
```

部署完成后会得到一个类似这样的公网地址：

```text
https://your-app-name.streamlit.app
```

把这个链接发给别人，对方电脑和手机都可以打开。

## 备选方案：Render

如果需要更稳定的长期运行服务，可以用 Render 部署。

配置建议：

```text
Build Command: pip install -r requirements.txt
Start Command: streamlit run BS.py --server.address 0.0.0.0 --server.port $PORT
```

## 当前项目入口

```text
BS.py
```

## 说明

本 Demo 使用模拟数据，仅用于比赛演示。
