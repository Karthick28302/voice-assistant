<div align="center">

# 🎙️ Voice Assistant

**Talk to it. It listens, thinks and answers out loud.**
 
![Python](https://img.shields.io/badge/Python-3.14-3776AB?logo=python&logoColor=white)
![ElevenLabs](https://img.shields.io/badge/ElevenLabs-STT%20%26%20TTS-000000)
![Groq](https://img.shields.io/badge/Groq-gpt--oss--20b-F55036)
![scikit-learn](https://img.shields.io/badge/scikit--learn-TF--IDF-F7931E?logo=scikitlearn&logoColor=white)
![Platform](https://img.shields.io/badge/Tested%20on-Windows-0078D6)
 
[Features](#-features) • [How it works](#-how-it-works) • [Quick start](#-quick-start) • [Troubleshooting](#-troubleshooting) • [Roadmap](#-roadmap)
 
</div>
 
## ✨ Features
 
- 🎤 Speech to text from your microphone
- 🧠 LLM replies that remember recent messages
- 📚 Answers using your own `notes.txt` (keyword-based retrieval)
- 🔊 Spoken replies
 
## ⚙️ How it works
 
```mermaid
flowchart LR
    A[🎤 Mic] --> B[ElevenLabs<br/>speech to text]
    B --> C[TF-IDF<br/>notes search]
    C --> D[Groq LLM]
    D --> E[ElevenLabs<br/>text to speech]
    E --> F[🔊 Speaker]
```
 
## 🚀 Quick start
 
```powershell
git clone https://github.com/Karthick28302/voice-assistant.git
cd voice-assistant
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```
 
Create a `.env` file:
 
```env
ELEVENLABS_API_KEY=sk_your_key_here
GROQ_API_KEY=gsk_your_key_here
```
 
Run it:
 
```powershell
python main.py
```
 
Press <kbd>Enter</kbd> and speak for 5 seconds. Type <kbd>q</kbd> to quit.
 
## 💬 Example
 
```text
You: Do you know about Rust language?
Assistant: Yes, Rust is a systems programming language focused on safety and speed.
```
 
## 📁 Project structure
 
| File | Purpose |
|---|---|
| `main.py` | Conversation loop |
| `listen.py` | Records audio and transcribes it |
| `brain.py` | Gets the LLM reply |
| `retrieve.py` | Finds relevant notes |
| `speak.py` | Speaks the reply |
| `notes.txt` | Your facts, one per line |
 
## 🛠 Troubleshooting
 
<details>
<summary><b>401: no key received</b></summary>
 
Check that the file is named exactly `.env` and is saved in the project folder.
</details>
 
<details>
<summary><b>API key ID used as API key</b></summary>
 
Use the secret key that starts with `sk_`, not the key ID.
</details>
 
<details>
<summary><b>Wrong words are transcribed</b></summary>
 
Check your selected microphone and speak closer to it.
</details>
 
## 🔒 Privacy
 
Your audio goes to ElevenLabs. Your transcribed text and matching notes go to Groq. Don't use personal or confidential data.
 
## 🗺 Roadmap
 
- [x] Voice conversation loop
- [x] Notes retrieval
- [ ] Stop recording on silence
- [ ] Embedding-based retrieval
 
## 👤 Author
 
**Karthick** • [GitHub](https://github.com/Karthick28302)
 