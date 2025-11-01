#!/bin/bash
# 直接方式：通过命令行参数设置API Key

if [ -z "$1" ]; then
    echo "用法: ./setup_api_key_direct.sh YOUR_API_KEY"
    echo ""
    echo "示例:"
    echo "  ./setup_api_key_direct.sh sk-proj-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
    exit 1
fi

API_KEY="$1"

cd "$(dirname "$0")"

# 检查.env文件是否存在
if [ ! -f ".env" ]; then
    echo "创建.env文件..."
    cp env.example .env
fi

# 备份
cp .env .env.bak

# 替换
if [[ "$OSTYPE" == "darwin"* ]]; then
    # macOS
    sed -i '' "s|OPENAI_API_KEY=.*|OPENAI_API_KEY=$API_KEY|" .env
else
    # Linux
    sed -i "s|OPENAI_API_KEY=.*|OPENAI_API_KEY=$API_KEY|" .env
fi

echo "✅ API Key 已配置！"
echo ""
echo "验证配置:"
source venv/bin/activate 2>/dev/null || echo "(虚拟环境未激活，跳过)"
python verify_api_key.py 2>/dev/null || echo "请运行: source venv/bin/activate && python verify_api_key.py"

