from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

def get_llm():
    """
    Returns the LLM instance for generating content.
    
    Configure your Groq API key in environment variables:
    GROQ_API_KEY='your-api-key-here'
    
    Available Groq models:
    - llama-3.2-90b-vision-preview (Latest - Recommended)
    - llama-3.2-11b-vision-preview (Faster)
    - mixtral-8x7b-32768 (Alternative)
    """
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError(
            "GROQ_API_KEY not found! Please set it in your .env file.\n"
            "Get your FREE API key from: https://console.groq.com/keys"
        )
    
    return ChatGroq(
        model="llama-3.1-8b-instant",  # Latest powerful model
        temperature=0.7,  # Increased for better creativity and response generation
        max_tokens=2048,  # Increased token limit for longer responses
        groq_api_key=api_key
    )
