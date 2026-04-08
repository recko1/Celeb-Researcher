import os
from dotenv import load_dotenv

def get_gemini_key():
    """Loads the OpenAI API Key from a .env file or environment variables."""
    # Load .env file if it exists
    load_dotenv()
    
    # Get the key
    api_key = os.getenv("GEMINI_KEY")
    
    if not api_key:
        raise ValueError("GEMINI_KEY not found in environment variables or .env file.")
        
    return api_key