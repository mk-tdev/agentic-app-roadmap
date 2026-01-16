"""
Example 02: Conditional Edges
Learn how to create dynamic routing based on state
"""

import sys
sys.path.append('..')

from typing import TypedDict, Literal
from langgraph.graph import StateGraph, END
from shared_config import get_ollama_llm

# State schema
class RouterState(TypedDict):
    """State for routing example"""
    question: str
    category: str
    answer: str
    processing_path: list[str]

# Node functions
def categorize_question(state: RouterState) -> RouterState:
    """Analyze and categorize the user's question"""
    print("📍 Node: categorize_question")
    
    llm = get_ollama_llm(temperature=0)
    
    prompt = f"""Categorize this question into ONE category:
    - math: mathematical calculations
    - code: programming questions
    - general: everything else
    
    Question: {state['question']}
    
    Respond with ONLY the category name (math/code/general)."""
    
    response = llm.invoke(prompt)
    category = response.content.strip().lower()
    
    print(f"  ➜ Categorized as: {category}")
    
    return {
        "category": category,
        "processing_path": state.get("processing_path", []) + ["categorize"]
    }

def handle_math(state: RouterState) -> RouterState:
    """Handle mathematical questions"""
    print("📍 Node: handle_math")
    
    llm = get_ollama_llm()
    
    prompt = f"""Solve this math problem step by step:
    {state['question']}
    
    Show your work."""
    
    response = llm.invoke(prompt)
    
    return {
        "answer": f"[MATH] {response.content}",
        "processing_path": state["processing_path"] + ["math"]
    }

def handle_code(state: RouterState) -> RouterState:
    """Handle coding questions"""
    print("📍 Node: handle_code")
    
    llm = get_ollama_llm()
    
    prompt = f"""Answer this programming question with code examples:
    {state['question']}"""
    
    response = llm.invoke(prompt)
    
    return {
        "answer": f"[CODE] {response.content}",
        "processing_path": state["processing_path"] + ["code"]
    }

def handle_general(state: RouterState) -> RouterState:
    """Handle general questions"""
    print("📍 Node: handle_general")
    
    llm = get_ollama_llm()
    
    response = llm.invoke(state['question'])
    
    return {
        "answer": f"[GENERAL] {response.content}",
        "processing_path": state["processing_path"] + ["general"]
    }

# Routing function
def route_question(state: RouterState) -> Literal["math", "code", "general"]:
    """
    Routing function: decides which node to visit next
    This is the KEY to conditional edges!
    """
    category = state.get("category", "general")
    print(f"🔀 Routing to: {category}")
    return category

# Build the graph
def create_router_graph():
    """Create a graph with conditional routing"""
    
    workflow = StateGraph(RouterState)
    
    # Add nodes
    workflow.add_node("categorize", categorize_question)
    workflow.add_node("math", handle_math)
    workflow.add_node("code", handle_code)
    workflow.add_node("general", handle_general)
    
    # Set entry point
    workflow.set_entry_point("categorize")
    
    # Add CONDITIONAL edge
    # After "categorize", route_question() decides where to go
    workflow.add_conditional_edges(
        "categorize",           # From this node
        route_question,         # Use this function to decide
        {
            "math": "math",     # If returns "math", go to math node
            "code": "code",     # If returns "code", go to code node
            "general": "general" # If returns "general", go to general node
        }
    )
    
    # All paths converge to END
    workflow.add_edge("math", END)
    workflow.add_edge("code", END)
    workflow.add_edge("general", END)
    
    return workflow.compile()

# Run example
def main():
    """Test the conditional routing"""
    print("=" * 60)
    print("🚀 Example 02: Conditional Edges")
    print("=" * 60)
    
    app = create_router_graph()
    
    # Test different question types
    test_questions = [
        "What is 15 * 24 + 37?",
        "How do I create a dictionary in Python?",
        "What is the capital of France?"
    ]
    
    for i, question in enumerate(test_questions, 1):
        print(f"\n{'='*60}")
        print(f"Test {i}: {question}")
        print('='*60)
        
        initial_state = {
            "question": question,
            "category": "",
            "answer": "",
            "processing_path": []
        }
        
        result = app.invoke(initial_state)
        
        print(f"\n📊 Results:")
        print(f"  Category: {result['category']}")
        print(f"  Path Taken: {' → '.join(result['processing_path'])}")
        print(f"  Answer: {result['answer'][:150]}...")
    
    print("\n✅ Conditional routing examples complete!")

if __name__ == "__main__":
    main()

"""
🎓 BEGINNER'S GUIDE:

1. CONDITIONAL EDGES
   - Regular add_edge(): A always goes to B
   - add_conditional_edges(): A goes to different nodes based on logic
   
2. ROUTING FUNCTION
   - Takes current state as input
   - Returns a string that maps to next node
   - Must return one of the keys in the mapping dict
   
3. FLOW EXAMPLE
   For "What is 2+2?":
   - categorize_question runs → sets category="math"
   - route_question reads category → returns "math"
   - Graph routes to math node
   - handle_math runs → generates answer
   - Flows to END
   
4. MAPPING DICT
   {
       "math": "math",      # If route returns "math", go to "math" node
       "code": "code",      # If route returns "code", go to "code" node
       "general": "general" # If route returns "general", go to "general" node
   }
   
5. WHY THIS MATTERS
   - Different questions need different processing
   - One graph can handle multiple workflows
   - Enables intelligent, dynamic behavior
   
TRY THIS:
- Add a new category ("science") with its own handler
- Make the routing function more complex
- Add a "fallback" route for unknown categories
"""
