Human–AI Co-Creative Design System

This project presents a human-in-the-loop generative design system where human judgment is treated as structured data rather than discarded feedback.

Instead of optimizing for visual realism or accuracy, the system focuses on decision-aware generation and explainable adaptation.

What the system does
The system generates architectural massing variants using a diffusion model under explicit design constraints such as form, density, and symmetry. A human reviews the generated variants and records accept or reject decisions along with reasons. These decisions are then used to adapt future generations by modifying prompts and inference behavior. All changes are traceable and explainable.

Why this matters
Most generative AI systems produce outputs but do not learn why humans prefer one result over another. Human judgment is usually implicit and lost. This system captures human intent, converts it into structured signals, and feeds it back into the generative process. The focus is on the design process, not aesthetics.

System loop
Design constraints are provided as input.
The generative model produces multiple design variants.
A human evaluates the variants and records decisions with reasons.
The system adapts prompts and inference parameters.
Design evolution becomes explainable and traceable.

Levels achieved
Level 1: Constraint-based generation where design rules are enforced at generation time.
Level 2: Human decision logging where accept and reject choices are stored as structured data.
Level 3 / 3.5: Adaptive generation where rejected traits are penalized and accepted traits are reinforced.
Level 4: Explainability where human decisions are explicitly linked to system changes and visual outcomes.

What this is not
This is not an image gallery.
This is not a style-transfer or art demo.
This is not a classifier or accuracy-based benchmark.

What’s next
The next step is a preference memory layer that allows the system to retain learned human preferences across runs. This can later extend to lightweight learning and multi-user generalization.

Key takeaway
The contribution of this project is not better images. The contribution is making human judgment an explicit, learnable part of the generative loop.
