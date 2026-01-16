"""
Chain-of-Thought Reasoning - Complete Guide
Teach LLMs to think step by step
"""

import sys
sys.path.append('..')

from typing import TypedDict, Annotated
from operator import add
from langgraph.graph import StateGraph, END
from shared_config import get_ollama_llm

# ========== EXAMPLE 1: Basic CoT Prompting ==========

def demo_basic_cot():
    """Basic Chain-of-Thought prompting"""
    print("\n" + "=" * 60)
    print("📝 Example 1: Basic CoT Prompting")
    print("=" * 60)
    
    llm = get_ollama_llm()
    
    question = "If apples cost $3 for 4, how much do 10 apples cost?"
    
    # Without CoT
    print("\n❌ WITHOUT Chain-of-Thought:")
    response_no_cot = llm.invoke(question)
    print(f"   {response_no_cot.content[:100]}")
    
    # With CoT
    print("\n✅ WITH Chain-of-Thought:")
    cot_prompt = f"""{question}

Let's solve this step by step:
1) First, let's find the cost per apple
2) Then multiply by the number we need"""
    
    response_with_cot = llm.invoke(cot_prompt)
    print(f"   {response_with_cot.content[:200]}")

# ========== EXAMPLE 2: Structured Reasoning ==========

class ReasoningState(TypedDict):
    """State for structured reasoning"""
    problem: str
    steps: Annotated[list[str], add]
    conclusion: str

def demo_structured_reasoning():
    """Break down reasoning into structured steps"""
    print("\n" + "=" * 60)
    print("📝 Example 2: Structured Reasoning")
    print("=" * 60)
    
    def understand_problem(state: ReasoningState) -> ReasoningState:
        """Step 1: Understand the problem"""
        llm = get_ollama_llm()
        
        prompt = f"""Problem: {state['problem']}

What is being asked? Restate in simple terms."""
        
        understanding = llm.invoke(prompt).content
        return {"steps": [f"Understanding: {understanding[:50]}"]}
    
    def identify_approach(state: ReasoningState) -> ReasoningState:
        """Step 2: Identify approach"""
        llm = get_ollama_llm()
        
        prompt = f"""Problem: {state['problem']}

What approach should we use to solve this?"""
        
        approach = llm.invoke(prompt).content
        return {"steps": [f"Approach: {approach[:50]}"]}
    
    def solve(state: ReasoningState) -> ReasoningState:
        """Step 3: Solve step by step"""
        llm = get_ollama_llm()
        
        prompt = f"""Problem: {state['problem']}

Solve step by step. Show your work."""
        
        solution = llm.invoke(prompt).content
        return {"steps": [f"Solution: {solution[:50]}"]}
    
    def verify(state: ReasoningState) -> ReasoningState:
        """Step 4: Verify answer"""
        llm = get_ollama_llm()
        
        prompt = f"""Previous steps: {state['steps']}

Does this make sense? Verify the logic."""
        
        verification = llm.invoke(prompt).content
        return {
            "steps": [f"Verification: {verification[:50]}"],
            "conclusion": "Solution verified"
        }
    
    # Build graph
    workflow = StateGraph(ReasoningState)
    workflow.add_node("understand", understand_problem)
    workflow.add_node("approach", identify_approach)
    workflow.add_node("solve", solve)
    workflow.add_node("verify", verify)
    
    workflow.set_entry_point("understand")
    workflow.add_edge("understand", "approach")
    workflow.add_edge("approach", "solve")
    workflow.add_edge("solve", "verify")
    workflow.add_edge("verify", END)
    
    app = workflow.compile()
    
    result = app.invoke({
        "problem": "A train travels 60 mph for 2.5 hours. How far does it go?",
        "steps": [],
        "conclusion": ""
    })
    
    print(f"\n📊 Reasoning Steps:")
    for i, step in enumerate(result['steps'], 1):
        print(f"   {i}. {step[:80]}...")
    print(f"\n✅ {result['conclusion']}")

# ========== EXAMPLE 3: Self-Reflection ==========

class ReflectionState(TypedDict):
    """State for self-reflection"""
    task: str
    draft: str
    critique: str
    revision: str
    iterations: int

def demo_self_reflection():
    """LLM critiques and improves its own output"""
    print("\n" + "=" * 60)
    print("📝 Example 3: Self-Reflection")
    print("=" * 60)
    
    def generate_draft(state: ReflectionState) -> ReflectionState:
        """Generate initial answer"""
        llm = get_ollama_llm()
        
        draft = llm.invoke(f"Answer briefly: {state['task']}").content
        return {"draft": draft, "iterations": 1}
    
    def critique(state: ReflectionState) -> ReflectionState:
        """Critique the draft"""
        llm = get_ollama_llm()
        
        prompt = f"""Review this answer:
{state['draft']}

What could be improved? Be specific and concise."""
        
        critique = llm.invoke(prompt).content
        return {"critique": critique[:100]}
    
    def revise(state: ReflectionState) -> ReflectionState:
        """Revise based on critique"""
        llm = get_ollama_llm()
        
        prompt = f"""Original: {state['draft']}
Critique: {state['critique']}

Revise to address the critique."""
        
        revision = llm.invoke(prompt).content
        return {"revision": revision}
    
    # Build graph
    workflow = StateGraph(ReflectionState)
    workflow.add_node("draft", generate_draft)
    workflow.add_node("critique", critique)
    workflow.add_node("revise", revise)
    
    workflow.set_entry_point("draft")
    workflow.add_edge("draft", "critique")
    workflow.add_edge("critique", "revise")
    workflow.add_edge("revise", END)
    
    app = workflow.compile()
    
    result = app.invoke({
        "task": "Explain quantum computing",
        "draft": "",
        "critique": "",
        "revision": "",
        "iterations": 0
    })
    
    print(f"\n📝 Draft: {result['draft'][:80]}...")
    print(f"\n🔍 Critique: {result['critique'][:80]}...")
    print(f"\n✨ Revision: {result['revision'][:80]}...")

# ========== EXAMPLE 4: Reasoning Traces ==========

class TraceState(TypedDict):
    """State for tracking reasoning"""
    query: str
    thoughts: Annotated[list[dict], add]
    answer: str

def demo_reasoning_traces():
    """Track and visualize reasoning process"""
    print("\n" + "=" * 60)
    print("📝 Example 4: Reasoning Traces")
    print("=" * 60)
    
    def think_step_1(state: TraceState) -> TraceState:
        """First reasoning step"""
        llm = get_ollama_llm()
        
        prompt = f"First thought about: {state['query']}"
        thought = llm.invoke(prompt).content
        
        return {"thoughts": [{"step": 1, "content": thought[:60]}]}
    
    def think_step_2(state: TraceState) -> TraceState:
        """Second reasoning step"""
        llm = get_ollama_llm()
        
        prev = state['thoughts'][0]['content']
        prompt = f"Building on: {prev}\nNext thought about: {state['query']}"
        thought = llm.invoke(prompt).content
        
        return {"thoughts": [{"step": 2, "content": thought[:60]}]}
    
    def think_step_3(state: TraceState) -> TraceState:
        """Third reasoning step"""
        llm = get_ollama_llm()
        
        prompt = f"Final thought leading to answer: {state['query']}"
        thought = llm.invoke(prompt).content
        
        return {"thoughts": [{"step": 3, "content": thought[:60]}]}
    
    def conclude(state: TraceState) -> TraceState:
        """Draw conclusion"""
        llm = get_ollama_llm()
        
        all_thoughts = "\n".join([t['content'] for t in state['thoughts']])
        prompt = f"""Based on these thoughts:
{all_thoughts}

Final answer to: {state['query']}"""
        
        answer = llm.invoke(prompt).content
        return {"answer": answer[:100]}
    
    # Build graph
    workflow = StateGraph(TraceState)
    workflow.add_node("step1", think_step_1)
    workflow.add_node("step2", think_step_2)
    workflow.add_node("step3", think_step_3)
    workflow.add_node("conclude", conclude)
    
    workflow.set_entry_point("step1")
    workflow.add_edge("step1", "step2")
    workflow.add_edge("step2", "step3")
    workflow.add_edge("step3", "conclude")
    workflow.add_edge("conclude", END)
    
    app = workflow.compile()
    
    result = app.invoke({
        "query": "Why is the sky blue?",
        "thoughts": [],
        "answer": ""
    })
    
    print(f"\n🧠 Reasoning Trace:")
    for thought in result['thoughts']:
        print(f"   Step {thought['step']}: {thought['content']}...")
    print(f"\n✅ Answer: {result['answer']}...")

def main():
    """Run all CoT examples"""
    print("=" * 60)
    print("🚀 Chain-of-Thought Reasoning - Complete Guide")
    print("=" * 60)
    
    demo_basic_cot()
    demo_structured_reasoning()
    demo_self_reflection()
    demo_reasoning_traces()
    
    print("\n✅ All examples complete!")

if __name__ == "__main__":
    main()

"""
🎓 BEGINNER'S GUIDE:

1. WHAT IS CHAIN-OF-THOUGHT?
   - Prompting technique that encourages step-by-step reasoning
   - Improves accuracy on complex tasks
   - Makes reasoning transparent
   - Essential for math, logic, planning

2. BASIC COT PROMPT
   Instead of:
   "What is 23 * 47?"
   
   Use:
   "What is 23 * 47? Let's solve step by step:
   1) Break down the multiplication
   2) Calculate each part
   3) Add the results"

3. WHY IT WORKS
   - Mimics human problem-solving
   - Breaks complex tasks into simpler ones
   - Reveals intermediate steps
   - Catches errors early

4. STRUCTURED REASONING
   - Define clear reasoning steps
   - Each step builds on previous
   - Verification at the end
   - Graph structure enforces process

5. SELF-REFLECTION
   - Generate → Critique → Revise
   - LLM critiques its own work
   - Improves quality iteratively
   - Can repeat multiple times

6. REASONING TRACES
   - Track each thought/step
   - Visualize decision process
   - Audit/debug reasoning
   - Improve transparency

7. WHEN TO USE COT
   ✅ Math problems
   ✅ Logic puzzles
   ✅ Complex planning
   ✅ Multi-step tasks
   ✅ Need to show work
   ❌ Simple factual questions
   ❌ Already have data

8. COT PROMPTING PATTERNS
   - "Let's think step by step"
   - "First... then... finally..."
   - "Break this down:"
   - "Show your work:"
   - "Explain your reasoning:"

TRY THIS:
- Compare CoT vs non-CoT on a math problem
- Build a 5-step reasoning workflow
- Implement self-reflection with 3 iterations
- Create a reasoning trace visualizer
"""
