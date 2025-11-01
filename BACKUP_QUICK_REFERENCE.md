# GitHub 备份快速参考

## 🚀 快速开始

### 首次设置（只需一次）

```bash
# 运行设置向导
./setup_github_backup.sh
```

### 日常使用

```bash
# 方式 1: Shell 脚本（推荐）
./backup_to_github.sh                  # 自动时间戳备份
./backup_to_github.sh "重要版本"        # 带标签备份

# 方式 2: Python 脚本
python3 backup_to_github.py            # 自动时间戳备份
python3 backup_to_github.py "修复bug"  # 带标签备份
```

## 📝 分支命名格式

备份脚本会自动创建分支：
```
backup_YYYYMMDD_HHMMSS[_标签]

示例:
backup_20250101_143022                          # 基础备份
backup_20250101_143022_v1.0_before_refactor     # 带标签备份
backup_20250101_143022_重要里程碑                  # 中文标签
```

## 🔧 常用命令

### 查看备份
```bash
git branch -a | grep backup             # 查看所有备份分支
git log backup_* --oneline              # 查看备份历史
```

### 恢复备份
```bash
git checkout backup_20250101_143022     # 切换到备份分支
git checkout main                       # 返回主分支
```

### 删除备份
```bash
git branch -d backup_20250101_143022                    # 删除本地
git push origin --delete backup_20250101_143022         # 删除远程
```

## ⚙️ 配置说明

### GitHub 认证方式

**1. Personal Access Token (推荐)**
- 访问：https://github.com/settings/tokens
- 权限：勾选 `repo`
- 存储：macOS Keychain

**2. SSH 密钥**
```bash
ssh-keygen -t ed25519 -C "your_email@example.com"
cat ~/.ssh/id_ed25519.pub  # 复制到 GitHub
```

## 🎯 使用场景

| 场景 | 命令示例 |
|------|---------|
| 完成功能 | `./backup_to_github.sh "feature_done"` |
| 修复bug前 | `./backup_to_github.sh "before_bugfix"` |
| 测试通过 | `./backup_to_github.sh "test_passed"` |
| 重大重构前 | `./backup_to_github.sh "before_refactor"` |
| 每日备份 | `./backup_to_github.sh "daily"` |

## ⚠️ 注意事项

1. **首次使用前**：先运行 `setup_github_backup.sh` 配置
2. **敏感信息**：确保 `.gitignore` 包含 `.env` 等文件
3. **网络连接**：需要稳定的互联网连接
4. **权限问题**：确保 Token 或 SSH 密钥配置正确

## 📚 更多帮助

- 详细指南：`GITHUB_BACKUP_GUIDE.md`
- 问题排查：查看脚本输出的错误信息

