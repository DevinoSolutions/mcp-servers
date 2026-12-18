"""Generate install-links.json for DevinoSolutions/mcp-servers.

Sources:
  - README.md server table                -> which servers exist (one row each), display name,
                                             description and the exact Cursor / VS Code / Replit /
                                             Kiro one-click links already published (kept
                                             byte-for-byte, same encodings gen_links.py produced)
  - <server>/mcp.json                     -> server name + MCP endpoint (must match the table row)
  - .cursor-plugin/marketplace.json       -> description and homepage, when the server has a Cursor
                                             plugin; otherwise the existing install-links.json entry,
                                             otherwise the table row and the "- Docs:" line of
                                             <server>/README.md (a server that only has Kiro and
                                             Antigravity packages, such as Pubfly, has no Cursor entry)
  - install-links.json (previous run)     -> the hand-maintained links.claudeDirectory and
                                             links.chatgpt values, kept as they are; a new server
                                             starts at "not listed yet"

Usage:
  python gen_install_links.py [repo_root]           write install-links.json
  python gen_install_links.py [repo_root] --check   exit 1 if install-links.json is not what this
                                                    script would write
"""
import base64
import json
import re
import sys
from pathlib import Path
from urllib.parse import quote

args = [a for a in sys.argv[1:] if not a.startswith("--")]
CHECK = "--check" in sys.argv[1:]
ROOT = Path(args[0]) if args else Path(__file__).resolve().parents[1]
REPO = "https://github.com/DevinoSolutions/mcp-servers"

readme = (ROOT / "README.md").read_text(encoding="utf-8")

# One README table row per server: | <img> | [Display](dir) | desc | `endpoint` | one-click links |
row_re = re.compile(
    r"^\|\s*<img[^\n]*\|\s*\[([^\]]+)\]\(([^)]*)\)\s*\|\s*([^\n|]*?)\s*\|\s*`([^`]+)`\s*\|\s*([^\n]+?)\s*\|\s*$",
    re.M,
)
link_re = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")

readme_rows = {}
for m in row_re.finditer(readme):
    display, folder, row_description, endpoint, oneclick = m.groups()
    links = {label: url for label, url in link_re.findall(oneclick)}
    readme_rows[folder] = {"display": display, "description": row_description, "endpoint": endpoint, "links": links}

marketplace = json.loads((ROOT / ".cursor-plugin" / "marketplace.json").read_text(encoding="utf-8"))
cursor_by_name = {p["name"]: p for p in marketplace["plugins"]}

# The previous install-links.json supplies the values that are maintained by hand (Claude directory
# and ChatGPT listing status) and the description/homepage of servers that have no Cursor plugin.
previous_path = ROOT / "install-links.json"
previous = (
    {s["name"]: s for s in json.loads(previous_path.read_text(encoding="utf-8"))["servers"]}
    if previous_path.exists()
    else {}
)
NOT_LISTED = {"url": None, "verified": False, "note": "not listed yet"}


def b64(obj) -> str:
    raw = json.dumps(obj, separators=(",", ":")).encode()
    return base64.b64encode(raw).decode()


def cursor_deeplink(name, url):
    # cursor://anysphere.cursor-deeplink/mcp/install?name=<name>&config=<base64 {"url":...}>
    return f"cursor://anysphere.cursor-deeplink/mcp/install?name={quote(name, safe='')}&config={b64({'url': url})}"


def vscode_deeplink(name, url):
    # vscode:mcp/install?<urlencoded {"name":...,"type":"http","url":...}>
    cfg = json.dumps({"name": name, "type": "http", "url": url}, separators=(",", ":"))
    return f"vscode:mcp/install?{quote(cfg, safe='')}"


def docs_line(folder: str):
    m = re.search(r"^- Docs:\s*(\S+)", (ROOT / folder / "README.md").read_text(encoding="utf-8"), re.M)
    return m.group(1) if m else None


entries = []
for folder in sorted(readme_rows):
    if not (ROOT / folder / "mcp.json").exists():
        sys.exit(f"README table row for {folder} but {folder}/mcp.json does not exist")
    name = folder
    mcp = json.loads((ROOT / folder / "mcp.json").read_text(encoding="utf-8"))["mcpServers"]
    if list(mcp.keys()) != [name]:
        sys.exit(f"{folder}/mcp.json server key {list(mcp)} != folder name {name}")
    mcp_url = mcp[name]["url"]

    cursor = cursor_by_name.get(name)
    old = previous.get(name, {})
    if cursor:
        description, homepage = cursor["description"], cursor.get("homepage")
    elif old:
        description, homepage = old["description"], old.get("homepage")
    else:
        description, homepage = readme_rows[folder]["description"], docs_line(folder)
    old_links = old.get("links", {})

    row = readme_rows.get(folder)
    if row is None:
        sys.exit(f"README has no table row for {folder}")
    if row["endpoint"] != mcp_url:
        sys.exit(f"README endpoint for {folder} ({row['endpoint']}) != mcp.json ({mcp_url})")
    display = row["display"]
    for label in ("Cursor", "VS Code", "Replit", "Kiro"):
        if label not in row["links"]:
            sys.exit(f"README row for {folder} has no {label} link")

    entries.append(
        {
            "name": name,
            "displayName": display,
            "description": description,
            "mcpUrl": mcp_url,
            "docs": f"{REPO}/tree/main/{folder}",
            "homepage": homepage,
            "links": {
                "cursor": row["links"]["Cursor"],
                "cursorDeeplink": cursor_deeplink(name, mcp_url),
                "vscode": row["links"]["VS Code"],
                "vscodeDeeplink": vscode_deeplink(name, mcp_url),
                "kiro": row["links"]["Kiro"],
                "replit": row["links"]["Replit"],
                "claudeDirectory": old_links.get("claudeDirectory", dict(NOT_LISTED)),
                "chatgpt": old_links.get("chatgpt", dict(NOT_LISTED)),
                "antigravityCommand": f"agy plugin install {REPO}/antigravity-plugins/{name}",
                "geminiCliCommand": f"gemini extensions install {REPO}",
                "claudeCodeCommand": f"claude mcp add --transport http {name} {mcp_url}",
                "codexToml": f'[mcp_servers.{name}]\nurl = "{mcp_url}"\n',
                "manualUrl": mcp_url,
            },
        }
    )

# Every server folder that has an mcp.json must have a README row (and so a link set).
missing = sorted(p.parent.name for p in ROOT.glob("*/mcp.json") if p.parent.name not in readme_rows)
if missing:
    sys.exit(f"{missing} have an mcp.json but no README table row")

out = {
    "$comment": "Generated by gen_install_links.py from <server>/mcp.json, .cursor-plugin/marketplace.json and the README table. Edit those sources, not this file.",
    "repository": REPO,
    "badges": f"https://cdn.jsdelivr.net/gh/DevinoSolutions/mcp-servers@main/badges/",
    "servers": entries,
}
text = json.dumps(out, indent=2) + "\n"
target = ROOT / "install-links.json"
if CHECK:
    current = target.read_text(encoding="utf-8") if target.exists() else ""
    if current != text:
        sys.exit("install-links.json is stale: run python scripts/gen_install_links.py")
    print(f"install-links.json OK for {len(entries)} servers")
else:
    target.write_text(text, encoding="utf-8", newline="\n")
    print("wrote install-links.json with", len(entries), "servers")
