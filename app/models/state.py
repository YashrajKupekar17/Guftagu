from typing import Literal, TypedDict
from pydantic import BaseModel, Field


class WriterOutput(BaseModel):
    """The Writer's decision for what happens next in the scene."""
    narration: str = Field(
        description=(
            "Second-person narration describing what the user sees, hears, smells, feels RIGHT NOW. "
            "Write in English. This is the storyteller's voice — cinematic, sensory, grounded. "
            "E.g. 'The dal is bubbling on the stove. Papa folds the newspaper but his eyes aren't reading. "
            "Raju hasn't looked up from his plate since you sat down.' "
            "Always include physical details — sounds, smells, body language, objects in the room."
        )
    )
    character: str = Field(
        description="Which family member speaks NOW. Must be a role: 'baba', 'maa', 'friend', 'papa', 'aai'. NEVER 'user'."
    )
    emotion: str = Field(
        description="Emotional undertone: 'tense_silence', 'forced_cheerfulness', 'veiled_comparison', 'raw_vulnerability'"
    )
    direction: str = Field(
        description=(
            "Specific instruction for the dialogue writer. What should this character SAY, "
            "what is the subtext, how do they say it. "
            "E.g. 'Maa asks if user wants more roti — but she is really trying to stop Papa from talking about marks.'"
        )
    )
    next_turn: Literal["user", "npc", "end"] = Field(
        description="After this character speaks: 'user' = guest speaks, 'npc' = another family member, 'end' = dinner over"
    )
    beat_update: int = Field(
        description="Current beat number (1, 2, or 3). Advance when the beat's key moment has occurred."
    )
    story_log_entry: str = Field(
        description="One line summarizing what happened this turn."
    )


class DialogueOutput(TypedDict):
    dialogue: str           # actual line in Hindi/Marathi/Hinglish
    character: str          # who's saying it
    character_name: str     # display name
    emotion: str            # emotion direction for actor TTS
    narration: str          # scene narration before the dialogue


class DinnerState(TypedDict):
    family_id: str
    storyline: list[dict]           # pre-decided beats — never mutated
    characters: list[dict]          # character profiles
    story_log: list[str]            # narrative entries, one per turn
    conversations: list[dict]       # [{character, dialogue, emotion}]
    current_beat: int               # 1, 2, or 3
    turn_count: int
    writer_output: dict             # WriterOutput.model_dump()
    dialogue_output: DialogueOutput
