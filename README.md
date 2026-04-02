# Guftagu

An AI-powered interactive Indian family dinner experience. You pick a family, sit at their dinner table as a guest, and the story unfolds around you — with voice, in Hindi and Marathi.

## What is this?

You're a college student. Your friend has invited you home for dinner. You don't know it yet, but you're walking into a family that's sitting on a secret — bad exam results, a hidden dream, a letter nobody's talked about.

The dinner plays out like a short film. A narrator sets the scene. Family members talk — to you, to each other. Sometimes you get to speak. What you say shapes how the story goes.

There are three families to choose from:

### 1. Rastogi Family — Lucknow (Hindi)
Your friend Raju's exam results came today. They're bad. Nobody has said it out loud. The dal is on the stove. You walk into the silence.

### 2. Qureshi Family — Delhi (Hinglish)
Your friend Farhan wants to be a photographer. His father has decided he'll be an engineer. Farhan just got an email from a magazine that wants to publish his work. He told you. He hasn't told his father. You're carrying this secret into their house.

### 3. Deshmukh Family — Pune (Marathi-Hindi)
Your friend Pratik got shortlisted for an MBA abroad. His father is a self-made businessman who thinks MBAs are a waste. Pratik hid the letter. He told you. You ring the doorbell and the house smells of puran poli.

## How it works

Each dinner has 3 beats (like acts in a short film) and runs for about 13 turns.

Under the hood, there are three AI agents working together as a LangGraph workflow:

1. **Writer** — The director. Decides what happens next in the story. Writes the narration (what you see, hear, smell). Picks which character speaks. Decides when you get to talk.

2. **Dialogue Writer** — The scriptwriter. Takes the Writer's direction and writes the actual dialogue in the character's voice and language. Maa says "beta" and pushes food. Papa speaks in proverbs that are really pressure. Baba asks blunt questions in Marathi.

3. **Actor** — Performs the dialogue. Converts text to speech using Sarvam AI so you actually hear the characters speak in Hindi/Marathi.

When it's your turn, you speak (in Hindi/Marathi/English) and the system transcribes it and feeds it back into the story.

```
Writer → Dialogue Writer → Actor → Router
                                      ├── your turn → you speak → back to Writer
                                      ├── another character speaks → back to Writer  
                                      └── dinner is over → end
```

## Tech stack

- **Python + FastAPI** — backend
- **LangGraph** — orchestrates the Writer → Dialogue Writer → Actor pipeline
- **OpenAI GPT-4o** — powers the Writer and Dialogue Writer
- **Sarvam AI** — speech-to-text and text-to-speech in Indian languages
- **MongoDB** — stores conversations and session state
- **Streamlit** — simple frontend

## Setup

```bash
cp .env.example .env
# Add your API keys to .env

pip install -e .
```

## Quick test

```bash
python test_run.py
```

This runs the Rastogi family dinner in your terminal. The narrator describes the scene, characters speak, and you type your responses when it's your turn.

## Status

- [x] Family configs (all 3 families with characters and storylines)
- [x] LangGraph workflow (Writer → Dialogue Writer → Actor → Router)
- [x] Narrator layer (scene-setting before each dialogue)
- [x] Terminal test runner
- [ ] Sarvam AI voice integration (TTS + STT)
- [ ] MongoDB persistence
- [ ] FastAPI endpoints
- [ ] Streamlit frontend
