"""Finite patch search. Only immutable parent slices and approved alternatives enter a candidate."""
import hashlib
import json
import itertools
import re
import subprocess

from .hashing import mint, parse, revision

GATES = {"G" + str(i) for i in range(1, 7)}


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def digest(value):
    return isinstance(value, str) and re.fullmatch("[a-f0-9]{64}", value)


def git(*args, **kwargs):
    result = subprocess.run(["git", "--no-replace-objects", "--literal-pathspecs", *args],
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE, **kwargs)
    require(result.returncode == 0, result.stderr.decode(errors="replace") or "Git failed")
    return result.stdout


def validate(contract, pin):
    require(revision(contract) == pin, "Contract changed")
    if "runner" in contract:
        require(contract["runner"] == "python-unittest-v1" and
                not any(p.startswith("tests/") for p in contract["files"]), "Invalid runner or test edit")
    require(set(contract) - {"runner"} == {"epoch", "parent", "design", "suite", "checks", "objective", "budget", "files"},
            "Invalid patch contract")
    require(re.fullmatch(r"[a-z0-9][a-z0-9._-]*", contract["epoch"]), "Invalid epoch")
    require(re.fullmatch(r"[a-f0-9]{40}|[a-f0-9]{64}", contract["parent"]), "Use full Git parent")
    require(digest(contract["design"]), "Missing original design receipt")
    require(digest(contract["suite"]), "Missing frozen test suite")
    checks = contract["checks"]
    require(isinstance(checks, dict) and GATES < checks.keys() and
            all(k and isinstance(v, str) and v.strip() for k, v in checks.items()),
            "Define G1 through G6 and at least one behavioral check")
    require(isinstance(contract["objective"], str) and contract["objective"].strip(),
            "Missing integer loss definition")
    require(type(contract["budget"]) is int and contract["budget"] > 0, "Invalid budget")
    require(isinstance(contract["files"], dict) and contract["files"], "Empty write zone")
    for path, zone in contract["files"].items():
        require(all(re.fullmatch(r"[a-zA-Z0-9_. -]+", part) and
                    part.lower() not in (".", "..", ".git") for part in path.split("/")),
                "Invalid repository-relative path")
        require(set(zone) == {"start", "end", "parts", "permute"}, "Invalid zone")
        parts = zone["parts"]
        require(type(zone["permute"]) is bool and isinstance(parts, list) and parts and
                all(isinstance(p, list) and p and all(isinstance(s, str) for s in p) for p in parts),
                "Supply nonempty arrays of literal UTF-8 alternatives")
        require(type(zone["start"]) is int and type(zone["end"]) is int and
                0 <= zone["start"] <= zone["end"], "Invalid byte range")


def baseline(contract):
    result = {}
    for path, zone in contract["files"].items():
        row = git("ls-tree", "-z", contract["parent"], "--", path)
        require(row.startswith((b"100644 blob ", b"100755 blob ")) and
                row.split(b"\t", 1)[1] == path.encode() + b"\0", "Expected a tracked regular file")
        data = git("cat-file", "blob", row.split(b"\t")[0].split()[2].decode())
        require(zone["end"] <= len(data), "Range exceeds parent file")
        result[path] = data
    return result


def choices(files, names, index=0):
    if index == len(names):
        yield {}
        return
    path = names[index]
    parts = files[path]["parts"]
    indices = range(len(parts))
    orders = itertools.permutations(indices) if files[path]["permute"] else [indices]
    for order in orders:
        for values in itertools.product(*(parts[i] for i in order)):
            for rest in choices(files, names, index + 1):
                yield {path: "".join(values), **rest}


def plan(contract, pin):
    require(git("rev-parse", "--show-prefix").strip() == b"", "Run at the repository root")
    validate(contract, pin)
    original = baseline(contract)
    files = contract["files"]
    candidates = {}
    attempts = 0
    for replacements in choices(files, sorted(files)):
        if attempts == contract["budget"]:
            return original, candidates, False
        attempts += 1
        output = render(original, files, replacements)
        hashes = {path: sha(data) for path, data in output.items()}
        key = revision({"contract": pin, "files": hashes})
        candidates[key] = dict(replacements=replacements, hashes=hashes)
    return original, candidates, True


def render(original, files, replacements):
    return {p: data[:files[p]["start"]] + replacements[p].encode() + data[files[p]["end"]:]
            for p, data in original.items()}


def choose(contract, pin, candidates, complete, evidence, approval):
    require(complete, "Budget exhausted with unexplored alternatives")
    require(revision(evidence) == approval and set(evidence) == {"contract", "results", "approved", "passage"}
            and evidence["contract"] == pin, "Unverified approval or wrong contract")
    results = evidence["results"]
    require(isinstance(results, dict) and results.keys() == candidates.keys(), "Incomplete coverage")
    eligible = []
    for key, result in results.items():
        require(set(result) == {"checks", "receipt", "loss"} and digest(result["receipt"]),
                "Invalid observation receipt")
        checks = result["checks"]
        require(isinstance(checks, dict) and checks.keys() == contract["checks"].keys()
                and all(type(value) is bool for value in checks.values()), "Incomplete checks")
        if all(checks.values()):
            require(type(result["loss"]) is int and result["loss"] >= 0, "Invalid loss")
            eligible.append((result["loss"], key))
    require(eligible, "No candidate fulfills the contract")
    loss, key = min(eligible)
    require(evidence["approved"] == key, "Approval does not match the best feasible candidate")
    receipt = evidence["passage"]
    require(revision(receipt) == results[key]["receipt"], "Receipt digest mismatch")
    verify_receipt(receipt, pin, key, candidates[key]["hashes"], contract["checks"], contract["suite"])
    return key, loss


def verify_receipt(receipt, pin, key, hashes, checks, suite):
    require(set(receipt) == {"contract", "candidate", "files", "checks", "suite", "run"}
            and receipt["contract"] == pin and receipt["candidate"] == key
            and receipt["files"] == hashes and receipt["suite"] == suite
            and digest(receipt["run"]), "Receipt refers to a different object, suite or contract")
    require(isinstance(receipt["checks"], dict) and receipt["checks"].keys() == checks.keys()
            and GATES < checks.keys() and all(v is True for v in receipt["checks"].values()),
            "Missing passing evidence")


def read_ledger(head):
    """Recover the receipt and reconstruct its object from Git, without a checkout."""
    require(re.fullmatch(r"[a-f0-9]{40}|[a-f0-9]{64}", head), "Use a full commit ID")
    message = git("cat-file", "commit", head).partition(b"\n\n")[2].decode()
    fields = {}
    for line in message.splitlines():
        if line.startswith("Supergit-"):
            name, value = line[9:].split(": ", 1)
            require(name not in fields, "Duplicate ledger entry")
            fields[name] = value
    return fields


def verify_pair(head, expected):
    fields = read_ledger(head)
    require(fields == expected, "Ledger does not match the trusted contract and approval")
    parent = git("show", "-s", "--format=%P", head).decode().strip()
    require(parent == fields["Parent"], "Wrong parent")
    receipt = parse(fields["Passage"].encode())
    require(revision(receipt) == fields["Receipt"], "Damaged receipt")
    require(digest(fields["Contract"]) and digest(receipt["suite"]), "Invalid pins")
    files = receipt["files"]
    require(isinstance(files, dict) and files, "No object")
    changed = set(git("diff-tree", "--no-renames", "-r", "--name-only", "-z",
                      parent, head).decode().split("\0")[:-1])
    require(changed and changed <= files.keys(), "Unreceipted changes")
    hashes = {}
    for path in files:
        before = git("ls-tree", "-z", parent, "--", path)
        after = git("ls-tree", "-z", head, "--", path)
        require(before.startswith((b"100644 blob ", b"100755 blob ")) and
                after.startswith(before[:12]) and after.split(b"\t", 1)[1] == path.encode() + b"\0",
                "Missing object or changed mode")
        hashes[path] = sha(git("cat-file", "blob", after.split(b"\t")[0].split()[2].decode()))
    key = revision({"contract": fields["Contract"], "files": hashes})
    require(key == fields["Candidate"], "Git bytes differ from the tested object")
    verify_receipt(receipt, fields["Contract"], key, hashes, receipt["checks"], receipt["suite"])
    return {"commit": head, "receipt": receipt, "candidate": key}


def make_ledger(contract, pin, approval, key, loss, receipt):
    return {
        "Epoch": mint("sg", "epoch", contract["epoch"])["key"] + "@" + pin,
        "Parent": contract["parent"], "Design": contract["design"], "Contract": pin,
        "Candidate": key, "Approval": approval, "Loss": str(loss),
        "Receipt": revision(receipt),
        "Passage": json.dumps(receipt, ensure_ascii=True, sort_keys=True, separators=(",", ":"))
    }


def commit(contract, original, output, subject, ledger):
    """Use the ordinary Git index, hooks, identity and signing policy."""
    from pathlib import Path

    parent = contract["parent"]
    require(git("rev-parse", "--show-prefix").strip() == b"", "Run at the repository root")
    require(git("rev-parse", "HEAD").decode().strip() == parent, "Parent changed")
    require(not subject.startswith("Supergit-"), "Reserved subject")
    require(git("symbolic-ref", "-q", "HEAD").startswith(b"refs/heads/"), "No current branch")
    require(subject.strip() and len(subject.splitlines()) == 1, "Supply a one-line commit subject")
    require(output != original, "No patch to commit")
    paths = sorted(output)
    require(not git("diff", "--cached", "--name-only", parent, "--", *paths),
            "Unstage the designated files before completion")
    for path in paths:
        file = Path(path)
        require(not any(p.is_symlink() for p in [file, *file.parents]) and file.is_file(),
                "Expected a regular file without symlink traversal")
        require(file.read_bytes() == output[path], "Unapproved working bytes in " + path)
        mode = git("ls-tree", "-z", parent, "--", path).split()[0]
        require(bool(file.stat().st_mode & 0o100) == (mode == b"100755"), "Mode changed")
        oid = git("hash-object", "--no-filters", "--", path).strip()
        require(git("hash-object", "--", path).strip() == oid, "Git filter would change bytes")
    trailers = "\n".join("Supergit-" + name + ": " + value for name, value in ledger.items())
    require(git("rev-parse", "HEAD").decode().strip() == parent, "Parent changed")
    git("commit", "--only", "--cleanup=verbatim", "-F", "-", "--", *paths,
        input=(subject + "\n\n" + trailers + "\n").encode())
    head = git("rev-parse", "HEAD").decode().strip()
    try:
        if "Replay" in ledger:
            from .replay import recover
            recover(head, ledger["Approval"])
        else:
            verify_pair(head, ledger)
    except (ValueError, KeyError, TypeError, IndexError) as exc:
        raise ValueError(f"Commit {head} needs inspection. Do not retry or promote. {exc}") from exc
    return {"commit": head, "ledger": ledger}


def run(args):
    contract = parse(args.contract.read_bytes())
    original, candidates, complete = plan(contract, args.pin)
    if args.command == "plan":
        return {"contract": args.pin, "exhausted": complete, "candidates": candidates}
    evidence = parse(args.evidence.read_bytes())
    key, loss = choose(contract, args.pin, candidates, complete, evidence, args.approval)
    ledger = make_ledger(contract, args.pin, args.approval, key, loss, evidence["passage"])
    if args.command == "verify-pair":
        if "runner" in contract:
            from .replay import recover
            return recover(args.commit, args.approval)
        return verify_pair(args.commit, ledger)
    output = render(original, contract["files"], candidates[key]["replacements"])
    if "runner" in contract:
        require(git("rev-parse", "HEAD").decode().strip() == contract["parent"], "Parent changed")
        from .replay import archive, execute
        ledger = archive(ledger, contract, evidence, execute(contract, contract["parent"], output))
    return commit(contract, original, output, args.subject, ledger)
