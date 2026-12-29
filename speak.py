import io
import os

import sounddevice as sd
import soundfile as sf
from dotenv import load_dotenv
from elevenlabs.client import ElevenLabs

load_dotenv(os.path.join(os.path.dirname(__file__), ".env"),
            override=True, encoding="utf-8-sig")
api_key = os.getenv("ELEVENLABS_API_KEY")
if not api_key:
    raise SystemExit("Key not found: check the .env file")
client = ElevenLabs(api_key=api_key)

def speak(text: str) -> None:
    chunks = client.text_to_speech.convert(
        text=text,
        voice_id="JBFqnCBsd6RMkjVDRZzb",  # George
        model_id="eleven_flash_v2_5",  # uses fewer credits
        output_format="mp3_44100_128",
    )
    data, sample_rate = sf.read(io.BytesIO(b"".join(chunks)))
    sd.play(data, sample_rate)
    sd.wait()


if __name__ == "__main__":
    speak("Hello Karthick. Day one is working.")