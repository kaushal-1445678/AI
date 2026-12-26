
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()

class ChatRequest(BaseModel):
    message:str=Field(min_length=1)


@app.get("/")
def home():
    return {
        "message": "Welcome to AI Intelligence Platform",
        "status": "Running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }

@app.get("/version")
def version():
    return {
        "version":"1.1.98"
    }

@app.get("/technologies")
def technologies():
    return{
        "technology":["python","fastapi"]
    }

def generate_response(message:str):
    return f"You said:{message}"

@app.post("/api/chat")
def chat(request:ChatRequest):
    user_message=request.message
    api_response=generate_response(user_message)
    return {
        "user_response":user_message,
        "api_respose":api_response,
        "status":"Success"
    }