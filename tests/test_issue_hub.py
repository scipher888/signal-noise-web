"""Homepage Question+Clash card, Unified Issue Hub (/issues/40/), and Issue 40 raw-notes phrasing."""

import html
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import build  # noqa: E402


class IssueHubTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        build.build()

    def test_homepage_latest_question_and_clash_card(self):
        home = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn('class="latest latest-clash"', home)
        self.assertIn("The Originating Question", home)
        self.assertIn(html.escape(build.MACHINE_QUESTIONS[43][0]), home)
        self.assertIn("There Is No AI-Proof Career. Take the License Anyway.", home)
        self.assertIn("Rent Your Skills, Own Your Ground", home)
        self.assertIn('href="issues/43/"', home)
        self.assertIn('href="issues/43/#raw-notes"', home)
        self.assertIn("issue-043/development/", home)

    def test_issue_40_hub_structure_and_content(self):
        hub = (ROOT / "issues/40/index.html").read_text(encoding="utf-8")
        self.assertIn(build.MACHINE_QUESTIONS[40][0], hub)
        self.assertIn('id="tab-author"', hub)
        self.assertIn('id="tab-machine"', hub)
        self.assertIn('id="tab-raw-notes"', hub)
        self.assertIn("AI Gave Us a Genie. We Needed a Fairy Godmother.", hub)
        self.assertIn("The Only Witness", hub)
        self.assertIn("AI gave us a genie. We wanted a fairly god mother.", hub)
        self.assertIn("Where They Collide", hub)
        self.assertIn("<em>knows your project</em>", hub)
        self.assertIn("<em>acts</em>", hub)
        self.assertIn("Editorial Divergence", hub)
        self.assertIn("Claude Fable 5.2", hub)
        self.assertIn("Gemini 4 Neon", hub)
        self.assertIn("issue-040/development/", hub)
        self.assertNotIn("brain dump", hub.lower())
        # Masthead Signal & Noise marked current on /issues/ paths
        self.assertIn('class="masthead" aria-current="page"', hub)
        # Privacy check
        self.assertFalse(re.search(r"\bJoel\b|\bTess\b", hub))

    def test_issue_40_retired_brain_dump_phrasing(self):
        for rel in (
            "p/issue-040-source-material/index.html",
            "p/ai-gave-us-a-genie-we-needed-a-fairy-godmother/index.html",
            "p/the-only-witness/index.html",
            "issues/40/index.html",
        ):
            blob = (ROOT / rel).read_text(encoding="utf-8")
            self.assertNotIn("brain dump", blob.lower(), rel)
        src = (ROOT / "p/issue-040-source-material/index.html").read_text(encoding="utf-8")
        self.assertIn("raw notes", src.lower())


if __name__ == "__main__":
    unittest.main()
