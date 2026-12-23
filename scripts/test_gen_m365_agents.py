"""Check for the Microsoft 365 Copilot packages in m365-agents/.

  1. `gen_m365_agents.py --check` passes: committed files equal generator output, icons and zips meet the rules.
  2. Every `m365-agents/<slug>/manifest.json` validates against Microsoft's published app manifest v1.30 JSON schema
     (vendored in m365-agents/schema/, from https://developer.microsoft.com/json-schemas/teams/v1.30/MicrosoftTeams.schema.json).
  3. Rules the schema does not state but the store and certification pages do: one agent connector that points at the
     product's MCP URL over HTTPS, the DCR authorization block, a tool file in tools/list shape, ASCII only, unique app ids.
  4. The check can fail: a damaged manifest is rejected by the same validator.

There is no CI workflow in this repository, so this runs by hand or from a pre-push hook:
  pip install jsonschema pillow
  python -m unittest scripts/test_gen_m365_agents.py     (or: python scripts/test_gen_m365_agents.py)
"""
import copy
import json
import re
import subprocess
import sys
import unittest
from pathlib import Path

import jsonschema

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "m365-agents"
GEN = ROOT / "scripts" / "gen_m365_agents.py"
SCHEMA = json.loads((OUT / "schema" / "MicrosoftTeams.v1.30.schema.json").read_text(encoding="utf-8"))
DATA = json.loads((OUT / "products.json").read_text(encoding="utf-8"))
BUILT = [p for p in DATA["products"] if p.get("build", True)]
VALIDATOR = jsonschema.Draft4Validator(SCHEMA)


INSTALL = {s["name"]: s["mcpUrl"] for s in json.loads((ROOT / "install-links.json").read_text(encoding="utf-8"))["servers"]}


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


class M365Agents(unittest.TestCase):
    def test_generator_check(self):
        result = subprocess.run([sys.executable, str(GEN), str(ROOT), "--check"], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_every_built_product_has_a_package(self):
        on_disk = sorted(d.name for d in OUT.iterdir() if d.is_dir() and (d / "manifest.json").exists())
        self.assertEqual(on_disk, sorted(p["slug"] for p in BUILT))

    def test_manifests_match_schema_v1_30(self):
        for p in BUILT:
            with self.subTest(slug=p["slug"]):
                manifest = load(OUT / p["slug"] / "manifest.json")
                errors = [f"{'/'.join(map(str, e.path))}: {e.message[:120]}" for e in VALIDATOR.iter_errors(manifest)]
                self.assertEqual(errors, [])
                self.assertEqual(manifest["manifestVersion"], "1.30")
                self.assertTrue(manifest["$schema"].endswith("/teams/v1.30/MicrosoftTeams.schema.json"))

    def test_connector_and_tool_file(self):
        ids = set()
        for p in BUILT:
            with self.subTest(slug=p["slug"]):
                d = OUT / p["slug"]
                manifest = load(d / "manifest.json")
                ids.add(manifest["id"])
                self.assertEqual(len(manifest["agentConnectors"]), 1)
                server = manifest["agentConnectors"][0]["toolSource"]["remoteMcpServer"]
                self.assertEqual(server["mcpServerUrl"], INSTALL[p["slug"]])
                self.assertTrue(server["mcpServerUrl"].startswith("https://"))
                self.assertEqual(server["authorization"], {"type": "AzureKeyVault", "referenceId": "DCRBasedAuthorization"})
                self.assertEqual(server["mcpToolDescription"], {"file": "mcptools.json"})
                tools = load(d / "mcptools.json")["tools"]
                self.assertTrue(tools)
                for t in tools:
                    self.assertTrue(re.fullmatch(r"[a-z][a-z0-9_]*", t["name"]), t["name"])
                    self.assertTrue(t["description"].strip())
                    self.assertEqual(t["inputSchema"]["type"], "object")
                for name in ("manifest.json", "mcptools.json"):
                    (d / name).read_bytes().decode("ascii")
                self.assertLessEqual(len(manifest["description"]["short"]), 80)
                self.assertLessEqual(len(manifest["description"]["full"]), 4000)
                self.assertNotRegex(manifest["description"]["short"], r"https?://")
        self.assertEqual(len(ids), len(BUILT), "app ids must be unique")

    def test_validator_can_fail(self):
        manifest = load(OUT / "uptimely" / "manifest.json")
        self.assertEqual(list(VALIDATOR.iter_errors(manifest)), [])
        broken = copy.deepcopy(manifest)
        broken["description"]["short"] = "x" * 81
        broken["icons"].pop("outline")
        broken["agentConnectors"][0]["toolSource"]["remoteMcpServer"]["mcpServerUrl"] = "http://insecure.example/mcp"
        paths = {"/".join(map(str, e.path)) for e in VALIDATOR.iter_errors(broken)}
        self.assertIn("description/short", paths)
        self.assertIn("agentConnectors/0/toolSource/remoteMcpServer/mcpServerUrl", paths)
        self.assertTrue(any(p == "icons" or p.startswith("icons") for p in paths))


if __name__ == "__main__":
    unittest.main()
