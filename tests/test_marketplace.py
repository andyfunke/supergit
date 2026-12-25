import json
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/supergit"


class Marketplace(unittest.TestCase):
    def test_manifests(self):
        def read(name):
            return json.loads((ROOT / name).read_text())

        version = re.search(r'^version = "([^"]+)"', (ROOT / "pyproject.toml").read_text(), re.M)[1]
        self.assertIn("# Supergit " + version, (SKILL / "SKILL.md").read_text())
        for marketplace, manifest in [(".claude-plugin", ".claude-plugin"),
                                      (".agents/plugins", ".codex-plugin")]:
            listing = read(marketplace + "/marketplace.json")
            plugin = read(manifest + "/plugin.json")
            entry, = [item for item in listing["plugins"] if item["name"] == "supergit"]
            self.assertEqual(plugin["version"], version)
            self.assertEqual(listing["name"], "supergit")
            self.assertEqual(entry["name"], plugin["name"])
            source = entry["source"]
            self.assertEqual(source if isinstance(source, str) else source["path"], "./")
        self.assertTrue((SKILL / "references/doctrine.md").is_file())

    def test_embedded_scripts(self):
        def run(*args):
            return subprocess.check_output([sys.executable, "-B", *args], cwd=SKILL)

        self.assertIn(b"scan", run("scripts/index.py", "--help"))
        key = run("scripts/supergit/hashing.py", "position", "postmark:e00350097004a0010000")
        self.assertEqual(json.loads(key)["parent"], "postmark:e0035009700400000000")

    def test_shared_dependencies(self):
        listing = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
        entries = {item["name"]: item for item in listing["plugins"]}
        codex = json.loads((ROOT / ".agents/plugins/marketplace.json").read_text())
        plugins = {p["name"]: p for p in codex["plugins"]}
        for name in ("trismegistus", "triple-hecate"):
            path = f"./native/{name}"
            self.assertEqual(entries[name]["source"], path)
            self.assertEqual(plugins[name]["source"], {"source": "local", "path": path})
            package = ROOT / path
            skill = package / "skills" / name
            build = json.loads((package / "build.json").read_text())
            dependency = json.loads((skill / "supergit.json").read_text())
            self.assertEqual(entries[name]["dependencies"], [dependency])
            for client in (".claude-plugin", ".codex-plugin"):
                plugin = json.loads((package / client / "plugin.json").read_text())
                self.assertEqual(plugin["version"], build["version"])
                self.assertEqual(plugin["name"], name)
            self.assertIn("(SUPERGIT.md)", (skill / "SKILL.md").read_text())
            version = build["sources"]["supergit"]["version"]
            self.assertIn("# Supergit " + version, (skill / "SUPERGIT.md").read_text())
            self.assertTrue((skill / "references/doctrine.md").is_file())
            self.assertTrue((skill / "scripts/index.py").is_file())
