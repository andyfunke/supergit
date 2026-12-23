"""Build, verify and replay Supergit epochs."""
import argparse
import json
import sys
from pathlib import Path

from . import build, verify
from .hashing import parse, revision


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for operation, help_text in [
        ("plan", "Enumerate constrained patch candidates"),
        ("complete", "Commit an approved patch on the current branch"),
        ("verify-pair", "Recover a passing receipt and its exact Git object"),
    ]:
        cmd = commands.add_parser(operation, help=help_text)
        cmd.add_argument("contract", type=Path)
        cmd.add_argument("pin", help="Trusted contract revision")
        if operation != "plan":
            cmd.add_argument("evidence", type=Path)
            cmd.add_argument("approval", help="Trusted approval revision")
        if operation == "complete":
            cmd.add_argument("-m", "--subject", required=True)
            cmd.add_argument("--chain", action="store_true", help="the parent is the previous station commit")
        if operation == "verify-pair":
            cmd.add_argument("commit")
    for name in ("recover", "replay", "freeze-suite"):
        cmd = commands.add_parser(name, help={"recover": "Verify archived evidence without executing tests",
            "replay": "Execute trusted commit tests in a temporary tree",
            "freeze-suite": "Pin the parent Python unittest suite"}[name])
        cmd.add_argument("commit")
        if name != "freeze-suite":
            cmd.add_argument("--approval", help="Independent expected evidence digest")
    exercise = commands.add_parser("exercise", help="Run the frozen tests on a trusted candidate")
    exercise.add_argument("contract", type=Path)
    exercise.add_argument("pin")
    exercise.add_argument("candidate")
    scan = commands.add_parser("scan")
    for name in ("design", "spec", "source"):
        scan.add_argument(name, type=Path)
    lineage = scan.add_mutually_exclusive_group(required=True)
    lineage.add_argument("--genesis", action="store_true")
    lineage.add_argument("--parent", nargs=2, metavar=("FILE", "DIGEST"))
    for action in ("failed", "cleared", "checked"):
        scan.add_argument("--" + action, action="append", default=[])
    trace = commands.add_parser("trace")
    trace.add_argument("file", type=Path)
    trace.add_argument("digest")
    trace.add_argument("pin")
    trace.add_argument("direction", choices=("up", "down"))
    args = parser.parse_args()
    try:
        if args.command in ("recover", "replay", "freeze-suite", "exercise"):
            from .replay import command
            print(json.dumps(command(args), indent=2, sort_keys=True))
            return 0
        if args.command in ("plan", "complete", "verify-pair"):
            from .patch import run
            outcome = run(args)
            print(json.dumps(outcome, indent=2, sort_keys=True))
            return int(not outcome.get("exhausted", True))
        if args.command == "trace":
            epoch = verify(parse(args.file.read_bytes()), args.digest)
            pending, result = [args.pin], {}
            while pending:
                pin = pending.pop()
                if pin not in result:
                    result[pin] = epoch["nodes"][pin]
                    pending.extend(epoch[args.direction][pin])
            print(json.dumps(result, indent=2))
            return 0
        parent = None
        if args.parent:
            path, digest = args.parent
            parent = verify(parse(Path(path).read_bytes()), digest)
        epoch = build(args.design.read_bytes(), args.spec.read_bytes(),
                      args.source.read_bytes(), str(args.source), parent,
                      args.failed, args.cleared, args.checked)
        print(json.dumps(epoch, indent=2, sort_keys=True))
        print(revision(epoch), file=sys.stderr)
        return int(bool(epoch["issues"]))
    except (ValueError, KeyError, TypeError, IndexError, AttributeError, SyntaxError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    sys.exit(main())
