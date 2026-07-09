
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_ollama import ChatOllama

load_dotenv()

def get_groq_model():
    
    return ChatGroq(
        model="llama-3.1-8b-instant",
        temperature=0, 
        max_tokens=None,
        timeout=None,
        max_retries=2,
    )
    
def get_ollama_model():
    return ChatOllama(
        model="llama3.2:3b",
        temperature=0
    )

def get_google_model():
    
    return ChatGoogleGenerativeAI(
        model="gemini-3.5-flash",
        temperature=1.0, 
        max_tokens=None,
        timeout=None,
        max_retries=2,
    )