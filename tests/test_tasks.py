import tempfile
import unittest
from pathlib import Path
from CODE.continuum_db import GraphDB
from CODE.tasks.convergence_drill import run_drill
from CODE.tasks.cortex_selfcheck import selfcheck
from CODE.tasks.semantic_drift_audit import run_audit


class TaskTests(unittest.TestCase):
    def test_repeatability_claim_is_scoped(self):
        result = run_drill(3)
        self.assertTrue(result["repeatable"])
        self.assertEqual(result["scope"], "fixed local SQLite fixture")

    def test_selfcheck_uses_observed_values(self):
        result = selfcheck()
        self.assertTrue(result["checks_passed"])
        self.assertFalse(result["healthy"])
        self.assertEqual(result["state_status"], "INDETERMINATE_EMPTY_STATE")
        self.assertEqual(result["counts"], {"nodes": 0, "edges": 0})

    def test_selfcheck_reopens_named_persistent_store(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "graph.sqlite"
            with GraphDB(path) as db:
                db.insert_node("a", "retained evidence")
            result = selfcheck(str(path))
        self.assertTrue(result["checks_passed"])
        self.assertTrue(result["healthy"])
        self.assertEqual(result["counts"], {"nodes": 1, "edges": 0})
        self.assertEqual(result["state_status"], "OBSERVED_NONEMPTY_STATE")

    def test_selfcheck_failed_open_is_not_an_empty_success(self):
        with tempfile.TemporaryDirectory() as directory:
            result = selfcheck(str(Path(directory) / "missing" / "graph.sqlite"))
        self.assertFalse(result["checks_passed"])
        self.assertFalse(result["healthy"])
        self.assertEqual(result["state_status"], "CHECK_FAILED")
        self.assertEqual(result["counts"], {})

    def test_audit_does_not_write_implicitly(self):
        uri = "file:reflective_audit_test?mode=memory&cache=shared"
        before = set(Path.cwd().iterdir())
        with GraphDB(uri) as db:
            db.insert_node("a", "safety old", 1)
            db.insert_node("a", "safety new", 2)
            report = run_audit(uri, ["safety"], 1, 2)
        self.assertEqual(report["database"], uri)
        self.assertEqual(set(Path.cwd().iterdir()), before)


    def test_audit_rejects_invalid_versions_before_opening_database(self):
        for invalid in (0, -1, True, False, 1.5, "1", None):
            for versions in ((invalid, 2), (1, invalid)):
                with self.subTest(versions=versions), tempfile.TemporaryDirectory() as directory:
                    path = Path(directory) / "must-not-open.sqlite"
                    with self.assertRaisesRegex(ValueError, "positive integers"):
                        run_audit(str(path), ["safety"], *versions)
                    self.assertFalse(path.exists(), "invalid versions must not open or create a store")

    def test_audit_retains_explicit_positive_version_order(self):
        uri = "file:reflective_audit_order_test?mode=memory&cache=shared"
        with GraphDB(uri) as db:
            db.insert_node("a", "safety old", 1)
            db.insert_node("a", "safety new", 2)
            for versions in ((1, 2), (2, 1), (2, 2)):
                with self.subTest(versions=versions):
                    report = run_audit(uri, ["safety"], *versions)
                    self.assertEqual(report["versions"], list(versions))
