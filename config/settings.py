import os
from dotenv import load_dotenv
from pathlib import Path

# Cargar .env desde la raíz del proyecto
ROOT_DIR = Path(__file__).resolve().parents[1]
load_dotenv(dotenv_path=ROOT_DIR / ".env")

# Usuario del live de TikTok
USERNAME = os.getenv("TIKTOK_USERNAME")

# Rutas y parámetros
COMMENTS_FILE = str(ROOT_DIR / "data" / "chat.json")
GIFTS_FILE = str(ROOT_DIR / "data" / "gift.json")
TTS_VOICE = os.getenv("TTS_VOICE", "es-ES-AlvaroNeural")
TTS_RATE = os.getenv("TTS_RATE", "+0%")
TTS_VOLUME = float(os.getenv("TTS_VOLUME", 1.0))