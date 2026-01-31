# AI Agent Demo

一个完整的AI Agent示例项目，展示了两种不同的Agent实现方式：Manual ReAct循环和LangGraph状态图。

## 🌟 项目特色

- 🔄 **双Agent实现** - 手动ReAct循环 vs LangGraph状态图
- 🛠️ **共享基础设施** - 相同的LLM、工具和内存系统
- 🎨 **现代化前端** - Svelte + Vite + Tailwind CSS
- ⚡ **FastAPI后端** - 高性能异步API
- 💾 **向量数据库** - ChromaDB实现语义记忆
- 📚 **完整文档** - 从计划到实现到测试的全记录

## 🚀 快速开始

### 环境要求

- Python 3.8+
- Node.js 16+
- npm 或 yarn

### 安装步骤

1. **克隆仓库**
```bash
git clone git@github.com:xfork24/ai-agent-demo.git
cd ai-agent-demo
```

2. **配置环境变量**
```bash
cd backend
cp .env.example .env
# 编辑 .env 文件，填入你的API密钥
```

3. **安装后端依赖**
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

4. **安装前端依赖**
```bash
cd frontend
npm install
```

### 运行应用

**启动后端** (端口 8000):
```bash
cd backend
source venv/bin/activate
uvicorn app.main:app --reload --port 8000
```

**启动前端** (端口 5173):
```bash
cd frontend
npm run dev
```

访问 http://localhost:5173 开始使用！

## 📖 文档

- [WALKTHROUGH.md](WALKTHROUGH.md) - 完整项目演练（推荐首先阅读）
- [DOCS_README.md](DOCS_README.md) - 文档导航
- [TESTING.md](TESTING.md) - 测试指南
- [PROJECT_COMPLETE.md](PROJECT_COMPLETE.md) - 项目完成总结

## 🧪 测试

项目提供了自动化测试脚本：

**Bash脚本**:
```bash
./test_api.sh
```

**Python脚本**:
```bash
python test_api.py
```

## 🏗️ 项目结构

```
ai_agent_demo/
├── backend/              # FastAPI后端
│   ├── app/
│   │   ├── agents/      # Agent实现
│   │   ├── core/        # 核心组件
│   │   └── api/         # API路由
│   └── requirements.txt
├── frontend/            # Svelte前端
│   ├── src/
│   └── package.json
├── docs/                # 文档
├── test_api.sh         # Bash测试脚本
└── test_api.py         # Python测试脚本
```

## 🎯 核心功能

### Agent实现

1. **Manual Agent** - 手动实现的ReAct循环
   - 完全控制执行流程
   - 深入理解Agent工作原理
   - 适合学习和定制化需求

2. **LangGraph Agent** - 基于状态图的实现
   - 声明式图结构
   - 框架自动管理状态
   - 适合生产环境

### 工具系统

- `search_web` - 模拟网络搜索
- `calculator` - 数学计算器

### 内存系统

- ChromaDB向量数据库
- 语义搜索相关记忆
- 两种Agent共享内存

## 🔧 技术栈

- **前端**: Svelte, Vite, Tailwind CSS
- **后端**: Python, FastAPI
- **LLM**: GLM-4 / DeepSeek V3 (OpenAI兼容接口)
- **向量数据库**: ChromaDB
- **Agent框架**: LangChain, LangGraph

## 📝 API端点

- `GET /health` - 健康检查
- `POST /api/chat` - 聊天接口
  - 参数: `message` (字符串), `agent_type` ("manual" | "graph")
- `GET /docs` - Swagger API文档

## 🤝 贡献

欢迎提交Issue和Pull Request！

## 📄 许可证

MIT License

## 👨‍💻 作者

由AI助手协助开发，展示AI Agent的实现原理和最佳实践。

## 🙏 致谢

感谢LangChain和LangGraph团队提供的优秀框架！
