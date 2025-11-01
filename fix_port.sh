#!/bin/bash
# 修复端口占用问题的脚本

echo "检查8000端口占用情况..."
PID=$(lsof -ti:8000)

if [ -z "$PID" ]; then
    echo "✅ 8000端口未被占用"
    exit 0
fi

echo "发现进程占用8000端口: PID=$PID"
echo ""
read -p "是否要终止该进程? (y/n): " answer

if [ "$answer" = "y" ] || [ "$answer" = "Y" ]; then
    kill $PID
    sleep 1
    
    # 检查是否成功终止
    if lsof -ti:8000 > /dev/null 2>&1; then
        echo "⚠️  进程仍在运行，尝试强制终止..."
        kill -9 $PID
        sleep 1
    fi
    
    if lsof -ti:8000 > /dev/null 2>&1; then
        echo "❌ 无法终止进程，请手动处理"
    else
        echo "✅ 进程已终止，端口已释放"
        echo ""
        echo "现在可以重新启动后端服务："
        echo "  cd backend && source venv/bin/activate && uvicorn main:app --host 0.0.0.0 --port 8000 --reload"
    fi
else
    echo "未终止进程"
    echo ""
    echo "你可以："
    echo "1. 手动终止进程: kill $PID"
    echo "2. 或使用其他端口启动（需要修改代码）"
fi

