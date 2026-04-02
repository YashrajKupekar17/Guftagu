from langchain_openai import ChatOpenAI

from app.config import settings
from app.families.loader import get_family
from app.graph.prompts import DIALOGUE_WRITER_SYSTEM_PROMPT
from app.models.state import DinnerState, DialogueOutput


def _find_character(state: DinnerState, role: str) -> dict:
    for c in state["characters"]:
        if c["role"] == role:
            return c
    return state["characters"][0]


def dialogue_writer_node(state: DinnerState) -> dict:
    writer_out = state["writer_output"]
    character = _find_character(state, writer_out["character"])
    family = get_family(state["family_id"])

    recent = state["conversations"][-4:] if state["conversations"] else []
    recent_lines = []
    for m in recent:
        name = m["character"]
        if name == "user":
            name = "Guest"
        recent_lines.append(f"{name}: {m['dialogue']}")
    recent_conversation = "\n".join(recent_lines) or "(silence — this is the first line spoken)"

    prompt = DIALOGUE_WRITER_SYSTEM_PROMPT.format(
        character_name=character["name"],
        character_role=character["role"],
        character_voice_notes=character["voice_notes"],
        language=family.language,
        location=family.location,
        emotion=writer_out["emotion"],
        direction=writer_out["direction"],
        recent_conversation=recent_conversation,
    )

    llm = ChatOpenAI(
        model="gpt-4o",
        temperature=0.9,
        api_key=settings.openai_api_key,
    )

    response = llm.invoke([{"role": "system", "content": prompt}])

    dialogue_text = response.content.strip().strip('"').strip("'")
    for prefix in [f"{character['name']}:", f"{character['role']}:"]:
        if dialogue_text.startswith(prefix):
            dialogue_text = dialogue_text[len(prefix):].strip()

    dialogue_output: DialogueOutput = {
        "dialogue": dialogue_text,
        "character": writer_out["character"],
        "character_name": character["name"],
        "emotion": writer_out["emotion"],
        "narration": writer_out["narration"],
    }

    new_conversations = list(state["conversations"])
    new_conversations.append({
        "character": writer_out["character"],
        "dialogue": dialogue_text,
        "emotion": writer_out["emotion"],
    })

    return {
        "dialogue_output": dialogue_output,
        "conversations": new_conversations,
    }
