import random
import csv
from pathlib import Path
import pandas as pd

LOG_PATH = Path("analysis/intervention_log.csv")
EPSILON = 0.2  # 20% exploration

ACTIONS = {
    "prompt:+stacked": {"prompt_append": "stacked volumes"},
    "prompt:+monolithic": {"prompt_append": "more monolithic volume"},
    "params:steps+2": {"steps_delta": +2},
    "params:steps-2": {"steps_delta": -2},
    "params:guidance+0.5": {"guidance_delta": +0.5},
    "params:guidance-0.5": {"guidance_delta": -0.5},
}


def select_action():
    if LOG_PATH.exists():
        df = pd.read_csv(LOG_PATH)
    else:
        df = pd.DataFrame(columns=["action", "reward"])

    if df.empty or random.random() < EPSILON:
        return random.choice(list(ACTIONS.keys()))

    return df.groupby("action")["reward"].mean().idxmax()


def apply_action(prompt, steps, guidance, action):
    spec = ACTIONS[action]

    if "prompt_append" in spec:
        prompt = prompt + ", " + spec["prompt_append"]

    steps += spec.get("steps_delta", 0)
    guidance += spec.get("guidance_delta", 0.0)

    return prompt, max(6, steps), max(5.0, guidance)


def compute_reward(run_dir, top_k=3):
    df = pd.read_csv(Path(run_dir) / "rankings.csv")
    return df.head(top_k)["score"].mean()


def log_result(run_id, action, reward):
    write_header = not LOG_PATH.exists()
    with open(LOG_PATH, "a", newline="") as f:
        writer = csv.writer(f)
        if write_header:
            writer.writerow(["run_id", "action", "reward"])
        writer.writerow([run_id, action, round(reward, 4)])
