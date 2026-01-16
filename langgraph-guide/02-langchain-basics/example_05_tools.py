"""
Example 05: Tools
Learn how to give LLMs the ability to call functions
"""

import sys
sys.path.append('..')

from langchain_core.tools import tool
from langchain_core.messages import HumanMessage, ToolMessage
from shared_config import get_ollama_llm

# Define tools using @tool decorator
@tool
def get_weather(location: str) -> str:
    """Get the current weather for a location.
    
    Args:
        location: City name to get weather for
    """
    # Simulated weather API
    weather_data = {
        "new york": "Sunny, 72°F",
        "london": "Cloudy, 15°C",
        "tokyo": "Rainy, 20°C"
    }
    return weather_data.get(location.lower(), "Weather data not available")

@tool
def calculate(expression: str) -> str:
    """Safely evaluate a mathematical expression.
    
    Args:
        expression: Math expression like "2 + 2 * 3"
    """
    try:
        result = eval(expression, {"__builtins__": {}}, {})
        return f"Result: {result}"
    except Exception as e:
        return f"Error: {e}"

@tool
def search_database(query: str) -> str:
    """Search a product database.
    
    Args:
        query: Product to search for
    """
    products = {
        "laptop": "MacBook Pro - $1,299",
        "phone": "iPhone 15 - $799",
        "headphones": "AirPods Pro - $249"
    }
    return products.get(query.lower(), "Product not found")

def example_tool_binding():
    """Bind tools to an LLM"""
    print("\n" + "=" * 60)
    print("📝 Example 1: Tool Binding")
    print("=" * 60)
    
    llm = get_ollama_llm()
    
    # Bind tools to the LLM
    tools = [get_weather, calculate, search_database]
    llm_with_tools = llm.bind_tools(tools)
    
    # Ask a question that requires a tool
    response = llm_with_tools.invoke("What's the weather in Tokyo?")
    
    print(f"\n🤖 LLM Response Type: {type(response)}")
    print(f"📊 Tool Calls: {len(response.tool_calls)}")
    
    if response.tool_calls:
        tool_call = response.tool_calls[0]
        print(f"\n🔧 Tool Called:")
        print(f"   Name: {tool_call['name']}")
        print(f"   Arguments: {tool_call['args']}")

def example_tool_execution():
    """Execute tools based on LLM's decision"""
    print("\n" + "=" * 60)
    print("📝 Example 2: Tool Execution")
    print("=" * 60)
    
    llm = get_ollama_llm()
    tools = [get_weather, calculate, search_database]
    llm_with_tools = llm.bind_tools(tools)
    
    # Create tool map
    tool_map = {tool.name: tool for tool in tools}
    
    question = "What is 15 * 23?"
    print(f"\n❓ Question: {question}")
    
    # Get LLM response
    response = llm_with_tools.invoke(question)
    
    if response.tool_calls:
        tool_call = response.tool_calls[0]
        tool_name = tool_call['name']
        tool_args = tool_call['args']
        
        print(f"\n🔧 LLM wants to call: {tool_name}")
        print(f"   With arguments: {tool_args}")
        
        # Execute the tool
        tool_to_call = tool_map[tool_name]
        tool_result = tool_to_call.invoke(tool_args)
        
        print(f"\n✅ Tool Result: {tool_result}")

def example_multi_step_tool_use():
    """LLM decides which tool to use in a conversation"""
    print("\n" + "=" * 60)
    print("📝 Example 3: Multi-Step Tool Use")
    print("=" * 60)
    
    llm = get_ollama_llm()
    tools = [get_weather, calculate, search_database]
    llm_with_tools = llm.bind_tools(tools)
    tool_map = {tool.name: tool for tool in tools}
    
    questions = [
        "What's the weather in New York?",
        "Calculate 100 / 4",
        "Find me a phone"
    ]
    
    for question in questions:
        print(f"\n{'─' * 60}")
        print(f"❓ {question}")
        
        response = llm_with_tools.invoke(question)
        
        if response.tool_calls:
            tool_call = response.tool_calls[0]
            tool_name = tool_call['name']
            
            # Execute tool
            tool_result = tool_map[tool_name].invoke(tool_call['args'])
            
            print(f"🔧 Used tool: {tool_name}")
            print(f"✅ Result: {tool_result}")
        else:
            print(f"💬 Direct answer: {response.content}")

def example_tool_with_context():
    """Use tools with conversation context"""
    print("\n" + "=" * 60)
    print("📝 Example 4: Tools with Context")
    print("=" * 60)
    
    llm = get_ollama_llm()
    tools = [get_weather, calculate]
    llm_with_tools = llm.bind_tools(tools)
    tool_map = {tool.name: tool for tool in tools}
    
    # Initial question
    messages = [HumanMessage(content="What's the weather in London?")]
    
    print("\n🔄 Turn 1:")
    response = llm_with_tools.invoke(messages)
    
    if response.tool_calls:
        # Execute tool
        tool_call = response.tool_calls[0]
        result = tool_map[tool_call['name']].invoke(tool_call['args'])
        
        print(f"   Tool: {tool_call['name']}")
        print(f"   Result: {result}")
        
        # Add tool result to conversation
        messages.append(response)
        messages.append(ToolMessage(content=result, tool_call_id=tool_call['id']))
        
        # Follow-up question
        print("\n🔄 Turn 2:")
        messages.append(HumanMessage(content="Is that warm or cold?"))
        
        final_response = llm_with_tools.invoke(messages)
        print(f"   Answer: {final_response.content}")

def main():
    """Run all tool examples"""
    print("=" * 60)
    print("🚀 LangChain Tools Examples")
    print("=" * 60)
    
    example_tool_binding()
    example_tool_execution()
    example_multi_step_tool_use()
    example_tool_with_context()
    
    print("\n✅ All examples complete!")

if __name__ == "__main__":
    main()

"""
🎓 BEGINNER'S GUIDE:

1. WHAT ARE TOOLS?
   - Functions that LLMs can call
   - Give LLMs access to external capabilities
   - Examples: calculator, web search, database lookup
   
2. DEFINING TOOLS
   @tool
   def my_tool(arg: str) -> str:
       \"\"\"Description for the LLM.\"\"\"
       return result
   
   - Use @tool decorator
   - Add type hints
   - Write clear docstring (LLM reads this!)

3. TOOL BINDING
   llm_with_tools = llm.bind_tools([tool1, tool2])
   
   - Tells LLM what tools are available
   - LLM decides when to use them
   - LLM provides arguments

4. TOOL EXECUTION FLOW
   1. User asks question
   2. LLM decides if it needs a tool
   3. LLM returns tool_call (name + arguments)
   4. You execute the tool
   5. Return result to LLM
   6. LLM formulates final answer

5. TOOL CALLS
   response.tool_calls = [
       {
           'name': 'get_weather',
           'args': {'location': 'Tokyo'},
           'id': 'call_123'
       }
   ]

6. WHY TOOLS?
   - LLMs can't access real data
   - LLMs can't perform actions
   - Tools enable: databases, APIs, calculations, etc.
   - Foundation of agentic systems!

7. BEST PRACTICES
   - Clear, descriptive function names
   - Detailed docstrings
   - Strong type hints
   - Handle errors gracefully
   - Keep tools focused (one purpose)

TRY THIS:
- Create a tool that returns current time
- Make a tool that converts temperatures
- Build a tool that searches a list
- Create a multi-step workflow with 3+ tools
"""
