"""Daily (root) Gemini 4 Neon audit editions. From 2026-11-22 they link Spotify. No network."""

import hashlib
import json
import os
import sys
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import daily_state  # noqa: E402
import neon_edition  # noqa: E402

DATE = "2026-11-22"
EPISODE_ID = "5N0wawFLP0cwayiO8XH0Ax"
EPISODE_URL = f"https://open.spotify.com/episode/{EPISODE_ID}"
SPOTIFY_ANCHOR = f'<a href="{EPISODE_URL}">Audio on Spotify</a>'
SPOTIFY_LINK = f'<p>{SPOTIFY_ANCHOR}</p>'
AUDIT_NAV = '<p><a href="audit/">Audit</a></p>'
HOUSE = "AI-generated \u00b7 may contain errors"
X_SHORT = "https://x.com/signalnoisepub/status/2124935746364850228"
X_AUDIT_SHORT = "https://x.com/signalnoisepub/status/2125317078139953354"
SCRIPT = "Welcome to the Daily State of AI.\n\nSecond paragraph with the insight.\n\nThird paragraph.\n"
PROMPT = "Here are today's AI news reports and X threads. What's the non-obvious insight others are missing?\n"
MP3 = b"ID3" + b"\x00" * 200
MP4 = b"\x00\x00\x00\x18ftypmp42" + b"\x00" * 200


def fake_spotify(title=None, episode_id=EPISODE_ID):
    title = title or f"Daily State of AI - {DATE}"

    def fetch(url):
        if "/episode/" in url:
            return {"title": title, "canonical_url": url, "id": url.rsplit("/", 1)[-1]}
        return {"episodes": [{"id": episode_id, "title": title, "uri": f"spotify:episode:{episode_id}"}]}
    return fetch


def sha(data):
    return hashlib.sha256(data).hexdigest()


def sources():
    return {
        "date": DATE,
        "urls": ["https://example.com/paper", "https://x.com/someone/status/1"],
        "stories": [{
            "index": 1, "title": "A story", "outlets": ["Example", "X"],
            "urls": ["https://example.com/paper", "https://x.com/someone/status/1"],
            "verification_status": "author_reported",
        }],
    }


def mini_run(**over):
    run = {
        "date": DATE, "status": "ok", "pipeline": "neon", "model": "google/gemini-4-neon",
        "reasoning_effort": "medium", "system_prompt": None, "editor": None, "qa": None,
        "edits_after_generation": "none (published as produced)", "fallback": "none (fail closed)",
        "prompts": {"episode": PROMPT}, "model_attempts": [{"model": "google/gemini-4-neon", "outcome": "ok"}],
        "words": 9, "duration_seconds": 300.0, "bundle_sha256": "a" * 64,
        "script_sha256": sha(SCRIPT.encode()), "material": {"source": "box_material", "sha256": "b" * 64, "chars": 10},
        "audit": {"gate": False, "status": "runs after publish"},
    }
    run.update(over)
    return run


class Repo:
    """A throwaway repo root with content/daily-state and a Mini mirror dir."""

    def __init__(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "content" / "daily-state").mkdir(parents=True)
        self.mirror = self.root / "mirror"
        self.mirror.mkdir()
        (self.mirror / "script.txt").write_text(SCRIPT, encoding="utf-8")
        (self.mirror / "sources.json").write_text(json.dumps(sources(), indent=2), encoding="utf-8")
        (self.mirror / "episode.mp3").write_bytes(MP3)
        (self.mirror / "run.json").write_text(json.dumps(mini_run()), encoding="utf-8")
        (self.mirror / "takeaways.json").write_text(
            json.dumps({"date": DATE, "spotify_episode_url": EPISODE_URL}), encoding="utf-8")
        self.short = self.root / "short.mp4"
        self.short.write_bytes(MP4)

    def edition_dir(self):
        return self.root / "content" / "daily-state" / DATE

    def build(self, short=True, run=None, fetch=None, extra=()):
        if run is not None:
            (self.mirror / "run.json").write_text(json.dumps(run), encoding="utf-8")
        argv = ["build", "--date", DATE, "--episode-dir", str(self.mirror), *extra]
        if short:
            argv += ["--short", str(self.short)]
        with mock.patch.object(neon_edition, "REPO", str(self.root)), \
                mock.patch.object(neon_edition, "spotify_fetch", fetch or fake_spotify()), \
                mock.patch.object(neon_edition, "utc_now", lambda: datetime(2026, 11, 22, 15, 20, tzinfo=timezone.utc)):
            return neon_edition.main(argv)

    def load(self):
        return daily_state.load_edition(str(self.root), DATE)

    def close(self):
        self.tmp.cleanup()


def write_audit(repo, script_sha=None, status="FAIL", takeaways=False):
    kit = repo.root / "kit"
    checks = kit / "checks" / DATE
    checks.mkdir(parents=True)
    (kit / "lib").mkdir()
    (kit / "lib" / "auditlib.py").write_text("# helpers\n")
    (kit / "run_audit.py").write_text("# runner\n")
    (checks / "e01-claim.py").write_text("CLAIM = {}\n")
    out = repo.root / "audit-out"
    out.mkdir()
    audit = {
        "meta": {
            "date": DATE,
            "artifacts": {"episode": {"path": "script.txt", "sha256": script_sha or sha(SCRIPT.encode())}},
            "summary": {"episode": {"PASS": 0, "FAIL": 1, "NEEDS-HUMAN": 0, "ERROR": 0}},
        },
        "results": [{
            "id": "e01-claim", "artifact": "episode", "quote": "the insight", "status": status,
            "source_quote": "a source line", "check_file": f"checks/{DATE}/e01-claim.py", "note": "",
        }],
    }
    if status != "FAIL":
        audit["meta"]["summary"]["episode"] = {"PASS": 1, "FAIL": 0, "NEEDS-HUMAN": 0, "ERROR": 0}
    if takeaways:
        (checks / "t01-claim.py").write_text("CLAIM = {}\n")
        (checks / "tc01-citation.py").write_text("CLAIM = {}\n")
        audit["results"] += [
            {"id": "t01-claim", "artifact": "takeaways", "quote": "a takeaway claim", "status": "PASS",
             "source_quote": "a source line", "check_file": f"checks/{DATE}/t01-claim.py", "note": ""},
            {"id": "tc01-citation", "artifact": "takeaways", "quote": None, "status": "FAIL",
             "source_quote": None, "check_file": f"checks/{DATE}/tc01-citation.py",
             "note": "Takeaway 1 cites https://elsewhere.example/x, which is not in the episode sources.json."},
        ]
        audit["meta"]["summary"]["takeaways"] = {"PASS": 1, "FAIL": 1, "NEEDS-HUMAN": 0, "ERROR": 0}
    (out / "audit.json").write_text(json.dumps(audit), encoding="utf-8")
    return kit, out


class DailyNeonEditionTest(unittest.TestCase):
    def setUp(self):
        self.repo = Repo()

    def tearDown(self):
        self.repo.close()

    def test_build_renders_raw_page_with_pending_audit(self):
        self.assertEqual(self.repo.build(), 0)
        loaded = self.repo.load()
        self.assertTrue(loaded["root_audit"])
        page = loaded["html"]
        self.assertIn(f"<h1>Daily State of AI - {DATE}</h1>", page)
        self.assertEqual(page.count(HOUSE), 1)
        self.assertIn(AUDIT_NAV, page)
        self.assertIn('<p class="disclaimer">%s</p>' % HOUSE, page)
        self.assertNotIn(' · <a href="audit/">Audit</a>', page)
        self.assertIn(SPOTIFY_ANCHOR, page)
        self.assertIn(
            '<p>%s · <a href="/content/daily-state/%s/short.mp4">Short</a></p>'
            % (SPOTIFY_ANCHOR, DATE),
            page,
        )
        self.assertNotIn("<audio", page)
        self.assertNotIn("episode.mp3", page)
        self.assertIn(f'<a href="/content/daily-state/{DATE}/short.mp4">Short</a>', page)
        self.assertIn(f'<link rel="canonical" href="https://www.signalandnoise.email/daily-state/{DATE}/">', page)
        self.assertIn("Welcome to the Daily State of AI.", page)
        self.assertIn(daily_state.AUDIT_PENDING_MARKER, loaded["audit_html"])
        self.assertEqual(sorted(loaded["files"]), [f"daily-state/{DATE}/audit/index.html", f"daily-state/{DATE}/index.html", f"daily-state/{DATE}/sources/index.html"])
        sources_page = loaded["sources_html"]
        self.assertIn("<h1>Sources</h1>", sources_page)
        self.assertIn(f'<p class="kicker">Daily State of AI - {DATE}</p>', sources_page)
        self.assertIn('<a href="https://example.com/paper">A story</a>', sources_page)
        self.assertIn("@someone on X", sources_page)
        self.assertIn(f'<a href="/content/daily-state/{DATE}/sources.json">Raw data</a>', sources_page)
        self.assertIn('<a href="../">Back to the edition</a>', sources_page)
        self.assertNotIn(f'<a href="/daily-state/{DATE}/sources/">Sources</a>', page)
        self.assertNotIn(f'<a href="/content/daily-state/{DATE}/sources.json">Sources</a>', page)
        self.assertIn('<section class="sources">', page)
        self.assertIn("<h2>Sources</h2>", page)
        edition = json.loads((self.repo.edition_dir() / "edition.json").read_text())
        self.assertEqual(edition["mode"], "audit")
        self.assertIsNone(edition["variant"])
        self.assertEqual(edition["audit"], {"gate": False, "attach": "after_publish"})
        self.assertEqual((self.repo.edition_dir() / "script.txt").read_text(), SCRIPT)
        self.assertIsNone(edition["audio_url"])
        self.assertEqual(edition["episode_url"], EPISODE_URL)
        self.assertEqual(edition["episode_id"], EPISODE_ID)
        self.assertEqual(edition["verification"]["method"], "public_episode_and_show")
        self.assertIsNone(edition["hashes"]["episode_sha256"])
        self.assertFalse((self.repo.edition_dir() / "episode.mp3").exists())

    def test_episode_url_falls_back_to_run_json(self):
        (self.repo.mirror / "takeaways.json").unlink()
        self.assertEqual(self.repo.build(run=mini_run(episode_url=EPISODE_URL)), 0)
        self.assertEqual(self.repo.load()["html"].count(SPOTIFY_ANCHOR), 1)

    def test_missing_spotify_url_refuses_the_build(self):
        (self.repo.mirror / "takeaways.json").unlink()
        self.assertEqual(self.repo.build(), 1)
        self.assertFalse(self.repo.edition_dir().exists())

    def test_show_or_malformed_url_refuses_the_build(self):
        for url in ("https://open.spotify.com/show/1AC7qV1tyVIICLtJVwBapp", "https://spotify.app.link/x"):
            with self.subTest(url=url):
                self.assertEqual(self.repo.build(extra=["--episode-url", url]), 1)
                self.assertFalse(self.repo.edition_dir().exists())

    def test_unverified_episode_refuses_the_build(self):
        self.assertEqual(self.repo.build(fetch=fake_spotify(title="Daily State of AI - 2026-11-21")), 1)
        self.assertEqual(self.repo.build(fetch=fake_spotify(episode_id="X" * 22)), 1)

        def broken(url):
            raise OSError("network down")
        self.assertEqual(self.repo.build(fetch=broken), 1)
        self.assertFalse(self.repo.edition_dir().exists())

    def test_recorded_verification_file_is_accepted(self):
        evidence = {
            "method": "public_episode_and_show", "checked_at": f"{DATE}T15:20Z",
            "episode": {"title": f"Daily State of AI - {DATE}", "canonical_url": EPISODE_URL, "id": EPISODE_ID},
            "show": {"id": "1AC7qV1tyVIICLtJVwBapp", "episodes": [
                {"id": EPISODE_ID, "title": f"Daily State of AI - {DATE}", "uri": f"spotify:episode:{EPISODE_ID}"}]},
        }
        path = self.repo.root / "evidence.json"
        path.write_text(json.dumps(evidence))

        def no_network(url):
            raise AssertionError("must not fetch")
        self.assertEqual(self.repo.build(fetch=no_network, extra=["--verification", str(path)]), 0)
        self.assertEqual(self.repo.load()["edition"]["verified_at"], f"{DATE}T15:20Z")

    def edit_edition(self, change):
        path = self.repo.edition_dir() / "edition.json"
        edition = json.loads(path.read_text())
        change(edition)
        path.write_text(json.dumps(edition))

    def test_self_hosted_mp3_after_2026_11_21_holds(self):
        self.repo.build()
        (self.repo.edition_dir() / "episode.mp3").write_bytes(MP3)
        with self.assertRaises(daily_state.Hold):
            self.repo.load()

    def test_old_self_hosted_shape_after_2026_11_21_holds(self):
        self.repo.build()
        (self.repo.edition_dir() / "episode.mp3").write_bytes(MP3)

        def legacy(edition):
            for key in ("episode_id", "episode_url", "verified_at", "verification"):
                edition.pop(key)
            edition["audio_url"] = f"/content/daily-state/{DATE}/episode.mp3"
            edition["hashes"]["episode_sha256"] = sha(MP3)
        self.edit_edition(legacy)
        with self.assertRaises(daily_state.Hold) as ctx:
            self.repo.load()
        self.assertIn("Spotify episode url is missing", str(ctx.exception))

    def test_player_plus_spotify_link_is_only_for_2026_11_21(self):
        self.repo.build()
        (self.repo.edition_dir() / "episode.mp3").write_bytes(MP3)

        def both(edition):
            edition["audio_url"] = f"/content/daily-state/{DATE}/episode.mp3"
            edition["hashes"]["episode_sha256"] = sha(MP3)
        self.edit_edition(both)
        with self.assertRaises(daily_state.Hold):
            self.repo.load()

    def test_published_2026_11_22_short_links_to_the_neon_x_post(self):
        href = "https://x.com/signalnoisepub/status/2124626912333177200"
        loaded = daily_state.load_edition(str(ROOT), "2026-11-22")
        page = loaded["html"]
        self.assertEqual(loaded["edition"]["video_url"], href)
        self.assertEqual(page.count(f'<a href="{href}">Short</a>'), 1)
        self.assertNotIn("/content/daily-state/2026-11-22/short.mp4", page)
        # The self-hosted mp4 stays on disk, hashed, but the page no longer points at it.
        self.assertTrue((ROOT / "content" / "daily-state" / "2026-11-22" / "short.mp4").is_file())

    def test_https_short_url_is_allowed_when_the_mp4_is_present(self):
        self.repo.build()
        href = "https://x.com/signalnoisepub/status/2124626912333177200"
        self.edit_edition(lambda edition: edition.update(video_url=href))
        page = self.repo.load()["html"]
        self.assertEqual(page.count(f'<a href="{href}">Short</a>'), 1)

    def test_malformed_https_short_url_holds(self):
        self.repo.build()
        self.edit_edition(lambda edition: edition.update(video_url="https://"))
        with self.assertRaises(daily_state.Hold):
            self.repo.load()

    def test_https_short_url_is_allowed_without_a_local_mp4(self):
        self.assertEqual(self.repo.build(short=False), 0)
        self.edit_edition(lambda edition: edition.update(video_url=X_SHORT))
        page = self.repo.load()["html"]
        self.assertEqual(page.count('<a href="%s">Short</a>' % X_SHORT), 1)
        self.assertIn("%s · <a href=\"%s\">Short</a>" % (SPOTIFY_ANCHOR, X_SHORT), page)
        self.assertNotIn(f'<a href="/daily-state/{DATE}/sources/">Sources</a>', page)
        self.assertIn('<section class="sources">', page)
        self.assertIn(AUDIT_NAV, page)
        self.assertFalse((self.repo.edition_dir() / "short.mp4").exists())
        self.assertEqual(page.count(HOUSE), 1)
        self.assertEqual(page.count('<a href="audit/">Audit</a>'), 1)
        self.assertEqual(page.count("Audio on Spotify"), 1)

    def test_normalize_short_x_url_strips_query_and_video_suffix(self):
        dirty = X_SHORT + "/video/1?a=29G49578a8rqTGiEQJ8&s=46"
        self.assertEqual(neon_edition.normalize_short_x_url(dirty), X_SHORT)
        self.assertEqual(neon_edition.normalize_short_x_url(X_SHORT + "/"), X_SHORT)
        self.assertEqual(
            neon_edition.normalize_short_x_url("https://www.x.com/SignalNoisePub/status/2124935746364850228"),
            X_SHORT,
        )
        for bad in (
            "http://x.com/signalnoisepub/status/2124935746364850228",
            "https://twitter.com/signalnoisepub/status/2124935746364850228",
            "https://x.com/someoneelse/status/2124935746364850228",
            "https://x.com/signalnoisepub/status/abc",
            "https://x.com/signalnoisepub/status/2124935746364850228/photos",
            "https://",
        ):
            with self.subTest(bad=bad):
                with self.assertRaises(daily_state.Hold):
                    neon_edition.normalize_short_x_url(bad)

    def _run_set_short_url(self, url, date=DATE):
        with mock.patch.object(neon_edition, "REPO", str(self.repo.root)):
            return neon_edition.main(["set-short-url", "--date", date, "--url", url])

    def test_set_short_url_writes_and_is_idempotent(self):
        self.assertEqual(self.repo.build(short=False), 0)
        dirty = X_SHORT + "/video/1?a=1&s=2"
        self.assertEqual(self._run_set_short_url(dirty), 0)
        edition = json.loads((self.repo.edition_dir() / "edition.json").read_text())
        self.assertEqual(edition["video_url"], X_SHORT)
        page_path = self.repo.root / "daily-state" / DATE / "index.html"
        page = page_path.read_text(encoding="utf-8")
        self.assertEqual(page.count('<a href="%s">Short</a>' % X_SHORT), 1)
        self.assertIn("%s · <a href=\"%s\">Short</a>" % (SPOTIFY_ANCHOR, X_SHORT), page)
        self.assertNotIn(f'<a href="/daily-state/{DATE}/sources/">Sources</a>', page)
        self.assertIn('<section class="sources">', page)
        self.assertIn(AUDIT_NAV, page)
        self.assertNotIn("/content/daily-state/%s/short.mp4" % DATE, page)
        self.assertEqual(page.count(HOUSE), 1)
        self.assertEqual(page.count('<a href="audit/">Audit</a>'), 1)
        self.assertEqual(page.count("Audio on Spotify"), 1)
        edition_bytes = (self.repo.edition_dir() / "edition.json").read_bytes()
        page_bytes = page_path.read_bytes()
        edition_mtime = (self.repo.edition_dir() / "edition.json").stat().st_mtime_ns
        page_mtime = page_path.stat().st_mtime_ns
        self.assertEqual(self._run_set_short_url(X_SHORT), 0)
        self.assertEqual((self.repo.edition_dir() / "edition.json").read_bytes(), edition_bytes)
        self.assertEqual(page_path.read_bytes(), page_bytes)
        self.assertEqual((self.repo.edition_dir() / "edition.json").stat().st_mtime_ns, edition_mtime)
        self.assertEqual(page_path.stat().st_mtime_ns, page_mtime)

    def test_set_short_url_rejects_a_bad_url_without_writing(self):
        self.assertEqual(self.repo.build(short=False), 0)
        before = (self.repo.edition_dir() / "edition.json").read_bytes()
        self.assertEqual(self._run_set_short_url("https://x.com/other/status/1"), 1)
        self.assertEqual((self.repo.edition_dir() / "edition.json").read_bytes(), before)
        self.assertFalse((self.repo.root / "daily-state" / DATE / "index.html").exists())


    def _run_set_audit_short_url(self, url, date=DATE):
        with mock.patch.object(neon_edition, "REPO", str(self.repo.root)):
            return neon_edition.main(["set-audit-short-url", "--date", date, "--url", url])

    def _assert_edition_invariants(self, page, edition=None):
        self.assertIn(f"<h1>Daily State of AI - {DATE}</h1>", page)
        self.assertEqual(page.count(HOUSE), 1)
        self.assertEqual(page.count('<a href="audit/">Audit</a>'), 1)
        self.assertIn('<p><a href="audit/">Audit</a>', page)
        self.assertEqual(page.count("Audio on Spotify"), 1)
        self.assertIn(SPOTIFY_ANCHOR, page)
        self.assertEqual(page.count(f'<a href="/daily-state/{DATE}/sources/">Sources</a>'), 0)
        self.assertIn('<section class="sources">', page)
        if edition is not None:
            daily_state.assert_headline_block(page, edition)
            daily_state.assert_edition_page(page, edition)
            daily_state.assert_audit_nav(page, edition)
            if edition.get("audit_short_url"):
                self.assertIn(
                    '<a href="%s">Audit short</a>' % edition["audit_short_url"],
                    page,
                )
            else:
                self.assertNotIn(">Audit short</a>", page)

    def test_set_audit_short_url_writes_audit_and_edition_pages_and_is_idempotent(self):
        self.assertEqual(self.repo.build(short=False), 0)
        dirty = X_AUDIT_SHORT + "/video/1?s=20"
        self.assertEqual(self._run_set_audit_short_url(dirty), 0)
        edition = json.loads((self.repo.edition_dir() / "edition.json").read_text())
        self.assertEqual(edition["audit_short_url"], X_AUDIT_SHORT)
        edition_path = self.repo.root / "daily-state" / DATE / "index.html"
        self.assertTrue(edition_path.is_file())
        page = edition_path.read_text(encoding="utf-8")
        audit_path = self.repo.root / "daily-state" / DATE / "audit" / "index.html"
        audit = audit_path.read_text(encoding="utf-8")
        short = '<a href="%s">Audit short</a>' % X_AUDIT_SHORT
        edition_link = '<p><a href="../">Daily State of AI</a></p>'
        self.assertEqual(audit.count(short), 1)
        self.assertIn('<p>%s</p>' % short, audit)
        self.assertEqual(audit.count(edition_link), 1)
        self.assertLess(audit.find(edition_link), audit.find(short))
        self.assertLess(audit.find(short), audit.find('<p class="disclaimer">'))
        self.assertNotIn("Watch the audit short", audit)
        self.assertNotIn("ds-audit-short", audit)
        self.assertNotIn("Watch the audit short", page)
        self.assertEqual(page.count(short), 1)
        self.assertIn(
            '<p><a href="audit/">Audit</a> · %s</p>' % short,
            page,
        )
        self._assert_edition_invariants(page, edition)
        edition_bytes = (self.repo.edition_dir() / "edition.json").read_bytes()
        audit_bytes = audit_path.read_bytes()
        page_bytes = edition_path.read_bytes()
        edition_mtime = (self.repo.edition_dir() / "edition.json").stat().st_mtime_ns
        audit_mtime = audit_path.stat().st_mtime_ns
        page_mtime = edition_path.stat().st_mtime_ns
        self.assertEqual(self._run_set_audit_short_url(X_AUDIT_SHORT), 0)
        self.assertEqual((self.repo.edition_dir() / "edition.json").read_bytes(), edition_bytes)
        self.assertEqual(audit_path.read_bytes(), audit_bytes)
        self.assertEqual(edition_path.read_bytes(), page_bytes)
        self.assertEqual((self.repo.edition_dir() / "edition.json").stat().st_mtime_ns, edition_mtime)
        self.assertEqual(audit_path.stat().st_mtime_ns, audit_mtime)
        self.assertEqual(edition_path.stat().st_mtime_ns, page_mtime)

    def test_set_audit_short_url_rejects_a_bad_url_without_writing(self):
        self.assertEqual(self.repo.build(short=False), 0)
        before = (self.repo.edition_dir() / "edition.json").read_bytes()
        self.assertEqual(self._run_set_audit_short_url("https://x.com/other/status/1"), 1)
        self.assertEqual((self.repo.edition_dir() / "edition.json").read_bytes(), before)
        self.assertFalse((self.repo.root / "daily-state" / DATE / "audit" / "index.html").exists())
        self.assertFalse((self.repo.root / "daily-state" / DATE / "index.html").exists())
        self.assertNotIn("audit_short_url", json.loads(before))

    def test_audit_page_omits_the_link_when_url_is_absent(self):
        self.assertEqual(self.repo.build(short=False), 0)
        loaded = self.repo.load()
        self.assertNotIn("Watch the audit short", loaded["audit_html"])
        self.assertNotIn(">Audit short</a>", loaded["audit_html"])
        self.assertNotIn("ds-audit-short", loaded["audit_html"])
        self.assertIn('<p><a href="../">Daily State of AI</a></p>', loaded["audit_html"])
        self.assertNotIn("audit_short_url", loaded["edition"])
        page = loaded["html"]
        self._assert_edition_invariants(page, loaded["edition"])

    def test_set_audit_short_url_keeps_edition_invariants_and_survives_attach(self):
        self.assertEqual(self.repo.build(short=False), 0)
        self.assertEqual(self._run_set_audit_short_url(X_AUDIT_SHORT), 0)
        kit, out = write_audit(self.repo)
        with mock.patch.object(neon_edition, "REPO", str(self.repo.root)):
            self.assertEqual(neon_edition.main(
                ["attach-audit", "--date", DATE, "--audit-out", str(out), "--kit", str(kit)]
            ), 0)
        loaded = self.repo.load()
        audit = loaded["audit_html"]
        link = '<a href="%s">Audit short</a>' % X_AUDIT_SHORT
        edition_link = '<p><a href="../">Daily State of AI</a></p>'
        self.assertEqual(audit.count(link), 1)
        self.assertEqual(audit.count(edition_link), 1)
        episode = "Episode 0 PASS / 1 FAIL / 0 NEEDS-HUMAN"
        self.assertIn(episode, audit)
        self.assertIn('<figcaption class="kicker ds-prompt-label">Audit results</figcaption>', audit)
        self.assertIn("<pre>%s</pre>" % episode, audit)
        self.assertLess(audit.find("Audit results"), audit.find(episode))
        self.assertLess(audit.find(episode), audit.find(edition_link))
        self.assertLess(audit.find(edition_link), audit.find(link))
        self.assertLess(audit.find(link), audit.find("<h2>"))
        self._assert_edition_invariants(loaded["html"], loaded["edition"])
        # Regenerating the audit page after attach does not change the edition page once written.
        self.assertEqual(self._run_set_audit_short_url(X_AUDIT_SHORT), 0)
        self._assert_edition_invariants(loaded["html"], loaded["edition"])


    def _seed_home(self):
        home = (
            "<!doctype html><html lang=\"en\"><head><title>Home</title></head><body><main>"
            "<section class=\"latest daily-latest\"></section>"
            "<section class=\"recent\"><h2>Recent</h2></section>"
            "</main></body></html>"
        )
        (self.repo.root / "index.html").write_text(home, encoding="utf-8")

    def _run_set_headline(self, headline, date=DATE, variant=None):
        argv = ["set-headline", "--date", date, "--headline", headline]
        if variant:
            argv += ["--variant", variant]
        with mock.patch.object(neon_edition, "REPO", str(self.repo.root)):
            return neon_edition.main(argv)

    def test_set_headline_is_idempotent_and_keeps_the_h1(self):
        self.assertEqual(self.repo.build(short=False), 0)
        self._seed_home()
        headline = "OpenAI caps speed. Capability still leaks."
        self.assertEqual(self._run_set_headline(headline), 0)
        edition = json.loads((self.repo.edition_dir() / "edition.json").read_text())
        self.assertEqual(edition["headline"], headline)
        page = (self.repo.root / "daily-state" / DATE / "index.html").read_text(encoding="utf-8")
        self.assertIn("<h1>Daily State of AI - %s</h1>" % DATE, page)
        self.assertIn('<p class="ds-headline">%s</p>' % headline, page)
        self.assertLess(page.index("<h1>"), page.index('class="ds-headline"'))
        self.assertEqual(page.count(HOUSE), 1)
        self.assertEqual(page.count('<a href="audit/">Audit</a>'), 1)
        self.assertEqual(page.count("Audio on Spotify"), 1)
        listing = (self.repo.root / "daily-state" / "index.html").read_text(encoding="utf-8")
        self.assertIn('<a href="%s/">%s</a>' % (DATE, headline), listing)
        self.assertNotIn("Daily State of AI - %s</a>" % DATE, listing)
        edition_bytes = (self.repo.edition_dir() / "edition.json").read_bytes()
        page_bytes = (self.repo.root / "daily-state" / DATE / "index.html").read_bytes()
        listing_bytes = (self.repo.root / "daily-state" / "index.html").read_bytes()
        self.assertEqual(self._run_set_headline(headline), 0)
        self.assertEqual((self.repo.edition_dir() / "edition.json").read_bytes(), edition_bytes)
        self.assertEqual((self.repo.root / "daily-state" / DATE / "index.html").read_bytes(), page_bytes)
        self.assertEqual((self.repo.root / "daily-state" / "index.html").read_bytes(), listing_bytes)

    def test_set_headline_rejects_a_too_long_line(self):
        self.assertEqual(self.repo.build(short=False), 0)
        self._seed_home()
        before = (self.repo.edition_dir() / "edition.json").read_bytes()
        too_long = " ".join(["word"] * 15)
        self.assertEqual(self._run_set_headline(too_long), 1)
        self.assertEqual((self.repo.edition_dir() / "edition.json").read_bytes(), before)

    def test_listing_keeps_the_generic_title_without_a_headline(self):
        editions = [{
            "date": DATE,
            "variant": None,
            "edition": {"title": "Daily State of AI - %s" % DATE, "episode_url": EPISODE_URL},
            "paragraphs": ["Welcome to the Daily State of AI.", "Insight paragraph."],
        }]
        listing = daily_state.render_listing_html(editions)
        self.assertIn('<a href="%s/">Daily State of AI - %s</a>' % (DATE, DATE), listing)


    def test_published_2026_11_21_keeps_player_and_adds_spotify_link(self):
        loaded = daily_state.load_edition(str(ROOT), "2026-11-21")
        page = loaded["html"]
        player = '<p><audio controls src="/content/daily-state/2026-11-21/episode.mp3"></audio></p>'
        primary = (
            '<p><a href="https://open.spotify.com/episode/5N0wawFLP0cwayiO8XH0Am">Audio on Spotify</a>'
            ' · <a href="/content/daily-state/2026-11-21/short.mp4">Short</a></p>'
        )
        self.assertEqual(page.count(player + "\n" + primary), 1)
        self.assertEqual(page.count("open.spotify.com/episode/"), 1)
        self.assertIn(AUDIT_NAV, page)
        self.assertIn('<p class="disclaimer">%s</p>' % HOUSE, page)

    def test_tampered_spotify_receipt_holds(self):
        self.repo.build()
        changes = (
            lambda e: e.pop("verification"),
            lambda e: e.update(episode_id="Y" * 22),
            lambda e: e.update(verified_at="2026-11-20T15:20Z"),
            lambda e: e.update(audio_url=f"/content/daily-state/{DATE}/episode.mp3"),
            lambda e: e.update(episode_url="https://open.spotify.com/show/1AC7qV1tyVIICLtJVwBapp"),
        )
        original = (self.repo.edition_dir() / "edition.json").read_text()
        for change in changes:
            with self.subTest(change=change):
                (self.repo.edition_dir() / "edition.json").write_text(original)
                self.edit_edition(change)
                with self.assertRaises(daily_state.Hold):
                    self.repo.load()

    def test_build_without_short_has_no_short_link(self):
        self.assertEqual(self.repo.build(short=False), 0)
        page = self.repo.load()["html"]
        self.assertNotIn(">Short</a>", page)

    def test_build_refuses_failed_or_non_neon_runs(self):
        self.assertEqual(self.repo.build(run=mini_run(status="failed")), 1)
        self.assertFalse(self.repo.edition_dir().exists())
        self.assertEqual(self.repo.build(run=mini_run(pipeline="editor")), 1)
        self.assertEqual(self.repo.build(run=mini_run(script_sha256="c" * 64)), 1)

    def test_build_refuses_an_existing_edition(self):
        self.assertEqual(self.repo.build(), 0)
        self.assertEqual(self.repo.build(), 1)

    def test_edited_script_holds(self):
        self.repo.build()
        (self.repo.edition_dir() / "script.txt").write_text(SCRIPT + "edit\n")
        with self.assertRaises(daily_state.Hold):
            self.repo.load()

    def test_video_url_without_short_holds(self):
        self.repo.build()
        (self.repo.edition_dir() / "short.mp4").unlink()
        with self.assertRaises(daily_state.Hold):
            self.repo.load()

    def test_editor_receipt_or_gate_holds(self):
        self.repo.build()
        path = self.repo.edition_dir() / "edition.json"
        edition = json.loads(path.read_text())
        edition["audit"] = {"gate": True, "attach": "after_publish"}
        path.write_text(json.dumps(edition))
        with self.assertRaises(daily_state.Hold):
            self.repo.load()

    def test_unknown_file_holds(self):
        self.repo.build()
        (self.repo.edition_dir() / "qa.json").write_text("{}")
        with self.assertRaises(daily_state.Hold):
            self.repo.load()

    def test_attach_audit_renders_counts(self):
        self.repo.build()
        kit, out = write_audit(self.repo)
        with mock.patch.object(neon_edition, "REPO", str(self.repo.root)):
            rc = neon_edition.main(["attach-audit", "--date", DATE, "--audit-out", str(out), "--kit", str(kit)])
        self.assertEqual(rc, 0)
        loaded = self.repo.load()
        self.assertNotIn(daily_state.AUDIT_PENDING_MARKER, loaded["audit_html"])
        self.assertIn("Episode 0 PASS / 1 FAIL / 0 NEEDS-HUMAN", loaded["audit_html"])
        self.assertNotIn("Short: not audited", loaded["audit_html"])
        self.assertNotIn("Short 0 PASS / 0 FAIL / 0 NEEDS-HUMAN", loaded["audit_html"])
        self.assertNotIn('<p class="row">Short ', loaded["audit_html"])
        self.assertIn(f"content/daily-state/{DATE}/audit/checks/{DATE}/e01-claim.py", loaded["audit_html"])
        # The edition page itself does not change when the audit lands.
        self.assertIn(AUDIT_NAV, loaded["html"])

    def test_attach_audit_shows_takeaway_checks(self):
        self.repo.build()
        kit, out = write_audit(self.repo, takeaways=True)
        with mock.patch.object(neon_edition, "REPO", str(self.repo.root)):
            rc = neon_edition.main(["attach-audit", "--date", DATE, "--audit-out", str(out), "--kit", str(kit)])
        self.assertEqual(rc, 0)
        html_text = self.repo.load()["audit_html"]
        self.assertIn("Takeaways 1 PASS / 1 FAIL / 0 NEEDS-HUMAN", html_text)
        self.assertIn("<h2>Takeaways</h2>", html_text)
        self.assertIn("not in the episode sources.json", html_text)

    def test_audit_without_takeaways_has_no_takeaways_row(self):
        self.repo.build()
        kit, out = write_audit(self.repo)
        with mock.patch.object(neon_edition, "REPO", str(self.repo.root)):
            neon_edition.main(["attach-audit", "--date", DATE, "--audit-out", str(out), "--kit", str(kit)])
        self.assertNotIn("Takeaways", self.repo.load()["audit_html"])

    def test_attach_audit_for_another_script_holds(self):
        self.repo.build()
        kit, out = write_audit(self.repo, script_sha="d" * 64)
        with mock.patch.object(neon_edition, "REPO", str(self.repo.root)):
            rc = neon_edition.main(["attach-audit", "--date", DATE, "--audit-out", str(out), "--kit", str(kit)])
        self.assertEqual(rc, 1)
        self.assertFalse((self.repo.edition_dir() / "audit").exists())

    def test_only_the_pending_audit_page_may_be_replaced(self):
        self.repo.build()
        repo = str(self.repo.root)
        first = daily_state.render_output([self.repo.load()])
        daily_state.commit_output(repo, first, write=True, allow_correction=False)
        kit, out = write_audit(self.repo)
        with mock.patch.object(neon_edition, "REPO", repo):
            neon_edition.main(["attach-audit", "--date", DATE, "--audit-out", str(out), "--kit", str(kit)])
        second = daily_state.render_output([self.repo.load()])
        result = daily_state.commit_output(repo, second, write=True, allow_correction=False)
        self.assertEqual(result["wrote"], 1)
        # A finished audit page is now frozen like the edition page.
        changed = dict(second)
        changed[f"daily-state/{DATE}/audit/index.html"] += "<!-- changed -->"
        with self.assertRaises(daily_state.Hold):
            daily_state.commit_output(repo, changed, write=True, allow_correction=False)
        edited = dict(second)
        edited[f"daily-state/{DATE}/index.html"] += "<!-- changed -->"
        with self.assertRaises(daily_state.Hold):
            daily_state.commit_output(repo, edited, write=True, allow_correction=False)

    def test_build_accepts_antigravity_neon_model(self):
        (self.repo.mirror / "headline.txt").write_text("Headline From Mirror Today\n", encoding="utf-8")
        self.assertEqual(self.repo.build(run=mini_run(model="antigravity/gemini-4-neon")), 0)
        loaded = self.repo.load()
        self.assertIn("Google Gemini 4 Neon", loaded["html"])
        self.assertTrue((self.repo.edition_dir() / "headline.txt").is_file())


class SelfHostedAudioResumeTest(unittest.TestCase):
    DATE = "2026-12-14"

    def setUp(self):
        self.repo = Repo()
        (self.repo.mirror / "takeaways.json").unlink()
        sources_path = self.repo.mirror / "sources.json"
        sources = json.loads(sources_path.read_text(encoding="utf-8"))
        sources["date"] = self.DATE
        sources_path.write_text(json.dumps(sources), encoding="utf-8")

    def tearDown(self):
        self.repo.close()

    def edition_dir(self):
        return self.repo.root / "content" / "daily-state" / self.DATE

    def _build(self):
        run = mini_run(date=self.DATE, model="antigravity/gemini-4-neon")
        (self.repo.mirror / "run.json").write_text(json.dumps(run), encoding="utf-8")
        argv = ["build", "--date", self.DATE, "--episode-dir", str(self.repo.mirror)]
        def no_network(url):
            raise AssertionError("must not call Spotify for self-hosted editions")
        with mock.patch.object(neon_edition, "REPO", str(self.repo.root)), \
             mock.patch.object(neon_edition, "spotify_fetch", no_network):
            return neon_edition.main(argv)

    def test_build_self_hosts_audio_without_spotify_from_2026_12_14(self):
        self.assertEqual(self._build(), 0)
        edition_dir = self.edition_dir()
        self.assertEqual((edition_dir / "episode.mp3").read_bytes(), MP3)
        edition = json.loads((edition_dir / "edition.json").read_text())
        self.assertEqual(edition["audio_url"], f"/content/daily-state/{self.DATE}/episode.mp3")
        self.assertEqual(edition["hashes"]["episode_sha256"], sha(MP3))
        for key in ("episode_id", "episode_url", "verified_at", "verification"):
            self.assertNotIn(key, edition)
        loaded = daily_state.load_edition(str(self.repo.root), self.DATE)
        page = loaded["html"]
        audio_tag = f'<audio controls preload="metadata" src="/content/daily-state/{self.DATE}/episode.mp3"></audio>'
        self.assertEqual(page.count(audio_tag), 1)
        self.assertNotIn("open.spotify.com", page)
        self.assertNotIn("Audio on Spotify", page)
        listing = daily_state.render_listing_html([loaded])
        self.assertIn('<section class="ds-latest">', listing)
        self.assertEqual(listing.count(audio_tag), 1)
        self.assertNotIn("open.spotify.com", listing)

    def test_missing_episode_mp3_refuses_self_hosted_build(self):
        (self.repo.mirror / "episode.mp3").unlink()
        self.assertEqual(self._build(), 1)
        self.assertFalse(self.edition_dir().exists())

    def test_self_hosted_audio_works_with_hosted_shorts(self):
        self.assertEqual(self._build(), 0)
        daily_mp4 = self.repo.root / "daily.mp4"
        daily_mp4.write_bytes(MP4)
        audit_mp4 = self.repo.root / "audit.mp4"
        audit_mp4.write_bytes(MP4 + b"audit")
        with mock.patch.object(neon_edition, "REPO", str(self.repo.root)):
            self.assertEqual(neon_edition.main([
                "set-short-url", "--date", self.DATE, "--mp4", str(daily_mp4),
            ]), 0)
            self.assertEqual(neon_edition.main([
                "set-audit-short-url", "--date", self.DATE, "--mp4", str(audit_mp4),
            ]), 0)
        page = (self.repo.root / "daily-state" / self.DATE / "index.html").read_text(encoding="utf-8")
        listing = (self.repo.root / "daily-state" / "index.html").read_text(encoding="utf-8")
        audio_tag = f'<audio controls preload="metadata" src="/content/daily-state/{self.DATE}/episode.mp3"></audio>'
        for html_doc in (page, listing):
            self.assertEqual(html_doc.count(audio_tag), 1)
            self.assertLess(html_doc.index(audio_tag), html_doc.index("daily-short.mp4"))
            self.assertNotIn("open.spotify.com", html_doc)
            self.assertNotIn("Audio on Spotify", html_doc)
        self.assertIn('<p class="ds-links"><a href="audit/">Audit</a></p>', page)
        self.assertIn(
            f'<p class="ds-links"><a href="{self.DATE}/#report">Written report</a> · <a href="{self.DATE}/audit/">Audit</a></p>',
            listing,
        )


if __name__ == "__main__":
    unittest.main()
