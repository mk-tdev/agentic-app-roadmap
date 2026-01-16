"""
Example 02: Messages
Learn how to structure conversations with different message types
"""

import sys
sys.path.append('..')

from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from shared_config import get_ollama_llm

def example_system_message():
    """Use SystemMessage to set LLM behavior"""
    print("\n" + "=" * 60)
    print("📝 Example 1: System Message")
    print("=" * 60)
    
    llm = get_ollama_llm()
    
    # System message defines behavior
    messages = [
        SystemMessage(content="You are a helpful chef. Keep responses under 50 words."),
        HumanMessage(content="How do I make pasta?")
    ]
    
    response = llm.invoke(messages)
    print(f"\n💬 Response: {response.content}")

def example_conversation_history():
    """Build multi-turn conversations"""
    print("\n" + "=" * 60)
    print("📝 Example 2: Conversation History")
    print("=" * 60)
    
    llm = get_ollama_llm()
    
    # Conversation with context
    messages = [
        SystemMessage(content="You are a math tutor."),
        HumanMessage(content="What is 5 + 3?"),
        AIMessage(content="5 + 3 = 8"),
        HumanMessage(content="What about if I multiply that by 2?")
    ]
    
    print("\n📜 Conversation:")
    for msg in messages:
        role = msg.__class__.__name__.replace("Message", "")
        print(f"   {role}: {msg.content}")
    
    response = llm.invoke(messages)
    print(f"\n   AI: {response.content}")

def example_role_based_conversation():
    """Different system messages for different behaviors"""
    print("\n" + "=" * 60)
    print("📝 Example 3: Role-Based Behavior")
    print("=" * 60)
    
    llm = get_ollama_llm()
    
    question = "Explain recursion."
    
    roles = [
        "You are a computer science professor. Be technical.",
        "You are a kindergarten teacher. Use simple words.",
        "You are a poet. Respond in verse."
    ]
    
    for role in roles:
        print(f"\n🎭 Role: {role[:40]}...")
        messages = [
            SystemMessage(content=role),
            HumanMessage(content=question)
        ]
        response = llm.invoke(messages)
        print(f"   Response: {response.content[:100]}...")

def example_message_attributes():
    """Explore message attributes"""
    print("\n" + "=" * 60)
    print("📝 Example 4: Message Attributes")
    print("=" * 60)
    
    # Create messages with metadata
    human_msg = HumanMessage(
        content="Hello!",
        name="User123",
        additional_kwargs={"user_id": "abc123"}
    )
    
    system_msg = SystemMessage(
        content="You are helpful.",
        additional_kwargs={"version": "1.0"}
    )
    
    print("\n📊 Human Message:")
    print(f"   Type: {human_msg.type}")
    print(f"   Content: {human_msg.content}")
    print(f"   Name: {human_msg.name}")
    print(f"   Metadata: {human_msg.additional_kwargs}")
    
    print("\n📊 System Message:")
    print(f"   Type: {system_msg.type}")
    print(f"   Content: {system_msg.content}")
    print(f"   Metadata: {system_msg.additional_kwargs}")

def example_building_chat_history():
    """Dynamically build conversation history"""
    print("\n" + "=" * 60)
    print("📝 Example 5: Dynamic Chat History")
    print("=" * 60)
    
    llm = get_ollama_llm()
    
    # Start with system message
    chat_history = [
        SystemMessage(content="You are a helpful coding assistant.")
    ]
    
    # Simulated conversation
    conversation = [
        ("What is a variable?", "A variable stores data."),
        ("How do I create one in Python?", "Use: x = 10"),
        ("Can you show me more examples?", None)  # We'll generate this
    ]
    
    for human_text, ai_text in conversation:
        # Add human message
        chat_history.append(HumanMessage(content=human_text))
        
        if ai_text:
            # Add existing AI response
            chat_history.append(AIMessage(content=ai_text))
        else:
            # Generate new response
            response = llm.invoke(chat_history)
            chat_history.append(AIMessage(content=response.content))
    
    # Display final conversation
    print("\n📜 Complete Conversation:")
    for msg in chat_history:
        role = msg.__class__.__name__.replace("Message", "")
        print(f"\n   {role}: {msg.content[:70]}...")

def main():
    """Run all message examples"""
    print("=" * 60)
    print("🚀 LangChain Messages Examples")
    print("=" * 60)
    
    example_system_message()
    example_conversation_history()
    example_role_based_conversation()
    example_message_attributes()
    example_building_chat_history()
    
    print("\n✅ All examples complete!")

if __name__ == "__main__":
    main()

"""
🎓 BEGINNER'S GUIDE:

1. MESSAGE TYPES
   - SystemMessage: Sets LLM behavior/personality
   - HumanMessage: User input
   - AIMessage: LLM response
   - ToolMessage: Results from tool calls (covered later)

2. WHY DIFFERENT TYPES?
   - Helps LLM understand context
   - System = instructions
   - Human = user questions
   - AI = previous responses (for context)

3. SYSTEM MESSAGES
   - Always put first in conversation
   - Sets role, tone, rules
   - Examples:
     * "You are a helpful assistant."
     * "Respond in JSON format."
     * "Keep answers under 50 words."

4. CONVERSATION HISTORY
   messages = [
       SystemMessage("You are helpful"),  # Behavior
       HumanMessage("Hi"),                # User turn 1
       AIMessage("Hello!"),               # AI turn 1
       HumanMessage("What is 2+2?"),      # User turn 2
   ]
   
   LLM sees ALL messages for context

5. BUILDING CHAT
   # Start
   history = [SystemMessage("You are helpful")]
   
   # User asks
   history.append(HumanMessage("Question"))
   
   # Get response
   response = llm.invoke(history)
   
   # Store response
   history.append(AIMessage(response.content))
   
   # Repeat!

6. MESSAGE ATTRIBUTES
   - content: The actual text
   - type: "system", "human", "ai", "tool"
   - name: Optional sender name
   - additional_kwargs: Custom metadata

TRY THIS:
- Create a 5-turn conversation
- Try different system messages for same question
- Build a chatbot that remembers prior context
- Add custom metadata to messages
"""
