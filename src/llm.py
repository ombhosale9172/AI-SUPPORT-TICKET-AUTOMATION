
import os
import sys

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

def create_llm():
    
    # Load values from .env into environment variables.
    load_dotenv()

    api_key = os.getenv("GOOGLE_API_KEY") 
    if not api_key:
        print(
            "ERROR: GOOGLE_API_KEY is missing.\n"
            "Copy .env.example to .env and add your Google API key."
        )
        sys.exit(1)

    # Allow beginners to change the model without editing Python code.
    model_name= "gemini-3.5-flash-lite"

    return ChatGoogleGenerativeAI(model=model_name, temperature=0)
