"""Approved spec outputs drop their self-verify Checklist block.

The Checklist is authoring material: it lives in the doc template and must not
travel into the approved spec. `project-docs-lifecycle` P4 therefore replaces
the block with one line — `Verified: <date> — self-checklist passed, stripped
on approval` — in the `specs/[project-name]/` output, for every doc type.

Pinned here: the rule exists and names every doc type; stripping every shipped
doc template touches that block and nothing else (master files and per-domain
skeletons alike); and the real outputs under `TestAgent/specs/` follow their
recorded approval state — approved docs carry the marker, a doc still
`pending` keeps its block. That fixture directory is untracked, so the on-disk
checks skip when it is absent and the template sweep keeps the invariant
covered there.
"""

import json
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "src" / "ios_spec_driven_installer" / "templates" / "content"
LIFECYCLE = CONTENT / "skills" / "project-docs-lifecycle" / "SKILL.md"
APPROVED = ROOT / "TestAgent" / "specs"

# Both shipped wordings of the self-verify marker:
# "### ✅ Checklist (self-verify — …)" and "Self-verify AFTER writing. …".
SELF_VERIFY = re.compile(r"self[- ]verify", re.I)
# The one-line replacement documented in P4.
MARKER_LINE = re.compile(r"`Verified: <([^>]+)> — ([^`]+)`")

# Every doc template carrying the block: 7 doc types, masters + per-domain
# skeletons (the per-domain files inherit their skeleton's tail).
TEMPLATES = (
    ("PRD", "skills/project-docs-prd/references/PRD.md"),
    ("Overview", "skills/project-docs-prd/references/Overview.md"),
    ("Design Direction",
     "skills/project-docs-design-direction/references/Design_Direction.md"),
    ("Feature Screens",
     "skills/project-docs-feature-screens/references/Feature_Screen.md"),
    ("Wireframes", "skills/project-docs-wireframes/references/Wireframes.md"),
    ("Functional Requirements",
     "skills/project-docs-fr/references/Functional_Requirements.md"),
    ("FR skeleton", "skills/project-docs-fr/references/_fr-skeleton.md"),
    ("FR traceability",
     "skills/project-docs-fr/references/_fr-uc-traceability.md"),
    ("UX Flows", "skills/project-docs-flows/references/UX_Flows.md"),
    ("Flows skeleton",
     "skills/project-docs-flows/references/_ux-flows-skeleton.md"),
    ("Flows cross-cutting",
     "skills/project-docs-flows/references/_cross-cutting-flows.md"),
    ("Roadmap",
     "skills/project-docs-roadmap/references/"
     "Project_Implementation_Roadmap.md"),
    ("Roadmap skeleton",
     "skills/project-docs-roadmap/references/_roadmap-skeleton.md"),
    ("Roadmap dependencies",
     "skills/project-docs-roadmap/references/_dependency-graph.md"),
    ("Roadmap phase summary",
     "skills/project-docs-roadmap/references/_phase-summary.md"),
)

# Per-doc output name → its state key. A file with one of these names is an
# approved spec when the state records that key complete/approved; other files
# under `specs/` (visual-research briefs, plans) are not per-doc outputs.
DOC_OUTPUTS = {
    "PRD.md": "prd",
    "Overview.md": "overview",
    "Design_Direction.md": "design_direction",
    "Feature_Screen.md": "featurescreen",
    "Wireframes.md": "wireframes",
    "Functional_Requirements.md": "fr",
    "UX_Flows.md": "flows",
    "Project_Implementation_Roadmap.md": "roadmap",
}

# Per-doc signature sections that must survive the strip (spot check per doc
# type shipped in TestAgent/specs).
SIGNATURE = {
    "PRD.md": ("## Evidence Table", "## Delivery Summary"),
    "Overview.md": ("## §1. Vision Summary", "## §3. Execution Notes"),
}


def approved_keys(state: dict) -> set:
    """Doc types whose user approval the state records.

    The two-key protocol: `design_direction` / `featurescreen` need their
    orchestrator-owned `status = "approved"` + `confirmed_at` (checklists
    complete alone is only the skill's self-verify); the doc types without a
    status key rely on `checklists.<doc> = "complete"`.
    """
    status_keys = {"design_direction", "featurescreen"}
    approved = set()
    for name, key in DOC_OUTPUTS.items():
        if key in status_keys:
            node = state.get(key, {})
            if node.get("status") == "approved" and node.get("confirmed_at"):
                approved.add(name)
        elif state.get("checklists", {}).get(key) == "complete":
            approved.add(name)
    return approved


def read(rel: str) -> str:
    return (CONTENT / rel).read_text(encoding="utf-8")


def p4_text() -> str:
    life = LIFECYCLE.read_text(encoding="utf-8")
    return life.split("### P4", 1)[1].split("## State writes", 1)[0]


def marker_line() -> str:
    """The replacement line as the lifecycle rule writes it (single home)."""
    m = MARKER_LINE.search(p4_text())
    assert m, "project-docs-lifecycle P4 must document the one-line replacement"
    return m.group(2)


def strip_parts(text: str):
    """P4's strip: (before the block, the block, what followed the block)."""
    lines = text.splitlines(keepends=True)
    idx = next(i for i, line in enumerate(lines) if SELF_VERIFY.search(line))
    start = max(i for i in range(idx) if lines[i].startswith("## "))
    end = next((i for i in range(start + 1, len(lines))
                if lines[i].startswith("## ")), len(lines))
    return ("".join(lines[:start]), "".join(lines[start:end]),
            "".join(lines[end:]))


class ApprovedSpecChecklistStripTests(unittest.TestCase):
    def test_lifecycle_p4_documents_the_strip_for_every_doc_type(self):
        """The rule names every per-doc output and the exact replacement line."""
        p4 = p4_text()
        self.assertRegex(p4, r"self[- ]verify")
        self.assertTrue(marker_line().startswith("self-checklist passed"),
                        marker_line())
        self.assertIn("stripped on approval", marker_line())
        # The strip is approval-scoped: mid-flight docs keep their Checklist.
        self.assertIn("pending", p4)
        self.assertIn("checklists.<doc>", p4)
        self.assertIn("confirmed_at", p4)
        for doc in ("PRD.md", "Overview.md", "Design_Direction.md",
                    "Feature_Screen.md", "Wireframes.md",
                    "Functional_Requirements.md", "UX_Flows.md",
                    "Project_Implementation_Roadmap.md",
                    "feature-screens/", "wireframes/",
                    "functional-requirements/", "ux-flows/", "roadmap/"):
            self.assertIn(doc, p4, f"P4 strip rule must cover {doc}")
        self.assertIn("template", p4)

    def test_handoff_gate_recognizes_the_documented_marker(self):
        """The gate's §10 exemption and the rule's wording must not drift:
        the marker line the lifecycle documents is the one the gate matches."""
        gate = (CONTENT / "scripts" / "validate_handoff.py").read_text(
            encoding="utf-8")
        self.assertIn(marker_line(), gate)

    def test_strip_touches_the_block_and_nothing_else(self):
        """Every shipped doc template: the block is a self-contained section,
        the strip removes exactly it, and the following section survives."""
        replacement = f"Verified: 2000-01-01 — {marker_line()}\n"
        for label, rel in TEMPLATES:
            with self.subTest(doc=label):
                text = read(rel)
                self.assertRegex(text, SELF_VERIFY, f"{rel} lost its block")
                prefix, block, rest = strip_parts(text)
                self.assertEqual(text, prefix + block + rest)
                self.assertRegex(block, SELF_VERIFY)
                self.assertTrue(block.startswith("## "), block[:40])
                # Whatever followed the block is a section, not stray prose.
                self.assertTrue(rest == "" or rest.startswith("## "), rest[:40])
                stripped = prefix + replacement + rest
                self.assertNotRegex(stripped, SELF_VERIFY)

    def test_outputs_follow_their_recorded_approval_state(self):
        """The real specs (untracked local fixture) match the state: an
        approved doc lost the block and carries the marker; a doc still
        `pending` keeps its unticked checklist block and no marker. Files that
        are not per-doc outputs are left alone."""
        state_path = next(APPROVED.rglob(".project-docs-state.json"), None)
        if state_path is None:
            self.skipTest("TestAgent/specs fixture not present")
        state = json.loads(state_path.read_text(encoding="utf-8"))
        approved = approved_keys(state)

        marker = re.compile(
            r"^Verified: \d{4}-\d{2}-\d{2} — " + re.escape(marker_line())
            + r"$")
        examined = 0
        for path in sorted(APPROVED.rglob("*.md")):
            if path.name not in DOC_OUTPUTS:
                continue
            examined += 1
            text = path.read_text(encoding="utf-8")
            if path.name in approved:
                self.assertNotRegex(
                    text, SELF_VERIFY,
                    f"{path.name} is approved but still ships the block")
                self.assertNotRegex(text, re.compile(r"^- \[x\]", re.M),
                                    f"{path.name} still ships ticked items")
                self.assertRegex(text.rstrip("\n").splitlines()[-1], marker,
                                 f"{path.name} lacks the strip marker")
                for section in SIGNATURE.get(path.name, ()):
                    self.assertIn(section, text, f"{path.name} lost {section}")
            else:
                self.assertRegex(
                    text, SELF_VERIFY,
                    f"{path.name} is not approved yet but its Checklist is gone")
                self.assertNotIn(marker_line(), text,
                                 f"{path.name} carries an approval marker "
                                 "the state does not record")
        self.assertGreaterEqual(examined, 1, "no per-doc output examined")


if __name__ == "__main__":
    unittest.main()
