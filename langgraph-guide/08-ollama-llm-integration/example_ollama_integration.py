"""
Ollama & LLM Integration - Complete Guide
Master Ollama Cloud and LLM best practices
"""

import sys
sys.path.append('..')

from pydantic import BaseModel, Field
from langchain_core.output_parsers import JsonOutputParser, PydanticOutputParser
from shared_config import get_ollama_llm, OLLAMA_CLOUD_BASE_URL

# ========== EXAMPLE 1: Model Selection ==========

def demo_model_selection():
    """Choose the right model for your task"""
    print("\n" + "=" * 60)
    print("📝 Example 1: Model Selection")
    print("=" * 60)
    
    task = "What is 2 + 2?"
    
    models = {
        "llama3.2:3b": "Fast, lightweight (good for simple tasks)",
        "llama3.1:8b": "Balanced (default for most tasks)",
        "llama3.1:70b": "Powerful (complex reasoning)",
        "qwen2.5:7b": "Good for code generation"
    }
    
    print(f"\n🎯 Task: {task}\n")
    print("📊 Model Comparison:")
    
    for model, description in models.items():
        print(f"\n🤖 {model} - {description}")
        try:
            llm = get_ollama_llm(model=model, temperature=0)
            response = llm.invoke(task)
            print(f"   Response: {response.content[:80]}")
        except Exception as e:
            print(f"   ❌ Error: {str(e)[:50]}")

# ========== EXAMPLE 2: Error Handling ==========

def demo_error_handling():
    """Handle LLM errors gracefully"""
    print("\n" + "=" * 60)
    print("📝 Example 2: Error Handling")
    print("=" * 60)
    
    def safe_llm_call(prompt: str, max_retries: int = 3):
        """Make LLM call with retry logic"""
        for attempt in range(max_retries):
            try:
                llm = get_ollama_llm()
                response = llm.invoke(prompt)
                return {"success": True, "content": response.content}
            
            except Exception as e:
                print(f"   ⚠️  Attempt {attempt + 1} failed: {str(e)[:50]}")
                
                if attempt == max_retries - 1:
                    return {
                        "success": False,
                        "error": str(e),
                        "content": None
                    }
        
        return {"success": False, "error": "Max retries exceeded"}
    
    # Test with normal call
    print("\n✅ Normal call:")
    result = safe_llm_call("Say hello")
    print(f"   Success: {result['success']}")
    print(f"   Response: {result['content'][:50] if result['content'] else 'N/A'}")
    
    # Test validation
    print("\n🔍 Input validation:")
    def validate_and_call(prompt: str):
        # Check prompt length
        if len(prompt) > 1000:
            return {"success": False, "error": "Prompt too long"}
        
        if not prompt.strip():
            return {"success": False, "error": "Empty prompt"}
        
        return safe_llm_call(prompt)
    
    test_cases = ["", "Valid prompt"]
    for test in test_cases:
        result = validate_and_call(test)
        print(f"   '{test[:20]}' → {result['success']}")

# ========== EXAMPLE 3: Structured Outputs (JSON) ==========

def demo_structured_json():
    """Extract structured JSON from LLM"""
    print("\n" + "=" * 60)
    print("📝 Example 3: Structured JSON Outputs")
    print("=" * 60)
    
    llm = get_ollama_llm(temperature=0)
    parser = JsonOutputParser()
    
    prompt = """Extract information as JSON:
    
"John Doe is 30 years old and works as a software engineer in San Francisco."

Return JSON with fields: name, age, job, location

JSON:"""
    
    response = llm.invoke(prompt)
    
    try:
        # Parse JSON from response
        import json
        # Try to find JSON in response
        content = response.content
        start = content.find("{")
        end = content.rfind("}") + 1
        json_str = content[start:end]
        
        data = json.loads(json_str)
        
        print("\n✅ Extracted JSON:")
        print(f"   Name: {data.get('name')}")
        print(f"   Age: {data.get('age')}")
        print(f"   Job: {data.get('job')}")
        print(f"   Location: {data.get('location')}")
        
    except Exception as e:
        print(f"\n❌ JSON parsing failed: {e}")
        print(f"   Raw response: {response.content[:100]}")

# ========== EXAMPLE 4: Pydantic Structured Outputs ==========

class PersonInfo(BaseModel):
    """Structured person information"""
    name: str = Field(description="Person's full name")
    age: int = Field(description="Person's age", ge=0, le=150)
    occupation: str = Field(description="Person's job/occupation")
    city: str = Field(description="City where person lives")

def demo_pydantic_outputs():
    """Use Pydantic for validated structured outputs"""
    print("\n" + "=" * 60)
    print("📝 Example 4: Pydantic Structured Outputs")
    print("=" * 60)
    
    llm = get_ollama_llm(temperature=0)
    parser = PydanticOutputParser(pydantic_object=PersonInfo)
    
    prompt = f"""Extract person information from this text:

"Sarah Johnson is a 28-year-old data scientist living in Boston."

{parser.get_format_instructions()}"""
    
    response = llm.invoke(prompt)
    
    try:
        # Parse into Pydantic model
        person = parser.parse(response.content)
        
        print("\n✅ Parsed Pydantic Model:")
        print(f"   Name: {person.name}")
        print(f"   Age: {person.age}")
        print(f"   Occupation: {person.occupation}")
        print(f"   City: {person.city}")
        
    except Exception as e:
        print(f"\n❌ Parsing failed: {e}")
        print(f"   Raw: {response.content[:100]}")

# ========== EXAMPLE 5: Performance Optimization ==========

def demo_performance():
    """Optimize LLM performance"""
    print("\n" + "=" * 60)
    print("📝 Example 5: Performance Optimization")
    print("=" * 60)
    
    import time
    
    questions = [
        "What is Python?",
        "What is JavaScript?",
        "What is Rust?"
    ]
    
    # Sequential processing
    print("\n⏱️  Sequential Processing:")
    start = time.time()
    llm = get_ollama_llm()
    
    for q in questions:
        llm.invoke(q)
    
    sequential_time = time.time() - start
    print(f"   Time: {sequential_time:.2f}s")
    
    # Batch processing
    print("\n⚡ Batch Processing:")
    start = time.time()
    
    llm.batch(questions)
    
    batch_time = time.time() - start
    print(f"   Time: {batch_time:.2f}s")
    print(f"   Speedup: {sequential_time / batch_time:.1f}x faster")
    
    # Caching demonstration
    print("\n💾 Caching (same query twice):")
    query = "Explain caching"
    
    start = time.time()
    llm.invoke(query)
    first_time = time.time() - start
    print(f"   First call: {first_time:.2f}s")
    
    start = time.time()
    llm.invoke(query)
    second_time = time.time() - start
    print(f"   Second call: {second_time:.2f}s")

# ========== EXAMPLE 6: Configuration Best Practices ==========

def demo_configuration():
    """Best practices for LLM configuration"""
    print("\n" + "=" * 60)
    print("📝 Example 6: Configuration Best Practices")
    print("=" * 60)
    
    print("\n📋 Configuration Guide:")
    
    configs = {
        "Factual Tasks": {
            "temperature": 0,
            "model": "llama3.1:8b",
            "example": "What is the capital of France?"
        },
        "Creative Tasks": {
            "temperature": 0.9,
            "model": "llama3.1:8b",
            "example": "Write a creative story"
        },
        "Code Generation": {
            "temperature": 0.3,
            "model": "qwen2.5:7b",
            "example": "Write a Python function"
        },
        "Fast Responses": {
            "temperature": 0.7,
            "model": "llama3.2:3b",
            "example": "Simple questions"
        }
    }
    
    for task_type, config in configs.items():
        print(f"\n🎯 {task_type}:")
        print(f"   Model: {config['model']}")
        print(f"   Temperature: {config['temperature']}")
        print(f"   Use case: {config['example']}")

def demo_connection_info():
    """Display connection configuration"""
    print("\n" + "=" * 60)
    print("📝 Connection Configuration")
    print("=" * 60)
    
    print(f"\n🔗 Ollama Cloud:")
    print(f"   Base URL: {OLLAMA_CLOUD_BASE_URL}")
    print(f"   API Key: {'✅ Configured' if 'your-ollama' not in get_ollama_llm()._client.api_key else '❌ Not configured'}")
    print(f"\n💡 Tip: Update API key in shared_config.py")

def main():
    """Run all Ollama integration examples"""
    print("=" * 60)
    print("🚀 Ollama & LLM Integration - Complete Guide")
    print("=" * 60)
    
    demo_connection_info()
    demo_model_selection()
    demo_error_handling()
    demo_structured_json()
    demo_pydantic_outputs()
    demo_performance()
    demo_configuration()
    
    print("\n✅ All examples complete!")

if __name__ == "__main__":
    main()

"""
🎓 BEGINNER'S GUIDE:

1. OLLAMA CLOUD SETUP
   - Sign up at cloud.ollamahq.com
   - Get API key
   - Update shared_config.py
   - Use OpenAI-compatible API

2. MODEL SELECTION
   Small (3B):  Fast, simple tasks
   Medium (8B): balanced, most tasks
   Large (70B): Complex reasoning
   
   Coding: qwen2.5:7b, llama3.1:8b
   Chat: llama3.1:8b, llama3.2:3b
   Analysis: llama3.1:70b

3. TEMPERATURE GUIDE
   0.0: Deterministic (facts, math, code)
   0.3-0.5: Slightly creative (writing code)
   0.7: Balanced (default)
   0.9-1.0: Very creative (stories, ideas)

4. ERROR HANDLING
   - Always use try/except
   - Implement retry logic
   - Validate inputs
   - Handle timeouts
   - Log errors

5. STRUCTURED OUTPUTS
   JSON: For simple structures
   Pydantic: For validation + types
   
   Always validate parsed outputs!

6. PERFORMANCE
   ✅ Use batch() for multiple queries
   ✅ Cache repeated queries
   ✅ Use smaller models when possible
   ✅ Stream for better UX
   ❌ Don't call LLM in loops

7. BEST PRACTICES
   ✅ Clear, specific prompts
   ✅ Appropriate temperature
   ✅ Right model for task
   ✅ Error handling
   ✅ Validation
   ✅ Monitoring/logging

8. COMMON ISSUES
   - API key errors → Check shared_config.py
   - Slow responses → Try smaller model
   - Inconsistent outputs → Lower temperature
   - Parse errors → Better prompts + validation

9. PRODUCTION TIPS
   - Set reasonable timeouts
   - Monitor costs/usage
   - Cache responses
   - Rate limiting
   - Fallback models
   - Log all interactions

TRY THIS:
- Test different models on same task
- Implement automatic fallback on error
- Create a caching layer
- Build a prompt template library
- Add monitoring and alerts
"""
