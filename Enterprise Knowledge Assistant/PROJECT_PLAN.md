# Enterprise Knowledge Assistant - Project Plan & Progress

## Goal

Build an Agentic RAG system that answers questions about your documents using microservices.

## Architecture

Each service has its own FastAPI app, own port, own `requirements.txt`, and own `app/` folder. Services communicate over HTTP.

Flow:

```text
User -> Auth -> Agent (LangGraph) -> Retrieval (FAISS + BM25) -> LLM Gateway -> Answer
```

## Services

| Service | Port | Status |
| --- | ---: | --- |
| Auth | 8001 | Rebuilt |
| LLM Gateway | 8002 | Rebuilt |
| Ingestion | 8003 | Rebuilt |
| Retrieval | 8004 | Rebuilt |
| Agent | 8005 | Rebuilt |

## Important Notes From The Scan

- Cohere is the intended provider because OpenAI/Groq were blocked on the original network.
- `command-r` was marked retired in the notes, so the env uses `command-a-03-2025`.
- Run `uvicorn` from inside each service folder because `.env` is loaded relative to the current working directory.
- Ingestion writes `services/ingestion/faiss_index/`.
- Retrieval reads that same FAISS index plus `chunks.json`.
- The agent is an HTTP client of retrieval and LLM gateway; it does not import code from those services.

