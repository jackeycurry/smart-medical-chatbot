# 智扫通机器人智能客服

基于 Streamlit + LangChain + RAG 的智能客服系统，为扫地机器人用户提供产品咨询、故障排除、维护保养等方面的问答服务。

## 功能特性

- 🤖 **智能问答**：回答用户关于扫地机器人的各类问题
- 📚 **RAG 知识库**：基于实际文档的检索增强生成
- 🧠 **ReAct Agent**：使用思维链推理提供准确答案
- 💬 **友好 UI**：基于 Streamlit 的交互式聊天界面

## 技术栈

- **Python 3.11**
- **Streamlit** - Web UI
- **LangChain + LangGraph** - Agent 框架
- **ChromaDB** - 向量数据库
- **DashScope (Qwen)** - 大语言模型

## 项目结构

```
├── app.py                  # Streamlit 入口
├── agent/                # Agent 实现
│   ├── react_agent.py
│   └── tools/
├── rag/                 # RAG 服务
│   ├── rag_service.py
│   └── vector_store.py
├── model/               # 模型工厂
├── utils/               # 工具函数
├── config/              # 配置文件
├── prompts/             # 提示词
├── data/               # 知识库文件
└── venv/               # 虚拟环境
```

## 快速开始

1. 创建虚拟环境并安装依赖：
```bash
python -m venv venv
venv\Scripts\activate  # Windows
pip install -r requirements.txt
```

2. 初始化向量数据库：
```bash
python rag/vector_store.py
```

3. 启动应用：
```bash
streamlit run app.py
```

## 配置

模型配置在 `config/rag.yml` 中设置，修改 `model_name` 和 `api_key` 为你的 DashScope 配置。

## 知识库

- `data/故障排除.txt` - 常见故障及解决方案
- `data/选购指南.txt` - 产品选购建议
- `data/维护保养.txt` - 使用维护指南
- `data/扫地机器人100问.txt` - 常见问题解答

## 许可证

MIT