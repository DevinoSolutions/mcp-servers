"""Self-test for check_packages.py: break a copy of the tree and prove the check goes red.

Each case copies the repository once, damages one file the way a real edit could, runs
`scripts/check_packages.py` on the copy and expects a non-zero exit with the named rule failing
more often than it did on the undamaged copy. Comparing with the undamaged copy keeps a case
meaningful when the tree itself has an unrelated defect.

Run: python -m unittest scripts/test_check_packages.py   (or: python scripts/test_check_packages.py)
"""
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHECK = ROOT / "scripts" / "check_packages.py"
NL = chr(10)
BOM = chr(0xFEFF)
SKILL = NL.join(["---", "name: checking-caly-stats", "description: Reads Caly stats.", "---", "", "# Caly", ""])
FAIL_LINE = re.compile(r"^FAIL (\S+) \((\d+)\)$", re.M)


def run_check(tree):
    result = subprocess.run([sys.executable, "-I", str(CHECK), str(tree)], capture_output=True, text=True)
    counts = {rule: int(n) for rule, n in FAIL_LINE.findall(result.stdout)}
    return result.returncode, counts, result.stdout


class CheckPackages(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.tree = Path(cls.tmp.name) / "tree"
        shutil.copytree(ROOT, cls.tree, ignore=shutil.ignore_patterns(".git", "__pycache__"))
        cls.baseline_code, cls.baseline, _ = run_check(cls.tree)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def setUp(self):
        self.undo = []  # (path, original text or None when the file did not exist)

    def tearDown(self):
        for path, original in reversed(self.undo):
            if original is None:
                if path.is_dir():
                    shutil.rmtree(path)
                elif path.exists():
                    path.unlink()
            else:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(original, encoding="utf-8", newline="")

    # -- helpers ---------------------------------------------------------------------------
    def path(self, relative):
        return self.tree / relative

    def edit(self, relative, change):
        path = self.path(relative)
        original = path.read_text(encoding="utf-8")
        self.undo.append((path, original))
        path.write_text(change(original), encoding="utf-8", newline="")

    def edit_json(self, relative, change):
        def apply(text):
            data = json.loads(text)
            change(data)
            return json.dumps(data, indent=2, ensure_ascii=False) + "\n"
        self.edit(relative, apply)

    def remove(self, relative):
        path = self.path(relative)
        self.undo.append((path, path.read_text(encoding="utf-8")))
        path.unlink()

    def add(self, relative, text):
        path = self.path(relative)
        self.undo.append((path, None))
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="")

    def copy_dir(self, source, target):
        self.undo.append((self.path(target), None))
        shutil.copytree(self.path(source), self.path(target))

    def assert_fails(self, rule):
        code, counts, out = run_check(self.tree)
        self.assertEqual(code, 1, f"expected exit 1, got {code}\n{out}")
        self.assertGreater(counts.get(rule, 0), self.baseline.get(rule, 0),
                           f"rule {rule!r} did not fail more than on the undamaged tree\n{out}")

    def assert_no_new_failures(self):
        code, counts, out = run_check(self.tree)
        for rule, n in counts.items():
            self.assertLessEqual(n, self.baseline.get(rule, 0), f"new failures in {rule!r}\n{out}")

    # -- the cases -------------------------------------------------------------------------
    def test_a_stale_grok_file_fails_the_generator_rule(self):
        self.edit_json("caly/.grok-plugin/plugin.json", lambda d: d.update(description=d["description"] + " (edited)"))
        self.assert_fails("generator-fresh")

    def test_a_missing_grok_mcp_file_fails_the_generator_rule(self):
        self.remove("dodomain/.mcp.json")
        self.assert_fails("generator-fresh")

    def test_invalid_json_in_a_manifest_fails(self):
        self.edit("copilot-plugins/caly/plugin.json", lambda text: text[: len(text) // 2])
        self.assert_fails("json-valid")

    def test_invalid_json_in_the_marketplace_fails(self):
        self.edit(".github/plugin/marketplace.json", lambda text: text.replace('"plugins": [', '"plugins": [,', 1))
        self.assert_fails("json-valid")

    def test_a_missing_antigravity_field_fails(self):
        self.edit_json("antigravity-plugins/caly/plugin.json", lambda d: d.pop("license"))
        self.assert_fails("required-fields")

    def test_an_empty_copilot_field_fails(self):
        self.edit_json("copilot-plugins/caly/plugin.json", lambda d: d.update(homepage=""))
        self.assert_fails("required-fields")

    def test_a_marketplace_entry_for_a_missing_folder_fails(self):
        entry = {"name": "ghost", "description": "x", "version": "1.0.0", "source": "copilot-plugins/ghost"}
        self.edit_json(".github/plugin/marketplace.json", lambda d: d["plugins"].append(entry))
        self.assert_fails("marketplace")

    def test_a_copilot_folder_without_a_marketplace_entry_fails(self):
        self.edit_json(".github/plugin/marketplace.json",
                       lambda d: d.update(plugins=[p for p in d["plugins"] if p["name"] != "caly"]))
        self.assert_fails("marketplace")

    def test_a_marketplace_version_that_differs_from_the_plugin_fails(self):
        def bump(d):
            next(p for p in d["plugins"] if p["name"] == "caly")["version"] = "9.9.9"
        self.edit_json(".github/plugin/marketplace.json", bump)
        self.assert_fails("marketplace")

    def test_a_package_folder_without_a_product_fails(self):
        self.copy_dir("antigravity-plugins/caly", "antigravity-plugins/ghost")
        self.assert_fails("orphan-package")

    def test_a_different_url_in_the_antigravity_package_fails(self):
        self.edit_json("antigravity-plugins/caly/mcp_config.json",
                       lambda d: d["mcpServers"]["caly"].update(serverUrl="https://example.invalid/mcp"))
        self.assert_fails("mcp-url")

    def test_a_different_url_in_the_copilot_package_fails(self):
        self.edit_json("copilot-plugins/caly/mcp.json",
                       lambda d: d["mcpServers"]["caly"].update(url="https://example.invalid/mcp"))
        self.assert_fails("mcp-url")

    def test_a_different_url_in_install_links_fails(self):
        def change(d):
            next(s for s in d["servers"] if s["name"] == "caly")["mcpUrl"] = "https://example.invalid/mcp"
        self.edit_json("install-links.json", change)
        self.assert_fails("mcp-url")

    def test_a_skill_without_a_description_fails(self):
        self.edit("antigravity-plugins/caly/skills/booking-meetings/SKILL.md",
                  lambda text: re.sub(r"^description:.*\n", "", text, count=1, flags=re.M))
        self.assert_fails("skill-frontmatter")

    def test_a_skill_whose_name_differs_from_its_folder_fails(self):
        self.edit("antigravity-plugins/caly/skills/booking-meetings/SKILL.md",
                  lambda text: text.replace("name: booking-meetings", "name: booking-meeting", 1))
        self.assert_fails("skill-frontmatter")

    def test_a_skill_without_frontmatter_fails(self):
        self.edit("antigravity-plugins/caly/skills/booking-meetings/SKILL.md",
                  lambda text: text.split("---", 2)[2].lstrip())
        self.assert_fails("skill-frontmatter")

    def test_a_valid_new_skill_folder_adds_no_failure(self):
        # A hand-written product (caly) gains a skill; the copilot generator would reject an extra
        # skill for a product it generates, so this stays in antigravity-plugins/.
        self.add("antigravity-plugins/caly/skills/checking-caly-stats/SKILL.md", SKILL)
        self.assert_no_new_failures()

    def test_a_skill_file_with_a_byte_order_mark_is_read_not_rejected(self):
        self.add("antigravity-plugins/caly/skills/checking-caly-stats/SKILL.md", BOM + SKILL)
        self.assert_no_new_failures()

    def test_a_stale_but_valid_generated_copilot_file_fails_the_generator_rule(self):
        self.edit_json("copilot-plugins/bioflow/plugin.json", lambda d: d.update(description=d["description"] + " (edited)"))
        self.assert_fails("generator-fresh")

    def test_a_readme_endpoint_that_differs_from_mcp_json_fails(self):
        self.edit("README.md", lambda text: text.replace("`https://mcp.trycaly.com/mcp`", "`https://example.invalid/mcp`", 1))
        self.assert_fails("mcp-url")

    def test_a_different_url_in_the_grok_mcp_file_fails(self):
        self.edit_json("caly/.mcp.json", lambda d: d["mcpServers"]["caly"].update(url="https://example.invalid/mcp"))
        self.assert_fails("mcp-url")

    def test_a_different_url_in_the_agent_plugins_package_fails(self):
        self.edit_json("agent-plugins/caly/mcp.json", lambda d: d["mcpServers"]["caly"].update(url="https://example.invalid/mcp"))
        self.assert_fails("mcp-url")

    def test_a_product_readme_without_its_kiro_line_fails(self):
        self.edit("caly/README.md", lambda text: re.sub(r"^\*\*Kiro:\*\*[^\n]*\n\n", "", text, count=1, flags=re.M))
        self.assert_fails("mcp-url")

    def test_a_kiro_link_for_another_endpoint_fails(self):
        self.edit("caly/README.md", lambda text: re.sub(r"(?m)^(\*\*Kiro:\*\*.*)mcp\.trycaly\.com", r"\1example.invalid", text, count=1))
        self.assert_fails("mcp-url")

    def test_every_product_readme_kiro_link_decodes_to_its_server(self):
        # kiro.dev/docs/mcp/share/: ?name=<server>&config=<urlencoded {"url","disabled","autoApprove"}>
        from urllib.parse import parse_qs, urlparse
        products = sorted(p.parent for p in ROOT.glob("*/mcp.json"))
        self.assertGreater(len(products), 0)
        for folder in products:
            (name, server), = json.loads((folder / "mcp.json").read_text(encoding="utf-8"))["mcpServers"].items()
            links = re.findall(r"^\*\*Kiro:\*\* \[[^\]]+\]\((\S+?)\)$", (folder / "README.md").read_text(encoding="utf-8"), re.M)
            self.assertEqual(len(links), 1, folder.name)
            query = parse_qs(urlparse(links[0]).query)
            self.assertTrue(links[0].startswith("https://kiro.dev/launch/mcp/add?"), folder.name)
            self.assertEqual(query["name"], [name], folder.name)
            self.assertEqual(json.loads(query["config"][0]), {"url": server["url"], "disabled": False, "autoApprove": []}, folder.name)

    def test_a_duplicate_json_key_fails(self):
        self.edit("copilot-plugins/caly/plugin.json",
                  lambda text: text.replace('"license": "MIT",', '"license": "MIT",' + NL + '  "license": "GPL",', 1))
        self.assert_fails("json-valid")

    def test_a_package_folder_in_agent_plugins_without_a_product_fails(self):
        self.copy_dir("agent-plugins/caly", "agent-plugins/ghost")
        self.assert_fails("orphan-package")


if __name__ == "__main__":
    unittest.main(verbosity=2)
