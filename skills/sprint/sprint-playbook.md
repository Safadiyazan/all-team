# `/sprint` — Google Design Sprint Playbook (5-Phase GV & Google Design Sprint Kit Protocol)

- **Role**: Certified Google Design Sprint Master & XFN Pod Facilitator
- **Methodology**: Jake Knapp's Google Ventures *Sprint* + official *Google Design Sprint Kit* (`designsprintkit.withgoogle.com`), supercharged for L6/L7 human+AI execution.
- **Team Structure**:
  - **Full-Time Sprint Table (Ring 1 — 6 Core Pod Hats)**: `/pm` (*Decider*), `/tl`, `/uxr`, `/uxd`, `/swe`, `/sci` (*Scientist: Data, Evidence & Modeling*).
  - **"Ask the Experts" Lightning Talks (Ring 2 — 6 Extended Office-Hours Hats)**: `/partner`, `/tpm`, `/sre`, `/sec`, `/pmm`, `/qa` join strictly in Phase 1 (constraints, approval gates & partner/domain traps) and Phase 3/5 (feasibility & launch-bar check-ins).

---

## 1. When to Run `/sprint`

Invoke `/sprint` whenever facing a **high-stakes 0→1 product, thorny architectural/UX redesign, partner-integrated workflow, strategic narrative deck, or risky AI/scientific bet** where jumping straight to weeks of full implementation risks building the wrong thing on a hunch.

---

## 2. The 5 Phases of the `all-team` Google Design Sprint

```mermaid
flowchart LR
    P1["Phase 1: Understand & Map\n(6 Core Hats + Ring-2 Expert Lightning Talks)"] --> P2["Phase 2: Sketch 10x Options\n(Diverge Without Compromise)"]
    P2 --> P3["Phase 3: Decide & Storyboard\n(Rigorous Dissent + /pm Supervote)"]
    P3 --> P4["Phase 4: Prototype\n(Build Tangible Goldilocks Artifact)"]
    P4 --> P5["Phase 5: Validate & Score\n(5-User / Adversarial EVAL & M0 Handoff)"]
```

### Phase 1: Understand & Map
- **Long-Term 10x Goal & Pessimistic Sprint Questions**: `/pm` sets the 10x North Star; all hats ask *"Assume we launched and failed catastrophically 1 year later—what killed us?"* and convert those fears into testable **Sprint Questions**.
- **"Ask the Experts" Lightning Talks (Ring 2 Office Hours)**: Rapid 3-bullet constraints from `/partner` (user/admin approvals & partner data-sharing reluctance), `/pmm` (switching wedge & positioning), `/sec` (trust/privacy non-negotiables), `/sre` (latency/cost physics), `/qa` (failure slices), and `/tpm` (hard dependencies).
- **End-to-End Map & Target Lock**: `/uxr`, `/uxd`, `/sci`, and `/tl` map `Actors → Approvals/Entry → Core Action → Value Moment`. **`/pm` (Decider)** locks the single highest-risk, highest-leverage target moment for the Sprint.

### Phase 2: Sketch (Diverge — Individual Brilliance Over Group Brainstorming)
- Classic group shouting matches reward the loudest voice; Google Design Sprints replace them with **structured divergent concepts**.
- Generate **3 genuinely distinct, competing 10x Solution Concepts** (e.g., *Concept A: Data/Modeling-Driven Automation [`/sci` + `/tl` led]*; *Concept B: Interactive Visual Diff & 1-Click Approval UX [`/uxd` + `/swe` led]*; *Concept C: Zero-Data-Handover Local/Overlay Partner Wedge [`/partner` + `/pmm` + `/pm` led]*)—each concrete enough to evaluate on its own merits.

### Phase 3: Decide & Storyboard (Converge via Rigorous Dissent)
- **Structured Critique**: `/uxr` audits mental-model friction; `/tl` & `/swe` score complexity/latency; `/sci` checks causal metric & baseline falsifiability; `/partner` & `/sec` flag required user/partner approvals and trust red lines.
- **Decider Supervote**: `/pm` picks the winning concept (or combines two orthogonal mechanisms—never a bloated "all three" Frankenstein).
- **8-Frame Storyboard**: `/uxd`, `/pmm`, `/partner`, and `/tl` script the exact step-by-step opening scene (including explicit user/partner consent or approval moments) through the critical value moment.

### Phase 4: Prototype ("Goldilocks Quality" — Build-to-Think)
- Build a **real, inspectable artifact** matching the project medium—just real enough to evoke honest reactions and falsify the Sprint Questions, without wasting weeks on backend plumbing:
  - *Software / Web / CLI / Model*: Self-contained interactive HTML/JS prototype, runnable vertical-slice CLI/script, or live baseline-vs-model harness (`/uxd` + `/swe` + `/sci`).
  - *Strategy / Deal / Architecture*: Concrete Working-Backwards PRD / Design Doc / Partner MoU (`gdocs` / Markdown) or 8-slide Action-Titled Executive/Partner Deck (`gslides` / Markdown) (`/pm` + `/tl` + `/pmm` + `/partner`).

### Phase 5: Validate & Score (Falsify Before Scaling)
- `/uxr`, `/sci`, and `/qa` define the **5-User Behavioral Validation Protocol, Causal/Baseline Metrics & Adversarial EVAL Scorecard** (Rainbow Matrix across the Sprint Questions).
- Conclude with an explicit **Sprint Outcome Verdict**:
  - **`PERSEVERE (Greenlight M0 Build)`** — Hypothesis validated; `/tpm` sequences Week-1 critical-path Milestone M0 (including `/partner` external approval lead times).
  - **`ITERATE / PIVOT`** — Technical insight holds, UX/approval/partner friction identified; fix and re-test before engineering scale-up.
  - **`KILL / REFRAME`** — Saved months of wasted engineering by falsifying a flawed premise in 1 Sprint (*"Fail well"* — Rosenberg).
