# Starter example: not a complete solution. Adapt and extend it.
# Install required or missing Python libraries and test before use.
"""Example adapters; choose and validate your own model and backend."""
import os

def make_model(provider, model):
    if provider == 'gemini':
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(model=model,google_api_key=os.environ['GEMINI_API_KEY'],vertexai=False,temperature=0,max_retries=2)
    if provider == 'groq':
        from langchain_groq import ChatGroq
        return ChatGroq(model=model,api_key=os.environ['GROQ_API_KEY'],temperature=0,max_retries=2)
    raise ValueError('Implement and verify an adapter for your chosen provider')
