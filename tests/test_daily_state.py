"""Fail-closed tests for Daily State written editions. No network."""

import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import daily_state  # noqa: E402


DATE = "2026-11-08"
EPISODE_ID = "4BrflfgytoeU5dAro96ig7"
EPISODE_URL = "https://open.spotify.com/episode/" + EPISODE_ID
EDITION_URL = "https://www.signalandnoise.email/daily-state/2026-11-08/"
SCRIPT_SHA = "15e371c987882d228c1700c6cf2a91b7eb3b3fa204b1d94aac0a25e7b157b33f"
SOURCES_SHA = "55ca2f6ec889c88fa3f62dd35b5982304ec189ce91aed13ccddf72ad0df1225b"
RUN_SHA = "b1bb60187258f6687b278f02adda1e86b20c2309e9108f5533abd50471806fd5"
SHOW_ID = "1AC7qV1tyVIICLtJVwBapp"
HOUSE = "AI-generated \u00b7 may contain errors"
SCRIPT_DISCLAIMER = "AI-generated; may contain errors."


def load_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def dump_json(path, obj):
    Path(path).write_text(json.dumps(obj, indent=2) + "\n", encoding="utf-8")


def reseal(directory):
    directory = Path(directory)
    edition = load_json(directory / "edition.json")
    edition["hashes"]["script_sha256"] = daily_state.sha256_bytes(
        (directory / "script.txt").read_bytes()
    )
    edition["hashes"]["sources_sha256"] = daily_state.sha256_bytes(
        (directory / "sources.json").read_bytes()
    )
    edition["hashes"]["qa_sha256"] = daily_state.sha256_bytes(
        (directory / "qa.json").read_bytes()
    )
    dump_json(directory / "edition.json", edition)


def mutate_qa(directory, fn):
    path = Path(directory) / "qa.json"
    qa = load_json(path)
    fn(qa)
    dump_json(path, qa)
    edition = load_json(Path(directory) / "edition.json")
    edition["hashes"]["run_sha256"] = qa["run_sha256"]
    dump_json(Path(directory) / "edition.json", edition)
    reseal(directory)


def mutate_sources(directory, fn, sync_count=True):
    path = Path(directory) / "sources.json"
    sources = load_json(path)
    fn(sources)
    dump_json(path, sources)
    if sync_count:
        qa_path = Path(directory) / "qa.json"
        qa = load_json(qa_path)
        qa["source_count"] = len(sources["urls"])
        dump_json(qa_path, qa)
    reseal(directory)


def mutate_edition(directory, fn):
    path = Path(directory) / "edition.json"
    edition = load_json(path)
    fn(edition)
    dump_json(path, edition)


def retarget(directory, iso_date, episode_id):
    directory = Path(directory)
    sources = load_json(directory / "sources.json")
    sources["date"] = iso_date
    dump_json(directory / "sources.json", sources)
    qa = load_json(directory / "qa.json")
    qa["date"] = iso_date
    dump_json(directory / "qa.json", qa)
    episode_url = "https://open.spotify.com/episode/" + episode_id
    title = "Daily State of AI - " + iso_date
    edition = load_json(directory / "edition.json")
    edition["date"] = iso_date
    edition["title"] = title
    edition["canonical_url"] = "https://www.signalandnoise.email/daily-state/%s/" % iso_date
    edition["episode_id"] = episode_id
    edition["episode_url"] = episode_url
    edition["verified_at"] = iso_date + "T17:53Z"
    edition["verification"]["checked_at"] = edition["verified_at"]
    edition["verification"]["episode"] = {
        "title": title,
        "canonical_url": episode_url,
        "id": episode_id,
    }
    edition["verification"]["show"]["episodes"] = [{
        "id": episode_id,
        "title": title,
        "uri": "spotify:episode:" + episode_id,
    }]
    dump_json(directory / "edition.json", edition)
    reseal(directory)


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.script_depth = 0
        self.capture = None
        self.buf = []
        self.script_paragraphs = []
        self.h1 = None
        self.disclaimer = None
        self.anchors = []
        self.anchor_at = None
        self.metas = []
        self.links = []
        self.times = []
        self.time_at = None
        self.story_titles = []
        self.forbidden = []
        self.title = None

    def handle_starttag(self, tag, attrs):
        attr = dict(attrs)
        self.stack.append((tag, attr))
        if tag in ("iframe", "script"):
            self.forbidden.append(tag)
        classes = attr.get("class", "").split()
        if tag == "div" and "script" in classes:
            self.script_depth += 1
        if tag == "title":
            self.capture = "title"
            self.buf = []
        elif tag == "h1":
            self.capture = "h1"
            self.buf = []
        elif tag == "h3":
            self.capture = "h3"
            self.buf = []
        elif tag == "p" and self.script_depth:
            self.capture = "script-p"
            self.buf = []
        elif tag == "p" and "disclaimer" in classes:
            self.capture = "disclaimer"
            self.buf = []
        if tag == "a":
            self.anchors.append({"attrs": attr, "text": ""})
            self.anchor_at = len(self.anchors) - 1
        if tag == "meta":
            self.metas.append(attr)
        if tag == "link":
            self.links.append(attr)
        if tag == "time":
            self.times.append({"datetime": attr.get("datetime"), "text": ""})
            self.time_at = len(self.times) - 1

    def handle_endtag(self, tag):
        if self.capture == "script-p" and tag == "p":
            self.script_paragraphs.append("".join(self.buf))
            self.capture = None
        elif self.capture == "h1" and tag == "h1":
            self.h1 = "".join(self.buf)
            self.capture = None
        elif self.capture == "h3" and tag == "h3":
            self.story_titles.append("".join(self.buf))
            self.capture = None
        elif self.capture == "disclaimer" and tag == "p":
            self.disclaimer = "".join(self.buf)
            self.capture = None
        elif self.capture == "title" and tag == "title":
            self.title = "".join(self.buf)
            self.capture = None
        if tag == "a":
            self.anchor_at = None
        if tag == "time":
            self.time_at = None
        if (
            tag == "div" and self.stack
            and self.stack[-1][0] == "div"
            and "script" in self.stack[-1][1].get("class", "").split()
        ):
            self.script_depth -= 1
        if self.stack:
            self.stack.pop()

    def handle_data(self, data):
        if self.capture:
            self.buf.append(data)
        if self.anchor_at is not None:
            self.anchors[self.anchor_at]["text"] += data
        if self.time_at is not None:
            self.times[self.time_at]["text"] += data


def parse_page(text):
    page = Page()
    page.feed(text)
    return page


def meta_map(page):
    found = {}
    for item in page.metas:
        key = item.get("property") or item.get("name") or item.get("http-equiv")
        if key:
            found[key] = item.get("content")
    return found


def minimal_run(**overrides):
    gate = [{"name": name, "ok": True, "detail": "checked"} for name in daily_state.NAMED_GATES]
    attempt = {
        "accepted": True,
        "semantic_qa": "pass",
        "gate": [dict(item) for item in gate],
        "model": "hidden",
    }
    run = {
        "date": DATE,
        "status": "ok",
        "semantic_qa": "pass",
        "sources": "ok",
        "source_count": 4,
        "gate": gate,
        "attempts": [attempt],
        "model": "should-not-leak",
        "telegram": "sent",
        "bundle_file": "/private/conversation_bundle.v1.json",
    }
    run.update(overrides)
    return run


STUB_HOME = """<!doctype html>
<html lang="en"><head><title>Signal &amp; Noise</title></head>
<body>
<main>
<section class="latest"><h2>Essay</h2></section>
<section class="latest daily-latest"></section>
<section class="recent"><h2>Recent</h2></section>
</main>
</body></html>
"""


def seed_home(root):
    (Path(root) / "index.html").write_text(STUB_HOME, encoding="utf-8")


class DailyStateTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        seed_home(self.root)

    def tearDown(self):
        self.tmp.cleanup()

    def copy_edition(self, iso_date=DATE, episode_id=None):
        source = ROOT / "content" / "daily-state" / DATE
        dest = self.root / "content" / "daily-state" / iso_date
        if dest.is_symlink():
            dest.unlink()
        elif dest.exists():
            shutil.rmtree(dest)
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.mkdir()
        for name in daily_state.CONTENT_FILES:
            shutil.copyfile(source / name, dest / name)
        if iso_date != DATE:
            retarget(dest, iso_date, episode_id or ("B" * 22))
        return dest

    def generated(self):
        return self.root / "daily-state"

    def assert_no_output(self):
        self.assertFalse(self.generated().exists(), "invalid input wrote edition HTML")

    def hold(self):
        with self.assertRaises(daily_state.Hold) as caught:
            daily_state.publish(str(self.root), write=True)
        self.assert_no_output()
        return str(caught.exception)

    def test_today_fixture_page(self):
        directory = ROOT / "content" / "daily-state" / DATE
        script = (directory / "script.txt").read_bytes()
        sources_bytes = (directory / "sources.json").read_bytes()
        self.assertEqual(hashlib.sha256(script).hexdigest(), SCRIPT_SHA)
        self.assertEqual(hashlib.sha256(sources_bytes).hexdigest(), SOURCES_SHA)
        self.assertEqual(len(script.decode("utf-8").split()), 645)

        loaded = daily_state.load_edition(str(ROOT), DATE)
        page_path = ROOT / "daily-state" / DATE / "index.html"
        html = page_path.read_text(encoding="utf-8")
        self.assertEqual(html, loaded["html"])
        self.assertEqual(html, daily_state.load_edition(str(ROOT), DATE)["html"])

        page = parse_page(html)
        self.assertEqual(page.h1, "Daily State of AI - 2026-11-08")
        source_paragraphs = daily_state.script_paragraphs(script.decode("utf-8"))
        self.assertEqual(source_paragraphs[-1], SCRIPT_DISCLAIMER)
        self.assertEqual(page.script_paragraphs, source_paragraphs[:-1])
        self.assertEqual(len(" ".join(source_paragraphs).split()), 645)
        self.assertEqual(
            len(" ".join(page.script_paragraphs).split()),
            645 - len(SCRIPT_DISCLAIMER.split()),
        )
        self.assertEqual(page.disclaimer, HOUSE)
        self.assertEqual(daily_state.count_ai_labels(html), 1)
        self.assertNotIn(SCRIPT_DISCLAIMER, page.script_paragraphs)
        self.assertNotIn(HOUSE, page.script_paragraphs)
        self.assertEqual(page.times[0]["datetime"], DATE)
        self.assertEqual(page.times[0]["text"], "November 8, 2026")
        self.assertNotIn("T17:53", html)

        audio = [item for item in page.anchors if item["text"].strip() == "Audio on Spotify"]
        self.assertEqual(len(audio), 1)
        self.assertEqual(audio[0]["attrs"], {"href": EPISODE_URL})
        sources = [item for item in page.anchors if item["text"].strip() == "Sources"]
        self.assertEqual(len(sources), 0)
        self.assertIn('<section class="sources">', html)
        self.assertIn("<h2>Sources</h2>", html)
        self.assertNotIn('<a href="/daily-state/%s/sources/">Sources</a>' % DATE, html)
        self.assertEqual(html.count(EPISODE_URL), 1)
        self.assertNotIn("open.spotify.com/show", html)
        self.assertNotIn("app.link", html.lower())
        self.assertEqual(page.forbidden, [])
        self.assertNotIn("<iframe", html.lower())
        self.assertNotIn("<script", html.lower())
        self.assertNotIn('http-equiv="refresh"', html.lower())
        self.assertNotIn("onclick", html.lower())
        self.assertNotIn("window.location", html)

        source_doc = load_json(directory / "sources.json")
        self.assertEqual(page.story_titles, [story["title"] for story in source_doc["stories"]])
        hrefs = [item["attrs"].get("href") for item in page.anchors]
        for url in source_doc["urls"]:
            self.assertEqual(hrefs.count(url), 1)
        self.assertEqual(len(source_doc["urls"]), 4)
        self.assertEqual(len(source_doc["stories"]), 2)

        metas = meta_map(page)
        self.assertEqual(metas["og:url"], EDITION_URL)
        self.assertEqual(metas["og:title"], "Daily State of AI - 2026-11-08")
        self.assertEqual(metas["og:type"], "article")
        self.assertEqual(metas["og:site_name"], "Signal & Noise")
        self.assertEqual(metas["twitter:card"], "summary_large_image")
        self.assertEqual(metas["twitter:title"], "Daily State of AI - 2026-11-08")
        self.assertIn("twitter:description", metas)
        self.assertTrue(metas["og:image"].startswith("https://www.signalandnoise.email/assets/preview.png?v="))
        self.assertEqual(metas["twitter:image"], metas["og:image"])
        self.assertNotIn("article:published_time", metas)
        canonical = [item["href"] for item in page.links if item.get("rel") == "canonical"]
        self.assertEqual(canonical, [EDITION_URL])
        self.assertEqual(canonical[0], metas["og:url"])
        css = [item["href"] for item in page.links if item.get("rel") == "stylesheet"]
        self.assertEqual(len(css), 1)
        self.assertTrue(css[0].startswith("../../styles.css?v="), css)
        href = css[0].split("?", 1)[0]
        self.assertEqual(href, "../../styles.css")
        self.assertTrue((page_path.parent / href).resolve().is_file())
        image_path = ROOT / "assets" / "preview.png"
        self.assertTrue(image_path.is_file())
        self.assertIn(page.h1, page.title)
        self.assertNotIn("Final say, editorial judgment, and errors are mine", html)
        self.assertIn("published verbatim, and may contain errors", html)

        listing = (ROOT / "daily-state" / "index.html").read_text(encoding="utf-8")
        listed = parse_page(listing)
        self.assertEqual(listed.h1, "Daily State of AI")
        self.assertIn(DATE + "/", [item["attrs"].get("href") for item in listed.anchors])
        self.assertIn("../styles.css", listing)
        feed = (ROOT / "feed.xml").read_text(encoding="utf-8")
        archive = (ROOT / "archive" / "index.html").read_text(encoding="utf-8")
        self.assertNotIn("/daily-state/", feed)
        # Header/footer chrome may link to Daily State; the issue list must not.
        archive_main = archive[archive.index("<main>"):archive.index("</main>")]
        self.assertNotIn("daily-state/", archive_main)
        self.assertIn("<h2>November 2026</h2>", listing)

    def _css_decls(self):
        css = re.sub(r"/\*.*?\*/", "", (ROOT / "styles.css").read_text(encoding="utf-8"), flags=re.S)
        decls_by_selector = {}
        for selectors, body in re.findall(r"([^{}]+)\{([^{}]+)\}", css):
            decls = {}
            for part in body.split(";"):
                if ":" in part:
                    prop, value = part.split(":", 1)
                    decls[prop.strip()] = value.strip()
            for selector in selectors.split(","):
                decls_by_selector[selector.strip()] = decls
        return decls_by_selector

    def test_prompt_pre_wraps_in_shared_stylesheet(self):
        """The prompt sits in <figure><blockquote><pre>. Wrap it on both selectors so a cached pre-#76 stylesheet still wraps."""
        decls_by_selector = self._css_decls()
        for selector in ("article figure.ds-prompt pre", "article blockquote pre"):
            decls = decls_by_selector.get(selector, {})
            self.assertEqual(decls.get("white-space"), "pre-wrap", f"{selector} must wrap")
            self.assertEqual(decls.get("overflow-wrap"), "anywhere", f"{selector} must wrap")
            self.assertEqual(decls.get("word-break"), "normal", f"{selector} must wrap")
            self.assertEqual(decls.get("overflow-x"), "visible", f"{selector} must wrap")
            self.assertEqual(decls.get("max-width"), "100%", f"{selector} must bind width")
            self.assertEqual(decls.get("min-width"), "0", f"{selector} must be allowed to shrink")
        figure = decls_by_selector.get("article figure.ds-prompt", {})
        self.assertEqual(figure.get("max-width"), "100%")
        self.assertEqual(figure.get("min-width"), "0")

    def test_prompt_box_has_minimal_prompt_label(self):
        """The prompt box carries a visible, accessible 'Minimal prompt' eyebrow."""
        decls_by_selector = self._css_decls()
        figure = decls_by_selector.get("article figure.ds-prompt", {})
        self.assertEqual(figure.get("border-left"), "3px solid var(--sun)")
        label = decls_by_selector.get("article figure.ds-prompt .ds-prompt-label", {})
        self.assertEqual(label.get("text-transform"), "uppercase")
        self.assertEqual(label.get("font-family"), "var(--sans)")
        self.assertEqual(label.get("letter-spacing"), "0.08em")
        pages = [
            ROOT / "daily-state" / "2026-11-22" / "index.html",
            ROOT / "daily-state" / "2026-11-21" / "index.html",
            ROOT / "daily-state" / "2026-11-20" / "neon" / "index.html",
        ]
        caption = '<figcaption class="kicker ds-prompt-label">Minimal prompt</figcaption>'
        for path in pages:
            html = path.read_text(encoding="utf-8")
            self.assertIn('<figure class="ds-prompt">', html, path)
            self.assertIn(caption, html, path)
            figure_html = re.search(r'<figure class="ds-prompt">(.*?)</figure>', html, re.S)
            self.assertIsNotNone(figure_html, path)
            inner = figure_html.group(1)
            self.assertIn(caption, inner)
            self.assertIn("<blockquote>", inner)
            self.assertLess(inner.index(caption), inner.index("<blockquote>"))
            # The pre must stay inside blockquote so article blockquote pre still wraps.
            block = re.search(r"<blockquote>(.*?)</blockquote>", inner, re.S)
            self.assertIsNotNone(block, path)
            self.assertIn("<pre>", block.group(1))

    def test_disclaimer_sits_under_the_top_links(self):
        """The house label is a small muted line under the top links, once, not below the script."""
        decls = self._css_decls().get("article p.disclaimer", {})
        self.assertEqual(decls.get("font-family"), "var(--sans)")
        self.assertEqual(decls.get("font-size"), "0.85rem")
        self.assertEqual(decls.get("color"), "var(--muted)")
        pages = [
            ROOT / "daily-state" / iso_date / "index.html"
            for iso_date in daily_state.list_edition_dates(str(ROOT))
        ]
        pages.append(ROOT / "daily-state" / "2026-11-20" / "neon" / "index.html")
        for path in pages:
            html = path.read_text(encoding="utf-8")
            marker = '<p class="disclaimer">'
            self.assertEqual(html.count(marker), 1, path)
            self.assertLess(html.index(marker), html.index('<div class="script">'), path)
            self.assertGreater(html.index(marker), html.index("<article>"), path)
            # After the last top-link paragraph (Spotify / Short / Audit / audio), before the script.
            head = html[html.index("<article>"):html.index('<div class="script">')]
            self.assertIn(marker, head, path)
            self.assertNotIn(marker, html[html.index('<div class="script">'):])

    def test_headline_is_the_visual_title_when_present(self):
        """Headline pages promote p.ds-headline and demote the h1 to a kicker."""
        css = re.sub(r"/\*.*?\*/", "", (ROOT / "styles.css").read_text(encoding="utf-8"), flags=re.S)
        self.assertIn("article:has(> p.ds-headline) > p.kicker", css)
        self.assertIn("article:has(> p.ds-headline) > h1", css)
        self.assertRegex(css, r"article:has\(> p\.ds-headline\) > p\.kicker\s*\{[^}]*display:\s*none")
        self.assertRegex(css, r"article:has\(> p\.ds-headline\) > h1\s*\{[^}]*text-transform:\s*uppercase")
        self.assertRegex(css, r"article p\.ds-headline\s*\{[^}]*font-size:\s*2rem")
        self.assertRegex(css, r"article p\.ds-headline\s*\{[^}]*font-weight:\s*700")

    def test_article_links_and_source_urls_wrap(self):
        """Long source URLs and other article links must wrap at phone width via styles.css."""
        css = re.sub(r"/\*.*?\*/", "", (ROOT / "styles.css").read_text(encoding="utf-8"), flags=re.S)
        rules = re.findall(r"([^{}]+)\{([^{}]+)\}", css)
        wrapped = set()
        for selectors, body in rules:
            decls = {}
            for part in body.split(";"):
                if ":" in part:
                    prop, value = part.split(":", 1)
                    decls[prop.strip()] = value.strip()
            if decls.get("overflow-wrap") != "anywhere":
                continue
            for selector in selectors.split(","):
                wrapped.add(selector.strip())
        for selector in ("article a", "article li"):
            self.assertIn(selector, wrapped, f"{selector} must set overflow-wrap: anywhere")

    def test_public_qa_projection_drops_private_fields(self):
        projected = daily_state.project_qa(minimal_run(), RUN_SHA, DATE, 4)
        committed = load_json(ROOT / "content" / "daily-state" / DATE / "qa.json")
        self.assertEqual(committed, projected)
        self.assertEqual(set(projected), daily_state.QA_KEYS)
        blob = json.dumps(projected)
        self.assertNotIn("telegram", blob)
        self.assertNotIn("should-not-leak", blob)
        self.assertNotIn("bundle_file", blob)
        self.assertEqual(projected["run_sha256"], RUN_SHA)
        self.assertEqual([item["name"] for item in projected["gate"]], list(daily_state.NAMED_GATES))
        self.assertTrue(all(item["ok"] is True and set(item) == {"name", "ok"} for item in projected["gate"]))

    def test_episode_selection_uses_exact_title(self):
        yesterday = "1" * 22
        today = EPISODE_ID
        latest = "2" * 22
        episodes = [
            {"id": yesterday, "title": "Daily State of AI - 2026-11-07", "uri": "spotify:episode:" + yesterday},
            {"id": today, "title": "Daily State of AI - " + DATE, "uri": "spotify:episode:" + today},
            {"id": latest, "title": "Daily State of AI - 2026-11-09", "uri": "spotify:episode:" + latest},
        ]
        chosen = daily_state.select_episode(episodes, "Daily State of AI - " + DATE)
        self.assertEqual(chosen["id"], today)
        self.assertNotEqual(chosen["id"], episodes[0]["id"])
        self.assertNotEqual(chosen["id"], episodes[-1]["id"])
        with self.assertRaises(daily_state.Hold):
            daily_state.select_episode(episodes[:1] + episodes[2:], "Daily State of AI - " + DATE)

        def fetcher(url):
            if "/episode/" in url:
                return {
                    "title": "Daily State of AI - " + DATE,
                    "canonical_url": EPISODE_URL,
                    "id": today,
                }
            return {"episodes": episodes}

        found = daily_state.verify_public_episode(
            fetcher, DATE, EPISODE_URL, "https://open.spotify.com/show/" + SHOW_ID
        )
        self.assertEqual(found["id"], today)

    def test_episode_selection_accepts_a_headed_spotify_title(self):
        yesterday = "1" * 22
        today = EPISODE_ID
        latest = "2" * 22
        date_title = "Daily State of AI - " + DATE
        headed = "AI Is Built for Discovery, Not Everyday Reliability | " + date_title
        episodes = [
            {"id": yesterday, "title": "Daily State of AI - 2026-11-07", "uri": "spotify:episode:" + yesterday},
            {"id": today, "title": headed, "uri": "spotify:episode:" + today},
            {"id": latest, "title": "Daily State of AI - 2026-11-09", "uri": "spotify:episode:" + latest},
        ]
        chosen = daily_state.select_episode(episodes, date_title)
        self.assertEqual(chosen["id"], today)
        self.assertTrue(daily_state.spotify_episode_title_matches(headed, DATE))
        self.assertTrue(daily_state.spotify_episode_title_matches(date_title, DATE))
        self.assertFalse(daily_state.spotify_episode_title_matches("Daily State of AI - 2026-11-07", DATE))
        self.assertFalse(daily_state.spotify_episode_title_matches(" | " + date_title, DATE))

        def fetcher(url):
            if "/episode/" in url:
                return {
                    "title": headed,
                    "canonical_url": EPISODE_URL,
                    "id": today,
                }
            return {"episodes": episodes}

        found = daily_state.verify_public_episode(
            fetcher, DATE, EPISODE_URL, "https://open.spotify.com/show/" + SHOW_ID
        )
        self.assertEqual(found["id"], today)

        # Two matching titles for the same date is ambiguous.
        doubled = episodes + [{"id": "3" * 22, "title": date_title, "uri": "spotify:episode:" + ("3" * 22)}]
        with self.assertRaises(daily_state.Hold):
            daily_state.select_episode(doubled, date_title)

    def test_episode_identity_failures_hold(self):
        yesterday = "1" * 22
        latest = "2" * 22
        decoys = [
            {"id": yesterday, "title": "Daily State of AI - 2026-11-07", "uri": "spotify:episode:" + yesterday},
            {"id": EPISODE_ID, "title": "Daily State of AI - " + DATE, "uri": "spotify:episode:" + EPISODE_ID},
            {"id": latest, "title": "Daily State of AI - 2026-11-09", "uri": "spotify:episode:" + latest},
        ]

        def fetcher_factory(episode_doc, show_doc=None, boom=None):
            def fetcher(url):
                if boom:
                    raise boom
                if "/episode/" in url:
                    return episode_doc
                return show_doc if show_doc is not None else {"episodes": decoys}
            return fetcher

        show = "https://open.spotify.com/show/" + SHOW_ID
        cases = [
            (fetcher_factory({"title": "Daily State of AI - 2026-11-07", "canonical_url": EPISODE_URL, "id": EPISODE_ID}), EPISODE_URL, "yesterday"),
            (fetcher_factory({"title": "Daily State of AI - " + DATE, "canonical_url": "https://open.spotify.com/show/" + SHOW_ID, "id": EPISODE_ID}), EPISODE_URL, "canonical"),
            (fetcher_factory(
                {"title": "Daily State of AI - " + DATE, "canonical_url": EPISODE_URL, "id": EPISODE_ID},
                {"episodes": [{
                    "id": "3" * 22,
                    "title": "Daily State of AI - " + DATE,
                    "uri": "spotify:episode:" + ("3" * 22),
                }]},
            ), EPISODE_URL, "show"),
            (fetcher_factory(None, boom=TimeoutError("timed out")), EPISODE_URL, "fetch"),
            (fetcher_factory("not-a-document"), EPISODE_URL, "parse"),
        ]
        for fetcher, episode_url, label in cases:
            with self.subTest(label=label):
                with self.assertRaises(daily_state.Hold):
                    daily_state.verify_public_episode(fetcher, DATE, episode_url, show)
        with self.assertRaises(daily_state.Hold):
            daily_state.verify_public_episode(
                fetcher_factory({}), DATE, "https://open.spotify.com/show/" + SHOW_ID, show
            )
        with self.assertRaises(daily_state.Hold):
            daily_state.verify_public_episode(
                fetcher_factory({}), DATE, "https://spotify.app.link/episode", show
            )

    def test_recorded_episode_gates_write_nothing(self):
        self.copy_edition()
        reason = self._hold_after(lambda directory: mutate_edition(
            directory, lambda edition: edition.__setitem__("episode_url", "https://open.spotify.com/show/" + SHOW_ID)
        ))
        self.assertIn("episode", reason.lower())

        self.copy_edition()
        self._hold_after(lambda directory: mutate_edition(
            directory, lambda edition: edition.__setitem__("spotify_episode_fallback", True)
        ))

        self.copy_edition()
        self._hold_after(lambda directory: mutate_edition(directory, lambda edition: edition.pop("episode_url")))

        self.copy_edition()
        self._hold_after(lambda directory: mutate_edition(
            directory,
            lambda edition: edition["verification"]["episode"].__setitem__(
                "title", "Daily State of AI - 2026-11-07"
            ),
        ))

        self.copy_edition()
        self._hold_after(lambda directory: mutate_edition(
            directory,
            lambda edition: edition["verification"]["episode"].__setitem__(
                "canonical_url", "https://open.spotify.com/episode/" + ("A" * 22)
            ),
        ))

        self.copy_edition()
        self._hold_after(lambda directory: mutate_edition(
            directory,
            lambda edition: edition["verification"]["show"]["episodes"][0].__setitem__("id", "C" * 22),
        ))

    def _hold_after(self, mutate):
        directory = self.root / "content" / "daily-state" / DATE
        mutate(directory)
        with self.assertRaises(daily_state.Hold) as caught:
            daily_state.publish(str(self.root), write=True)
        self.assert_no_output()
        return str(caught.exception)

    def test_missing_empty_and_bad_inputs_write_nothing(self):
        self.copy_edition()
        (self.root / "content" / "daily-state" / DATE / "script.txt").unlink()
        self.hold()

        shutil.rmtree(self.root / "content")
        self.copy_edition()
        script = self.root / "content" / "daily-state" / DATE / "script.txt"
        script.write_text("", encoding="utf-8")
        reseal(script.parent)
        self.hold()

        shutil.rmtree(self.root / "content")
        self.copy_edition()
        script = self.root / "content" / "daily-state" / DATE / "script.txt"
        script.write_bytes(b"\xff\xfe not utf-8")
        reseal(script.parent)
        self.hold()

        shutil.rmtree(self.root / "content")
        self.copy_edition()
        sources = self.root / "content" / "daily-state" / DATE / "sources.json"
        sources.write_text("{", encoding="utf-8")
        reseal(sources.parent)
        self.hold()

        real_open = os.open

        def denied(path, flags, *args, **kwargs):
            if str(path).endswith("script.txt"):
                raise PermissionError("denied")
            return real_open(path, flags, *args, **kwargs)

        shutil.rmtree(self.root / "content")
        self.copy_edition()
        os.open = denied
        try:
            self.hold()
        finally:
            os.open = real_open

    def test_qa_and_source_failures_write_nothing(self):
        mutations = [
            lambda qa: qa.__setitem__("status", "fail"),
            lambda qa: qa.__setitem__("status", None),
            lambda qa: qa.__setitem__("semantic_qa", "fail"),
            lambda qa: qa.__setitem__("semantic_qa", None),
            lambda qa: qa.pop("semantic_qa"),
            lambda qa: qa.__setitem__("sources", "fail"),
            lambda qa: qa.__setitem__("source_count", "4"),
            lambda qa: qa.__setitem__("source_count", 3),
            lambda qa: qa.__setitem__("date", "2026-11-07"),
            lambda qa: qa.__setitem__("gate", []),
            lambda qa: qa.__setitem__("gate", qa["gate"][:-1]),
            lambda qa: qa["gate"].append(dict(qa["gate"][0])),
            lambda qa: qa["gate"][0].__setitem__("ok", False),
            lambda qa: qa["gate"][0].__setitem__("ok", "false"),
            lambda qa: qa["gate"][0].__setitem__("ok", "true"),
            lambda qa: qa.__setitem__("schema_version", 2),
            lambda qa: qa.__setitem__("telegram", "sent"),
        ]
        for mutate in mutations:
            with self.subTest(mutate=getattr(mutate, "__code__", mutate).co_consts):
                shutil.rmtree(self.root / "content", ignore_errors=True)
                shutil.rmtree(self.generated(), ignore_errors=True)
                self.copy_edition()
                mutate_qa(self.root / "content" / "daily-state" / DATE, mutate)
                self.hold()

        shutil.rmtree(self.root / "content")
        self.copy_edition()
        mutate_sources(
            self.root / "content" / "daily-state" / DATE,
            lambda sources: sources.__setitem__("date", "2026-11-07"),
            sync_count=False,
        )
        self.hold()

        shutil.rmtree(self.root / "content")
        self.copy_edition()
        mutate_sources(
            self.root / "content" / "daily-state" / DATE,
            lambda sources: sources["stories"][0].__setitem__("title", "  "),
        )
        self.hold()

        shutil.rmtree(self.root / "content")
        self.copy_edition()
        mutate_sources(
            self.root / "content" / "daily-state" / DATE,
            lambda sources: sources["urls"].pop(),
        )
        self.hold()

    def test_run_schema_failures_do_not_project_a_pass(self):
        base = minimal_run()
        with self.assertRaises(daily_state.Hold):
            broken = minimal_run()
            del broken["attempts"]
            daily_state.project_qa(broken, RUN_SHA, DATE, 4)
        with self.assertRaises(daily_state.Hold):
            broken = minimal_run()
            del broken["semantic_qa"]
            daily_state.project_qa(broken, RUN_SHA, DATE, 4)
        with self.assertRaises(daily_state.Hold):
            broken = minimal_run()
            broken["attempts"] = [{
                "accepted": False,
                "semantic_qa": "pass",
                "gate": broken["gate"],
            }]
            daily_state.project_qa(broken, RUN_SHA, DATE, 4)
        with self.assertRaises(daily_state.Hold):
            broken = minimal_run()
            broken["attempts"][0]["semantic_qa"] = "fail"
            daily_state.project_qa(broken, RUN_SHA, DATE, 4)
        with self.assertRaises(daily_state.Hold):
            broken = minimal_run()
            broken["gate"] = []
            daily_state.project_qa(broken, RUN_SHA, DATE, 4)
        with self.assertRaises(daily_state.Hold):
            broken = minimal_run()
            broken["gate"][0]["ok"] = "false"
            daily_state.project_qa(broken, RUN_SHA, DATE, 4)
        with self.assertRaises(daily_state.Hold):
            broken = minimal_run()
            broken["gate"][0]["ok"] = "true"
            daily_state.project_qa(broken, RUN_SHA, DATE, 4)
        with self.assertRaises(daily_state.Hold):
            broken = minimal_run()
            broken["source_count"] = 3
            daily_state.project_qa(broken, RUN_SHA, DATE, 4)
        reversed_run = minimal_run()
        reversed_run["gate"] = list(reversed(reversed_run["gate"]))
        projected = daily_state.project_qa(reversed_run, RUN_SHA, DATE, 4)
        self.assertEqual([item["name"] for item in projected["gate"]], list(daily_state.NAMED_GATES))
        self.assertNotIn("model", projected)
        self.assertEqual(base["status"], "ok")

    def test_dangerous_urls_are_rejected_and_write_nothing(self):
        rejected = [
            "javascript:alert(1)",
            "data:text/html,hi",
            "https://user:pass@example.com/a",
            "https://user@example.com/a",
            "http://example.com/a",
            "https://127.0.0.1/a",
            "https://10.1.2.3/a",
            "https://192.168.0.5/a",
            "https://localhost/a",
            "https://evil.app.link/x",
            "https://example.com/a#frag",
        ]
        for url in rejected:
            with self.subTest(url=url):
                with self.assertRaises(daily_state.Hold):
                    daily_state.validate_public_https_url(url)
                shutil.rmtree(self.root / "content", ignore_errors=True)
                shutil.rmtree(self.generated(), ignore_errors=True)
                self.copy_edition()

                def plant(sources, bad=url):
                    sources["urls"][0] = bad
                    sources["stories"][0]["urls"][0] = bad

                mutate_sources(self.root / "content" / "daily-state" / DATE, plant)
                self.hold()
        allowed = daily_state.validate_public_https_url("https://example.com/a?b=1&c=2")
        self.assertEqual(allowed, "https://example.com/a?b=1&c=2")

    def test_escaping_preserves_paragraphs_and_exact_hrefs(self):
        self.copy_edition()
        directory = self.root / "content" / "daily-state" / DATE
        paragraphs = [
            'Tom & Jerry <script>alert("xss")</script> say "hello" and \'goodbye\'.',
            "Unicode \u201cquotes\u201d \u2019 \u2014 \u2013 \u2026 stay words.",
            "**not markdown** and <em>not html</em>.",
            SCRIPT_DISCLAIMER,
        ]
        (directory / "script.txt").write_text("\n\n".join(paragraphs) + "\n", encoding="utf-8")
        mutate_sources(directory, lambda sources: sources.update({
            "urls": [
                "https://example.com/a?b=1&c=2",
                "https://x.com/example/status/1",
            ],
            "stories": [{
                "index": 1,
                "title": 'A & B <script>alert("t")</script>',
                "outlets": ["Q&A <outlet>"],
                "urls": [
                    "https://example.com/a?b=1&c=2",
                    "https://x.com/example/status/1",
                ],
            }],
        }))
        qa = load_json(directory / "qa.json")
        self.assertEqual(qa["source_count"], 2)
        result = daily_state.publish(str(self.root), write=True)
        self.assertGreater(result["wrote"], 0)
        html = (self.generated() / DATE / "index.html").read_text(encoding="utf-8")
        self.assertNotIn("<script", html.lower())
        self.assertIn("&amp;", html)
        self.assertIn("&lt;script&gt;", html)
        self.assertIn("&quot;", html)
        page = parse_page(html)
        self.assertEqual(page.script_paragraphs, paragraphs[:-1])
        self.assertNotIn(SCRIPT_DISCLAIMER, page.script_paragraphs)
        self.assertEqual(page.disclaimer, HOUSE)
        self.assertEqual(daily_state.count_ai_labels(html), 1)
        self.assertEqual(page.story_titles, ['A & B <script>alert("t")</script>'])
        hrefs = [item["attrs"].get("href") for item in page.anchors]
        self.assertIn("https://example.com/a?b=1&c=2", hrefs)
        self.assertIn("https://x.com/example/status/1", hrefs)
        self.assertEqual(
            [item["attrs"].get("href") for item in page.anchors if item["text"].strip() == "Audio on Spotify"],
            [EPISODE_URL],
        )
        metas = meta_map(page)
        self.assertIn("Tom & Jerry", metas["og:description"])
        self.assertIn("<script>", metas["og:description"])
        self.assertNotIn("<script", html.lower())
        self.assertEqual(metas["og:url"], EDITION_URL)
        self.assertEqual(page.times[0]["datetime"], DATE)
        self.assertIn("../../styles.css", html)
        self.assertTrue(metas["twitter:title"])
        self.assertTrue(metas["twitter:description"])
        self.assertTrue(metas["twitter:image"].startswith("https://"))

    def test_flat_urls_missing_from_stories_are_appended_once(self):
        self.copy_edition()
        directory = self.root / "content" / "daily-state" / DATE
        mutate_sources(directory, lambda sources: sources["stories"][0]["urls"].pop())
        daily_state.publish(str(self.root), write=True)
        html = (self.generated() / DATE / "index.html").read_text(encoding="utf-8")
        page = parse_page(html)
        self.assertIn("Other URLs", page.story_titles)
        dropped = "https://x.com/IntCyberDigest/status/2119380660238303715"
        hrefs = [item["attrs"].get("href") for item in page.anchors]
        self.assertEqual(hrefs.count(dropped), 1)

    def test_hash_symlink_traversal_and_schema_block_import(self):
        self.copy_edition()
        mutate_edition(
            self.root / "content" / "daily-state" / DATE,
            lambda edition: edition["hashes"].__setitem__(
                "script_sha256", "0" * 64
            ),
        )
        reason = self.hold()
        self.assertIn("script_sha256", reason)

        shutil.rmtree(self.root / "content")
        self.copy_edition()
        (self.root / "content" / "daily-state" / DATE / "qa.json").write_text(
            '{"date": "2026-11-08", "date": "2026-11-07"}\n',
            encoding="utf-8",
        )
        reseal(self.root / "content" / "daily-state" / DATE)
        self.hold()

        shutil.rmtree(self.root / "content")
        outside = self.root / "outside"
        outside.mkdir()
        for name in daily_state.CONTENT_FILES:
            shutil.copyfile(
                ROOT / "content" / "daily-state" / DATE / name,
                outside / name,
            )
        linked = self.root / "content" / "daily-state" / DATE
        linked.parent.mkdir(parents=True, exist_ok=True)
        linked.symlink_to(outside)
        self.hold()

        for bad in ("..", "2026-11-08/../../etc/passwd", "/tmp", "2026-02-31"):
            with self.subTest(bad=bad):
                with self.assertRaises(daily_state.Hold):
                    daily_state.load_edition(str(self.root), bad)

        real = daily_state._read_once
        calls = {"n": 0}

        def flaky(path):
            calls["n"] += 1
            data = real(path)
            if calls["n"] == 2:
                return data + b"\n"
            return data

        shutil.rmtree(self.root / "content")
        self.copy_edition()
        daily_state._read_once = flaky
        try:
            reason = self.hold()
        finally:
            daily_state._read_once = real
        self.assertIn("changed during read", reason)

        extra = self.root / "content" / "daily-state" / DATE / "run.json"
        # The hold above removed nothing from content. Replace with a clean copy.
        shutil.rmtree(self.root / "content")
        self.copy_edition()
        extra.write_text("{}", encoding="utf-8")
        self.hold()

    def test_identical_rerun_is_a_noop_and_same_day_changes_do_not_overwrite(self):
        self.copy_edition()
        first = daily_state.publish(str(self.root), write=True)
        self.assertGreater(first["wrote"], 0)
        edition_path = self.generated() / DATE / "index.html"
        listing_path = self.generated() / "index.html"
        edition_bytes = edition_path.read_bytes()
        listing_bytes = listing_path.read_bytes()
        edition_mtime = edition_path.stat().st_mtime_ns
        listing_mtime = listing_path.stat().st_mtime_ns
        second = daily_state.publish(str(self.root), write=True)
        self.assertTrue(second["noop"])
        self.assertEqual(second["wrote"], 0)
        self.assertEqual(edition_path.stat().st_mtime_ns, edition_mtime)
        self.assertEqual(listing_path.stat().st_mtime_ns, listing_mtime)

        script = self.root / "content" / "daily-state" / DATE / "script.txt"
        script.write_text(script.read_text(encoding="utf-8") + "\nA correction paragraph.\n", encoding="utf-8")
        reseal(script.parent)
        with self.assertRaises(daily_state.Hold):
            daily_state.publish(str(self.root), write=True)
        self.assertEqual(edition_path.read_bytes(), edition_bytes)
        self.assertEqual(listing_path.read_bytes(), listing_bytes)

        corrected = daily_state.publish(str(self.root), write=True, allow_correction=True)
        self.assertGreater(corrected["wrote"], 0)
        self.assertNotEqual(edition_path.read_bytes(), edition_bytes)
        self.assertIn("A correction paragraph.", edition_path.read_text(encoding="utf-8"))

    def test_invalid_new_edition_does_not_touch_listing_or_other_output(self):
        self.copy_edition()
        daily_state.publish(str(self.root), write=True)
        original_edition = (self.generated() / DATE / "index.html").read_bytes()
        original_listing = (self.generated() / "index.html").read_bytes()
        edition_mtime = (self.generated() / DATE / "index.html").stat().st_mtime_ns
        self.copy_edition("2026-11-07", "D" * 22)
        mutate_qa(
            self.root / "content" / "daily-state" / "2026-11-07",
            lambda qa: qa.__setitem__("status", "fail"),
        )
        with self.assertRaises(daily_state.Hold):
            daily_state.publish(str(self.root), write=True)
        self.assertEqual((self.generated() / DATE / "index.html").read_bytes(), original_edition)
        self.assertEqual((self.generated() / "index.html").read_bytes(), original_listing)
        self.assertEqual((self.generated() / DATE / "index.html").stat().st_mtime_ns, edition_mtime)
        self.assertFalse((self.generated() / "2026-11-07" / "index.html").exists())

        mutate_qa(
            self.root / "content" / "daily-state" / "2026-11-07",
            lambda qa: qa.__setitem__("status", "ok"),
        )
        daily_state.publish(str(self.root), write=True)
        self.assertTrue((self.generated() / "2026-11-07" / "index.html").is_file())
        listing = (self.generated() / "index.html").read_text(encoding="utf-8")
        self.assertLess(listing.index("2026-11-08/"), listing.index("2026-11-07/"))
        self.assertEqual((self.generated() / DATE / "index.html").read_bytes(), original_edition)
        self.assertEqual((self.generated() / DATE / "index.html").stat().st_mtime_ns, edition_mtime)

    def test_correction_flag_does_not_bypass_a_failed_gate(self):
        self.copy_edition()
        daily_state.publish(str(self.root), write=True)
        before = (self.generated() / DATE / "index.html").read_bytes()
        mutate_qa(
            self.root / "content" / "daily-state" / DATE,
            lambda qa: qa.__setitem__("semantic_qa", "fail"),
        )
        with self.assertRaises(daily_state.Hold):
            daily_state.publish(str(self.root), write=True, allow_correction=True)
        self.assertEqual((self.generated() / DATE / "index.html").read_bytes(), before)

    def test_check_mode_writes_nothing_and_rejects_edited_html(self):
        self.copy_edition()
        daily_state.publish(str(self.root), write=True)
        stamps = {
            path: path.stat().st_mtime_ns
            for path in self.generated().rglob("*")
            if path.is_file()
        }
        created = {"temps": 0}
        real_mkstemp = tempfile.mkstemp

        def counting_mkstemp(*args, **kwargs):
            created["temps"] += 1
            return real_mkstemp(*args, **kwargs)

        tempfile.mkstemp = counting_mkstemp
        try:
            code = daily_state.main(["--check"], repo=str(self.root))
        finally:
            tempfile.mkstemp = real_mkstemp
        self.assertEqual(code, 0)
        self.assertEqual(created["temps"], 0)
        for path, stamp in stamps.items():
            self.assertEqual(path.stat().st_mtime_ns, stamp)

        target = self.generated() / DATE / "index.html"
        original = target.read_text(encoding="utf-8")
        target.write_text(original.replace("Audio on Spotify", "Audio elsewhere"), encoding="utf-8")
        code = daily_state.main(["--check"], repo=str(self.root))
        self.assertEqual(code, 1)
        self.assertIn("Audio elsewhere", target.read_text(encoding="utf-8"))
        self.assertNotIn("Audio on Spotify", target.read_text(encoding="utf-8"))

    def test_script_ending_with_label_line_renders_once(self):
        mentions = (
            "Researchers said the AI-generated summary may contain errors in names."
        )
        glued = "Evidence stops at the test. AI-generated; may contain errors."
        endings = [
            "AI-generated; may contain errors.",
            "AI-generated \u00b7 may contain errors",
            "ai-generated - may contain errors.",
            "AI-GENERATED; MAY CONTAIN ERRORS.",
            "  AI-generated ;  may contain errors.  ",
        ]
        for ending in endings:
            with self.subTest(ending=ending):
                shutil.rmtree(self.root / "content", ignore_errors=True)
                shutil.rmtree(self.generated(), ignore_errors=True)
                self.copy_edition()
                directory = self.root / "content" / "daily-state" / DATE
                paragraphs = [
                    "Models improved on clean tasks.",
                    mentions,
                    glued,
                    ending,
                ]
                (directory / "script.txt").write_text(
                    "\n\n".join(paragraphs) + "\n", encoding="utf-8"
                )
                reseal(directory)
                daily_state.publish(str(self.root), write=True)
                html = (self.generated() / DATE / "index.html").read_text(encoding="utf-8")
                page = parse_page(html)
                self.assertEqual(page.script_paragraphs, [
                    "Models improved on clean tasks.",
                    mentions,
                    "Evidence stops at the test.",
                ])
                self.assertEqual(page.disclaimer, HOUSE)
                self.assertEqual(daily_state.count_ai_labels(html), 1)
                self.assertEqual(daily_state.count_ai_labels(mentions), 0)
                self.assertIn('<p class="disclaimer">%s</p>' % HOUSE, html)

    def test_published_editions_show_the_ai_label_once(self):
        notes = "Editor's notes"
        editor_lines = tuple(
            '<p class="disclaimer">%s · <a href="%s">%s</a></p>'
            % (HOUSE, href, notes)
            for href in ("editors-notes/", "./editors-notes/")
        )
        plain_line = '<p class="disclaimer">%s</p>' % HOUSE
        # Daily audit-mode (Neon) editions put Audit on a second link line in the same style.
        audit_link = '<a href="audit/">Audit</a>'
        audit_nav = '<p><a href="audit/">Audit</a>'
        for iso_date in daily_state.list_edition_dates(str(ROOT)):
            with self.subTest(iso_date=iso_date):
                html = (ROOT / "daily-state" / iso_date / "index.html").read_text(encoding="utf-8")
                loaded = daily_state.load_edition(str(ROOT), iso_date)
                self.assertEqual(html, loaded["html"])
                page = parse_page(html)
                self.assertEqual(html.count(HOUSE), 1)
                self.assertEqual(daily_state.count_ai_labels(html), 1)
                self.assertTrue(all(not daily_state.is_ai_label(item) for item in page.script_paragraphs))
                marker = '<p class="disclaimer">'
                self.assertEqual(html.count(marker), 1)
                self.assertLess(html.index(marker), html.index('<div class="script">'))
                start = html.index(marker)
                paragraph = html[start:html.index("</p>", start) + len("</p>")]
                # edition.json marks editor mode; a package load sets the same flag.
                editor_mode = (
                    daily_state.edition_declares_editor(loaded["edition"])
                    or loaded["editor_mode"]
                )
                audit_mode = loaded["edition"].get("mode") == "audit"
                if editor_mode:
                    self.assertIn(paragraph, editor_lines)
                    self.assertEqual(page.disclaimer, "%s · %s" % (HOUSE, notes))
                elif audit_mode and loaded.get("shorts"):
                    # Hosted shorts lead; one link row (report, Spotify, Audit) sits above the label.
                    self.assertEqual(paragraph, plain_line)
                    self.assertEqual(page.disclaimer, HOUSE)
                    self.assertEqual(html.count(audit_link), 1)
                    row = html.index('<p class="ds-links">')
                    self.assertLess(row, html.index(audit_link))
                    self.assertLess(html.index(audit_link), start)
                    self.assertLess(html.index("<video "), row)
                elif audit_mode:
                    self.assertEqual(paragraph, plain_line)
                    self.assertEqual(page.disclaimer, HOUSE)
                    self.assertEqual(html.count(audit_link), 1)
                    self.assertEqual(html.count(audit_nav), 1)
                    self.assertLess(html.index(audit_nav), start)
                    self.assertGreater(html.index(audit_nav), html.index("<article>"))
                else:
                    self.assertEqual(page.disclaimer, HOUSE)
                    self.assertEqual(paragraph, plain_line)

    def test_description_is_a_bounded_prefix(self):
        sentence = ("Alpha " * 80).strip() + "."
        description = daily_state.description_from_paragraphs([sentence])
        self.assertLessEqual(len(description), daily_state.DESC_MAX)
        self.assertTrue(sentence.startswith(description))
        self.assertNotIn("...", description)


    def test_latest_parent_skips_neon_variant(self):
        editions = [
            {"date": "2026-11-22", "variant": "neon"},
            {"date": "2026-11-21", "variant": None},
            {"date": "2026-11-22", "variant": None},
        ]
        latest = daily_state.latest_parent_edition(editions)
        self.assertEqual(latest["date"], "2026-11-22")
        self.assertFalse(latest.get("variant"))
        only_neon_on_newest = [
            {"date": "2026-11-22", "variant": "neon"},
            {"date": "2026-11-21", "variant": None},
        ]
        self.assertEqual(
            daily_state.latest_parent_edition(only_neon_on_newest)["date"],
            "2026-11-21",
        )

    def test_edition_lede_skips_greeting_and_falls_back_to_story_title(self):
        item = {
            "paragraphs": [
                "Welcome to the Daily State of AI for Sunday, November 22, 2026.",
                "If you were watching the news on Friday, you saw a contradiction. More follows.",
            ],
            "sources": {"stories": [{"title": "Unused fallback"}]},
        }
        self.assertEqual(
            daily_state.edition_lede(item),
            "If you were watching the news on Friday, you saw a contradiction.",
        )
        greeting_only = {
            "paragraphs": ["Welcome to the Daily State of AI for today."],
            "sources": {"stories": [{"title": "A story title"}]},
        }
        self.assertEqual(daily_state.edition_lede(greeting_only), "A story title")

    def test_new_date_updates_listing_without_rewriting_earlier_pages_or_adding_teaser(self):
        self.copy_edition()
        daily_state.publish(str(self.root), write=True)
        original_edition = (self.generated() / DATE / "index.html").read_bytes()
        edition_mtime = (self.generated() / DATE / "index.html").stat().st_mtime_ns
        first_home = (self.root / "index.html").read_text(encoding="utf-8")
        self.assertIsNone(daily_state.TEASER_SECTION_RE.search(first_home))
        listing = (self.generated() / "index.html").read_text(encoding="utf-8")
        self.assertIn("<h2>November 2026</h2>", listing)
        self.assertNotIn("December 2026", listing)

        self.copy_edition("2026-12-01", "E" * 22)
        daily_state.publish(str(self.root), write=True)
        listing = (self.generated() / "index.html").read_text(encoding="utf-8")
        self.assertIn("<h2>December 2026</h2>", listing)
        self.assertIn("<h2>November 2026</h2>", listing)
        self.assertLess(listing.index("December 2026"), listing.index("November 2026"))
        self.assertLess(listing.index("2026-12-01/"), listing.index("2026-11-08/"))
        home = (self.root / "index.html").read_text(encoding="utf-8")
        self.assertIsNone(daily_state.TEASER_SECTION_RE.search(home))
        self.assertEqual((self.generated() / DATE / "index.html").read_bytes(), original_edition)
        self.assertEqual((self.generated() / DATE / "index.html").stat().st_mtime_ns, edition_mtime)

    def test_check_holds_when_unexpected_teaser_is_present_and_writes_nothing(self):
        self.copy_edition()
        daily_state.publish(str(self.root), write=True)
        home = self.root / "index.html"
        edition = self.generated() / DATE / "index.html"
        listing = self.generated() / "index.html"
        stale_card = '<section class="latest daily-latest"><p>stale</p></section>\n'
        home.write_text(
            home.read_text(encoding="utf-8").replace(
                '<section class="recent">',
                stale_card + '<section class="recent">',
                1,
            ),
            encoding="utf-8",
        )
        stamps = {
            home: home.stat().st_mtime_ns,
            edition: edition.stat().st_mtime_ns,
            listing: listing.stat().st_mtime_ns,
        }
        before = {path: path.read_bytes() for path in stamps}
        code = daily_state.main(["--check"], repo=str(self.root))
        self.assertEqual(code, 1)
        for path, stamp in stamps.items():
            self.assertEqual(path.stat().st_mtime_ns, stamp)
            self.assertEqual(path.read_bytes(), before[path])

    def test_homepage_is_not_in_list_output_files(self):
        self.copy_edition()
        daily_state.publish(str(self.root), write=True)
        found = daily_state.list_output_files(str(self.root))
        self.assertNotIn("index.html", found)
        self.assertIn("daily-state/index.html", found)
        self.assertIn("daily-state/%s/index.html" % DATE, found)

    def test_published_editions_show_headlines_and_keep_the_h1(self):
        listing = (ROOT / "daily-state" / "index.html").read_text(encoding="utf-8")
        for iso_date in daily_state.list_edition_dates(str(ROOT)):
            with self.subTest(iso_date=iso_date):
                loaded = daily_state.load_edition(str(ROOT), iso_date)
                html = (ROOT / "daily-state" / iso_date / "index.html").read_text(encoding="utf-8")
                self.assertEqual(html, loaded["html"])
                title = "Daily State of AI - %s" % iso_date
                self.assertIn("<h1>%s</h1>" % title, html)
                headline = loaded["edition"]["headline"]
                self.assertTrue(1 <= len(headline.split()) <= 14)
                self.assertIn('<p class="ds-headline">%s</p>' % headline, html)
                self.assertIn('<a href="%s/">%s</a>' % (iso_date, headline), listing)
                self.assertNotIn('<a href="%s/">%s</a>' % (iso_date, title), listing)
                self.assertEqual(html.count(HOUSE), 1)
        neon = daily_state.load_edition_directory(
            str(ROOT / "content" / "daily-state" / "2026-11-20" / "neon"),
            "2026-11-20",
            variant="neon",
        )
        html = (ROOT / "daily-state" / "2026-11-20" / "neon" / "index.html").read_text(encoding="utf-8")
        self.assertEqual(html, neon["html"])
        self.assertIn("<h1>Daily State of AI - 2026-11-20 (Gemini 4 Neon, raw)</h1>", html)
        self.assertIn('<p class="ds-headline">%s</p>' % neon["edition"]["headline"], html)
        self.assertIn('<a href="2026-11-20/neon/">%s</a>' % neon["edition"]["headline"], listing)

    def test_published_homepage_omits_daily_state_card_and_keeps_nav_links(self):
        home = (ROOT / "index.html").read_text(encoding="utf-8")
        loaded = daily_state.load_editions(str(ROOT))
        latest = daily_state.latest_parent_edition(loaded)
        self.assertIsNotNone(latest)
        date = latest["date"]
        self.assertFalse(latest.get("variant"))
        self.assertIsNone(daily_state.TEASER_SECTION_RE.search(home))
        # render_home_teaser() still renders a valid card if re-enabled later.
        teaser = daily_state.render_home_teaser(loaded)
        self.assertIn("daily-state/%s/" % date, teaser)
        self.assertIn("All editions", teaser)
        header = re.search(r'<header class="site-head">.*?</header>', home, re.S).group(0)
        self.assertIn("projects/", header)
        self.assertIn("Playground", header)
        self.assertNotIn("daily-state/", header)
        self.assertNotIn("archive/", header)
        projects = (ROOT / "projects" / "index.html").read_text(encoding="utf-8")
        self.assertIn("../daily-state/", projects)
        self.assertIn("https://scipher888.github.io/daily-state-la-sports-web/", projects)
        self.assertIn("https://lefttosolve.com/a/scipher888", projects)
        self.assertIn("videos/", projects)
        self.assertIn("Code-Based Videos", projects)
        self.assertIn("https://scipher888.github.io/intuition/", projects)
        videos = (ROOT / "projects" / "videos" / "index.html").read_text(encoding="utf-8")
        self.assertIn('<body class="theme-videos">', videos)
        self.assertIn("../geb/", videos)
        self.assertIn("../geb-astra/", videos)
        self.assertIn("../biceps/", videos)
        self.assertIn("../culture/", videos)
        self.assertIn("../hollis/", videos)
        geb = (ROOT / "projects" / "geb" / "index.html").read_text(encoding="utf-8")
        self.assertIn('<body class="theme-geb">', geb)
        self.assertIn("../videos/", geb)
        self.assertIn("../geb-astra/", geb)
        self.assertIn("media/geb_strange_loop_16x9_eve.mp4", geb)
        self.assertIn("geb-studio.js", geb)
        geb_astra = (ROOT / "projects" / "geb-astra" / "index.html").read_text(encoding="utf-8")
        self.assertIn('<body class="theme-geb">', geb_astra)
        self.assertIn("../videos/", geb_astra)
        self.assertIn("../geb/", geb_astra)
        self.assertIn("media/geb_video_astra.mp4", geb_astra)
        self.assertIn('src="companion/"', geb_astra)
        self.assertTrue((ROOT / "projects" / "geb-astra" / "companion" / "index.html").is_file())
        biceps = (ROOT / "projects" / "biceps" / "index.html").read_text(encoding="utf-8")
        self.assertIn('<body class="theme-biceps">', biceps)
        self.assertIn("../videos/", biceps)
        self.assertIn("media/biceps_humeral_head_depressor_16x9_eve.mp4", biceps)
        culture = (ROOT / "projects" / "culture" / "index.html").read_text(encoding="utf-8")
        self.assertIn('<body class="theme-culture">', culture)
        self.assertIn("media/culture_master_16x9_eve.mp4", culture)
        self.assertIn("media/culture_cutdown_9x16_eve.mp4", culture)
        hollis = (ROOT / "projects" / "hollis" / "index.html").read_text(encoding="utf-8")
        self.assertIn('<body class="theme-hollis">', hollis)
        self.assertIn("../videos/", hollis)
        self.assertIn("media/hollis_master_16x9_eve.mp4", hollis)
        self.assertIn("media/hollis_cutdown_9x16_eve.mp4", hollis)
        essay = (
            ROOT / "p" / "the-smartest-people-in-the-room-are-the-easiest-to-fool" / "index.html"
        ).read_text(encoding="utf-8")
        essay_header = re.search(r'<header class="site-head">.*?</header>', essay, re.S).group(0)
        self.assertIn("projects/", essay_header)
        edition = (ROOT / "daily-state" / date / "index.html").read_text(encoding="utf-8")
        self.assertIn('<body class="theme-daily-state">', edition)
        edition_header = re.search(r'<header class="site-head">.*?</header>', edition, re.S).group(0)
        self.assertIn("projects/", edition_header)

    def test_source_link_label_makes_x_posts_readable(self):
        self.assertEqual(
            daily_state.source_link_label("https://x.com/sama/status/2124551594691932405"),
            "@sama on X",
        )
        self.assertEqual(
            daily_state.source_link_label("https://www.twitter.com/gdb/status/1?s=20"),
            "@gdb on X",
        )
        self.assertEqual(
            daily_state.source_link_label("https://openai.com/index/perplexity-and-intelligence"),
            "https://openai.com/index/perplexity-and-intelligence",
        )
        self.assertEqual(
            daily_state.primary_source_url([
                "https://x.com/sama/status/1",
                "https://openai.com/index/paper",
            ]),
            "https://openai.com/index/paper",
        )
        self.assertEqual(
            daily_state.sources_page_url("2026-11-23"),
            "/daily-state/2026-11-23/sources/",
        )
        self.assertEqual(
            daily_state.sources_page_url("2026-11-20", "neon"),
            "/daily-state/2026-11-20/neon/sources/",
        )

    def test_published_sources_pages_are_readable(self):
        """Every edition gets a Sources page. The edition lists sources at the bottom, with no top Sources link."""
        for iso_date in daily_state.list_edition_dates(str(ROOT)):
            with self.subTest(iso_date=iso_date):
                loaded = daily_state.load_edition(str(ROOT), iso_date)
                page = loaded["sources_html"]
                daily_state.assert_sources_page(page, iso_date, loaded["sources"], None, loaded["edition"])
                published = ROOT / "daily-state" / iso_date / "sources" / "index.html"
                self.assertTrue(published.is_file(), iso_date)
                self.assertEqual(published.read_text(encoding="utf-8"), page)
                edition_html = loaded["html"]
                sources_href = '/daily-state/%s/sources/' % iso_date
                raw_href = '/content/daily-state/%s/sources.json' % iso_date
                daily_state.assert_sources_reachable(edition_html, loaded["edition"])
                self.assertEqual(edition_html.count('<a href="%s">Sources</a>' % sources_href), 0)
                self.assertNotIn('<a href="%s">Sources</a>' % raw_href, edition_html)
                self.assertIn('<section class="sources">', edition_html)
                self.assertIn("<h2>Sources</h2>", edition_html)
                self.assertEqual(edition_html.count(HOUSE), 1)
                self.assertIn("<h1>Daily State of AI - %s</h1>" % iso_date, edition_html)
                self.assertEqual(edition_html.count('<p class="ds-headline">'), 1)
        neon = daily_state.load_edition_directory(
            str(ROOT / "content" / "daily-state" / "2026-11-20" / "neon"),
            "2026-11-20",
            variant="neon",
        )
        neon_page = neon["sources_html"]
        daily_state.assert_sources_page(
            neon_page, "2026-11-20", neon["sources"], "neon", neon["edition"],
        )
        published = ROOT / "daily-state" / "2026-11-20" / "neon" / "sources" / "index.html"
        self.assertEqual(published.read_text(encoding="utf-8"), neon_page)
        daily_state.assert_sources_reachable(neon["html"], neon["edition"])
        self.assertNotIn('<a href="/daily-state/2026-11-20/neon/sources/">Sources</a>', neon["html"])
        self.assertNotIn(
            '<a href="/content/daily-state/2026-11-20/neon/sources.json">Sources</a>',
            neon["html"],
        )
        self.assertIn('<section class="sources">', neon["html"])
        self.assertIn("@emollick on X", neon_page)
        nov23 = daily_state.load_edition(str(ROOT), "2026-11-23")
        self.assertIn("@sama on X", nov23["sources_html"])
        self.assertIn("OpenAI publishes its internal pretraining perplexity curve", nov23["sources_html"])
        self.assertIn("<h1>Sources</h1>", nov23["sources_html"])
        self.assertIn('<p class="kicker">Daily State of AI - 2026-11-23</p>', nov23["sources_html"])
        self.assertIn('<a href="../">Back to the edition</a>', nov23["sources_html"])
        self.assertIn(
            '<a href="/content/daily-state/2026-11-23/sources.json">Raw data</a>',
            nov23["sources_html"],
        )
        self.assertEqual(nov23["html"].count("Audio on Spotify"), 1)
        self.assertEqual(nov23["html"].count('<a href="audit/">Audit</a>'), 1)

    def test_published_edition_link_layout(self):
        """Primary artifacts on line 1; audit links on a second line in the same style."""
        self.assertIsNone(self._css_decls().get("article p.ds-audit-links"))
        older = (ROOT / "daily-state" / "2026-11-10" / "index.html").read_text(encoding="utf-8")
        self.assertIn(
            '<p><a href="https://open.spotify.com/episode/6zxQTI6oMIYxRR9je6W71O">Audio on Spotify</a></p>',
            older,
        )
        self.assertNotIn(">Sources</a>", older.split('<div class="script">', 1)[0])
        self.assertNotIn("ds-audit-links", older)
        self.assertNotIn(">Short</a>", older)
        self.assertIn('<section class="sources">', older)
        # Without site-hosted shorts (2026-11-22) the two link lines stay as published.
        nov22 = (ROOT / "daily-state" / "2026-11-22" / "index.html").read_text(encoding="utf-8")
        self.assertIn(
            '<p><a href="https://open.spotify.com/episode/2DGJEhaWb2udcfSAGJOWHn">Audio on Spotify</a>'
            ' · <a href="https://x.com/signalnoisepub/status/2124626912333177200">Short</a></p>',
            nov22,
        )
        self.assertIn('<p><a href="audit/">Audit</a></p>', nov22)
        self.assertNotIn("<video", nov22)
        # After 30-day prune (2026-11-24): falls back to X links on two lines.
        nov24 = (ROOT / "daily-state" / "2026-11-24" / "index.html").read_text(encoding="utf-8")
        self.assertIn(
            '<p><a href="https://open.spotify.com/episode/3qLOMVpCvQ2KmDBM9J5F4E">Audio on Spotify</a>'
            ' · <a href="https://x.com/signalnoisepub/status/2125298407271227416">Short</a></p>',
            nov24,
        )
        self.assertIn(
            '<p><a href="audit/">Audit</a>'
            ' · <a href="https://x.com/signalnoisepub/status/2125317078139953354">Audit short</a></p>',
            nov24,
        )
        self.assertNotIn("<video", nov24)
        self.assertNotIn("ds-audit-links", nov24)
        self.assertNotIn("Written report</a>", nov24)
        self.assertNotIn('id="report"', nov24)
        self.assertNotIn(">Sources</a>", nov24.split('<div class="script">', 1)[0])
        self.assertIn('<section class="sources">', nov24)
        self.assertEqual(nov24.count("Audio on Spotify"), 1)
        self.assertEqual(nov24.count('<a href="audit/">Audit</a>'), 1)
        # With hosted shorts (latest hosted edition): both shorts, then one link row.
        hosted = next(
            e for e in reversed(daily_state.load_editions(str(ROOT)))
            if {"daily", "audit"}.issubset(e.get("shorts", {}))
        )
        hosted_page = (ROOT / "daily-state" / hosted["date"] / "index.html").read_text(
            encoding="utf-8"
        )
        self.assertIn('<p class="ds-links">', hosted_page)
        self.assertIn('<a href="audit/">Audit</a></p>', hosted_page)
        self.assertLess(hosted_page.index("daily-short.mp4"), hosted_page.index("audit-short.mp4"))
        self.assertLess(hosted_page.index("audit-short.mp4"), hosted_page.index('<p class="ds-links">'))
        self.assertNotIn("ds-audit-links", hosted_page)
        self.assertNotIn("Written report</a>", hosted_page)
        self.assertEqual(hosted_page.count('id="report"'), 1)
        self.assertNotIn(">Sources</a>", hosted_page.split('<div class="script">', 1)[0])
        self.assertIn('<section class="sources">', hosted_page)
        self.assertEqual(hosted_page.count('<a href="audit/">Audit</a>'), 1)

    def test_published_audit_page_mirrors_edition_link_style(self):
        """Audit header: check sentence, Audit results callout, hosted audit short or X link, edition link, and the house label."""
        house = '<p class="disclaimer">%s</p>' % HOUSE
        edition_link = '<p><a href="../">Daily State of AI</a></p>'
        explanation = (
            "<p>Each claim is a small Python check run against the source texts. "
            "The audit is for transparency and is not a gate.</p>"
        )
        nov24 = (ROOT / "daily-state" / "2026-11-24" / "audit" / "index.html").read_text(
            encoding="utf-8"
        )
        short = (
            '<p><a href="https://x.com/signalnoisepub/status/2125317078139953354">'
            "Audit short</a></p>"
        )
        self.assertIn(explanation, nov24)
        self.assertEqual(nov24.count(edition_link), 1)
        self.assertEqual(nov24.count(short), 1)
        self.assertNotIn("<video ", nov24)
        self.assertEqual(nov24.count(house), 1)
        self.assertEqual(nov24.count(HOUSE), 1)
        episode = "Episode 33 PASS / 2 FAIL / 11 NEEDS-HUMAN"
        takeaways = "Takeaways 17 PASS / 1 FAIL / 0 NEEDS-HUMAN"
        caption = '<figcaption class="kicker ds-prompt-label">Audit results</figcaption>'
        self.assertIn(episode, nov24)
        self.assertIn(takeaways, nov24)
        self.assertEqual(nov24.count('<figure class="ds-prompt">'), 1)
        self.assertEqual(nov24.count(caption), 1)
        self.assertIn(
            "<pre>%s\n%s</pre>" % (episode, takeaways),
            nov24,
        )
        self.assertLess(nov24.index(explanation), nov24.index(caption))
        self.assertLess(nov24.index(caption), nov24.index(episode))
        self.assertLess(nov24.index(episode), nov24.index(takeaways))
        self.assertLess(nov24.index(takeaways), nov24.index(edition_link))
        self.assertLess(nov24.index(edition_link), nov24.index(short))
        self.assertLess(nov24.index(short), nov24.index(house))
        self.assertLess(nov24.index(house), nov24.index("<h2>Episode</h2>"))
        self.assertNotIn("Watch the audit short", nov24)
        self.assertNotIn("ds-audit-short", nov24)
        self.assertNotIn("Short: not audited", nov24)
        self.assertNotIn("Short 0 PASS / 0 FAIL / 0 NEEDS-HUMAN", nov24)
        hosted = next(
            e for e in reversed(daily_state.load_editions(str(ROOT)))
            if "audit" in e.get("shorts", {})
        )
        hosted_audit = (ROOT / "daily-state" / hosted["date"] / "audit" / "index.html").read_text(
            encoding="utf-8"
        )
        hosted_video = 'src="/content/daily-state/%s/audit-short.mp4">' % hosted["date"]
        self.assertIn(explanation, hosted_audit)
        self.assertEqual(hosted_audit.count(edition_link), 1)
        self.assertEqual(hosted_audit.count(hosted_video), 1)
        self.assertEqual(hosted_audit.count("<video "), 1)
        self.assertNotIn(">Audit short</a>", hosted_audit)
        self.assertEqual(hosted_audit.count(house), 1)
        self.assertEqual(hosted_audit.count('<figure class="ds-prompt">'), 1)
        self.assertEqual(hosted_audit.count(caption), 1)
        self.assertLess(hosted_audit.index(explanation), hosted_audit.index(caption))
        self.assertLess(hosted_audit.index(caption), hosted_audit.index(hosted_video))
        self.assertLess(hosted_audit.index(hosted_video), hosted_audit.index(edition_link))
        self.assertLess(hosted_audit.index(edition_link), hosted_audit.index(house))
        self.assertLess(hosted_audit.index(house), hosted_audit.index("<h2>Episode</h2>"))
        nov23 = (ROOT / "daily-state" / "2026-11-23" / "audit" / "index.html").read_text(
            encoding="utf-8"
        )
        self.assertIn(explanation, nov23)
        self.assertEqual(nov23.count(edition_link), 1)
        self.assertNotIn(">Audit short</a>", nov23)
        self.assertEqual(nov23.count(house), 1)
        episode = "Episode 35 PASS / 3 FAIL / 15 NEEDS-HUMAN"
        takeaways = "Takeaways 17 PASS / 1 FAIL / 1 NEEDS-HUMAN"
        self.assertIn(episode, nov23)
        self.assertIn(takeaways, nov23)
        self.assertEqual(nov23.count('<figure class="ds-prompt">'), 1)
        self.assertEqual(nov23.count(caption), 1)
        self.assertIn(
            "<pre>%s\n%s</pre>" % (episode, takeaways),
            nov23,
        )
        self.assertLess(nov23.index(explanation), nov23.index(caption))
        self.assertLess(nov23.index(caption), nov23.index(episode))
        self.assertLess(nov23.index(episode), nov23.index(takeaways))
        self.assertLess(nov23.index(takeaways), nov23.index(edition_link))
        self.assertLess(nov23.index(edition_link), nov23.index(house))
        self.assertLess(nov23.index(house), nov23.index("<h2>Episode</h2>"))

    def test_published_unaudited_short_has_no_summary_line(self):
        """When the short was never checked, the audit page omits that score line."""
        for iso_date in ("2026-11-23", "2026-11-24"):
            with self.subTest(iso_date=iso_date):
                html = (ROOT / "daily-state" / iso_date / "audit" / "index.html").read_text(
                    encoding="utf-8"
                )
                self.assertNotIn("Short: not audited", html)
                self.assertNotIn("Short 0 PASS / 0 FAIL / 0 NEEDS-HUMAN", html)
                self.assertNotIn('<p class="row">Short ', html)
                self.assertIn("Episode ", html)
                self.assertNotIn("Episode: not audited", html)

    def test_zero_check_artifact_count_line_is_omitted(self):
        empty = {status: 0 for status in daily_state.AUDIT_STATUSES}
        self.assertEqual(daily_state._audit_count_line("Short", empty), "")
        scored = dict(empty)
        scored["PASS"] = 2
        self.assertEqual(
            daily_state._audit_count_line("Short", scored),
            "Short 2 PASS / 0 FAIL / 0 NEEDS-HUMAN",
        )
        errored = dict(empty)
        errored["ERROR"] = 1
        self.assertEqual(
            daily_state._audit_count_line("Short", errored),
            "Short 0 PASS / 0 FAIL / 0 NEEDS-HUMAN / 1 ERROR",
        )
        self.assertEqual(
            daily_state.render_audit_counts_callout(
                ["Episode 2 PASS / 0 FAIL / 0 NEEDS-HUMAN"]
            ),
            "<figure class=\"ds-prompt\">\n"
            '<figcaption class="kicker ds-prompt-label">Audit results</figcaption>\n'
            "<blockquote>\n"
            "<pre>Episode 2 PASS / 0 FAIL / 0 NEEDS-HUMAN</pre>\n"
            "</blockquote>\n"
            "</figure>\n",
        )
        self.assertEqual(daily_state.render_audit_counts_callout([]), "")

    def test_repo_check_leaves_essays_byte_identical(self):



        tracked = subprocess.run(
            ["git", "ls-files", "-z"], cwd=ROOT, check=True, capture_output=True
        ).stdout.split(b"\0")
        before = {}
        for rel in tracked:
            if not rel:
                continue
            path = ROOT / rel.decode()
            if path.is_file():
                before[rel] = hashlib.sha256(path.read_bytes()).hexdigest()
        proc = subprocess.run(
            [sys.executable, "build.py", "--daily-state-check"],
            cwd=ROOT, check=False, capture_output=True, text=True,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn("daily state check: ok", proc.stdout)
        self.assertNotIn("built:", proc.stdout)
        self.assertNotIn("fidelity check:", proc.stdout)
        direct = subprocess.run(
            [sys.executable, "daily_state.py", "--check"],
            cwd=ROOT, check=False, capture_output=True, text=True,
        )
        self.assertEqual(direct.returncode, 0, direct.stderr)
        after = {}
        for rel in before:
            path = ROOT / rel.decode()
            after[rel] = hashlib.sha256(path.read_bytes()).hexdigest()
        self.assertEqual(before, after)
        essay = (
            ROOT / "p"
            / "stop-trying-to-out-willpower-your-appetite-stuff-it-into-submission-instead"
            / "index.html"
        ).read_text(encoding="utf-8")
        self.assertIn("Final say, editorial judgment, and errors are mine", essay)


if __name__ == "__main__":
    unittest.main()
