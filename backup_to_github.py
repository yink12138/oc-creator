#!/usr/bin/env python3
"""
GitHub 自动备份脚本 (Python版本)
支持交互式输入和命令行参数
"""

import subprocess
import sys
import os
from datetime import datetime
from pathlib import Path
import argparse

# 颜色支持
class Colors:
    RED = '\033[0;31m'
    GREEN = '\033[0;32m'
    YELLOW = '\033[1;33m'
    BLUE = '\033[0;34m'
    NC = '\033[0m'  # No Color

def print_colored(text, color=Colors.NC):
    """打印彩色文本"""
    print(f"{color}{text}{Colors.NC}")

def print_section(text):
    """打印分节线"""
    print(f"{Colors.YELLOW}{'━' * 50}{Colors.NC}")
    print(f"{Colors.GREEN}{text}{Colors.NC}")
    print(f"{Colors.YELLOW}{'━' * 50}{Colors.NC}")

def run_command(command, check=True, capture_output=False):
    """执行 shell 命令"""
    try:
        result = subprocess.run(
            command,
            shell=True,
            check=check,
            capture_output=capture_output,
            text=True
        )
        return result.stdout.strip() if capture_output else None
    except subprocess.CalledProcessError as e:
        if check:
            print_colored(f"命令执行失败: {command}", Colors.RED)
            print_colored(str(e), Colors.RED)
            sys.exit(1)
        return None

def check_git_repo():
    """检查是否为 Git 仓库，如果不是则初始化"""
    if not Path('.git').exists():
        print_colored("错误: 当前目录不是 Git 仓库", Colors.RED)
        print("正在初始化 Git 仓库...")
        
        run_command('git init')
        
        print()
        print_colored("⚠️  请配置 Git 用户信息：", Colors.YELLOW)
        username = input("请输入您的 GitHub 用户名: ")
        email = input("请输入您的邮箱: ")
        
        run_command(f'git config user.name "{username}"')
        run_command(f'git config user.email "{email}"')
        
        print_colored("✓ Git 配置完成", Colors.GREEN)
        return False
    return True

def setup_remote():
    """配置远程仓库"""
    remote_url = run_command('git remote get-url origin', check=False, capture_output=True)
    
    if not remote_url:
        print_colored("⚠️  未检测到远程仓库配置", Colors.YELLOW)
        print("请提供您的 GitHub 仓库信息：")
        github_user = input("GitHub 用户名: ")
        repo_name = input("仓库名称 (或留空使用当前目录名): ").strip()
        
        if not repo_name:
            repo_name = Path.cwd().name
        
        remote_url = f"https://github.com/{github_user}/{repo_name}.git"
        
        print(f"\n是否已在 GitHub 上创建仓库 {repo_name}？(y/n)")
        if input("> ").lower() != 'y':
            print()
            print("请先访问以下链接创建仓库：")
            print_colored("https://github.com/new", Colors.GREEN)
            print()
            input("创建完成后按回车继续...")
        
        print("添加远程仓库...")
        run_command(f'git remote add origin {remote_url}')
        print_colored("✓ 远程仓库配置完成", Colors.GREEN)
    
    return remote_url

def get_git_config(key):
    """获取 Git 配置"""
    result = run_command(f'git config --get {key}', check=False, capture_output=True)
    return result if result else None

def has_changes():
    """检查是否有未提交的更改"""
    run_command('git add .')
    
    # 检查暂存区是否有更改
    diff_result = run_command('git diff --staged', check=False, capture_output=True)
    if diff_result:
        return True
    
    # 检查工作区是否有更改
    diff_result = run_command('git diff', check=False, capture_output=True)
    return bool(diff_result)

def backup_project(custom_tag=""):
    """执行备份操作"""
    # 检查并初始化 Git
    is_git = check_git_repo()
    
    # 配置远程
    remote_url = setup_remote()
    
    # 生成备份标签
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    branch_name = f"backup_{timestamp}"
    
    if custom_tag:
        branch_name = f"{branch_name}_{custom_tag}"
    
    print()
    print_section("开始备份到 GitHub")
    print(f"分支名称: {Colors.BLUE}{branch_name}{Colors.NC}")
    print(f"时间戳: {timestamp}")
    if custom_tag:
        print(f"自定义标签: {Colors.BLUE}{custom_tag}{Colors.NC}")
    print()
    
    # 检查是否有更改
    if not has_changes():
        print_colored("⚠️  没有检测到任何更改", Colors.YELLOW)
        print("是否仍要继续创建备份分支？(y/n)")
        if input("> ").lower() != 'y':
            print("备份已取消")
            return
    
    # 创建提交
    print("📦 添加文件到暂存区...")
    run_command('git add .')
    
    print("💾 创建提交...")
    commit_msg = f"备份: {timestamp}"
    if custom_tag:
        commit_msg = f"{commit_msg} - {custom_tag}"
    
    # 尝试提交
    result = run_command(f'git commit -m "{commit_msg}"', check=False)
    if result is None:
        print_colored("错误: 提交失败", Colors.RED)
        print("这通常意味着没有需要提交的更改")
        return
    
    # 创建并切换到备份分支
    print("🌿 创建备份分支...")
    current_branch = get_git_config('init.defaultBranch') or 'main'
    run_command(f'git checkout -b {branch_name}', check=False)
    
    # 推送分支到远程
    print("🚀 推送分支到 GitHub...")
    push_result = run_command(f'git push -u origin {branch_name}', check=False)
    
    if push_result is not None:
        print()
        print_section("✓ 备份成功完成！")
        print()
        print("备份信息：")
        print(f"  分支: {branch_name}")
        print(f"  时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        if custom_tag:
            print(f"  标签: {custom_tag}")
        print()
        print(f"查看备份: {remote_url}/tree/{branch_name}")
    else:
        print()
        print_section("✗ 推送失败")
        print()
        print("可能的原因：")
        print("1. GitHub 认证失败（需要配置 Personal Access Token）")
        print("2. 网络连接问题")
        print("3. 仓库权限问题")
        print()
        print_colored("提示: 请确保已配置 GitHub 认证", Colors.YELLOW)
    
    # 切换回主分支
    print("🔄 切换回主分支...")
    run_command(f'git checkout {current_branch}', check=False)
    
    print()
    print_colored("备份流程完成！", Colors.GREEN)

def main():
    parser = argparse.ArgumentParser(
        description='将项目备份到 GitHub，自动创建带时间戳的分支'
    )
    parser.add_argument(
        'tag',
        nargs='?',
        help='自定义标签，将添加到分支名称'
    )
    
    args = parser.parse_args()
    
    # 获取当前工作目录
    if not Path.cwd().exists():
        print_colored("错误: 当前目录不存在", Colors.RED)
        sys.exit(1)
    
    print_colored("GitHub 自动备份工具", Colors.GREEN)
    print_colored("=" * 50, Colors.YELLOW)
    print()
    
    # 执行备份
    backup_project(args.tag if args.tag else "")

if __name__ == "__main__":
    main()

