from langchain_groq import ChatGroq
import os 
from dotenv import load_dotenv

class GroqLLM:
    def __init__(self, api_key=None, model=None):
        load_dotenv()
        self.api_key = api_key
        self.model = model


    def get_llm(self):
        try:
            # Use provided API key or fall back to environment variable
            groq_api_key = self.api_key or os.getenv("GROQ_API_KEY")
            
            if not groq_api_key:
                raise ValueError("GROQ API Key is required. Please provide it or set GROQ_API_KEY environment variable.")
            
            print(f"Using API Key: {groq_api_key[:10]}...")
            os.environ["GROQ_API_KEY"] = groq_api_key
            
            # Use provided model or fall back to default
            model_name = self.model or "llama-3.1-8b-instant"
            
            llm = ChatGroq(api_key=groq_api_key, model=model_name)
            return llm
        except Exception as e:
            raise ValueError(f"Error occurred with exception: {e}")