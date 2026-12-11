import os
from langchain_groq import ChatGroq 
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# Read model name from .env
MODEL_NAME = os.getenv(
    "GROQ_MODEL",
    "openai/gpt-oss-120b"
)

# Initialize Groq LLM
llm = ChatGroq(
    model=MODEL_NAME,
    temperature=0.2,
    max_retries=2
)