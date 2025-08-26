import asyncio
import capture.chat_listener
import voice.tts_reader as tts_reader

async def main():
    await asyncio.gather(
        capture.chat_listener.main(),  # escucha y guarda en JSON
        tts_reader.main()               # lee en voz alta con filtro
    )

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n🛑 Bot detenido por el usuario.")
        tts_reader.cerrar_y_guardar()
