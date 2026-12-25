#!/usr/bin/env python3
"""Generate the Microsoft 365 Copilot store packages ("Apps and Agents for M365 and Copilot" offers).

One package per product in `m365-agents/products.json`, each a Teams app manifest v1.30 with one
`agentConnectors[].toolSource.remoteMcpServer` entry that points at the product's hosted MCP server:

  m365-agents/<slug>/manifest.json   app manifest v1.30 (the file Partner Center validates)
  m365-agents/<slug>/mcptools.json   tool file (`mcpToolDescription.file`), same shape as tools/list
  m365-agents/<slug>/intro.md        the intro document Microsoft asks for with every MCP submission
  m365-agents/<slug>/Color.png       192x192 colour icon on a solid square
  m365-agents/<slug>/Outline.png     32x32 white-on-transparent outline icon
  m365-agents/<slug>/<slug>.zip      the five files above at the zip root: the file to upload
  m365-agents/LISTINGS.md            Partner Center listing copy for every package

Names, descriptions, URLs and logos are not re-typed: the data file carries only the Microsoft 365
listing copy; display names, MCP URLs and descriptions come from `install-links.json`, privacy and
terms links from each product README, and the icons from `<slug>/assets/logo.png` (the flattened
`assets/listing-logos/<slug>.png` is used for the colour icon when it exists).

Usage:
  python scripts/gen_m365_agents.py [repo_root]           write the files
  python scripts/gen_m365_agents.py [repo_root] --check   exit 1 if a file is missing or stale; writes nothing

--check compares text files byte for byte. PNG and zip bytes depend on the Pillow and zlib build, so
they are checked by rule instead: the icons must meet the size and colour rules, and every zip member
must equal the file next to it. Needs Pillow (`pip install pillow`).
"""
import json
import re
import shutil
import sys
import zipfile
from io import BytesIO
from pathlib import Path

from PIL import Image

args = [a for a in sys.argv[1:] if not a.startswith("--")]
CHECK = "--check" in sys.argv[1:]
ROOT = Path(args[0]) if args else Path(__file__).resolve().parents[1]
OUT = ROOT / "m365-agents"
SCHEMA_URL = "https://developer.microsoft.com/json-schemas/teams/v1.30/MicrosoftTeams.schema.json"
ZIP_MEMBERS = ["manifest.json", "mcptools.json", "intro.md", "Color.png", "Outline.png"]
ZIP_DATE = (1980, 1, 1, 0, 0, 0)

errors = []
data = json.loads((OUT / "products.json").read_text(encoding="utf-8"))
install = {s["name"]: s for s in json.loads((ROOT / "install-links.json").read_text(encoding="utf-8"))["servers"]}


def dump(obj) -> str:
    return json.dumps(obj, indent=2, ensure_ascii=False) + "\n"


def name_of(p):
    return p["displayName"]


# ---------------------------------------------------------------- text files
def manifest(p):
    name = name_of(p)
    return {
        "$schema": SCHEMA_URL,
        "manifestVersion": data["manifestVersion"],
        "version": data["packageVersion"],
        "id": p["appId"],
        "developer": {
            "name": data["developer"]["name"],
            "websiteUrl": p["productUrl"],
            "privacyUrl": p["privacyUrl"],
            "termsOfUseUrl": p["termsUrl"],
        },
        "name": {"short": name},
        "description": {"short": p["shortDescription"], "full": long_description(p)},
        "icons": {"outline": "Outline.png", "color": "Color.png"},
        "accentColor": p["accentColor"],
        "agentConnectors": [
            {
                "id": p["slug"],
                "displayName": name,
                "description": p["connectorDescription"],
                "toolSource": {
                    "remoteMcpServer": {
                        "mcpServerUrl": p["mcpUrl"],
                        "mcpToolDescription": {"file": "mcptools.json"},
                        "authorization": data["authorization"],
                    }
                },
            }
        ],
    }


def long_description(p):
    name = name_of(p)
    asks = "\n".join(f"- {a}" for a in p["asks"])
    support = f"Support: {p['supportUrl']}" if p["supportUrl"] else f"Support: {p['supportEmail']}"
    # First line leads with the product's primary search term (see SEO.md): "<term>: use <name> in Microsoft 365 Copilot to <action>."
    lead = f"{p['leadTerm']}: use {name} in Microsoft 365 Copilot to {p['leadAction']}."
    return (
        f"{lead}\n\n"
        f"**Ask Copilot to:**\n{asks}\n\n"
        f"**What it does:** {p['connectorDescription']}\n\n"
        f"**How it works**\n"
        f"- Microsoft 365 Copilot connects to the {name} remote MCP server over HTTPS.\n"
        f"- You sign in to your own {name} account with OAuth and approve the access Copilot gets.\n"
        f"- {name} is built and run by {data['developer']['name']}.\n\n"
        f"You need an account with {name} to use it ({p['productUrl']}).\n\n"
        f"{support}\nPrivacy policy: {p['privacyUrl']}\nTerms of use: {p['termsUrl']}\n"
    )


def intro(p):
    name = name_of(p)
    asks = "\n".join(f"- {a}" for a in p["asks"])
    tool_names = ", ".join(f"`{t['name']}`" for t in p["tools"])
    contact = p["supportUrl"] or p["supportEmail"]
    if p["supportEmail"] and p["supportUrl"]:
        contact = f"{p['supportUrl']} or {p['supportEmail']}"
    return (
        f"# {name}\n\n"
        f"{p['connectorDescription']}\n\n"
        f"## What you can ask Copilot\n\n{asks}\n\n"
        f"## Connect\n\n"
        f"- Server: `{p['mcpUrl']}` (Streamable HTTP, OAuth 2.1 with dynamic client registration).\n"
        f"- The first time Copilot calls the server, the {name} sign-in and consent screen opens in your browser. "
        f"Sign in to your own account and choose what Copilot may do.\n"
        f"- Tools in this package: {tool_names}.\n\n"
        f"## Known issues and limitations\n\n"
        f"- You need an account with {name} ({p['productUrl']}). Copilot can only do what that account and the access you approve allow.\n"
        f"- The server decides which operations your sign-in reaches, so the operations Copilot sees can differ from one user to another.\n"
        f"- Your organisation's Microsoft 365 administrator must allow the connector before you can use it.\n\n"
        f"## Support and legal\n\n"
        f"- Support: {contact}\n"
        f"- Privacy policy: {p['privacyUrl']}\n"
        f"- Terms of use: {p['termsUrl']}\n"
        f"- Publisher: {data['developer']['name']} ({data['developer']['websiteUrl']})\n"
    )


def listings(products):
    n_built = sum(1 for p in products if p.get("build", True))
    held = [name_of(p) for p in products if not p.get("build", True)]
    out = [
        "# Partner Center listing copy: Apps and Agents for M365 and Copilot\n",
        f"{n_built} packages are built and {len(held)} product{'s' if len(held) != 1 else ''} held back"
        + (f" ({', '.join(held)})" if held else "")
        + ": a held-back product has no package until its tool file is read from the live server.\n",
        "Generated by `scripts/gen_m365_agents.py` from `m365-agents/products.json`; edit the data file, not this page.\n",
        "Each block is the text for one offer. The short description and the name are the same text as in the package manifest (Microsoft requires them to match). "
        "Search keywords are in priority order. Categories are proposals: the category list is only shown inside Partner Center, so pick the closest entries there (1 or 2: Microsoft Marketplace policy 100.2.1 caps categories at two).\n",
    ]
    for p in products:
        if not p.get("build", True):
            out.append(f"## {name_of(p)}\n\nNot built: {p['blocked']}.\n")
            continue
        out.append(
            f"## {name_of(p)}\n\n"
            f"- **Name:** {name_of(p)}\n"
            f"- **Short description ({len(p['shortDescription'])} of 80 characters):** {p['shortDescription']}\n"
            f"- **Categories (2 or fewer):** {', '.join(p['categories'])}\n"
            f"- **Search keywords:** {', '.join(p['keywords'])}\n"
            + (
                "- **Screenshot captions:** " + " / ".join(f"{i}. {c}" for i, c in enumerate(p["screenshotCaptions"], 1)) + "\n"
                if p.get("screenshotCaptions")
                else "- **Screenshot captions:** none yet (no screenshots captured)\n"
            )
            +
            f"- **Package:** `m365-agents/{p['slug']}/{p['slug']}.zip`\n"
            f"- **MCP server:** `{p['mcpUrl']}`\n"
            f"- **Privacy policy:** {p['privacyUrl']}\n"
            f"- **Terms of use / EULA:** {p['termsUrl']}\n"
            f"- **Support:** {p['supportUrl'] or p['supportEmail']}\n\n"
            f"**Long description**\n\n"
            + "\n".join(f"> {line}" if line else ">" for line in long_description(p).rstrip("\n").split("\n"))
            + "\n"
        )
    return "\n".join(out)


def tool_file(p):
    return dump({"tools": p["tools"]})


# ---------------------------------------------------------------- icons
def flatten_plate(img):
    """Opaque square: corners that are not fully opaque are filled with the tile's own edge colour."""
    img = img.convert("RGBA")
    w, h = img.size
    if img.getpixel((0, 0))[3] == 255 and img.getpixel((w - 1, h - 1))[3] == 255:
        return img
    r, g, b, _ = img.getpixel((w // 2, 3))
    plate = Image.new("RGBA", img.size, (r, g, b, 255))
    plate.alpha_composite(img)
    return plate


def color_icon(slug):
    listing = ROOT / "assets" / "listing-logos" / f"{slug}.png"
    src = listing if listing.exists() else ROOT / slug / "assets" / "logo.png"
    return flatten_plate(Image.open(src)).resize((192, 192), Image.LANCZOS)


def smoothstep(lo, hi, x):
    t = min(1.0, max(0.0, (x - lo) / (hi - lo)))
    return t * t * (3 - 2 * t)


def outline_icon(slug):
    """White silhouette of the logo symbol on a transparent 32x32 canvas, cropped to the symbol (no padding)."""
    base = color_icon(slug).convert("RGB")
    w, h = base.size
    px = base.load()

    def corner(x0, y0):
        cells = [px[x, y] for x in range(x0, x0 + 6) for y in range(y0, y0 + 6)]
        return tuple(sum(c[i] for c in cells) / len(cells) for i in range(3))

    tl, tr, bl, br = corner(2, 2), corner(w - 8, 2), corner(2, h - 8), corner(w - 8, h - 8)
    alpha = Image.new("L", (w, h))
    ap = alpha.load()
    for y in range(h):
        fy = y / (h - 1)
        for x in range(w):
            fx = x / (w - 1)
            bg = [
                (tl[i] * (1 - fx) + tr[i] * fx) * (1 - fy) + (bl[i] * (1 - fx) + br[i] * fx) * fy
                for i in range(3)
            ]
            d = sum((px[x, y][i] - bg[i]) ** 2 for i in range(3)) ** 0.5
            ap[x, y] = int(255 * smoothstep(45, 110, d))
    box = alpha.point(lambda v: 255 if v > 24 else 0).getbbox()
    alpha = alpha.crop(box)
    side = max(alpha.size)
    square = Image.new("L", (side, side), 0)
    square.paste(alpha, ((side - alpha.size[0]) // 2, (side - alpha.size[1]) // 2))
    square = square.resize((32, 32), Image.LANCZOS)
    out = Image.new("RGBA", (32, 32), (255, 255, 255, 0))
    out.putalpha(square)
    return out


def png_bytes(img):
    buf = BytesIO()
    img.save(buf, "PNG", optimize=True)
    return buf.getvalue()


def make_zip(files):
    buf = BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        for name in ZIP_MEMBERS:
            info = zipfile.ZipInfo(name, ZIP_DATE)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, files[name])
    return buf.getvalue()


# ---------------------------------------------------------------- build
def check_rules(p):
    name = name_of(p)
    short = p["shortDescription"]
    if len(short) > 80:
        errors.append(f"{p['slug']}: short description is {len(short)} characters, the manifest limit is 80")
    if re.search(r"https?://|[^\x00-\x7f]", short):
        errors.append(f"{p['slug']}: short description has a URL or a non-ASCII character")
    if len(long_description(p)) > 4000:
        errors.append(f"{p['slug']}: long description over 4000 characters")
    for label, text in (("manifest", dump(manifest(p))), ("tool file", tool_file(p))):
        if re.search(r"[^\x00-\x7f]", text):
            errors.append(f"{p['slug']}: {label} has a non-ASCII character (Microsoft only supports ASCII in the manifest and tool files)")
    if len(name) > 30:
        errors.append(f"{p['slug']}: name over 30 characters")
    if len(p["categories"]) > 2:
        errors.append(f"{p['slug']}: more than 2 categories (Microsoft Marketplace certification policy 100.2.1)")
    for key in ("leadTerm", "leadAction"):
        if not p.get(key):
            errors.append(f"{p['slug']}: {key} is missing (the long description leads with it, see SEO.md)")
    src = install.get(p["slug"])
    if not src:
        errors.append(f"{p['slug']}: not in install-links.json")
    else:
        for key, ik in (("displayName", "displayName"), ("mcpUrl", "mcpUrl"), ("connectorDescription", "description")):
            if p[key] != src[ik]:
                errors.append(f"{p['slug']}: {key} differs from install-links.json {ik}")
    readme = (ROOT / p["slug"] / "README.md").read_text(encoding="utf-8")
    for key, label in (("privacyUrl", "Privacy policy"), ("termsUrl", "Terms")):
        if not re.search(re.escape(p[key].rstrip("/")) + r"/?[\s)]", readme + " "):
            errors.append(f"{p['slug']}: {key} {p[key]} is not the link in the README")


expected_text = {}
zips = {}
built = [p for p in data["products"] if p.get("build", True)]
for p in built:
    check_rules(p)
    d = OUT / p["slug"]
    expected_text[d / "manifest.json"] = dump(manifest(p))
    expected_text[d / "mcptools.json"] = tool_file(p)
    expected_text[d / "intro.md"] = intro(p)
expected_text[OUT / "LISTINGS.md"] = listings(data["products"])

held_back = [p for p in data["products"] if not p.get("build", True)]
if CHECK:
    for p in held_back:
        if (OUT / p["slug"]).exists():
            errors.append(f"{(OUT / p['slug']).relative_to(ROOT)} exists but {p['slug']} is held back (build is false)")
    for path, text in expected_text.items():
        if not path.exists():
            errors.append(f"missing {path.relative_to(ROOT)}")
        elif path.read_bytes().decode("utf-8").replace("\r\n", "\n") != text:
            errors.append(f"stale {path.relative_to(ROOT)}")
    for p in built:
        d = OUT / p["slug"]
        files = {}
        for name in ZIP_MEMBERS:
            f = d / name
            if not f.exists():
                errors.append(f"missing {f.relative_to(ROOT)}")
            else:
                files[name] = f.read_bytes()
        z = d / f"{p['slug']}.zip"
        if not z.exists():
            errors.append(f"missing {z.relative_to(ROOT)}")
        elif len(files) == len(ZIP_MEMBERS):
            with zipfile.ZipFile(z) as zf:
                if sorted(zf.namelist()) != sorted(ZIP_MEMBERS):
                    errors.append(f"{z.relative_to(ROOT)}: members {zf.namelist()} != {ZIP_MEMBERS}")
                else:
                    for name in ZIP_MEMBERS:
                        if zf.read(name).replace(b"\r\n", b"\n") != files[name].replace(b"\r\n", b"\n"):
                            errors.append(f"{z.relative_to(ROOT)}: {name} differs from the file next to it")
        if "Color.png" in files:
            im = Image.open(BytesIO(files["Color.png"]))
            if im.size != (192, 192) or im.mode != "RGBA" or any(im.getpixel(c)[3] != 255 for c in ((0, 0), (191, 0), (0, 191), (191, 191))):
                errors.append(f"{p['slug']}/Color.png: must be 192x192 with a solid square background")
        if "Outline.png" in files:
            im = Image.open(BytesIO(files["Outline.png"]))
            bad = im.size != (32, 32) or im.mode != "RGBA"
            if not bad:
                pix = [im.getpixel((x, y)) for y in range(32) for x in range(32)]
                bad = any(a and (r, g, b) != (255, 255, 255) for r, g, b, a in pix) or not any(a > 200 for _, _, _, a in pix) or not any(a == 0 for _, _, _, a in pix)
            if bad:
                errors.append(f"{p['slug']}/Outline.png: must be 32x32, white on transparent, with a visible symbol")
else:
    for p in held_back:
        shutil.rmtree(OUT / p["slug"], ignore_errors=True)
    for path, text in expected_text.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
    for p in built:
        d = OUT / p["slug"]
        (d / "Color.png").write_bytes(png_bytes(color_icon(p["slug"])))
        (d / "Outline.png").write_bytes(png_bytes(outline_icon(p["slug"])))
        files = {n: (d / n).read_bytes() for n in ZIP_MEMBERS}
        (d / f"{p['slug']}.zip").write_bytes(make_zip(files))

if errors:
    print("\n".join(errors))
    print(f"FAIL ({len(errors)})")
    sys.exit(1)
print(f"ok: {len(built)} packages" + (" (check)" if CHECK else " written"))
