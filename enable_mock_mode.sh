#!/bin/bash
# 启用模拟模式脚本

echo "========================================="
echo "启用模拟模式"
echo "========================================="
echo ""

cd "$(dirname "$0")/backend"

# 检查.env文件是否存在
if [ ! -f ".env" ]; then
    echo "⚠️  .env文件不存在，从env.example创建..."
    cp env.example .env
    echo "✅ .env文件已创建"
    echo ""
fi

# 检查是否已经有USE_MOCK_MODE配置
if grep -q "USE_MOCK_MODE" .env; then
    echo "📝 更新USE_MOCK_MODE配置..."
    if [[ "$OSTYPE" == "darwin"* ]]; then
        # macOS
        sed -i '' 's/^USE_MOCK_MODE=.*/USE_MOCK_MODE=true/' .env
    else
        # Linux
        sed -i 's/^USE_MOCK_MODE=.*/USE_MOCK_MODE=true/' .env
    fi
else
    echo "➕ 添加USE_MOCK_MODE配置..."
    echo "" >> .env
    echo "# 模拟模式设置（true=使用模拟数据，不调用API；false=使用真实API）" >> .env
    echo "USE_MOCK_MODE=true" >> .env
fi

echo ""
echo "✅ 模拟模式已启用！"
echo ""
echo "配置内容："
grep -E "USE_MOCK_MODE|OPENAI_API_KEY" .env | head -3
echo ""
echo "========================================="
echo "下一步："
echo "1. 如果后端服务正在运行，需要重启（Ctrl+C停止，然后重新启动）"
echo "2. 重新启动命令："
echo "   cd backend && source venv/bin/activate && uvicorn main:app --host 0.0.0.0 --port 8000 --reload"
echo "========================================="

