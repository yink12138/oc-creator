#!/bin/bash
# 前端依赖安装脚本

echo "========================================="
echo "安装前端依赖"
echo "========================================="

# 切换到项目根目录
cd "$(dirname "$0")"

# 检查frontend目录是否存在
if [ ! -d "frontend" ]; then
    echo "❌ 错误: frontend目录不存在"
    echo "当前目录: $(pwd)"
    exit 1
fi

echo "当前目录: $(pwd)"
echo ""

# 进入frontend目录
cd frontend

echo "正在安装前端依赖..."
echo ""

# 安装依赖
npm install

if [ $? -eq 0 ]; then
    echo ""
    echo "✅ 前端依赖安装成功！"
    echo ""
    echo "下一步: 运行 npm start 启动前端服务"
else
    echo ""
    echo "❌ 前端依赖安装失败"
    echo ""
    echo "如果遇到权限问题，请先运行:"
    echo "  sudo chown -R 501:20 \"/Users/ouyanglynn/.npm\""
    exit 1
fi

