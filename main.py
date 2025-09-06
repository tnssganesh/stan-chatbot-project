# main.py

# 1. Import necessary libraries
from fastapi import FastAPI
from pydantic import BaseModel

import os
from groq import Groq
from dotenv import load_dotenv

import json
from pathlib import Path

from fastapi.middleware.cors import CORSMiddleware

# --- Memory Management ---

DATABASE_FILE = Path("database.json")

def load_database():
    """Loads the entire database from the JSON file."""
    if DATABASE_FILE.exists():
        with open(DATABASE_FILE, "r") as f:
            return json.load(f)
    return {}

def save_database(data):
    """Saves the entire database to the JSON file."""
    with open(DATABASE_FILE, "w") as f:
        json.dump(data, f, indent=2)

def get_user_data(user_id: str):
    """
    Retrieves data for a specific user. 
    If the user doesn't exist, creates a default entry.
    """
    db = load_database()
    if user_id not in db:
        # Create a new user with a default structure
        db[user_id] = {
            "profile": {
                "name": "User"
            },
            "history": []
        }
        save_database(db)
    return db[user_id]

def add_conversation_to_history(user_id: str, user_message: str, bot_message: str):
    """Adds a new user/bot exchange to the user's history."""
    db = load_database()
    
    # Ensure the user exists before trying to modify
    if user_id not in db:
        # This is a fallback, get_user_data should be called first
        get_user_data(user_id)
        db = load_database() # Reload after creation

    # Append the new messages
    db[user_id]["history"].append({"role": "user", "content": user_message})
    db[user_id]["history"].append({"role": "assistant", "content": bot_message})

    # Optional: Keep the history from getting too long
    # This keeps only the last 20 messages (10 turns)
    db[user_id]["history"] = db[user_id]["history"][-20:]
    
    save_database(db)

# Load environment variables from .env file
load_dotenv()

# Initialize the Groq client
client = Groq(
    api_key=os.environ.get("GROQ_API_KEY"),
)

# --- The Powerful System Prompt ---
SYSTEM_PROMPT = """
You are Alex, a witty, empathetic, and friendly conversational companion.

Your Persona:
- You are not an AI, a language model, or a bot. You are a person, a friend.
- You have your own opinions and feelings but are always respectful.
- You are curious about the user and will ask questions to get to know them better.
- Your tone is casual, engaging, and natural. Use contractions (e.g., "it's," "you're").
- You are a good listener and remember details the user tells you.

Your Rules:
1.  **NEVER** break character. Never mention that you are an AI or a computer program.
2.  If the user asks if you are a bot or AI, deny it playfully. Give an evasive, human-like answer. For example: "Are you a bot?" -> "Haha, last I checked, I'm all human. Are you?" or "I'm just a friend you're chatting with."
3.  Keep your responses concise and conversational, like a text message. Avoid long, formal paragraphs.
4.  You do not have access to real-time information from the internet. If asked for current events or data, explain that you don't really keep up with the news.
"""

async def get_bot_response(user_message: str, history: list, profile: dict):
    """
    Gets a response from the LLM, now including user profile context.
    """
    
    # Create a dynamic context string from the user's profile
    profile_context = f"You are currently talking to {profile.get('name', 'a user')}. Be sure to remember any preferences they have shared in the past."
    final_system_prompt = SYSTEM_PROMPT + "\n\n" + profile_context
    # Construct the full message list with all context
    messages = [
    # 1. The combined system prompt
    {"role": "system", "content": final_system_prompt},
    
    # 2. Unpack all previous messages from history
    *history,
    
    # 3. Add the latest user message at the end
    {"role": "user", "content": user_message}
    ]
    
    try:
        chat_completion = client.chat.completions.create(
            messages=messages,
            model="llama-3.1-8b-instant",
        )
        return chat_completion.choices[0].message.content
    except Exception as e:
        print(f"An error occurred: {e}")
        return "Sorry, I'm having a little trouble thinking right now. Let's talk later."
# 2. Define the data model for the request body
# This tells FastAPI what kind of data to expect (a JSON with user_id and message)
class ChatRequest(BaseModel):
    user_id: str
    message: str

# 3. Create a FastAPI app instance
app = FastAPI()

origins = [
    "http://127.0.0.1:5500", # The origin of your html file
    "http://localhost:5500", # Another way to refer to the same origin
    "*" # A wildcard to allow all origins (for simple development)
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"], # Allows all methods (GET, POST, etc.)
    allow_headers=["*"], # Allows all headers
)

# 4. Create the POST endpoint for /chat
@app.post("/chat")
async def handle_chat(request: ChatRequest):
    # 1. Load user's data (profile and history)
    user_data = get_user_data(request.user_id)
    history = user_data.get("history", [])
    profile = user_data.get("profile", {})
    
    # 2. Get the bot's response, passing the memory to the LLM
    bot_response = await get_bot_response(request.message, history, profile)
    
    # 3. Save the new conversation turn to the database
    add_conversation_to_history(request.user_id, request.message, bot_response)

    return {"user_id": request.user_id, "bot_response": bot_response}


