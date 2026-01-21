import os
from dotenv import load_dotenv

load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))

UPLOAD_DIR = os.path.join(BASE_DIR,"uploads")
os.makedirs(UPLOAD_DIR,exist_ok=True)

ALLOWED_EXTENSIONS = {"pdf","text","md"}
