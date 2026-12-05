"""Issue 40: byte-identical frozen essays, verbatim machine question before body,
no corrective note above either essay, source page hash, cross-picks below body,
and privacy/secret scan."""

import hashlib
import html
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import build  # noqa: E402

AUTHOR = ROOT / "p/ai-gave-us-a-genie-we-needed-a-fairy-godmother/index.html"
MACHINE = ROOT / "p/the-only-witness/index.html"
SOURCE = ROOT / "p/issue-040-source-material/index.html"

AUTHOR_SHA256 = "8ed650fda20251239b43c6d37b5ab25ccf791bd648c0f8b1c815fd00c5965252"
MACHINE_SHA256 = "814fea2d461772d010751b4225c019cddc4a9f3998e02c4c9ea12509a6bbcb3c"
SOURCE_SHA256 = "274bd8fe4ca2e02429d6ca6f29343f28019f51e2cb4f1b79c3a3029e8df73d0f"
Q = "When someone is iterating on a complex AI workflow, what is the biggest practical limitation of building with an AI assistant compared to an experienced human collaborator?"


def _article_markdown(page: str, title: str, dek: str) -> str:
    h1 = html.unescape(re.search(r"<h1>(.*?)</h1>", page, re.S).group(1))
    assert h1 == title, h1
    em = html.unescape(re.search(r'<p class="dek"><em>(.*?)</em></p>', page, re.S).group(1))
    assert em == dek, em
    body = page.split('<nav class="cnav top"', 1)[1].split("</nav>", 1)[1]
    body = body.split('<p class="essay-sources">', 1)[0]
    paras = []
    for raw in re.findall(r"<p>(.*?)</p>", body, re.S):
        md_para = re.sub(r"<em>(.*?)</em>", r"*\1*", raw, flags=re.S)
        text = html.unescape(re.sub(r"<[^>]+>", "", md_para)).strip()
        if text:
            paras.append(text)
    return f"# {title}\n*{dek}*\n\n" + "\n\n".join(paras) + "\n"


class Issue40(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        build.build()

    def test_author_freeze_hash(self):
        page = AUTHOR.read_text(encoding="utf-8")
        md = _article_markdown(
            page,
            "AI Gave Us a Genie. We Needed a Fairy Godmother.",
            "The models already know how our plans will fail. They just won't tell us unprompted, and they won't tell us when to stop.",
        )
        self.assertEqual(hashlib.sha256(md.encode("utf-8")).hexdigest(), AUTHOR_SHA256)

    def test_machine_freeze_hash(self):
        page = MACHINE.read_text(encoding="utf-8")
        md = _article_markdown(
            page,
            "The Only Witness",
            "An AI assistant can out-edit a veteran colleague and still know nothing about your project that didn't come from you.",
        )
        self.assertEqual(hashlib.sha256(md.encode("utf-8")).hexdigest(), MACHINE_SHA256)

    def test_source_material_hash(self):
        page = SOURCE.read_text(encoding="utf-8")
        mix = re.search(r'<div class="src-mix">(.*?)</div>', page, re.S).group(1)
        text = html.unescape(re.sub(r"<[^>]+>", "", mix))
        self.assertEqual(hashlib.sha256(text.encode("utf-8")).hexdigest(), SOURCE_SHA256)
        self.assertIn("written by the author, without AI", page)
        self.assertIn("There is no AI research text", page)

    def test_machine_question_before_body(self):
        self.assertEqual(build.MACHINE_QUESTIONS[40][0], Q)
        page = MACHINE.read_text(encoding="utf-8")
        aside = re.search(r'<aside class="mq".*?</aside>', page, re.S).group(0)
        self.assertIn(f'<p class="mq-question">{html.escape(Q)}</p>', aside)
        self.assertLess(page.index("</aside>"), page.index("<p>Midway down the extraction prompt"))

    def test_no_corrective_note_above_essays(self):
        for path in (AUTHOR, MACHINE):
            page = path.read_text(encoding="utf-8")
            self.assertNotIn("ednote", page)
            self.assertNotIn("Editor&rsquo;s note", page)
            self.assertNotIn("correction note", page.lower())

    def test_cross_picks_below_body(self):
        author = AUTHOR.read_text(encoding="utf-8")
        self.assertIn("Claude Fable 5.2", author)
        self.assertIn("issue-040/development/#author-fable", author)
        self.assertLess(author.index("build the thing you actually need instead."), author.index("Cross-pick"))

        machine = MACHINE.read_text(encoding="utf-8")
        self.assertIn("Gemini 4 Neon", machine)
        self.assertIn("issue-040/development/#machine-neon", machine)
        self.assertLess(machine.index("looking like clutter to anyone who wasn"), machine.index("Cross-pick"))

    def test_audio_companions(self):
        a = "https://open.spotify.com/episode/33Zu6rOlctJ5n7jwhRcTba"
        m = "https://open.spotify.com/episode/5htAnY5hIDgQVdmTaQ42Xq"
        for p in (AUTHOR, MACHINE):
            page = p.read_text(encoding="utf-8")
            self.assertEqual(page.count(f'href="{a}"'), 2)
            self.assertEqual(page.count(f'href="{m}"'), 2)
        source = SOURCE.read_text(encoding="utf-8")
        self.assertNotIn(a, source)
        self.assertNotIn(m, source)

    def test_privacy_and_redaction(self):
        for path in (AUTHOR, MACHINE, SOURCE):
            blob = path.read_text(encoding="utf-8")
            self.assertFalse(re.search(r"\bJoel\b|\bTess\b", blob))
            for bad in ("sk-or-", "xai-", "/Users/", "OPENROUTER_API", "XAI_API_KEY"):
                self.assertNotIn(bad, blob)


if __name__ == "__main__":
    unittest.main()
