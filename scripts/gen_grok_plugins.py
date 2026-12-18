"""Generate the Grok Build plugin files for the B2B servers in DevinoSolutions/mcp-servers.

Grok Build (xai-org/plugin-marketplace) reads a plugin's manifest from
`.grok-plugin/plugin.json` and its MCP servers from `.mcp.json` at the plugin root.
This script writes both for every server folder that has a `.cursor-plugin/plugin.json`
(discovered, not listed, so a new product folder is covered as soon as it exists), so the wording
is never re-typed:

  <server>/.cursor-plugin/plugin.json -> <server>/.grok-plugin/plugin.json
      (name, version, description, author, homepage, repository, license, keywords, logo copied
      unchanged; displayName from install-links.json; privacyPolicyUrl from the README
      "Privacy and support" table)
  <server>/mcp.json                   -> <server>/.mcp.json
      (same URL, with "type": "http" added, the shape Grok Build plugins use for a remote server)

Usage:
  python gen_grok_plugins.py [repo_root]           write the files
  python gen_grok_plugins.py [repo_root] --check   exit 1 if any file is missing or stale, or if a
                                                   server's files disagree with each other
"""
import json
import re
import sys
from pathlib import Path

args = [a for a in sys.argv[1:] if not a.startswith("--")]
CHECK = "--check" in sys.argv[1:]
ROOT = Path(args[0]) if args else Path(__file__).resolve().parents[1]

# Every product folder with a Cursor manifest is a Grok Build plugin. A folder that has an
# mcp.json but no `.cursor-plugin/plugin.json` has no source manifest to copy, so it is reported
# (not silently ignored) and left for someone to add the manifest first.
GROK_SERVERS = sorted(p.parent.parent.name for p in ROOT.glob("*/.cursor-plugin/plugin.json"))
SKIPPED = sorted(p.parent.name for p in ROOT.glob("*/mcp.json") if p.parent.name not in GROK_SERVERS)


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def dump(obj) -> str:
    return json.dumps(obj, indent=2, ensure_ascii=False) + "\n"


readme = (ROOT / "README.md").read_text(encoding="utf-8")
privacy_re = re.compile(r"^\|\s*([^|]+?)\s*\|\s*(https://[^\s|]+)\s*\|", re.M)
privacy_by_display = {m.group(1): m.group(2) for m in privacy_re.finditer(readme)}

install_links = load(ROOT / "install-links.json")
display_by_name = {s["name"]: s["displayName"] for s in install_links["servers"]}

errors = []
expected = {}  # Path -> text
for slug in GROK_SERVERS:
    cursor = load(ROOT / slug / ".cursor-plugin" / "plugin.json")
    mcp = load(ROOT / slug / "mcp.json")["mcpServers"]
    if cursor["name"] != slug:
        errors.append(f"{slug}: .cursor-plugin/plugin.json name is {cursor['name']!r}")
    if list(mcp) != [slug]:
        errors.append(f"{slug}: mcp.json servers {list(mcp)} != [{slug!r}]")
        continue
    display = display_by_name.get(slug)
    privacy = privacy_by_display.get(display)
    if not display or not privacy:
        errors.append(f"{slug}: no displayName in install-links.json or no privacy row in README")
        continue
    if not (ROOT / slug / cursor["logo"]).is_file():
        errors.append(f"{slug}: logo {cursor['logo']} is missing")
    if "skills" in cursor and not (ROOT / slug / "skills").is_dir():
        errors.append(f"{slug}: manifest lists skills but {slug}/skills is missing")

    manifest = {"name": cursor["name"], "displayName": display}
    for key in ("version", "description", "author", "homepage", "repository"):
        manifest[key] = cursor[key]
    manifest["privacyPolicyUrl"] = privacy
    for key in ("license", "keywords", "logo"):
        manifest[key] = cursor[key]
    expected[ROOT / slug / ".grok-plugin" / "plugin.json"] = dump(manifest)

    url = mcp[slug]["url"]
    expected[ROOT / slug / ".mcp.json"] = dump({"mcpServers": {slug: {"type": "http", "url": url}}})

if errors:
    print("\n".join(errors), file=sys.stderr)
    sys.exit(1)

stale = []
for path, text in expected.items():
    if CHECK:
        current = path.read_text(encoding="utf-8") if path.is_file() else None
        if current is None or current.replace("\r\n", "\n") != text:
            stale.append(str(path.relative_to(ROOT)))
    else:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")

if CHECK:
    if stale:
        print("stale or missing (run scripts/gen_grok_plugins.py):\n  " + "\n  ".join(stale), file=sys.stderr)
        sys.exit(1)
    print(f"Grok plugin files OK for {len(GROK_SERVERS)} servers")
else:
    print(f"wrote {len(expected)} files for {len(GROK_SERVERS)} servers")
if SKIPPED:
    print(f"skipped (no .cursor-plugin/plugin.json to copy): {', '.join(SKIPPED)}", file=sys.stderr)
