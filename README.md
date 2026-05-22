# AI 医疗健康咨询助手 (Smart Medical Chatbot)

基于 RAG（检索增强生成）和 ReAct Agent 的智能医疗健康问答系统，为用户提供疾病症状、预防措施、用药指导、健康生活建议等方面的咨询服务，并支持个人健康报告生成。

## 功能特性

- **智能医疗问答**：基于 RAG 知识库回答疾病症状、预防、用药等健康问题
- **健康档案查询**：检索患者的健康体检数据并格式化呈现
- **健康报告生成**：根据患者档案数据自动生成个人健康评估报告
- **安全合规**：内置免责声明，急症优先就医提醒，拒绝非医疗类问题

## 技术栈

- **Python 3.11**
- **Streamlit** - Web UI
- **LangChain + LangGraph** - Agent 框架
- **ChromaDB** - 向量数据库
- **DashScope (Qwen)** - 大语言模型

## 项目结构

```
├── app.py                  # Streamlit 入口
├── agent/                  # Agent 实现
│   ├── react_agent.py
│   └── tools/
│       ├── agent_tools.py  # 工具函数
│       └── middleware.py   # 中间件
├── rag/                    # RAG 服务
│   ├── rag_service.py
│   └── vector_store.py
├── model/                  # 模型工厂
├── utils/                  # 工具函数
├── config/                 # 配置文件
├── prompts/                # 提示词
│   ├── main_prompt.txt     # 主提示词
│   ├── rag_summarize.txt   # RAG 总结提示词
│   └── report_prompt.txt   # 报告生成提示词
├── data/                   # 知识库文件
│   ├── 常见疾病症状与预防.txt
│   ├── 用药指南.txt
│   ├── 健康生活建议.txt
│   ├── 医疗合规与免责声明.txt
│   └── external/           # 患者健康档案
└── venv/                   # 虚拟环境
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

- `data/常见疾病症状与预防.txt` - 常见疾病的症状表现与预防措施
- `data/用药指南.txt` - 常用药物的基本用药指导
- `data/健康生活建议.txt` - 日常健康生活方式建议
- `data/医疗合规与免责声明.txt` - 医疗合规相关声明

## 许可证

MIT
