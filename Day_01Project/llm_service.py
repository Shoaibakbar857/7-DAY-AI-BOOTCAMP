import os 
import requests 
from openai import OpenAI
from dotenv import load_dotenv


load_dotenv()

def ask_ai(message):
    provider = os.getenv('LLM_PROVIDER', 'ollama').lower()

    if provider == 'openai':
        return ask_openai(message)
    
    return ask_ollama(message)



def ask_ollama(message):
    model = os.getenv('OLLAMA_MODEL', 'llama3.2:3b')
    url = os.getenv('OLLAMA_URL', 'http://localhost:11434/api/chat')

    payload = {
        "model": model,
        "messages": message,
        "stream": False
    }

    response = requests.post(url , json=payload)
    response.raise_for_status()

    data = response.json()
    return data['message']['content']


def ask_openai(message):
    model = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")
    client = OpenAI()

    response = client.responses.create(
        model= model,
        input= message
    )

    return response.output_text


