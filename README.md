## Powerful Chatbot Stack (FastAPI + LiteLLM + Tools + RAG + Memory)

This project provides a production-ready chatbot server with:

- FastAPI HTTP API for chat sessions
- Multi-provider LLM abstraction via LiteLLM (OpenAI, Anthropic, Azure, Google, Local LLMs)
- Tool use: web search, calculator, Python exec (sandboxed)
- Retrieval-Augmented Generation (RAG) with FAISS and embeddings
- Conversation memory stored in SQLite
- CLI client and ingest script

### Quickstart

1) Create and populate environment variables

Copy `.env.example` to `.env` and set your keys.

2) Install dependencies

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

3) Run the server

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

4) Talk to the bot (CLI)

```bash
python -m client.chat --session default "Hello!"
```

### Environment Variables

See `.env.example`. Only one provider key is required to start (e.g., OpenAI).

### Project Structure

```text
app/
  main.py           # FastAPI app
  api.py            # API routes
  agent/
    core.py         # agent loop, tool-calling, memory
    llm.py          # LiteLLM wrapper
    memory.py       # SQLite-backed memory
    tools.py        # tool registry & implementations
  rag/
    embed.py        # embeddings
    store.py        # FAISS vector store
    ingest.py       # ingest CLI
client/
  chat.py           # CLI client
```

### Notes

- Uses LiteLLM so you can swap models by changing `MODEL` in env
- Supports function/tool calling via JSON schema
- RAG is optional; if no index present, the agent falls back to LLM only

