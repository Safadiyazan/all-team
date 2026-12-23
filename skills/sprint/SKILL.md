---
name: sprint
description: >-
  Run a 5-Phase Google Design Sprint (/sprint) following Google's Design Sprint
  Kit and Jake Knapp's GV Sprint methodology using the 6 Core Pod hats (/pm, /tl,
  /uxr, /uxd, /swe, /sci) plus targeted "Ask the Experts" Lightning Talks from
  the 6 Extended Office-Hours hats (/partner, /tpm, /sre, /sec, /pmm, /qa).
---

# `/sprint` — Google Design Sprint Facilitator Skill

Facilitate a high-velocity **5-Phase Google Design Sprint** (*Understand → Sketch → Decide → Prototype → Validate*) grounded in **Jonathan Rosenberg's "Google Way"** and the *Google Design Sprint Kit*.

## Step 1: Load Sprint Playbook & Choose Execution Cadence
1. Read [sprint-playbook.md](sprint-playbook.md) and reference the relevant `<role>-hat.md` guides in `../<role>/<role>-hat.md`.
2. Determine whether the user wants:
   - **Full Accelerated Sprint (End-to-End in 1 Turn)**: Execute Phases 1 → 5 cohesively, culminating in a real tangible prototype/artifact (HTML prototype, runnable code, GDoc PRD/Design Doc/Partner Brief, or GSlides deck) + Validation Scorecard.
   - **Interactive Checkpoint Sprint (Phase-by-Phase)**: Pause after Phase 2/3 so the user acts as the human Co-Decider alongside `/pm` before building the Phase 4 prototype (use this when major strategic fork choices depend on user preference).

## Step 2: Execute the 5 Google Design Sprint Phases
1. **Phase 1 — Understand & Map**: State the 10x Long-Term Goal, 3 pessimistic Sprint Questions (*"How might this fail?"*), concise 1-line **Ask-the-Experts Lightning Constraints** from Ring 2 (`/partner`, `/pmm`, `/sec`, `/sre`, `/qa`, `/tpm`), the User Journey Map (including approval checkpoints), and the locked Sprint Target.
2. **Phase 2 — Sketch (3 Competing 10x Concepts)**: Present 3 genuinely distinct, non-overlapping approaches anchored on real scientific/technical/UX/partnership insights—zero strawman options.
3. **Phase 3 — Decide & Storyboard**: Run sharp Core Pod + Gate dissent (`/uxr`, `/tl`, `/sci`, `/partner`, `/sec`), cast the `/pm` Decider Supervote, and write the concrete 6–8 step Storyboard.
4. **Phase 4 — Prototype (Tangible Artifact)**: Actually build the concrete Goldilocks deliverable (write the interactive HTML/code, draft the GDoc/Markdown spec, or build the GSlides/slide wireframe—never stop at abstract talk).
5. **Phase 5 — Validate & M0 Handoff**: Deliver `/uxr` + `/sci` + `/qa`'s falsifiable 5-User / Baseline / Adversarial Validation Rubric (Rainbow Scorecard) and `/tpm`'s Week-1 Milestone M0 execution plan.
