"""
Human-in-the-Loop - Complete Guide
Learn how to add human oversight to agent workflows
"""

import sys
sys.path.append('..')

from typing import TypedDict
from langgraph.graph import StateGraph, END
from langgraph.checkpoint.memory import MemorySaver
from langgraph.types import interrupt
from shared_config import get_ollama_llm

# ========== EXAMPLE 1: Basic Interrupt ==========

class ApprovalState(TypedDict):
    """State for approval workflow"""
    request: str
    plan: str
    approved: bool
    result: str

def demo_basic_interrupt():
    """Pause workflow for human approval"""
    print("\n" + "=" * 60)
    print("📝 Example 1: Basic Interrupt for Approval")
    print("=" * 60)
    
    def create_plan(state: ApprovalState) -> ApprovalState:
        """Create a plan that needs approval"""
        llm = get_ollama_llm()
        
        prompt = f"Create a plan for: {state['request']}"
        plan = llm.invoke(prompt).content
        
        return {"plan": plan[:100] + "..."}
    
    def ask_approval(state: ApprovalState) -> ApprovalState:
        """Request human approval"""
        print(f"\n🔔 INTERRUPT: Review this plan:")
        print(f"   {state['plan']}")
        print(f"\n   In a real system, this would wait for user approval.")
        print(f"   For demo, we'll auto-approve.\n")
        
        # In real app: interrupt("review_plan")
        # This pauses execution and returns control to user
        
        return {"approved": True}  # Auto-approve for demo
    
    def execute_plan(state: ApprovalState) -> ApprovalState:
        """Execute after approval"""
        if not state["approved"]:
            return {"result": "Plan rejected"}
        
        return {"result": f"Executed plan successfully!"}
    
    # Build graph
    workflow = StateGraph(ApprovalState)
    workflow.add_node("plan", create_plan)
    workflow.add_node("approve", ask_approval)
    workflow.add_node("execute", execute_plan)
    
    workflow.set_entry_point("plan")
    workflow.add_edge("plan", "approve")
    workflow.add_edge("approve", "execute")
    workflow.add_edge("execute", END)
    
    checkpointer = MemorySaver()
    app = workflow.compile(checkpointer=checkpointer)
    
    config = {"configurable": {"thread_id": "approval-demo"}}
    
    result = app.invoke({
        "request": "Deploy new feature",
        "plan": "",
        "approved": False,
        "result": ""
    }, config)
    
    print(f"✅ Final Result: {result['result']}")

# ===== EXAMPLE 2: State Editing During Execution ==========

class EditableState(TypedDict):
    """State that can be edited mid-execution"""
    user_input: str
    draft: str
    revisions: int
    final: str

def demo_state_editing():
    """Edit state during workflow execution"""
    print("\n" + "=" * 60)
    print("📝 Example 2: State Editing")
    print("=" * 60)
    
    def generate_draft(state: EditableState) -> EditableState:
        """Generate initial draft"""
        llm = get_ollama_llm()
        
        draft = llm.invoke(f"Write a short intro for: {state['user_input']}").content
        return {"draft": draft[:80] + "..."}
    
    def review_point(state: EditableState) -> EditableState:
        """Pause for potential edits"""
        print(f"\n🔔 REVIEW POINT:")
        print(f"   Draft: {state['draft']}")
        print(f"   User could edit draft here...")
        print(f"   (Auto-continuing for demo)\n")
        
        # In real app: interrupt("review_draft")
        # User could update state here
        
        return {"revisions": state.get("revisions", 0) + 1}
    
    def finalize(state: EditableState) -> EditableState:
        """Finalize the content"""
        return {"final": state["draft"]}
    
    # Build graph
    workflow = StateGraph(EditableState)
    workflow.add_node("draft", generate_draft)
    workflow.add_node("review", review_point)
    workflow.add_node("finalize", finalize)
    
    workflow.set_entry_point("draft")
    workflow.add_edge("draft", "review")
    workflow.add_edge("review", "finalize")
    workflow.add_edge("finalize", END)
    
    checkpointer = MemorySaver()
    app = workflow.compile(checkpointer=checkpointer)
    
    config = {"configurable": {"thread_id": "edit-demo"}}
    
    result = app.invoke({
        "user_input": "LangGraph tutorial",
        "draft": "",
        "revisions": 0,
        "final": ""
    }, config)
    
    print(f"✅ Final: {result['final']}")
    print(f"📊 Revisions: {result['revisions']}")

# ========== EXAMPLE 3: Multi-Step Approval ==========

class MultiApprovalState(TypedDict):
    """State for multi-step approval workflow"""
    task: str
    steps: list[str]
    current_step: int
    approvals: list[bool]
    completed: bool

def demo_multi_step_approval():
    """Multiple approval points in one workflow"""
    print("\n" + "=" * 60)
    print("📝 Example 3: Multi-Step Approval")
    print("=" * 60)
    
    def plan_steps(state: MultiApprovalState) -> MultiApprovalState:
        """Create multi-step plan"""
        steps = [
            "Step 1: Analyze requirements",
            "Step 2: Design solution",
            "Step 3: Implement changes",
            "Step 4: Test and deploy"
        ]
        return {"steps": steps, "current_step": 0}
    
    def execute_step(state: MultiApprovalState) -> MultiApprovalState:
        """Execute current step"""
        step_index = state["current_step"]
        step = state["steps"][step_index]
        
        print(f"\n🔄 Executing: {step}")
        
        return {"current_step": step_index + 1}
    
    def request_approval(state: MultiApprovalState) -> MultiApprovalState:
        """Request approval for completed step"""
        step_index = state["current_step"] - 1
        step = state["steps"][step_index]
        
        print(f"🔔 APPROVAL NEEDED: {step}")
        print(f"   (Auto-approving for demo)")
        
        # In real app: interrupt(f"approve_step_{step_index}")
        
        approvals = state.get("approvals", [])
        approvals.append(True)
        
        return {"approvals": approvals}
    
    def check_if_done(state: MultiApprovalState) -> str:
        """Check if all steps complete"""
        if state["current_step"] >= len(state["steps"]):
            return "finish"
        return "continue"
    
    def finish(state: MultiApprovalState) -> MultiApprovalState:
        """Mark workflow complete"""
        return {"completed": True}
    
    # Build graph
    workflow = StateGraph(MultiApprovalState)
    workflow.add_node("plan", plan_steps)
    workflow.add_node("execute", execute_step)
    workflow.add_node("approve", request_approval)
    workflow.add_node("finish", finish)
    
    workflow.set_entry_point("plan")
    workflow.add_edge("plan", "execute")
    workflow.add_edge("execute", "approve")
    workflow.add_conditional_edges("approve", check_if_done, {
        "continue": "execute",
        "finish": "finish"
    })
    workflow.add_edge("finish", END)
    
    checkpointer = MemorySaver()
    app = workflow.compile(checkpointer=checkpointer)
    
    config = {"configurable": {"thread_id": "multi-approval"}}
    
    result = app.invoke({
        "task": "Deploy application",
        "steps": [],
        "current_step": 0,
        "approvals": [],
        "completed": False
    }, config)
    
    print(f"\n✅ Completed: {result['completed']}")
    print(f"📊 Approvals: {len(result['approvals'])} / {len(result['steps'])}")

# ========== EXAMPLE 4: Resuming After Interrupt ==========

def demo_resume_after_interrupt():
    """Resume execution after human intervention"""
    print("\n" + "=" * 60)
    print("📝 Example 4: Resume After Interrupt")
    print("=" * 60)
    
    class ResumeState(TypedDict):
        data: str
        validated: bool
        processed: bool
    
    def process_data(state: ResumeState) -> ResumeState:
        """Process data"""
        return {"processed": True}
    
    def validate(state: ResumeState) -> ResumeState:
        """Validation checkpoint"""
        print("🔔 CHECKPOINT: Validating data...")
        print("   (In real app, user could fix data here)")
        return {"validated": True}
    
    def finalize(state: ResumeState) -> ResumeState:
        """Finalize processing"""
        return {"data": state["data"] + " [FINALIZED]"}
    
    workflow = StateGraph(ResumeState)
    workflow.add_node("process", process_data)
    workflow.add_node("validate", validate)
    workflow.add_node("finalize", finalize)
    
    workflow.set_entry_point("process")
    workflow.add_edge("process", "validate")
    workflow.add_edge("validate", "finalize")
    workflow.add_edge("finalize", END)
    
    checkpointer = MemorySaver()
    app = workflow.compile(checkpointer=checkpointer)
    
    config = {"configurable": {"thread_id": "resume-demo"}}
    
    # Run workflow
    result = app.invoke({
        "data": "User data",
        "validated": False,
        "processed": False
    }, config)
    
    print(f"\n✅ Final: {result['data']}")
    
    # Show checkpoint history
    history = list(app.get_state_history(config))
    print(f"📚 Checkpoints saved: {len(history)}")

def main():
    """Run all human-in-the-loop examples"""
    print("=" * 60)
    print("🚀 Human-in-the-Loop - Complete Guide")
    print("=" * 60)
    
    demo_basic_interrupt()
    demo_state_editing()
    demo_multi_step_approval()
    demo_resume_after_interrupt()
    
    print("\n✅ All examples complete!")

if __name__ == "__main__":
    main()

"""
🎓 BEGINNER'S GUIDE:

1. WHY HUMAN-IN-THE-LOOP?
   - Critical actions need oversight
   - Validate LLM outputs
   - Handle edge cases
   - Comply with regulations
   - Build trust in AI systems

2. INTERRUPT MECHANISM
   from langgraph.types import interrupt
   
   def node(state):
       # Pause here for user input
       user_input = interrupt("reason_for_pause")
       return {"data": user_input}

3. HOW INTERRUPTS WORK
   1. Graph runs normally
   2. Hits interrupt() call
   3. Execution PAUSES
   4. Control returns to your application
   5. User provides input/approval
   6. Call app.invoke() again to resume
   7. Graph continues from interrupt point

4. APPROVAL PATTERN
   def ask_approval(state):
       response = interrupt("approve_action")
       return {"approved": response == "yes"}
   
   # In your app:
   if "interrupt" in result:
       user_decision = input("Approve? (yes/no): ")
       result = app.invoke(None, config, input=user_decision)

5. STATE EDITING
   # Get current state
   current = app.get_state(config)
   
   # Modify it
   current.values["data"] = "edited value"
   
   # Update and continue
   app.update_state(config, current.values)
   app.invoke(None, config)

6. CHECKPOINTS + INTERRUPTS
   - MUST use checkpointer with interrupts
   - Each interrupt creates a checkpoint
   - Can resume from any checkpoint
   - Perfect for long-running workflows

7. BEST PRACTICES
   ✅ Checkpoint before expensive operations
   ✅ Clear interrupt messages/reasons
   ✅ Timeout handling for pending approvals
   ✅ Audit log of human decisions
   ✅ Rollback capability

8. REAL-WORLD PATTERNS
   - Approve before: API calls, database writes, emails
   - Review: Generated content, analysis results
   - Validate: User data, calculations
   - Safety: Financial transactions, production deploys

TRY THIS:
- Build an approval workflow for sending emails
- Create a content review system
- Implement a multi-level approval chain
- Add timeout handling for pending approvals
"""
