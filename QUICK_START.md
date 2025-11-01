# 快速启动指南

## 📍 重要：请确保在正确的目录

**项目路径**: `/Users/ouyanglynn/Desktop/VibeCoding/Test251101-1`

## 🚀 方式一：使用脚本（推荐）

### 安装前端依赖
```bash
cd /Users/ouyanglynn/Desktop/VibeCoding/Test251101-1
./install_frontend.sh
```

## 🚀 方式二：手动命令

### 1. 先修复npm权限（如果需要）

```bash
sudo chown -R 501:20 "/Users/ouyanglynn/.npm"
```

### 2. 安装前端依赖

```bash
cd /Users/ouyanglynn/Desktop/VibeCoding/Test251101-1/frontend
npm install
```

### 3. 配置API Key

```bash
cd /Users/ouyanglynn/Desktop/VibeCoding/Test251101-1/backend
# 如果.env文件不存在，创建它
cp env.example .env
# 然后编辑.env文件，填入你的OpenAI API Key
nano .env  # 或使用你喜欢的编辑器
```

### 4. 启动后端服务

```bash
cd /Users/ouyanglynn/Desktop/VibeCoding/Test251101-1/backend
source venv/bin/activate
python main.py
```

后端将在 http://localhost:8000 启动

### 5. 启动前端服务（新开一个终端窗口）

```bash
cd /Users/ouyanglynn/Desktop/VibeCoding/Test251101-1/frontend
npm start
```

前端将在 http://localhost:3000 启动

## ✅ 验证

- 后端: 访问 http://localhost:8000/docs 应该能看到Swagger文档
- 前端: 访问 http://localhost:3000 应该能看到游戏风格的界面

## 🔧 常见问题

**问题**: `cd: no such file or directory: frontend`
**解决**: 确保你在项目根目录 `/Users/ouyanglynn/Desktop/VibeCoding/Test251101-1`

**问题**: npm权限错误
**解决**: 运行 `sudo chown -R 501:20 "/Users/ouyanglynn/.npm"`

**问题**: 找不到.env文件
**解决**: 从 `backend/env.example` 复制: `cp backend/env.example backend/.env`

