from fastapi import FastAPI, Header
from pydantic import BaseModel

app = FastAPI()

@app.get('/')
async def read_root():
    return {"message": "Hello World"}

@app.get('/greet/{name}')
async def greet_name(name:str, last_name:str = "vazquez", user_agent: str | None = Header(None)) -> dict:
    return {"message":f"Hello {name} {last_name} {user_agent}"}