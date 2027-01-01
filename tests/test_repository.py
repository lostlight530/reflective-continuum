import json
import re
import unittest
from pathlib import Path
from html.parser import HTMLParser
from collections import Counter

ROOT = Path(__file__).resolve().parents[1]
CHECKOUT_SHA = "3d3c42e5aac5ba805825da76410c181273ba90b1"
SETUP_PYTHON_SHA = "5fda3b95a4ea91299a34e894583c3862153e4b97"


class RepositoryTests(unittest.TestCase):
    def test_document_contracts(self):
        for path in sorted((ROOT / "ADR").glob("*.md")):
            text = path.read_text(encoding="utf-8")
            for heading in ("## Status", "## Context", "## Decision", "## Consequences", "## Verification"):
                self.assertIn(heading, text, path)
        for path in sorted((ROOT / "METHODOLOGY").glob("*.md")):
            if path.name == "INDEX.md":
                continue
            text = path.read_text(encoding="utf-8")
            for heading in ("## Inputs", "## Procedure", "## Outputs", "## Failure conditions"):
                self.assertIn(heading, text, path)

    def test_schemas_are_closed(self):
        for path in (ROOT / "schemas").glob("*.json"):
            data = json.loads(path.read_text(encoding="utf-8"))
            self.assertEqual(data["$schema"], "https://json-schema.org/draft/2020-12/schema")
            self.assertFalse(data["additionalProperties"])

    def test_drift_report_schema_requires_exact_version_pair(self):
        """The documented report contains the ordered from/to version pair."""
        schema = json.loads((ROOT / "schemas/drift-report.schema.json").read_text(encoding="utf-8"))
        versions = schema["properties"]["versions"]
        self.assertEqual(versions["type"], "array")
        self.assertEqual(versions.get("minItems"), 2)
        self.assertEqual(len(versions["prefixItems"]), 2)
        self.assertIs(versions["items"], False)
        self.assertEqual(versions["prefixItems"], [{"type": "integer", "minimum": 1}] * 2)

    def test_actions_use_full_sha(self):
        for path in (ROOT / ".github" / "workflows").glob("*.yml"):
            for line in path.read_text(encoding="utf-8").splitlines():
                if "uses:" in line:
                    self.assertRegex(line, r"uses:\s+[\w.-]+/[\w.-]+@[0-9a-f]{40}(?:\s+#.*)?$")

    def test_verified_action_runtime_pins(self):
        """Validate pinned runtimes only for workflow files that actually exist.

        A research/scheduled task must not require or recreate a CI workflow merely to
        satisfy a repository test. Existing workflows remain auditable, while absence
        of an optional workflow is not itself a contract failure.
        """
        workflows = sorted((ROOT / ".github" / "workflows").glob("*.yml"))
        self.assertTrue(workflows, "repository should expose at least one workflow surface")

        checkout = f"actions/checkout@{CHECKOUT_SHA}"
        setup_python = f"actions/setup-python@{SETUP_PYTHON_SHA}"
        saw_checkout = False

        for path in workflows:
            text = path.read_text(encoding="utf-8")
            if "actions/checkout@" in text:
                self.assertIn(checkout, text, path)
                saw_checkout = True
            if "actions/setup-python@" in text:
                self.assertIn(setup_python, text, path)

        self.assertTrue(saw_checkout, "an existing workflow should pin actions/checkout")

    def test_readme_claims_stay_within_evidence_scope(self):
        text = (ROOT / "README.md").read_text(encoding="utf-8")
        lowered = text.lower()
        for obsolete in (
            "metacognition",
            "metacognitive observer",
            "cognitive rollback",
            "gaseous phase",
            "\u5143\u8ba4\u77e5\u89c2\u5bdf\u5668",
            "proves cognition",
            "\u8bc1\u660e\u8ba4\u77e5",
        ):
            self.assertNotIn(obsolete, lowered)
        for link in (
            "[Engineering specification](SPECIFICATION.md)",
            "[Evidence baseline](EVIDENCE_BASELINE.md)",
            "[Reproducibility](REPRODUCIBILITY.md)",
            "[Security policy](SECURITY.md)",
        ):
            self.assertIn(link, text)
        for contract in (
            "SQLite",
            "FTS5",
            "PageRank-derived Shannon entropy",
            "Structural delta",
            "reflection hook",
            "Migration warning",
            "python -m CODE.tasks.cortex_selfcheck",
            "python -m CODE.tasks.convergence_drill --iterations 100",
            "Non-goals and ownership",
        ):
            self.assertIn(contract, text)


class ReferenceReaderParser(HTMLParser):
    """Read the current static navigation, not the Python runtime."""
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = []
        self.links = []
        self.lanes = {}
        self.current = None
        self.boot_present = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        classes = a.get("class", "").split()
        if "id" in a:
            self.ids.append(a["id"])
        if tag == "a" and "href" in a:
            self.links.append(a["href"])
        if "boot-seq" in classes:
            self.boot_present = True
        if tag == "details" and "map-lane" in classes:
            key = next((c for c in classes if c in {"map-axiom", "map-reflective"}), None)
            if key is None or key in self.lanes:
                raise ValueError("unknown or duplicate reference lane")
            self.current = {"summaries": 0, "figures": 0, "languages": set(), "links": []}
            self.lanes[key] = self.current
        if self.current is not None:
            if tag == "summary":
                self.current["summaries"] += 1
            if tag == "svg" and a.get("aria-hidden") == "true":
                self.current["figures"] += 1
            if a.get("lang") in {"en", "zh"}:
                self.current["languages"].add(a["lang"])
            if tag == "a":
                self.current["links"].append(a.get("href"))

    def handle_endtag(self, tag):
        if tag == "details":
            self.current = None


class PagesReaderTests(unittest.TestCase):
    def test_two_independent_reference_readers(self):
        page = (ROOT / "index.html").read_text(encoding="utf-8")
        parsed = ReferenceReaderParser()
        parsed.feed(page)
        parsed.close()
        self.assertFalse(parsed.boot_present, "do not restore a simulated boot presentation")
        self.assertEqual(set(parsed.lanes), {"map-axiom", "map-reflective"})
        self.assertFalse([item for item, count in Counter(parsed.ids).items() if count > 1])
        for key, target in (("map-axiom", "#axiom-core"), ("map-reflective", "#reflective-core")):
            lane = parsed.lanes[key]
            self.assertEqual(lane["summaries"], 1)
            self.assertEqual(lane["figures"], 1)
            self.assertEqual(lane["languages"], {"en", "zh"})
            self.assertEqual(lane["links"], [target])
            self.assertIn(target[1:], parsed.ids)
        self.assertIn("https://github.com/lostlight530/Axiom-0/blob/main/CODE/contracts.py", parsed.links)
        self.assertIn("https://github.com/lostlight530/reflective-continuum/blob/main/CODE/continuum_db.py", parsed.links)
        self.assertNotIn("\u3002", page)
        self.assertIn("https://lostlight530.github.io/reflective-continuum/", (ROOT / "README.md").read_text(encoding="utf-8"))
        self.assertIn("native disclosure lanes", (ROOT / "GOVERNANCE/PAGES_MAINTENANCE.md").read_text(encoding="utf-8"))
