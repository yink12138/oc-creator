#!/bin/bash
# 启动后端服务器脚本

cd "$(dirname "$0")"

# 激活虚拟环境
source venv/bin/activate

# 启动服务器
echo "========================================="
echo "启动 OC群像剧场系统 后端服务"
echo "========================================="
echo ""
echo "服务将在 http://localhost:8000 启动"
echo "API文档: http://localhost:8000/docs"
echo ""
echo "按 Ctrl+C 停止服务"
echo ""

# 使用uvicorn启动（推荐方式，无警告）
uvicorn main:app --host 0.0.0.0 --port 8000 --reload

