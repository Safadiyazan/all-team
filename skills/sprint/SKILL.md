---
name: sprint
description: >-
  Run a 5-Phase Google Design Sprint (/sprint) following Google's Design Sprint
  Kit and Jake Knapp's GV Sprint methodology using the 6 Core Pod hats (/pm, /tl,
  /uxr, /uxd, /swe, /sci) plus targeted "Ask the Experts" Lightning Talks from
  the 6 Extended Office-Hours hats (/partner, /tpm, /sre, /sec, /pmm, /qa),
  validating and self-improving the Phase-4 prototype via parallel Evaluator
  Subagents (0 vs. 1 scoring).
---

# `/sprint` — Google Design Sprint Facilitator Skill

Facilitate a high-velocity **5-Phase Google Design Sprint** (*Understand → Sketch → Decide → Prototype → Validate & Self-Improve*) grounded in **Jonathan Rosenberg's "Principal-Level Standard"** and the *Google Design Sprint Kit*.

## Step 1: Load Sprint Playbook & Choose Cadence
1. Read [sprint-playbook.md](sprint-playbook.md) and reference relevant `<role>-hat.md` playbooks in `../<role>/<role>-hat.md`.
2. Choose **Full Accelerated Sprint** (Phases 1 → 5 end-to-end) or **Interactive Checkpoint Sprint** (pausing after Phase 3 for user Co-Decider vote when strategic fork preferences are ambiguous).

## Step 2: Execute Phases 1 → 4 (Map, Sketch, Decide, Build `v1` Prototype)
1. **Phase 1 — Understand & Map**: 10x Long-Term Goal, 3 pessimistic Sprint Questions, 1-line **Ask-the-Experts Constraints** (`/partner`, `/pmm`, `/sec`, `/sre`, `/qa`, `/tpm`), User Journey Map (with approval gates), and locked Sprint Target.
2. **Phase 2 — Sketch**: 3 genuinely competing 10x concepts—zero strawmen.
3. **Phase 3 — Decide & Storyboard**: Sharp Core/Gate dissent, `/pm` Decider Supervote, and 6–8 frame Storyboard.
4. **Phase 4 — Prototype (`v1`)**: Build the actual tangible Goldilocks deliverable (interactive HTML/code, GDoc/Markdown spec, or GSlides/slide wireframe).

## Step 3: Phase 5 — Parallel Subagent Binary (`0/1`) Grading & Surgical Self-Improvement
1. **Parallel Validation Subagents**: Call `invoke_subagent` once (`Subagents: [...]` array; `Model: "inherit"`, `Workspace: "inherit"`) across the primary validation hats for the prototype (typically `/uxr`, `/uxd`, `/sci`, `/tl`, plus `/partner` & `/sec` when external data/approvals apply). Each subagent grades the Phase 4 prototype (`0` vs. `1`) against its `../<role>/<role>-hat.md` Sections 6 & 7 (`GQ1`–`GQ5`).
2. **Surgical Delta Upgrade (Max 1–2 Passes)**: Patch **only** the `0`-scored prototype deficits (never regenerate passing `1` sections), then output the Rainbow Validation Scorecard, explicit **`PERSEVERE / PIVOT / KILL`** verdict, and `/tpm`'s Week-1 Milestone M0 exit criteria.
