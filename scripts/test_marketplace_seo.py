"""Marketplace SEO copy checks: Cursor plugins, Microsoft 365 Copilot listings, official MCP Registry copy.

The limits and banned wording come from the primary sources recorded in SEO.md (each marked VERIFIED or INFERRED there):

  Cursor      description 40 to 200 characters (no documented limit; our own bound so a card stays readable), keywords and tags as
              short lowercase kebab-case tokens, marketplace entry and plugin.json carry the same copy, every plugin folder is listed
              in the marketplace file.
  Microsoft   short description 80 characters (app manifest schema), long description 4000 characters and 500 words (Teams Store
              validation guidelines), at most 2 categories (certification policy 100.2.1), keywords not equal to the name or a
              category and no competitor names (policy 100.2.2), short description without URL, emoji, the word "app" or superlatives.
              The long description is scanned for superlatives, pricing words and competitor names, example prompts included, and its
              legal tail (from "How it works": support, privacy and terms wording) and the manifest developer block must equal the
              snapshot in scripts/legal_snapshot.json.
  Registry    title and description 1 to 100 characters (server.json schema 2025-12-11), GitHub topics lowercase kebab-case,
              50 characters or less, at most 20.
  Everywhere  the first line leads with the product's primary search term (seo-terms.json); no superlatives, unverifiable claims,
              pricing words or competitor names in any copy this repo owns for these surfaces.

Every rule is a function that returns a list of problems; the tests run it over the real data and expect none, and
`test_the_checks_can_fail` runs the same functions over a mutated copy of the data and expects problems.

There is no CI workflow in this repository, so this runs by hand or from a pre-push hook. It needs only Pillow
(`pip install pillow`), because the generator freshness tests run scripts/gen_m365_agents.py --check as a subprocess:
  python -m unittest scripts/test_marketplace_seo.py     (or: python scripts/test_marketplace_seo.py)
"""
import copy
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "m365-agents"
LEGAL_MARKER = "**How it works**"


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


TERMS = {k: v["primary"] for k, v in load(ROOT / "seo-terms.json").items() if not k.startswith("$")}
PRODUCTS = load(OUT / "products.json")["products"]
HELD_BACK = {"videofy", "statify", "unotes", "upapi"}
INSTALL = {s["name"]: s for s in load(ROOT / "install-links.json")["servers"]}
REGISTRY = load(ROOT / "registry" / "registry-copy.json")
PLUGINS = {p.parents[1].name: load(p) for p in sorted(ROOT.glob("*/.cursor-plugin/plugin.json"))}
MARKETPLACE = load(ROOT / ".cursor-plugin" / "marketplace.json")
MANIFESTS = {p["slug"]: load(OUT / p["slug"] / "manifest.json") for p in PRODUCTS if p.get("build", True)}
LEGAL = load(ROOT / "scripts" / "legal_snapshot.json")["packages"]

KEBAB = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
BANNED_CLAIMS = re.compile(
    r"(#\s?1\b|\bno\.\s?1\b|\bnumber one\b|\bbest\b|\bbetter than\b|\btop[- ]rated\b|\btop[- ]ranked\b|\bleading\b|\bfastest\b|\bcheapest\b|"
    r"\bworld[- ]class\b|\bultimate\b|\bamazing\b|\brevolutionary\b|\bunmatched\b|\bunrivall?ed\b|\bperfect\b|\bguaranteed?\b|\bpowered by\b|"
    r"\bcertified for\b|\bgame[- ]chang)",
    re.I,
)
PRICING = re.compile(r"(\$|\bfree\b|\bprice\b|\bpricing\b|\bcheap\b|\bdiscount\b|\bper month\b|\btrial\b|\bno credit card\b)", re.I)
COMPETITORS = re.compile(
    r"\b(calendly|cal\.com|linktree|pingdom|uptimerobot|uptime robot|betterstack|better stack|statuspage|zapier|mailchimp|sendgrid|mailgun|postmark|"
    r"hootsuite|elevenlabs|notion|asana|trello|todoist|quickbooks|xero|freshbooks|canva|synthesia|appfollow|appfigures|sensor tower|novu|onesignal|"
    r"twilio|chromatic|percy|applitools|dub\.co|bitly|loom|descript|otter\.ai|speechify)\b",
    re.I,
)
MS_PRODUCT_NAMES = re.compile(r"\b(teams|excel|powerpoint|word|outlook|onedrive|sharepoint|onenote|azure|surface|xbox|microsoft|copilot)\b", re.I)


def norm(text):
    return re.sub(r"\s+", " ", text.lower().replace("-", " ")).strip()


def short_lead_term(term):
    """The primary term as it can appear in a Microsoft short description, which may not contain the word "app"."""
    return norm(re.sub(r"\bapp\s+", "", term, flags=re.I))


def long_body(full):
    """The long description without its legal tail: lead, example prompts and "What it does"."""
    return full.split(LEGAL_MARKER, 1)[0]


# ---------------------------------------------------------------- rules: each returns a list of problems
def scan_copy(label, text):
    out = []
    if BANNED_CLAIMS.search(text):
        out.append(f"{label}: unverifiable claim in {text!r}")
    if PRICING.search(text):
        out.append(f"{label}: pricing wording in {text!r}")
    if COMPETITORS.search(text):
        out.append(f"{label}: competitor name in {text!r}")
    return out


def copy_fields(plugins, products, manifests, registry):
    """Every string this repo authors for the three surfaces, with a label."""
    for slug, d in plugins.items():
        yield f"{slug} cursor description", d["description"]
        for k in d["keywords"] + d.get("tags", []):
            yield f"{slug} cursor keyword/tag", k
    for p in products:
        slug = p["slug"]
        yield f"{slug} m365 short", p["shortDescription"]
        yield f"{slug} m365 leadTerm", p["leadTerm"]
        yield f"{slug} m365 leadAction", p["leadAction"]
        yield f"{slug} m365 connectorDescription", p["connectorDescription"]
        for a in p["asks"]:
            yield f"{slug} m365 example prompt", a
        for k in p["keywords"]:
            yield f"{slug} m365 keyword", k
        for c in p.get("screenshotCaptions", []):
            yield f"{slug} m365 caption", c
        if slug in manifests:
            yield f"{slug} m365 long description body", long_body(manifests[slug]["description"]["full"])
    for e in registry["entries"]:
        if e.get("proposed"):
            yield f"{e['slug']} registry title", e["proposed"]["title"]
            yield f"{e['slug']} registry description", e["proposed"]["description"]


def copy_problems(plugins, products, manifests, registry):
    out = []
    for label, text in copy_fields(plugins, products, manifests, registry):
        out += scan_copy(label, text)
    return out


def cursor_problems(slug, d, terms):
    out = []
    if not d.get("displayName"):
        out.append(f"{slug}: displayName is what the card shows; without it the card falls back to the lowercase name")
    if not 40 <= len(d["description"]) <= 200:
        out.append(f"{slug}: description is {len(d['description'])} characters, want 40 to 200")
    if terms[slug] not in norm(d["description"][:60]):
        out.append(f"{slug}: description must lead with the primary term {terms[slug]!r}")
    kws, tags = d["keywords"], d.get("tags", [])
    if not 4 <= len(kws) <= 10:
        out.append(f"{slug}: {len(kws)} keywords, want 4 to 10")
    if len(set(kws)) != len(kws):
        out.append(f"{slug}: duplicate keywords")
    for k in kws + tags:
        if not KEBAB.match(k) or len(k) > 30:
            out.append(f"{slug}: keyword/tag {k!r} is not short kebab-case")
    if slug not in kws:
        out.append(f"{slug}: keywords must include the plugin name")
    if not 1 <= len(tags) <= 5:
        out.append(f"{slug}: {len(tags)} tags, want 1 to 5")
    if not KEBAB.match(d.get("category", "")):
        out.append(f"{slug}: category must be kebab-case")
    return out


def marketplace_problems(marketplace, plugins):
    out = []
    names = [e["name"] for e in marketplace["plugins"]]
    if len(set(names)) != len(names):
        out.append("marketplace.json lists a plugin twice")
    if sorted(names) != sorted(plugins):
        out.append(f"marketplace.json plugins {sorted(set(plugins) ^ set(names))} are not in both the file and the plugin folders")
    for e in marketplace["plugins"]:
        d = plugins.get(e["name"])
        if d is None:
            continue
        for key in ("description", "keywords", "category", "tags"):
            if e[key] != d[key]:
                out.append(f"{e['name']}: {key} differs between marketplace.json and plugin.json")
    return out


def ms_listing_problems(p, manifest, terms):
    """Short and long description rules for one built product."""
    out = []
    slug = p["slug"]
    short, full = manifest["description"]["short"], manifest["description"]["full"]
    if short != p["shortDescription"]:
        out.append(f"{slug}: manifest short description differs from products.json")
    if len(short) > 80:
        out.append(f"{slug}: short description is {len(short)} characters, want at most 80")
    if re.search(r"https?://|[^\x00-\x7f]", short):
        out.append(f"{slug}: short description has a URL or non-ASCII character")
    if re.search(r"(?i)\bapp\b", short):
        out.append(f"{slug}: Teams Store guideline: do not use the word app in the short description")
    if p["displayName"].lower() in short.lower():
        out.append(f"{slug}: do not repeat the app name in the short description")
    if short_lead_term(terms[slug]) not in norm(short[:40]):
        out.append(f"{slug}: short description must lead with the primary term {short_lead_term(terms[slug])!r}")
    if not short.endswith("."):
        out.append(f"{slug}: short description must be one sentence ending in a full stop")
    if short in full:
        out.append(f"{slug}: the short description must not be repeated in the long description")
    if len(full) > 4000 or len(full.split()) > 500:
        out.append(f"{slug}: long description over 4000 characters or 500 words")
    if terms[slug] not in norm(full[:60]):
        out.append(f"{slug}: long description must lead with the primary term {terms[slug]!r}")
    if "Microsoft 365 Copilot" not in full or "**Ask Copilot to:**" not in full:
        out.append(f"{slug}: long description must name Microsoft 365 Copilot and list example prompts")
    if MS_PRODUCT_NAMES.search(p["displayName"]):
        out.append(f"{slug}: no Microsoft product name in the app name")
    if len(p["displayName"]) > 30:
        out.append(f"{slug}: app name over 30 characters")
    return out


def legal_problems(slug, manifest, display_name, snapshot):
    """The developer block and the legal tail must equal the pinned snapshot."""
    pinned = snapshot.get(slug)
    if pinned is None:
        return [f"{slug}: no entry in scripts/legal_snapshot.json"]
    out = []
    if manifest["developer"] != pinned["developer"]:
        out.append(f"{slug}: manifest developer block (name, websiteUrl, privacyUrl, termsOfUseUrl) differs from the pinned snapshot")
    full = manifest["description"]["full"]
    if LEGAL_MARKER not in full:
        return out + [f"{slug}: long description has no {LEGAL_MARKER!r} section"]
    tail = full[full.index(LEGAL_MARKER):].replace(display_name, "{name}")
    if tail != pinned["legalTail"]:
        out.append(f"{slug}: legal tail of the long description differs from the pinned snapshot")
    return out


def ms_keyword_problems(p):
    out = []
    slug = p["slug"]
    if not 1 <= len(p["categories"]) <= 2:
        out.append(f"{slug}: certification policy 100.2.1: at most two categories")
    kws = p["keywords"]
    if not 2 <= len(kws) <= 5:
        out.append(f"{slug}: {len(kws)} keywords, want 2 to 5")
    if len({k.lower() for k in kws}) != len(kws):
        out.append(f"{slug}: duplicate keywords")
    banned = {p["displayName"].lower()} | {c.lower() for c in p["categories"]}
    for k in kws:
        if k.lower() in banned:
            out.append(f"{slug}: policy 100.2.2: names and categories are not keywords ({k!r})")
        if len(k) > 40 or re.search(r"[^\x00-\x7f]", k):
            out.append(f"{slug}: keyword {k!r} is over 40 characters or not ASCII")
    return out


def registry_entry_problems(e, terms):
    out = []
    if not e.get("proposed"):
        return [] if e["slug"] == "safemeet" else [f"{e['slug']}: only SafeMeet has no registry entry"]
    title, desc = e["proposed"]["title"], e["proposed"]["description"]
    name = e["registryName"]
    if not 1 <= len(desc) <= 100:
        out.append(f"{name}: description is {len(desc)} characters, want 1 to 100")
    if not 1 <= len(title) <= 100:
        out.append(f"{name}: title is {len(title)} characters, want 1 to 100")
    if terms[e["slug"]] not in norm(desc[:60]):
        out.append(f"{name}: registry description must lead with the primary term")
    if terms[e["slug"]] not in norm(title):
        out.append(f"{name}: registry title must contain the primary term")
    if not re.match(r"^[a-zA-Z0-9.-]+/[a-zA-Z0-9._-]+$", name):
        out.append(f"{name}: not a valid registry name")
    if not 1 <= len(e["live"]["description"]) <= 100:
        out.append(f"{name}: live description is not 1 to 100 characters")
    return out


def all_problems(plugins, marketplace, products, manifests, registry, legal, terms):
    """Every per-record rule over one data set; the real data must give none, a mutated copy must give some."""
    out = copy_problems(plugins, products, manifests, registry)
    for slug, d in plugins.items():
        out += cursor_problems(slug, d, terms)
    out += marketplace_problems(marketplace, plugins)
    for p in products:
        out += ms_keyword_problems(p)
        if p["slug"] in manifests:
            out += ms_listing_problems(p, manifests[p["slug"]], terms)
            out += legal_problems(p["slug"], manifests[p["slug"]], p["displayName"], legal)
    for e in registry["entries"]:
        out += registry_entry_problems(e, terms)
    return out


def real_problems():
    return all_problems(PLUGINS, MARKETPLACE, PRODUCTS, MANIFESTS, REGISTRY, LEGAL, TERMS)


def run_generator(script, root):
    return subprocess.run([sys.executable, str(ROOT / "scripts" / script), str(root), "--check"], capture_output=True, text=True)


class Terms(unittest.TestCase):
    def test_every_product_has_a_primary_term(self):
        self.assertEqual(sorted(TERMS), sorted(INSTALL))
        self.assertEqual(sorted(p["slug"] for p in PRODUCTS), sorted(INSTALL))
        for slug, term in TERMS.items():
            self.assertEqual(term, term.lower(), slug)
            self.assertGreaterEqual(len(term.split()), 1)

    def test_no_banned_claims_pricing_or_competitors(self):
        """Includes the Microsoft example prompts and the long-description body, not only the short fields."""
        problems = copy_problems(PLUGINS, PRODUCTS, MANIFESTS, REGISTRY)
        self.assertEqual(problems, [])
        labels = {label for label, _ in copy_fields(PLUGINS, PRODUCTS, MANIFESTS, REGISTRY)}
        for needed in ("bioflow m365 example prompt", "caly m365 long description body", "pubfly m365 connectorDescription"):
            self.assertIn(needed, labels)


class Cursor(unittest.TestCase):
    def test_plugin_manifests(self):
        for slug, d in PLUGINS.items():
            with self.subTest(slug=slug):
                self.assertEqual(cursor_problems(slug, d, TERMS), [])

    def test_marketplace_matches_manifests(self):
        self.assertEqual(marketplace_problems(MARKETPLACE, PLUGINS), [])

    def test_every_product_has_a_cursor_plugin_on_its_mcp_url(self):
        """Each product with an mcp.json has a plugin folder, a marketplace entry and the same MCP URL as its Microsoft 365 package."""
        listed = {e["name"]: e for e in MARKETPLACE["plugins"]}
        for p in PRODUCTS:
            slug = p["slug"]
            with self.subTest(slug=slug):
                self.assertIn(slug, PLUGINS)
                self.assertIn(slug, listed)
                self.assertEqual(listed[slug]["source"], slug)
                self.assertEqual(listed[slug]["logo"], f"{slug}/{PLUGINS[slug]['logo']}")
                self.assertTrue((ROOT / slug / PLUGINS[slug]["logo"]).is_file())
                self.assertEqual(load(ROOT / slug / "mcp.json")["mcpServers"][slug]["url"], p["mcpUrl"])
                self.assertEqual(load(ROOT / slug / ".mcp.json")["mcpServers"][slug]["url"], p["mcpUrl"])
        self.assertEqual(len(PLUGINS), len(PRODUCTS))

    def test_display_name_is_spelled_the_same_everywhere(self):
        for p in PRODUCTS:
            with self.subTest(slug=p["slug"]):
                self.assertEqual(PLUGINS[p["slug"]]["displayName"], p["displayName"])
                self.assertEqual(INSTALL[p["slug"]]["displayName"], p["displayName"])


class Microsoft(unittest.TestCase):
    def test_held_back_products_stay_held_back(self):
        for p in PRODUCTS:
            self.assertEqual(not p.get("build", True), p["slug"] in HELD_BACK, p["slug"])

    def test_short_and_long_descriptions(self):
        shorts = {}
        for p in PRODUCTS:
            if not p.get("build", True):
                continue
            with self.subTest(slug=p["slug"]):
                self.assertEqual(ms_listing_problems(p, MANIFESTS[p["slug"]], TERMS), [])
                shorts[p["slug"]] = MANIFESTS[p["slug"]]["description"]["short"]
        self.assertEqual(len(set(shorts.values())), len(shorts), "short descriptions must differ between listings")

    def test_connector_description_equals_the_install_links_description(self):
        for p in PRODUCTS:
            with self.subTest(slug=p["slug"]):
                self.assertEqual(p["connectorDescription"], INSTALL[p["slug"]]["description"])

    def test_legal_wording_matches_the_pinned_snapshot(self):
        """Copy edits must not change the privacy, terms or support wording or the developer block."""
        self.assertEqual(sorted(LEGAL), sorted(MANIFESTS))
        for p in PRODUCTS:
            if p["slug"] in MANIFESTS:
                with self.subTest(slug=p["slug"]):
                    self.assertEqual(legal_problems(p["slug"], MANIFESTS[p["slug"]], p["displayName"], LEGAL), [])

    def test_keywords_and_categories(self):
        for p in PRODUCTS:
            with self.subTest(slug=p["slug"]):
                self.assertEqual(ms_keyword_problems(p), [])

    def test_screenshot_captions(self):
        for p in PRODUCTS:
            caps = p.get("screenshotCaptions")
            with self.subTest(slug=p["slug"]):
                if p["slug"] in ("voicelabs", "videofy", "statify", "unotes", "upapi"):
                    self.assertIsNone(caps)
                    continue
                self.assertEqual(len(caps), 3)
                for c in caps:
                    self.assertLess(len(c), 100)
                    self.assertNotRegex(c, r"https?://|[^\x00-\x7f]")

    def test_generator_is_fresh(self):
        result = run_generator("gen_m365_agents.py", ROOT)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


class Registry(unittest.TestCase):
    def test_proposed_titles_and_descriptions(self):
        slugs = set()
        for e in REGISTRY["entries"]:
            slugs.add(e["slug"])
            with self.subTest(entry=e.get("registryName", e["slug"])):
                self.assertEqual(registry_entry_problems(e, TERMS), [])
        self.assertEqual(slugs, set(INSTALL))

    def test_topics(self):
        for slug, t in REGISTRY["products"].items():
            with self.subTest(slug=slug):
                topics = REGISTRY["commonTopics"] + t["topics"]
                self.assertLessEqual(len(topics), 20)
                self.assertEqual(len(set(topics)), len(topics))
                for x in topics:
                    self.assertRegex(x, KEBAB)
                    self.assertLessEqual(len(x), 50)
        r = REGISTRY["thisRepo"]
        self.assertLessEqual(len(r["proposedTopics"]), 20)
        self.assertEqual(len(set(r["proposedTopics"])), len(r["proposedTopics"]))
        for x in r["proposedTopics"]:
            self.assertRegex(x, KEBAB)
            self.assertLessEqual(len(x), 50)
        self.assertLessEqual(len(r["proposedAbout"]), 350)

    def test_page_is_fresh(self):
        result = run_generator("gen_registry_copy.py", ROOT)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


class TheChecksCanFail(unittest.TestCase):
    """Each case mutates a deep copy of the real data and runs the same rule functions the tests above run."""

    def mutated(self):
        return {
            "plugins": copy.deepcopy(PLUGINS),
            "marketplace": copy.deepcopy(MARKETPLACE),
            "products": copy.deepcopy(PRODUCTS),
            "manifests": copy.deepcopy(MANIFESTS),
            "registry": copy.deepcopy(REGISTRY),
            "legal": copy.deepcopy(LEGAL),
        }

    def problems(self, m):
        return all_problems(m["plugins"], m["marketplace"], m["products"], m["manifests"], m["registry"], m["legal"], TERMS)

    def product(self, m, slug):
        return next(p for p in m["products"] if p["slug"] == slug)

    def assertCaught(self, m, fragment):
        found = self.problems(m)
        self.assertTrue(any(fragment in x for x in found), f"expected a problem mentioning {fragment!r}, got {found[:5]}")

    def test_real_data_is_clean(self):
        self.assertEqual(real_problems(), [])
        self.assertEqual(self.problems(self.mutated()), [])

    def test_cursor_description_too_long_or_superlative_or_competitor(self):
        m = self.mutated()
        m["plugins"]["caly"]["description"] = "Meeting scheduling: " + "x" * 200
        self.assertCaught(m, "caly: description is")
        m = self.mutated()
        m["plugins"]["caly"]["description"] = "Meeting scheduling: the best Calendly alternative for booking meetings."
        self.assertCaught(m, "caly cursor description: unverifiable claim")
        self.assertCaught(m, "caly cursor description: competitor name")

    def test_marketplace_entry_that_disagrees_or_is_missing(self):
        m = self.mutated()
        next(e for e in m["marketplace"]["plugins"] if e["name"] == "pubfly")["description"] += " Changed."
        self.assertCaught(m, "pubfly: description differs between marketplace.json and plugin.json")
        m = self.mutated()
        m["marketplace"]["plugins"] = [e for e in m["marketplace"]["plugins"] if e["name"] != "marka"]
        self.assertCaught(m, "marketplace.json plugins")

    def test_short_description_with_the_word_app(self):
        m = self.mutated()
        for text in ("Store releases: check the App Store.", "Store releases: manage your app on Google Play."):
            m["manifests"]["pubfly"]["description"]["short"] = text
            self.product(m, "pubfly")["shortDescription"] = text
            self.assertCaught(m, "do not use the word app")

    def test_example_prompt_and_long_body_are_scanned(self):
        m = self.mutated()
        self.product(m, "caly")["asks"][0] = "Find the best time in Calendly for free."
        found = self.problems(m)
        self.assertTrue(any("caly m365 example prompt: unverifiable claim" in x for x in found), found[:5])
        self.assertTrue(any("caly m365 example prompt: competitor name" in x for x in found), found[:5])
        self.assertTrue(any("caly m365 example prompt: pricing wording" in x for x in found), found[:5])
        m = self.mutated()
        full = m["manifests"]["caly"]["description"]["full"]
        m["manifests"]["caly"]["description"]["full"] = full.replace(LEGAL_MARKER, "Our fastest scheduler.\n\n" + LEGAL_MARKER)
        self.assertCaught(m, "caly m365 long description body: unverifiable claim")

    def test_legal_wording_change_is_caught(self):
        m = self.mutated()
        full = m["manifests"]["sendly"]["description"]["full"]
        self.assertIn("Privacy policy: ", full)
        m["manifests"]["sendly"]["description"]["full"] = full.replace("Privacy policy: ", "Privacy policy (summary): ")
        self.assertCaught(m, "sendly: legal tail of the long description differs")
        m = self.mutated()
        m["manifests"]["sendly"]["developer"]["termsOfUseUrl"] = "https://example.invalid/terms"
        self.assertCaught(m, "sendly: manifest developer block")
        m = self.mutated()
        del m["legal"]["sendly"]
        self.assertCaught(m, "sendly: no entry in scripts/legal_snapshot.json")

    def test_registry_description_over_100_characters(self):
        m = self.mutated()
        entry = next(e for e in m["registry"]["entries"] if e.get("proposed"))
        entry["proposed"]["description"] = entry["proposed"]["description"][:20] + "x" * 101
        self.assertCaught(m, "want 1 to 100")

    def test_generator_check_fails_on_a_stale_copy(self):
        """gen_install_links.py --check against a scratch copy whose marketplace description was edited without regenerating."""
        with tempfile.TemporaryDirectory() as tmp:
            scratch = Path(tmp)
            for rel in ("README.md", "install-links.json", ".cursor-plugin/marketplace.json"):
                (scratch / rel).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy(ROOT / rel, scratch / rel)
            for folder in ROOT.glob("*/mcp.json"):
                slug = folder.parent.name
                (scratch / slug).mkdir()
                shutil.copy(folder, scratch / slug / "mcp.json")
                shutil.copy(folder.parent / "README.md", scratch / slug / "README.md")
            self.assertEqual(run_generator("gen_install_links.py", scratch).returncode, 0)
            path = scratch / ".cursor-plugin" / "marketplace.json"
            data = load(path)
            data["plugins"][0]["description"] += " Edited."
            path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
            result = run_generator("gen_install_links.py", scratch)
            self.assertNotEqual(result.returncode, 0, "a stale install-links.json must fail --check")


if __name__ == "__main__":
    unittest.main()
