from langchain_openai import ChatOpenAI
from langgraph.types import interrupt

from app.config import settings
from app.families.loader import get_family
from app.graph.prompts import WRITER_SYSTEM_PROMPT
from app.models.state import DinnerState, WriterOutput


def _get_current_beat(state: DinnerState) -> dict:
    for beat in state["storyline"]:
        if beat["number"] == state["current_beat"]:
            return beat
    return state["storyline"][-1]


def _build_writer_prompt(state: DinnerState) -> str:
    family = get_family(state["family_id"])
    beat = _get_current_beat(state)

    characters_block = "\n".join(
        f"- {c['name']} ({c['role']}): {c['personality']}"
        for c in state["characters"]
    )

    beats_block = "\n\n".join(
        f"### Beat {b['number']} — {b['name']} (turns {b['turn_range'][0]}-{b['turn_range'][1]})\n"
        f"{b['narrative']}"
        for b in state["storyline"]
    )

    story_log_block = "\n".join(state["story_log"][-6:]) if state["story_log"] else "(dinner just started)"

    recent = state["conversations"][-6:] if state["conversations"] else []
    recent_conversation = "\n".join(
        f"[{m['character'].upper()}]: {m['dialogue']}" for m in recent
    ) or "(no conversation yet — this is the very first moment)"

    return WRITER_SYSTEM_PROMPT.format(
        family_name=family.name,
        location=family.location,
        language=family.language,
        setting=family.setting,
        characters_block=characters_block,
        beats_block=beats_block,
        current_beat_number=beat["number"],
        current_beat_name=beat["name"],
        current_beat_narrative=beat["narrative"],
        turn_count=state["turn_count"],
        story_log_block=story_log_block,
        recent_conversation=recent_conversation,
    )


def writer_node(state: DinnerState) -> dict:
    llm = ChatOpenAI(
        model="gpt-4o",
        temperature=0.7,
        api_key=settings.openai_api_key,
    ).with_structured_output(WriterOutput)

    prompt = _build_writer_prompt(state)
    result: WriterOutput = llm.invoke([{"role": "system", "content": prompt}])

    if result.character == "user":
        result.character = "maa"
        result.next_turn = "user"

    result_dict = result.model_dump()

    new_story_log = list(state["story_log"])
    new_story_log.append(result.story_log_entry)

    return {
        "writer_output": result_dict,
        "story_log": new_story_log,
        "current_beat": result.beat_update,
        "turn_count": state["turn_count"] + 1,
    }


def wait_for_user_node(state: DinnerState) -> dict:
    user_input = interrupt("your_turn")

    new_conversations = list(state["conversations"])
    new_conversations.append({
        "character": "user",
        "dialogue": user_input,
        "emotion": "",
    })

    return {"conversations": new_conversations}
