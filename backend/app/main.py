import os
import json
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

# Make sure these are installed via pip install langchain langchain-openai python-dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from dotenv import load_dotenv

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

@app.websocket('/ws/chat')
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    
    # We initialize the model here using OpenRouter
    llm = ChatOpenAI(
        model='minimax/minimax-m2.5',
        temperature=0.7,
        max_tokens=600,
        top_p=0.9,
        api_key=os.getenv("OPENROUTER_API_KEY", "dummy_key"),
        base_url="https://openrouter.ai/api/v1"
    )

    try:
        while True:
            data = await websocket.receive_text()
            
            # Predict using Langchain & OpenAI
            # `data` is a JSON array of `{"role": "user"|"assistant", "content": "..."}`
            try:
                msg_history = json.loads(data)
                lc_messages = [SystemMessage(content=system_prompt)]
                for m in msg_history:
                    if m.get("role") == "user":
                        lc_messages.append(HumanMessage(content=m.get("content", "")))
                    else:
                        lc_messages.append(AIMessage(content=m.get("content", "")))
            except json.JSONDecodeError:
                # Fallback to simple string
                lc_messages = [
                    SystemMessage(content=system_prompt),
                    HumanMessage(content=data)
                ]

            response = await llm.ainvoke(lc_messages)
            
            await websocket.send_text(response.content)
            
    except WebSocketDisconnect:
        print('Client disconnected')
    except Exception as e:
        await websocket.send_text(f"Error connecting to AI: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
