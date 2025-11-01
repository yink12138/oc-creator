#!/bin/bash
# 启动前端服务脚本

echo "========================================="
echo "启动 OC群像剧场系统 前端服务"
echo "========================================="
echo ""

# 切换到项目目录
cd "$(dirname "$0")/frontend"

# 检查node_modules是否存在
if [ ! -d "node_modules" ]; then
    echo "⚠️  检测到依赖未安装，正在安装..."
    npm install
    echo ""
fi

echo "当前目录: $(pwd)"
echo ""
echo "正在启动前端服务..."
echo "服务将在 http://localhost:3000 启动"
echo ""
echo "按 Ctrl+C 停止服务"
echo ""

# 启动前端服务
npm start

