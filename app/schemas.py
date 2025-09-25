from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any


class Message(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    session_id: Optional[str] = Field(default=None)
    message: str
    messages: Optional[List[Message]] = None
    stream: bool = False


class ChatResponse(BaseModel):
    reply: str
    session_id: Optional[str] = None
    meta: Optional[Dict[str, Any]] = None

