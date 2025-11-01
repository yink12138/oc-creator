#!/bin/bash
# 交互式API Key配置脚本

echo "========================================="
echo "OpenAI API Key 配置助手"
echo "========================================="
echo ""

cd "$(dirname "$0")"

# 检查.env文件是否存在
if [ ! -f ".env" ]; then
    echo "创建.env文件..."
    cp env.example .env
fi

echo "请输入你的 OpenAI API Key"
echo "（通常以 sk- 开头）"
echo ""
read -p "API Key: " api_key

if [ -z "$api_key" ]; then
    echo "❌ 错误: API Key 不能为空"
    exit 1
fi

# 备份原文件
cp .env .env.bak

# 使用sed替换
if [[ "$OSTYPE" == "darwin"* ]]; then
    # macOS
    sed -i '' "s|OPENAI_API_KEY=your_openai_api_key_here|OPENAI_API_KEY=$api_key|" .env
else
    # Linux
    sed -i "s|OPENAI_API_KEY=your_openai_api_key_here|OPENAI_API_KEY=$api_key|" .env
fi

echo ""
echo "✅ API Key 已配置！"
echo ""

# 验证配置
echo "验证配置..."
if grep -q "OPENAI_API_KEY=$api_key" .env; then
    # 显示部分key（安全）
    masked_key="${api_key:0:7}***${api_key: -3}"
    echo "✅ 配置成功: OPENAI_API_KEY=$masked_key"
    echo ""
    echo "备份文件已保存为: .env.bak"
    echo ""
    echo "下一步: 运行 python verify_api_key.py 进行完整验证"
else
    echo "❌ 配置失败，正在恢复备份..."
    mv .env.bak .env
    exit 1
fi

