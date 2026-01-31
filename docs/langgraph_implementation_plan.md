# LangGraph Agent Implementation

This plan outlines the implementation of a LangGraph-based agent to complement the existing manual ReAct agent implementation, allowing users to switch between the two approaches.

## User Review Required

> [!IMPORTANT]
> The LangGraph agent will use the same tools (`search_web`, `calculator`) and memory system (`ChromaDB`) as the manual agent to ensure fair comparison.

> [!NOTE]
> The implementation will preserve all existing code. Users can switch between "manual" and "graph" agent types via the API's `agent_type` parameter.

## Proposed Changes

### Agent Implementation

#### [NEW] [graph.py](file:///Users/hengliu/Library/CloudStorage/OneDrive-Personal/workspace/Knowledge%20Base/ai_agent_demo/backend/app/agents/graph.py)

Create a new LangGraph-based agent implementation with:
- **State Definition**: Define `AgentState` using TypedDict to track messages, intermediate steps, and final answer
- **Graph Nodes**:
  - `retrieve_memory`: Fetch relevant context from ChromaDB
  - `agent_node`: LLM reasoning with tool binding
  - `tool_node`: Execute selected tools
- **Graph Edges**: Conditional routing based on whether tools are called or final answer is reached
- **Integration**: Use the same LLM client, memory manager, and tools as the manual agent

---

### API Integration

#### [MODIFY] [endpoints.py](file:///Users/hengliu/Library/CloudStorage/OneDrive-Personal/workspace/Knowledge%20Base/ai_agent_demo/backend/app/api/endpoints.py)

Update the chat endpoint to:
- Import the new `GraphAgent` class
- Instantiate and run `GraphAgent` when `agent_type == "graph"`
- Remove the placeholder response for graph agent

---

### Task Tracking

#### [MODIFY] [task.md](file:///Users/hengliu/.gemini/antigravity/brain/07582a99-829b-42a4-98f1-1748cddc8f6c/task.md)

Update task checklist to mark LangGraph implementation items as in-progress and completed.

## Verification Plan

### Automated Tests

1. **Start the backend server**:
   ```bash
   cd /Users/hengliu/Library/CloudStorage/OneDrive-Personal/workspace/Knowledge\ Base/ai_agent_demo/backend
   source venv/bin/activate
   uvicorn app.main:app --reload --port 8000
   ```

2. **Test Graph Agent via API**:
   Use `curl` or similar to test the `/api/chat` endpoint with `agent_type: "graph"`:
   ```bash
   curl -X POST http://localhost:8000/api/chat \
     -H "Content-Type: application/json" \
     -d '{"message": "What is 25 * 4?", "agent_type": "graph"}'
   ```

3. **Test with tool usage**:
   ```bash
   curl -X POST http://localhost:8000/api/chat \
     -H "Content-Type: application/json" \
     -d '{"message": "Search for information about Python and then calculate 100 / 5", "agent_type": "graph"}'
   ```

### Manual Verification

1. **Frontend Testing**: Start the frontend and verify the agent selector allows switching between "Manual" and "LangGraph" modes
2. **Comparative Testing**: Ask the same question to both agents and compare responses
3. **Memory Persistence**: Verify that both agents can access shared memory from ChromaDB
