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
        key = run("scripts/supergit/hashing.py", "key", "demo", "obligation", "export/expired")
        self.assertEqual(json.loads(key)["key"], "demo:a3496f998d659bf8fd3e")

    def test_shared_dependencies(self):
        listing = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
        entries = {item["name"]: item for item in listing["plugins"]}
        for name in ("trismegistus", "triple-hecate"):
            self.assertEqual(entries[name]["dependencies"], [{"name": "supergit", "version": "^1.1.0"}])
            self.assertEqual(entries[name]["source"], {
                "source": "url", "url": f"https://github.com/andyfunke/{name}.git"})
