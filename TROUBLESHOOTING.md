# 问题排查指南

## localhost 拒绝连接

### 可能原因和解决方案

#### 1. 后端服务未运行
**检查：**
```bash
# 检查8000端口
lsof -i:8000

# 测试健康检查
curl http://localhost:8000/api/health
```

**解决：**
如果后端未运行，启动它：
```bash
cd backend
source venv/bin/activate
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

#### 2. 前端API地址配置错误
**检查：** `frontend/src/api.ts` 中的 `API_BASE_URL`

**解决：** 确保是 `http://localhost:8000/api`

#### 3. 浏览器缓存问题
**解决：**
- 硬刷新：`Cmd + Shift + R` (Mac) 或 `Ctrl + Shift + R` (Windows)
- 清除浏览器缓存
- 使用无痕模式测试

#### 4. CORS问题
**检查：** 浏览器控制台是否有CORS错误

**解决：** 后端已配置CORS，允许 `http://localhost:3000`

#### 5. 网络代理/VPN问题
**解决：** 如果使用了代理或VPN，可能需要配置绕过localhost

---

## 快速诊断步骤

1. **检查后端服务：**
```bash
curl http://localhost:8000/api/health
```
应该返回：`{"status":"ok"}`

2. **检查前端服务：**
```bash
# 确保前端正在运行
cd frontend
npm start
```

3. **检查浏览器控制台：**
- 打开开发者工具 (F12)
- 查看 Console 标签页
- 查看 Network 标签页
- 检查API请求是否成功

4. **检查API请求URL：**
在浏览器Network标签中，应该看到请求到：
`http://localhost:8000/api/...`

---

## 常见错误信息

### "ERR_CONNECTION_REFUSED"
- 后端服务未运行
- 端口被占用但服务崩溃

### "CORS error"
- 检查后端CORS配置
- 确保前端URL是 `http://localhost:3000`

### "404 Not Found"
- API路径错误
- 检查路由配置

---

## 需要帮助？

如果以上步骤都无法解决，请提供：
1. 浏览器控制台的完整错误信息
2. 后端服务的日志
3. Network标签页中的请求详情

