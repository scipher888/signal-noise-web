"""Issue 39: the verbatim machine question outside the frozen prose, no corrective note above either essay,
and a source page that reproduces the published brain dump."""

import hashlib
import html
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import build  # noqa: E402

AUTHOR = ROOT / "p/in-praise-of-the-ai-dilettante/index.html"
MACHINE = ROOT / "p/the-tutor-who-never-sighs/index.html"
SOURCE = ROOT / "p/issue-039-source-material/index.html"
SOURCE_SHA256 = "8aa0bdf7406794aa90a1a2f509eea63232f7c4cf19dd727e47f6bf16300bce11"
AUTHOR_SHA256 = "c7e3c152f2fd2e6b86c05b533584b32f1b438ae835d92a94cbcbd047140d086c"
MACHINE_SHA256 = "841c6de38e4fd69cb505c01f8f6edb930d288860faecd45a00af45589b831345"
Q = "For the machine only essay, let’s use the following question: “Can AI actually make learning and keeping up with complicated, boring subjects fun? If so, how?”"


def _article_markdown(page: str, title: str, dek: str) -> str:
    """Rebuild the frozen markdown from the published article, excluding chrome."""
    h1 = html.unescape(re.search(r"<h1>(.*?)</h1>", page, re.S).group(1))
    assert h1 == title, h1
    em = html.unescape(re.search(r'<p class="dek"><em>(.*?)</em></p>', page, re.S).group(1))
    assert em == dek, em
    body = page.split('<nav class="cnav top"', 1)[1].split("</nav>", 1)[1]
    if '<p class="essay-sources">' in body:
        body = body.split('<p class="essay-sources">', 1)[0]
    else:
        body = body.split('<nav class="cnav"', 1)[0]
    paras = []
    for raw in re.findall(r"<p>(.*?)</p>", body, re.S):
        text = html.unescape(re.sub(r"<[^>]+>", "", raw)).strip()
        if text:
            paras.append(text)
    if title == "The Tutor Who Never Sighs":
        head = f"# {title}\n*{dek}*\n\n"
    else:
        head = f"# {title}\n\n*{dek}*\n\n"
    return head + "\n\n".join(paras) + "\n"


class Issue39(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        build.build()

    def test_question_verbatim_before_body(self):
        self.assertEqual(build.MACHINE_QUESTIONS[39][0], Q)
        page = MACHINE.read_text(encoding="utf-8")
        aside = re.search(r'<aside class="mq".*?</aside>', page, re.S).group(0)
        self.assertIn(f'<p class="mq-question">{html.escape(Q)}</p>', aside)
        self.assertIn("The question given to the AI:", aside)
        self.assertLess(
            page.index("</aside>"),
            page.index("<p>Somewhere there is a person who reads accounting standards"),
        )

    def test_author_page_has_no_corrective_note(self):
        page = AUTHOR.read_text(encoding="utf-8")
        self.assertNotIn("ednote", page)
        self.assertNotIn("Editor&rsquo;s note", page)
        self.assertNotIn("correction note", page.lower())
        self.assertNotIn('<aside class="mq"', page)
        nav = re.search(r'<nav class="cnav top".*?</nav>', page, re.S).group(0)
        self.assertIn("signal-noise-audit-snapshot/issues/issue-039/", nav)
        self.assertIn("Welcome to the age of the dilettante", page)
        self.assertLess(page.index('<p class="dek">'), page.index("<p>I have never watched a Los Angeles sports team"))

    def test_machine_page_has_no_corrective_note(self):
        page = MACHINE.read_text(encoding="utf-8")
        self.assertNotIn("ednote", page)
        self.assertNotIn("Editor&rsquo;s note", page)
        nav = re.search(r'<nav class="cnav top".*?</nav>', page, re.S).group(0)
        self.assertIn("signal-noise-audit-snapshot/issues/issue-039/", nav)

    def test_source_text_published_version(self):
        page = SOURCE.read_text(encoding="utf-8")
        mix = re.search(r'<div class="src-mix">(.*?)</div>', page, re.S).group(1)
        text = html.unescape(re.sub(r"<[^>]+>", "", mix))
        self.assertEqual(hashlib.sha256(text.encode()).hexdigest(), SOURCE_SHA256)
        self.assertIn("src-legend", page)
        self.assertIn("written by the author, without AI", page)
        self.assertIn("There is no AI research text", page)

    def test_source_leaf_name(self):
        href = "https://www.signalandnoise.email/p/issue-039-source-material/"
        expected = (
            f'<p class="essay-sources"><span class="essay-sources-label">Sources</span>'
            f' <a href="{href}">Source material</a></p>'
        )
        for path in (AUTHOR, MACHINE):
            page = path.read_text(encoding="utf-8")
            navs = re.findall(r'<nav class="cnav[^"]*".*?</nav>', page, re.S)
            self.assertTrue(navs)
            for nav in navs:
                self.assertNotIn("Source material", nav)
                self.assertNotIn("Written without AI", nav)
            self.assertIn(expected, page)
            body_end = page.index(expected)
            foot = page.index('<nav class="cnav" aria-label="Issue 39 companions">')
            self.assertLess(body_end, foot)
        source = SOURCE.read_text(encoding="utf-8")
        source_navs = re.findall(r'<nav class="cnav[^"]*".*?</nav>', source, re.S)
        self.assertTrue(source_navs)
        for nav in source_navs:
            self.assertNotIn("Source material", nav)
            self.assertNotIn("Written without AI", nav)
        self.assertNotIn("essay-sources", source)

    def test_audio_companions(self):
        a = "https://open.spotify.com/episode/37FvQ8Ny2wnOAvlza3PJlT"
        m = "https://open.spotify.com/episode/0sh3lw5aSSXznofm7qMNz7"
        for p in (AUTHOR, MACHINE):
            page = p.read_text(encoding="utf-8")
            for nav in re.findall(r'<nav class="cnav[^"]*".*?</nav>', page, re.S):
                self.assertIn(f'<a href="{a}">Audio companion</a>', nav)
                self.assertIn(f'<a href="{m}">Audio companion</a>', nav)
            self.assertEqual(page.count("Audio companion"), 4)
            self.assertNotIn("open.spotify.com/embed", page)
        src = SOURCE.read_text(encoding="utf-8")
        self.assertNotIn("Audio companion", src)
        self.assertNotIn(a, src)
        self.assertNotIn(m, src)

    def test_published_essays_match_freeze_hashes(self):
        author_page = AUTHOR.read_text(encoding="utf-8")
        machine_page = MACHINE.read_text(encoding="utf-8")
        author_md = _article_markdown(
            author_page,
            "In Praise of the AI Dilettante",
            "Welcome to the age of the dilettante.",
        )
        machine_md = _article_markdown(
            machine_page,
            "The Tutor Who Never Sighs",
            "AI can make dry, difficult subjects enjoyable to learn and to keep up with, provided you let it make you work.",
        )
        self.assertEqual(hashlib.sha256(author_md.encode()).hexdigest(), AUTHOR_SHA256, author_md[-80:])
        self.assertEqual(hashlib.sha256(machine_md.encode()).hexdigest(), MACHINE_SHA256, machine_md[-80:])

    def test_public_hygiene(self):
        for p in (AUTHOR, MACHINE, SOURCE):
            text = p.read_text(encoding="utf-8")
            self.assertIsNone(re.search(r"\bJoel\b", text))
            self.assertIsNone(re.search(r"\bTess\b", text))
            self.assertNotIn("/workspace/", text)
            self.assertIsNone(re.search(r"\bt3\d+u\b", text))
            self.assertNotIn("gen-", text)
            self.assertNotIn("floor pass", text.lower())


if __name__ == "__main__":
    unittest.main()
