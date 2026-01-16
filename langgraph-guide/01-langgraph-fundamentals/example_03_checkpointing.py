"""
Example 03: Checkpointing
Learn how to save and resume graph execution
"""

import sys
sys.path.append('..')

from typing import TypedDict
from langgraph.graph import StateGraph, END
from langgraph.checkpoint.memory import MemorySaver
from shared_config import get_ollama_llm

# State schema
class CheckpointState(TypedDict):
    """State with step counter"""
    task: str
    steps_completed: list[str]
    current_output: str
    step_count: int

# Node functions
def step_one(state: CheckpointState) -> CheckpointState:
    """First processing step"""
    print("📍 Node: step_one - Analyzing task")
    
    llm = get_ollama_llm()
    response = llm.invoke(f"What are the key components of: {state['task']}")
    
    return {
        "steps_completed": state.get("steps_completed", []) + ["analysis"],
        "current_output": response.content,
        "step_count": state.get("step_count", 0) + 1
    }

def step_two(state: CheckpointState) -> CheckpointState:
    """Second processing step"""
    print("📍 Node: step_two - Planning approach")
    
    llm = get_ollama_llm()
    response = llm.invoke(f"Create a plan for: {state['task']}")
    
    return {
        "steps_completed": state["steps_completed"] + ["planning"],
        "current_output": response.content,
        "step_count": state["step_count"] + 1
    }

def step_three(state: CheckpointState) -> CheckpointState:
    """Third processing step"""
    print("📍 Node: step_three - Creating summary")
    
    llm = get_ollama_llm()
    response = llm.invoke(f"Summarize the solution for: {state['task']}")
    
    return {
        "steps_completed": state["steps_completed"] + ["summary"],
        "current_output": response.content,
        "step_count": state["step_count"] + 1
    }

# Build graph with checkpointing
def create_checkpoint_graph():
    """Create a graph with checkpoint support"""
    
    workflow = StateGraph(CheckpointState)
    
    # Add nodes
    workflow.add_node("step1", step_one)
    workflow.add_node("step2", step_two)
    workflow.add_node("step3", step_three)
    
    # Define flow
    workflow.set_entry_point("step1")
    workflow.add_edge("step1", "step2")
    workflow.add_edge("step2", "step3")
    workflow.add_edge("step3", END)
    
    # 🔑 KEY: Add checkpointer to save state after each step
    checkpointer = MemorySaver()
    app = workflow.compile(checkpointer=checkpointer)
    
    return app

def demo_basic_checkpointing():
    """Demo 1: Basic checkpoint save/resume"""
    print("\n" + "=" * 60)
    print("📝 Demo 1: Basic Checkpointing")
    print("=" * 60)
    
    app = create_checkpoint_graph()
    
    # Configuration with thread_id for saving/loading
    config = {"configurable": {"thread_id": "demo-1"}}
    
    initial_state = {
        "task": "Build a todo list app",
        "steps_completed": [],
        "current_output": "",
        "step_count": 0
    }
    
    print("\n🔄 Running graph with checkpointing...\n")
    final_state = app.invoke(initial_state, config)
    
    print(f"\n✅ Completed Steps: {', '.join(final_state['steps_completed'])}")
    print(f"   Total Steps: {final_state['step_count']}")

def demo_resume_from_checkpoint():
    """Demo 2: Resume from saved checkpoint"""
    print("\n" + "=" * 60)
    print("📝 Demo 2: Resume from Checkpoint")
    print("=" * 60)
    
    app = create_checkpoint_graph()
    config = {"configurable": {"thread_id": "demo-2"}}
    
    # Run first time (saves checkpoints automatically)
    print("\n🔄 First run (will save checkpoints)...\n")
    initial = {
        "task": "Create a weather app",
        "steps_completed": [],
        "current_output": "",
        "step_count": 0
    }
    app.invoke(initial, config)
    
    # Get state history
    print("\n📚 Checkpoint History:")
    print("=" * 60)
    
    history = list(app.get_state_history(config))
    print(f"Total checkpoints saved: {len(history)}\n")
    
    for i, checkpoint in enumerate(history[:5], 1):  # Show first 5
        state = checkpoint.values
        print(f"{i}. Steps: {state.get('steps_completed', [])} | Count: {state.get('step_count', 0)}")

def demo_replay_to_checkpoint():
    """Demo 3: Get state at specific checkpoint"""
    print("\n" + "=" * 60)
    print("📝 Demo 3: Access Specific Checkpoint")
    print("=" * 60)
    
    app = create_checkpoint_graph()
    config = {"configurable": {"thread_id": "demo-3"}}
    
    # Run the graph
    initial = {
        "task": "Design a chat bot",
        "steps_completed": [],
        "current_output": "",
        "step_count": 0
    }
    app.invoke(initial, config)
    
    # Get all checkpoints
    history = list(app.get_state_history(config))
    
    print(f"\n📊 Examining checkpoint #2 (after first step):")
    print("=" * 60)
    
    if len(history) >= 2:
        checkpoint_2 = history[-2]  # Second checkpoint
        state = checkpoint_2.values
        print(f"  Steps Completed: {state['steps_completed']}")
        print(f"  Step Count: {state['step_count']}")
        print(f"  Output: {state['current_output'][:100]}...")

# Main runner
def main():
    """Run all checkpoint demonstrations"""
    print("=" * 60)
    print("🚀 Example 03: Checkpointing")
    print("=" * 60)
    
    demo_basic_checkpointing()
    demo_resume_from_checkpoint()
    demo_replay_to_checkpoint()
    
    print("\n✅ All checkpoint demos complete!")

if __name__ == "__main__":
    main()

"""
🎓 BEGINNER'S GUIDE:

1. WHAT IS CHECKPOINTING?
   - Saves graph state after EACH node execution
   - Enables pause/resume workflows
   - Critical for human-in-the-loop patterns
   - Allows you to replay or debug execution

2. HOW TO ENABLE
   # Create checkpointer
   checkpointer = MemorySaver()
   
   # Compile with checkpointer
   app = workflow.compile(checkpointer=checkpointer)
   
   # Use config with thread_id
   config = {"configurable": {"thread_id": "unique-id"}}
   app.invoke(state, config)

3. THREAD_ID
   - Unique identifier for a conversation/workflow
   - Same thread_id = same checkpoint storage
   - Different thread_id = different checkpoint storage
   - Use user_id, session_id, or conversation_id

4. CHECKPOINT STRUCTURE
   Each checkpoint contains:
   - values: The state at that point
   - next: Which nodes to execute next
   - config: Configuration used
   - metadata: Additional info

5. USE CASES
   - Pause workflow for user input
   - Resume after interruption
   - Debug by replaying steps
   - Implement undo/redo
   - Audit trail of execution

6. MEMORY SAVER
   - MemorySaver(): In-memory storage (testing)
   - For production: Use SqliteSaver or PostgresSaver
   - Checkpoints persist between runs

TRY THIS:
- Run the graph, stop it mid-way, and resume
- Access state at different checkpoints
- Create a workflow that requires approval between steps
- Use different thread_ids and see separate checkpoint histories
"""
