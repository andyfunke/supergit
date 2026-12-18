"""Git-only replay with a deliberately different checkout and no external artifacts."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPTS = Path(__file__).resolve().parents[1] / "skills/supergit/scripts"
sys.path.insert(0, str(SCRIPTS))
from supergit.patch import revision, sha


class Replay(unittest.TestCase):
    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.root).decode().strip()

    def cli(self, *args, fails=None):
        proc = subprocess.run([sys.executable, "-B", SCRIPTS / "index.py", *args], cwd=self.root,
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        if fails:
            self.assertNotEqual(proc.returncode, 0)
            self.assertIn(fails, proc.stderr.decode())
            return
        self.assertEqual(proc.returncode, 0, proc.stderr)
        return json.loads(proc.stdout)

    def save(self, name, obj):
        (self.root / name).write_text(json.dumps(obj))
        return [name, revision(obj)]

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "original"
        self.root.mkdir()
        self.git("init", "-q")
        self.git("config", "user.name", "Fixture")
        self.git("config", "user.email", "fixture@example.org")
        self.git("config", "commit.gpgsign", "false")
        self.git("config", "core.hooksPath", ".no-hooks")
        (self.root / "sample").write_bytes(b"NO\r\n")
        (self.root / "tests").mkdir()
        self.testfile = self.root / "tests/test_sample.py"
        self.testfile.write_text("""import unittest
from pathlib import Path

class Sample(unittest.TestCase):
    def test_literal(self):
        self.assertEqual(Path("sample").read_bytes(), b"OK\\r\\n")
        self.assertFalse(Path("contract.json").exists())
        self.assertFalse(Path(".git").exists())
        Path("test-output").write_text("temporary")
""")
        self.git("add", "sample", "tests")
        self.git("commit", "-qm", "freeze")
        self.parent = self.git("rev-parse", "HEAD")
        self.contract = dict(epoch="example", design=sha(b"output OK"), parent=self.parent,
                             checks={k: k for k in ("G1", "G2", "G3", "G4", "G5", "G6", "literal")},
                             files={"sample": dict(start=0, end=2, parts=[["OK"]], permute=False)},
                             budget=1, objective="constant", **self.cli("freeze-suite", self.parent))
        self.frozen = self.save("contract.json", self.contract)
        candidates = self.cli("plan", *self.frozen)["candidates"]
        self.key, = candidates
        outcome = self.cli("exercise", *self.frozen, self.key)
        checks = dict.fromkeys(self.contract["checks"], True)
        receipt = dict(contract=self.frozen[1], checks=checks, candidate=self.key,
                       suite=self.contract["suite"], run=outcome["run"], files=candidates[self.key]["hashes"])
        result = dict(checks=checks, receipt=revision(receipt), loss=0)
        self.evidence = dict(passage=receipt, contract=self.frozen[1], approved=self.key,
                             results={self.key: result})
        self.approved = self.save("approval.json", self.evidence)
        (self.root / "sample").write_bytes(b"OK\r\n")

    def finish(self):
        return self.cli("complete", *self.frozen, *self.approved, "-m", "Test literal")["commit"]

    def test_fresh_clone_and_dirty_checkout(self):
        head = self.finish()
        clone = self.root.parent / "clone"
        self.git("clone", "--no-local", "-q", ".", str(clone))
        self.root = clone
        self.git("remote", "remove", "origin")
        self.assertFalse((clone / "approval.json").exists())
        (clone / "sample").write_bytes(b"WRONG")
        (clone / "tests/test_sample.py").write_text("raise RuntimeError()")
        before = self.git("status", "--porcelain")
        record = self.cli("recover", head)
        self.assertEqual(record["contract"], self.contract)
        self.assertEqual(record["evidence"], self.evidence)
        self.assertEqual(record["status"], "RECOVERED")
        replay = self.cli("replay", head, "--approval", self.approved[1])
        self.assertEqual(replay["status"], "PASS")
        self.assertEqual(replay["rerun"], record["report"])
        self.assertEqual(replay["tests"], 1)
        self.assertEqual(before, self.git("status", "--porcelain"))
        self.cli("recover", head, "--approval", "0"*64, fails="pin mismatch")
        self.cli("recover", self.parent, fails="No archived contract")

    def test_changed_run(self):
        self.evidence["passage"]["run"] = "0"*64
        self.evidence["results"][self.key]["receipt"] = revision(self.evidence["passage"])
        changed = self.save("other.json", self.evidence)
        self.cli("complete", *self.frozen, *changed, "-m", "invalid", fails="Run differs")
        self.assertEqual(self.git("rev-parse", "HEAD"), self.parent)

    def test_frozen_suite_and_failed_candidate(self):
        self.contract["files"]["sample"]["parts"] = [["XX"]]
        frozen = self.save("changed.json", self.contract)
        key, = self.cli("plan", *frozen)["candidates"]
        self.cli("exercise", *frozen, key, fails="Frozen tests failed")
        self.contract["suite"] = sha(b"wrong suite")
        frozen = self.save("changed.json", self.contract)
        key, = self.cli("plan", *frozen)["candidates"]
        self.cli("exercise", *frozen, key, fails="Frozen suite")
        self.contract["files"]["tests/test_sample.py"] = self.contract["files"].pop("sample")
        self.cli("plan", *self.save("changed.json", self.contract), fails="test edit")

    def test_tampered_archive(self):
        head = self.finish()
        msg = self.git("log", "-1", "--format=%B")
        bad = msg.replace('"objective":"constant"', '"objective":"forged"')
        self.assertNotEqual(msg, bad)
        self.git("commit", "--amend", "-q", "-m", bad)
        self.cli("recover", self.git("rev-parse", "HEAD"), fails="Contract changed")
        self.assertNotEqual(head, self.git("rev-parse", "HEAD"))

    def test_reuse_on_other_tree(self):
        head = self.finish()
        (self.root / "sample").write_bytes(b"NO\r\n")
        self.git("add", "sample")
        self.git("commit", "--amend", "--allow-empty", "--no-edit", "-q")
        self.cli("replay", self.git("rev-parse", "HEAD"), fails="Unreceipted changes")
        self.cli("replay", head, fails=None)

    def test_skip_is_not_a_pass(self):
        self.testfile.write_text("import unittest\nclass T(unittest.TestCase):\n"
                                 "    @unittest.skip('unavailable')\n    def test_it(self): pass\n")
        self.git("commit", "-qm", "skip", "--", "tests")
        parent = self.git("rev-parse", "HEAD")
        self.contract.update(parent=parent, **self.cli("freeze-suite", parent))
        frozen = self.save("new.json", self.contract)
        key, = self.cli("plan", *frozen)["candidates"]
        self.cli("exercise", *frozen, key, fails="All discovered tests must run and pass")
