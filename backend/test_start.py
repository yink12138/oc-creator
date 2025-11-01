#!/usr/bin/env python3
"""
快速测试后端服务是否能正常启动
"""
import sys
import os

# 添加当前目录到路径
sys.path.insert(0, os.path.dirname(__file__))

try:
    from main import app
    print("✅ 后端代码导入成功")
    print("✅ FastAPI应用创建成功")
    print("✅ Phase 0 后端测试通过")
    print("\n可以运行以下命令启动服务:")
    print("  python main.py")
    print("  或")
    print("  uvicorn main:app --reload")
except Exception as e:
    print(f"❌ 后端测试失败: {e}")
    sys.exit(1)

