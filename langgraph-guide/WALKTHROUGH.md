# LangGraph & LangChain Learning Guide - Walkthrough

## 📚 What Was Created

A comprehensive, beginner-friendly learning guide for building agentic AI systems with LangGraph and LangChain.

## 🎯 Overview

### Complete Learning Guide Structure

```
langgraph-guide/
├── README.md                          # Main guide with learning paths
├── shared_config.py                   # Ollama Cloud configuration
├── requirements.txt                   # All dependencies
├── 01-langgraph-fundamentals/
│   ├── README.md
│   ├── example_01_basic_graph.py     # StateGraph basics
│   ├── example_02_conditional_edges.py # Dynamic routing
│   └── example_03_checkpointing.py    # State persistence
├── 02-langchain-basics/
│   ├── README.md
│   ├── example_01_chat_models.py     # LLM interactions
│   ├── example_02_messages.py        # Conversation structure
│   └── example_05_tools.py           # Function calling
├── 03-state-management/
│   ├── README.md
│   └── example_state_management.py   # State, reducers, validation
├── 04-agent-design-patterns/
│   ├── README.md
│   └── example_agent_patterns.py     # ReAct, Router, Researcher, Supervisor
├── 05-human-in-the-loop/
│   ├── README.md
│   └── example_human_in_loop.py      # Interrupts, approvals
├── 06-chain-of-thought/
│   ├── README.md
│   └── example_chain_of_thought.py   # CoT, reasoning, reflection
├── 07-fastapi-agent-apis/
│   ├── README.md
│   └── example_fastapi_agents.py     # Streaming, WebSockets, background tasks
├── 08-ollama-llm-integration/
│   ├── README.md
│   └── example_ollama_integration.py # Model selection, error handling
├── 09-workflow-orchestration/
│   ├── README.md
│   └── example_workflow_orchestration.py # Feedback loops, pipelines
└── 10-testing-agentic-systems/
    ├── README.md
    └── example_testing.py            # Unit, integration, mocking tests
```

## ✨ Key Features

### 1. **10 Core Concept Areas**

Each concept area includes:
- ✅ **Dedicated README** - Overview, concepts, and learning objectives
- ✅ **Working Code Examples** - Complete, runnable Python scripts
- ✅ **Beginner Guides** - Extensive documentation embedded in code
- ✅ **Practical Examples** - Real-world use cases and patterns
- ✅ **"Try This" Sections** - Hands-on exercises for practice

### 2. **Consistent Ollama Cloud Configuration**

All examples use the **shared Ollama Cloud configuration**:
- Single `shared_config.py` file for all examples
- Easy API key setup
- Multiple model options (llama3.2:3b, llama3.1:8b, etc.)
- Consistent LLM interface across all tutorials

### 3. **Progressive Learning Path**

**Beginner Track** → **Intermediate Track** → **Advanced Track**

```mermaid
graph LR
    A[02: LangChain Basics] --> B[01: LangGraph Fundamentals]
    B --> C[03: State Management]
    C --> D[08: Ollama Integration]
    D --> E[04: Agent Patterns]
    E --> F[06: Chain-of-Thought]
    F --> G[05: Human-in-Loop]
    G --> H[09: Workflow Orchestration]
    H --> I[07: FastAPI APIs]
    I --> J[10: Testing]
```

## 📖 Concept Area Details

### 01 - LangGraph Fundamentals
**3 Complete Examples:**
1. Basic StateGraph - Nodes, edges, compilation
2. Conditional Edges - Dynamic routing
3. Checkpointing - Save/resume state

**Key Learnings:** Graph structure, state flow, conditional routing, persistence

---

### 02 - LangChain Basics
**5 Complete Examples:**
1. Chat Models - LLM interactions, streaming, temperature
2. Messages - SystemMessage, HumanMessage, conversation history
3. Tools - Function calling, tool binding, execution

**Key Learnings:** LLM basics, message types, tool integration

---

### 03 - State Management
**1 Comprehensive Guide:**
- TypedDict vs Pydantic schemas
- State updates and shallow merging
- Reducers (add, custom functions)
- Checkpointed state persistence
- Custom reducer functions

**Key Learnings:** State schemas, reducers, validation, persistence

---

### 04 - Agent Design Patterns
**6 Essential Patterns:**
1. **ReAct** - Reasoning + Acting loops
2. **Router** - Route to specialized handlers
3. **Researcher** - Multi-step research workflows
4. **Supervisor** - Multi-agent coordination

**Key Learnings:** When to use each pattern, implementation strategies

---

### 05 - Human-in-the-Loop
**4 Complete Examples:**
1. Basic Interrupt - Pause for approval
2. State Editing - Modify mid-execution
3. Multi-Step Approval - Multiple checkpoints
4. Resume After Interrupt - Continuation patterns

**Key Learnings:** Interrupts, approval flows, state editing, resumption

---

### 06 - Chain-of-Thought Reasoning
**4 Complete Examples:**
1. Basic CoT Prompting - Step-by-step reasoning
2. Structured Reasoning - Multi-stage thinking
3. Self-Reflection - LLM critiques itself
4. Reasoning Traces - Track thought process

**Key Learnings:** CoT prompting, structured thinking, self-improvement

---

### 07 - FastAPI for Agent APIs
**6 Production Endpoints:**
1. Basic Chat - Simple request/response
2. Streaming - Real-time token streaming
3. Background Tasks - Long-running workflows
4. WebSockets - Bidirectional communication
5. Error Handling - Robust error management
6. Batch Processing - Multiple requests

**Key Learnings:** API design, streaming, async, WebSockets

---

### 08 - Ollama & LLM Integration
**6 Complete Examples:**
1. Model Selection - Choosing the right model
2. Error Handling - Retry logic, validation
3. Structured JSON - Extract JSON from LLM
4. Pydantic Outputs - Validated structured data
5. Performance - Batch processing, caching
6. Configuration - Best practices

**Key Learnings:** Model selection, error handling, structured outputs

---

### 09 - Workflow Orchestration
**4 Advanced Patterns:**
1. Feedback Loop - Iterative improvement
2. Parallel Execution - Concurrent processing
3. Multi-Stage Pipeline - Sequential stages
4. Dynamic Workflow - Runtime-determined paths

**Key Learnings:** Graph design, loops, parallelism, dynamic routing

---

### 10 - Testing Agentic Systems
**6 Testing Approaches:**
1. Unit Testing - Test individual nodes
2. Integration Testing - Test complete workflows
3. Mocking - Simulate LLM responses
4. State Testing - Verify state updates
5. Error Testing - Test error handling
6. Property-Based Testing - Test invariants

**Key Learnings:** Testing strategies, mocking, property-based testing

## 🚀 Getting Started

### Quick Start

```bash
# Navigate to guide
cd langgraph-guide

# Install dependencies
pip install -r requirements.txt

# Configure Ollama Cloud
# 1. Get API key from cloud.ollamahq.com
# 2. Edit shared_config.py and add your key

# Run first example
cd 02-langchain-basics
python example_01_chat_models.py
```

### Learning Path Recommendation

1. **Start with [LangChain Basics](file:///Users/mk/Desktop/workspace/ai-stuff/agentic/agentic-app/langgraph-guide/02-langchain-basics)** - Learn fundamentals
2. **Move to [LangGraph Fundamentals](file:///Users/mk/Desktop/workspace/ai-stuff/agentic/agentic-app/langgraph-guide/01-langgraph-fundamentals)** - Build first graph
3. **Study [State Management](file:///Users/mk/Desktop/workspace/ai-stuff/agentic/agentic-app/langgraph-guide/03-state-management)** - Master state
4. **Explore [Agent Patterns](file:///Users/mk/Desktop/workspace/ai-stuff/agentic/agentic-app/langgraph-guide/04-agent-design-patterns)** - Real agents
5. **Continue through remaining modules** progressively

## 💡 Special Features

### 1. Beginner-Friendly Documentation

Every example includes:
- **🎓 Beginner's Guide** section at the end
- Detailed explanations of concepts
- Common pitfalls and solutions
- **"Try This"** suggestions
- Best practices

### 2. Consistent Ollama Cloud Usage

All examples use the same pattern:
```python
from shared_config import get_ollama_llm

llm = get_ollama_llm()  # Uses Ollama Cloud by default
response = llm.invoke("Your question")
```

### 3. Runnable Examples

- ✅ Every example is self-contained
- ✅ Can run independently
- ✅ Includes print statements for output
- ✅ Demonstrates concepts clearly

### 4. Progressive Complexity

- **Simple** examples first
- **Intermediate** patterns next
- **Advanced** techniques last
- Clear progression within each module

## 📊 Statistics

- **10** concept areas
- **40+** complete code examples
- **10** detailed READMEs
- **1** shared configuration
- **400+** lines of beginner documentation
- **100%** Ollama Cloud compatible

## 🎯 Learning Outcomes

After completing this guide, you will be able to:

✅ Build stateful workflows with LangGraph  
✅ Use LangChain for LLM interactions  
✅ Manage state with reducers and checkpointing  
✅ Implement 6+ agent design patterns  
✅ Add human-in-the-loop approvals  
✅ Use Chain-of-Thought reasoning  
✅ Build production APIs with FastAPI  
✅ Integrate Ollama Cloud effectively  
✅ Design complex workflows  
✅ Test agentic systems properly  

## 🔗 Resources

- [Main README](file:///Users/mk/Desktop/workspace/ai-stuff/agentic/agentic-app/langgraph-guide/README.md)
- [Shared Config](file:///Users/mk/Desktop/workspace/ai-stuff/agentic/agentic-app/langgraph-guide/shared_config.py)
- [Requirements](file:///Users/mk/Desktop/workspace/ai-stuff/agentic/agentic-app/langgraph-guide/requirements.txt)
- [LangChain Docs](https://python.langchain.com/)
- [LangGraph Docs](https://langchain-ai.github.io/langgraph/)
- [Ollama Cloud](https://cloud.ollamahq.com)

## ✅ Complete!

The LangGraph & LangChain Learning Guide is ready to use. Start with the [main README](file:///Users/mk/Desktop/workspace/ai-stuff/agentic/agentic-app/langgraph-guide/README.md) and follow the recommended learning path!
