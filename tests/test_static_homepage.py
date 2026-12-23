import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class StaticHomepageTests(unittest.TestCase):
    def test_homepage_links_to_the_ai_foundations_deck(self) -> None:
        homepage = (ROOT / "index.html").read_text(encoding="utf-8")
        deck = (ROOT / "ai-foundations.html").read_text(encoding="utf-8")

        self.assertIn('id="learning-decks"', homepage)
        self.assertIn('href="ai-foundations.html"', homepage)
        self.assertIn("Before the AI, build the foundations.", deck)


if __name__ == "__main__":
    unittest.main()
