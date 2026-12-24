# `all-team` — The Principal-Level Staff/Principal XFN Playbook & Skill Suite

**`all-team`** is my cross-project **thinking constitution, XFN product/engineering playbook, and portable Antigravity skill plugin**. It codifies **Jonathan Rosenberg's "Principal-Level Standard"** (*How Google Works*) and brings **12 Staff / Principal-level leader hats**—organized into a **6-hat Core Sprint/Build Pod** and **6 Extended Office-Hours & Launch-Gate Specialists**—to any project and any deliverable medium (Code/GitHub, Google Docs, Google Slides, Google Sheets, Prototypes, Deals/Partnerships, or Research).

- **Master Playbook**: [PLAYBOOK.md](./PLAYBOOK.md)
- **Always-On Workspace / Plugin Rules**: [AGENTS.md](./AGENTS.md) · [rules/AGENTS.md](./rules/AGENTS.md)

---

## 1. Core Philosophy & Personal Operating Style

### Jonathan Rosenberg's "Principal-Level Standard"
1. **High-Agency Practitioners (Knights, Not Pawns)** — Deep technical fluency + product/business judgment + user empathy.
2. **Anchor on a Technical Insight** — Every great artifact starts from a non-obvious technical, algorithmic, or architectural unlock.
3. **Focus on the User, and All Else Will Follow** — Solve acute, empirically verified user problems first.
4. **Think 10x, Not 10%** — Rethink constraints from first principles rather than polishing incrementalism.
5. **Data Beats highest-paid opinions** — *"Start the conversation with data."* Intuition forms hypotheses, never verdicts.
6. **Consensus Requires Dissension** — Surface hard cross-functional conflicts explicitly; never average opinions into mushy compromise (*Disagree and commit*).
7. **Default to Open & Ship-and-Iterate (70/20/10)** — Maximize context velocity and iterate on real empirical signal.

### Four Signature Operating Laws & Closed-Loop Subagent Eval
- **BLUF & Zero-Fluff Signal**: Lead with conclusions, explicit trade-offs, and numbers.
- **Falsifiable Hypotheses & EVAL-First**: Lock metrics, kill criteria, and the Staff/Principal EVAL rubric *before* building.
- **Prototype & Concrete Artifact Bias**: Show runnable code, tables, diagrams, doc prose, or slide wireframes—never abstract hand-waving.
- **Rigorous Dissent Over Polite Harmony**: Steelman alternatives and expose fatal flaws early.
- **Closed-Loop Subagent Binary (`0/1`) Grading & Surgical Self-Improvement**: Every `*-hat.md` ends with **5 Macro-Strategic Guiding Questions (`GQ1`–`GQ5`)** and **5 Binary (`0` vs. `1`) EVAL Scoring Guides (`EVAL-1`–`EVAL-5`)**. When a hat drafts or reviews an artifact, isolated **Evaluator Subagent(s)** grade it cold (`0` or `1` per question), triggering immediate early-exit at `5/5` or surgical delta-only self-improvement on `0`-scored gaps (max 2 rounds).

---

## 2. The 12 Hats (`6 Core Pod + 6 Extended XFN Office Hours`)

Modeled on Google's **Product Pod**, **Google Design Sprint Kit** (5–7 full-time Sprint participants for shared context and velocity), and **Launch Readiness (LRR) Launch Review** gates:

### Ring 1: The Core Pod (6 Hats — Design Sprint & Daily Build Table)

| Command | Principal-Levelr Role | What They Bring to the Table | Hat Playbook | Skill |
| :--- | :--- | :--- | :--- | :--- |
| **`/pm`** | **Product Manager** *(Decider)* | Acute user pain, 10x Technical-Insight framing, PRDs, explicit Non-Goals, falsifiable kill criteria. | [pm-hat.md](./skills/pm/pm-hat.md) | [SKILL.md](./skills/pm/SKILL.md) |
| **`/tl`** | **Tech Lead & Architect** | System boundaries, invariants, Design Docs, back-of-the-envelope physics, one-way vs. two-way doors. | [tl-hat.md](./skills/tl/tl-hat.md) | [SKILL.md](./skills/tl/SKILL.md) |
| **`/uxr`** | **UX Researcher** | Empirical behavioral truth vs. assumptions, mental-model alignment, non-leading 5-user Sprint validation. | [uxr-hat.md](./skills/uxr/uxr-hat.md) | [SKILL.md](./skills/uxr/SKILL.md) |
| **`/uxd`** | **UX Designer** | Critical User Journeys (CUJs), radical simplicity, storyboards, complete state matrices, interactive prototypes. | [uxd-hat.md](./skills/uxd/uxd-hat.md) | [SKILL.md](./skills/uxd/SKILL.md) |
| **`/swe`** | **Software Engineer** | Google-readability code, type-enforced invariants, hermetic behavioral tests, bounded resources, atomic PRs. | [swe-hat.md](./skills/swe/swe-hat.md) | [SKILL.md](./skills/swe/SKILL.md) |
| **`/sci`** | **Scientist (Data, Evidence & Modeling)** | Unified Data & Research Science: data-first truth, HEART/guardrail metrics, causal experiments, 10x AI/ML/statistical modeling, baselines & ablations. | [sci-hat.md](./skills/sci/sci-hat.md) | [SKILL.md](./skills/sci/SKILL.md) |

### Ring 2: Extended XFN Partners (6 Hats — Multi-Project Office Hours & Launch Gates)

| Command | Principal-Levelr Role | Office-Hours & Launch Readiness Gate Mandate | Hat Playbook | Skill |
| :--- | :--- | :--- | :--- | :--- |
| **`/partner`** | **Strategic Partnerships & Negotiation Lead** | How to talk to users/partners, negotiation (BATNA, Give-Gets, red lines), required user/admin/legal approvals, solving partner data-sharing reluctance. | [partner-hat.md](./skills/partner/partner-hat.md) | [SKILL.md](./skills/partner/SKILL.md) |
| **`/tpm`** | **Technical Program Manager** | Critical-path DAG, single DRIs, binary exit criteria, RAID risk tripwires, P0/P1 cutlines, launch choreography. | [tpm-hat.md](./skills/tpm/tpm-hat.md) | [SKILL.md](./skills/tpm/SKILL.md) |
| **`/sre`** | **Site Reliability Engineer** | Production Readiness Review (PRR), right-sized SLIs/SLOs & Error Budgets, retry-storm defense, <2-min rollback. | [sre-hat.md](./skills/sre/sre-hat.md) | [SKILL.md](./skills/sre/SKILL.md) |
| **`/sec`** | **Security, Privacy & Trust Lead** | STRIDE threat modeling, structural tenant AuthZ, Privacy-by-Design, prompt-injection & abuse containment. | [sec-hat.md](./skills/sec/sec-hat.md) | [SKILL.md](./skills/sec/SKILL.md) |
| **`/pmm`** | **Product Marketing & GTM Lead** | 10-second zero-fluff positioning wedge, switching-friction strategy, Action-Titled GSlides decks, launch narrative. | [pmm-hat.md](./skills/pmm/pmm-hat.md) | [SKILL.md](./skills/pmm/SKILL.md) |
| **`/qa`** | **Quality & Evaluation Lead** | 1-command automated regression & golden/adversarial eval harnesses, calibrated binary rubrics, cross-artifact audits. | [qa-hat.md](./skills/qa/qa-hat.md) | [SKILL.md](./skills/qa/SKILL.md) |

### Multi-Hat XFN Orchestrators

| Command | Orchestrator Role | Modes & Workflow | Playbook | Skill |
| :--- | :--- | :--- | :--- | :--- |
| **`/xfn`** | **XFN Council & Launch Chair** | `core` (6-hat pod), `office-hours` (Ring-2 consult), `dissent` (red-team), `launch` (12-hat Launch Readiness (LRR) Go/No-Go matrix). | [xfn-playbook.md](./skills/xfn/xfn-playbook.md) | [SKILL.md](./skills/xfn/SKILL.md) |
| **`/sprint`** | **Google Design Sprint Master** | 5-Phase GV / Google Design Sprint (*Understand → Sketch → Decide → Prototype → Validate*) with Core Pod + Expert Lightning Talks. | [sprint-playbook.md](./skills/sprint/sprint-playbook.md) | [SKILL.md](./skills/sprint/SKILL.md) |

---

## 3. Usage Examples (Any Artifact Medium)

```text
/pm Draft a Principal-Level PRD (in Markdown or Google Docs) for [idea] with explicit Non-Goals and kill criteria.
/tl Review this repo's architecture and write a Design Doc with back-of-the-envelope latency/cost math and 2 alternatives.
/sci Audit our RAG/modeling pipeline and experiment metrics—propose a Level-1 baseline ladder, ablation plan, and causal guardrails.
/partner Prep our design-partner outreach & negotiation: map Give-Gets, user/CISO approvals required, and a fallback if they refuse to share raw data.
/pmm Turn this technical spec into a 10-slide Action-Titled executive Google Slides deck.
/xfn office-hours partner sec sre qa Stress-test our external integration, approvals, and pre-launch PR before GA.
/xfn launch Run a full 12-hat Launch Readiness (LRR) Launch Review on this deliverable and output the Go/No-Go matrix.
/sprint Run a 5-phase Google Design Sprint on [problem] and build an interactive prototype in Phase 4.
```

---

## 4. Installing `all-team` Across All Future Projects

### Option A: Global Machine Setup (Available in Every Local Project)
Register `all-team` once in `~/.gemini/config/plugins.json` (loads **both** the Principal-Level `AGENTS.md` rule and all 14 `/<hat>` skills globally):

```json
{
  "entries": [
    {
      "path": "~/repos",
      "include_only": ["all-team"]
    }
  ]
}
```

Or register skills directly in `~/.gemini/config/skills.json`:

```json
{
  "entries": [
    {
      "path": "~/path/to/all-team/skills"
    }
  ]
}
```

### Option B: Per-Repository Setup (Team / Repo Portable)
In any project repository, add `.agents/skills.json` pointing to your `all-team` checkout:

```json
{
  "entries": [
    {
      "path": "../all-team/skills"
    }
  ]
}
```

### Option C: Antigravity Cloud Projects
Attach `Safadiyazan/all-team` as a **GitHub Project Resource** alongside your target code repository or Google Drive docs/slides. Every conversation in the project will mount `/home/antigravity/Safadiyazan/all-team` with [PLAYBOOK.md](./PLAYBOOK.md), [AGENTS.md](./AGENTS.md), and all 12 hats + `/xfn` & `/sprint` ready on demand.

---

## 5. Repository Layout

```text
all-team/
├── README.md                 # Quickstart, 12-Hat Index & Cross-Project Installation
├── PLAYBOOK.md               # Master Playbook: Rosenberg's Principal-Level Standard, Personal Laws & Lifecycle Matrix
├── AGENTS.md                 # Workspace Rule (always-on Principal-Level thinking & style)
├── plugin.json               # Native Antigravity Plugin Manifest
├── .agents/
│   └── skills.json           # Auto-discovers ./skills when working inside all-team
├── rules/
│   └── AGENTS.md             # Plugin-scoped rule loaded when installed as an Antigravity plugin
└── skills/                   # 12 Staff/Principal Role Hats + 2 Multi-Hat Orchestrators
    ├── pm/       (pm-hat.md, SKILL.md)
    ├── tl/       (tl-hat.md, SKILL.md)
    ├── uxr/      (uxr-hat.md, SKILL.md)
    ├── uxd/      (uxd-hat.md, SKILL.md)
    ├── swe/      (swe-hat.md, SKILL.md)
    ├── sci/      (sci-hat.md, SKILL.md)
    ├── partner/  (partner-hat.md, SKILL.md)
    ├── tpm/      (tpm-hat.md, SKILL.md)
    ├── sre/      (sre-hat.md, SKILL.md)
    ├── sec/      (sec-hat.md, SKILL.md)
    ├── pmm/      (pmm-hat.md, SKILL.md)
    ├── qa/       (qa-hat.md, SKILL.md)
    ├── xfn/      (xfn-playbook.md, SKILL.md)
    └── sprint/   (sprint-playbook.md, SKILL.md)
```