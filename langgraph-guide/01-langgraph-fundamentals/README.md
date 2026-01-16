# 01 - LangGraph Fundamentals

## 🎯 What You'll Learn

LangGraph is a library for building stateful, multi-actor applications with LLMs. In this module, you'll learn:

- **StateGraph**: Core graph structure
- **Nodes**: Individual processing steps
- **Edges**: Connections between nodes
- **Compilation**: Converting graphs to runnable format
- **Checkpointing**: Saving and resuming state

## 🧠 Core Concepts

### StateGraph
A `StateGraph` is a directed graph where:
- **Nodes** are functions that process state
- **Edges** define the flow between nodes
- **State** is passed and modified as it flows through the graph

### Nodes
- Functions that receive the current state
- Return updates to merge into the state
- Can be sync or async

### Edges
- **Regular edges**: Direct connections (A → B)
- **Conditional edges**: Choose next node based on logic
- **Entry point**: Where execution starts

### Checkpointing
- Saves state at each step
- Enables pause/resume functionality
- Critical for human-in-the-loop workflows

## 📝 Examples in This Folder

1. **`example_01_basic_graph.py`** - Your first StateGraph
2. **`example_02_conditional_edges.py`** - Dynamic routing
3. **`example_03_checkpointing.py`** - Save and resume
4. **`example_04_complete_workflow.py`** - Real-world example

## 🚀 Quick Start

```bash
# Run the basic example
python example_01_basic_graph.py

# Try conditional edges
python example_02_conditional_edges.py

# See checkpointing in action
python example_03_checkpointing.py
```

## 💡 Key Takeaways

1. **StateGraph** is the foundation of LangGraph
2. **Nodes** are just functions that process state
3. **Conditional edges** enable dynamic workflows
4. **Checkpointing** enables pause/resume and debugging
5. **Compilation** turns your graph definition into an executable

## ➡️ Next Steps

After mastering LangGraph fundamentals, move to:
- **02 - LangChain Basics** - Learn the components used in nodes
- **03 - State Management** - Deep dive into state handling
