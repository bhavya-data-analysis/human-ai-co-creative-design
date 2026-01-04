import json
from pathlib import Path

PREFERENCE_TO_PROMPT = {
    "clean_massing": "clean, minimal architectural massing",
    "strong_volume_hierarchy": "clear primary and secondary volumes",
    "object_composition": "coherent object-level composition",
    "too_facade_like": "avoid facade-driven or surface-heavy forms"
}

PREFERENCES_PATH = Path("memory/preferences.json")

def apply_preferences(base_prompt: str, threshold: float = 0.4) -> str:
    if not PREFERENCES_PATH.exists():
        return base_prompt

    with open(PREFERENCES_PATH, "r") as f:
        prefs = json.load(f)

    bias_lines = []

    for key, weight in prefs.items():
        if key not in PREFERENCE_TO_PROMPT:
            continue

        if weight >= threshold:
            bias_lines.append(PREFERENCE_TO_PROMPT[key])
        elif weight <= -threshold:
            bias_lines.append(PREFERENCE_TO_PROMPT[key])

    if not bias_lines:
        return base_prompt

    bias_block = "Design preferences:\n" + ", ".join(bias_lines)
    return base_prompt + "\n\n" + bias_block
