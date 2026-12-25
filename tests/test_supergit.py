import copy
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "skills/supergit/scripts"))
from supergit import build, verify
from supergit.hashing import parse, revision


class Epochs(unittest.TestCase):
    def setUp(self):
        self.design = (ROOT / "examples/design.json").read_bytes()
        self.spec = parse((ROOT / "examples/spec.json").read_bytes())
        self.code = (ROOT / "examples/delivery.py").read_bytes()
        self.base = self.run_epoch()

    def run_epoch(self, parent=None, failed=()):
        import json
        return build(self.design, json.dumps(self.spec).encode(), self.code,
                     "examples/delivery.py", parent, failed)

    def test_round_trip(self):
        self.assertFalse(self.base["issues"])
        for node, links in self.base["down"].items():
            for target in links:
                self.assertIn(node, self.base["up"][target])
        self.assertEqual(len(self.base["routes"]), 3)
        self.assertEqual(self.run_epoch(), self.base)

    def test_substitution(self):
        self.spec[1] = self.spec[0]
        bad = self.run_epoch(self.base)
        self.assertIn("missing:resume", bad["issues"])
        self.assertIn("duplicate:compute", bad["issues"])
        self.assertEqual(sorted(bad["recheck"]), ["compute", "join", "resume"])

    def test_repair(self):
        self.spec[1]["rule"] = "Deliver twice."
        bad = self.run_epoch(self.base)
        self.assertIn("drift:resume", bad["issues"])
        self.spec[1]["rule"] = parse(self.design)["resume"]
        fixed = self.run_epoch(bad)
        self.assertEqual(fixed["recheck"], ["join", "resume"])
        self.assertFalse(fixed["issues"])
        self.assertEqual(fixed["parent"], revision(bad))
        self.assertEqual(fixed["epoch"], 2)

    def test_stale(self):
        self.code = self.code.replace(b" == ", b" != ", 1)
        self.assertEqual(self.run_epoch(self.base)["recheck"], ["join"])
        self.code += b"\ndef fulfilled(): pass\n"
        self.assertIn("ambiguous:join", self.run_epoch(self.base)["issues"])

    def test_counterexample(self):
        bad = self.run_epoch(self.base, ["resume"])
        self.assertEqual(bad["recheck"], ["join", "resume"])
        self.assertIn("failed:resume", self.run_epoch(bad)["issues"])

    def test_anchor(self):
        altered = copy.deepcopy(self.base)
        altered["epoch"] = 6
        with self.assertRaises(ValueError):
            verify(altered, revision(self.base))
        self.design += b" "
        with self.assertRaises(ValueError):
            self.run_epoch(self.base)

    def test_parser(self):
        for data in [b'{"a":0,"a":1}', b'NaN', b'1.2']:
            with self.assertRaises(ValueError):
                parse(data)

    def test_shared_ast_and_move(self):
        routes = self.base["routes"]
        target = routes["resume"]["ast"]
        self.assertEqual(target, routes["compute"]["ast"])
        self.assertEqual(set(self.base["up"][target]),
                         {routes[k]["spec"] for k in ("compute", "resume")})
        self.code = b"# shifted\n" + self.code
        moved = self.run_epoch(self.base)
        self.assertEqual(moved["recheck"], [])
        self.assertNotEqual(target, moved["routes"]["resume"]["ast"])
        self.assertEqual(target.split("@")[0], moved["routes"]["resume"]["ast"].split("@")[0])

    def test_cycle_and_clear(self):
        self.spec[0]["requires"] = ["join"]
        bad = self.run_epoch(self.base, ["join"])
        self.assertEqual(bad["recheck"], ["compute", "join", "resume"])
        import json
        fixed = build(self.design, json.dumps(self.spec).encode(), self.code,
                      "examples/delivery.py", bad, cleared=["join"])
        self.assertEqual(fixed["recheck"], bad["recheck"])
        self.assertFalse(fixed["issues"])

    def test_orphan_and_missing_target(self):
        self.spec[0]["symbol"] = "unknown"
        self.spec.append(dict(self.spec[0], id="bonus"))
        result = self.run_epoch(self.base)
        self.assertIn("orphan:bonus", result["issues"])
        self.assertIn("unresolved:compute", result["issues"])

    def test_position_key(self):
        from supergit.hashing import child, position
        found = position("postmark:e00350097004a0010000")
        self.assertEqual(found["path"], [("epoch", 3), ("step", 9), ("test", 4), ("attempt", 1)])
        self.assertEqual(child(found["parent"], "attempt", 1), found["key"])
        with self.assertRaises(ValueError):
            position("demo:a3496f998d659bf8fd3e")

    def test_pending_is_not_silently_discharged(self):
        import json
        next_epoch = self.run_epoch(self.base)
        self.assertEqual(next_epoch["pending"], ["compute", "join", "resume"])
        args = self.design, json.dumps(self.spec).encode(), self.code, "examples/delivery.py"
        reviewed = build(*args, next_epoch, checked=["compute"])
        self.assertEqual(reviewed["pending"], ["join", "resume"])
        with self.assertRaises(ValueError):
            build(*args, next_epoch, failed=["compute"], checked=["resume"])

    def test_cli_continuation(self):
        import subprocess
        import tempfile

        def run(*args):
            return subprocess.run([sys.executable, "-B", "-m", "supergit", *args],
                                  cwd=ROOT / "skills/supergit/scripts",
                                  capture_output=True)

        scan = ["scan", *(ROOT / "examples" / path for path in
                          ("design.json", "spec.json", "delivery.py"))]
        first = run(*scan, "--genesis")
        self.assertEqual(first.returncode, 0, first.stderr)
        with tempfile.TemporaryDirectory() as folder:
            snapshot = Path(folder) / "epoch.json"
            snapshot.write_bytes(first.stdout)
            digest = first.stderr.decode().strip()
            self.assertEqual(run(*scan, "--parent", snapshot, "0"*64).returncode, 2)
            second = run(*scan, "--parent", snapshot, digest, "--failed", "resume")
            self.assertEqual(second.returncode, 1, second.stderr)
            self.assertEqual(parse(second.stdout)["recheck"], ["join", "resume"])
            route = parse(first.stdout)["routes"]["resume"]
            trace = run("trace", snapshot, digest, route["ast"], "up")
            self.assertIn(route["design"], parse(trace.stdout))
