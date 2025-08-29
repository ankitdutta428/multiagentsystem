from dotenv import load_dotenv
import os

STACKEXCHANGE_SITE_MAP = {
    "physics": "physics",
    "biology": "biology",
    "chemistry": "chemistry",
    
}

load_dotenv()
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
STACKEXCHANGE_KEY = os.getenv("STACKEXCHANGE_KEY")
