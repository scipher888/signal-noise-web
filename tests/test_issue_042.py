"""Issue 42: byte-identical frozen essays, verbatim machine question before body,
no corrective note above either essay, source page hash, cross-picks below body,
unified Issue Hub (/issues/42/), and privacy/secret scan."""

import hashlib
import html
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import build  # noqa: E402

AUTHOR = ROOT / "p/why-ai-is-gta-6-for-geezers/index.html"
MACHINE = ROOT / "p/the-end-of-the-favor/index.html"
SOURCE = ROOT / "p/issue-042-source-material/index.html"
HUB = ROOT / "issues/42/index.html"

AUTHOR_SHA256 = "74d76d443a6edc7b202994c7d68db94b1fbd118b6b57fdc8ccb300a207772e51"
MACHINE_SHA256 = "4c344dfd903c14bf926002267f398f8009094454c4e6188dc771275b01487fa0"
SOURCE_SHA256 = "ba0951dbaf8ee89852d27394f8cc4be4b77954d841eec953fbef587e85ff575e"
Q = "Setting aside healthcare, accessibility, and scams, what will AI's most consequential impact be on how people experience aging and the second half of life?"


def _article_markdown(page: str, title: str, dek: str, trailing_nl: bool = True) -> str:
    h1 = html.unescape(re.search(r"<h1>(.*?)</h1>", page, re.S).group(1))
    assert h1 == title, h1
    em = html.unescape(re.search(r'<p class="dek"><em>(.*?)</em></p>', page, re.S).group(1))
    assert em == dek, em
    body = page.split('<nav class="cnav top"', 1)[1].split("</nav>", 1)[1]
    body = body.split('<p class="essay-sources">', 1)[0]
    paras = []
    for raw in re.findall(r"<p>(.*?)</p>", body, re.S):
        md_para = re.sub(r'<a href="([^"]+)">(.*?)</a>', r"[\2](\1)", raw, flags=re.S)
        md_para = re.sub(r"<em>(.*?)</em>", r"*\1*", md_para, flags=re.S)
        text = html.unescape(re.sub(r"<[^>]+>", "", md_para)).strip()
        if text:
            paras.append(text)
    end = "\n" if trailing_nl else ""
    return f"# {title}\n\n> {dek}\n\n" + "\n\n".join(paras) + end


class Issue42(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        build.build()

    def test_author_freeze_hash(self):
        page = AUTHOR.read_text(encoding="utf-8")
        md = _article_markdown(
            page,
            'Why AI Is "GTA 6" for Geezers',
            "Forget twitch reflexes and pixelated mayhem. Generative AI has accidentally built the first open-world playground where decades of lived experience are the winning cheat code.",
            trailing_nl=True,
        )
        self.assertEqual(hashlib.sha256(md.encode("utf-8")).hexdigest(), AUTHOR_SHA256)

    def test_machine_freeze_hash(self):
        page = MACHINE.read_text(encoding="utf-8")
        md = _article_markdown(
            page,
            "The End of the Favor",
            "By making it unnecessary for the old and the young to ask each other for anything, AI will turn later life into a test of who is wanted rather than who is needed.",
            trailing_nl=True,
        )
        self.assertEqual(hashlib.sha256(md.encode("utf-8")).hexdigest(), MACHINE_SHA256)

    def test_source_material_hash(self):
        page = SOURCE.read_text(encoding="utf-8")
        mix = re.search(r'<div class="src-mix">(.*?)</div>', page, re.S).group(1)
        text = html.unescape(re.sub(r"<[^>]+>", "", mix))
        self.assertEqual(hashlib.sha256(text.encode("utf-8")).hexdigest(), SOURCE_SHA256)
        self.assertIn("Written by the author, without AI", page)
        self.assertIn("AI reference", page)

    def test_machine_question_before_body(self):
        self.assertEqual(build.MACHINE_QUESTIONS[42][0], Q)
        page = MACHINE.read_text(encoding="utf-8")
        aside = re.search(r'<aside class="mq".*?</aside>', page, re.S).group(0)
        self.assertIn(f'<p class="mq-question">{html.escape(Q)}</p>', aside)
        self.assertLess(page.index("</aside>"), page.index("<p>A woman of seventy-eight receives a letter"))

    def test_no_corrective_note_above_essays(self):
        for path in (AUTHOR, MACHINE):
            page = path.read_text(encoding="utf-8")
            self.assertNotIn("ednote", page)
            self.assertNotIn("Editor&rsquo;s note", page)
            self.assertNotIn("correction note", page.lower())

    def test_cross_picks_below_body(self):
        author = AUTHOR.read_text(encoding="utf-8")
        self.assertIn("Muse Wonder", author)
        self.assertIn("issue-042/development/#author-muse", author)
        self.assertLess(author.index("They are building it."), author.index("Cross-pick"))

        machine = MACHINE.read_text(encoding="utf-8")
        self.assertIn("Muse Wonder", machine)
        self.assertIn("issue-042/development/#machine-muse", machine)
        self.assertLess(machine.index("because until now we never had to."), machine.index("Cross-pick"))

    def test_hub_and_raw_notes_phrasing(self):
        hub = HUB.read_text(encoding="utf-8")
        self.assertIn(html.escape(build.MACHINE_QUESTIONS[42][0]), hub)
        self.assertIn('Why AI Is "GTA 6" for Geezers', html.unescape(hub))
        self.assertIn("The End of the Favor", hub)
        self.assertIn("Where They Collide", hub)
        self.assertIn("issue-042/development/", hub)
        for path in (AUTHOR, MACHINE, SOURCE, HUB):
            blob = path.read_text(encoding="utf-8")
            self.assertNotIn("brain dump", blob.lower(), str(path))

    def test_audio_companions(self):
        a = "https://open.spotify.com/episode/6os4DHI62d5lh7e1c0rz4o"
        m = "https://open.spotify.com/episode/68bNd2CfZL0c3eTW0LDRsl"
        for p in (AUTHOR, MACHINE):
            page = p.read_text(encoding="utf-8")
            self.assertEqual(page.count(f'href="{a}"'), 2)
            self.assertEqual(page.count(f'href="{m}"'), 2)
        source = SOURCE.read_text(encoding="utf-8")
        self.assertNotIn(a, source)
        self.assertNotIn(m, source)
        hub = HUB.read_text(encoding="utf-8")
        self.assertIn(a, hub)
        self.assertIn(m, hub)

    def test_privacy_and_redaction(self):
        for path in (AUTHOR, MACHINE, SOURCE, HUB):
            blob = path.read_text(encoding="utf-8")
            self.assertFalse(re.search(r"\bJoel\b|\bTess\b", blob))
            for bad in ("sk-or-", "xai-", "/Users/", "OPENROUTER_API", "XAI_API_KEY", "gen-"):
                self.assertNotIn(bad, blob)


if __name__ == "__main__":
    unittest.main()
