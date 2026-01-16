"""
Workflow Orchestration - Complete Guide
Design complex, intelligent workflows
"""

import sys
sys.path.append('..')

from typing import TypedDict, Literal, Annotated
from operator import add
from langgraph.graph import StateGraph, END
from shared_config import get_ollama_llm

# ========== EXAMPLE 1: Feedback Loop ==========

class FeedbackState(TypedDict):
    """State for feedback loop workflow"""
    content: str
    score: int
    iterations: int
    max_iterations: int

def demo_feedback_loop():
    """Iterative improvement with feedback"""
    print("\n" + "=" * 60)
    print("📝 Example 1: Feedback Loop")
    print("=" * 60)
    
    def generate(state: FeedbackState) -> FeedbackState:
        """Generate or improve content"""
        llm = get_ollama_llm()
        
        if state["iterations"] == 0:
            prompt = "Write a one-sentence description of AI"
        else:
            prompt = f"Improve this: {state['content']} (Score: {state['score']}/10)"
        
        content = llm.invoke(prompt).content
        return {"content": content[:100], "iterations": state["iterations"] + 1}
    
    def evaluate(state: FeedbackState) -> FeedbackState:
        """Score the content"""
        # Simulate scoring (could be LLM-based)
        score = min(10, state["iterations"] * 3 + 5)
        return {"score": score}
    
    def should_continue(state: FeedbackState) -> Literal["improve", "finish"]:
        """Decide if should continue improving"""
        if state["score"] >= 9 or state["iterations"] >= state["max_iterations"]:
            return "finish"
        return "improve"
    
    def finalize(state: FeedbackState) -> FeedbackState:
        """Mark as complete"""
        print(f"\n✅ Final content (score {state['score']}/10):")
        print(f"   {state['content']}")
        return state
    
    # Build graph with loop
    workflow = StateGraph(FeedbackState)
    workflow.add_node("generate", generate)
    workflow.add_node("evaluate", evaluate)
    workflow.add_node("finalize", finalize)
    
    workflow.set_entry_point("generate")
    workflow.add_edge("generate", "evaluate")
    workflow.add_conditional_edges("evaluate", should_continue, {
        "improve": "generate",  # Loop back!
        "finish": "finalize"
    })
    workflow.add_edge("finalize", END)
    
    app = workflow.compile()
    
    result = app.invoke({
        "content": "",
        "score": 0,
        "iterations": 0,
        "max_iterations": 3
    })
    
    print(f"\n📊 Iterations: {result['iterations']}")

# ========== EXAMPLE 2: Parallel Execution Pattern ==========

class ParallelState(TypedDict):
    """State for parallel workflow"""
    query: str
    research_result: str
    analysis_result: str
    summary_result: str
    final_report: str

def demo_parallel_pattern():
    """Demonstrate parallel node execution concept"""
    print("\n" + "=" * 60)
    print("📝 Example 2: Parallel Execution Pattern")
    print("=" * 60)
    
    def research(state: ParallelState) -> ParallelState:
        """Research path"""
        print("   🔍 Researching...")
        return {"research_result": f"Research on: {state['query']}"}
    
    def analyze(state: ParallelState) -> ParallelState:
        """Analysis path"""
        print("   📊 Analyzing...")
        return {"analysis_result": f"Analysis of: {state['query']}"}
    
    def summarize(state: ParallelState) -> ParallelState:
        """Summary path"""
        print("   📝 Summarizing...")
        return {"summary_result": f"Summary for: {state['query']}"}
    
    def aggregate(state: ParallelState) -> ParallelState:
        """Combine all results"""
        report = f"""
Research: {state['research_result']}
Analysis: {state['analysis_result']}
Summary: {state['summary_result']}
        """.strip()
        return {"final_report": report}
    
    # Build graph - nodes can run in parallel
    workflow = StateGraph(ParallelState)
    workflow.add_node("research", research)
    workflow.add_node("analyze", analyze)
    workflow.add_node("summarize", summarize)
    workflow.add_node("aggregate", aggregate)
    
    # Fan-out to parallel nodes
    workflow.set_entry_point("research")
    workflow.add_edge("research", "analyze")
    workflow.add_edge("research", "summarize")
    
    # Fan-in to aggregator
    workflow.add_edge("analyze", "aggregate")
    workflow.add_edge("summarize", "aggregate")
    workflow.add_edge("aggregate", END)
    
    app = workflow.compile()
    
    print("\n🔄 Executing parallel workflow...")
    result = app.invoke({
        "query": "LangGraph benefits",
        "research_result": "",
        "analysis_result": "",
        "summary_result": "",
        "final_report": ""
    })
    
    print(f"\n📄 Final Report:")
    print(result['final_report'])

# ========== EXAMPLE 3: Multi-Stage Pipeline ==========

class PipelineState(TypedDict):
    """State for pipeline workflow"""
    raw_data: str
    cleaned: str
    processed: str
    validated: bool
    output: str

def demo_pipeline():
    """Multi-stage data pipeline"""
    print("\n" + "=" * 60)
    print("📝 Example 3: Multi-Stage Pipeline")
    print("=" * 60)
    
    def ingest(state: PipelineState) -> PipelineState:
        """Stage 1: Ingest data"""
        print("   📥 Stage 1: Ingesting...")
        return state
    
    def clean(state: PipelineState) -> PipelineState:
        """Stage 2: Clean data"""
        print("   🧹 Stage 2: Cleaning...")
        cleaned = state['raw_data'].strip().lower()
        return {"cleaned": cleaned}
    
    def process(state: PipelineState) -> PipelineState:
        """Stage 3: Process data"""
        print("   ⚙️  Stage 3: Processing...")
        processed = f"PROCESSED: {state['cleaned']}"
        return {"processed": processed}
    
    def validate(state: PipelineState) -> PipelineState:
        """Stage 4: Validate"""
        print("   ✓ Stage 4: Validating...")
        is_valid = len(state['processed']) > 0
        return {"validated": is_valid}
    
    def route_validation(state: PipelineState) -> Literal["output", "error"]:
        """Route based on validation"""
        return "output" if state["validated"] else "error"
    
    def create_output(state: PipelineState) -> PipelineState:
        """Stage 5: Create output"""
        print("   📤 Stage 5: Creating output...")
        return {"output": state['processed']}
    
    def handle_error(state: PipelineState) -> PipelineState:
        """Handle validation error"""
        print("   ❌ Error handling...")
        return {"output": "ERROR: Validation failed"}
    
    # Build pipeline
    workflow = StateGraph(PipelineState)
    workflow.add_node("ingest", ingest)
    workflow.add_node("clean", clean)
    workflow.add_node("process", process)
    workflow.add_node("validate", validate)
    workflow.add_node("output", create_output)
    workflow.add_node("error", handle_error)
    
    workflow.set_entry_point("ingest")
    workflow.add_edge("ingest", "clean")
    workflow.add_edge("clean", "process")
    workflow.add_edge("process", "validate")
    workflow.add_conditional_edges("validate", route_validation, {
        "output": "output",
        "error": "error"
    })
    workflow.add_edge("output", END)
    workflow.add_edge("error", END)
    
    app = workflow.compile()
    
    print("\n🔄 Running pipeline...")
    result = app.invoke({
        "raw_data": "  Sample Data  ",
        "cleaned": "",
        "processed": "",
        "validated": False,
        "output": ""
    })
    
    print(f"\n✅ Output: {result['output']}")

# ========== EXAMPLE 4: Dynamic Workflow ==========

class DynamicState(TypedDict):
    """State for dynamic workflow"""
    task_type: str
    steps_to_run: list[str]
    results: Annotated[list[str], add]

def demo_dynamic_workflow():
    """Workflow that changes based on input"""
    print("\n" + "=" * 60)
    print("📝 Example 4: Dynamic Workflow")
    print("=" * 60)
    
    def determine_steps(state: DynamicState) -> DynamicState:
        """Decide which steps to run"""
        task = state['task_type']
        
        if task == "simple":
            steps = ["step_a"]
        elif task == "medium":
            steps = ["step_a", "step_b"]
        else:  # complex
            steps = ["step_a", "step_b", "step_c"]
        
        print(f"   📋 Planning {len(steps)} steps for '{task}' task")
        return {"steps_to_run": steps}
    
    def step_a(state: DynamicState) -> DynamicState:
        """First step"""
        print("   → Running Step A")
        return {"results": ["Completed A"]}
    
    def step_b(state: DynamicState) -> DynamicState:
        """Second step"""
        print("   → Running Step B")
        return {"results": ["Completed B"]}
    
    def step_c(state: DynamicState) -> DynamicState:
        """Third step"""
        print("   → Running Step C")
        return {"results": ["Completed C"]}
    
    def route_next(state: DynamicState) -> str:
        """Dynamically route to next step"""
        remaining = [s for s in state['steps_to_run'] if f"Completed {s[-1].upper()}" not in state['results']]
        
        if not remaining:
            return "finish"
        
        next_step = remaining[0]
        return next_step
    
    def finish(state: DynamicState) -> DynamicState:
        """Finalize"""
        print(f"   ✅ Completed: {', '.join(state['results'])}")
        return state
    
    # Build dynamic graph
    workflow = StateGraph(DynamicState)
    workflow.add_node("planner", determine_steps)
    workflow.add_node("step_a", step_a)
    workflow.add_node("step_b", step_b)
    workflow.add_node("step_c", step_c)
    workflow.add_node("finish", finish)
    
    workflow.set_entry_point("planner")
    workflow.add_conditional_edges("planner", route_next, {
        "step_a": "step_a",
        "step_b": "step_b",
        "step_c": "step_c",
        "finish": "finish"
    })
    
    # Each step can route to next or finish
    for node in ["step_a", "step_b", "step_c"]:
        workflow.add_conditional_edges(node, route_next, {
            "step_a": "step_a",
            "step_b": "step_b",
            "step_c": "step_c",
            "finish": "finish"
        })
    
    workflow.add_edge("finish", END)
    
    app = workflow.compile()
    
    # Test different task types
    for task_type in ["simple", "medium", "complex"]:
        print(f"\n🔄 Task Type: {task_type}")
        result = app.invoke({
            "task_type": task_type,
            "steps_to_run": [],
            "results": []
        })

def main():
    """Run all workflow orchestration examples"""
    print("=" * 60)
    print("🚀 Workflow Orchestration - Complete Guide")
    print("=" * 60)
    
    demo_feedback_loop()
    demo_parallel_pattern()
    demo_pipeline()
    demo_dynamic_workflow()
    
    print("\n✅ All examples complete!")

if __name__ == "__main__":
    main()

"""
🎓 BEGINNER'S GUIDE:

1. FEEDBACK LOOPS
   - Generate → Evaluate → Improve → Repeat
   - Stop when good enough OR max iterations
   - Perfect for iterative refinement
   - Use conditional edges to loop back

2. PARALLEL EXECUTION
   - Multiple nodes run concurrently
   - Fan-out: One node → Many nodes
   - Fan-in: Many nodes → One aggregator
   - Faster execution

3. PIPELINES
   - Sequential stages
   - Each stage transforms data
   - Validation/error handling
   - Common in data processing

4. DYNAMIC WORKFLOWS
   - Path determined at runtime
   - Based on input or intermediate results
   - Flexible and adaptive
   - More complex routing logic

5. GRAPH DESIGN PATTERNS
   Sequential: A → B → C → END
   Conditional: A → (B or C) → END
   Loop: A → B → (back to A or END)
   Parallel: A → (B + C) → D → END
   Dynamic: A → (any of B, C, D) → END

6. ROUTING STRATEGIES
   - Simple: Fixed next node
   - Conditional: If/else logic
   - Dynamic: Computed at runtime
   - Loop-based: Repeat until condition

7. BEST PRACTICES
   ✅ Start simple, add complexity gradually
   ✅ Use feedback loops for quality
   ✅ Parallelize independent work
   ✅ Validate at key checkpoints
   ✅ Handle errors gracefully
   ✅ Limit loop iterations

8. COMMON PATTERNS
   - Retry with backoff (error handling)
   - Approval gates (human-in-loop)
   - Feature flags (dynamic routing)
   - Multi-stage validation
   - Iterative improvement

9. WHEN TO USE WHAT
   Simple task: Sequential
   Quality matters: Feedback loop
   Independent tasks: Parallel
   Data transformation: Pipeline
   Varied requirements: Dynamic

TRY THIS:
- Build a retry loop with exponential backoff
- Create a parallel research + analysis workflow
- Design a multi-stage content pipeline
- Implement adaptive routing based on confidence scores
"""
