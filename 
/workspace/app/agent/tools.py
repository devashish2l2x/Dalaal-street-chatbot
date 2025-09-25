from typing import List, Dict, Any
import numexpr as ne
from duckduckgo_search import DDGS


def tool_schemas() -> List[Dict[str, Any]]:
    return [
        {
            "type": "function",
            "function": {
                "name": "web_search",
                "description": "Search the web for up-to-date information via DuckDuckGo.",
                "parameters": {
                    "type": "object",
                    "properties": {"query": {"type": "string"}, "max_results": {"type": "integer", "default": 5}},
                    "required": ["query"],
                },
            },
        },
        {
            "type": "function",
            "function": {
                "name": "calculator",
                "description": "Evaluate a mathematical expression safely using numexpr.",
                "parameters": {
                    "type": "object",
                    "properties": {"expression": {"type": "string"}},
                    "required": ["expression"],
                },
            },
        },
    ]


def web_search(query: str, max_results: int = 5) -> List[Dict[str, str]]:
    results: List[Dict[str, str]] = []
    with DDGS() as ddgs:
        for r in ddgs.text(query, max_results=max_results):
            results.append({"title": r.get("title", ""), "href": r.get("href", ""), "body": r.get("body", "")})
    return results


def calculator(expression: str) -> str:
    try:
        val = ne.evaluate(expression)
        return str(val)
    except Exception as e:
        return f"Error: {e}"


FUNCTION_MAP = {
    "web_search": web_search,
    "calculator": calculator,
}

