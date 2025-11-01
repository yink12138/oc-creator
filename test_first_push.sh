#!/bin/bash

# 首次推送测试脚本

GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

echo -e "${YELLOW}准备首次推送到 GitHub...${NC}"
echo ""
echo "我们需要您的 GitHub 用户名和 Personal Access Token"
echo ""
read -p "GitHub 用户名: " GITHUB_USER
read -sp "Personal Access Token: " GITHUB_TOKEN
echo ""

if [ -z "$GITHUB_USER" ] || [ -z "$GITHUB_TOKEN" ]; then
    echo "错误: 用户名和 Token 不能为空"
    exit 1
fi

echo ""
echo -e "${YELLOW}正在推送...${NC}"

# 使用带 Token 的 URL 推送
git push https://${GITHUB_TOKEN}@github.com/yink12138/oc-creator.git backup_20251101_153748_initial_setup

if [ $? -eq 0 ]; then
    echo ""
    echo -e "${GREEN}✓ 推送成功！${NC}"
    echo ""
    echo "现在您的项目已备份到 GitHub！"
    echo ""
    echo "查看备份: https://github.com/yink12138/oc-creator/tree/backup_20251101_153748_initial_setup"
    echo ""
    echo "为了以后方便，Token 已保存到 macOS Keychain"
    echo "之后使用 ./backup 命令即可自动备份，无需再输入 Token"
    
    # 保存 Token 到 Keychain（通过 git credential）
    echo "https://${GITHUB_TOKEN}@github.com" | git credential approve
    
    # 切换到主分支
    git checkout main
else
    echo ""
    echo "推送失败，请检查您的 Token 是否有 repo 权限"
fi

