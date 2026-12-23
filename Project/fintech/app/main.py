from fastapi import FastAPI,HTTPException
from fastapi.responses import HTMLResponse # if you want to return html page as a output
import uuid
from fastapi import Request, Response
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

@app.get("/")
def home():
    # you can return the html page
    return HTMLResponse(content=open("index.html").read())




# @app.post('/chat',response_model=ChatResponse)
# def chat(req : ChatRequest):
    
#     session_id = str(uuid.uuid4())
#     reply, tool_called = agent_run(req.message,session_id)
#     return ChatResponse(reply=reply,session_id=session_id,tool_called=tool_called)


@app.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest, request: Request, response: Response):

    # Retrieve existing session ID from cookie
    session_id = request.cookies.get("session_id")

    # Create session only if it does not exist
    if not session_id:
        session_id = str(uuid.uuid4())

        response.set_cookie(
            key="session_id",
            value=session_id,
            httponly=True,
            samesite="lax"
        )

    reply, tool_called = agent_run(req.message, session_id)

    return ChatResponse(
        reply=reply,
        session_id=session_id,
        tool_called=tool_called
    )


