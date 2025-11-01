# 🚀 启动指南

## 启动后端服务

### 方式一：使用启动脚本（推荐）

```bash
cd /Users/ouyanglynn/Desktop/VibeCoding/Test251101-1/backend
./start_server.sh
```

### 方式二：使用uvicorn命令（推荐，无警告）

```bash
cd /Users/ouyanglynn/Desktop/VibeCoding/Test251101-1/backend
source venv/bin/activate
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

### 方式三：直接运行Python（简单但可能有警告）

```bash
cd /Users/ouyanglynn/Desktop/VibeCoding/Test251101-1/backend
source venv/bin/activate
python main.py
```

### 验证后端启动成功

看到以下输出说明启动成功：

```
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

然后可以访问：
- API根路径: http://localhost:8000
- API文档: http://localhost:8000/docs
- 健康检查: http://localhost:8000/api/health

---

## 启动前端服务

### 在新终端窗口中运行：

```bash
cd /Users/ouyanglynn/Desktop/VibeCoding/Test251101-1/frontend
npm start
```

前端应该会自动打开浏览器访问 http://localhost:3000

---

## 测试流程

1. **启动后端**（终端1）
2. **启动前端**（终端2）
3. **打开浏览器**访问 http://localhost:3000
4. **测试功能**：
   - 创建世界
   - 创建角色（至少2个）
   - 查看角色列表

---

## 常见问题

**Q: 后端启动失败？**
A: 检查是否激活了虚拟环境，确保已安装所有依赖：
```bash
cd backend
source venv/bin/activate
pip install -r requirements.txt
```

**Q: 前端启动失败？**
A: 确保已安装前端依赖：
```bash
cd frontend
npm install
```

**Q: 端口已被占用？**
A: 修改端口：
- 后端：修改 `main.py` 中的 `port=8000` 为其他端口（如 `8001`）
- 前端：修改 `src/api.ts` 中的 `API_BASE_URL` 为对应的后端地址

**Q: API调用失败？**
A: 检查：
1. 后端服务是否正在运行
2. 前端API地址是否正确（`frontend/src/api.ts`）
3. CORS设置是否正确（后端已配置允许localhost:3000）

