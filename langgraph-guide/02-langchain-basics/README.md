# 02 - LangChain Basics

## 🎯 What You'll Learn

LangChain is the foundation for building LLM applications. This module covers:

- **Chat Models**: Interacting with LLMs
- **Messages**: Structuring conversations
- **Prompts**: Templating inputs
- **Output Parsers**: Extracting structured data
- **Tools**: Giving LLMs capabilities

## 🧠 Core Concepts

### Chat Models
- Interface to LLMs (OpenAI, Ollama, etc.)
- Send messages, get responses
- Support streaming and async

### Messages
- **SystemMessage**: Sets behavior/context
- **HumanMessage**: User input
- **AIMessage**: LLM response
- **ToolMessage**: Tool results

### Prompts
- Templates for consistent inputs
- Variables and placeholders
- Reusable prompt structures

### Output Parsers
- Convert LLM text to Python objects
- Pydantic models for structure
- JSON, lists, custom formats

### Tools
- Functions the LLM can call
- Parameters and descriptions
- Enable agentic behavior

## 📝 Examples in This Folder

1. **`example_01_chat_models.py`** - LLM basics
2. **`example_02_messages.py`** - Conversation structure
3. **`example_03_prompts.py`** - Prompt templates
4. **`example_04_output_parsers.py`** - Structured outputs
5. **`example_05_tools.py`** - Function calling

## 🚀 Quick Start

```bash
python example_01_chat_models.py
```

## ➡️ Next Steps

Move to **01 - LangGraph Fundamentals** to combine these concepts into workflows.
