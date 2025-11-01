#!/bin/bash
# Phase 0 测试脚本

echo "========================================="
echo "OC群像剧场系统 - Phase 0 测试"
echo "========================================="
echo ""

# 测试后端
echo "1. 测试后端代码语法..."
cd backend
python3 -m py_compile main.py models.py
if [ $? -eq 0 ]; then
    echo "✅ 后端代码语法检查通过"
else
    echo "❌ 后端代码语法错误"
    exit 1
fi

echo ""
echo "2. 检查后端依赖..."
if python3 -c "import fastapi" 2>/dev/null; then
    echo "✅ FastAPI已安装"
else
    echo "⚠️  FastAPI未安装，请运行: cd backend && pip install -r requirements.txt"
fi

echo ""
echo "3. 检查前端依赖..."
cd ../frontend
if [ -d "node_modules" ]; then
    echo "✅ 前端依赖已安装"
else
    echo "⚠️  前端依赖未安装，请运行: cd frontend && npm install"
fi

echo ""
echo "========================================="
echo "Phase 0 测试完成"
echo "========================================="
echo ""
echo "下一步:"
echo "1. 安装后端依赖: cd backend && pip install -r requirements.txt"
echo "2. 安装前端依赖: cd frontend && npm install"
echo "3. 启动后端: cd backend && python main.py"
echo "4. 启动前端: cd frontend && npm start"

