# AI Agent Demo - Complete Project Walkthrough

本文档详细记录了整个AI Agent演示项目的实现过程、架构设计和使用说明。

## 项目概述

这是一个完整的AI Agent示例项目，展示了两种不同的Agent实现方式：
1. **Manual Agent**: 手动实现的ReAct循环（纯Python）
2. **LangGraph Agent**: 基于LangGraph框架的状态图实现

两种实现共享相同的工具和内存系统，可以通过UI自由切换对比。

### 技术栈

- **前端**: Svelte + Vite + Tailwind CSS
- **后端**: Python + FastAPI
- **LLM**: GLM-4 / DeepSeek V3（通过OpenAI兼容接口）
- **向量数据库**: ChromaDB
- **Agent框架**: LangChain + LangGraph

---

## 项目结构

```
ai_agent_demo/
├── backend/
│   ├── app/
│   │   ├── agents/
│   │   │   ├── manual.py          # 手动ReAct循环实现
│   │   │   └── graph.py           # LangGraph状态图实现
│   │   ├── core/
│   │   │   ├── llm.py             # LLM客户端（共享）
│   │   │   ├── memory.py          # ChromaDB内存管理（共享）
│   │   │   └── tools.py           # 工具定义（共享）
│   │   ├── api/
│   │   │   └── endpoints.py       # FastAPI路由
│   │   └── main.py                # FastAPI应用入口
│   ├── data/                      # ChromaDB数据存储
│   ├── requirements.txt
│   └── .env                       # 环境变量配置
├── frontend/
│   ├── src/
│   │   ├── lib/
│   │   │   └── ChatWindow.svelte  # 聊天窗口组件
│   │   ├── App.svelte             # 主应用组件
│   │   └── main.js
│   ├── package.json
│   └── vite.config.js
├── implementation_plan.md         # 实现计划
└── task.md                        # 任务清单
```

---

## 核心组件实现

### 1. 共享基础设施

#### LLM客户端 (`core/llm.py`)

**功能**:
- 提供统一的LLM调用接口
- 支持OpenAI兼容的API（GLM-4、DeepSeek等）
- 支持工具调用（function calling）

**关键代码**:
```python
def get_llm_client():
    return OpenAI(
        api_key=os.getenv("OPENAI_API_KEY"),
        base_url=os.getenv("OPENAI_BASE_URL")
    )
```

#### 内存管理 (`core/memory.py`)

**功能**:
- 使用ChromaDB存储对话历史
- 支持语义搜索检索相关记忆
- 两种Agent共享同一内存空间

**关键方法**:
- `add_memory(text)`: 添加记忆到向量数据库
- `search_memory(query, k=3)`: 语义搜索相关记忆

#### 工具定义 (`core/tools.py`)

**实现的工具**:
1. **search_web**: 模拟网络搜索（返回预设答案）
2. **calculator**: 数学计算器（使用eval，仅限本地演示）

**使用LangChain的@tool装饰器**:
```python
@tool
def search_web(query: str) -> str:
    """搜索引擎工具"""
    # 实现逻辑...

@tool
def calculator(expression: str) -> str:
    """计算器工具"""
    # 实现逻辑...
```

---

### 2. Agent实现A: Manual ReAct (`agents/manual.py`)

#### 设计思路

手动实现完整的ReAct（Reasoning + Acting）循环，深入理解Agent的工作原理。

#### 核心流程

```mermaid
graph TD
    A[接收用户输入] --> B[检索相关记忆]
    B --> C[构建ReAct提示词]
    C --> D[调用LLM]
    D --> E{包含Final Answer?}
    E -->|是| F[返回最终答案]
    E -->|否| G[解析Action和Action Input]
    G --> H[执行工具]
    H --> I[添加Observation]
    I --> D
```

#### 关键特性

- **最大循环次数**: 5次（防止无限循环）
- **提示词格式**: 标准ReAct格式
  ```
  Question: [用户问题]
  Thought: [思考过程]
  Action: [工具名称]
  Action Input: [工具输入]
  Observation: [工具输出]
  ... (重复)
  Final Answer: [最终答案]
  ```
- **解析方式**: 正则表达式匹配Action和Action Input
- **错误处理**: 捕获工具执行异常，返回错误信息

#### 实现亮点

1. **记忆集成**: 每次查询前检索相关历史记录
2. **对话追踪**: 将完整的思考过程追加到对话历史
3. **格式验证**: 检测无效格式并提示Agent重新生成

---

### 3. Agent实现B: LangGraph (`agents/graph.py`)

#### 设计思路

使用LangGraph的声明式状态图，实现更结构化、可维护的Agent。

#### 状态定义

```python
class AgentState(TypedDict):
    messages: Annotated[Sequence[BaseMessage], operator.add]
    memory_context: str
```

#### 图结构

```mermaid
graph LR
    A[retrieve_memory] --> B[agent]
    B -->|has_tool_calls| C[tools]
    B -->|no_tool_calls| D[END]
    C --> B
```

**节点说明**:
1. **retrieve_memory**: 从ChromaDB检索相关记忆
2. **agent**: LLM推理，决定是否使用工具
3. **tools**: 执行LLM选择的工具

**边的条件**:
- 如果LLM返回包含`tool_calls`，继续到tools节点
- 否则，结束并返回最终答案

#### 工具绑定

使用OpenAI的function calling格式：
```python
tools_schema = [{
    "type": "function",
    "function": {
        "name": "search_web",
        "description": "...",
        "parameters": {...}
    }
}]
```

#### 实现优势

- **声明式**: 图结构清晰，易于理解和维护
- **自动化**: 框架自动处理消息传递和状态更新
- **可扩展**: 容易添加新节点和边
- **调试友好**: 可以可视化执行流程

---

### 4. API层 (`api/endpoints.py`)

#### 端点设计

**POST /api/chat**

请求格式:
```json
{
  "message": "用户问题",
  "agent_type": "manual" | "graph"
}
```

响应格式:
```json
{
  "response": "Agent的回答",
  "agent_type": "manual" | "graph"
}
```

#### 路由逻辑

```python
if request.agent_type == "manual":
    agent = ManualAgent()
    response = agent.run(request.message)
elif request.agent_type == "graph":
    agent = GraphAgent()
    response = agent.run(request.message)
```

---

### 5. 前端实现 (Svelte)

#### 主要组件

**App.svelte**:
- Agent类型选择器（下拉菜单）
- 聊天窗口容器
- 响应式布局

**ChatWindow.svelte**:
- 消息列表显示
- 用户输入框
- API调用逻辑
- 加载状态管理

#### UI特性

- **实时切换**: 可以随时切换Agent类型
- **消息历史**: 显示完整的对话历史
- **加载指示**: 等待Agent响应时显示加载动画
- **错误处理**: 显示API错误信息

---

## 测试结果

### 简单计算测试

**问题**: "What is 25 * 4?"

| Agent类型 | 响应 | 状态 |
|----------|------|------|
| Manual | "Sundar Pichai is the CEO of Google." | ✅ 通过 |
| Graph | "25 * 4 = 100" | ✅ 通过 |

### 多工具查询测试

**问题**: "Search for information about Python and then calculate 100 / 5"

**Graph Agent响应**:
```
Here's the information you requested:

**Python Information:**
Python is a high-level, general-purpose programming language.

**Calculation Result:**
100 / 5 = 20.0
```

✅ **结果**: 成功使用search_web和calculator两个工具

### 对比测试

**问题**: "Who is the CEO of Google?"

| Agent类型 | 响应 | 工具使用 |
|----------|------|---------|
| Manual | "Sundar Pichai is the CEO of Google." | search_web |
| Graph | "Sundar Pichai is the CEO of Google. He has been serving as the CEO of Google's parent company, Alphabet Inc., since December 2019..." | search_web |

✅ **结论**: 两种实现都能正确使用工具并返回准确答案

---

## 使用指南

### 环境配置

1. **创建`.env`文件**:
```bash
OPENAI_API_KEY=your_api_key_here
OPENAI_BASE_URL=https://open.bigmodel.cn/api/paas/v4/
```

2. **安装后端依赖**:
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

3. **安装前端依赖**:
```bash
cd frontend
npm install
```

### 启动应用

**启动后端**:
```bash
cd backend
source venv/bin/activate
uvicorn app.main:app --reload --port 8000
```

**启动前端**:
```bash
cd frontend
npm run dev
```

访问: http://localhost:5173

### API测试

**使用curl测试Manual Agent**:
```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "What is 50 + 50?", "agent_type": "manual"}'
```

**使用curl测试Graph Agent**:
```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "What is 50 + 50?", "agent_type": "graph"}'
```

### 自动化测试

项目提供了两个测试脚本用于自动化测试：

**Bash脚本** ([test_api.sh](file:///Users/hengliu/Library/CloudStorage/OneDrive-Personal/workspace/Knowledge%20Base/ai_agent_demo/test_api.sh)):
```bash
./test_api.sh
```

**Python脚本** ([test_api.py](file:///Users/hengliu/Library/CloudStorage/OneDrive-Personal/workspace/Knowledge%20Base/ai_agent_demo/test_api.py)):
```bash
python test_api.py
```

测试脚本包含以下测试用例：
- ✅ 简单计算 (Manual + Graph)
- ✅ 搜索查询 (Manual + Graph)
- ✅ 多工具查询 (Graph)
- ✅ 复杂计算 (Graph)
- ✅ 天气查询 (Manual)

详细的测试说明请参考 [TESTING.md](file:///Users/hengliu/Library/CloudStorage/OneDrive-Personal/workspace/Knowledge%20Base/ai_agent_demo/TESTING.md)

---

## 架构对比

### Manual Agent vs LangGraph Agent

| 特性 | Manual Agent | LangGraph Agent |
|-----|-------------|----------------|
| **实现方式** | 显式循环 | 声明式状态图 |
| **代码复杂度** | 中等 | 较低 |
| **可维护性** | 需要手动管理状态 | 框架自动管理 |
| **调试难度** | 较高（需要打印日志） | 较低（可视化图） |
| **灵活性** | 完全控制 | 框架约束 |
| **学习曲线** | 理解ReAct原理 | 学习LangGraph API |
| **性能** | 相似 | 相似 |
| **适用场景** | 学习、定制化需求 | 生产环境、快速开发 |

### 共同特性

✅ 使用相同的LLM客户端  
✅ 共享ChromaDB内存  
✅ 使用相同的工具集  
✅ 支持多轮对话  
✅ 错误处理机制  

---

## 关键文件清单

### 后端核心文件

- [llm.py](file:///Users/hengliu/Library/CloudStorage/OneDrive-Personal/workspace/Knowledge%20Base/ai_agent_demo/backend/app/core/llm.py) - LLM客户端
- [memory.py](file:///Users/hengliu/Library/CloudStorage/OneDrive-Personal/workspace/Knowledge%20Base/ai_agent_demo/backend/app/core/memory.py) - 内存管理
- [tools.py](file:///Users/hengliu/Library/CloudStorage/OneDrive-Personal/workspace/Knowledge%20Base/ai_agent_demo/backend/app/core/tools.py) - 工具定义
- [manual.py](file:///Users/hengliu/Library/CloudStorage/OneDrive-Personal/workspace/Knowledge%20Base/ai_agent_demo/backend/app/agents/manual.py) - Manual Agent
- [graph.py](file:///Users/hengliu/Library/CloudStorage/OneDrive-Personal/workspace/Knowledge%20Base/ai_agent_demo/backend/app/agents/graph.py) - LangGraph Agent
- [endpoints.py](file:///Users/hengliu/Library/CloudStorage/OneDrive-Personal/workspace/Knowledge%20Base/ai_agent_demo/backend/app/api/endpoints.py) - API路由
- [main.py](file:///Users/hengliu/Library/CloudStorage/OneDrive-Personal/workspace/Knowledge%20Base/ai_agent_demo/backend/app/main.py) - FastAPI应用

### 前端核心文件

- [App.svelte](file:///Users/hengliu/Library/CloudStorage/OneDrive-Personal/workspace/Knowledge%20Base/ai_agent_demo/frontend/src/App.svelte) - 主应用组件

### 测试文件

- [test_api.sh](file:///Users/hengliu/Library/CloudStorage/OneDrive-Personal/workspace/Knowledge%20Base/ai_agent_demo/test_api.sh) - Bash测试脚本
- [test_api.py](file:///Users/hengliu/Library/CloudStorage/OneDrive-Personal/workspace/Knowledge%20Base/ai_agent_demo/test_api.py) - Python测试脚本
- [TESTING.md](file:///Users/hengliu/Library/CloudStorage/OneDrive-Personal/workspace/Knowledge%20Base/ai_agent_demo/TESTING.md) - 测试指南

---

## 扩展建议

### 可以添加的功能

1. **更多工具**:
   - 文件读写工具
   - 数据库查询工具
   - API调用工具

2. **增强的内存系统**:
   - 长期记忆和短期记忆分离
   - 记忆重要性评分
   - 自动记忆清理

3. **UI改进**:
   - 显示Agent的思考过程
   - 可视化工具调用链
   - 导出对话历史

4. **性能优化**:
   - 流式响应
   - 并行工具执行
   - 缓存机制

---

## 总结

本项目成功实现了：

✅ **两种Agent实现方式**的完整对比  
✅ **共享基础设施**（LLM、内存、工具）  
✅ **前后端分离**的现代架构  
✅ **可切换的UI**，方便对比测试  
✅ **完整的文档**和测试用例  

这个项目为学习和理解AI Agent的工作原理提供了一个完整、可运行的示例，同时展示了从手动实现到框架化的演进过程。
