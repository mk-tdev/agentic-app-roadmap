"""
Complete State Management Guide
All state management concepts in one comprehensive example
"""

import sys
sys.path.append('..')

from typing import TypedDict, Annotated
from operator import add
from langgraph.graph import StateGraph, END
from langgraph.checkpoint.memory import MemorySaver
from pydantic import BaseModel, Field

# ========== EXAMPLE 1: Basic State Schema ==========

class BasicState(TypedDict):
    """Simple state with basic types"""
    counter: int
    message: str
    tags: list[str]

def demo_basic_state():
    """Understand basic state updates"""
    print("\n" + "=" * 60)
    print("📝 Example 1: Basic State Updates")
    print("=" * 60)
    
    def increment(state: BasicState) -> BasicState:
        return {"counter": state["counter"] + 1}
    
    def add_message(state: BasicState) -> BasicState:
        return {"message": f"Count is {state['counter']}"}
    
    def add_tag(state: BasicState) -> BasicState:
        # ⚠️ This REPLACES the list (shallow merge)
        return {"tags": ["new-tag"]}
    
    workflow = StateGraph(BasicState)
    workflow.add_node("inc", increment)
    workflow.add_node("msg", add_message)
    workflow.add_node("tag", add_tag)
    
    workflow.set_entry_point("inc")
    workflow.add_edge("inc", "msg")
    workflow.add_edge("msg", "tag")
    workflow.add_edge("tag", END)
    
    app = workflow.compile()
    
    initial = {"counter": 5, "message": "", "tags": ["old-tag"]}
    result = app.invoke(initial)
    
    print(f"\n📊 Results:")
    print(f"   Counter: {initial['counter']} → {result['counter']}")
    print(f"   Message: {result['message']}")
    print(f"   Tags: {initial['tags']} → {result['tags']}")
    print(f"\n⚠️  Notice: 'old-tag' was REPLACED by 'new-tag' (shallow merge)")

# ========== EXAMPLE 2: Reducers ==========

class ReducerState(TypedDict):
    """State with custom reducers"""
    # Regular field (replaces on update)
    total: int
    
    # Annotated field with reducer (appends on update)
    messages: Annotated[list[str], add]  # add = operator.add = list concat

def demo_reducers():
    """Learn how reducers control state merging"""
    print("\n" + "=" * 60)
    print("📝 Example 2: Reducers")
    print("=" * 60)
    
    def step_one(state: ReducerState) -> ReducerState:
        return {
            "total": 10,
            "messages": ["Step 1 complete"]
        }
    
    def step_two(state: ReducerState) -> ReducerState:
        return {
            "total": 20,
            "messages": ["Step 2 complete"]
        }
    
    def step_three(state: ReducerState) -> ReducerState:
        return {
            "total": 30,
            "messages": ["Step 3 complete"]
        }
    
    workflow = StateGraph(ReducerState)
    workflow.add_node("s1", step_one)
    workflow.add_node("s2", step_two)
    workflow.add_node("s3", step_three)
    
    workflow.set_entry_point("s1")
    workflow.add_edge("s1", "s2")
    workflow.add_edge("s2", "s3")
    workflow.add_edge("s3", END)
    
    app = workflow.compile()
    
    initial = {"total": 0, "messages": ["Starting"]}
    result = app.invoke(initial)
    
    print(f"\n📊 Results:")
    print(f"   Total: {result['total']} (replaced each time)")
    print(f"   Messages: {result['messages']}")
    print(f"\n✅ Messages were APPENDED (thanks to 'add' reducer)")

# ========== EXAMPLE 3: Pydantic State ==========

class PydanticState(BaseModel):
    """Validated state using Pydantic"""
    user_id: str = Field(..., min_length=3)
    age: int = Field(..., ge=0, le=150)
    score: float = Field(default=0.0)
    history: list[str] = Field(default_factory=list)

def demo_pydantic_state():
    """Use Pydantic for validated state"""
    print("\n" + "=" * 60)
    print("📝 Example 3: Pydantic State")
    print("=" * 60)
    
    def validate_user(state: dict) -> dict:
        # Convert to Pydantic model
        user = PydanticState(**state)
        return {"score": user.age * 10.5}
    
    print("\n✅ Valid Input:")
    try:
        result = validate_user({
            "user_id": "user123",
            "age": 25,
            "history": []
        })
        print(f"   Score calculated: {result['score']}")
    except Exception as e:
        print(f"   Error: {e}")
    
    print("\n❌ Invalid Input (age too high):")
    try:
        validate_user({
            "user_id": "user456",
            "age": 200,
            "history": []
        })
    except Exception as e:
        print(f"   Error: {str(e)[:80]}...")

# ========== EXAMPLE 4: Checkpointed State ==========

class CheckpointedState(TypedDict):
    """State that persists across runs"""
    session_id: str
    visit_count: int
    last_action: str

def demo_checkpointed_state():
    """Persist state between executions"""
    print("\n" + "=" * 60)
    print("📝 Example 4: Checkpointed State Persistence")
    print("=" * 60)
    
    def track_visit(state: CheckpointedState) -> CheckpointedState:
        return {
            "visit_count": state["visit_count"] + 1,
            "last_action": "visited"
        }
    
    workflow = StateGraph(CheckpointedState)
    workflow.add_node("track", track_visit)
    workflow.set_entry_point("track")
    workflow.add_edge("track", END)
    
    checkpointer = MemorySaver()
    app = workflow.compile(checkpointer=checkpointer)
    
    # Same session, multiple runs
    session_config = {"configurable": {"thread_id": "session-123"}}
    
    print("\n🔄 Visit 1:")
    result1 = app.invoke(
        {"session_id": "session-123", "visit_count": 0, "last_action": ""},
        session_config
    )
    print(f"   Visit Count: {result1['visit_count']}")
    
    print("\n🔄 Visit 2 (same session):")
    result2 = app.invoke(result1, session_config)
    print(f"   Visit Count: {result2['visit_count']}")
    
    print("\n🔄 Visit 3 (same session):")
    result3 = app.invoke(result2, session_config)
    print(f"   Visit Count: {result3['visit_count']}")
    
    print("\n✅ State persisted across runs!")

# ========== EXAMPLE 5: Custom Reducer Function ==========

def merge_dicts(existing: dict, new: dict) -> dict:
    """Custom reducer that merges dictionaries"""
    result = existing.copy()
    result.update(new)
    return result

class CustomReducerState(TypedDict):
    """State with custom reducer"""
    metadata: Annotated[dict, merge_dicts]
    logs: Annotated[list[str], add]

def demo_custom_reducer():
    """Create and use custom reducers"""
    print("\n" + "=" * 60)
    print("📝 Example 5: Custom Reducer Functions")
    print("=" * 60)
    
    def add_metadata(state: CustomReducerState) -> CustomReducerState:
        return {
            "metadata": {"source": "api", "version": "1.0"},
            "logs": ["Added metadata"]
        }
    
    def update_metadata(state: CustomReducerState) -> CustomReducerState:
        return {
            "metadata": {"timestamp": "2024-01-15", "validated": True},
            "logs": ["Updated metadata"]
        }
    
    workflow = StateGraph(CustomReducerState)
    workflow.add_node("add", add_metadata)
    workflow.add_node("update", update_metadata)
    
    workflow.set_entry_point("add")
    workflow.add_edge("add", "update")
    workflow.add_edge("update", END)
    
    app = workflow.compile()
    
    result = app.invoke({"metadata": {}, "logs": []})
    
    print(f"\n📊 Final State:")
    print(f"   Metadata: {result['metadata']}")
    print(f"   Logs: {result['logs']}")
    print(f"\n✅ Dictionary fields were merged, not replaced!")

def main():
    """Run all state management examples"""
    print("=" * 60)
    print("🚀 State Management Complete Guide")
    print("=" * 60)
    
    demo_basic_state()
    demo_reducers()
    demo_pydantic_state()
    demo_checkpointed_state()
    demo_custom_reducer()
    
    print("\n✅ All examples complete!")

if __name__ == "__main__":
    main()

"""
🎓 BEGINNER'S GUIDE:

1. STATE UPDATES (Shallow Merge)
   state = {"counter": 5, "tags": ["a", "b"]}
   update = {"counter": 10}
   result = {"counter": 10, "tags": ["a", "b"]}  # counter replaced, tags kept

2. REDUCERS
   - Control HOW updates merge
   - Default: replace
   - Common: add (list concatenation)
   - Custom: any function(old, new) -> result

3. ANNOTATED FIELDS
   from typing import Annotated
   from operator import add
   
   class State(TypedDict):
       messages: Annotated[list, add]  # append instead of replace
   
4. COMMON REDUCERS
   - add: Concatenate lists
   - operator.or_: Merge dictionaries
   - max/min: Keep max/min value
   - custom function

5. PYDANTIC VALIDATION
   - Type checking
   - Value constraints
   - Default values
   - Automatic conversion
   - Better errors

6. CHECKPOINTING
   - Saves state after EACH node
   - Uses thread_id to group executions
   - MemorySaver: in-memory (testing)
   - SqliteSaver: persistent (production)

7. STATE BEST PRACTICES
   ✅ Use TypedDict for simple schemas
   ✅ Use Pydantic for validation
   ✅ Use reducers for lists/collections
   ✅ Keep state flat when possible
   ✅ Use checkpointing for long workflows

TRY THIS:
- Create a state that tracks a conversation history (use add reducer)
- Add Pydantic validation to ensure email format
- Create a custom reducer that keeps only unique items
- Build a workflow that persists user preferences across sessions
"""
