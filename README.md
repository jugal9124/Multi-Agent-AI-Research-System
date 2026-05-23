# 🔬 Multi-Agent Research System

An autonomous AI pipeline that researches any topic end-to-end — from web search to polished, critic-reviewed report.

![Python](https://img.shields.io/badge/Python-3.11+-blue?style=flat-square)
![LangGraph](https://img.shields.io/badge/LangGraph-multi--agent-green?style=flat-square)
![Streamlit](https://img.shields.io/badge/UI-Streamlit-purple?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-gray?style=flat-square)

---

## Overview

This project implements a fully automated, multi-agent research pipeline. You give it a topic — it searches the web, scrapes authoritative sources, drafts a structured report, and runs it through a critic agent for quality feedback. No manual steps required.

Built with **LangChain**, it showcases how multiple specialized agents can be orchestrated into a reliable, sequential workflow.

---

## Pipeline

🔍 Search Agent  →  📖 Reader Agent  →  ✍️ Writer Chain  →  🧠 Critic Chain

| Step | Agent | What it does |
|------|-------|-------------|
| 1 | **Search Agent** | Queries the web for recent, reliable information on the topic |
| 2 | **Reader Agent** | Picks the most relevant URL and scrapes it for deeper content |
| 3 | **Writer Chain** | Combines search + scraped data into a structured research report |
| 4 | **Critic Chain** | Reviews the report and provides quality feedback |

---

## Project Structure
multi-agent-research/
├── agents.py          # Agent & chain definitions
├── pipeline.py        # Core orchestration logic
├── app.py             # Streamlit UI
├── tools.py           # Custom LangChain tools
├── pyproject.toml
├── requirements.txt
└── .env               # API keys (not committed)

---

## Quick Start

```bash
# 1. Clone & install
git clone https://github.com/jugal9124/multi-agent-research.git
cd multi-agent-research
uv add -r requirements.txt

# 2. Add your API keys
cp .env.example .env
# Then edit .env with your OPENAI_API_KEY and TAVILY_API_KEY (or whichever LLM you use)

# 3a. Run in terminal
python pipeline.py

# 3b. Run with Streamlit UI
streamlit run app.py
```

---

## Features

- **4-stage autonomous pipeline** — search, scrape, write, review
- **Streamlit UI** with live stage tracking and progress updates
- **Downloadable reports** — export the full output as a `.txt` file
- **Terminal mode** — run `pipeline.py` directly without the UI
- Clean separation of concerns — agents, tools, pipeline, and UI are all independent modules

---

## Tech Stack

- [LangChain](https://python.langchain.com/) + [LangGraph](https://langchain-ai.github.io/langgraph/) — agent orchestration
- [Streamlit](https://streamlit.io/) — web UI
- [uv](https://github.com/astral-sh/uv) — fast Python package manager
- OpenAI / Anthropic — LLM backbone

---

## License

MIT