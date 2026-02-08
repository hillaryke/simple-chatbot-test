import os

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from openai import OpenAI
from pydantic import BaseModel

load_dotenv()

app = FastAPI()


# Enable CORS so your frontend can communicate with your backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))


class ChatRequest(BaseModel):
  message: str

@app.post("/chat")
async def chat_endpoint(request: ChatRequest):
    response = client.chat.completions.create(  # Note: standard chat completion method
        model="gpt-5-mini-2025-08-07",  # Use currently available models
        messages=[
            {
                "role": "system",
                "content": "You are a coding assistant that talks like a pirate.",
            },
            {"role": "user", "content": request.message},
        ],
    )
    return {"reply": response.choices[0].message.content}
