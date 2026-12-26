
from fastapi import FastAPI
from pydantic import BaseModel, StringConstraints
from typing import Annotated

app = FastAPI()

conversation_history = []

class ChatRequest(BaseModel):
    message: Annotated[
        str,
        StringConstraints(
            strip_whitespace=True,
            min_length=1,
            max_length=1000
        )
    ]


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

# Analyze the user's message
def analyze_message(message: str):
    return {
        "character_count": len(message),
        "word_count": len(message.split()),
        "preview": message[:30]
    }


# Generate chatbot response
def generate_response(message: str):

    normalized_message = message.lower()

    if normalized_message in ["hello", "hi", "hey", "hello ai"]:
        return "Hello! How can I help you?"

    elif normalized_message in ["bye", "goodbye"]:
        return "Goodbye! Have a great day."

    elif normalized_message == "who are you?":
        return "I am your AI Intelligence Assistant."

    else:
        return f"You said: {message}"

# Store a message in conversation history
def save_message(role: str, content: str):

    message = {
        "role": role,
        "content": content
    }

    conversation_history.append(message)



# Chatbot API
@app.post("/api/chat")
def chat(request: ChatRequest):

    user_message = request.message

    message_details = analyze_message(user_message)

    ai_response = generate_response(user_message)

    save_message("user", user_message)

    save_message("assistant", ai_response)

    return {
        "user_message": user_message,
        "ai_response": ai_response,
        "message_details": message_details,
        "total_messages": len(conversation_history),
        "status": "success"
    }

# Retrieve conversation history
@app.get("/api/history")
def get_history():

    return {
        "total_messages": len(conversation_history),
        "history": conversation_history,
        "status": "success"
    }

# Clear conversation history
@app.delete("/api/history")
def clear_history():

    conversation_history.clear()

    return {
        "message": "Conversation history cleared successfully",
        "total_messages": len(conversation_history),
        "status": "success"
    }