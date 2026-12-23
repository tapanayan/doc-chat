# DocChat — Python RAG + MCP Service

DocChat is a production-shaped retrieval-augmented generation (RAG) service written in Python. It ingests a document corpus, splits it into overlapping chunks, embeds the chunks, and stores them in a local ChromaDB vector store. Questions are answered over a FastAPI REST API, with every response citing the source chunks it was grounded in — so answers can be verified, not just trusted.

The same retrieval layer is exposed as an MCP (Model Context Protocol) server, allowing LLM clients to search the document corpus directly as a tool. This mirrors a pattern I have built professionally in Java: an AI chatbot answering from system documentation, with an MCP server letting users act through chat.

**Status:** Work in progress, built in public session by session. See the checklist below for what exists today.

## Why this project

My production background is Java (Spring Boot microservices, legacy modernization, an MCP server for AI chatbots). I built DocChat to work in the GenAI ecosystem's native stack — Python, FastAPI, LangChain — and to be able to discuss chunking, retrieval quality, and guardrails from code I wrote, not tutorials I watched.

## Architecture

```mermaid
flowchart LR
    Docs[Markdown / text docs] --> Ingest[Ingestion: chunk + embed]
    Ingest --> Chroma[(ChromaDB)]
    User -->|POST /ask| API[FastAPI service]
    API --> Chroma
    API -->|answer + citations| User
    LLM[LLM client] -->|search_docs tool| MCP[MCP server]
    MCP --> Chroma
```

## Stack

Python 3.12 · FastAPI · LangChain · ChromaDB · MCP Python SDK · Pydantic · pytest

## Running it

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # fill in your own keys; never commit .env
PYTHONPATH=src python -m pytest -q
```

## Design decisions

- **Overlapping chunks** so a sentence cut at a chunk boundary still appears whole in the next chunk.
- **Citations on every answer** — grounded responses a reader can verify.
- **Typed models throughout** (type hints + Pydantic at API boundaries).
- **Retrieval evaluation** against a hand-built question set, because an AI feature without measurement is just a demo.
- **Prompt-injection guardrails** on ingested content and user input.