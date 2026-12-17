from fastapi import FastAPI
# CORS origin
from fastapi.middleware.cors import CORSMiddleware
from llm import ans


origins = [
   "*"
]



app = FastAPI()

app.add_middleware(
   CORSMiddleware,
   allow_origins=origins,
)





