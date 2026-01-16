"""
FastAPI for Agent APIs - Complete Guide
Build production-ready APIs for AI agents
"""

import sys
sys.path.append('..')

from fastapi import FastAPI, BackgroundTasks, WebSocket
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from typing import AsyncIterator
import asyncio
import json
from shared_config import get_ollama_llm

# Initialize FastAPI app
app = FastAPI(title="Agent API", description="Production AI Agent API")

# ========== MODELS ==========

class ChatRequest(BaseModel):
    """Request model for chat"""
    message: str
    stream: bool = False

class ChatResponse(BaseModel):
    """Response model for chat"""
    response: str
    tokens: int = 0

class WorkflowRequest(BaseModel):
    """Request for workflow execution"""
    task: str
    priority: str = "normal"

# ========== EXAMPLE 1: Basic Endpoints ==========

@app.get("/")
async def root():
    """Health check endpoint"""
    return {"status": "healthy", "service": "Agent API"}

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    Basic chat endpoint
    
    Example:
        POST /chat
        {"message": "Hello"}
    """
    llm = get_ollama_llm()
    
    response = llm.invoke(request.message)
    
    return ChatResponse(
        response=response.content,
        tokens=len(response.content.split())
    )

# ========== EXAMPLE 2: Streaming Response ==========

async def generate_stream(message: str) -> AsyncIterator[str]:
    """Generate streaming response"""
    llm = get_ollama_llm(streaming=True)
    
    for chunk in llm.stream(message):
        # Send each token as JSON
        data = json.dumps({"token": chunk.content}) + "\n"
        yield data
        await asyncio.sleep(0.01)  # Small delay for demo

@app.post("/chat/stream")
async def chat_stream(request: ChatRequest):
    """
    Streaming chat endpoint
    
    Example:
        POST /chat/stream
        {"message": "Tell me a story", "stream": true}
        
    Returns:
        Server-Sent Events (SSE) stream
    """
    return StreamingResponse(
        generate_stream(request.message),
        media_type="application/x-ndjson"
    )

# ========== EXAMPLE 3: Background Tasks ==========

# Simulated task storage
task_store = {}

def run_workflow_background(task_id: str, task: str):
    """Run workflow in background"""
    import time
    
    task_store[task_id] = {"status": "running", "progress": 0}
    
    # Simulate long-running task
    for i in range(1, 6):
        time.sleep(1)
        task_store[task_id]["progress"] = i * 20
    
    # Complete task
    llm = get_ollama_llm()
    result = llm.invoke(f"Briefly complete this task: {task}")
    
    task_store[task_id] = {
        "status": "complete",
        "progress": 100,
        "result": result.content[:100]
    }

@app.post("/workflow")
async def start_workflow(request: WorkflowRequest, background_tasks: BackgroundTasks):
    """
    Start long-running workflow in background
    
    Example:
        POST /workflow
        {"task": "Analyze data", "priority": "high"}
        
    Returns:
        {"task_id": "abc123"}
        
    Check status:
        GET /workflow/abc123
    """
    import uuid
    task_id = str(uuid.uuid4())[:8]
    
    # Add to background tasks
    background_tasks.add_task(run_workflow_background, task_id, request.task)
    
    return {"task_id": task_id, "status": "queued"}

@app.get("/workflow/{task_id}")
async def get_workflow_status(task_id: str):
    """
    Get workflow status
    
    Example:
        GET /workflow/abc123
    """
    if task_id not in task_store:
        return {"error": "Task not found"}, 404
    
    return task_store[task_id]

# ========== EXAMPLE 4: WebSocket ==========

@app.websocket("/ws/chat")
async def websocket_chat(websocket: WebSocket):
    """
    WebSocket chat endpoint for bidirectional communication
    
    Connect to: ws://localhost:8000/ws/chat
    
    Send:
        {"message": "Hello"}
        
    Receive:
        {"type": "token", "content": "Hi"}
        {"type": "done"}
    """
    await websocket.accept()
    
    try:
        while True:
            # Receive message
            data = await websocket.receive_text()
            message_data = json.loads(data)
            
            # Send acknowledgment
            await websocket.send_json({"type": "ack", "received": True})
            
            # Stream response
            llm = get_ollama_llm(streaming=True)
            
            for chunk in llm.stream(message_data["message"]):
                await websocket.send_json({
                    "type": "token",
                    "content": chunk.content
                })
                await asyncio.sleep(0.01)
            
            # Send completion
            await websocket.send_json({"type": "done"})
            
    except Exception as e:
        print(f"WebSocket error: {e}")
    finally:
        await websocket.close()

# ========== EXAMPLE 5: Error Handling ==========

@app.post("/chat/safe")
async def chat_safe(request: ChatRequest):
    """
    Chat endpoint with comprehensive error handling
    
    Example:
        POST /chat/safe
        {"message": "Hello"}
    """
    try:
        # Validate input
        if not request.message or len(request.message) < 1:
            return {"error": "Message required"}, 400
        
        if len(request.message) > 1000:
            return {"error": "Message too long (max 1000 chars)"}, 400
        
        # Get LLM response
        llm = get_ollama_llm()
        response = llm.invoke(request.message)
        
        return {
            "success": True,
            "response": response.content,
            "tokens": len(response.content.split())
        }
        
    except Exception as e:
        return {
            "success": False,
            "error": str(e),
            "message": "An error occurred processing your request"
        }, 500

# ========== EXAMPLE 6: Batch Processing ==========

class BatchRequest(BaseModel):
    """Batch processing request"""
    messages: list[str]

@app.post("/chat/batch")
async def chat_batch(request: BatchRequest):
    """
    Process multiple messages in one request
    
    Example:
        POST /chat/batch
        {"messages": ["Hello", "What is AI?", "Goodbye"]}
    """
    llm = get_ollama_llm()
    
    responses = llm.batch(request.messages)
    
    return {
        "count": len(responses),
        "results": [
            {"input": msg, "output": resp.content[:100]}
            for msg, resp in zip(request.messages, responses)
        ]
    }

# ========== MAIN ==========

if __name__ == "__main__":
    import uvicorn
    
    print("=" * 60)
    print("🚀 FastAPI Agent API - Complete Guide")
    print("=" * 60)
    print("\n📚 Examples Included:")
    print("   1. Basic chat endpoint (POST /chat)")
    print("   2. Streaming responses (POST /chat/stream)")
    print("   3. Background tasks (POST /workflow)")
    print("   4. WebSocket chat (WS /ws/chat)")
    print("   5. Error handling (POST /chat/safe)")
    print("   6. Batch processing (POST /chat/batch)")
    print("\n🌐 Starting server...")
    print("   API Docs: http://localhost:8000/docs")
    print("   Interactive: http://localhost:8000/redoc")
    print("\n💡 Press Ctrl+C to stop\n")
    
    uvicorn.run(app, host="0.0.0.0", port=8000, log_level="info")

"""
🎓 BEGINNER'S GUIDE:

1. FASTAPI BASICS
   from fastapi import FastAPI
   app = FastAPI()
   
   @app.get("/")
   async def root():
       return {"message": "Hello"}

2. REQUEST/RESPONSE MODELS
   from pydantic import BaseModel
   
   class Request(BaseModel):
       message: str
   
   @app.post("/chat")
   async def chat(request: Request):
       return {"response": request.message}

3. STREAMING RESPONSES
   - Use StreamingResponse
   - Yield chunks asynchronously
   - Great for LLM token streaming
   - Better UX (progressive display)

4. BACKGROUND TASKS
   - For long-running operations
   - Don't block request
   - Return task ID immediately
   - Client polls for status

5. WEBSOCKETS
   - Bidirectional communication
   - Real-time updates
   - Perfect for chat interfaces
   - Maintains persistent connection

6. ERROR HANDLING
   try:
       # Your code
   except Exception as e:
       return {"error": str(e)}, 500

7. RUNNING THE API
   # Development
   uvicorn main:app --reload
   
   # Production
   uvicorn main:app --host 0.0.0.0 --port 8000

8. TESTING
   - Visit /docs for Swagger UI
   - Visit /redoc for ReDoc
   - Use curl or Postman
   - Write pytest tests

9. BEST PRACTICES
   ✅ Use Pydantic models for validation
   ✅ Add type hints everywhere
   ✅ Handle errors gracefully
   ✅ Use background tasks for slow operations
   ✅ Stream when possible
   ✅ Document with docstrings
   ✅ Version your API (/v1/chat)

10. PRODUCTION TIPS
    - Add authentication (JWT, API keys)
    - Rate limiting
    - CORS configuration
    - Logging and monitoring
    - Database for persistence
    - Docker containerization

TRY THIS:
- Test all endpoints with /docs
- Connect to WebSocket from frontend
- Add authentication middleware
- Implement rate limiting
- Deploy to production server
"""
