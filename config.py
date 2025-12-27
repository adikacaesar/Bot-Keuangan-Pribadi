import os
from dotenv import load_dotenv

# Load file .env
load_dotenv()

# Ambil variable
TELEGRAM_TOKEN = os.getenv('TELEGRAM_TOKEN')
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
SHEET_NAME = os.getenv('SHEET_NAME')

# Setup path credentials agar aman (seperti perbaikan kita sebelumnya)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CREDENTIALS_FILE = os.path.join(BASE_DIR, os.getenv('CREDENTIALS_JSON'))