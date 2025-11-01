# Phase 0 配置说明

## ✅ 已完成的工作

1. ✅ 项目基础结构创建（前后端分离）
2. ✅ 后端依赖安装完成（FastAPI、LangChain等）
3. ✅ 数据模型创建（World、Character、Event）
4. ✅ 前端UI更新为游戏风格

## ⚠️ 需要手动配置的事项

### 1. 修复npm权限问题（前端依赖安装）

如果遇到npm权限错误，请运行：

```bash
sudo chown -R 501:20 "/Users/ouyanglynn/.npm"
```

然后安装前端依赖：

```bash
cd frontend
npm install
```

### 2. 配置OpenAI API Key

**重要**：需要配置你的OpenAI API Key才能使用AI功能。

编辑 `backend/.env` 文件（如果不存在，从 `backend/env.example` 复制）：

```bash
cd backend
cp env.example .env
# 然后编辑 .env 文件，将 your_openai_api_key_here 替换为你的实际API Key
```

或者直接在 `backend/.env` 文件中设置：

```
OPENAI_API_KEY=sk-your-actual-api-key-here
```

## 🧪 测试服务启动

### 测试后端服务

```bash
cd backend
source venv/bin/activate  # Windows: venv\Scripts\activate
python main.py
```

或者：

```bash
cd backend
source venv/bin/activate
uvicorn main:app --reload
```

后端应该会在 http://localhost:8000 启动

访问 http://localhost:8000/docs 可以看到Swagger API文档

### 测试前端服务

```bash
cd frontend
npm start
```

前端应该会在 http://localhost:3000 启动

## 📋 Phase 0 验收标准

- [x] 项目结构创建完成
- [x] requirements.txt和package.json配置完成
- [ ] 前后端服务可以启动（需要你先配置API Key和修复npm权限）

## 🎨 UI风格说明

前端已配置为**游戏风格**：
- 深色背景（黑色渐变）
- 紫色/金色主题色
- 垂直时间轴布局
- 戏剧化的视觉效果

## 下一步

配置完成后，告诉我：
1. npm权限是否已修复
2. API Key是否已配置
3. 前后端服务是否都能启动

然后我们就可以继续 Phase 1：MVP-1.1 世界初始化和角色创建！

