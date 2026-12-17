import os, json
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, ToolMessage, SystemMessage
from langchain_core.tools import tool
from datetime import datetime, date

load_dotenv()

llm = ChatOpenAI(model_name="gpt-4o-mini")


def ans(questions):
    response = llm.invoke([HumanMessage(content=questions)])
    return response.content