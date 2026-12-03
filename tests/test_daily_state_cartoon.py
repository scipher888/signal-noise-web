"""Site-hosted editorial cartoons on Daily State of AI edition pages. No network."""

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
from test_daily_neon_edition import DATE, HOUSE, MP4, X_SHORT, Repo, sha  # noqa: E402

JPG_BYTES = b"\xff\xd8\xff\xe0\x00\x10JFIF\x00\x01\x01\x00\x00\x01\x00\x01\x00\x00\xff\xd9"
PNG_BYTES = b"\x89PNG\r\n\x1a\n" + b"\x00" * 24
X_CARTOON = "https://x.com/signalnoisepub/status/2128321198442647788"
CAPTION = "Free to download. Bring your own data center."


class HostedCartoonTest(unittest.TestCase):
    def setUp(self):
        self.repo = Repo()
        self.assertEqual(self.repo.build(short=False), 0)
        self.daily = self.repo.root / "daily.mp4"
        self.daily.write_bytes(MP4)
        self.img = self.repo.root / "cartoon-src.jpg"
        self.img.write_bytes(JPG_BYTES)

    def tearDown(self):
        self.repo.close()

    def run_tool(self, *argv):
        with mock.patch.object(neon_edition, "REPO", str(self.repo.root)):
            return neon_edition.main(list(argv))

    def page(self):
        return (self.repo.root / "daily-state" / DATE / "index.html").read_text(encoding="utf-8")

    def edition(self):
        return json.loads((self.repo.edition_dir() / "edition.json").read_text())

    def test_set_cartoon_via_meta_embeds_between_disclaimer_and_report(self):
        self.assertEqual(
            self.run_tool("set-short-url", "--date", DATE, "--url", X_SHORT, "--mp4", str(self.daily)),
            0,
        )
        meta_dir = self.repo.root / "meta_src"
        meta_dir.mkdir()
        (meta_dir / "cartoon.jpg").write_bytes(JPG_BYTES)
        meta_path = meta_dir / "cartoon-published.json"
        meta_path.write_text(json.dumps({
            "date": DATE,
            "image_path": "cartoon.jpg",
            "x_url": X_CARTOON,
            "caption": CAPTION,
        }))

        self.assertEqual(self.run_tool("set-cartoon", "--meta", str(meta_path)), 0)

        edition = self.edition()
        self.assertEqual(edition["hashes"]["cartoon_sha256"], sha(JPG_BYTES))
        self.assertEqual(
            edition["cartoon"],
            {"file": "cartoon.jpg", "caption": CAPTION, "x_url": X_CARTOON},
        )
        self.assertEqual((self.repo.edition_dir() / "cartoon.jpg").read_bytes(), JPG_BYTES)

        page = self.page()
        src = f"/content/daily-state/{DATE}/cartoon.jpg"
        self.assertEqual(page.count('<section class="ds-cartoon">'), 1)
        self.assertEqual(page.count(f'src="{src}"'), 1)
        self.assertIn(f'<figcaption>{CAPTION} · <a href="{X_CARTOON}">View on X</a></figcaption>', page)
        disclaimer = page.index(f'<p class="disclaimer">{HOUSE}</p>')
        cartoon_pos = page.index('<section class="ds-cartoon">')
        report_pos = page.index('id="report"')
        self.assertTrue(disclaimer < cartoon_pos < report_pos)
        self.assertEqual(page.count(HOUSE), 1)

        # Rerun is a no-op.
        before_json = (self.repo.edition_dir() / "edition.json").read_bytes()
        before_html = page
        self.assertEqual(self.run_tool("set-cartoon", "--meta", str(meta_path)), 0)
        self.assertEqual((self.repo.edition_dir() / "edition.json").read_bytes(), before_json)
        self.assertEqual(self.page(), before_html)

    def test_cartoon_survives_hosted_short_pruning(self):
        self.assertEqual(
            self.run_tool("set-short-url", "--date", DATE, "--url", X_SHORT, "--mp4", str(self.daily)),
            0,
        )
        self.assertEqual(
            self.run_tool(
                "set-cartoon", "--date", DATE, "--image", str(self.img),
                "--url", X_CARTOON, "--caption", CAPTION,
            ),
            0,
        )
        with mock.patch.object(neon_edition, "REPO", str(self.repo.root)):
            neon_edition.prune_hosted_shorts("2026-12-23")  # DATE + 31 days
        self.assertFalse((self.repo.edition_dir() / "daily-short.mp4").exists())
        self.assertTrue((self.repo.edition_dir() / "cartoon.jpg").exists())
        page = self.page()
        self.assertNotIn("<video", page)
        self.assertEqual(page.count('<section class="ds-cartoon">'), 1)
        self.assertTrue(
            page.index(f'<p class="disclaimer">{HOUSE}</p>')
            < page.index('<section class="ds-cartoon">')
            < page.index('<div class="script">')
        )

    def test_png_cartoon_and_fail_closed_validation(self):
        png = self.repo.root / "cartoon-src.png"
        png.write_bytes(PNG_BYTES)
        self.assertEqual(
            self.run_tool("set-cartoon", "--date", DATE, "--image", str(png), "--url", X_CARTOON),
            0,
        )
        self.assertEqual(self.edition()["cartoon"]["file"], "cartoon.png")
        self.assertIn(f'src="/content/daily-state/{DATE}/cartoon.png"', self.page())
        self.assertIn(f'<figcaption>Editorial cartoon · <a href="{X_CARTOON}">View on X</a></figcaption>', self.page())

        # Different bytes are refused without mutating edition.
        before = (self.repo.edition_dir() / "edition.json").read_bytes()
        png.write_bytes(PNG_BYTES + b"1")
        self.assertEqual(
            self.run_tool("set-cartoon", "--date", DATE, "--image", str(png), "--url", X_CARTOON),
            1,
        )
        self.assertEqual((self.repo.edition_dir() / "edition.json").read_bytes(), before)

        # Tampering with frozen bytes holds.
        (self.repo.edition_dir() / "cartoon.png").write_bytes(PNG_BYTES + b"tampered")
        with self.assertRaises(daily_state.Hold):
            self.repo.load()

    def test_bad_image_or_url_refused_without_writing(self):
        before = (self.repo.edition_dir() / "edition.json").read_bytes()
        bad_img = self.repo.root / "bad.jpg"
        bad_img.write_bytes(b"not an image")
        self.assertEqual(
            self.run_tool("set-cartoon", "--date", DATE, "--image", str(bad_img), "--url", X_CARTOON),
            1,
        )
        self.assertEqual(
            self.run_tool(
                "set-cartoon", "--date", DATE, "--image", str(self.img),
                "--url", "https://x.com/someoneelse/status/12345",
            ),
            1,
        )
        self.assertEqual((self.repo.edition_dir() / "edition.json").read_bytes(), before)
        self.assertFalse((self.repo.edition_dir() / "cartoon.jpg").exists())


if __name__ == "__main__":
    unittest.main()
