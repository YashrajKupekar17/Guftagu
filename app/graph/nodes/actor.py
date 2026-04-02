from app.models.state import DinnerState


def actor_node(state: DinnerState) -> dict:
    """Performs the narration + dialogue. Currently prints to console."""
    d = state["dialogue_output"]

    # Narration (storyteller voice)
    if d["narration"]:
        print(f"\n  {d['narration']}")

    # Dialogue (character voice)
    print(f"\n  {d['character_name']}: \"{d['dialogue']}\"\n")

    # TODO: Sarvam TTS — narrate in English, dialogue in Indic language
    return {}
