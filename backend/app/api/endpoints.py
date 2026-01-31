from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.agents.manual import ManualAgent
from app.agents.graph import GraphAgent

router = APIRouter()

class ChatRequest(BaseModel):
    message: str
    agent_type: str = "manual"  # manual or graph

class ChatResponse(BaseModel):
    response: str
    agent_type: str

@router.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    if request.agent_type == "manual":
        agent = ManualAgent()
        try:
            response = agent.run(request.message)
            return ChatResponse(response=response, agent_type="manual")
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))
            
    elif request.agent_type == "graph":
        agent = GraphAgent()
        try:
            response = agent.run(request.message)
            return ChatResponse(response=response, agent_type="graph")
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))
    
    else:
        raise HTTPException(status_code=400, detail="Invalid agent_type")
