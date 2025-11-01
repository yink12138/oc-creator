# 🔑 OpenAI API Key 配置详细步骤

## 步骤概览

1. 获取你的 OpenAI API Key
2. 编辑 `.env` 文件
3. 填入 API Key
4. 验证配置

---

## 步骤1：获取 OpenAI API Key

### 如果你已经有 API Key

你的 API Key 通常以 `sk-` 开头，格式类似：
```
sk-proj-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

### 如果你还没有 API Key

1. 访问 [OpenAI Platform](https://platform.openai.com/)
2. 登录你的账户（如果没有账户，需要先注册）
3. 点击右上角的头像，选择 "View API keys"
4. 点击 "Create new secret key"
5. 给你的 key 起个名字（比如 "OC剧场系统"）
6. 复制生成的 API Key（**重要：只显示一次，记得保存**）

---

## 步骤2：编辑 .env 文件

### 方式一：使用终端命令行（推荐，最简单）

```bash
# 进入项目目录
cd /Users/ouyanglynn/Desktop/VibeCoding/Test251101-1/backend

# 使用nano编辑器（简单易用）
nano .env
```

在打开的编辑器中：
1. 找到这一行：`OPENAI_API_KEY=your_openai_api_key_here`
2. 将 `your_openai_api_key_here` 替换为你的实际 API Key
3. 按 `Ctrl + O` 保存（然后按回车确认）
4. 按 `Ctrl + X` 退出

**示例**：
```
# 修改前：
OPENAI_API_KEY=your_openai_api_key_here

# 修改后（替换为你的实际key）：
OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

### 方式二：使用 VS Code（如果你用VS Code）

```bash
# 在VS Code中打开.env文件
code /Users/ouyanglynn/Desktop/VibeCoding/Test251101-1/backend/.env
```

然后在编辑器中直接修改，保存即可。

### 方式三：使用其他文本编辑器

```bash
# 使用系统默认编辑器打开
open -t /Users/ouyanglynn/Desktop/VibeCoding/Test251101-1/backend/.env

# 或使用其他编辑器
vim /Users/ouyanglynn/Desktop/VibeCoding/Test251101-1/backend/.env
```

---

## 步骤3：验证配置

### 方法一：检查文件内容（不显示完整key）

```bash
cd /Users/ouyanglynn/Desktop/VibeCoding/Test251101-1/backend

# 检查是否正确配置（只显示前几个字符）
grep OPENAI_API_KEY .env | sed 's/\(sk-[^=]*\)=.*/\1=***已配置***/'
```

应该看到类似：`OPENAI_API_KEY=sk-proj-***已配置***`

### 方法二：使用Python脚本验证

我创建了一个验证脚本，运行：

```bash
cd /Users/ouyanglynn/Desktop/VibeCoding/Test251101-1/backend
source venv/bin/activate
python verify_api_key.py
```

---

## 步骤4：测试配置

配置完成后，尝试启动后端服务：

```bash
cd /Users/ouyanglynn/Desktop/VibeCoding/Test251101-1/backend
source venv/bin/activate
python main.py
```

如果看到类似以下输出，说明配置成功：

```
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

---

## ⚠️ 重要提示

1. **不要将 .env 文件提交到Git**
   - `.env` 文件已经在 `.gitignore` 中，不会被提交
   - 只提交 `env.example` 作为模板

2. **API Key 安全**
   - 不要分享你的 API Key
   - 不要将 API Key 写在代码里
   - 如果泄露，立即去 OpenAI 平台删除旧 key 并创建新 key

3. **API 费用**
   - OpenAI API 是付费服务
   - 建议设置使用限额（在 OpenAI 平台设置）
   - GPT-3.5-turbo 相对便宜，适合开发测试

---

## ❓ 常见问题

**Q: 我找不到 .env 文件**
A: 确保你在 `backend` 目录下，如果不存在，运行：
```bash
cd /Users/ouyanglynn/Desktop/VibeCoding/Test251101-1/backend
cp env.example .env
```

**Q: 编辑后保存不了**
A: 确保你有写入权限，或者使用 `sudo`（不推荐，应该避免）

**Q: 如何确认配置成功？**
A: 运行验证脚本或启动后端服务，如果没有报错就成功了

---

## ✅ 配置完成检查清单

- [ ] 已获取 OpenAI API Key
- [ ] 已编辑 `.env` 文件
- [ ] 已将 `your_openai_api_key_here` 替换为实际 API Key
- [ ] 已保存文件
- [ ] 已验证配置（运行验证脚本）

配置完成后告诉我，我们继续下一步！🚀

