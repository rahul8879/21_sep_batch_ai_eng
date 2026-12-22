from fastapi import FastAPI

from dotenv import load_dotenv
load_dotenv()
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
from ai_logic import agent_run

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins
    allow_methods=["*"],
    allow_headers=["*"],
)


class ChatRequest(BaseModel):
    message : str
    session_id : Optional[str] =None # Noine = New session

class ChatResponse(BaseModel):
    reply : str
    session_id : str
    tools_called : list[str] = []


@app.post('/chat',response_model=ChatResponse)
def chat(req : ChatRequest):
    session_id = 'rahul'
    reply, tool_called = agent_run(req.message,req.session_id)
    return ChatResponse(reply=reply,session_id=req.session_id,tool_called=tool_called)





