# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

智扫通 (Smart Robot Vacuum) - A Streamlit-based intelligent customer service chatbot for robot vacuum cleaners. The system uses a ReAct agent with RAG (Retrieval-Augmented Generation) to answer user questions about robot vacuum operation, troubleshooting, maintenance, and purchasing.

## Tech Stack

- **Python 3.11** (virtual environment in `venv/`)
- **Streamlit** - Web UI for chatbot interface
- **LangChain + LangGraph** - Agent framework with ReAct pattern
- **ChromaDB** - Vector store for RAG
- **DashScope (Qwen)** - Chat model (`qwen3-max`) and embeddings (`text-embedding-v4`)

## Architecture

```
app.py              # Streamlit entry point
├── agent/
│   ├── react_agent.py      # ReActAgent with middleware support
│   └── tools/
│       ├── agent_tools.py  # Tool definitions (rag_summarize, get_weather, etc.)
│       └── middleware.py   # Middleware (monitor_tool, log_before_model, dynamic_prompt)
├── rag/
│   ├── rag_service.py      # RagSummarizeService for RAG queries
│   └── vector_store.py     # VectorStoreService for ChromaDB operations
├── model/
│   └── factory.py          # Model factory for ChatTongyi and DashScopeEmbeddings
├── utils/
│   ├── config_handler.py   # YAML config loader (rag.yml, chroma.yml, etc.)
│   ├── path_tool.py        # Path utilities (get_project_root, get_abs_path)
│   ├── prompt_loader.py    # Load system prompts from prompts/*.txt
│   ├── file_handler.py     # PDF/TXT loaders, MD5 checksums
│   └── logger_handler.py   # Logging setup
├── config/
│   ├── agent.yml, rag.yml, chroma.yml, prompts.yml
├── prompts/
│   ├── main_prompt.txt, rag_summarize.txt, report_prompt.txt
└── data/                   # Knowledge base files (PDF, TXT)
```

## Key Components

### ReAct Agent (`agent/react_agent.py`)
- Uses LangChain's `create_agent` with tools and middleware
- Tools: `rag_summarize`, `get_weather`, `get_user_id`, `get_user_location`, `get_current_month`, `fetch_external_data`, `fill_context_for_report`
- Middleware: `monitor_tool` (logs tool calls), `log_before_model` (logs state), `report_prompt_switch` (dynamic prompt switching)

### RAG Service (`rag/rag_service.py`)
- `RagSummarizeService`: Retrieves documents from ChromaDB and summarizes with LLM
- `VectorStoreService`: Manages document loading, chunking, and MD5-based deduplication

### Configuration
All configs load from YAML files via `utils/config_handler.py`:
- `config/rag.yml`: Model names
- `config/chroma.yml`: Collection name, chunk settings, data paths
- `config/prompts.yml`: Prompt file paths
- `config/agent.yml`: External data path

## Commands

**Run the application:**
```bash
streamlit run app.py
```

**Initialize/rebuild vector store:**
```bash
python rag/vector_store.py
```

**Test individual components:**
```bash
python agent/react_agent.py      # Test agent with sample query
python rag/rag_service.py        # Test RAG summarization
```

## Configuration Notes

- Models are configured in `config/rag.yml` (currently uses DashScope/Qwen models)
- ChromaDB persists to `chroma_db/` directory
- Knowledge base files in `data/` are loaded automatically (PDF, TXT supported)
- MD5 checksums stored in `md5.text` to prevent duplicate embeddings
