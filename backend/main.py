from fastapi import FastAPI, Query
from dotenv import load_dotenv
import os
from google import genai

# Load environment variables
load_dotenv()

# Create FastAPI app
app = FastAPI()

# Create Gemini client
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

# Home API
@app.get("/")
def home():
    return {
        "message": "Backend is working 🚀"
    }

# Chat API
@app.get("/chat")
def chat(question: str = Query(...)):
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=question
    )

    return {
        "question": question,
        "answer": response.text
    }