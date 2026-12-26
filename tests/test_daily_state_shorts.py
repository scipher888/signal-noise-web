"""Site-hosted daily and audit shorts lead the edition page and the listing. No network."""

import json
import sys
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "tests"))

import daily_state  # noqa: E402
import neon_edition  # noqa: E402
from test_daily_neon_edition import (  # noqa: E402
    DATE, HOUSE, MP4, SPOTIFY_ANCHOR, X_AUDIT_SHORT, X_SHORT, Repo, sha,
)

DAILY_SRC = f"/content/daily-state/{DATE}/daily-short.mp4"
AUDIT_SRC = f"/content/daily-state/{DATE}/audit-short.mp4"
AUDIT_MP4 = MP4 + b"audit"


class HostedShortsTest(unittest.TestCase):
    def setUp(self):
        self.repo = Repo()
        self.assertEqual(self.repo.build(short=False), 0)
        self.daily = self.repo.root / "daily.mp4"
        self.daily.write_bytes(MP4)
        self.audit = self.repo.root / "audit.mp4"
        self.audit.write_bytes(AUDIT_MP4)

    def tearDown(self):
        self.repo.close()

    def run_tool(self, *argv):
        with mock.patch.object(neon_edition, "REPO", str(self.repo.root)):
            return neon_edition.main(list(argv))

    def set_both(self):
        self.assertEqual(self.run_tool(
            "set-short-url", "--date", DATE, "--url", X_SHORT, "--mp4", str(self.daily)), 0)
        self.assertEqual(self.run_tool(
            "set-audit-short-url", "--date", DATE, "--url", X_AUDIT_SHORT, "--mp4", str(self.audit)), 0)

    def page(self):
        return (self.repo.root / "daily-state" / DATE / "index.html").read_text(encoding="utf-8")

    def audit_page(self):
        return (self.repo.root / "daily-state" / DATE / "audit" / "index.html").read_text(encoding="utf-8")

    def listing(self):
        return (self.repo.root / "daily-state" / "index.html").read_text(encoding="utf-8")

    def edition(self):
        return json.loads((self.repo.edition_dir() / "edition.json").read_text())

    def test_edition_page_leads_with_both_shorts_then_links_then_report(self):
        self.set_both()
        page = self.page()
        daily = page.index(f'src="{DAILY_SRC}"')
        audit = page.index(f'src="{AUDIT_SRC}"')
        row = page.index('<p class="ds-links">')
        label = page.index(f'<p class="disclaimer">{HOUSE}</p>')
        report = page.index('id="report"')
        script = page.index('<div class="script">')
        self.assertLess(page.index("<h1>"), daily)
        self.assertTrue(daily < audit < row < label < report < script)
        self.assertEqual(page.count('<video controls playsinline preload="metadata"'), 2)
        self.assertEqual(page.count(f'<a href="{X_SHORT}">Watch on X</a>'), 1)
        self.assertEqual(page.count(f'<a href="{X_AUDIT_SHORT}">Watch on X</a>'), 1)
        self.assertIn(
            f'<p class="ds-links">{SPOTIFY_ANCHOR} · <a href="audit/">Audit</a></p>', page)
        # The report is right below, so the edition row has no Written report link.
        self.assertNotIn("Written report</a>", page)
        self.assertEqual(page.count('id="report"'), 1)
        # The 11:15 routine's checks.
        self.assertEqual(page.count(HOUSE), 1)
        self.assertEqual(page.count('<a href="audit/">Audit</a>'), 1)
        self.assertEqual(page.count("Audio on Spotify"), 1)
        self.assertNotIn(">Short</a>", page)
        self.assertNotIn(">Audit short</a>", page)
        self.assertIn('<section class="sources">', page)
        audit = self.audit_page()
        self.assertEqual(audit.count(f'src="{AUDIT_SRC}"'), 1)
        self.assertEqual(audit.count("<video "), 1)
        self.assertIn(
            f'<figcaption>Audit short · <a href="{X_AUDIT_SHORT}">Watch on X</a></figcaption>',
            audit,
        )
        self.assertNotIn(">Audit short</a>", audit)
        self.assertLess(audit.index(f'src="{AUDIT_SRC}"'), audit.index('<a href="../">Daily State of AI</a>'))

    def test_videos_are_copied_unchanged_and_hashed(self):
        self.set_both()
        directory = self.repo.edition_dir()
        self.assertEqual((directory / "daily-short.mp4").read_bytes(), MP4)
        self.assertEqual((directory / "audit-short.mp4").read_bytes(), AUDIT_MP4)
        hashes = self.edition()["hashes"]
        self.assertEqual(hashes["daily_short_sha256"], sha(MP4))
        self.assertEqual(hashes["audit_short_sha256"], sha(AUDIT_MP4))
        self.assertEqual(self.edition()["video_url"], X_SHORT)

    def test_rerun_is_a_noop(self):
        self.set_both()
        edition = (self.repo.edition_dir() / "edition.json").read_bytes()
        page = self.page()
        self.set_both()
        self.assertEqual((self.repo.edition_dir() / "edition.json").read_bytes(), edition)
        self.assertEqual(self.page(), page)

    def test_different_bytes_for_a_published_short_are_refused(self):
        self.set_both()
        before = (self.repo.edition_dir() / "edition.json").read_bytes()
        self.daily.write_bytes(MP4 + b"changed")
        self.assertEqual(self.run_tool(
            "set-short-url", "--date", DATE, "--url", X_SHORT, "--mp4", str(self.daily)), 1)
        self.assertEqual((self.repo.edition_dir() / "edition.json").read_bytes(), before)
        self.assertEqual((self.repo.edition_dir() / "daily-short.mp4").read_bytes(), MP4)

    def test_oversize_or_broken_mp4_is_refused_without_writing(self):
        before = (self.repo.edition_dir() / "edition.json").read_bytes()
        with mock.patch.object(neon_edition, "MAX_SHORT_BYTES", 10):
            self.assertEqual(self.run_tool(
                "set-short-url", "--date", DATE, "--url", X_SHORT, "--mp4", str(self.daily)), 1)
        self.daily.write_bytes(b"not a video at all, no box header here")
        self.assertEqual(self.run_tool(
            "set-short-url", "--date", DATE, "--url", X_SHORT, "--mp4", str(self.daily)), 1)
        self.assertEqual((self.repo.edition_dir() / "edition.json").read_bytes(), before)
        self.assertFalse((self.repo.edition_dir() / "daily-short.mp4").exists())

    def test_tampered_short_holds(self):
        self.set_both()
        (self.repo.edition_dir() / "audit-short.mp4").write_bytes(AUDIT_MP4 + b"x")
        with self.assertRaises(daily_state.Hold):
            self.repo.load()

    def test_hash_without_file_holds(self):
        edition = self.edition()
        edition["hashes"]["daily_short_sha256"] = sha(MP4)
        (self.repo.edition_dir() / "edition.json").write_text(json.dumps(edition))
        with self.assertRaises(daily_state.Hold):
            self.repo.load()

    def test_audit_short_without_hosted_mp4_falls_back_to_the_x_link(self):
        self.assertEqual(self.run_tool(
            "set-short-url", "--date", DATE, "--url", X_SHORT, "--mp4", str(self.daily)), 0)
        self.assertEqual(self.run_tool(
            "set-audit-short-url", "--date", DATE, "--url", X_AUDIT_SHORT), 0)
        page = self.page()
        self.assertEqual(page.count("<video "), 1)
        self.assertIn(
            f'<a href="audit/">Audit</a> · <a href="{X_AUDIT_SHORT}">Audit short</a></p>', page)

    def test_without_hosted_shorts_the_old_layout_stays(self):
        self.assertEqual(self.run_tool("set-short-url", "--date", DATE, "--url", X_SHORT), 0)
        page = self.page()
        self.assertNotIn("<video", page)
        self.assertNotIn("ds-shorts", page)
        self.assertIn(f'{SPOTIFY_ANCHOR} · <a href="{X_SHORT}">Short</a>', page)
        listing = (self.repo.root / "daily-state" / "index.html").read_text(encoding="utf-8")
        self.assertNotIn("ds-latest", listing)

    def test_listing_leads_with_the_latest_shorts_then_the_list(self):
        self.set_both()
        listing = (self.repo.root / "daily-state" / "index.html").read_text(encoding="utf-8")
        daily = listing.index(f'src="{DAILY_SRC}"')
        audit = listing.index(f'src="{AUDIT_SRC}"')
        row = listing.index('<p class="ds-links">')
        month = listing.index("<h2>November 2026</h2>")
        self.assertTrue(daily < audit < row < month)
        self.assertIn(
            f'<p class="ds-links"><a href="{DATE}/#report">Written report</a> · {SPOTIFY_ANCHOR}'
            f' · <a href="{DATE}/audit/">Audit</a></p>', listing)
        self.assertIn(f'<a href="{DATE}/audit/">Audit</a>', listing)
        self.assertEqual(listing.count(SPOTIFY_ANCHOR), 1)
        self.assertEqual(listing, daily_state.render_listing_html(
            daily_state.load_editions(str(self.repo.root))))

    def prune(self, newest):
        with mock.patch.object(neon_edition, "REPO", str(self.repo.root)):
            return neon_edition.prune_hosted_shorts(newest)

    def test_shorts_30_days_old_stay(self):
        self.set_both()
        self.assertEqual(self.prune("2026-12-22"), [])  # DATE + 30 days
        self.assertTrue((self.repo.edition_dir() / "daily-short.mp4").exists())

    def test_shorts_31_days_old_fall_back_to_x_links(self):
        self.set_both()
        def script(page):
            return page.split('<div class="script">', 1)[1].split("</div>", 1)[0]
        report_before = script(self.page())
        changed = self.prune("2026-12-23")  # DATE + 31 days
        directory = self.repo.edition_dir()
        for name in ("daily-short.mp4", "audit-short.mp4"):
            self.assertFalse((directory / name).exists())
            self.assertIn(f"content/daily-state/{DATE}/{name}", changed)
        self.assertIn(f"daily-state/{DATE}/index.html", changed)
        edition = self.edition()
        self.assertNotIn("daily_short_sha256", edition["hashes"])
        self.assertNotIn("audit_short_sha256", edition["hashes"])
        self.assertEqual(edition["video_url"], X_SHORT)
        self.assertEqual(edition["audit_short_url"], X_AUDIT_SHORT)
        page = self.page()
        self.assertEqual(page, self.repo.load()["html"])
        self.assertNotIn("<video", page)
        self.assertNotIn("daily-short", page)
        self.assertIn(f'{SPOTIFY_ANCHOR} · <a href="{X_SHORT}">Short</a>', page)
        self.assertIn(f'<a href="audit/">Audit</a> · <a href="{X_AUDIT_SHORT}">Audit short</a>', page)
        self.assertEqual(page.count(HOUSE), 1)
        self.assertEqual(script(page), report_before)
        self.assertEqual(self.prune("2026-12-23"), [])

    def test_retention_runs_when_a_new_short_is_hosted(self):
        self.set_both()
        with mock.patch.object(neon_edition, "prune_hosted_shorts", return_value=[]) as prune:
            self.assertEqual(self.run_tool(
                "set-short-url", "--date", DATE, "--url", X_SHORT, "--mp4", str(self.daily)), 0)
            self.assertEqual(self.run_tool(
                "set-audit-short-url", "--date", DATE, "--url", X_AUDIT_SHORT, "--mp4", str(self.audit)), 0)
            self.assertEqual(self.run_tool("set-short-url", "--date", DATE, "--url", X_SHORT), 0)
        self.assertEqual([call.args for call in prune.call_args_list], [(DATE,), (DATE,)])

    def test_shorts_sit_side_by_side_and_stack_on_a_portrait_phone(self):
        self.set_both()
        page = self.page()
        style = daily_state.SHORTS_STYLE
        self.assertEqual(page.count(style), 1)
        self.assertIn(".ds-shorts{display:flex;flex-wrap:wrap;justify-content:center", style)
        self.assertIn("width:min(calc(50% - 0.6rem),calc(82vh * 9 / 16))", style)
        self.assertIn("aspect-ratio:9/16", style)
        self.assertIn("@media (orientation:portrait) and (max-width:700px)", style)
        # Each caption stays under its own video; the link row follows both.
        daily = page.index(f'src="{DAILY_SRC}"')
        daily_caption = page.index(f'<a href="{X_SHORT}">Watch on X</a>')
        audit = page.index(f'src="{AUDIT_SRC}"')
        audit_caption = page.index(f'<a href="{X_AUDIT_SHORT}">Watch on X</a>')
        self.assertTrue(daily < daily_caption < audit < audit_caption < page.index('<p class="ds-links">'))
        listing = (self.repo.root / "daily-state" / "index.html").read_text(encoding="utf-8")
        self.assertEqual(listing.count(style), 1)

    def test_set_audit_short_url_requires_url_or_mp4(self):
        self.assertEqual(self.run_tool("set-audit-short-url", "--date", DATE), 1)
        self.assertNotIn("audit_short_url", self.edition())
        self.assertFalse((self.repo.edition_dir() / "audit-short.mp4").exists())

    def test_website_only_audit_short_hosts_without_an_x_url(self):
        self.assertEqual(self.run_tool(
            "set-short-url", "--date", DATE, "--url", X_SHORT, "--mp4", str(self.daily)), 0)
        self.assertEqual(self.run_tool(
            "set-audit-short-url", "--date", DATE, "--mp4", str(self.audit)), 0)
        edition = self.edition()
        self.assertNotIn("audit_short_url", edition)
        self.assertEqual(edition["hashes"]["audit_short_sha256"], sha(AUDIT_MP4))
        self.assertEqual((self.repo.edition_dir() / "audit-short.mp4").read_bytes(), AUDIT_MP4)
        page = self.page()
        self.assertEqual(page.count(f'src="{AUDIT_SRC}"'), 1)
        self.assertIn("<figcaption>Audit short</figcaption>", page)
        self.assertIn(
            f'<figcaption>Daily short · <a href="{X_SHORT}">Watch on X</a></figcaption>', page)
        self.assertEqual(page.count("Watch on X"), 1)
        self.assertNotIn(">Audit short</a>", page)
        self.assertNotIn(f"{X_AUDIT_SHORT}", page)
        listing = self.listing()
        self.assertEqual(listing.count(f'src="{AUDIT_SRC}"'), 1)
        self.assertIn("<figcaption>Audit short</figcaption>", listing)
        self.assertEqual(listing.count("Watch on X"), 1)
        audit = self.audit_page()
        self.assertEqual(audit.count(f'src="{AUDIT_SRC}"'), 1)
        self.assertEqual(audit.count("<video "), 1)
        self.assertIn("<figcaption>Audit short</figcaption>", audit)
        self.assertNotIn("Watch on X", audit)
        self.assertNotIn(">Audit short</a>", audit)
        self.assertNotIn('href=""', audit)
        self.assertLess(audit.index(f'src="{AUDIT_SRC}"'), audit.index('<a href="../">Daily State of AI</a>'))
        # Rerun is a no-op.
        before = (self.repo.edition_dir() / "edition.json").read_bytes()
        page_before, audit_before, listing_before = page, audit, listing
        self.assertEqual(self.run_tool(
            "set-audit-short-url", "--date", DATE, "--mp4", str(self.audit)), 0)
        self.assertEqual((self.repo.edition_dir() / "edition.json").read_bytes(), before)
        self.assertEqual(self.page(), page_before)
        self.assertEqual(self.audit_page(), audit_before)
        self.assertEqual(self.listing(), listing_before)

    def test_pruned_website_only_audit_short_renders_cleanly(self):
        self.assertEqual(self.run_tool(
            "set-short-url", "--date", DATE, "--url", X_SHORT, "--mp4", str(self.daily)), 0)
        self.assertEqual(self.run_tool(
            "set-audit-short-url", "--date", DATE, "--mp4", str(self.audit)), 0)
        changed = self.prune("2026-12-23")  # DATE + 31 days
        directory = self.repo.edition_dir()
        self.assertFalse((directory / "audit-short.mp4").exists())
        self.assertFalse((directory / "daily-short.mp4").exists())
        self.assertIn(f"content/daily-state/{DATE}/audit-short.mp4", changed)
        self.assertIn(f"daily-state/{DATE}/index.html", changed)
        self.assertIn(f"daily-state/{DATE}/audit/index.html", changed)
        edition = self.edition()
        self.assertNotIn("audit_short_sha256", edition["hashes"])
        self.assertNotIn("daily_short_sha256", edition["hashes"])
        self.assertNotIn("audit_short_url", edition)
        self.assertEqual(edition["video_url"], X_SHORT)
        page = self.page()
        self.assertEqual(page, self.repo.load()["html"])
        self.assertNotIn("<video", page)
        self.assertNotIn("ds-short", page)
        self.assertNotIn("audit-short", page)
        self.assertNotIn(">Audit short</a>", page)
        self.assertNotIn("Watch on X", page)
        self.assertIn(f'{SPOTIFY_ANCHOR} · <a href="{X_SHORT}">Short</a>', page)
        self.assertIn('<a href="audit/">Audit</a></p>', page)
        audit = self.audit_page()
        self.assertEqual(audit, self.repo.load()["audit_html"])
        self.assertNotIn("<video", audit)
        self.assertNotIn("ds-short", audit)
        self.assertNotIn("audit-short", audit)
        self.assertNotIn(">Audit short</a>", audit)
        self.assertNotIn("Watch on X", audit)
        self.assertNotIn('href=""', audit)
        self.assertIn('<a href="../">Daily State of AI</a>', audit)
        self.assertEqual(audit.count(HOUSE), 1)
        listing = self.listing()
        # The listing is refreshed by the next set-* call, not by prune itself.
        self.assertEqual(self.prune("2026-12-23"), [])

    def test_website_only_cartoon_short_hosts_alongside_daily_and_audit_shorts(self):
        self.set_both()
        cartoon_bytes = MP4 + b"cartoon"
        cartoon = self.repo.root / "cartoon.mp4"
        cartoon.write_bytes(cartoon_bytes)
        self.assertEqual(self.run_tool(
            "set-cartoon-short", "--date", DATE, "--mp4", str(cartoon)), 0)
        edition = self.edition()
        self.assertNotIn("cartoon_short_url", edition)
        self.assertEqual(edition["hashes"]["cartoon_short_sha256"], sha(cartoon_bytes))
        self.assertEqual((self.repo.edition_dir() / "cartoon-short.mp4").read_bytes(), cartoon_bytes)
        cartoon_src = f"/content/daily-state/{DATE}/cartoon-short.mp4"
        page = self.page()
        self.assertEqual(page.count("<video "), 3)
        self.assertEqual(page.count(f'src="{cartoon_src}"'), 1)
        self.assertIn("<figcaption>Cartoon short</figcaption>", page)
        self.assertLess(page.index(AUDIT_SRC), page.index(cartoon_src))
        # Audit page stays scoped to the audit short only.
        audit = self.audit_page()
        self.assertEqual(audit.count("<video "), 1)
        self.assertNotIn("cartoon-short.mp4", audit)
        # Rerun is a no-op.
        before = (self.repo.edition_dir() / "edition.json").read_bytes()
        self.assertEqual(self.run_tool(
            "set-cartoon-short", "--date", DATE, "--mp4", str(cartoon)), 0)
        self.assertEqual((self.repo.edition_dir() / "edition.json").read_bytes(), before)


class PublishedShortsTest(unittest.TestCase):
    """The live repo: latest hosted edition leads with both shorts; pruned/older pages fall back."""

    def test_2026_11_25_pruned_and_latest_hosted_page(self):
        pruned = daily_state.load_edition(str(ROOT), "2026-11-25")
        self.assertEqual(pruned["shorts"], {})
        self.assertNotIn("<video", pruned["html"])
        loaded = next(
            e for e in reversed(daily_state.load_editions(str(ROOT)))
            if {"daily", "audit"}.issubset(e.get("shorts", {}))
        )
        page = loaded["html"]
        self.assertLess(page.index("daily-short.mp4"), page.index("audit-short.mp4"))
        self.assertEqual(page.count(HOUSE), 1)

    def test_legacy_short_mp4_never_switches_the_layout(self):
        loaded = daily_state.load_edition(str(ROOT), "2026-11-22")
        self.assertEqual(loaded["shorts"], {})
        self.assertNotIn("<video", loaded["html"])


if __name__ == "__main__":
    unittest.main()
