#!/bin/bash

# GitHub 自动备份脚本
# 使用方法: ./backup_to_github.sh [自定义标签]

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# 获取自定义标签（如果提供）
CUSTOM_TAG=""
if [ $# -ge 1 ]; then
    CUSTOM_TAG="$1"
fi

# 检查是否在 Git 仓库中
if [ ! -d .git ]; then
    echo -e "${RED}错误: 当前目录不是 Git 仓库${NC}"
    echo "正在初始化 Git 仓库..."
    git init
    
    echo ""
    echo -e "${YELLOW}⚠️  请配置 Git 用户信息：${NC}"
    read -p "请输入您的 GitHub 用户名: " GITHUB_USERNAME
    read -p "请输入您的邮箱: " GITHUB_EMAIL
    
    git config user.name "$GITHUB_USERNAME"
    git config user.email "$GITHUB_EMAIL"
    
    echo -e "${GREEN}✓ Git 配置完成${NC}"
fi

# 获取远程仓库 URL
REMOTE_URL=$(git remote get-url origin 2>/dev/null)

if [ -z "$REMOTE_URL" ]; then
    echo -e "${YELLOW}⚠️  未检测到远程仓库配置${NC}"
    echo "请提供您的 GitHub 仓库信息："
    read -p "GitHub 用户名: " GITHUB_USER
    read -p "仓库名称 (或留空使用默认名称): " REPO_NAME
    
    if [ -z "$REPO_NAME" ]; then
        REPO_NAME=$(basename $(pwd))
    fi
    
    REMOTE_URL="https://github.com/$GITHUB_USER/$REPO_NAME.git"
    
    echo "是否已在 GitHub 上创建仓库 $REPO_NAME？(y/n)"
    read -p "> " CREATE_REPO
    
    if [ "$CREATE_REPO" != "y" ] && [ "$CREATE_REPO" != "Y" ]; then
        echo ""
        echo "请先访问以下链接创建仓库："
        echo -e "${GREEN}https://github.com/new${NC}"
        echo ""
        read -p "创建完成后按回车继续..."
    fi
    
    echo "添加远程仓库..."
    git remote add origin "$REMOTE_URL"
    echo -e "${GREEN}✓ 远程仓库配置完成${NC}"
fi

# 生成备份标签
TIMESTAMP=$(date +"%Y%m%d_%H%M%S")
BRANCH_NAME="backup_${TIMESTAMP}"

if [ -n "$CUSTOM_TAG" ]; then
    BRANCH_NAME="${BRANCH_NAME}_${CUSTOM_TAG}"
fi

echo ""
echo -e "${YELLOW}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${GREEN}开始备份到 GitHub${NC}"
echo -e "${YELLOW}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo "分支名称: $BRANCH_NAME"
echo "时间戳: $TIMESTAMP"
[ -n "$CUSTOM_TAG" ] && echo "自定义标签: $CUSTOM_TAG"
echo ""

# 添加所有更改
echo "📦 添加文件到暂存区..."
git add .

# 检查是否有更改
if git diff --staged --quiet && git diff --quiet; then
    echo -e "${YELLOW}⚠️  没有检测到任何更改${NC}"
    echo "是否仍要继续创建备份分支？(y/n)"
    read -p "> " CONTINUE
    
    if [ "$CONTINUE" != "y" ] && [ "$CONTINUE" != "Y" ]; then
        echo "备份已取消"
        exit 0
    fi
fi

# 创建提交
echo "💾 创建提交..."
COMMIT_MSG="备份: $TIMESTAMP"
if [ -n "$CUSTOM_TAG" ]; then
    COMMIT_MSG="$COMMIT_MSG - $CUSTOM_TAG"
fi

git commit -m "$COMMIT_MSG" || {
    echo -e "${RED}错误: 提交失败${NC}"
    echo "这通常意味着没有需要提交的更改"
    exit 1
}

# 创建并切换到备份分支
echo "🌿 创建备份分支..."
git checkout -b "$BRANCH_NAME" 2>/dev/null || git checkout "$BRANCH_NAME"

# 推送分支到远程
echo "🚀 推送分支到 GitHub..."
if git push -u origin "$BRANCH_NAME"; then
    echo ""
    echo -e "${GREEN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
    echo -e "${GREEN}✓ 备份成功完成！${NC}"
    echo -e "${GREEN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
    echo ""
    echo "备份信息："
    echo "  分支: $BRANCH_NAME"
    echo "  时间: $(date '+%Y-%m-%d %H:%M:%S')"
    [ -n "$CUSTOM_TAG" ] && echo "  标签: $CUSTOM_TAG"
    echo ""
    echo "查看备份: $REMOTE_URL/tree/$BRANCH_NAME"
else
    echo ""
    echo -e "${RED}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
    echo -e "${RED}✗ 推送失败${NC}"
    echo -e "${RED}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
    echo ""
    echo "可能的原因："
    echo "1. GitHub 认证失败（需要配置 Personal Access Token）"
    echo "2. 网络连接问题"
    echo "3. 仓库权限问题"
    echo ""
    echo -e "${YELLOW}提示: 切换到主分支...${NC}"
    git checkout main 2>/dev/null || git checkout master 2>/dev/null
    exit 1
fi

# 切换回主分支
CURRENT_BRANCH=$(git branch --show-current)
if [ "$CURRENT_BRANCH" != "main" ] && [ "$CURRENT_BRANCH" != "master" ]; then
    echo "🔄 切换回主分支..."
    git checkout main 2>/dev/null || git checkout master 2>/dev/null
fi

echo ""
echo -e "${GREEN}备份流程完成！${NC}"

