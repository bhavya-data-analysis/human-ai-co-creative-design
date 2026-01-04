import json
import joblib
import shutil
from pathlib import Path
import numpy as np
import pandas as pd

# ===== USER (Level 9) =====
USER_ID = "u_002"   # change to u_002 to prove divergence

RUN_DIR = Path("outputs/run_017")
MODEL_PATH = Path(f"models/accept_scorer_{USER_ID}.joblib")
TOP_K = 3

model = joblib.load(MODEL_PATH)

rows = []

for feat_file in RUN_DIR.glob("*_features.json"):
    with open(feat_file) as f:
        feats = json.load(f)

    X = np.array([[ 
        feats["clean_massing"],
        feats["object_composition"],
        feats["strong_volume_hierarchy"],
        feats["too_facade_like"],
    ]])

    score = model.decision_function(X)[0]
    prob = model.predict_proba(X)[0, 1]

    variant_id = feat_file.stem.replace("_features", "")
    rows.append((variant_id, score, prob))

df = pd.DataFrame(rows, columns=["variant", "score", "accept_prob"])
df = df.sort_values("score", ascending=False)

# ===== USER-SCOPED OUTPUTS =====
df.to_csv(RUN_DIR / f"rankings_{USER_ID}.csv", index=False)

top_dir = RUN_DIR / f"top_k_{USER_ID}"
bot_dir = RUN_DIR / f"bottom_k_{USER_ID}"
top_dir.mkdir(exist_ok=True)
bot_dir.mkdir(exist_ok=True)

top = df.head(TOP_K)["variant"]
bottom = df.tail(TOP_K)["variant"]

for v in top:
    shutil.copy(RUN_DIR / f"{v}.png", top_dir)

for v in bottom:
    shutil.copy(RUN_DIR / f"{v}.png", bot_dir)
