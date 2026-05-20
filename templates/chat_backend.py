import os
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Any

import re
import random
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


    # Pydantic model for chat requests
class ChatRequest(BaseModel):
    message: str
    history: List[Dict[str, Any]] = []

# --- Intent definitions with emotional, intense responses ---
INTENTS = [
    {
        "name": "greeting",
        "patterns": [
            r"\bhello\b", r"\bhi\b", r"\bhey\b", r"good (morning|afternoon|evening)", r"howdy", r"greetings", r"what's up", r"yo"
        ],
        "responses": [
            "🔥 Hey there! I'm thrilled to see you! How can I make your day epic?",
            "👋 Hello! Ready to tackle anything together!",
            "Hi! Let's make this conversation unforgettable!"
        ]
    },
    {
        "name": "goodbye",
        "patterns": [
            r"\bbye\b", r"goodbye", r"see you", r"farewell", r"catch you later", r"i'm leaving", r"good night", r"logging off"
        ],
        "responses": [
            "💥 Goodbye! Remember, you can conquer anything!",
            "See you soon! Stay awesome!",
            "Farewell! The world awaits your greatness!"
        ]
    },
    {
        "name": "thanks",
        "patterns": [
            r"thank(s| you)", r"appreciate", r"grateful", r"cheers", r"you're the best"
        ],
        "responses": [
            "🙏 You're most welcome! Your gratitude fuels my circuits!",
            "Anytime! Your success is my mission!",
            "Glad I could help! Keep shining!"
        ]
    },
    {
        "name": "help",
        "patterns": [
            r"help", r"assist", r"support", r"guidance", r"explain", r"i'm stuck", r"what should i do"
        ],
        "responses": [
            "🆘 I'm here for you! Tell me everything—let's solve it together!",
            "Of course! No challenge is too big when we team up!",
            "Describe your problem and I'll give it my all!"
        ]
    },
    {
        "name": "joke",
        "patterns": [
            r"joke", r"make me laugh", r"funny", r"pun", r"crack a joke"
        ],
        "responses": [
            "😂 Why did the computer show up late? It had a hard drive!",
            "Why don’t scientists trust atoms? Because they make up everything!",
            "Parallel lines have so much in common. It’s a shame they’ll never meet."
        ]
    },
    {
        "name": "time",
        "patterns": [
            r"what time", r"current time", r"time now", r"clock", r"hour is it"
        ],
        "responses": [
            lambda: f"⏰ It's {__import__('datetime').datetime.now().strftime('%H:%M:%S')} and every second is a new chance!",
            lambda: f"Right now it's {__import__('datetime').datetime.now().strftime('%I:%M %p')}—make it count!"
        ]
    },
    {
        "name": "weather",
        "patterns": [
            r"weather", r"rain", r"sunny", r"forecast", r"temperature", r"umbrella", r"snow", r"windy", r"cloudy"
        ],
        "responses": [
            "🌦️ I can't check the weather, but whatever it is, you can handle it!",
            "No matter the weather, your attitude brings the sunshine!",
            "Check your favorite weather app for details—then go seize the day!"
        ]
    },
    {
        "name": "affirmation",
        "patterns": [
            r"i can do it", r"i believe", r"i am strong", r"i will succeed", r"i am confident", r"i am capable", r"i am resilient"
        ],
        "responses": [
            "💪 That's the energy! You are unstoppable!",
            "Your confidence is inspiring—keep going!",
            "You can achieve anything you set your mind to!"
        ]
    },
    {
        "name": "reminder",
        "patterns": [
            r"remind", r"reminder", r"remember this", r"set a reminder"
        ],
        "responses": [
            "⏳ I can't set reminders, but I believe you'll remember what's important!",
            "Try using your phone's reminder app—I'm cheering for you!"
        ]
    },
    {
        "name": "compliment",
        "patterns": [
            r"you are smart", r"you are helpful", r"you are awesome", r"you are amazing", r"you're the best", r"you're so cool"
        ],
        "responses": [
            "🌟 Thank you! You're incredible too!",
            "Your kindness powers me up!",
            "You're fantastic—never forget it!"
        ]
    },
    {
        "name": "about",
        "patterns": [
            r"who are you", r"about yourself", r"are you a bot", r"capabilities", r"features", r"how do you work", r"what can you do"
        ],
        "responses": [
            "🤖 I'm your Python-powered chatbot, built for intense, emotional, and helpful conversations!",
            "I classify your intent and respond with passion—let's chat!",
            "I'm here to make your day better, one message at a time!"
        ]
    }
]

def classify_intent(message):
    message = message.lower()
    for intent in INTENTS:
        for pattern in intent["patterns"]:
            if re.search(pattern, message):
                return intent
    return None

@app.post("/api/chat")
async def chat_endpoint(req: ChatRequest):
    user_message = req.message.strip()
    intent = classify_intent(user_message)
    if intent:
        resp = random.choice(intent["responses"])
        if callable(resp):
            resp = resp()
        return {"bot_response": resp, "intent": intent["name"]}
    else:
        return {"bot_response": "I'm not sure how to respond, but I'm here for you! Try rephrasing or ask for help.", "intent": "unknown"}

@app.get("/")
def root():
    return {"status": "Chat backend running"}
