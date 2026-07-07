import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

def get_reasoning_llm():
    """
    Initializes Nemotron for complex reasoning, planning, and math verification.
    """
    return ChatOpenAI(
        model="nvidia/nemotron-3-ultra-550b-a55b:free",
        base_url="https://openrouter.ai/api/v1",
        api_key=os.getenv("OPENROUTER_API_KEY"),
        temperature=0.7,
        max_retries=3,
        timeout=300,       # 300 seconds is plenty when streaming is enabled
        streaming=True     # 👈 CRITICAL: Prevents OpenRouter 504s on slow reasoning models
    )

def get_writer_llm():
    """
    Initializes Owl Alpha for fast, long-form content generation (extender/writing).
    """
    return ChatOpenAI(
        model="nvidia/nemotron-nano-9b-v2:free", 
        base_url="https://openrouter.ai/api/v1",
        api_key=os.getenv("OPENROUTER_API_KEY"),
        temperature=0.7,
        max_retries=3,
        timeout=120,
        streaming=True     # 👈 Keeps connection alive while writing 4500 words
    )
# OR if using Groq:
"""
def get_llm():
    return ChatOpenAI(
        model="qwen-2.5-32b",  # Groq's model name
        base_url="https://api.groq.com/openai/v1",
        api_key=os.getenv("GROQ_API_KEY"),  # Different env var
        temperature=0.7,
        max_retries=3,
    )
"""