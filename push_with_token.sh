#!/bin/bash

# 带 Token 推送脚本
# 使用方法: ./push_with_token.sh

echo "请输入您的 GitHub 用户名:"
read GITHUB_USERNAME

echo "请输入您的 Personal Access Token:"
read GITHUB_TOKEN

# 使用 Token 推送到远程
git push https://${GITHUB_TOKEN}@github.com/yink12138/oc-creator.git backup_20251101_153748_initial_setup

