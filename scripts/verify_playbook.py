#!/usr/bin/env python3
"""Deterministic verification suite for the all-team Staff / Principal Playbook.

Verifies:
1. Valid JSON manifests (plugin.json, .agents/skills.json).
2. Exact 12-hat (6 Core Pod + 6 Extended XFN) + 2 orchestrator directory inventory.
3. Every *-hat.md contains Role, Goal, What It Brings, Section 6 (5 Guiding Questions
   GQ1..GQ5), and Section 7 (5 Binary 0 vs. 1 EVAL Scoring Guides EVAL-1..EVAL-5 with
   exact 5 Score=0 and 5 Score=1 calibration examples).
4. Every SKILL.md contains valid frontmatter and the Subagent Closed-Loop Eval &
   Surgical Delta Self-Improvement protocol.
5. Zero stale references and zero broken relative Markdown links across all .md files.
"""

import json
import os
import re
import sys


def main() -> int:
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    errors: list[str] = []

    for jf in ("plugin.json", ".agents/skills.json"):
        with open(os.path.join(root, jf), encoding="utf-8") as f:
            json.load(f)

    hats = ["pm", "tl", "uxr", "uxd", "swe", "sci", "partner", "tpm", "sre", "sec", "pmm", "qa"]
    orchestrators = {"xfn": "xfn-playbook.md", "sprint": "sprint-playbook.md"}

    actual_dirs = sorted(os.listdir(os.path.join(root, "skills")))
    expected_dirs = sorted(hats + list(orchestrators.keys()))
    if actual_dirs != expected_dirs:
        errors.append(f"Skills directory mismatch: {actual_dirs} != {expected_dirs}")

    s0_marker = "**`Score = 0` Example**:"
    s1_marker = "**`Score = 1` Example**:"

    for h in hats:
        hat_md = os.path.join(root, "skills", h, f"{h}-hat.md")
        skill_md = os.path.join(root, "skills", h, "SKILL.md")
        with open(hat_md, encoding="utf-8") as f:
            txt = f.read()

        required_hat_markers = [
            "## 1. Role",
            "## 2. Goal",
            "## 3. What",
            "## 6. Five Guiding Evaluation Questions (Subagent Audit Prompts)",
            "`GQ1`", "`GQ2`", "`GQ3`", "`GQ4`", "`GQ5`",
            "## 7. Five Binary EVAL Scoring Guides (`0` vs. `1` Ranking Rubric)",
            "`EVAL-1`", "`EVAL-2`", "`EVAL-3`", "`EVAL-4`", "`EVAL-5`",
            "### Aggregate Ranking & Subagent Self-Improvement Gate",
        ]
        for m in required_hat_markers:
            if m not in txt:
                errors.append(f"{hat_md} missing marker: {m}")

        c0 = txt.count(s0_marker)
        c1 = txt.count(s1_marker)
        if c0 != 5:
            errors.append(f"{hat_md} expected 5 Score=0 examples, got {c0}")
        if c1 != 5:
            errors.append(f"{hat_md} expected 5 Score=1 examples, got {c1}")

        with open(skill_md, encoding="utf-8") as f:
            stxt = f.read()
        for sm in (
            f"---\nname: {h}\ndescription:",
            "invoke_subagent",
            '`Model: "inherit"`',
            '`Workspace: "inherit"`',
            "Surgical Delta Loop",
        ):
            if sm not in stxt:
                errors.append(f"{skill_md} missing marker: {sm}")

    for o, pb in orchestrators.items():
        pb_md = os.path.join(root, "skills", o, pb)
        skill_md = os.path.join(root, "skills", o, "SKILL.md")
        with open(pb_md, encoding="utf-8") as f:
            ptxt = f.read()
        for pm in (
            "Five Guiding Evaluation Questions",
            "Five Binary EVAL Scoring Guides",
            "`GQ1`", "`GQ5`", "`EVAL-1`", "`EVAL-5`",
        ):
            if pm not in ptxt:
                errors.append(f"{pb_md} missing marker: {pm}")

        with open(skill_md, encoding="utf-8") as f:
            stxt = f.read()
        for sm in (
            f"---\nname: {o}\ndescription:",
            "invoke_subagent",
            '`Model: "inherit"`',
            '`Workspace: "inherit"`',
        ):
            if sm not in stxt:
                errors.append(f"{skill_md} missing marker: {sm}")

    stale_re = re.compile(r"(/[rd]s\b|\b[rd]s-hat\.md|\b7 Hats|\b5 Hats|\b7 Core|\b5 Extended)")
    link_re = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
    md_count = 0
    link_count = 0
    for dirpath, _, filenames in os.walk(root):
        if ".git" in dirpath.split(os.sep):
            continue
        for fn in filenames:
            if fn.endswith(".md"):
                md_count += 1
                full = os.path.join(dirpath, fn)
                with open(full, encoding="utf-8") as f:
                    content = f.read()
                for sm in stale_re.findall(content):
                    errors.append(f"Stale reference in {full}: {sm}")
                for m in link_re.findall(content):
                    if m.startswith(("http://", "https://", "#", "mailto:")):
                        continue
                    target = m.split("#")[0]
                    resolved = os.path.normpath(os.path.join(dirpath, target))
                    link_count += 1
                    if not os.path.exists(resolved):
                        errors.append(f"Broken link in {full}: {m} -> {resolved}")

    print(
        f"Verified {md_count} Markdown files, {len(hats)} hats "
        f"(60 Guiding Questions + 60 Score 0/1 pairs), "
        f"{len(orchestrators)} orchestrators, {link_count} relative links."
    )
    if errors:
        print("ERRORS:\n" + "\n".join(errors))
        return 1
    print("ALL STRUCTURAL & SCHEMA CHECKS PASSED!")
    return 0


if __name__ == "__main__":
    sys.exit(main())
