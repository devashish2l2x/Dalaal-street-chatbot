import uuid
from typing import Dict, Any, List

from .llm import llm_chat
from .tools import tool_schemas, FUNCTION_MAP
from .memory import get_messages, append_message
from ..rag.embed import embed_texts
from ..rag.store import load_index, search


async def ensure_session(session_id: str | None) -> str:
    return session_id or str(uuid.uuid4())


def to_openai_format(messages: List[Dict[str, str]]) -> List[Dict[str, str]]:
    return messages


async def run_agent(user_message: str, session_id: str | None = None) -> Dict[str, Any]:
    session = await ensure_session(session_id)

    history = await get_messages(session, limit=50)
    history = history or []
    # Optional RAG retrieval
    try:
        index, docs = load_index()
    except Exception:
        index, docs = None, []

    system_context: str | None = None
    if index and docs:
        try:
            q_emb = embed_texts([user_message])[0]
            idxs = search(index, q_emb, top_k=5)
            retrieved = [docs[i] for i in idxs if i is not None and i < len(docs)]
            if retrieved:
                snippets = "\n\n".join([r[:1500] for r in retrieved])
                system_context = (
                    "You are a highly capable assistant. Use the following retrieved context if relevant.\n\n" + snippets
                )
        except Exception:
            system_context = None

    if system_context:
        history = [{"role": "system", "content": system_context}] + history

    history.append({"role": "user", "content": user_message})

    tools = tool_schemas()
    resp = await llm_chat(history, tools=tools)

    # Handle tool calls if present (LiteLLM tool call compatibility)
    message = resp.get("choices", [{}])[0].get("message", {})
    content = message.get("content")
    tool_calls = message.get("tool_calls") or []

    if tool_calls:
        for call in tool_calls:
            fn = call.get("function", {})
            name = fn.get("name")
            arguments = fn.get("arguments") or {}
            tool_fn = FUNCTION_MAP.get(name)
            if not tool_fn:
                continue
            try:
                tool_result = tool_fn(**arguments)
            except Exception as e:
                tool_result = {"error": str(e)}
            history.append({"role": "tool", "content": str(tool_result), "name": name})
        # Follow up LLM call with tool results
        resp = await llm_chat(history, tools=tools)
        message = resp.get("choices", [{}])[0].get("message", {})
        content = message.get("content")

    # Persist
    await append_message(session, "user", user_message)
    await append_message(session, "assistant", content or "")

    return {"reply": content or "", "session_id": session}

