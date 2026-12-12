"""Issue 41: byte-identical frozen essays, verbatim machine question before body,
no corrective note above either essay, source page hash, cross-picks below body,
unified Issue Hub (/issues/41/), and privacy/secret scan."""

import hashlib
import html
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import build  # noqa: E402

AUTHOR = ROOT / "p/the-coming-enlightenment-of-the-undisciplined-mind/index.html"
MACHINE = ROOT / "p/an-education-in-reverse/index.html"
SOURCE = ROOT / "p/issue-041-source-material/index.html"
HUB = ROOT / "issues/41/index.html"

AUTHOR_SHA256 = "be786db8ee704fee6e41382eb8d48380a6a04e9c31c233567dba5415738ac8a0"
MACHINE_SHA256 = "6498eb533269cbb23de5971a29c4dff6f46dfe756d8363b6ccc76d1fd5dfdeaf"
SOURCE_SHA256 = "1aef8fc4ca5c9497e2424ae28156a68bc76de6e245984de887feb804d38f12ac"
Q = (
    "Historically, understanding complex ideas required high intelligence, strong discipline, "
    "and sustained focus over long periods to gradually understand the underlying concepts and "
    "their interrelationships. AI is rapidly collapsing that friction and turning dense concepts "
    "into interactive, tailored, low-effort explanations on demand. Looking 10 to 20 years out, "
    "what will be the primary net effect of this shift on human intellect, creativity, and how "
    "society engages with complex ideas? Commit to a clear primary thesis rather than giving a "
    "balanced 50/50 hedge, and explain the mechanism behind your prediction."
)


def _article_markdown(page: str, title: str, dek: str, dek_style: str = "italic") -> str:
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
    dek_line = f"> {dek}" if dek_style == "quote" else f"*{dek}*"
    return f"# {title}\n\n{dek_line}\n\n" + "\n\n".join(paras) + "\n"


class Issue41(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        build.build()

    def test_author_freeze_hash(self):
        page = AUTHOR.read_text(encoding="utf-8")
        md = _article_markdown(
            page,
            "The Coming Enlightenment of the Undisciplined Mind",
            "Everyone fears AI will rot our brains. In truth, it is demolishing the friction barrier that has locked humanity\u2019s deepest ideas away from everyone except the iron-willed few.",
            dek_style="italic",
        )
        self.assertEqual(hashlib.sha256(md.encode("utf-8")).hexdigest(), AUTHOR_SHA256)

    def test_machine_freeze_hash(self):
        page = MACHINE.read_text(encoding="utf-8")
        md = _article_markdown(
            page,
            "An Education in Reverse",
            "AI will make us more inventive by putting a tutor within reach long after graduation, when we\u2019ve had years to collect the puzzles that make a difficult idea stick.",
            dek_style="quote",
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
        self.assertEqual(build.MACHINE_QUESTIONS[41][0], Q)
        page = MACHINE.read_text(encoding="utf-8")
        aside = re.search(r'<aside class="mq".*?</aside>', page, re.S).group(0)
        self.assertIn(f'<p class="mq-question">{html.escape(Q)}</p>', aside)
        self.assertLess(page.index("</aside>"), page.index("<p>The best time to study queueing theory"))

    def test_no_corrective_note_above_essays(self):
        for path in (AUTHOR, MACHINE):
            page = path.read_text(encoding="utf-8")
            self.assertNotIn("ednote", page)
            self.assertNotIn("Editor&rsquo;s note", page)
            self.assertNotIn("correction note", page.lower())

    def test_cross_picks_below_body(self):
        author = AUTHOR.read_text(encoding="utf-8")
        self.assertIn("Claude Fable 5.2", author)
        self.assertIn("issue-041/development/#author-fable", author)
        self.assertLess(author.index("how many minds we were missing."), author.index("Cross-pick"))

        machine = MACHINE.read_text(encoding="utf-8")
        self.assertIn("Gemini 4 Neon", machine)
        self.assertIn("issue-041/development/#machine-neon", machine)
        self.assertLess(machine.index("before it occurs to her to reach for her phone."), machine.index("Cross-pick"))

    def test_hub_and_raw_notes_phrasing(self):
        hub = HUB.read_text(encoding="utf-8")
        self.assertIn(build.MACHINE_QUESTIONS[41][0], hub)
        self.assertIn("The Coming Enlightenment of the Undisciplined Mind", hub)
        self.assertIn("An Education in Reverse", hub)
        self.assertIn("Where They Collide", hub)
        self.assertIn("issue-041/development/", hub)
        for path in (AUTHOR, MACHINE, SOURCE, HUB):
            blob = path.read_text(encoding="utf-8")
            self.assertNotIn("brain dump", blob.lower(), str(path))

    def test_audio_companions(self):
        a = "https://open.spotify.com/episode/0JBlQD4WtGtQ7v9b2Ty75k"
        m = "https://open.spotify.com/episode/0iCDHApOQVGAxgYjRvq184"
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
            for bad in ("sk-or-", "xai-", "/Users/", "OPENROUTER_API", "XAI_API_KEY"):
                self.assertNotIn(bad, blob)


if __name__ == "__main__":
    unittest.main()
