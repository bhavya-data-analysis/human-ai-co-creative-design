import pandas as pd
import numpy as np
from sklearn.model_selection import StratifiedKFold
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score
import joblib
from pathlib import Path

# -------- CONFIG --------
CSV_PATH = "logs/human_choices.csv"
MODEL_DIR = Path("models")
MODEL_PATH = MODEL_DIR / "accept_scorer.joblib"
N_SPLITS = 5
# ------------------------


def main():
    MODEL_DIR.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(CSV_PATH)

    # binary target
    df["y"] = df["decision"].map({"accept": 1, "reject": 0})

    # ---- DERIVE NUMERIC FEATURES FROM reason ----
    df["clean_massing"] = (df["reason"] == "clean_massing").astype(int)
    df["object_composition"] = (df["reason"] == "object_composition").astype(int)
    df["strong_volume_hierarchy"] = (df["reason"] == "strong_volume_hierarchy").astype(int)
    df["too_facade_like"] = (df["reason"] == "too_facade_like").astype(int)

    X = df[
        [
            "clean_massing",
            "object_composition",
            "strong_volume_hierarchy",
            "too_facade_like",
        ]
    ].values

    y = df["y"].values

    pipe = Pipeline(
        [
            ("clf", LogisticRegression())
        ]
    )

    skf = StratifiedKFold(
        n_splits=N_SPLITS,
        shuffle=True,
        random_state=42
    )

    accs = []

    for fold, (train_idx, test_idx) in enumerate(skf.split(X, y), 1):
        X_train, X_test = X[train_idx], X[test_idx]
        y_train, y_test = y[train_idx], y[test_idx]

        pipe.fit(X_train, y_train)
        y_pred = pipe.predict(X_test)

        acc = accuracy_score(y_test, y_pred)
        accs.append(acc)

        print(f"Fold {fold} accuracy: {acc:.3f}")

    print("\nMean CV accuracy:", round(np.mean(accs), 3))
    print("Std  CV accuracy:", round(np.std(accs), 3))

    # ---- TRAIN ON FULL DATA ----
    pipe.fit(X, y)
    joblib.dump(pipe, MODEL_PATH)

    print(f"\nFinal model saved to {MODEL_PATH}")

    # ---- INTERPRETABLE WEIGHTS ----
    weights = pipe.named_steps["clf"].coef_[0]
    features = [
        "clean_massing",
        "object_composition",
        "strong_volume_hierarchy",
        "too_facade_like",
    ]

    print("\nLearned weights:")
    for f, w in sorted(zip(features, weights), key=lambda x: -abs(x[1])):
        print(f"{f:30s} {w:+.3f}")


if __name__ == "__main__":
    main()
