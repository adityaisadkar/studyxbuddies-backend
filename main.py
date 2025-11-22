from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from groq import Groq
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize FastAPI app
app = FastAPI(
    title="StudyXBuddies API",
    description="Backend API for last-minute revision chatbot",
    version="1.0.0"
)

# Configure CORS - UPDATE THIS PART
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://studyxbuddies-frontend.vercel.app",  # Your Vercel URL
        "https://*.vercel.app",  # All Vercel preview deployments
        "http://localhost:5173",  # Local development (Vite)
        "http://localhost:3000"   # Local development (backup)
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize Groq client
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY not found in environment variables")

client = Groq(api_key=GROQ_API_KEY)

# Request/Response models
class ChatRequest(BaseModel):
    message: str
    username: str = "Student"  # Optional username

class ChatResponse(BaseModel):
    response: str
    success: bool

# Root endpoint
@app.get("/")
async def root():
    return {
        "message": "StudyXBuddies API is running!",
        "endpoints": {
            "/chat": "POST - Send a question and get a response",
            "/health": "GET - Check API health"
        }
    }

# Health check endpoint
@app.get("/health")
async def health():
    return {"status": "healthy", "service": "StudyXBuddies API"}

# Main chat endpoint
@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    Send a question and receive an answer from the AI tutor.
    
    Request Body:
    {
        "message": "What is photosynthesis?",
        "username": "Aditya"  (optional)
    }
    
    Response:
    {
        "response": "Photosynthesis is...",
        "success": true
    }
    """
    try:
        if not request.message or request.message.strip() == "":
            raise HTTPException(status_code=400, detail="Message cannot be empty")
        
        # Call Groq API
        completion = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {
                    "role": "system",
                    "content": (
                        f"You are StudyXBuddies, a last-minute revision helper for {request.username}. "
                        "Keep answers short, simple, exam-focused, and provide only correct information. "
                        "Use bullet points for lists and explain concepts clearly."
                    )
                },
                {
                    "role": "user",
                    "content": request.message
                }
            ],
            temperature=0.4,
            max_completion_tokens=300,
            top_p=1,
            stream=False
        )
        
        answer = completion.choices[0].message.content
        
        return ChatResponse(
            response=answer,
            success=True
        )
        
    except Exception as e:
        raise HTTPException(
            status_code=500, 
            detail=f"Error processing request: {str(e)}"
        )

# Run with: uvicorn main:app --reload --port 8000