"""
Example 01: Basic StateGraph
Learn the fundamentals of creating a simple LangGraph workflow
"""

import sys
sys.path.append('..')

from typing import TypedDict
from langgraph.graph import StateGraph, END
from shared_config import get_ollama_llm

# Step 1: Define your state schema
class AgentState(TypedDict):
    """State that flows through the graph"""
    messages: list[str]
    current_step: str
    result: str

# Step 2: Define node functions
def greet_user(state: AgentState) -> AgentState:
    """First node: Greet the user"""
    print("📍 Node: greet_user")
    return {
        "messages": state["messages"] + ["Hello! I'm your AI assistant."],
        "current_step": "greeting_complete"
    }

def process_request(state: AgentState) -> AgentState:
    """Second node: Process the user's request"""
    print("📍 Node: process_request")
    
    # Get LLM from shared config
    llm = get_ollama_llm()
    
    # Simple processing
    user_input = state.get("messages", [""])[0]
    response = llm.invoke(f"Respond briefly to: {user_input}")
    
    return {
        "messages": state["messages"] + [response.content],
        "current_step": "processing_complete"
    }

def finalize(state: AgentState) -> AgentState:
    """Third node: Finalize the conversation"""
    print("📍 Node: finalize")
    return {
        "messages": state["messages"] + ["Goodbye! Have a great day!"],
        "current_step": "complete",
        "result": "success"
    }

# Step 3: Build the graph
def create_basic_graph():
    """Create and compile a basic StateGraph"""
    
    # Initialize the graph with state schema
    workflow = StateGraph(AgentState)
    
    # Add nodes to the graph
    workflow.add_node("greet", greet_user)
    workflow.add_node("process", process_request)
    workflow.add_node("finish", finalize)
    
    # Define the edges (flow)
    workflow.set_entry_point("greet")      # Start here
    workflow.add_edge("greet", "process")  # greet → process
    workflow.add_edge("process", "finish") # process → finish
    workflow.add_edge("finish", END)        # finish → END
    
    # Compile the graph
    app = workflow.compile()
    
    return app

# Step 4: Run the graph
def main():
    """Run the basic graph example"""
    print("=" * 60)
    print("🚀 Example 01: Basic StateGraph")
    print("=" * 60)
    
    # Create the graph
    app = create_basic_graph()
    
    # Initial state
    initial_state = {
        "messages": ["What is LangGraph?"],
        "current_step": "start",
        "result": ""
    }
    
    print("\n📥 Initial State:")
    print(f"  User Input: {initial_state['messages'][0]}")
    
    # Execute the graph
    print("\n🔄 Executing Graph...\n")
    final_state = app.invoke(initial_state)
    
    # Display results
    print("\n" + "=" * 60)
    print("📤 Final State:")
    print("=" * 60)
    print(f"  Current Step: {final_state['current_step']}")
    print(f"  Result: {final_state['result']}")
    print(f"\n  All Messages:")
    for i, msg in enumerate(final_state['messages'], 1):
        print(f"    {i}. {msg[:100]}...")
    
    print("\n✅ Graph execution complete!")

if __name__ == "__main__":
    main()

"""
🎓 BEGINNER'S GUIDE:

1. STATE SCHEMA
   - TypedDict defines what data flows through the graph
   - Each node receives and updates this state
   
2. NODES
   - Regular Python functions
   - Take state as input
   - Return dictionary with updates
   - Updates are merged into existing state
   
3. GRAPH BUILDING
   - StateGraph(Schema) creates the graph
   - add_node() registers functions
   - add_edge() connects nodes
   - set_entry_point() sets starting node
   
4. EXECUTION
   - compile() makes graph executable
   - invoke() runs the graph with initial state
   - State flows through: greet → process → finish → END
   
5. KEY POINTS
   - State updates are shallow merged
   - Each node sees all previous state
   - Execution is sequential (greet, then process, then finish)
   
TRY THIS:
- Add a new node between 'greet' and 'process'
- Add more fields to the AgentState
- Print the state at each step to see how it evolves
"""
