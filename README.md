# 🎙 Script TTS con TikTok y EdgeTTS

Este script está pensado para que cualquier persona, incluso sin experiencia en Python, pueda configurarlo y ejecutarlo siguiendo unos pasos sencillos.  
Si ya tienes experiencia, probablemente sabrás adaptar o instalar todo por tu cuenta.

---

## 📋 Requisitos previos

1. **Python 3.11.9**  
   - Descárgalo desde la [página oficial de Python](https://www.python.org/downloads/release/python-3119/)  
   - O instálalo fácilmente desde la **Microsoft Store** (recomendado para usuarios sin experiencia).

2. **ffmpeg**  
   - Descarga este archivo exactamente desde:  
     [https://www.gyan.dev/ffmpeg/builds/ffmpeg-git-full.7z](https://www.gyan.dev/ffmpeg/builds/ffmpeg-git-full.7z)  
   - Extrae el contenido en una carpeta llamada `ffmpeg` dentro del proyecto.  
     La estructura debe quedar así:  
     ```
     TTsTokBot/
     ├─ ffmpeg/
     │  ├─ bin/
     │  │  ├─ ffmpeg.exe
     │  │  ├─ ffplay.exe
     │  │  └─ ffprobe.exe
     ```

---

## ⚙️ Configuración inicial

1. **Clonar o descargar el proyecto**  
   - Si no sabes usar Git, descarga el ZIP desde GitHub y extrae la carpeta.

2. **Crear el entorno virtual e instalar dependencias**  
   - Abre el archivo **`initialize.bat`**.  
   Este script:
     1. Crea el entorno virtual usando **Python 3.11.9** (forzando esta versión para evitar incompatibilidades).
     2. Actualiza `pip` a la última versión.
     3. Instala automáticamente todas las bibliotecas de `requirements.txt`.

3. **Configurar el archivo `.env`**  
   - Abre `.env` con un editor de texto.  
   - En la primera línea verás algo como:
     ```
     TIKTOK_USERNAME=USERNAME
     ```
   - Sustituye `USERNAME` por tu usuario de TikTok **sin el símbolo @**.

---

## ▶️ Ejecución del script

1. **Ejecutar `start.bat`**  
   Este archivo:
   - Activa el entorno virtual de Python.
   - Añade temporalmente `ffmpeg/bin` al PATH.
   - Lanza el script principal (`main.py`).
   - Mantiene la ventana abierta al final para mostrar mensajes.

2. Si todo está bien configurado, el script funcionará sin pasos adicionales.

---

## 🎨 Voces adicionales

Si quieres explorar diferentes voces del paquete **EdgeTTS**, visita:  
[https://tts.travisvn.com/](https://tts.travisvn.com/)  
Encontrarás muchas opciones para personalizar la voz a tu gusto.

---

## 📝 Notas importantes

- No es necesario modificar las variables de entorno de Windows.
- El archivo `.bat` ya está preparado para que todo funcione sin tocar la configuración del sistema.
- Si `ffmpeg` no está en la carpeta correcta o no tiene el nombre adecuado, el script no podrá convertir el audio.
- Usa **exactamente Python 3.11.9** para evitar errores como el de `pyaudioop`.
