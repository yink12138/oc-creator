# OC群像剧场系统

一个基于AI的多角色互动叙事生成引擎。

## 项目结构

```
.
├── backend/          # FastAPI后端
├── frontend/         # React前端
└── README.md        # 项目说明
```

## 快速开始

### 后端设置

1. 进入后端目录：
```bash
cd backend
```

2. 创建虚拟环境（推荐）：
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

3. 安装依赖：
```bash
pip install -r requirements.txt
```

4. 配置环境变量：
```bash
cp .env.example .env
# 编辑.env文件，填入你的OPENAI_API_KEY
```

5. 启动后端服务：
```bash
python main.py
# 或
uvicorn main:app --reload
```

后端将在 http://localhost:8000 启动

### 前端设置

1. 进入前端目录：
```bash
cd frontend
```

2. 安装依赖：
```bash
npm install
```

3. 启动前端服务：
```bash
npm start
```

前端将在 http://localhost:3000 启动

## API文档

启动后端后，访问 http://localhost:8000/docs 查看Swagger API文档。

## 🔄 备份到 GitHub

项目支持一键备份到 GitHub，每次备份会创建带时间戳的分支。

### 首次设置

```bash
./setup_github_backup.sh
```

### 日常使用

```bash
# 基础备份
./backup_to_github.sh

# 带自定义标签的备份
./backup_to_github.sh "重要版本"
```

**详细说明：** 查看 [GitHub 备份指南](GITHUB_BACKUP_GUIDE.md) | [快速参考](BACKUP_QUICK_REFERENCE.md)

## 开发计划

详见 `oc_theater_system_prompt.md`

