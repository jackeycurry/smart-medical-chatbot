# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

AI 医疗健康咨询助手 (Smart Medical Chatbot) - 基于 RAG 和 ReAct Agent 的智能医疗健康问答系统。通过 Streamlit Web UI 为用户提供疾病症状、预防措施、用药指导、健康生活建议等方面的问答服务，并支持个人健康报告生成。

## Tech Stack

- **Python 3.11** (virtual environment in `venv/`)
- **Streamlit** - Web UI for chatbot interface
- **LangChain + LangGraph** - Agent framework with ReAct pattern
- **ChromaDB** - Vector store for RAG
- **DashScope (Qwen)** - Chat model (`qwen3-max`) and embeddings (`text-embedding-v4`)

## Architecture

### ReAct Agent + Middleware Pipeline

Agent 核心逻辑在 `agent/react_agent.py`，使用 LangChain 的 `create_agent`：

```
User Query → [Middleware: log_before_model] → Model → [Middleware: monitor_tool] → Tool Execution → ...
```

**工具** (`agent/tools/agent_tools.py`):
- `medical_rag_search` - 从医疗知识库检索疾病症状、预防、用药、健康建议等资料
- `get_patient_records` - 查询患者健康档案数据
- `get_patient_id` - 获取患者唯一标识
- `generate_health_report` - 触发健康报告生成流程

**中间件** (`agent/tools/middleware.py`):
- `monitor_tool`: 记录工具调用日志，`generate_health_report` 被调用时设置 `runtime.context["report"]=True`
- `log_before_model`: 模型调用前记录状态
- `report_prompt_switch`: 动态提示词切换，当 `context["report"]=True` 时加载 `report_prompt.txt` 而非 `main_prompt.txt`

### RAG 流程

```
Query → VectorStoreService (ChromaDB) → Retriever → RagSummarizeService → LLM Summarize → Answer
```

文档加载时通过 MD5 去重 (`md5.text`)，支持 PDF 和 TXT。

### Model 工厂模式

`model/factory.py` 使用抽象工厂模式创建模型实例：
- `ChatModelFactory` → `ChatTongyi` (通义千问聊天模型)
- `EmbeddingsFactory` → `DashScopeEmbeddings` (文本向量化)
- `chat_model` 和 `embedding_model` 是模块级单例，其他模块直接导入使用

### 配置加载

所有配置在模块导入时初始化 (`utils/config_handler.py`):
- `rag_conf`, `chroma_conf`, `prompts_conf`, `agent_conf` 是全局单例
- 相对路径通过 `get_abs_path()` 转换为项目根目录的绝对路径
- 配置文件均为 YAML 格式（`config/rag.yml`, `config/chroma.yml`, `config/prompts.yml`, `config/agent.yml`）

### 提示词管理

提示词文件在 `prompts/` 目录下：
- `main_prompt.txt` - Agent 主系统提示词（含安全约束和免责声明）
- `rag_summarize.txt` - RAG 总结提示词（用于检索结果的 LLM 总结）
- `report_prompt.txt` - 报告生成提示词（通过中间件动态切换）

### 日志

日志通过 `utils/logger_handler.py` 配置，同时输出到控制台和 `logs/` 目录下的文件。文件名包含时间戳，格式为 `{name}_{timestamp}.log`。

### 知识库

知识库文件在 `data/` 目录：
- `常见疾病症状与预防.txt`, `用药指南.txt`, `健康生活建议.txt`, `医疗合规与免责声明.txt`
- 患者健康档案: `data/external/patient_records.csv`（模拟患者数据，由 `agent_conf["external_data_path"]` 指定）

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
- **当前没有测试框架**，也没有 `requirements.txt`（依赖在 `venv/` 虚拟环境中管理）
