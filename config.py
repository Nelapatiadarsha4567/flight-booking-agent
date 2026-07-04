"""
Loads configuration (API keys) from the .env file.
"""

import os
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.environ.get("GROQ_API_KEY")
GROQ_BASE_URL = "https://api.groq.com/openai/v1"
GROQ_MODEL = "openai/gpt-oss-120b"

DUFFEL_API_KEY = os.environ.get("DUFFEL_API_KEY")
DUFFEL_BASE_URL = "https://api.duffel.com"

if not GROQ_API_KEY:
    raise ValueError("Missing GROQ_API_KEY — check your .env file")

if not DUFFEL_API_KEY:
    raise ValueError("Missing DUFFEL_API_KEY — check your .env file")