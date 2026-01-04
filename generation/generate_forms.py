# ---- SAFE PROJECT ROOT FIX (DO NOT TOUCH) ----
import sys
from pathlib import Path
PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))
# ---------------------------------------------

import csv
import json
import os
import random
import torch
from diffusers import StableDiffusionPipeline

from memory.apply_preferences import apply_preferences
from analysis.intervention import select_action, apply_action
    
# ---------------- CONFIG ----------------
RUN_ID = "run_018"
NUM_VARIANTS = 8
OUTPUT_DIR = Path(f"outputs/{RUN_ID}")
CONSTRAINT_PATH = "configs/design_constraints.json"
HUMAN_LOG_PATH = "logs/human_choices.csv"

MODEL_ID = "runwayml/stable-diffusion-v1-5"
DEVICE = "mps"
# ---------------------------------------


def load_constraints(path):
    with open(path, "r") as f:
        return json.load(f)


def load_human_feedback(path):
    positive, negative = set(), set()
    if not os.path.exists(path):
        return positive, negative

    with open(path, "r") as f:
        reader = csv.DictReader(f)
        for r in reader:
            if r["decision"] == "accept":
                positive.add(r["reason"])
            elif r["decision"] == "reject":
                negative.add(r["reason"])
    return positive, negative


def build_base_prompt(constraints):
    return (
        "abstract architectural massing model, "
        "conceptual building volume study, "
        f"{constraints['height']} building, "
        f"{constraints['footprint']} footprint, "
        f"{constraints['symmetry']} symmetry, "
        f"{constraints['density']} density, "
        f"{constraints['style']} architectural style, "
        "monochrome, minimal, early design phase"
    )


# ---- VARIANT DIVERSITY + FEATURE MAP ----
DIVERSITY_OPTIONS = [
    ("slightly fragmented massing", {
        "clean_massing": 0,
        "object_composition": 0,
        "strong_volume_hierarchy": 0,
    }),
    ("more monolithic volume", {
        "clean_massing": 1,
        "object_composition": 0,
        "strong_volume_hierarchy": 0,
    }),
    ("stacked volumes", {
        "clean_massing": 1,
        "object_composition": 0,
        "strong_volume_hierarchy": 1,
    }),
    ("offset secondary block", {
        "clean_massing": 0,
        "object_composition": 1,
        "strong_volume_hierarchy": 0,
    }),
]
# ----------------------------------------


def adapt_params(pos, neg):
    steps = 10
    guidance = 6.0

    if "strong_volume_hierarchy" in pos:
        steps += 4
        guidance += 0.5

    if "object_composition" in pos:
        steps -= 2
        guidance -= 0.3

    if "too_facade_like" in neg:
        guidance -= 0.5

    return max(10, steps), max(5.5, guidance)


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    constraints = load_constraints(CONSTRAINT_PATH)
    pos, neg = load_human_feedback(HUMAN_LOG_PATH)

    with open(OUTPUT_DIR / "constraints.json", "w") as f:
        json.dump(constraints, f, indent=2)

    base_prompt = build_base_prompt(constraints)
    base_prompt = apply_preferences(base_prompt)

    steps, guidance = adapt_params(pos, neg)

    # -------- LEVEL 8 DECISION --------
    action = select_action()
    base_prompt, steps, guidance = apply_action(
        base_prompt, steps, guidance, action
    )
    print(f"Intervention applied: {action}")
    # ---------------------------------

    pipe = StableDiffusionPipeline.from_pretrained(
        MODEL_ID,
        torch_dtype=torch.float16
    ).to(DEVICE)

    pipe.safety_checker = None
    pipe.enable_attention_slicing()

    for i in range(NUM_VARIANTS):
        seed = 10000 + i * 137

        diversity_text, feature_flags = random.choice(DIVERSITY_OPTIONS)
        prompt = base_prompt + ", " + diversity_text

        image = pipe(
            prompt,
            num_inference_steps=steps,
            guidance_scale=guidance,
            height=512,
            width=512,
            generator=torch.Generator(device=DEVICE).manual_seed(seed)
        ).images[0]

        variant_id = f"variant_{i+1:02d}"
        image.save(OUTPUT_DIR / f"{variant_id}.png")

        features = {
            **feature_flags,
            "too_facade_like": int("too_facade_like" in neg),
        }

        with open(OUTPUT_DIR / f"{variant_id}_features.json", "w") as f:
            json.dump(features, f, indent=2)


if __name__ == "__main__":
    main()
