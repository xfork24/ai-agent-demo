# 文档导航

本目录包含AI Agent Demo项目的所有文档。

## 主要文档

### [WALKTHROUGH.md](file:///Users/hengliu/Library/CloudStorage/OneDrive-Personal/workspace/Knowledge%20Base/ai_agent_demo/WALKTHROUGH.md)
**完整项目演练文档**

包含内容：
- 项目概述和技术栈
- 完整的项目结构说明
- 所有核心组件的详细实现说明
  - 共享基础设施（LLM、内存、工具）
  - Manual Agent实现细节
  - LangGraph Agent实现细节
  - API层设计
  -前端实现
- 完整的测试结果
- 使用指南（环境配置、启动应用、API测试）
- 两种Agent实现的架构对比
- 扩展建议

**适合**: 想要全面了解整个项目的开发者

---

### [implementation_plan.md](file:///Users/hengliu/Library/CloudStorage/OneDrive-Personal/workspace/Knowledge%20Base/ai_agent_demo/implementation_plan.md)
**初始实现计划**

包含内容：
- 项目目标和架构设计
- 目录结构规划
- 核心组件设计
- 验证计划

**适合**: 了解项目最初的设计思路

---

### [task.md](file:///Users/hengliu/Library/CloudStorage/OneDrive-Personal/workspace/Knowledge%20Base/ai_agent_demo/task.md)
**项目任务清单**

包含内容：
- 完整的开发任务列表
- 任务完成状态追踪

**适合**: 快速查看项目进度

---

### [TESTING.md](file:///Users/hengliu/Library/CloudStorage/OneDrive-Personal/workspace/Knowledge%20Base/ai_agent_demo/TESTING.md)
**测试指南**

包含内容：
- 测试脚本使用说明（test_api.sh 和 test_api.py）
- 完整的测试用例列表
- 预期输出示例
- 故障排除指南
- 如何添加自定义测试

**适合**: 运行自动化测试验证功能

---

## LangGraph实现文档

### [docs/langgraph_implementation_plan.md](file:///Users/hengliu/Library/CloudStorage/OneDrive-Personal/workspace/Knowledge%20Base/ai_agent_demo/docs/langgraph_implementation_plan.md)
**LangGraph Agent实现计划**

包含内容：
- LangGraph实现的设计方案
- 状态图结构设计
- API集成方案
- 验证计划

**适合**: 了解LangGraph Agent的设计思路

---

### [docs/langgraph_walkthrough.md](file:///Users/hengliu/Library/CloudStorage/OneDrive-Personal/workspace/Knowledge%20Base/ai_agent_demo/docs/langgraph_walkthrough.md)
**LangGraph Agent实现演练**

包含内容：
- GraphAgent类的详细实现
- 状态图节点和边的说明
- 测试结果（简单计算、多工具查询、对比测试）
- 使用指南
- 关键成就总结

**适合**: 专注了解LangGraph实现的开发者

---

## 快速开始

1. **了解整体架构**: 阅读 [WALKTHROUGH.md](file:///Users/hengliu/Library/CloudStorage/OneDrive-Personal/workspace/Knowledge%20Base/ai_agent_demo/WALKTHROUGH.md)
2. **查看任务进度**: 查看 [task.md](file:///Users/hengliu/Library/CloudStorage/OneDrive-Personal/workspace/Knowledge%20Base/ai_agent_demo/task.md)
3. **深入LangGraph实现**: 阅读 [docs/langgraph_walkthrough.md](file:///Users/hengliu/Library/CloudStorage/OneDrive-Personal/workspace/Knowledge%20Base/ai_agent_demo/docs/langgraph_walkthrough.md)

---

## 文档结构

```
ai_agent_demo/
├── WALKTHROUGH.md                          # 完整项目演练（推荐首先阅读）
├── implementation_plan.md                  # 初始实现计划
├── task.md                                 # 任务清单
├── DOCS_README.md                          # 本文档
└── docs/
    ├── langgraph_implementation_plan.md    # LangGraph实现计划
    └── langgraph_walkthrough.md            # LangGraph实现演练
```
