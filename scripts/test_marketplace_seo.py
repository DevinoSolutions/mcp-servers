"""Marketplace SEO copy checks: Cursor plugins, Microsoft 365 Copilot listings, official MCP Registry copy.

The limits and banned wording come from the primary sources recorded in SEO.md (each marked VERIFIED or INFERRED there):

  Cursor      description 40 to 200 characters (no documented limit; our own bound so a card stays readable), keywords and tags as
              short lowercase kebab-case tokens, marketplace entry and plugin.json carry the same copy.
  Microsoft   short description 80 characters (app manifest schema), long description 4000 characters and 500 words (Teams Store
              validation guidelines), at most 2 categories (certification policy 100.2.1), keywords not equal to the name or a
              category and no competitor names (policy 100.2.2), short description without URL, emoji, "app" or superlatives.
  Registry    title and description 1 to 100 characters (server.json schema 2025-12-11), GitHub topics lowercase kebab-case,
              50 characters or less, at most 20.
  Everywhere  the first line leads with the product's primary search term (seo-terms.json); no superlatives, unverifiable claims,
              pricing words or competitor names in any copy this repo owns for these surfaces.

There is no CI workflow in this repository, so this runs by hand or from a pre-push hook:
  pip install jsonschema pillow
  python -m unittest scripts/test_marketplace_seo.py     (or: python scripts/test_marketplace_seo.py)
"""
import json
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "m365-agents"


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


TERMS = {k: v["primary"] for k, v in load(ROOT / "seo-terms.json").items() if not k.startswith("$")}
PRODUCTS = load(OUT / "products.json")["products"]
HELD_BACK = {"videofy", "statify", "unotes", "upapi"}
INSTALL = {s["name"]: s for s in load(ROOT / "install-links.json")["servers"]}
REGISTRY = load(ROOT / "registry" / "registry-copy.json")
PLUGIN_JSONS = sorted(ROOT.glob("*/.cursor-plugin/plugin.json"))
MARKETPLACE = load(ROOT / ".cursor-plugin" / "marketplace.json")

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


def copy_fields():
    """Every string this repo authors for the three surfaces, with a label."""
    for path in PLUGIN_JSONS:
        d = load(path)
        slug = path.parents[1].name
        yield f"{slug} cursor description", d["description"]
        for k in d["keywords"] + d.get("tags", []):
            yield f"{slug} cursor keyword/tag", k
    for p in PRODUCTS:
        yield f"{p['slug']} m365 short", p["shortDescription"]
        yield f"{p['slug']} m365 leadTerm", p["leadTerm"]
        yield f"{p['slug']} m365 leadAction", p["leadAction"]
        for k in p["keywords"]:
            yield f"{p['slug']} m365 keyword", k
        for c in p.get("screenshotCaptions", []):
            yield f"{p['slug']} m365 caption", c
    for e in REGISTRY["entries"]:
        if e.get("proposed"):
            yield f"{e['slug']} registry title", e["proposed"]["title"]
            yield f"{e['slug']} registry description", e["proposed"]["description"]


class Terms(unittest.TestCase):
    def test_every_product_has_a_primary_term(self):
        self.assertEqual(sorted(TERMS), sorted(INSTALL))
        self.assertEqual(sorted(p["slug"] for p in PRODUCTS), sorted(INSTALL))
        for slug, term in TERMS.items():
            self.assertEqual(term, term.lower(), slug)
            self.assertGreaterEqual(len(term.split()), 1)

    def test_no_banned_claims_pricing_or_competitors(self):
        for label, text in copy_fields():
            with self.subTest(label=label):
                self.assertIsNone(BANNED_CLAIMS.search(text), f"unverifiable claim in {text!r}")
                self.assertIsNone(PRICING.search(text), f"pricing wording in {text!r}")
                self.assertIsNone(COMPETITORS.search(text), f"competitor name in {text!r}")


class Cursor(unittest.TestCase):
    def test_plugin_manifests(self):
        self.assertEqual(len(PLUGIN_JSONS), 19)
        for path in PLUGIN_JSONS:
            slug = path.parents[1].name
            d = load(path)
            with self.subTest(slug=slug):
                self.assertTrue(d.get("displayName"), "displayName is what the card shows; without it the card falls back to the lowercase name")
                self.assertGreaterEqual(len(d["description"]), 40)
                self.assertLessEqual(len(d["description"]), 200)
                self.assertIn(TERMS[slug], norm(d["description"][:60]), "description must lead with the primary term")
                kws = d["keywords"]
                self.assertTrue(4 <= len(kws) <= 10, kws)
                self.assertEqual(len(set(kws)), len(kws))
                for k in kws + d["tags"]:
                    self.assertRegex(k, KEBAB)
                    self.assertLessEqual(len(k), 30)
                self.assertIn(slug, kws)
                self.assertTrue(1 <= len(d["tags"]) <= 5)
                self.assertRegex(d["category"], KEBAB)

    def test_marketplace_matches_manifests(self):
        names = [e["name"] for e in MARKETPLACE["plugins"]]
        self.assertEqual(len(names), 17)
        self.assertEqual(len(set(names)), len(names))
        for e in MARKETPLACE["plugins"]:
            with self.subTest(slug=e["name"]):
                d = load(ROOT / e["source"] / ".cursor-plugin" / "plugin.json")
                for key in ("description", "keywords", "category", "tags"):
                    self.assertEqual(e[key], d[key], f"{key} differs between marketplace.json and plugin.json")


class Microsoft(unittest.TestCase):
    def test_held_back_products_stay_held_back(self):
        for p in PRODUCTS:
            self.assertEqual(not p.get("build", True), p["slug"] in HELD_BACK, p["slug"])

    def test_short_and_long_descriptions(self):
        gen = {}
        for p in PRODUCTS:
            if not p.get("build", True):
                continue
            manifest = load(OUT / p["slug"] / "manifest.json")
            short, full = manifest["description"]["short"], manifest["description"]["full"]
            with self.subTest(slug=p["slug"]):
                self.assertEqual(short, p["shortDescription"])
                self.assertLessEqual(len(short), 80)
                self.assertNotRegex(short, r"https?://|[^\x00-\x7f]")
                self.assertNotRegex(short, r"(?i)\bapp\b(?!\s+store)", "Teams Store guideline: do not use the word app in the short description")
                self.assertNotIn(p["displayName"].lower(), short.lower(), "do not repeat the app name in the short description")
                self.assertIn(TERMS[p["slug"]], norm(short[:40]), "short description must lead with the primary term")
                self.assertTrue(short.endswith("."))
                self.assertNotIn(short, full, "the short description must not be repeated in the long description")
                self.assertLessEqual(len(full), 4000)
                self.assertLessEqual(len(full.split()), 500)
                self.assertIn(TERMS[p["slug"]], norm(full[:60]), "long description must lead with the primary term")
                self.assertIn("Microsoft 365 Copilot", full)
                self.assertIn("**Ask Copilot to:**", full)
                self.assertEqual(MS_PRODUCT_NAMES.search(p["displayName"]), None, "no Microsoft product name in the app name")
                self.assertLessEqual(len(p["displayName"]), 30)
                gen[p["slug"]] = short
        self.assertEqual(len(set(gen.values())), len(gen), "short descriptions must differ between listings")

    def test_keywords_and_categories(self):
        for p in PRODUCTS:
            with self.subTest(slug=p["slug"]):
                self.assertTrue(1 <= len(p["categories"]) <= 2, "certification policy 100.2.1: at most two categories")
                kws = p["keywords"]
                self.assertTrue(2 <= len(kws) <= 5, kws)
                self.assertEqual(len({k.lower() for k in kws}), len(kws))
                banned = {p["displayName"].lower()} | {c.lower() for c in p["categories"]}
                for k in kws:
                    self.assertNotIn(k.lower(), banned, "policy 100.2.2: names and categories are not keywords")
                    self.assertLessEqual(len(k), 40)
                    self.assertNotRegex(k, r"[^\x00-\x7f]")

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
        result = subprocess.run([sys.executable, str(ROOT / "scripts" / "gen_m365_agents.py"), str(ROOT), "--check"], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


class Registry(unittest.TestCase):
    def test_proposed_titles_and_descriptions(self):
        slugs = set()
        for e in REGISTRY["entries"]:
            slugs.add(e["slug"])
            if not e.get("proposed"):
                self.assertEqual(e["slug"], "safemeet", "only SafeMeet has no registry entry")
                continue
            title, desc = e["proposed"]["title"], e["proposed"]["description"]
            with self.subTest(entry=e["registryName"]):
                self.assertTrue(1 <= len(desc) <= 100, f"description is {len(desc)} characters")
                self.assertTrue(1 <= len(title) <= 100)
                self.assertIn(TERMS[e["slug"]], norm(desc[:60]), "registry description must lead with the primary term")
                self.assertIn(TERMS[e["slug"]], norm(title))
                self.assertRegex(e["registryName"], r"^[a-zA-Z0-9.-]+/[a-zA-Z0-9._-]+$")
                self.assertTrue(1 <= len(e["live"]["description"]) <= 100)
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
        result = subprocess.run([sys.executable, str(ROOT / "scripts" / "gen_registry_copy.py"), str(ROOT), "--check"], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_the_check_can_fail(self):
        """A description over 100 characters is caught by the same rule."""
        too_long = "x" * 101
        self.assertFalse(1 <= len(too_long) <= 100)
        self.assertIsNotNone(BANNED_CLAIMS.search("The best uptime monitoring"))
        self.assertIsNotNone(COMPETITORS.search("a Calendly alternative"))


if __name__ == "__main__":
    unittest.main()
