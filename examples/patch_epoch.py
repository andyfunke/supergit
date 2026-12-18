"""Run a complete example in a throwaway Git repository. No network or user project writes."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

scripts = Path(__file__).resolve().parents[1] / "skills/supergit/scripts"
sys.path.insert(0, str(scripts))
from supergit.patch import revision, sha


def demo(root):
    def run(*args):
        return subprocess.check_output(args, cwd=root).decode().strip()

    def command(*args):
        return json.loads(run(sys.executable, "-B", scripts / "index.py", *args))

    def freeze(path, data):
        (root / path).write_text(json.dumps(data))
        return path, revision(data)

    run("git", "init", "-q")
    for setting, value in [("user.name", "Demo"), ("user.email", "demo@example.org"),
                           ("commit.gpgsign", "false"), ("core.hooksPath", ".no-hooks")]:
        run("git", "config", setting, value)
    target = root / "delivery"
    target.write_bytes(b"send: ??\n")
    run("git", "add", "delivery")
    run("git", "commit", "-qm", "Capture the starting literal")
    # Finite model only. The reviewer and runner are simulated locally.
    design = b"Deliver P then Q exactly once, preserving the envelope."
    oracle = b"send: PQ\n"
    checks = {"G1": "Both callers required", "G2": "Both covered",
              "G3": "Reject swap and duplicate", "G4": "Exact envelope and sequence",
              "G5": "Recover both callers", "G6": "All alternatives checked",
              "order": "Match independent expected bytes"}
    contract = dict(epoch="delivery-1", parent=run("git", "rev-parse", "HEAD"),
                    design=sha(design), suite=sha(oracle), checks=checks,
                    objective="Minimize encoded length in bytes", budget=4,
                    files={"delivery": dict(start=6, end=8, parts=[["P"], ["P", "Q"]], permute=True)})
    frozen = freeze("contract.json", contract)
    plan = command("plan", *frozen)
    results, winners = {}, {}
    for key, candidate in plan["candidates"].items():
        literal = b"send: " + candidate["replacements"]["delivery"].encode() + b"\n"
        assert sha(literal) == candidate["hashes"]["delivery"]
        passed = literal == oracle
        verdicts = dict(G1=True, G2=set(literal[6:8]) == set(b"PQ"),
                        G3=all(bad != oracle for bad in (b"send: QP\n", b"send: PP\n")),
                        G4=passed, G5=literal[6:8] == b"PQ", G6=plan["exhausted"], order=passed)
        observation = json.dumps([literal.decode(), passed]).encode()
        (root / (key + ".log")).write_bytes(observation)
        receipt = dict(contract=frozen[1], candidate=key, files=candidate["hashes"],
                       checks=verdicts, suite=contract["suite"], run=sha(observation))
        results[key] = dict(checks=verdicts, receipt=revision(receipt), loss=len(literal))
        if all(verdicts.values()):
            winners[key] = literal, receipt
    (key,) = winners
    literal, passage = winners[key]
    evidence = freeze("approval.json", dict(contract=frozen[1], approved=key,
                                             results=results, passage=passage))
    target.write_bytes(literal)
    commit = command("complete", *frozen, *evidence, "-m", "Deliver P then Q")["commit"]
    pair = command("verify-pair", *frozen, *evidence, commit)
    assert pair["receipt"] == passage and pair["candidate"] == key
    print("Verified", commit, repr(literal), "receipt", revision(passage))


if __name__ == "__main__":
    with TemporaryDirectory() as directory:
        demo(Path(directory))
