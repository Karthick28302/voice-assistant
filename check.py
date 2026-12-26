from pathlib import Path
from dotenv import dotenv_values

folder = Path(__file__).parent
print("Env files:", [p.name for p in folder.glob("*env*")])

values = dotenv_values(folder / ".env", encoding="utf-8-sig")
print("Names in .env:", list(values))
print("Key length:", len(values.get("ELEVENLABS_API_KEY") or ""))