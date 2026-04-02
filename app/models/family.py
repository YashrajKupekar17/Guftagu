from pydantic import BaseModel


class Character(BaseModel):
    name: str
    role: str               # "baba", "maa", "friend", "aai", "papa"
    personality: str         # detailed personality description
    voice_notes: str         # language style guide for dialogue writer
    sarvam_speaker: str = "" # Sarvam TTS speaker ID (filled later)
    sarvam_language: str = "hi-IN"


class Beat(BaseModel):
    number: int             # 1, 2, 3
    name: str               # "The Arrival"
    turn_range: tuple[int, int]  # (1, 4)
    narrative: str           # full beat description


class FamilyConfig(BaseModel):
    id: str
    name: str
    location: str
    language: str            # "Hindi", "Hinglish", "Marathi-Hindi"
    setting: str             # background/atmosphere description
    characters: list[Character]
    beats: list[Beat]
