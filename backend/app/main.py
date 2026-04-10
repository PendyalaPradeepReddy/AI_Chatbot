import os
import json
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

# Make sure these are installed via pip install langchain langchain-openai python-dotenv
from langchain_openai import ChatOpenAI
import os
import json
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from dotenv import load_dotenv

from services.nlp import RAGEngine

load_dotenv(os.path.join(os.path.dirname(__file__), "..", ".env"))

app = FastAPI(title='Leo')

app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*'],
)

# Set up LangChain
system_prompt = (
    "You are a smart AI assistant for students. Keep answers short and clear."
)

# Initialize our new Retrieval-Augmented Generation Engine
rag_engine = RAGEngine(os.path.join(os.path.dirname(__file__), "data", "knowledge.txt"))

@app.get('/')
async def root():
    return {"message": "AI ChatBot Backend is running. Please use the /ws/chat WebSocket endpoint."}

@app.websocket('/ws/chat')
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    
    try:
        while True:
            data = await websocket.receive_text()
            
            try:
                # Assuming data consists of a JSON array, extract the latest user message
                msg_history = json.loads(data)
                last_user_msg = next((m.get("content") for m in reversed(msg_history) if m.get("role") == "user"), "")
                if not last_user_msg:
                    last_user_msg = "Hello!"
            except json.JSONDecodeError:
                last_user_msg = data

            # Use our customized RAG pipeline from nlp.py
            # For a production setup, we might want this to run asynchronously / use an ainvoke
            # Since RAGEngine.generate_response is sync, we can run it in a threadpool to not block asyncio
            import asyncio
            loop = asyncio.get_event_loop()
            answer = await loop.run_in_executor(None, rag_engine.generate_response, last_user_msg)
            
            await websocket.send_text(answer)
            
    except WebSocketDisconnect:
        print('Client disconnected')
    except Exception as e:
        await websocket.send_text(f"Error connecting to AI: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
