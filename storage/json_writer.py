import json
import os
from config.settings import COMMENTS_FILE, GIFTS_FILE

def save_comment(username: str, comment: str):
    data = {
        "usuario_chat": username,
        "comentario": comment
    }
    os.makedirs(os.path.dirname(COMMENTS_FILE), exist_ok=True)
    with open(COMMENTS_FILE, "a", encoding="utf-8") as f:
        f.write(json.dumps(data, ensure_ascii=False) + "\n")

def save_gift(username: str, gift_name: str, gift_id: str):
    data = {
        "usuario_gift": username,
        "regalo": gift_name,
        "id": gift_id
    }
    os.makedirs(os.path.dirname(GIFTS_FILE), exist_ok=True)
    with open(GIFTS_FILE, "a", encoding="utf-8") as f:
        f.write(json.dumps(data, ensure_ascii=False) + "\n")
