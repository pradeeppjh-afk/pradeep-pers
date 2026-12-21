import unittest

from pradeep_pers.app import create_app


class AcademicCenterPageTests(unittest.TestCase):
    def setUp(self) -> None:
        self.client = create_app().test_client()

    def test_homepage_renders_academic_programs_without_contact_details(self) -> None:
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"BAPUN&#39;S CENTER FOR ACADEMIC EXCELLENCE | Academic Excellence", response.data)
        self.assertIn(b"Helping students achieve academic success", response.data)
        self.assertIn(b"Mathematics &amp; Science", response.data)
        self.assertIn(b"passengers keep moving forward when a car stops suddenly", response.data)
        self.assertIn(b"a seat belt provides the force", response.data)
        self.assertIn(b"History &amp; Social Studies", response.data)
        self.assertIn(b"Computer Science", response.data)
        self.assertIn(b"English &amp; Communication", response.data)
        self.assertIn(b"General Knowledge &amp; Current Affairs", response.data)
        self.assertIn(b"quizzes, informative news", response.data)
        self.assertIn(b"Spiritual Growth &amp; Wellbeing", response.data)
        self.assertIn(b"manage stress", response.data)
        self.assertIn(b"MS Word", response.data)
        self.assertIn(b"Public speaking", response.data)
        self.assertIn(b"Artificial Intelligence", response.data)
        self.assertIn(b"Contact details will be added soon.", response.data)
        self.assertNotIn(b"mailto:", response.data)
        self.assertNotIn(b"tel:", response.data)

    def test_stylesheet_is_served(self) -> None:
        with self.client.get("/static/styles.css") as response:
            self.assertEqual(response.status_code, 200)
            self.assertIn(b"prefers-reduced-motion", response.data)


if __name__ == "__main__":
    unittest.main()
