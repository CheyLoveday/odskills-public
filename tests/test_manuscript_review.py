"""Exercise the installed reviewer record contract without submitting or running manuscripts."""

from copy import deepcopy
import json
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile
import unittest


PACKAGE = (
    Path(__file__).resolve().parents[1] / "skills" / "manuscript" / "review-scientific-manuscript"
)
SCRIPT = PACKAGE / "scripts" / "review_records.py"
CORE = runpy.run_path(str(SCRIPT))
DIGEST = CORE["packet_digest"]
VALIDATE = CORE["validate_review"]
ERROR = CORE["ReviewError"]


class ReviewContract(unittest.TestCase):
    def setUp(self):
        self.packet = json.loads((PACKAGE / "assets" / "example.packet.json").read_text())
        self.review = json.loads((PACKAGE / "assets" / "example.review.json").read_text())
        self.finding = self.review["findings"][0]

    def bind(self):
        self.review["packet_sha256"] = DIGEST(self.packet)

    def cli(self, trusted=None):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            packet = root / "packet.json"
            review = root / "review.json"
            packet.write_text(json.dumps(self.packet))
            review.write_text(json.dumps(self.review))
            arguments = [sys.executable, str(SCRIPT), str(packet), str(review), "--render"]
            if trusted is not None:
                book = root / "trusted.json"
                book.write_text(json.dumps(trusted))
                arguments.extend(["--trusted-lean", str(book)])
            return subprocess.run(arguments, text=True, capture_output=True, check=False)

    def trust_fixture(self):
        # This is a simulated operator register for contract sensitivity, not Lean evidence.
        self.packet["permission"]["execution_authorized"] = True
        self.bind()
        self.finding.update(owner="R2", kind="mathematical_defect", verification="formally_demonstrated",
                            scope_sha256=DIGEST(self.packet["claims"]), witness_sha256="a" * 64)
        entry = dict(
            finding_id=self.finding["id"], packet_sha256=self.review["packet_sha256"],
            scope_sha256=self.finding["scope_sha256"], witness_sha256=self.finding["witness_sha256"],
            run_id="simulated-test", command="simulate-contract-only", lean_version="v4.35.0",
            source_revision="fixture", operator="runner", correspondence_assessor="separate-reviewer",
            receipt_sha256="b" * 64, correspondence_sha256="c" * 64,
            exit_code=0, fresh=True, checker="PASS", axioms="PASS", correspondence="PASS", replay="PASS",
        )
        return {"schema_version": 1, "entries": [entry]}

    def test_example_renders_single_ordered_author_report(self):
        result = self.cli()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual([line for line in result.stdout.splitlines() if line.startswith("## ")], [
            "## Summary and strengths", "## Major comments", "## Minor comments", "## Technical notes",
            "## Material limitations and checks not performed",
        ])
        self.assertIn("1. (F-1) Appendix A.", result.stdout)
        self.assertEqual(result.stdout.count("None identified."), 2)

    def test_clean_and_resolved_findings_do_not_manufacture_comments(self):
        self.finding["reassessment"] = "resolved"
        result = self.cli()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.count("None identified."), 3)
        self.assertNotIn("F-1", result.stdout)

    def test_unknown_confidential_permission_emits_no_report(self):
        self.packet["permission"].update(context="confidential_peer_review", processing="unknown")
        self.bind()
        result = self.cli()
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, "")

    def test_restricted_findings_and_untrusted_markup(self):
        self.review["summary"] = "Read ![remote](https://example.invalid/image)"
        self.finding["visibility"] = "restricted"
        self.finding["observation"] = "SECRET-EDITOR-EXAMPLE"
        result = self.cli()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertNotIn("SECRET-EDITOR-EXAMPLE", result.stdout)
        self.assertIn(r"\!\[remote\]", result.stdout)

    def test_author_finding_refuses_restricted_provenance(self):
        self.packet["evidence"][0]["visibility"] = "restricted"
        self.bind()
        self.finding["evidence_ids"] = []
        self.review["observations"][0]["evidence_ids"] = []
        with self.assertRaisesRegex(ERROR, "restricted"):
            VALIDATE(self.packet, self.review)

    def test_enum_missing_and_dangling_references_fail_closed(self):
        for key, value in (("severity", "critical"), ("remedy", ""), ("source_ids", ["unknown"])):
            with self.subTest(key=key):
                review = deepcopy(self.review)
                review["findings"][0][key] = value
                with self.assertRaises(ERROR):
                    VALIDATE(self.packet, review)

    def test_duplicate_canonical_id_and_root_rejected(self):
        duplicate = dict(self.finding)
        self.review["findings"].append(duplicate)
        with self.assertRaisesRegex(ERROR, "duplicate id"):
            VALIDATE(self.packet, self.review)
        duplicate["id"] = "F-2"
        with self.assertRaisesRegex(ERROR, "duplicate root"):
            VALIDATE(self.packet, self.review)

    def test_incomplete_pass_needs_limitation(self):
        self.review["passes"][0].update(status="not_run", isolation="not_run")
        self.review["limitations"] = []
        with self.assertRaisesRegex(ERROR, "limitation"):
            VALIDATE(self.packet, self.review)
        self.review["limitations"] = ["R1 could not run. Interpretation is incomplete."]
        self.assertEqual(VALIDATE(self.packet, self.review), [self.finding])

    def test_two_roles_cannot_claim_separation_in_same_context(self):
        for item in self.review["passes"][:2]:
            item["isolation"] = "separate"
        with self.assertRaisesRegex(ERROR, "distinct contexts"):
            VALIDATE(self.packet, self.review)

    def test_current_revision_cannot_inherit_stale_binding(self):
        self.packet["revision"] = "v2"
        with self.assertRaisesRegex(ERROR, "frozen packet"):
            VALIDATE(self.packet, self.review)

    def test_formal_receipt_must_be_separate_and_scope_matched(self):
        trusted = self.trust_fixture()
        self.review["entries"] = trusted["entries"]
        result = self.cli()
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, "")
        self.assertIn("separately trusted Lean register", result.stderr)
        self.assertEqual(self.cli(trusted).returncode, 0)
        self.packet["claims"][0]["wording"] = "Weakened source statement"
        self.bind()
        result = self.cli(trusted)
        self.assertEqual(result.returncode, 1)
        self.assertIn("scope differs", result.stderr)

    def test_formal_gate_rejects_failed_absent_or_self_correspondence(self):
        trusted = self.trust_fixture()
        for key, value in (
            ("exit_code", 1), ("fresh", False), ("checker", "FAIL"), ("axioms", "NOT_RUN"),
            ("replay", "NOT_RUN"), ("correspondence", "FAIL"), ("correspondence_assessor", "runner"),
            ("receipt_sha256", ""), ("witness_sha256", "d" * 64), ("packet_sha256", "e" * 64),
        ):
            with self.subTest(key=key):
                modified = deepcopy(trusted)
                modified["entries"][0][key] = value
                with self.assertRaises(ERROR):
                    VALIDATE(self.packet, self.review, modified)


if __name__ == "__main__":
    unittest.main()
