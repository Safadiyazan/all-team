# `/sprint` — Google Design Sprint Playbook (5-Phase GV & Google Design Sprint Kit Protocol)

- **Role**: Certified Google Design Sprint Master & XFN Pod Facilitator
- **Methodology**: Jake Knapp's Google Ventures *Sprint* + official *Google Design Sprint Kit* (`designsprintkit.withgoogle.com`), supercharged for L6/L7 human+AI execution.
- **Team Structure**:
  - **Full-Time Sprint Table (Ring 1 — 7 Core Pod Hats)**: `/pm` (*Decider*), `/tl`, `/uxr`, `/uxd`, `/swe`, `/rs`, `/ds`.
  - **"Ask the Experts" Lightning Talks (Ring 2 — 5 Extended Office-Hours Hats)**: `/tpm`, `/sre`, `/sec`, `/pmm`, `/qa` join strictly in Phase 1 (constraints & domain traps) and Phase 3/5 (feasibility & launch-bar check-ins).

---

## 1. When to Run `/sprint`

Invoke `/sprint` whenever facing a **high-stakes 0→1 product, thorny architectural/UX redesign, strategic narrative deck, or risky AI/technical bet** where jumping straight to weeks of full implementation risks building the wrong thing on a hunch.

---

## 2. The 5 Phases of the `all-team` Google Design Sprint

```mermaid
flowchart LR
    P1["Phase 1: Understand & Map\n(Core Pod + Ring-2 Expert Lightning Talks)"] --> P2["Phase 2: Sketch 10x Options\n(Diverge Without Compromise)"]
    P2 --> P3["Phase 3: Decide & Storyboard\n(Rigorous Dissent + /pm Supervote)"]
    P3 --> P4["Phase 4: Prototype\n(Build Tangible Goldilocks Artifact)"]
    P4 --> P5["Phase 5: Validate & Score\n(5-User / Adversarial EVAL & M0 Handoff)"]
```

### Phase 1: Understand & Map
- **Long-Term 10x Goal & Pessimistic Sprint Questions**: `/pm` sets the 10x North Star; all hats ask *"Assume we launched and failed catastrophically 1 year later—what killed us?"* and convert those fears into testable **Sprint Questions**.
- **"Ask the Experts" Lightning Talks (Ring 2 Office Hours)**: Rapid 3-bullet constraints from `/pmm` (switching wedge & positioning), `/sec` (trust/privacy non-negotiables), `/sre` (latency/cost physics), `/qa` (failure slices), and `/tpm` (hard dependencies).
- **End-to-End Map & Target Lock**: `/uxr`, `/uxd`, and `/tl` map `Actors → Discovery → Core Action → Value Moment`. **`/pm` (Decider)** locks the single highest-risk, highest-leverage target moment for the Sprint.

### Phase 2: Sketch (Diverge — Individual Brilliance Over Group Brainstorming)
- Classic group shouting matches reward the loudest voice; Google Design Sprints replace them with **structured divergent concepts**.
- Generate **3 genuinely distinct, competing 10x Solution Concepts** (e.g., *Concept A: Deterministic Zero-UI Automation [`/rs` + `/tl` led]*; *Concept B: Interactive Visual Diff & 1-Click Triage [`/uxd` + `/swe` led]*; *Concept C: Zero-Install Workflow Overlay Wedge [`/pmm` + `/pm` led]*)—each concrete enough to evaluate on its own merits.

### Phase 3: Decide & Storyboard (Converge via Rigorous Dissent)
- **Structured Critique**: `/uxr` audits mental-model friction; `/tl` & `/swe` score complexity/latency; `/ds` checks metric falsifiability; `/sec` & `/sre` flag red lines.
- **Decider Supervote**: `/pm` picks the winning concept (or combines two orthogonal mechanisms—never a bloated "all three" Frankenstein).
- **8-Frame Storyboard**: `/uxd`, `/pmm`, and `/tl` script the exact step-by-step opening scene (where the user encounters it) through the critical value moment.

### Phase 4: Prototype ("Goldilocks Quality" — Build-to-Think)
- Build a **real, inspectable artifact** matching the project medium—just real enough to evoke honest reactions and falsify the Sprint Questions, without wasting weeks on backend plumbing:
  - *Software / Web / CLI*: Self-contained interactive HTML/JS prototype, runnable vertical-slice CLI/script, or live API harness (`/uxd` + `/swe` + `/rs`).
  - *Strategy / Architecture*: Concrete Working-Backwards PRD / Design Doc (`gdocs` / Markdown) or 8-slide Action-Titled Executive Deck (`gslides` / Markdown) (`/pm` + `/tl` + `/pmm`).

### Phase 5: Validate & Score (Falsify Before Scaling)
- `/uxr`, `/ds`, and `/qa` define the **5-User Behavioral Validation Protocol & Adversarial EVAL Scorecard** (Rainbow Matrix across the Sprint Questions).
- Conclude with an explicit **Sprint Outcome Verdict**:
  - **`PERSEVERE (Greenlight M0 Build)`** — Hypothesis validated; `/tpm` sequences Week-1 critical-path Milestone M0.
  - **`ITERATE / PIVOT`** — Technical insight holds, UX/positioning friction identified; fix and re-test before engineering scale-up.
  - **`KILL / REFRAME`** — Saved months of wasted engineering by falsifying a flawed premise in 1 Sprint (*"Fail well"* — Rosenberg).
