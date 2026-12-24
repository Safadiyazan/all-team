---
name: xfn
description: >-
  Convene multiple Principal-Level hats from all-team (/xfn) for Cross-Functional
  (XFN) ideation, Core Pod roundtables (/pm, /tl, /uxr, /uxd, /swe, /sci),
  Extended XFN Office Hours (/partner, /tpm, /sre, /sec, /pmm, /qa), Red-Team
  Dissent stress-tests, or full 12-Hat Launch Readiness (LRR) Launch & Artifact Reviews—using
  parallel Evaluator Subagents to score each hat's 5 Guiding Questions (0 vs. 1)
  and self-improve artifacts efficiently.
---

# `/xfn` — Multi-Hat XFN Council, Office Hours & Launch Readiness (LRR) Review Skill

Orchestrate a high-signal Google Cross-Functional (XFN) table across the **12 Staff/Principal `all-team` Hats**, strictly enforcing **Jonathan Rosenberg's "Principal-Level Standard"** (*Consensus Requires Dissension, Evidence over opinion, 10x Technical Insight, Zero Watered-Down Compromise*).

## Step 1: Select Active Hats & Draft/Target Artifact
1. Read [xfn-playbook.md](xfn-playbook.md) and select the active mode:
   - **`core`**: 6 Core Pod Hats (`/pm`, `/tl`, `/uxr`, `/uxd`, `/swe`, `/sci`)
   - **`office-hours`**: `/pm` + `/tl` + relevant Ring-2 hats (`/partner`, `/tpm`, `/sre`, `/sec`, `/pmm`, `/qa`)
   - **`dissent`**: 3–6 sharpest adversarial hats for red-teaming
   - **`launch` / `all`**: All 12 `all-team` hats for full Launch Readiness (LRR) Go/No-Go sign-off
   - Or the **exact subset of hats** named by the user (e.g., `/xfn pm partner sec sci`).
2. If creating a new deliverable, produce a concrete `v1` artifact first.

## Step 2: Parallel Subagent Binary (`0/1`) Grading & Consolidated Self-Improvement
1. **Single Parallel `invoke_subagent` Batch**: Spawn parallel **Evaluator Subagents** in **one** `invoke_subagent` call (`Subagents: [...]` array; `TypeName: "research"` for workspace files or `TypeName: "self"` for inline/Workspace drafts; always set `Model: "inherit"` and `Workspace: "inherit"`).
   - Assign each subagent one hat (or a tightly paired 2–3 hat cluster in `all` mode to conserve context), instructing it to read `../<role>/<role>-hat.md` **Sections 6 & 7**, ask all 5 Guiding Questions (`GQ1`–`GQ5`), score each strictly `0` or `1`, and return **only** `Hat | GQ1..GQ5 (0/1) | Total/5 | Top Blocking Gap & 1-Line Surgical Fix`.
2. **Consolidated Surgical Delta Improvement (Max 2 Rounds)**:
   - Synthesize cross-hat collisions via the Decider (`/pm` or `/tl`) without mushy compromise.
   - Apply **one consolidated surgical delta update** addressing all `0`-scored deficits across hats (never rewrite passing `1` sections; never fabricate fake data), and re-verify failed hats once if needed.

## Step 3: Required Output Format
1. **BLUF (Decider Synthesis & Go/No-Go Call)**: Overall verdict, core 10x thesis, and top trade-off decision made.
2. **Parallel Subagent XFN Sign-Off Matrix (`0` vs. `1`)**:
   | Hat | Ring | Binary Score (`X/5`) | Verdict | Sharpest Insight / Resolved `0`-Gap |
   | :--- | :--- | :--- | :--- | :--- |
3. **Key Cross-Hat Collisions & Decider Resolutions**: 2–4 crisp trade-off calls (*Dissent → Evidence → Decider Call*).
4. **Concrete Upgraded Deliverable & Next Cutline**: The verified artifact (or single-DRI P0 action plan).
