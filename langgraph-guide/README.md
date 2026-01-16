# LangGraph & LangChain Learning Guide

A comprehensive beginner-friendly guide to building agentic AI systems with LangGraph and LangChain.

## 📚 What You'll Learn

This guide covers **10 core concept areas** with hands-on code examples:

1. **LangGraph Fundamentals** - StateGraph, nodes, edges, compilation, and checkpointing
2. **LangChain Basics** - Chat models, messages, prompts, output parsers, and tools
3. **State Management** - State schemas, updates, checkpointing, and reducers
4. **Agent Design Patterns** - ReAct, Router, Researcher, Analyzer, Writer, and Supervisor patterns
5. **Human-in-the-Loop** - Interrupts, approval flows, and state editing
6. **Chain-of-Thought Reasoning** - CoT prompting, structured thinking, and reasoning traces
7. **FastAPI for Agent APIs** - Streaming, background tasks, WebSockets
8. **Ollama & LLM Integration** - Model selection, error handling, structured outputs
9. **Workflow Orchestration** - Graph design, conditional routing, feedback loops
10. **Testing Agentic Systems** - Unit tests, integration tests, mocking, and property-based testing

## 🚀 Getting Started

### Prerequisites

```bash
# Python 3.10+
python --version

# Install dependencies
pip install langchain langchain-openai langgraph fastapi uvicorn pytest
```

### Ollama Cloud Setup

All examples use **Ollama Cloud** for LLM access. To get started:

1. **Get API Key**: Sign up at [cloud.ollamahq.com](https://cloud.ollamahq.com)
2. **Update Configuration**: Edit `shared_config.py` and add your API key:
   ```python
   OLLAMA_CLOUD_API_KEY = "your-api-key-here"
   ```

### Project Structure

```
langgraph-guide/
├── shared_config.py              # Ollama Cloud configuration (shared)
├── 01-langgraph-fundamentals/    # Start here!
├── 02-langchain-basics/
├── 03-state-management/
├── 04-agent-design-patterns/
├── 05-human-in-the-loop/
├── 06-chain-of-thought/
├── 07-fastapi-agent-apis/
├── 08-ollama-llm-integration/
├── 09-workflow-orchestration/
└── 10-testing-agentic-systems/
```

## 📖 Recommended Learning Path

### Beginner Track (Start here!)
1. **LangChain Basics** (folder 02) - Learn the fundamentals
2. **LangGraph Fundamentals** (folder 01) - Build your first graph
3. **State Management** (folder 03) - Master state handling
4. **Ollama & LLM Integration** (folder 08) - Deep dive into LLM config

### Intermediate Track
5. **Agent Design Patterns** (folder 04) - Build real agents
6. **Chain-of-Thought Reasoning** (folder 06) - Advanced reasoning
7. **Human-in-the-Loop** (folder 05) - Add approval flows
8. **Workflow Orchestration** (folder 09) - Complex workflows

### Advanced Track
9. **FastAPI for Agent APIs** (folder 07) - Production APIs
10. **Testing Agentic Systems** (folder 10) - Quality assurance

## 🎯 Each Folder Contains

- **`README.md`** - Beginner-friendly concept explanation
- **`example_*.py`** - Runnable code examples
- **`guide.md`** - Detailed tutorial with explanations
- **`requirements.txt`** - Specific dependencies (if any)

## 💡 Tips for Success

1. ✅ **Follow in order** if you're new to LangChain/LangGraph
2. ✅ **Run every example** - hands-on practice is key
3. ✅ **Read the guides** - understand the "why" not just the "how"
4. ✅ **Experiment** - modify examples and see what happens
5. ✅ **Build projects** - apply concepts to real problems

## 🆘 Getting Help

Each folder has detailed documentation. If you're stuck:
- Read the `guide.md` in that folder
- Check the code comments
- Review the error messages carefully
- Start with simpler examples

## 🔗 Resources

- [LangChain Docs](https://python.langchain.com/)
- [LangGraph Docs](https://langchain-ai.github.io/langgraph/)
- [Ollama Cloud](https://cloud.ollamahq.com)
- [FastAPI Docs](https://fastapi.tiangolo.com/)

---

**Ready to start?** Head to `02-langchain-basics/` to begin your journey! 🚀
