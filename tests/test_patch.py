"""Exercise the public commands against real local Git branches."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPTS = Path(__file__).resolve().parents[1] / "skills/supergit/scripts"
sys.path.insert(0, str(SCRIPTS))
from supergit.patch import revision, sha


class Patch(unittest.TestCase):
    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.root).decode().strip()

    def cli(self, *args, success=True):
        result = subprocess.run([sys.executable, "-B", SCRIPTS / "index.py", *args],
                                cwd=self.root, capture_output=True)
        if success:
            self.assertEqual(result.returncode, 0, result.stderr)
            return json.loads(result.stdout)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(self.git("rev-parse", "HEAD"), self.parent)
        return result

    def save(self, filename, payload):
        (self.root / filename).write_text(json.dumps(payload))
        return [filename, revision(payload)]

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.git("init", "-q")
        self.git("config", "user.name", "Fixture")
        self.git("config", "user.email", "fixture@example.org")
        self.git("config", "commit.gpgsign", "false")
        self.git("config", "core.hooksPath", str(self.root / "hooks"))
        self.file = self.root / "answer"
        self.file.write_bytes(b"before[old]after")
        (self.root / "other").write_bytes(b"unrelated")
        self.git("add", "answer", "other")
        self.git("commit", "-qm", "baseline")
        self.parent = self.git("rev-parse", "HEAD")
        self.branch = self.git("branch", "--show-current")
        self.checks = {"G" + str(i): "Fixture gate " + str(i) for i in range(1, 7)}
        self.checks["delivery"] = "Deliver A before B exactly once"
        self.contract = dict(epoch="delivery-1", parent=self.parent, design=sha(b"A before B"),
                             suite=sha(b"delivery oracle"), checks=self.checks,
                             objective="Minimize encoded length", budget=4,
                             files={"answer": dict(start=7, end=10, parts=[["A", "AA"], ["B"]],
                                                   permute=True)})
        self.frozen = self.save("contract.json", self.contract)
        report = self.cli("plan", *self.frozen)
        self.assertTrue(report["exhausted"])
        self.assertEqual(len(report["candidates"]), 4)
        results = {}
        for key, candidate in report["candidates"].items():
            value = candidate["replacements"]["answer"]
            raw = b"before[" + value.encode() + b"]after"
            self.assertEqual(candidate["hashes"]["answer"], sha(raw))
            passed = raw == b"before[AB]after"
            checks = dict.fromkeys(self.checks, True)
            checks["delivery"] = passed
            receipt = dict(contract=self.frozen[1], candidate=key, files=candidate["hashes"],
                           suite=self.contract["suite"], run=sha(raw + bytes([passed])), checks=checks)
            results[key] = dict(checks=checks, receipt=revision(receipt), loss=len(value) if passed else 0)
            if passed:
                self.winner = key
                self.passage = receipt
        self.evidence = dict(contract=self.frozen[1], results=results,
                             approved=self.winner, passage=self.passage)
        self.file.write_bytes(b"before[AB]after")

    def finish(self, success=False):
        self.approved = self.save("evidence.json", self.evidence)
        return self.cli("complete", *self.frozen, *self.approved, "-m", "Deliver in order", success=success)

    def test_roundtrip(self):
        (self.root / "other").write_bytes(b"staged")
        self.git("add", "other")
        head = self.finish(True)["commit"]
        self.assertEqual(self.git("branch", "--show-current"), self.branch)
        self.assertEqual(self.git("show", "HEAD:other"), "unrelated")
        self.assertEqual(self.git("show", ":other"), "staged")
        self.assertEqual(self.git("show", "HEAD:answer"), "before[AB]after")
        self.assertIn("Supergit-Receipt: " + revision(self.passage), self.git("log", "-1", "--format=%B"))
        self.file.write_bytes(b"later uncommitted work")
        recovered = self.cli("verify-pair", *self.frozen, *self.approved, head)
        self.assertEqual(recovered["receipt"], self.passage)
        self.parent = head
        self.finish()  # stale approved parent cannot be committed twice
        self.git("add", "answer")
        self.git("commit", "-q", "-C", head)
        self.parent = self.git("rev-parse", "HEAD")
        self.cli("verify-pair", *self.frozen, *self.approved, self.parent, success=False)

    def test_one_byte_drift(self):
        for modified in (b"before[AC]after", b"before[AB]aftEr"):
            self.file.write_bytes(modified)
            self.assertIn(b"Unapproved working bytes", self.finish().stderr)

    def test_receipt_replay(self):
        self.passage["files"]["answer"] = sha(b"another literal")
        self.evidence["results"][self.winner]["receipt"] = revision(self.passage)
        self.assertIn(b"different object", self.finish().stderr)

    def test_hard_failure_cannot_win(self):
        self.evidence["approved"] = next(k for k in self.evidence["results"] if k != self.winner)
        self.assertIn(b"best feasible", self.finish().stderr)

    def test_unknown_or_incomplete(self):
        self.evidence["results"][self.winner]["checks"]["G5"] = None
        self.assertIn(b"Incomplete checks", self.finish().stderr)
        del self.evidence["results"][self.winner]
        self.assertIn(b"Incomplete coverage", self.finish().stderr)

    def test_budget_and_contract_pins(self):
        self.contract["budget"] = 1
        self.save("contract.json", self.contract)
        self.assertIn(b"Contract changed", self.finish().stderr)
        self.frozen = self.save("contract.json", self.contract)
        self.assertIn(b"Budget exhausted", self.finish().stderr)

    def test_hooks_and_staged_overlap(self):
        hooks = self.root / "hooks"
        hooks.mkdir()
        hook = hooks / "pre-commit"
        hook.write_text("#!/bin/sh\nexit 1\n")
        hook.chmod(0o755)
        self.finish()
        self.git("add", "answer")
        self.assertIn(b"Unstage", self.finish().stderr)

    def test_feasible_minimum_and_tie(self):
        from supergit.patch import choose
        results = self.evidence["results"]
        keys = sorted(results)
        for k in keys:
            results[k]["checks"] = dict.fromkeys(self.checks, True)
            results[k]["loss"] = 9
        for k in keys[1:3]:
            results[k]["loss"] = 2
        report = self.cli("plan", *self.frozen)
        candidates = report["candidates"]
        self.passage["candidate"] = keys[1]
        self.passage["files"] = candidates[keys[1]]["hashes"]
        self.evidence["approved"] = keys[1]
        results[keys[1]]["receipt"] = revision(self.passage)
        self.assertEqual(choose(self.contract, self.frozen[1], candidates, True, self.evidence,
                                revision(self.evidence)), (keys[1], 2))

    def test_other_path_injection(self):
        self.contract["files"]["../outside"] = self.contract["files"]["answer"]
        self.frozen = self.save("contract.json", self.contract)
        self.assertIn(b"Invalid repository-relative path", self.finish().stderr)

    def test_wrong_suite(self):
        self.passage["suite"] = sha(b"weaker oracle")
        self.evidence["results"][self.winner]["receipt"] = revision(self.passage)
        self.assertIn(b"different object", self.finish().stderr)

    def test_changed_approval_pin(self):
        args = self.save("evidence.json", self.evidence)
        self.evidence["results"][self.winner]["loss"] += 1
        self.save("evidence.json", self.evidence)
        result = self.cli("complete", *self.frozen, *args, "-m", "Changed score", success=False)
        self.assertIn(b"Unverified approval", result.stderr)
