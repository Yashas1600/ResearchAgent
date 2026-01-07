# Research Agent - AI-Powered Academic Paper Generator

An autonomous multi-step AI agent that generates complete academic papers from just a research topic.

## What You'll Learn

This project teaches you how to build **AI Agents** that:
- Maintain **state** (persistent memory across steps)
- Use **tools** (search APIs, LLMs, file operations)
- Make **decisions** (conditional logic & routing)
- **Iterate** (self-critique and revision loops)

## Architecture

```
Input: Research Topic
    ↓
[Planning Agent] → Creates research plan + search queries
    ↓
[Retrieval Agent] → Fetches papers from Semantic Scholar
    ↓
[Filter Agent] → Ranks papers by relevance
    ↓
[Extraction Agent] → Pulls key claims from papers
    ↓
[Writing Agent] → Generates paper sections
    ↓
[Critique Agent] → Evaluates quality
    ↓
[Decision Node] → Good enough? → Yes: Done / No: Revise
```

## Setup

### 1. Install Dependencies

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Configure API Keys

```bash
cp .env.example .env
# Edit .env and add your Anthropic API key
```

Get your API key: https://console.anthropic.com/

### 3. Run Minimal Example

```bash
python3 minimal_agent_example.py
```

This demonstrates core agent concepts with no dependencies.

### 4. Run Full Agent (Coming Soon)

```bash
python3 main.py "Transformers in Natural Language Processing"
```

## Project Structure

```
ResearchAgent/
├── minimal_agent_example.py  # Learn core concepts
├── main.py                    # Full agent entry point
├── src/
│   ├── state.py              # Agent state schema
│   ├── tools/                # Retrieval, extraction tools
│   │   ├── retrieval.py
│   │   └── extraction.py
│   ├── agents/               # Individual agent functions
│   │   ├── planner.py
│   │   ├── retriever.py
│   │   ├── extractor.py
│   │   ├── writer.py
│   │   └── critic.py
│   └── graph.py              # LangGraph orchestration
├── outputs/                   # Generated papers
└── requirements.txt
```

## Next Steps

1. ✅ Understand minimal example
2. ⏳ Build full agent system
3. ⏳ Add custom agents
4. ⏳ Improve paper quality with better prompts
5. ⏳ Add more data sources (arXiv, PubMed)

## Resources

- [LangGraph Docs](https://langchain-ai.github.io/langgraph/)
- [Semantic Scholar API](https://api.semanticscholar.org/)
- [Anthropic API](https://docs.anthropic.com/)
