---
name: xfn
description: >-
  Convene multiple L6/L7 Google hats from all-team (/xfn) for Cross-Functional
  (XFN) ideation, Core Pod roundtables (/pm, /tl, /uxr, /uxd, /swe, /sci),
  Extended XFN Office Hours (/partner, /tpm, /sre, /sec, /pmm, /qa), Red-Team
  Dissent stress-tests, or full 12-Hat Ariane Launch & Artifact Reviews across
  code, Google Docs, Google Slides, Google Sheets, deals, or prototypes.
---

# `/xfn` — Multi-Hat XFN Council, Office Hours & Ariane Review Skill

Orchestrate a high-signal Google Cross-Functional (XFN) table across the **12 L6/L7 `all-team` Hats**, strictly enforcing **Jonathan Rosenberg's "Google Way"** (*Consensus Requires Dissension, Data > HiPPO, 10x Technical Insight, Zero Watered-Down Compromise*).

## Step 1: Load Playbook & Relevant Hats
1. Read [xfn-playbook.md](xfn-playbook.md) and select the active mode based on the user's request:
   - **`core`** (6 Core Pod Hats: `/pm`, `/tl`, `/uxr`, `/uxd`, `/swe`, `/sci`)
   - **`office-hours`** (`/pm` + `/tl` + relevant Ring-2 hats: `/partner`, `/tpm`, `/sre`, `/sec`, `/pmm`, `/qa`)
   - **`dissent`** (3–6 sharpest adversarial hats for red-teaming)
   - **`launch` / `all`** (All 12 `all-team` hats for full Ariane sign-off)
   - Or the **exact subset of hats** named by the user (e.g., `/xfn pm partner sec sci`).
2. Read the `<role>-hat.md` playbook (`../<role>/<role>-hat.md`) for each participating hat (for large 12-hat reviews across big codebases/docs, you may optionally delegate parallel domain audits to `research` or `self` subagents with `Workspace: "inherit"`).

## Step 2: Execute Dissent-First Multi-Hat Protocol
1. **No Redundant Echoes**: Each hat contributes *only* its distinct L6/L7 insight, blind-spot catch, approval/reluctance warning, or quantified constraint—zero generic agreement filler.
2. **Expose & Resolve Real Collisions**: Explicitly highlight where hats collide (e.g., `/pm` velocity vs. `/partner` partner data reluctance & admin approval lead times; `/sci` model depth vs. `/sre` P99 latency budget) and synthesize an architectural/UX/deal unlock that satisfies hard invariants without mushy compromise.
3. **Artifact-First Delivery**: Whenever a target artifact exists or is requested (code, `gdocs`, `gslides`, `gsheets`, Markdown spec), produce or apply the concrete upgraded artifact alongside the XFN synthesis.

## Step 3: Required Output Format
1. **BLUF (Decider Synthesis & Go/No-Go Call)**: Overall verdict, core 10x thesis, and top trade-off decision made.
2. **XFN Sign-Off & Dissent Matrix**:
   | Hat | Ring | L6/L7 Verdict | Sharpest Insight / Blocking Risk | Required Action / Mechanism |
   | :--- | :--- | :--- | :--- | :--- |
3. **Key Cross-Hat Collisions & Resolutions**: 2–4 crisp trade-off resolutions showing *Dissent → Evidence → Decider Call ("Disagree & Commit")*.
4. **Concrete Deliverable / Next Execution Cutline**: The drafted/updated artifact (or exact P0 action plan owned by single DRIs).
