import unittest

from meetup_pyvo_pull import event_filename


class EventFilenameTests(unittest.TestCase):
    def test_python_version_in_topic(self):
        self.assertEqual(
            event_filename("2021-11-03", "Novinky v Pythonu 3.10"),
            "2021-11-03-Novinky-v-Pythonu-3-10.yaml",
        )

    def test_czech_topic_and_allowed_characters(self):
        self.assertEqual(
            event_filename("2017-10-04", "Ty nejlepší lightning-talky_2"),
            "2017-10-04-Ty-nejlepsi-lightning-talky_2.yaml",
        )

    def test_punctuation_and_path_separators(self):
        self.assertEqual(
            event_filename("2025-03-11", r"../Python: otázky / odpovědi\test?"),
            "2025-03-11-Python-otazky-odpovedi-test.yaml",
        )

    def test_topic_without_a_usable_name(self):
        self.assertEqual(event_filename("2025-03-11", "?!..."), "2025-03-11.yaml")
