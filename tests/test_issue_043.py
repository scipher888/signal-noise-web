"""Issue 43: byte-identical frozen essays, verbatim machine question before body,
no corrective note above either essay, source page hash, cross-picks below body,
unified Issue Hub (/issues/43/), and privacy/secret scan."""

import hashlib
import html
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import build  # noqa: E402

AUTHOR = ROOT / "p/there-is-no-ai-proof-career-take-the-license-anyway/index.html"
MACHINE = ROOT / "p/rent-your-skills-own-your-ground/index.html"
SOURCE = ROOT / "p/issue-043-source-material/index.html"
HUB = ROOT / "issues/43/index.html"

AUTHOR_SHA256 = "9a51b03977fb4318170e94f4ae7ac8061cc7d08bbd77ae9e7bbd6dc020f03557"
MACHINE_SHA256 = "8b780ea438652142255e017757f8fdca62f5897aff8beb48c52ac3bed9ea086b"
SOURCE_SHA256 = "3fdb87bda988c08f3feeb1427dd1cb4b0261b7a389335453303f212a6d2c5750"
Q = "At the dawn of the AI and robotics era, how should young people plan their careers and lives when almost no skill moat is permanent and even protected professions need fewer people?"


def _article_markdown(page: str, title: str, dek: str, h_prefix: str = "#", trailing_nl: bool = True) -> str:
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
    return f"{h_prefix} {title}\n\n*{dek}*\n\n" + "\n\n".join(paras) + end


class Issue43(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        build.build()

    def test_author_freeze_hash(self):
        page = AUTHOR.read_text(encoding="utf-8")
        md = _article_markdown(
            page,
            "There Is No AI-Proof Career. Take the License Anyway.",
            "Young people should use regulated work to buy ownership while the window is open, and start now on the parts of a life that no employer can lay off.",
            h_prefix="##",
            trailing_nl=True,
        )
        self.assertEqual(hashlib.sha256(md.encode("utf-8")).hexdigest(), AUTHOR_SHA256)

    def test_machine_freeze_hash(self):
        page = MACHINE.read_text(encoding="utf-8")
        md = _article_markdown(
            page,
            "Rent Your Skills, Own Your Ground",
            "When expertise expires quickly and licenses protect fewer seats, the durable career turns each temporary skill into trust, ownership, and the freedom to move.",
            h_prefix="#",
            trailing_nl=True,
        )
        self.assertEqual(hashlib.sha256(md.encode("utf-8")).hexdigest(), MACHINE_SHA256)

    def test_source_material_hash(self):
        page = SOURCE.read_text(encoding="utf-8")
        mix = re.search(r'<div class="src-mix"[^>]*>(.*?)</div>', page, re.S).group(1)
        tokens = re.findall(r'<(h3|h4|p)( data-gap="1")?>(.*?)</\1>|(<hr>)', mix, re.S)
        blocks = []
        for tag, gap, inner, hr in tokens:
            if hr:
                blocks.append("---")
            else:
                txt = re.sub(r"<br>\n?", "\n", inner)
                txt = re.sub(r"<strong>(.*?)</strong>", r"**\1**", txt, flags=re.S)
                txt = re.sub(r"<em>(.*?)</em>", r"*\1*", txt, flags=re.S)
                txt = html.unescape(txt)
                prefix = "\n" if gap else ""
                if tag == "h3":
                    blocks.append(f"{prefix}### {txt}")
                elif tag == "h4":
                    blocks.append(f"{prefix}#### {txt}")
                else:
                    blocks.append(f"{prefix}{txt}")
        reconstructed = "\n\n".join(blocks) + "\n"
        self.assertEqual(hashlib.sha256(reconstructed.encode("utf-8")).hexdigest(), SOURCE_SHA256)
        self.assertIn("Verbatim human thesis statement", page)
        self.assertIn("AI summary", page)
        for path in (SOURCE, HUB):
            blob = path.read_text(encoding="utf-8")
            self.assertNotIn("### ", blob, str(path))
            self.assertNotIn("#### ", blob, str(path))
            self.assertNotIn("**", blob, str(path))
            self.assertNotIn("<li>1. ", blob, str(path))

    def test_machine_question_before_body(self):
        self.assertEqual(build.MACHINE_QUESTIONS[43][0], Q)
        page = MACHINE.read_text(encoding="utf-8")
        aside = re.search(r'<aside class="mq".*?</aside>', page, re.S).group(0)
        self.assertIn(f'<p class="mq-question">{html.escape(Q)}</p>', aside)
        self.assertLess(page.index("</aside>"), page.index("<p>For most of the last century, a career worked like a well."))

    def test_no_corrective_note_above_essays(self):
        for path in (AUTHOR, MACHINE):
            page = path.read_text(encoding="utf-8")
            self.assertNotIn("ednote", page)
            self.assertNotIn("Editor&rsquo;s note", page)
            self.assertNotIn("correction note", page.lower())

    def test_cross_picks_below_body(self):
        author = AUTHOR.read_text(encoding="utf-8")
        self.assertIn("GPT-6.3 Astra", author)
        self.assertIn("issue-043/development/#author-astra", author)
        self.assertLess(author.index("does not depend on outrunning the machine."), author.index("Cross-pick"))

        machine = MACHINE.read_text(encoding="utf-8")
        self.assertIn("Gemini 4 Neon", machine)
        self.assertIn("issue-043/development/#machine-neon", machine)
        self.assertLess(machine.index("with the means to start digging again."), machine.index("Cross-pick"))

    def test_hub_and_raw_notes_phrasing(self):
        hub = HUB.read_text(encoding="utf-8")
        self.assertIn(html.escape(build.MACHINE_QUESTIONS[43][0]), hub)
        self.assertIn("There Is No AI-Proof Career. Take the License Anyway.", html.unescape(hub))
        self.assertIn("Rent Your Skills, Own Your Ground", hub)
        self.assertIn("Where They Collide", hub)
        self.assertIn("issue-043/development/", hub)
        for path in (AUTHOR, MACHINE, SOURCE, HUB):
            blob = path.read_text(encoding="utf-8")
            self.assertNotIn("brain dump", blob.lower(), str(path))

    def test_audio_companions(self):
        a = "https://open.spotify.com/episode/28D9bUeHPJGJnFBviyq0fk"
        m = "https://open.spotify.com/episode/7qBzJ8lNAvCDNNYrkp8RPJ"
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
