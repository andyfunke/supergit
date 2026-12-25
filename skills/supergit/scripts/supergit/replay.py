"""Git-only recovery and explicit execution of a frozen Python unittest suite."""
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

from .hashing import parse, revision
from .patch import (choose, git, make_ledger, plan, read_ledger, render, require,
                    sha, verify_pair)

RUNNER = "python-unittest-v1"
# This is trusted adapter code, never a command supplied by a receipt.
HARNESS = """
import json, sys, unittest
from pathlib import Path

class Results(unittest.TextTestResult):
    def startTestRun(self):
        self.passed = []
    def addSuccess(self, test):
        super().addSuccess(test)
        self.passed.append(test.id())

suite = unittest.defaultTestLoader.discover('tests', pattern='test*.py')
result = unittest.TextTestRunner(resultclass=Results).run(suite)
if not result.wasSuccessful() or not result.testsRun or len(result.passed) != result.testsRun:
    raise SystemExit('All discovered tests must run and pass')
Path(sys.argv[1]).write_text(json.dumps(sorted(result.passed)), encoding='utf8')
"""


def entries(commit):
    require(re.fullmatch(r"[a-f0-9]{40}|[a-f0-9]{64}", commit), "Use a full commit hash")
    require(git("cat-file", "-t", commit).strip() == b"commit", "Expected a commit")
    tree = {}
    for row in git("ls-tree", "-rz", commit).split(b"\0")[:-1]:
        header, raw = row.split(b"\t", 1)
        mode, kind, oid = header.decode().split()
        name = raw.decode()
        require(kind == "blob" and mode in ("100644", "100755"),
                "Replay requires regular files. Unsupported path: " + name)
        require("\\" not in name and ":" not in name and
                all(p.lower() not in ("", ".", "..", ".git") for p in name.split("/")),
                "Unsafe tree path")
        tree[name] = [mode, oid]
    return tree


def freeze(tree):
    tests = {k: v for k, v in tree.items() if k.startswith("tests/")}
    require(tests, "Missing frozen tests directory")
    return revision(dict(runner=RUNNER, harness=sha(HARNESS.encode()), tests=tests))


def image(contract, commit, replacements):
    tree = entries(commit)
    require(contract.get("runner") == RUNNER and freeze(tree) == contract["suite"],
            "Frozen suite or runner changed")
    for name, data in replacements.items():
        require(not name.startswith("tests/"), "Test suite is outside the patch zone")
        tree[name][1] = git("hash-object", "--stdin", input=data).decode().strip()
    return tree


def execute(contract, commit, replacements):
    tree = image(contract, commit, replacements)
    with tempfile.TemporaryDirectory(prefix="supergit-") as folder:
        root = Path(folder) / "tree"
        output = Path(folder) / "passed.json"
        for name, (mode, oid) in tree.items():
            path = root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            data = replacements[name] if name in replacements else git("cat-file", "blob", oid)
            with path.open("xb") as f:
                f.write(data)
            path.chmod(0o755 if mode == "100755" else 0o644)
        env = dict(PATH=os.defpath, HOME=folder, TMPDIR=folder, GIT_CONFIG_NOSYSTEM="1",
                   GIT_CEILING_DIRECTORIES=folder, GIT_TERMINAL_PROMPT="0")
        # Allow a virtual environment's Python and the host's installed Git.
        binary = shutil.which("git")
        if binary:
            env["PATH"] = os.path.dirname(os.path.abspath(binary)) + os.pathsep + os.defpath
        try:
            run = subprocess.run([sys.executable, "-I", "-B", "-c", HARNESS, str(output)],
                                 cwd=root, env=env, stdin=subprocess.DEVNULL,
                                 stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, timeout=120)
        except subprocess.TimeoutExpired as exc:
            raise ValueError("Frozen tests exceeded 120 seconds") from exc
        require(run.returncode == 0 and output.is_file(),
                "Frozen tests failed: " + run.stderr[-2000:].decode(errors="replace"))
        passed = parse(output.read_bytes())
    require(isinstance(passed, list) and passed and all(isinstance(x, str) for x in passed),
            "Invalid test result")
    return dict(runner=RUNNER, suite=contract["suite"], image=revision(tree), passed=passed)


def archive(ledger, contract, evidence, report):
    require(revision(report) == evidence["passage"]["run"], "Run differs from approved receipt")
    payload = dict(contract=contract, evidence=evidence, report=report)
    packed = json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=True)
    require(len(packed) <= 1048576, "Replay data exceeds 1 MiB")
    return dict(ledger, Replay=packed)


def recover(head, approval=None, rerun=False):
    fields = read_ledger(head)
    require("Replay" in fields, "No archived contract or frozen run in this commit")
    require(len(fields["Replay"]) <= 1048576, "Oversized replay data")
    if approval is not None:
        require(approval == fields["Approval"], "Independent approval pin mismatch")
    payload = parse(fields["Replay"].encode())
    contract, evidence, report = payload["contract"], payload["evidence"], payload["report"]
    pin = fields["Contract"]
    require(revision(contract) == pin, "Contract changed")
    require(revision(evidence) == fields["Approval"], "Approval changed")
    require(contract.get("runner") == RUNNER, "Unsupported runner")
    _, candidates, complete = plan(contract, pin)
    key, loss = choose(contract, pin, candidates, complete, evidence, fields["Approval"])
    ledger = make_ledger(contract, pin, fields["Approval"], key, loss, evidence["passage"])
    if re.fullmatch("sg:[0-9a-f]{20}@" + pin, fields["Epoch"]):
        ledger["Epoch"] = fields["Epoch"]  # an older commit names its epoch by a hash. It stays as it is
    pair = verify_pair(head, archive(ledger, contract, evidence, report))
    require(report["image"] == revision(image(contract, head, {})) and
            report["suite"] == contract["suite"] and report["runner"] == RUNNER and
            isinstance(report["passed"], list) and report["passed"], "Frozen image mismatch")
    result = dict(pair, contract=contract, evidence=evidence, report=report,
                  contract_pin=pin, approval_pin=fields["Approval"], independently_pinned=approval is not None,
                  tree=git("rev-parse", head + "^{tree}").decode().strip(), status="RECOVERED")
    if rerun:
        observed = execute(contract, head, {})
        require(observed == report, "Rerun differs from the frozen result")
        result.update(status="PASS", rerun=observed, tests=len(observed["passed"]))
    return result


def command(args):
    if args.command == "freeze-suite":
        return dict(runner=RUNNER, suite=freeze(entries(args.commit)))
    if args.command == "exercise":
        contract = parse(args.contract.read_bytes())
        original, candidates, _ = plan(contract, args.pin)
        candidate = candidates[args.candidate]
        data = render(original, contract["files"], candidate["replacements"])
        report = execute(contract, contract["parent"], data)
        return dict(candidate=args.candidate, report=report, run=revision(report))
    return recover(args.commit, args.approval, args.command == "replay")
