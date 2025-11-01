# GitHub 自动备份配置指南

本指南将帮助您配置自动备份到 GitHub 的功能。每次备份会创建一个新的分支，包含日期时间戳和可选的自定义标签。

## 📋 目录

1. [前置要求](#前置要求)
2. [GitHub 配置](#github-配置)
3. [使用备份脚本](#使用备份脚本)
4. [常见问题](#常见问题)

---

## 🎯 前置要求

### 1. 创建 GitHub 账户和仓库

1. 访问 [GitHub](https://github.com) 注册/登录账户
2. 点击右上角的 **+** 图标 → **New repository**
3. 填写仓库信息：
   - Repository name: `oc-creator` (或您喜欢的名称)
   - Description: 可选
   - 选择 **Private** (私有仓库)
   - **不要**初始化 README
   - 点击 **Create repository**

### 2. 安装 Git

如果尚未安装 Git：

**macOS:**
```bash
brew install git
```

**验证安装:**
```bash
git --version
```

---

## 🔐 GitHub 配置

### 方法一：使用 Personal Access Token (推荐)

1. **生成 Token**
   - 访问 [GitHub Settings → Developer settings → Personal access tokens → Tokens (classic)](https://github.com/settings/tokens)
   - 点击 **Generate new token (classic)**
   - 设置 Note: `项目自动备份`
   - 选择过期时间
   - 勾选权限: **repo** (完整仓库权限)
   - 点击 **Generate token**
   - **⚠️ 重要**: 复制并保存 Token，只显示一次！

2. **配置 Git 凭据**

   **macOS:**
   ```bash
   # 将 Token 添加到 macOS Keychain
   git config --global credential.helper osxkeychain
   ```
   
   或在推送时输入：
   - 用户名: 您的 GitHub 用户名
   - 密码: 您的 Personal Access Token

### 方法二：使用 SSH 密钥

1. **生成 SSH 密钥**
   ```bash
   ssh-keygen -t ed25519 -C "your_email@example.com"
   # 按回车使用默认路径
   # 设置密码（可选，推荐）
   ```

2. **添加 SSH 密钥到 GitHub**
   ```bash
   # 复制公钥
   cat ~/.ssh/id_ed25519.pub
   ```
   - 访问 [GitHub Settings → SSH and GPG keys](https://github.com/settings/keys)
   - 点击 **New SSH key**
   - 粘贴公钥内容
   - 点击 **Add SSH key**

3. **测试连接**
   ```bash
   ssh -T git@github.com
   ```

---

## 🚀 使用备份脚本

### 方式一：Shell 脚本 (推荐)

1. **赋予执行权限**
   ```bash
   chmod +x backup_to_github.sh
   ```

2. **首次运行（自动配置）**
   ```bash
   ./backup_to_github.sh
   ```
   
   脚本会引导您完成：
   - Git 初始化（如果需要）
   - 配置用户名和邮箱
   - 添加远程仓库
   - 创建首次备份

3. **后续使用**

   **基础备份（自动添加时间戳）:**
   ```bash
   ./backup_to_github.sh
   ```
   
   **带自定义标签的备份:**
   ```bash
   ./backup_to_github.sh "v1.0_before_refactor"
   ```
   
   这将创建分支: `backup_20250101_143022_v1.0_before_refactor`

### 方式二：Python 脚本

1. **赋予执行权限**
   ```bash
   chmod +x backup_to_github.py
   ```

2. **首次运行**
   ```bash
   python3 backup_to_github.py
   ```

3. **带标签运行**
   ```bash
   python3 backup_to_github.py "重要里程碑"
   ```

---

## 📝 备份流程说明

每次备份脚本会：

1. ✅ **检查 Git 仓库** - 自动初始化（如需要）
2. ✅ **配置远程** - 添加 GitHub 仓库（如需要）
3. ✅ **生成分支名** - `backup_YYYYMMDD_HHMMSS[_标签]`
4. ✅ **添加所有文件** - 包括新的和修改的文件
5. ✅ **创建提交** - 带时间戳和自定义标签的提交信息
6. ✅ **推送到 GitHub** - 创建远程分支
7. ✅ **切换回主分支** - 继续在主分支工作

---

## 🔍 查看和管理备份

### 在 GitHub 上查看

1. 访问您的仓库页面
2. 点击 **Branches** 下拉菜单
3. 查看所有 `backup_*` 分支

### 本地查看

```bash
# 查看所有分支
git branch -a

# 切换到某个备份
git checkout backup_20250101_143022

# 查看备份内容
git log --oneline

# 切回主分支
git checkout main
```

### 删除旧备份

**GitHub 上删除:**
1. 在 GitHub 仓库页面进入 **Settings → Branches**
2. 在分支列表中删除不需要的备份分支

**命令行删除:**
```bash
# 删除本地分支
git branch -d backup_20250101_143022

# 删除远程分支
git push origin --delete backup_20250101_143022
```

---

## ❓ 常见问题

### Q1: 提示 "推送失败" 怎么办？

**A:** 可能的原因和解决方法：

1. **认证失败**
   - 确保已配置 Personal Access Token 或 SSH 密钥
   - Token 需要有 `repo` 权限
   - 检查用户名和密码是否正确

2. **网络问题**
   ```bash
   # 测试连接
   ping github.com
   curl -I https://github.com
   ```

3. **仓库权限**
   - 确认仓库是您的，或有写入权限
   - 检查远程 URL 是否正确

### Q2: 如何避免备份敏感信息？

**A:** 在 `.gitignore` 文件中添加敏感文件：

```bash
# 编辑 .gitignore
nano .gitignore

# 添加：
.env
*.key
secrets/
```

### Q3: 可以自动备份吗？

**A:** 是的，可以设置定时任务：

**macOS (crontab):**
```bash
# 编辑 crontab
crontab -e

# 添加每日备份（每天凌晨2点）
0 2 * * * cd /path/to/project && ./backup_to_github.sh auto
```

### Q4: 如何合并备份分支到主分支？

**A:** 如果需要恢复某个备份：

```bash
# 切换到主分支
git checkout main

# 合并备份分支
git merge backup_20250101_143022

# 推送
git push origin main
```

### Q5: 备份会占用很多空间吗？

**A:** Git 使用差异存储，备份历史不会占用过多空间。但建议定期清理：

```bash
# 查看仓库大小
du -sh .git

# 清理过期备份（保留最近30天）
git branch | grep backup | while read branch; do
    if [ -z "$(git log -1 --since='30 days ago' "$branch")" ]; then
        git branch -D "$branch"
    fi
done
```

---

## 🎯 最佳实践

1. **定期备份** - 完成重要功能或修改后立即备份
2. **使用描述性标签** - 如 `before_refactor`, `test_passed`, `feature_complete`
3. **保持 `.gitignore` 更新** - 避免备份不必要的文件
4. **清理旧备份** - 每月清理超过3个月的备份
5. **记录重要版本** - 对关键版本使用 Git Tags

---

## 📞 需要帮助？

如果遇到问题：

1. 检查 [GitHub 官方文档](https://docs.github.com)
2. 查看脚本输出的错误信息
3. 确认 Git 和 GitHub 配置正确

---

## 📄 许可

本备份脚本遵循项目主许可协议。

