# 🧠 Human–AI Co-Creative Design System
### Architectural Massing · Systems Research · Reproducible Experiments

A **system-level human–AI co-creation framework** where human judgment is captured as structured signals and used to adapt system behavior over time.

The contribution is the **system architecture and control flow** — not a single model and **not image-based learning**.

---

## 🔑 Core Idea

**Generation is expensive. Learning is cheap.**

Architectural variants are generated once.  
Learning, ranking, and intervention reuse **structured human feedback** across runs.

---

## ✅ What This Project Is

- 🤝 A **human–AI co-creative system**
- 🔁 A feedback → learning → adaptation loop
- 🧩 A **systems design** project (not UI-driven)
- 📦 Fully **reproducible** from logged artifacts

---

## ❌ What This Project Is Not

- 🚫 Not an advice system  
- 🚫 Not an end-user application  
- 🚫 Not image-based learning  
- 🚫 Not a single end-to-end model  
- 🚫 Not a deployed dashboard  

---


## 🏗️ System Levels (Explained)

### 🧱 Level 1 — Constraint-Based Generation
Diffusion generates **abstract architectural massing** under explicit constraints  
(no realism, no people, no text).  
Goal: produce *design space*, not final buildings.

---

### 🧾 Level 2 — Human Decision Logging
Humans **accept or reject** generated variants and provide a reason.  
These decisions are logged as structured data — no images are learned from.

---

### 🔄 Level 3 — Adaptive Generation
Generation parameters (prompt + inference) adapt based on accumulated feedback.  
The system explores design space without retraining models.

---

### 🔍 Level 4 — Explainability
Explicit mapping from:  
**human signal → system change → visual effect**  
This makes system behavior interpretable and auditable.

---

### 🧠 Level 5 — Preference Memory
Learned preferences are persisted across runs and reused.  
The system develops **bias**, not instructions.

---

### 📈 Level 6 — Lightweight Learning
A logistic regression **acceptance scorer** learns from structured human signals.  
No image learning.  
Purpose: test *learnability*, not generalization.

---

### 🧮 Level 7 — Automated Ranking
Generated variants are ranked using **feature vectors only**.  
Images are outputs, not inputs.

---

### 🎯 Level 8 — Intervention Policy
A bandit-style policy selects **prompt or parameter interventions**.  
Reward is computed **after ranking**, never during generation.

---

### 👥 Level 9 — Multi-User Separation
The same generated variants are evaluated by different users.  
Each user has **isolated preference memory and scoring models**.

---

### 🧪 Level 10 — Reproducible Experiments
All experiments are indexed and rerunnable via CLI.  
Any `(run, user)` pair can be reproduced deterministically.

---

## 🗂️ Project Structure

```
human-ai-co-creative-design/
│
├── analysis/
│ ├── rank_variants.py # Variant ranking using learned acceptance scorer
│ ├── intervention.py # Bandit-style intervention logic (Level 8)
│
├── generation/
│ └── generate_forms.py # Constraint-based architectural massing generation
│
├── memory/
│ ├── preferences.json # Persistent preference memory (Level 5)
│ ├── apply_preferences.py
│ └── update_preferences.py
│
├── models/
│ ├── accept_scorer_u_001.joblib
│ └── accept_scorer_u_002.joblib
│
├── logs/
│ ├── human_choices_u_001.csv # Human decisions (user 1)
│ └── human_choices_u_002.csv # Human decisions (user 2)
│
├── outputs/
│ ├── run_017/
│ └── run_018/
│
├── scripts/
│ └── run_rank.py # Reproducible CLI runner (Level 10)
│
├── experiments/
│ └── experiment_index.csv # Indexed reproducible experiments
│
├── train_accept_scorer_cv.py # User-specific acceptance model training
├── LEVEL_10_FREEZE.txt # Project freeze marker
└── README.md
```

---


## ▶️ Reproducibility
Re-run rankings for any run and any user:

```bash
python scripts/run_rank.py --run_id run_018 --user_id u_001
```
---
### All experiments are indexed in:
```
experiments/experiment_index.csv
```
## Author
**Bhavya Pandya**  
LinkedIn: https://www.linkedin.com/in/bhavya-91p/

