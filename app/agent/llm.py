import os
from typing import List, Dict, Any
from litellm import completion


def get_model_name() -> str:
    model = os.getenv("MODEL", "gpt-4o-mini")
    return model


async def llm_chat(messages: List[Dict[str, str]], tools: Any | None = None) -> Dict[str, Any]:
    model = get_model_name()
    # LiteLLM supports async via aiohttp/httpx under the hood for some providers.
    # We'll call the sync version inside a thread if needed by FastAPI, but here keep simple.
    try:
        resp = completion(
            model=model,
            messages=messages,
            tools=tools,
        )
        return resp
    except Exception as e:
        # Resilient fallback if provider is unavailable or keys are missing
        return {
            "choices": [
                {
                    "message": {
                        "content": f"[Fallback] LLM unavailable. Reason: {str(e)[:200]}"
                    }
                }
            ]
        }

