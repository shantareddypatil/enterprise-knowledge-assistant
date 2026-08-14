# Enterprise Knowledge Assistant

Agentic RAG practice project rebuilt from the scanned PDF.

## Services

| Service | Port | Purpose |
| --- | ---: | --- |
| Auth | 8001 | JWT login, RBAC, PII masking |
| LLM Gateway | 8002 | Cohere chat generation |
| Ingestion | 8003 | Chunk text and build FAISS index |
| Retrieval | 8004 | Hybrid FAISS + BM25 search |
| Agent | 8005 | LangGraph workflow that retrieves then generates |

## Setup

Create or edit these files with your Cohere key:

- `services/llm-gateway/.env`
- `services/ingestion/.env`
- `services/retrieval/.env`

Install dependencies from each service folder:

```powershell
cd services\auth; python -m pip install -r requirements.txt
cd ..\llm-gateway; python -m pip install -r requirements.txt
cd ..\ingestion; python -m pip install -r requirements.txt
cd ..\retrieval; python -m pip install -r requirements.txt
cd ..\agent; python -m pip install -r requirements.txt
```

Start everything from the repo root:

```powershell
.\start_all.ps1
```

Stop the services:

```powershell
.\stop_all.ps1
```

Open `frontend/index.html` in a browser for a simple practice UI.

