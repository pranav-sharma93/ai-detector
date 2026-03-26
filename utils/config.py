import os
from dotenv import load_dotenv

load_dotenv()

# We no longer raise a ValueError here to allow Streamlit to prompt the user dynamically
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")