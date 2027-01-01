
from fastapi import FastAPI
from pydantic import BaseModel, StringConstraints
from typing import Annotated, Literal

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

    elif "python" in normalized_message:
        return "Python is a popular programming language used in AI."

    elif "fastapi" in normalized_message:
        return "FastAPI is a Python framework for building APIs."

    elif "help" in normalized_message:
        return "I can help you learn Python, FastAPI and AI."

    else:
        return f"You said: {message}"


# Save message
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


# Get conversation history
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


# Filter history by role
@app.get("/api/history/filter")
def filter_history(role: Literal["user", "assistant"]):

    filtered_messages = []

    for message in conversation_history:

        if message["role"] == role:
            filtered_messages.append(message)

    return {
        "role": role,
        "total_messages": len(filtered_messages),
        "messages": filtered_messages,
        "status": "success"
    }


# Search conversation history
@app.get("/api/history/search")
def search_history(
    keyword: Annotated[
        str,
        StringConstraints(
            strip_whitespace=True,
            min_length=1
        )
    ]
):

    matched_messages = []

    normalized_keyword = keyword.lower()

    for message in conversation_history:

        content = message["content"].lower()

        if normalized_keyword in content:
            matched_messages.append(message)

    return {
        "keyword": keyword,
        "total_matches": len(matched_messages),
        "messages": matched_messages,
        "status": "success"
    }


# Calculate conversation statistics
@app.get("/api/history/stats")
def get_statistics():

    user_count = 0
    assistant_count = 0
    total_words = 0
    total_characters = 0

    for message in conversation_history:

        if message["role"] == "user":
            user_count += 1

        elif message["role"] == "assistant":
            assistant_count += 1

        total_words += len(message["content"].split())

        total_characters += len(message["content"])

    return {
        "total_messages": len(conversation_history),
        "user_messages": user_count,
        "assistant_messages": assistant_count,
        "total_words": total_words,
        "total_characters": total_characters,
        "status": "success"
    }