import json
import csv
from pathlib import Path

PREF_PATH = Path("memory/preferences.json")
CHOICES_PATH = Path("logs/human_choices.csv")

LEARNING_RATE = 0.5

def load_preferences():
    with open(PREF_PATH, "r") as f:
        return json.load(f)

def save_preferences(prefs):
    with open(PREF_PATH, "w") as f:
        json.dump(prefs, f, indent=2)

def update_preferences():
    prefs = load_preferences()

    with open(CHOICES_PATH, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            reason = row["reason"]
            decision = row["decision"]

            if reason not in prefs:
                prefs[reason] = 0.0

            if decision == "accept":
                prefs[reason] += LEARNING_RATE
            elif decision == "reject":
                prefs[reason] -= LEARNING_RATE

    save_preferences(prefs)
    print("Preference memory updated.")

if __name__ == "__main__":
    update_preferences()
