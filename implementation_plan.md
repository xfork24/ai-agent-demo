# Implementation Plan: AI Agent (Manual vs LangGraph)

## Goal Description
Build a comprehensive AI Agent platform that implements the **same** ReAct agent using two different approaches side-by-side:
1.  **Manual Implementation**: Pure Python loop (for deep understanding).
2.  **LangGraph Implementation**: Structured StateGraph (for production patterns).
Both will access the same Tools and Memory (ChromaDB), allowing direct comparison.

- **Frontend**: Svelte (Vite) + Tailwind CSS.
- **Backend**: Python (FastAPI).
- **LLM Provider**: GLM-4 or DeepSeek V3.
- **Memory**: ChromaDB (Vector Store).

## User Review Required
- **Comparison Feature**: The UI will include a toggle/selector to switch between "Manual Backend" and "LangGraph Backend" for the same query.

## Proposed Architecture

### Directory Structure
```
ai_agent_demo/
├── backend/
│   ├── app/
│   │   ├── agents/
│   │   │   ├── manual.py    # Native Python ReAct Loop
│   │   │   └── graph.py     # LangGraph Implementation
│   │   ├── core/
│   │   │   ├── llm.py       # Shared LLM Client
│   │   │   ├── memory.py    # Shared ChromaDB Manager
│   │   │   └── tools.py     # Shared Tools
│   │   ├── api/             # FastAPI Routes
│   │   └── main.py
│   ├── data/
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── lib/             # Components
│   │   └── App.svelte
│   └── package.json
└── README.md
```

### Key Components

#### 1. Backend Infrastructure (Shared)
- **Tools**: `search` (mock/wrapper), `calculator`.
- **Memory**: logic to store/retrieve from ChromaDB.
- **LLM**: Common interface for model calls.

#### 2. Endpoints
- `POST /chat`: Accepts `{ message: str, agent_type: "manual" | "graph" }`.
- Route functionality:
    - If `manual`: Instantiate `ManualAgent`, run loop.
    - If `graph`: Instantiate `LangGraphAgent`, invoke graph.

#### 3. Frontend (Svelte)
- **Settings Panel**: Input API Key (optional), Select Architecture (Manual vs LangGraph).
- **Chat**: Standard chat UI.
- **Debug View**: Visualizer showing "Current Step" (Loop iteration vs Graph Node).

## Verification Plan
1.  **Parity Test**: Run the same complex query (e.g., "Summarize my last 3 messages") against both agents and compare results.
2.  **Memory Persistence**: Verify both agents write to and read from the shared ChromaDB.
