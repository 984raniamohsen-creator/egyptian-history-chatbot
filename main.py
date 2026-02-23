# main.py
# FastAPI application with image upload support
import os
from dotenv import load_dotenv

from fastapi import FastAPI, HTTPException, File, UploadFile, Form
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from model import EgyptianHistoryChatbot
import base64
from typing import Optional

# Load environment variables
load_dotenv()

# Initialize FastAPI app
app = FastAPI(
    title="Egyptian History Chatbot API",
    description="A specialized chatbot for answering questions about Egyptian history with image analysis",
    version="2.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Get API keys from environment
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Initialize chatbot
chatbot = EgyptianHistoryChatbot(
    groq_api_key=GROQ_API_KEY,
    gemini_api_key=GEMINI_API_KEY
)

# Request models
class ChatRequest(BaseModel):
    message: str

class ChatResponse(BaseModel):
    response: str

@app.get("/")
def read_root():
    """Root endpoint"""
    return {
        "message": "Welcome to Egyptian History Chatbot API",
        "endpoints": {
            "/chat": "POST - Send a text message",
            "/analyze-image": "POST - Upload and analyze an image",
            "/reset": "POST - Reset conversation",
            "/health": "GET - Health check"
        }
    }

@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    """Chat endpoint for text messages"""
    try:
        if not request.message.strip():
            raise HTTPException(status_code=400, detail="Message cannot be empty")
        
        response = chatbot.get_response(request.message)
        return ChatResponse(response=response)
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/analyze-image", response_model=ChatResponse)
async def analyze_image(
    image: UploadFile = File(...),
    question: Optional[str] = Form(None)
):
    """
    Analyze an uploaded image of Egyptian artifact/landmark
    """
    try:
        # Read image file
        image_bytes = await image.read()
        
        # Convert to base64
        image_base64 = base64.b64encode(image_bytes).decode('utf-8')
        
        # Analyze image (removed is_hieroglyphic parameter)
        analysis = chatbot.analyze_image(image_base64, question)
        
        return ChatResponse(response=analysis)
    
    except Exception as e:
        # Log the actual error for debugging
        print(f"Error in analyze_image: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Image analysis failed: {str(e)}")

@app.post("/reset")
def reset_conversation():
    """Reset conversation history"""
    chatbot.reset_conversation()
    return {"message": "Conversation history has been reset"}

@app.get("/health")
def health_check():
    """Health check"""
    return {"status": "healthy", "service": "Egyptian History Chatbot"}

