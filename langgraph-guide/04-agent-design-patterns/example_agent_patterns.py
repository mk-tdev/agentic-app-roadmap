"""
Agent Design Patterns - Complete Guide
6 essential patterns for building AI agents
"""

import sys
sys.path.append('..')

from typing import TypedDict, Literal, Annotated
from operator import add
from langgraph.graph import StateGraph, END
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage, SystemMessage
from shared_config import get_ollama_llm

# Sample tools for demos
@tool
def search_web(query: str) -> str:
    """Search the web (simulated)"""
    return f"Search results for: {query} - Found: Article about '{query}' with key insights."

@tool
def calculate(expression: str) -> str:
    """Calculate math expression"""
    try:
        return str(eval(expression, {"__builtins__": {}}, {}))
    except:
        return "Calculation error"

@tool
def analyze_data(data: str) -> str:
    """Analyze data (simulated)"""
    return f"Analysis of '{data}': Positive sentiment, 3 key themes identified."

# ========== PATTERN 1: ReAct (Reasoning + Acting) ==========

class ReActState(TypedDict):
    """State for ReAct pattern"""
    question: str
    thoughts: Annotated[list[str], add]
    actions: Annotated[list[str], add]
    observations: Annotated[list[str], add]
    answer: str
    iteration: int

def demo_react_pattern():
    """ReAct: Reasoning and Acting in loops"""
    print("\n" + "=" * 60)
    print("🤖 Pattern 1: ReAct (Reasoning + Acting)")
    print("=" * 60)
    print("Purpose: Agent reasons about problem, takes actions, observes results")
    
    def reason(state: ReActState) -> ReActState:
        """Think about what to do next"""
        llm = get_ollama_llm()
        
        prompt = f"""Question: {state['question']}
        
Previous thoughts: {state['thoughts']}
Previous actions: {state['actions']}

What should we do next? Think step by step."""
        
        thought = llm.invoke(prompt).content
        return {
            "thoughts": [thought[:100]],
            "iteration": state["iteration"] + 1
        }
    
    def act(state: ReActState) -> ReActState:
        """Take action based on reasoning"""
        action = f"Search for: {state['question']}"
        result = search_web.invoke(state['question'])
        
        return {
            "actions": [action],
            "observations": [result]
        }
    
    def decide_continue(state: ReActState) -> Literal["reason", "finish"]:
        """Decide if we need more iterations"""
        if state["iteration"] >= 2 or state["observations"]:
            return "finish"
        return "reason"
    
    def finish(state: ReActState) -> ReActState:
        """Formulate final answer"""
        llm = get_ollama_llm()
        
        prompt = f"""Based on these observations: {state['observations']}
Answer: {state['question']}"""
        
        answer = llm.invoke(prompt).content
        return {"answer": answer}
    
    # Build graph
    workflow = StateGraph(ReActState)
    workflow.add_node("reason", reason)
    workflow.add_node("act", act)
    workflow.add_node("finish", finish)
    
    workflow.set_entry_point("reason")
    workflow.add_edge("reason", "act")
    workflow.add_conditional_edges("act", decide_continue, {
        "reason": "reason",
        "finish": "finish"
    })
    workflow.add_edge("finish", END)
    
    app = workflow.compile()
    
    result = app.invoke({
        "question": "What is machine learning?",
        "thoughts": [],
        "actions": [],
        "observations": [],
        "answer": "",
        "iteration": 0
    })
    
    print(f"\n✅ Answer: {result['answer'][:150]}...")
    print(f"📊 Iterations: {result['iteration']}, Actions: {len(result['actions'])}")

# ========== PATTERN 2: Router ==========

class RouterState(TypedDict):
    """State for Router pattern"""
    query: str
    category: str
    result: str

def demo_router_pattern():
    """Router: Route to specialized handlers"""
    print("\n" + "=" * 60)
    print("🤖 Pattern 2: Router")
    print("=" * 60)
    print("Purpose: Route queries to specialized agents/handlers")
    
    def categorize(state: RouterState) -> RouterState:
        """Categorize the query"""
        llm = get_ollama_llm(temperature=0)
        
        prompt = f"""Categorize this query as: technical, creative, or factual
Query: {state['query']}
Respond with ONLY the category."""
        
        category = llm.invoke(prompt).content.strip().lower()
        return {"category": category if category in ["technical", "creative", "factual"] else "factual"}
    
    def handle_technical(state: RouterState) -> RouterState:
        """Technical query handler"""
        return {"result": f"[TECHNICAL] Analyzing: {state['query']}"}
    
    def handle_creative(state: RouterState) -> RouterState:
        """Creative query handler"""
        return {"result": f"[CREATIVE] Generating ideas for: {state['query']}"}
    
    def handle_factual(state: RouterState) -> RouterState:
        """Factual query handler"""
        return {"result": f"[FACTUAL] Looking up: {state['query']}"}
    
    def route(state: RouterState) -> str:
        """Route based on category"""
        return state["category"]
    
    # Build graph
    workflow = StateGraph(RouterState)
    workflow.add_node("categorize", categorize)
    workflow.add_node("technical", handle_technical)
    workflow.add_node("creative", handle_creative)
    workflow.add_node("factual", handle_factual)
    
    workflow.set_entry_point("categorize")
    workflow.add_conditional_edges("categorize", route, {
        "technical": "technical",
        "creative": "creative",
        "factual": "factual"
    })
    workflow.add_edge("technical", END)
    workflow.add_edge("creative", END)
    workflow.add_edge("factual", END)
    
    app = workflow.compile()
    
    queries = [
        "How do I implement a binary search tree?",
        "Write a poem about coding",
        "Who invented Python?"
    ]
    
    for query in queries:
        result = app.invoke({"query": query, "category": "", "result": ""})
        print(f"\n📍 {query}")
        print(f"   → {result['result']}")

# ========== PATTERN 3: Researcher ==========

class ResearcherState(TypedDict):
    """State for Researcher pattern"""
    topic: str
    queries: Annotated[list[str], add]
    findings: Annotated[list[str], add]
    report: str

def demo_researcher_pattern():
    """Researcher: Multi-step research workflow"""
    print("\n" + "=" * 60)
    print("🤖 Pattern 3: Researcher")
    print("=" * 60)
    print("Purpose: Gather information systematically")
    
    def generate_queries(state: ResearcherState) -> ResearcherState:
        """Generate research queries"""
        llm = get_ollama_llm()
        
        prompt = f"Generate 2 search queries to research: {state['topic']}"
        response = llm.invoke(prompt).content
        
        queries = [f"Query about {state['topic']}-aspect1", f"Query about {state['topic']}-aspect2"]
        return {"queries": queries}
    
    def gather_info(state: ResearcherState) -> ResearcherState:
        """Execute searches and gather findings"""
        findings = []
        for query in state["queries"]:
            result = search_web.invoke(query)
            findings.append(result)
        
        return {"findings": findings}
    
    def synthesize(state: ResearcherState) -> ResearcherState:
        """Create final report"""
        llm = get_ollama_llm()
        
        prompt = f"""Create a brief report on: {state['topic']}
Based on findings: {state['findings']}"""
        
        report = llm.invoke(prompt).content
        return {"report": report}
    
    # Build graph
    workflow = StateGraph(ResearcherState)
    workflow.add_node("generate", generate_queries)
    workflow.add_node("gather", gather_info)
    workflow.add_node("synthesize", synthesize)
    
    workflow.set_entry_point("generate")
    workflow.add_edge("generate", "gather")
    workflow.add_edge("gather", "synthesize")
    workflow.add_edge("synthesize", END)
    
    app = workflow.compile()
    
    result = app.invoke({"topic": "LangGraph", "queries": [], "findings": [], "report": ""})
    
    print(f"\n📊 Queries: {len(result['queries'])}")
    print(f"📚 Findings: {len(result['findings'])}")
    print(f"📄 Report: {result['report'][:100]}...")

# ========== PATTERN 4: Supervisor ==========

class SupervisorState(TypedDict):
    """State for Supervisor pattern"""
    task: str
    assigned_to: str
    worker_results: Annotated[list[str], add]
    final_output: str

def demo_supervisor_pattern():
    """Supervisor: Coordinate multiple workers"""
    print("\n" + "=" * 60)
    print("🤖 Pattern 4: Supervisor")
    print("=" * 60)
    print("Purpose: Delegate work to specialized workers")
    
    def supervisor(state: SupervisorState) -> SupervisorState:
        """Decide which worker to use"""
        llm = get_ollama_llm(temperature=0)
        
        prompt = f"""Assign this task to: researcher, analyzer, or writer
Task: {state['task']}
Respond with ONLY the worker name."""
        
        assignment = llm.invoke(prompt).content.strip().lower()
        return {"assigned_to": assignment if assignment in ["researcher", "analyzer", "writer"] else "writer"}
    
    def researcher_worker(state: SupervisorState) -> SupervisorState:
        """Research worker"""
        result = f"Researched: {state['task']}"
        return {"worker_results": [result]}
    
    def analyzer_worker(state: SupervisorState) -> SupervisorState:
        """Analysis worker"""
        result = f"Analyzed: {state['task']}"
        return {"worker_results": [result]}
    
    def writer_worker(state: SupervisorState) -> SupervisorState:
        """Writing worker"""
        result = f"Wrote about: {state['task']}"
        return {"worker_results": [result]}
    
    def route_to_worker(state: SupervisorState) -> str:
        return state["assigned_to"]
    
    def finalize(state: SupervisorState) -> SupervisorState:
        """Compile worker results"""
        return {"final_output": f"Completed: {', '.join(state['worker_results'])}"}
    
    # Build graph
    workflow = StateGraph(SupervisorState)
    workflow.add_node("supervisor", supervisor)
    workflow.add_node("researcher", researcher_worker)
    workflow.add_node("analyzer", analyzer_worker)
    workflow.add_node("writer", writer_worker)
    workflow.add_node("finalize", finalize)
    
    workflow.set_entry_point("supervisor")
    workflow.add_conditional_edges("supervisor", route_to_worker, {
        "researcher": "researcher",
        "analyzer": "analyzer",
        "writer": "writer"
    })
    workflow.add_edge("researcher", "finalize")
    workflow.add_edge("analyzer", "finalize")
    workflow.add_edge("writer", "finalize")
    workflow.add_edge("finalize", END)
    
    app = workflow.compile()
    
    result = app.invoke({
        "task": "Create documentation for LangGraph",
        "assigned_to": "",
        "worker_results": [],
        "final_output": ""
    })
    
    print(f"\n✅ Assigned to: {result['assigned_to']}")
    print(f"📦 Output: {result['final_output']}")

def main():
    """Run all agent pattern examples"""
    print("=" * 60)
    print("🚀 Agent Design Patterns - Complete Guide")
    print("=" * 60)
    
    demo_react_pattern()
    demo_router_pattern()
    demo_researcher_pattern()
    demo_supervisor_pattern()
    
    print("\n✅ All patterns demonstrated!")

if __name__ == "__main__":
    main()

"""
🎓 BEGINNER'S GUIDE:

1. ReAct PATTERN
   - Reason → Act → Observe → Repeat
   - Best for: Problem-solving, tool use
   - Example: Research assistant, coding agent

2. ROUTER PATTERN
   - Categorize → Route and specialized handler
   - Best for: Multiple domains
   - Example: Customer service bot

3. RESEARCHER PATTERN
   - Generate queries → Gather → Synthesize
   - Best for: Information gathering
   - Example: Market research, literature review

4. ANALYZER PATTERN
   - Load data → Process → Generate insights
   - Best for: Data analysis tasks
   - Example: Log analysis, report generation

5. WRITER PATTERN
   - Plan → Draft → Refine → Finalize
   - Best for: Content creation
   - Example: Blog posts, documentation

6. SUPERVISOR PATTERN
   - Delegate → Workers execute → Aggregate
   - Best for: Complex multi-agent systems
   - Example: Software development team

WHEN TO USE WHAT?
- Single task + tools? → ReAct
- Multiple domains? → Router
- Need information? → Researcher
- Analyzing data? → Analyzer
- Creating content? → Writer
- Complex workflow? → Supervisor

TRY THIS:
- Combine patterns (Router + ReAct)
- Add human approval to Supervisor
- Create a custom pattern for your use case
- Chain multiple patterns together
"""
