"""
Example 01: Chat Models
Learn how to interact with LLMs using LangChain
"""

import sys
sys.path.append('..')

from shared_config import get_ollama_llm

def example_basic_invoke():
    """Most basic LLM interaction"""
    print("\n" + "=" * 60)
    print("📝 Example 1: Basic Invoke")
    print("=" * 60)
    
    # Get LLM from shared config
    llm = get_ollama_llm()
    
    # Simple invoke
    response = llm.invoke("What is LangChain in one sentence?")
    
    print(f"\n💬 Response: {response.content}")
    print(f"\n📊 Metadata:")
    print(f"   Model: {response.response_metadata.get('model', 'N/A')}")

def example_streaming():
    """Stream tokens as they're generated"""
    print("\n" + "=" * 60)
    print("📝 Example 2: Streaming")
    print("=" * 60)
    
    # Enable streaming
    llm = get_ollama_llm(streaming=True)
    
    print("\n💬 Streaming response:")
    print("   ", end="", flush=True)
    
    # Stream tokens
    for chunk in llm.stream("Explain neural networks in simple terms."):
        print(chunk.content, end="", flush=True)
    
    print("\n")

def example_temperature():
    """Control randomness with temperature"""
    print("\n" + "=" * 60)
    print("📝 Example 3: Temperature Control")
    print("=" * 60)
    
    question = "Give me a creative product name for a smart water bottle."
    
    # Low temperature (deterministic)
    print("\n🧊 Temperature = 0 (Deterministic):")
    llm_deterministic = get_ollama_llm(temperature=0)
    response = llm_deterministic.invoke(question)
    print(f"   {response.content}")
    
    # High temperature (creative)
    print("\n🔥 Temperature = 1.0 (Creative):")
    llm_creative = get_ollama_llm(temperature=1.0)
    response = llm_creative.invoke(question)
    print(f"   {response.content}")

def example_different_models():
    """Try different Ollama models"""
    print("\n" + "=" * 60)
    print("📝 Example 4: Different Models")
    print("=" * 60)
    
    question = "What is 15 * 23?"
    
    models = ["llama3.2:3b", "llama3.1:8b"]  # Small and medium
    
    for model in models:
        print(f"\n🤖 Model: {model}")
        try:
            llm = get_ollama_llm(model=model)
            response = llm.invoke(question)
            print(f"   Answer: {response.content[:100]}")
        except Exception as e:
            print(f"   ❌ Error: {e}")

def example_batch_processing():
    """Process multiple  inputs efficiently"""
    print("\n" + "=" * 60)
    print("📝 Example 5: Batch Processing")
    print("=" * 60)
    
    llm = get_ollama_llm()
    
    questions = [
        "What is Python?",
        "What is JavaScript?",
        "What is Rust?"
    ]
    
    print("\n🔄 Processing batch of 3 questions...")
    
    # Batch process
    responses = llm.batch(questions)
    
    print("\n📊 Results:")
    for i, (q, r) in enumerate(zip(questions, responses), 1):
        print(f"\n{i}. Q: {q}")
        print(f"   A: {r.content[:80]}...")

def main():
    """Run all chat model examples"""
    print("=" * 60)
    print("🚀 LangChain Chat Models Examples")
    print("=" * 60)
    
    example_basic_invoke()
    example_streaming()
    example_temperature()
    example_different_models()
    example_batch_processing()
    
    print("\n✅ All examples complete!")

if __name__ == "__main__":
    main()

"""
🎓 BEGINNER'S GUIDE:

1. CHAT MODELS
   - Interface to talk to LLMs
   - Created via get_ollama_llm() from shared_config.py
   - Returns AIMessage objects with .content attribute

2. METHODS
   - invoke(text): Send one message, get one response
   - stream(text): Get tokens as they're generated
   - batch(list): Process multiple inputs efficiently
   
3. TEMPERATURE
   - 0.0: Deterministic, consistent, factual
   - 0.7: Balanced (default)
   - 1.0: Creative, random, diverse
   
   Use low for: math, facts, code
   Use high for: brainstorming, creative writing

4. OLLAMA MODELS
   - llama3.2:3b - Fast, small (3 billion parameters)
   - llama3.1:8b - Balanced, medium (8 billion)
   - llama3.1:70b - Powerful, slow (70 billion)
   
   Larger = better quality but slower

5. STREAMING
   - Get response as it generates
   - Better UX (user sees progress)
   - Lower perceived latency
   - Use for chat interfaces

6. RESPONSE OBJECT
   response.content - The text
   response.response_metadata - Model info, tokens, etc.
   response.usage_metadata - Token counts

TRY THIS:
- Change temperature and see how answers vary
- Stream a longer response and watch it generate
- Try different models and compare quality
- Batch process a list of 10 questions
"""
