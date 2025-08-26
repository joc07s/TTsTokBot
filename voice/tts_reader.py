import asyncio
import json
import os
import tempfile
from io import BytesIO
import re
from dotenv import load_dotenv
from pathlib import Path
from unidecode import unidecode
import shutil
from datetime import datetime

import edge_tts
from pydub import AudioSegment
import pygame

from config.settings import (
    TTS_VOICE as VOICE,
    TTS_RATE as RATE,
    TTS_VOLUME,
    COMMENTS_FILE as CHAT_FILE,
    GIFTS_FILE as GIFT_FILE
)

pygame.mixer.init()

from pathlib import Path
import shutil
from datetime import datetime

def cerrar_y_guardar():
    try:
        opcion = input("¿Quieres guardar los JSON en logs antes de limpiar? (s/n): ").strip().lower()
        guardar = opcion == "s"

        logs_dir = Path("logs")
        if guardar:
            logs_dir.mkdir(exist_ok=True)

        fecha_hora = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

        archivos = [
            (Path(CHAT_FILE), f"Chat_{fecha_hora}.json"),
            (Path(GIFT_FILE), f"Gift_{fecha_hora}.json")
        ]

        for origen, nombre_log in archivos:
            origen = Path(origen)
            if guardar and origen.exists():
                destino = logs_dir / nombre_log
                shutil.copy(origen, destino)
                print(f"✅ Guardado en {destino}")
            if origen.exists():
                origen.write_text("", encoding="utf-8")

        print("🧹 Archivos en data/ limpiados.")

    except Exception as e:
        print(f"⚠️ Error en cierre: {e}")

# FILTRO ANTI-TROLL
def es_texto_valido(texto: str) -> bool:
    if not texto:
        return False
    if len(texto) > 150:
        return False
    sin_espacios = texto.replace(" ", "")
    caracteres_raros = re.findall(r"[^a-zA-ZáéíóúÁÉÍÓÚñÑ0-9.,!?¿¡ ]", texto)
    if len(caracteres_raros) / max(1, len(sin_espacios)) > 0.3:
        return False
    emojis = re.findall(r"[\U0001F600-\U0001F64F\U0001F300-\U0001F5FF"
                        r"\U0001F680-\U0001F6FF\U0001F1E0-\U0001F1FF]", texto)
    if len(emojis) > 5:
        return False
    if re.search(r"[a-zA-Z]{20,}", texto):
        return False
    return True

# LIMPIAR EMOJIS DE NOMBRE 
EMOJI_PATTERN = re.compile(
    "["
    "\U0001F600-\U0001F64F"  # emoticonos
    "\U0001F300-\U0001F5FF"  # símbolos y pictogramas
    "\U0001F680-\U0001F6FF"  # transporte y mapas
    "\U0001F1E0-\U0001F1FF"  # banderas
    "\U00002700-\U000027BF"  # otros símbolos
    "\U0001F900-\U0001F9FF"  # símbolos suplementarios
    "\U00002600-\U000026FF"  # símbolos misceláneos
    "]+",
    flags=re.UNICODE
)

def limpiar_nombre_usuario(nombre: str) -> str:
    nombre = unidecode(nombre)
    nombre = EMOJI_PATTERN.sub('', nombre)
    return nombre.strip()

async def speak(texto: str):
    texto = texto.strip()
    if not texto:
        return
    try:
        communicate = edge_tts.Communicate(texto, voice=VOICE, rate=RATE)
        audio_bytes = b""
        async for chunk in communicate.stream():
            if chunk["type"] == "audio":
                audio_bytes += chunk["data"]
        audio_stream = BytesIO(audio_bytes)
        audio = AudioSegment.from_file(audio_stream, format="mp3")
        audio = audio.set_frame_rate(44100).set_sample_width(2).set_channels(2)
        with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp_wav:
            audio.export(tmp_wav.name, format="wav")
            tmp_path = tmp_wav.name
    except Exception as e:
        print(f"⚠️ Error generando el audio: {e}")
        return
    try:
        pygame.mixer.music.load(tmp_path)
        pygame.mixer.music.play()
        while pygame.mixer.music.get_busy():
            await asyncio.sleep(0.1)
    except Exception as e:
        print(f"⚠️ Error al reproducir audio: {e}")
    try:
        os.remove(tmp_path)
    except Exception:
        pass

def leer_chat():
    mensajes = []
    try:
        with open(CHAT_FILE, "r", encoding="utf-8") as f:
            for linea in f:
                linea = linea.strip()
                if not linea:
                    continue
                try:
                    mensajes.append(json.loads(linea))
                except json.JSONDecodeError:
                    pass
        return mensajes
    except Exception:
        return []

def leer_gifts():
    regalos = []
    try:
        with open(GIFT_FILE, "r", encoding="utf-8") as f:
            for linea in f:
                linea = linea.strip()
                if not linea:
                    continue
                try:
                    regalos.append(json.loads(linea))
                except json.JSONDecodeError:
                    pass
        return regalos
    except Exception:
        return []

async def main():
    print(f"🔊 Lector de voz (Edge TTS) vigilando: {CHAT_FILE} y {GIFT_FILE}")
    mensajes_previos = set()
    try:
        while True:
            # --- Comentarios ---
            mensajes = leer_chat()
            for msg in mensajes:
                texto = msg.get("texto", "") or msg.get("comentario", "")
                usuario = limpiar_nombre_usuario(msg.get("usuario", "Desconocido"))
                clave = ("chat", usuario, texto)
                if clave not in mensajes_previos:
                    if es_texto_valido(texto):
                        print(f"🗣️ {usuario} dice: {texto}")
                        await speak(f"{usuario} dice: {texto}")
                    else:
                        print(f"⛔ Mensaje filtrado de {usuario}: {texto}")
                    mensajes_previos.add(clave)

            # --- Regalos ---
            regalos = leer_gifts()
            for gift in regalos:
                usuario = limpiar_nombre_usuario(msg.get("usuario", "Desconocido"))
                regalo = gift.get("regalo", "regalo misterioso")
                monedas = gift.get("monedas", 0)
                clave = ("gift", usuario, regalo, monedas)
                if clave not in mensajes_previos:
                    texto_gift = f"{usuario} ha enviado {regalo}. Muchas gracias por tu apoyo!!!."
                    print(f"🎁 {texto_gift}")
                    await speak(texto_gift)
                    mensajes_previos.add(clave)

            await asyncio.sleep(1)
    except KeyboardInterrupt:
        print("\n🛑 Lector detenido por el usuario.")

if __name__ == "__main__":
    asyncio.run(main())
