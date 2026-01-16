"""
Testing Agentic Systems - Complete Guide
Learn how to test AI agents and workflows
"""

import sys
sys.path.append('..')

from typing import TypedDict
from langgraph.graph import StateGraph, END
from unittest.mock import Mock, patch
import pytest

# ========== EXAMPLE 1: Unit Testing Nodes ==========

class SimpleState(TypedDict):
    """Simple state for testing"""
    input: str
    output: str

def process_node(state: SimpleState) -> SimpleState:
    """Node to test"""
    result = state['input'].upper()
    return {"output": result}

def demo_unit_testing():
    """Unit test individual nodes"""
    print("\n" + "=" * 60)
    print("📝 Example 1: Unit Testing Nodes")
    print("=" * 60)
    
    # Test 1: Normal case
    print("\n✅ Test: Normal case")
    result = process_node({"input": "hello", "output": ""})
    assert result["output"] == "HELLO", "Should uppercase input"
    print("   PASSED: Correctly uppercased 'hello' → 'HELLO'")
    
    # Test 2: Empty string
    print("\n✅ Test: Empty string")
    result = process_node({"input": "", "output": ""})
    assert result["output"] == "", "Should handle empty string"
    print("   PASSED: Handled empty string")
    
    # Test 3: Special characters
    print("\n✅ Test: Special characters")
    result = process_node({" input": "hello@123", "output": ""})
    assert result["output"] == "HELLO@123", "Should handle special chars"
    print("   PASSED: Handled special characters")
    
    print("\n✅ All unit tests passed!")

# ========== EXAMPLE 2: Integration Testing Workflows ==========

def demo_integration_testing():
    """Test complete workflows"""
    print("\n" + "=" * 60)
    print("📝 Example 2: Integration Testing Workflows")
    print("=" * 60)
    
    def node_a(state: SimpleState) -> SimpleState:
        return {"output": state['input'] + "_A"}
    
    def node_b(state: SimpleState) -> SimpleState:
        return {"output": state['output'] + "_B"}
    
    # Build workflow
    workflow = StateGraph(SimpleState)
    workflow.add_node("a", node_a)
    workflow.add_node("b", node_b)
    workflow.set_entry_point("a")
    workflow.add_edge("a", "b")
    workflow.add_edge("b", END)
    
    app = workflow.compile()
    
    # Integration test
    print("\n🔄 Testing complete workflow...")
    result = app.invoke({"input": "TEST", "output": ""})
    
    expected = "TEST_A_B"
    assert result['output'] == expected, f"Expected {expected}, got {result['output']}"
    print(f"   ✅ PASSED: Workflow produced '{result['output']}'")
    
    # Test multiple inputs
    print("\n🔄 Testing multiple inputs...")
    test_cases = [
        ("hello", "hello_A_B"),
        ("world", "world_A_B"),
        ("", "_A_B")
    ]
    
    for input_val, expected in test_cases:
        result = app.invoke({"input": input_val, "output": ""})
        assert result['output'] == expected
        print(f"   ✅ '{input_val}' → '{result['output']}'")
    
    print("\n✅ All integration tests passed!")

# ========== EXAMPLE 3: Mocking LLM Responses ==========

def demo_mocking():
    """Mock LLM calls for testing"""
    print("\n" + "=" * 60)
    print("📝 Example 3: Mocking LLM Responses")
    print("=" * 60)
    
    class LLMState(TypedDict):
        query: str
        response: str
    
    def llm_node(state: LLMState) -> LLMState:
        """Node that calls LLM"""
        from shared_config import get_ollama_llm
        llm = get_ollama_llm()
        response = llm.invoke(state['query'])
        return {"response": response.content}
    
    # Mock the LLM
    print("\n🎭 Testing with mocked LLM...")
    
    mock_response = Mock()
    mock_response.content = "MOCKED RESPONSE"
    
    with patch('shared_config.get_ollama_llm') as mock_llm:
        mock_instance = Mock()
        mock_instance.invoke.return_value = mock_response
        mock_llm.return_value = mock_instance
        
        # Test node
        result = llm_node({"query": "test", "response": ""})
        
        assert result['response'] == "MOCKED RESPONSE"
        print("   ✅ PASSED: LLM was successfully mocked")
        print(f"   ✅ Got expected response: '{result['response']}'")
        
        # Verify LLM was called
        mock_instance.invoke.assert_called_once_with("test")
        print("   ✅ Verified LLM was called with correct input")
    
    print("\n✅ Mocking tests passed!")

# ========== EXAMPLE 4: Testing State Updates ==========

def demo_state_testing():
    """Test state management"""
    print("\n" + "=" * 60)
    print("📝 Example 4: Testing State Updates")
    print("=" * 60)
    
    class CounterState(TypedDict):
        count: int
        history: list[int]
    
    def increment(state: CounterState) -> CounterState:
        new_count = state['count'] + 1
        return {
            "count": new_count,
            "history": state['history'] + [new_count]
        }
    
    # Test state updates
    print("\n🔄 Testing state updates...")
    
    initial = {"count": 0, "history": []}
    result = increment(initial)
    
    assert result['count'] == 1, "Count should increment"
    assert result['history'] == [1], "History should track"
    print("   ✅ Count incremented: 0 → 1")
    print("   ✅ History updated: [] → [1]")
    
    # Test multiple updates
    print("\n🔄 Testing multiple updates...")
    state = {"count": 0, "history": []}
    for i in range(1, 4):
        state = {**state, **increment(state)}
        assert state['count'] == i
        assert len(state['history']) == i
    
    print(f"   ✅ Final count: {state['count']}")
    print(f"   ✅ Final history: {state['history']}")
    
    print("\n✅ State tests passed!")

# ========== EXAMPLE 5: Error Handling Tests ==========

def demo_error_testing():
    """Test error handling"""
    print("\n" + "=" * 60)
    print("📝 Example 5: Testing Error Handling")
    print("=" * 60)
    
    def divide_node(state: dict) -> dict:
        """Node that might raise error"""
        try:
            result = state['numerator'] / state['denominator']
            return {"result": result, "error": None}
        except ZeroDivisionError:
            return {"result": None, "error": "Division by zero"}
        except Exception as e:
            return {"result": None, "error": str(e)}
    
    # Test normal case
    print("\n✅ Test: Normal division")
    result = divide_node({"numerator": 10, "denominator": 2})
    assert result['result'] == 5.0
    assert result['error'] is None
    print("   PASSED: 10 / 2 = 5.0")
    
    # Test division by zero
    print("\n✅ Test: Division by zero")
    result = divide_node({"numerator": 10, "denominator": 0})
    assert result['result'] is None
    assert result['error'] == "Division by zero"
    print("   PASSED: Caught division by zero")
    
    # Test missing key
    print("\n✅ Test: Missing key")
    result = divide_node({"numerator": 10})
    assert result['result'] is None
    assert result['error'] is not None
    print(f"   PASSED: Caught error: {result['error'][:30]}...")
    
    print("\n✅ Error handling tests passed!")

# ========== EXAMPLE 6: Property-Based Testing ==========

def demo_property_testing():
    """Property-based testing concepts"""
    print("\n" + "=" * 60)
    print("📝 Example 6: Property-Based Testing")
    print("=" * 60)
    
    def string_reverser(state: dict) -> dict:
        """Reverse a string"""
        reversed_str = state['input'][::-1]
        return {"output": reversed_str}
    
    print("\n🔄 Testing properties...")
    
    # Property 1: Reversing twice gives original
    test_inputs = ["hello", "world", "test", "a", ""]
    
    for input_str in test_inputs:
        state1 = string_reverser({"input": input_str})
        state2 = string_reverser({"input": state1['output']})
        
        assert state2['output'] == input_str, "Double reverse should equal original"
    
    print("   ✅ Property 1: reverse(reverse(x)) = x")
    
    # Property 2: Length preserved
    for input_str in test_inputs:
        result = string_reverser({"input": input_str})
        assert len(result['output']) == len(input_str), "Length should be preserved"
    
    print("   ✅ Property 2: len(reverse(x)) = len(x)")
    
    # Property 3: First becomes last
    for input_str in ["hello", "world", "test"]:
        result = string_reverser({"input": input_str})
        assert result['output'][0] == input_str[-1], "First should become last"
        assert result['output'][-1] == input_str[0], "Last should become first"
    
    print("   ✅ Property 3: First ↔ Last")
    
    print("\n✅ Property-based tests passed!")

def main():
    """Run all testing examples"""
    print("=" * 60)
    print("🚀 Testing Agentic Systems - Complete Guide")
    print("=" * 60)
    
    demo_unit_testing()
    demo_integration_testing()
    demo_mocking()
    demo_state_testing()
    demo_error_testing()
    demo_property_testing()
    
    print("\n" + "=" * 60)
    print("✅ All Testing Examples Complete!")
    print("=" * 60)
    print("\n💡 Next Steps:")
    print("   1. Review test_examples.py for pytest format")
    print("   2. Run: pytest test_examples.py -v")
    print("   3. Write tests for your own agents")

if __name__ == "__main__":
    main()

"""
🎓 BEGINNER'S GUIDE:

1. WHY TEST AGENTS?
   - LLMs are non-deterministic
   - Complex workflows have many paths
   - Catch regressions early
   - Document expected behavior
   - Enable confident refactoring

2. UNIT TESTING
   - Test individual nodes
   - Mock external dependencies
   - Fast, focused tests
   
   def test_my_node():
       result = my_node({"input": "test"})
       assert result["output"] == expected

3. INTEGRATION TESTING
   - Test complete workflows
   - Verify node interactions
   - Test state flow
   
   app = workflow.compile()
   result = app.invoke(initial_state)
   assert result["field"] == expected

4. MOCKING LLMS
   - Don't call real LLM in tests
   - Mock responses for consistency
   - Faster, cheaper, deterministic
   
   with patch('module.get_llm') as mock:
       mock.return_value.invoke.return_value = "mocked"
       # run test

5. PROPERTY-BASED TESTING
   - Test general properties
   - Not specific outputs
   - Examples:
     * reverse(reverse(x)) = x
     * len(process(x)) > 0
     * output always valid JSON

6. TESTING STRATEGIES
   ✅ Test happy path
   ✅ Test edge cases (empty, null, large)
   ✅ Test error handling
   ✅ Test state transitions
   ✅ Mock expensive operations
   ✅ Use fixtures for common setup

7. PYTEST BASICS
   # Install
   pip install pytest
   
   # Write test
   def test_something():
       assert 1 + 1 == 2
   
   # Run
   pytest test_file.py -v

8. TESTING CHECKLIST
   For each node:
   ☐ Normal inputs
   ☐ Edge cases
   ☐ Invalid inputs
   ☐ State updates correct
   
   For each workflow:
   ☐ All paths tested
   ☐ Error handling works
   ☐ State properly flows
   ☐ Performance acceptable

9. MOCKING PATTERNS
   # Mock LLM
   with patch('module.LLM') as mock:
       mock.invoke.return_value = Mock(content="...")
   
   # Mock tool
   with patch('module.tool') as mock:
       mock.invoke.return_value = "result"

10. BEST PRACTICES
    ✅ Test behavior, not implementation
    ✅ One assert per test (usually)
    ✅ Clear test names
    ✅ Independent tests
    ✅ Fast tests (mock expensive ops)
    ✅ Deterministic tests

TRY THIS:
- Write tests for your own nodes
- Create fixture for common state
- Add property-based tests
- Measure test coverage
- Set up CI/CD with tests
"""
