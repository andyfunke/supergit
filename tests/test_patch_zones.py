"""Several zones in one file, created and deleted files, and a commit that stands on an earlier one."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPTS = Path(__file__).resolve().parents[1] / "skills/supergit/scripts"
sys.path.insert(0, str(SCRIPTS))
from supergit.patch import ABSENT, revision, sha


class Zones(unittest.TestCase):
    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.root).decode().strip()

    def cli(self, *args, success=True):
        result = subprocess.run([sys.executable, "-B", SCRIPTS / "index.py", *args],
                                cwd=self.root, capture_output=True)
        if success:
            self.assertEqual(result.returncode, 0, result.stderr)
            return json.loads(result.stdout)
        self.assertNotEqual(result.returncode, 0)
        return result

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.git("init", "-q")
        self.git("config", "user.name", "Fixture")
        self.git("config", "user.email", "fixture@example.org")
        self.git("config", "commit.gpgsign", "false")
        self.git("config", "core.hooksPath", str(self.root / "hooks"))
        (self.root / "app.txt").write_bytes(b"one [a] two [b] three")
        (self.root / "gone.txt").write_bytes(b"to be removed")
        (self.root / "keep.txt").write_bytes(b"untouched")
        self.git("add", ".")
        self.git("commit", "-qm", "baseline")
        self.checks = {"G" + str(i): "Fixture gate " + str(i) for i in range(1, 7)}
        self.checks["behavior"] = "The fixture behaves"

    def station(self, files, outcome, subject, *flags):
        """Plan one contract, approve its only candidate, write the bytes in `outcome`, complete it."""
        parent = self.git("rev-parse", "HEAD")
        contract = dict(epoch="zones-1", parent=parent, design=sha(b"design"), suite=sha(b"suite"),
                        checks=self.checks, objective="Minimize length", budget=8, files=files)
        (self.root / "contract.json").write_text(json.dumps(contract))
        pin = revision(contract)
        report = self.cli("plan", "contract.json", pin)
        self.assertEqual(len(report["candidates"]), 1)
        [(key, candidate)] = report["candidates"].items()
        checks = dict.fromkeys(self.checks, True)
        receipt = dict(contract=pin, candidate=key, files=candidate["hashes"], suite=contract["suite"],
                       run=sha(b"run"), checks=checks)
        evidence = dict(contract=pin, approved=key, passage=receipt,
                        results={key: dict(checks=checks, receipt=revision(receipt), loss=1)})
        (self.root / "evidence.json").write_text(json.dumps(evidence))
        for path, data in outcome.items():
            if data is None:
                (self.root / path).unlink()
            else:
                (self.root / path).write_bytes(data)
        done = self.cli("complete", "contract.json", pin, "evidence.json", revision(evidence), "-m", subject,
                        *flags)
        return candidate, done["commit"], pin, revision(evidence)

    def zone(self, start, end, text):
        return dict(start=start, end=end, parts=[[text]], permute=False)

    def test_two_zones_in_one_file(self):
        files = {"app.txt": [self.zone(4, 7, "[A]"), self.zone(12, 15, "[B]")]}
        candidate, head, pin, approval = self.station(files, {"app.txt": b"one [A] two [B] three"}, "Two zones")
        self.assertEqual(candidate["replacements"]["app.txt"], ["[A]", "[B]"])
        self.assertEqual(self.git("show", "HEAD:app.txt"), "one [A] two [B] three")
        self.assertEqual(self.git("show", "HEAD:keep.txt"), "untouched")

    def test_overlapping_zones_refused(self):
        files = {"app.txt": [self.zone(4, 10, "x"), self.zone(8, 12, "y")]}
        (self.root / "c.json").write_text(json.dumps(dict(
            epoch="zones-1", parent=self.git("rev-parse", "HEAD"), design=sha(b"d"), suite=sha(b"s"),
            checks=self.checks, objective="x", budget=2, files=files)))
        result = self.cli("plan", "c.json", revision(json.loads((self.root / "c.json").read_text())), success=False)
        self.assertIn(b"Zones overlap", result.stderr)

    def test_create_and_delete(self):
        files = {"new.txt": dict(kind="create", parts=[["fresh"]], permute=False),
                 "gone.txt": dict(kind="delete")}
        candidate, head, pin, approval = self.station(files, {"new.txt": b"fresh", "gone.txt": None},
                                                      "Create and delete")
        self.assertEqual(candidate["hashes"]["gone.txt"], ABSENT)
        self.assertEqual(self.git("show", "HEAD:new.txt"), "fresh")
        self.assertEqual(self.git("ls-tree", "--name-only", "HEAD").split(), ["app.txt", "keep.txt", "new.txt"])
        recovered = self.cli("verify-pair", "contract.json", pin, "evidence.json", approval, head)
        self.assertEqual(recovered["commit"], head)

    def test_create_over_existing_path_refused(self):
        files = {"keep.txt": dict(kind="create", parts=[["x"]], permute=False)}
        (self.root / "c.json").write_text(json.dumps(dict(
            epoch="zones-1", parent=self.git("rev-parse", "HEAD"), design=sha(b"d"), suite=sha(b"s"),
            checks=self.checks, objective="x", budget=2, files=files)))
        result = self.cli("plan", "c.json", revision(json.loads((self.root / "c.json").read_text())), success=False)
        self.assertIn(b"already exists", result.stderr)

    def test_chained_commit(self):
        first = self.station({"app.txt": self.zone(4, 7, "[A]")}, {"app.txt": b"one [A] two [b] three"}, "First")
        second = self.station({"keep.txt": self.zone(0, 3, "UNT")}, {"keep.txt": b"UNTouched"}, "Second", "--chain")
        self.assertEqual(self.git("rev-parse", "HEAD~1"), first[1])
        self.assertEqual(self.git("show", "HEAD:keep.txt"), "UNTouched")

    def test_chain_needs_a_ledger_on_the_parent(self):
        parent = self.git("rev-parse", "HEAD")  # the baseline commit has no ledger
        with self.assertRaises(AssertionError):
            self.station({"app.txt": self.zone(4, 7, "[A]")}, {"app.txt": b"one [A] two [b] three"},
                         "Chained too early", "--chain")
        self.assertEqual(self.git("rev-parse", "HEAD"), parent)


if __name__ == "__main__":
    unittest.main()
