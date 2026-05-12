# Yuwen Jarvis Prototype

Early cleaned public prototype of a Jarvis-style voice assistant. This repository shows the first stage of my personal AI assistant work before the newer iOS full-stack Jarvis app.

The latest Jarvis app is presented separately in `jarvis-personal-ai-assistant-showcase` as a public demo package. The latest app core implementation remains closed-source.

## What this prototype demonstrates

- Voice-assistant style command flow
- LLM-based intent parsing concept
- Structured memory records
- SQLite-backed local memory
- Text-to-speech integration concept
- Early task-trigger detection for proactive assistant actions

## Local setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Set credentials locally through environment variables. Do not commit real keys.

```bash
export OPENAI_API_KEY="your_key_here"
export ELEVENLABS_API_KEY="your_key_here"
export GOOGLE_APPLICATION_CREDENTIALS="/absolute/path/to/google-service-account.json"
```

## Run the safe demo

```bash
python src/demo.py
```

The public demo intentionally avoids live microphone, cloud speech, OpenAI, Google Cloud, and ElevenLabs calls. It shows the cleaned architecture and local memory flow safely.

## Repository cleaning

Before publication, API keys, Google credential JSON files, personal audio files, SQLite memory databases, generated caches, macOS metadata, and large/private documents were removed.
