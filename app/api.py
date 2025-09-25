from fastapi import APIRouter

from .schemas import ChatRequest, ChatResponse
from .agent.core import run_agent


router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
async def chat(req: ChatRequest) -> ChatResponse:
    result = await run_agent(req.message, session_id=req.session_id)
    return ChatResponse(**result)

