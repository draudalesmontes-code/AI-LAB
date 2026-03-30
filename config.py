import os
from dotenv import load_dotenv


load_dotenv()

ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

if not ANTHROPIC_API_KEY:
    raise ValueError("ANTHROPIC_API_KEY not found. Check your .env file.")


OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

WORKSPACE_DIR = "./workspace"
CLAUDE_MODEL = "claude-sonnet-4-20250514"
OLLAMA_MODEL = "llama3"
OLLAMA_BASE_URL = "http://localhost:11434"
LOGS_DIR = "./logs"

