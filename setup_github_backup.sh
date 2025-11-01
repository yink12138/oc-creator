#!/bin/bash

# 快速设置 GitHub 备份的初始化脚本

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${GREEN}GitHub 备份快速设置向导${NC}"
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo ""

# 1. Git 配置
if ! git config user.name &> /dev/null; then
    echo -e "${YELLOW}第一步: 配置 Git 用户信息${NC}"
    read -p "请输入您的 GitHub 用户名: " GITHUB_USERNAME
    read -p "请输入您的邮箱: " GITHUB_EMAIL
    
    git config user.name "$GITHUB_USERNAME"
    git config user.email "$GITHUB_EMAIL"
    
    echo -e "${GREEN}✓ Git 用户信息配置完成${NC}"
    echo ""
fi

# 2. 检查是否已有远程仓库
if git remote | grep -q origin; then
    REMOTE_URL=$(git remote get-url origin)
    echo -e "${GREEN}✓ 已配置远程仓库: $REMOTE_URL${NC}"
    echo ""
else
    echo -e "${YELLOW}第二步: 配置远程仓库${NC}"
    read -p "请输入您的 GitHub 用户名: " GITHUB_USER
    read -p "请输入仓库名称 (留空使用当前目录名): " REPO_NAME
    
    if [ -z "$REPO_NAME" ]; then
        REPO_NAME=$(basename $(pwd))
    fi
    
    echo ""
    echo -e "${YELLOW}请确认已在 GitHub 创建仓库: ${NC}"
    echo -e "  ${BLUE}https://github.com/$GITHUB_USER/$REPO_NAME${NC}"
    read -p "是否已创建？(y/n): " CONFIRM
    
    if [ "$CONFIRM" != "y" ]; then
        echo ""
        echo "请先访问以下链接创建仓库："
        echo -e "${BLUE}https://github.com/new${NC}"
        echo ""
        read -p "创建完成后按回车继续..."
    fi
    
    # 选择使用 HTTPS 还是 SSH
    echo ""
    echo "选择连接方式："
    echo "1) HTTPS (推荐，使用 Personal Access Token)"
    echo "2) SSH (需要先配置 SSH 密钥)"
    read -p "请选择 (1/2): " CONNECTION_TYPE
    
    if [ "$CONNECTION_TYPE" = "2" ]; then
        REMOTE_URL="git@github.com:$GITHUB_USER/$REPO_NAME.git"
    else
        REMOTE_URL="https://github.com/$GITHUB_USER/$REPO_NAME.git"
    fi
    
    git remote add origin "$REMOTE_URL"
    echo -e "${GREEN}✓ 远程仓库配置完成${NC}"
    echo ""
fi

# 3. 创建初始提交
if ! git log -1 &> /dev/null; then
    echo -e "${YELLOW}第三步: 创建初始提交${NC}"
    git add .
    git commit -m "初始提交: 设置 GitHub 备份功能"
    echo -e "${GREEN}✓ 初始提交完成${NC}"
    echo ""
fi

# 4. 配置凭据助手（macOS）
echo -e "${YELLOW}第四步: 配置 Git 凭据${NC}"
echo "选择凭据存储方式："
echo "1) macOS Keychain (推荐)"
echo "2) 手动输入"
read -p "请选择 (1/2): " CRED_CHOICE

if [ "$CRED_CHOICE" = "1" ]; then
    git config --global credential.helper osxkeychain
    echo -e "${GREEN}✓ 已配置 macOS Keychain 凭据助手${NC}"
else
    echo -e "${YELLOW}⚠️  您需要在推送时手动输入凭据${NC}"
fi
echo ""

# 5. 测试推送
echo -e "${YELLOW}第五步: 测试推送${NC}"
echo "是否现在创建测试备份并推送到 GitHub？(y/n)"
read -p "> " TEST_PUSH

if [ "$TEST_PUSH" = "y" ]; then
    ./backup_to_github.sh "setup_test"
    
    if [ $? -eq 0 ]; then
        echo ""
        echo -e "${GREEN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
        echo -e "${GREEN}✓ 设置完成！备份功能已就绪${NC}"
        echo -e "${GREEN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
    else
        echo ""
        echo -e "${YELLOW}⚠️  推送失败，但配置已完成${NC}"
        echo "请检查 GitHub 认证配置"
    fi
else
    echo -e "${GREEN}✓ 配置完成！您可以稍后手动测试备份${NC}"
fi

echo ""
echo -e "${BLUE}使用方法：${NC}"
echo "  ./backup_to_github.sh              # 基础备份"
echo "  ./backup_to_github.sh '我的标签'   # 带标签的备份"
echo ""
echo "更多信息请查看: ${BLUE}GITHUB_BACKUP_GUIDE.md${NC}"
echo ""

