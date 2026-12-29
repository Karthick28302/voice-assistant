import io

import sounddevice as sd
import soundfile as sf

from speak import client, speak

SAMPLE_RATE = 16000


def listen(seconds: int = 5) -> str:
    print("Speak now...")
    recording = sd.rec(seconds * SAMPLE_RATE, samplerate=SAMPLE_RATE, channels=1)
    sd.wait()

    audio = io.BytesIO()
    sf.write(audio, recording, SAMPLE_RATE, format="WAV")
    audio.seek(0)
    audio.name = "speech.wav"

    result = client.speech_to_text.convert(file=audio, model_id="scribe_v2")
    return result.text


if __name__ == "__main__":
    heard = listen()
    print("Heard:", heard)
    if heard:
        speak(f"You said: {heard}")