"""Generate the GitHub Copilot CLI plugin packages for the remaining products in DevinoSolutions/mcp-servers.

`copilot-plugins/<server>` is a Copilot CLI plugin (the format is described at
https://docs.github.com/en/copilot/reference/plugin-and-marketplace-reference) and
`.github/plugin/marketplace.json` (marketplace name `devino`) lists them. The packages for GetItDone,
Caly, SuperBooks, Postify, SnapVisor, Uptimely, upAPI, Notifly, Sendly and doDomain were written by hand;
this script writes the packages for the other ten products from files that already exist in the repo, so
the wording is never re-typed:

  <server>/mcp.json                          -> copilot-plugins/<server>/mcp.json (same URL, with
                                                "type": "streamable-http", the shape the hand-written
                                                packages use)
  <server>/README.md                         -> description (first paragraph), product URL ("- Product:"),
                                                "How the tools appear" and "Links" sections, copied unchanged
  <server>/.cursor-plugin/plugin.json        -> version and keywords (a server without a Cursor plugin, such
     or antigravity-plugins/<server>/plugin.json    as Pubfly, falls back to its Antigravity manifest; the
                                                "antigravity" keyword is dropped)
  <server>/skills/*/SKILL.md                 -> copilot-plugins/<server>/skills/*/SKILL.md (a server without
     or antigravity-plugins/<server>/skills/...     its own skills folder, such as SafeMeet and Marka, uses its
                                                Antigravity skills), with only the "No `<server>` tools at all"
                                                bullet reworded for Copilot CLI, as in the hand-written packages
  .github/plugin/marketplace.json            -> one entry per generated package (name, description, version,
                                                source), kept sorted by name next to the hand-written ones

Usage:
  python gen_copilot_plugins.py [repo_root]           write the files
  python gen_copilot_plugins.py [repo_root] --check   exit 1 if any file is missing or stale
"""
import json
import re
import sys
from pathlib import Path

args = [a for a in sys.argv[1:] if not a.startswith("--")]
CHECK = "--check" in sys.argv[1:]
ROOT = Path(args[0]) if args else Path(__file__).resolve().parents[1]

# Products whose copilot-plugins package is generated here. The other ten are hand-written and untouched.
# Servers whose authorize endpoint accepts the `prompt=consent select_account` that Copilot CLI sends, so
# `/mcp auth <slug>` completes. Checked against production on 2026-12-18: only Marka; on 2026-12-19 the other nine generated products pass too. Add a slug here once its
# server is fixed; the `/mcp auth` sentences then return in that product's README and skills.
MCP_AUTH_OK = {"marka", "bioflow", "demofy", "pubfly", "safemeet", "shorty", "statify", "unotes", "videofy", "voicelabs"}

SERVERS = ["bioflow", "demofy", "marka", "pubfly", "safemeet", "shorty", "statify", "unotes", "videofy", "voicelabs"]


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def dump(obj) -> str:
    return json.dumps(obj, indent=2, ensure_ascii=False) + "\n"


def lf(text: str) -> str:
    return text.replace("\r\n", "\n")


install_links = load(ROOT / "install-links.json")
display_by_name = {s["name"]: s["displayName"] for s in install_links["servers"]}

expected = {}  # Path -> text
errors = []
marketplace_entries = {}

for slug in SERVERS:
    display = display_by_name[slug]
    readme = lf((ROOT / slug / "README.md").read_text(encoding="utf-8"))
    mcp = load(ROOT / slug / "mcp.json")["mcpServers"]
    if list(mcp) != [slug]:
        errors.append(f"{slug}: mcp.json servers {list(mcp)} != [{slug!r}]")
        continue
    url = mcp[slug]["url"]

    # README pieces
    head = readme.split("\n## ", 1)[0]
    paragraphs = [p.strip() for p in head.split("\n\n")[1:] if p.strip() and not p.startswith(("![", "- "))]
    description = paragraphs[0]
    product = re.search(r"^- Product:\s*(\S+)", readme, re.M).group(1)
    how = readme.split("## How the tools appear", 1)[1].split("\n## ", 1)[0].strip()
    links = readme.split("## Links", 1)[1].strip().split("\n\n")[0].strip()

    # Manifest pieces
    cursor_manifest = ROOT / slug / ".cursor-plugin" / "plugin.json"
    antigravity_manifest = ROOT / "antigravity-plugins" / slug / "plugin.json"
    manifest = load(cursor_manifest if cursor_manifest.exists() else antigravity_manifest)
    keywords = [k for k in manifest["keywords"] if k != "antigravity"]
    version = manifest["version"]

    # Skills
    skills_dir = ROOT / slug / "skills"
    if not skills_dir.exists():
        skills_dir = ROOT / "antigravity-plugins" / slug / "skills"
    skills = []  # (name, first sentence of description, text)
    if skills_dir.exists():
        for f in sorted(skills_dir.glob("*/SKILL.md")):
            text = lf(f.read_text(encoding="utf-8"))
            bullet = re.compile(
                r"^- \*\*No `" + re.escape(slug) + r"` tools at all:\*\*.*$", re.M
            )
            if len(bullet.findall(text)) != 1:
                errors.append(f"{f.relative_to(ROOT)}: expected one 'No `{slug}` tools at all' bullet")
                continue
            again = f" (run `/mcp auth {slug}` to sign in again)" if slug in MCP_AUTH_OK else ""
            text = bullet.sub(
                f"- **No `{slug}` tools at all:** {display} is not connected yet. Install the {display} plugin "
                f"for Copilot CLI, which adds the server; it signs in with OAuth on first use{again}.",
                text,
            )
            desc = re.search(r'^description:\s*"(.*)"\s*$', text, re.M).group(1)
            first = re.split(r"(?<=\.)\s+Use when", desc, maxsplit=1)[0].strip()
            skills.append((f.parent.name, first, text))

    pkg = ROOT / "copilot-plugins" / slug
    expected[pkg / "plugin.json"] = dump(
        {
            "$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
            "name": slug,
            "version": version,
            "description": description,
            "author": {"name": "Devino Solutions", "url": "https://devino.ca"},
            "homepage": product,
            "repository": "https://github.com/DevinoSolutions/mcp-servers",
            "license": "MIT",
            "keywords": keywords,
        }
    )
    expected[pkg / "mcp.json"] = dump(
        {
            "$schema": "https://agent-plugins.org/schemas/1.0.0/mcp.schema.json",
            "mcpServers": {slug: {"type": "streamable-http", "url": url}},
        }
    )
    for name, _, text in skills:
        expected[pkg / "skills" / name / "SKILL.md"] = text

    host = re.match(r"https://([^/]+)/", url).group(1)
    skill_line = f", plus {len(skills)} skills for common tasks" if skills else ""
    out = [
        f"# {display} plugin for GitHub Copilot CLI",
        "",
        description,
        "",
        f"The plugin adds the hosted {display} MCP server (`{url}`, Streamable HTTP) to Copilot CLI{skill_line}. "
        "Nothing runs locally and there is no API key to configure.",
        "",
        "## Requirements",
        "",
        "- GitHub Copilot CLI.",
        f"- A {display} account ({product}). {display} is a hosted service run by Devino Solutions, which also "
        "maintains this plugin.",
        "",
        "## Setup",
        "",
        "1. Add the Devino marketplace once, then install the plugin:",
        "",
        "   ```shell",
        "   copilot plugin marketplace add DevinoSolutions/mcp-servers",
        f"   copilot plugin install {slug}@devino",
        "   ```",
        "",
        f"   Or straight from this repository: `copilot plugin install DevinoSolutions/mcp-servers:copilot-plugins/{slug}`.",
        "",
        f"2. Start Copilot CLI and ask for something that uses {display}. The first call opens a browser window on the "
        f"{display} sign-in and consent screen (OAuth 2.1 with PKCE and dynamic client registration), where you choose "
        f"what the agent may do." + (f" If the server later shows `needs-auth`, run `/mcp auth {slug}`." if slug in MCP_AUTH_OK else ""),
        f"3. Run `/mcp show {slug}` to check the connection and see its tools.",
        "",
        "## How the tools appear",
        "",
        how,
    ]
    if skills:
        out += ["", "## Skills", ""] + [f"- `{n}`: {d}" for n, d, _ in skills]
    out += [
        "",
        "## Limitations",
        "",
        f"- It needs network access to {host} and a signed-in {display} account. There is no offline or self-hosted mode.",
        f"- The agent can only use the operations whose scopes you approved. To change them, revoke the connection in {display}"
        + (f" and run `/mcp auth {slug}` to sign in again." if slug in MCP_AUTH_OK else " and sign in again."),
        f"- Calls act on your real {display} data."
        + (
            " The included skills ask before any step that sends, publishes or changes something; other prompts should do the same."
            if skills
            else ""
        ),
        "",
        "## Links",
        "",
        links,
        "",
        "Maintained by [Devino Solutions](https://devino.ca). MIT licensed.",
        "",
    ]
    expected[pkg / "README.md"] = "\n".join(out)
    marketplace_entries[slug] = {
        "name": slug,
        "description": description,
        "version": version,
        "source": f"copilot-plugins/{slug}",
    }

# marketplace.json: generated entries merged into the hand-written ones, sorted by name
mp_path = ROOT / ".github" / "plugin" / "marketplace.json"
mp = load(mp_path)
kept = [p for p in mp["plugins"] if p["name"] not in marketplace_entries]
mp["plugins"] = sorted(kept + list(marketplace_entries.values()), key=lambda p: p["name"])
expected[mp_path] = dump(mp)

if errors:
    for e in errors:
        print("ERROR", e, file=sys.stderr)
    sys.exit(1)

# Files a generated package must not contain beyond what is generated here
for slug in SERVERS:
    pkg = ROOT / "copilot-plugins" / slug
    if pkg.exists():
        extra = sorted(str(p.relative_to(ROOT)) for p in pkg.rglob("*") if p.is_file() and p not in expected)
        if extra:
            errors.append(f"{slug}: files not produced by this script: {extra}")

stale = []
for path, text in expected.items():
    current = lf(path.read_text(encoding="utf-8")) if path.exists() else None
    if current != text:
        stale.append(path)
        if not CHECK:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8", newline="\n")

if CHECK:
    if stale or errors:
        for p in stale:
            print("STALE", p.relative_to(ROOT), file=sys.stderr)
        for e in errors:
            print("ERROR", e, file=sys.stderr)
        sys.exit(1)
    print(f"Copilot CLI plugin files OK for {len(SERVERS)} servers")
else:
    for e in errors:
        print("WARNING", e, file=sys.stderr)
    print(f"wrote {len(stale)} files for {len(SERVERS)} servers")
