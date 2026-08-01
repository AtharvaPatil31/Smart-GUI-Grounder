from dotenv import load_dotenv
import os

load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Allow MODEL_NAME override from .ENV (default to gemini-flash-lite-latest for high free-tier rate limits)
DEFAULT_MODEL = "gemini-flash-lite-latest" if GEMINI_API_KEY else "qwen/qwen3-vl-32b-instruct"
MODEL_NAME = os.getenv("MODEL_NAME", DEFAULT_MODEL)

if not GEMINI_API_KEY and not OPENROUTER_API_KEY:
    raise ValueError("Neither GEMINI_API_KEY nor OPENROUTER_API_KEY was found in .env")