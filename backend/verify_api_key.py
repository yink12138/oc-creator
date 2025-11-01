#!/usr/bin/env python3
"""
验证 OpenAI API Key 配置
"""
import os
from pathlib import Path
from dotenv import load_dotenv

# 加载.env文件
env_path = Path(__file__).parent / '.env'
load_dotenv(env_path)

def verify_api_key():
    """验证API Key配置"""
    api_key = os.getenv('OPENAI_API_KEY')
    
    print("=" * 50)
    print("OpenAI API Key 配置验证")
    print("=" * 50)
    print()
    
    if not api_key:
        print("❌ 错误: 未找到 OPENAI_API_KEY")
        print()
        print("请检查:")
        print("1. .env 文件是否存在")
        print("2. .env 文件中是否有 OPENAI_API_KEY=... 这一行")
        print("3. 文件路径: backend/.env")
        return False
    
    if api_key == 'your_openai_api_key_here':
        print("❌ 错误: API Key 仍然是默认值")
        print()
        print("请将 .env 文件中的:")
        print("  OPENAI_API_KEY=your_openai_api_key_here")
        print()
        print("替换为你的实际 API Key:")
        print("  OPENAI_API_KEY=sk-your-actual-api-key")
        return False
    
    if not api_key.startswith('sk-'):
        print("⚠️  警告: API Key 格式可能不正确")
        print(f"   当前值以: {api_key[:3]}... 开头")
        print("   OpenAI API Key 通常以 'sk-' 开头")
        print()
        response = input("是否继续? (y/n): ")
        if response.lower() != 'y':
            return False
    
    # 显示部分key（安全起见）
    if len(api_key) > 10:
        masked_key = api_key[:7] + '*' * (len(api_key) - 10) + api_key[-3:]
        print(f"✅ API Key 已配置: {masked_key}")
    else:
        print(f"⚠️  API Key 长度异常: {len(api_key)} 字符")
    
    print()
    print("=" * 50)
    print("✅ 配置验证通过！")
    print("=" * 50)
    print()
    print("下一步:")
    print("1. 启动后端服务: python main.py")
    print("2. 确认服务正常启动")
    print("3. 然后告诉我，我们继续 Phase 1 开发！")
    
    return True

if __name__ == '__main__':
    success = verify_api_key()
    exit(0 if success else 1)

