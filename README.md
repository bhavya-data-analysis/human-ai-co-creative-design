# Human-AI Co-Creative Design System
### Architectural massing - systems research - reproducible experiments.

![Status](https://img.shields.io/badge/Status-Level%2010%20Complete-brightgreen?style=flat)
![Stack](https://img.shields.io/badge/Stack-Python%20%7C%20Scikit--learn%20%7C%20Diffusion-3776AB?style=flat&logo=python&logoColor=white)
![Approach](https://img.shields.io/badge/Approach-Human--in--the--Loop-orange?style=flat)

---

## What This Is

A system-level human-AI co-creation framework where human judgment is captured as structured signals and used to adapt system behavior over time.

The contribution is the **system architecture and control flow** - not a single model, not image-based learning, not a UI.

Generation is expensive. Learning is cheap. Architectural variants are generated once. Ranking, learning, and intervention reuse **structured human feedback** across runs.

---

## System Levels

### Level 1 - Constraint-Based Generation
Diffusion generates abstract architectural massing under explicit constraints - no realism, no people, no text. The goal is producing design space, not final buildings.

### Level 2 - Human Decision Logging
Humans accept or reject generated variants and provide a reason. Decisions are logged as structured data. No images are learned from.

### Level 3 - Adaptive Generation
Generation parameters (prompt + inference) adapt based on accumulated feedback. The system explores design space without retraining any models.

### Level 4 - Explainability
Explicit mapping from human signal to system change to visual effect. System behavior is interpretable and auditable at every step.

### Level 5 - Preference Memory
Learned preferences persist across runs and are reused. The system develops **bias**, not instructions.

### Level 6 - Lightweight Learning
A logistic regression acceptance scorer learns from structured human signals - no image learning. Purpose: test learnability, not generalization.

### Level 7 - Automated Ranking
Generated variants are ranked using feature vectors only. Images are outputs, not inputs.

### Level 8 - Intervention Policy
A bandit-style policy selects prompt or parameter interventions. Reward is computed after ranking, never during generation.

### Level 9 - Multi-User Separation
The same generated variants are evaluated independently by different users. Each user has isolated preference memory and scoring models.

### Level 10 - Reproducible Experiments
All experiments are indexed and rerunnable via CLI. Any `(run, user)` pair can be reproduced deterministically.

---

## Reproducibility

Re-run rankings for any run and any user:

```bash
python scripts/run_rank.py --run_id run_018 --user_id u_001
```

All experiments indexed in `experiments/experiment_index.csv`.

---

## Repo Structure

```
human-ai-co-creative-design/
├── analysis/
│   ├── rank_variants.py          # Variant ranking using learned acceptance scorer
│   └── intervention.py           # Bandit-style intervention logic (Level 8)
├── generation/
│   └── generate_forms.py         # Constraint-based architectural massing generation
├── memory/
│   ├── preferences.json          # Persistent preference memory (Level 5)
│   ├── apply_preferences.py
│   └── update_preferences.py
├── models/
│   ├── accept_scorer_u_001.joblib
│   └── accept_scorer_u_002.joblib
├── logs/
│   ├── human_choices_u_001.csv   # Human decisions (user 1)
│   └── human_choices_u_002.csv   # Human decisions (user 2)
├── outputs/
│   ├── run_017/
│   └── run_018/
├── scripts/
│   └── run_rank.py               # Reproducible CLI runner (Level 10)
├── experiments/
│   └── experiment_index.csv      # Indexed reproducible experiments
├── train_accept_scorer_cv.py     # User-specific acceptance model training
└── LEVEL_10_FREEZE.txt           # Project freeze marker
```

---

**Bhavya Pandya** · [LinkedIn](https://www.linkedin.com/in/bhavya-91p/) · M.S. Data Analytics, LIU Brooklyn
