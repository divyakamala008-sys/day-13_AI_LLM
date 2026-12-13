
import os
import time
from google import genai

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel
from dotenv import load_dotenv

from database import (
    save_message,
    get_chat_history,
    clear_chat_history
)

# Load API key
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY or API_KEY == "YOUR_GEMINI_API_KEY":
    raise ValueError("Please add your Gemini API key in .env")

# Gemini client
client = genai.Client(api_key=API_KEY)

# Create FastAPI application
app = FastAPI(title="AI Chatbot")


class ChatRequest(BaseModel):
    message: str


@app.get("/")
def home():
    return FileResponse("chat.html")


@app.post("/chat")
def chat(request: ChatRequest):

    user_message = request.message.strip()

    if not user_message:
        raise HTTPException(
            status_code=400,
            detail="Message cannot be empty"
        )

    history = get_chat_history()

    prompt = """
    You are a helpful AI assistant.
    Answer clearly and politely.
    """

    for item in history:
        prompt += f"\n{item['role']}: {item['message']}"

    prompt += f"\nuser: {user_message}"

    for attempt in range(3):
        try:
            response = client.models.generate_content(
                model="gemini-3.8-flash",
                contents=prompt
            )

            bot_reply = response.text

            if not bot_reply:
                raise ValueError("Empty response from Gemini")

            save_message("user", user_message)
            save_message("assistant", bot_reply)

            return {
                "reply": bot_reply,
                "history": get_chat_history()
            }

        except Exception as error:

            error_message = str(error)

            temporary_error = any(
                code in error_message
                for code in [
                    "503",
                    "UNAVAILABLE",
                    "429",
                    "RESOURCE_EXHAUSTED"
                ]
            )

            if temporary_error and attempt < 2:
                time.sleep(2 ** (attempt + 1))
                continue

            raise HTTPException(
                status_code=503 if temporary_error else 500,
                detail=(
                    "Gemini is temporarily busy. Please try again later."
                    if temporary_error
                    else error_message
                )
            )


@app.get("/history")
def history():
    return {"history": get_chat_history()}


@app.delete("/history")
def delete_history():
    clear_chat_history()
    return {"message": "Chat history cleared"}
