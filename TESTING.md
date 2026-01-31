# 测试指南

本文档说明如何使用测试脚本验证AI Agent Demo的功能。

## 测试脚本

项目提供了两个测试脚本，可以自动测试Manual Agent和LangGraph Agent的功能：

### 1. Bash脚本 (`test_api.sh`)

**适用于**: macOS/Linux用户

**使用方法**:
```bash
# 确保后端服务器正在运行
cd backend
source venv/bin/activate
uvicorn app.main:app --reload --port 8000

# 在另一个终端运行测试
cd /path/to/ai_agent_demo
./test_api.sh
```

### 2. Python脚本 (`test_api.py`)

**适用于**: 所有平台（需要安装requests库）

**使用方法**:
```bash
# 安装依赖（如果还没安装）
pip install requests

# 确保后端服务器正在运行
cd backend
source venv/bin/activate
uvicorn app.main:app --reload --port 8000

# 在另一个终端运行测试
cd /path/to/ai_agent_demo
python test_api.py
```

---

## 测试用例

测试脚本包含以下测试用例：

### 测试1: 简单计算
- **问题**: "What is 25 * 4?"
- **测试Agent**: Manual + Graph
- **预期**: 使用calculator工具，返回100

### 测试2: 搜索查询
- **问题**: "Who is the CEO of Google?"
- **测试Agent**: Manual + Graph
- **预期**: 使用search_web工具，返回Sundar Pichai

### 测试3: 多工具查询
- **问题**: "Search for information about Python and then calculate 100 / 5"
- **测试Agent**: Graph
- **预期**: 先使用search_web，再使用calculator，返回Python信息和20.0

### 测试4: 复杂计算
- **问题**: "Calculate (100 + 50) * 2 - 25"
- **测试Agent**: Graph
- **预期**: 使用calculator工具，返回275

### 测试5: 天气查询
- **问题**: "What is the weather in Tokyo?"
- **测试Agent**: Manual
- **预期**: 使用search_web工具，返回天气信息

---

## 预期输出示例

### 成功的测试输出

```bash
================================
AI Agent Demo - API 测试
================================

1. 检查服务器健康状态...
✅ 服务器运行正常: {"status":"ok"}

================================
测试1: 简单计算 (Manual Agent)
================================
问题: What is 25 * 4?

Manual Agent 响应:
{
  "response": "25 * 4 = 100",
  "agent_type": "manual"
}

================================
测试2: 简单计算 (Graph Agent)
================================
问题: What is 25 * 4?

Graph Agent 响应:
{
  "response": "\n25 * 4 = 100",
  "agent_type": "graph"
}
```

---

## 手动测试

如果你想手动测试特定的查询，可以使用curl命令：

### 测试Manual Agent
```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "你的问题", "agent_type": "manual"}'
```

### 测试Graph Agent
```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "你的问题", "agent_type": "graph"}'
```

---

## 故障排除

### 问题1: 连接被拒绝
**原因**: 后端服务器未运行  
**解决**: 启动后端服务器
```bash
cd backend
source venv/bin/activate
uvicorn app.main:app --reload --port 8000
```

### 问题2: Python脚本找不到requests模块
**原因**: 未安装requests库  
**解决**: 安装依赖
```bash
pip install requests
```

### 问题3: Bash脚本权限被拒绝
**原因**: 脚本没有执行权限  
**解决**: 添加执行权限
```bash
chmod +x test_api.sh
```

---

## 测试覆盖范围

✅ **健康检查端点** - 验证服务器运行状态  
✅ **Manual Agent** - 测试手动ReAct循环实现  
✅ **Graph Agent** - 测试LangGraph状态图实现  
✅ **Calculator工具** - 验证数学计算功能  
✅ **Search工具** - 验证搜索功能  
✅ **多工具协作** - 验证工具链式调用  
✅ **错误处理** - 验证异常情况处理  

---

## 添加自定义测试

### 在Bash脚本中添加测试

编辑 `test_api.sh`，添加新的测试块：

```bash
echo "================================"
echo "测试X: 你的测试名称"
echo "================================"
echo "问题: 你的问题"
echo ""
RESPONSE=$(curl -s -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "你的问题", "agent_type": "manual"}')
echo "响应:"
echo "$RESPONSE" | python3 -m json.tool
echo ""
```

### 在Python脚本中添加测试

编辑 `test_api.py`，在 `test_cases` 列表中添加：

```python
{
    "name": "测试X: 你的测试名称",
    "question": "你的问题",
    "agents": ["manual", "graph"]  # 或只测试一个
}
```
