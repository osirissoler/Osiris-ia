import unittest

from core.intelligence import OsirisAI


class TestOsirisAI(unittest.TestCase):

    def setUp(self):
        self.ai = OsirisAI()

    def test_lowercase(self):
        self.assertEqual(self.ai.normalize_message("HOLA"), "hola")

    def test_accents(self):
        self.assertEqual(self.ai.normalize_message("DÍAS"), "dias")

    def test_preserve_enye(self):
        self.assertEqual(self.ai.normalize_message("MAÑANA"), "mañana")

    def test_unicode(self):
        self.assertEqual(self.ai.normalize_message("ＨＯＬＡ"), "hola")

    def test_punctuation(self):
        self.assertEqual(self.ai.normalize_message("¡Hola!"), "hola")

    def test_whitespace(self):
        self.assertEqual(
            self.ai.normalize_message("  Buenos   días  "),
            "buenos dias"
        )

    def test_invisible_characters(self):
        self.assertEqual(self.ai.normalize_message("ho\u200bla"), "hola")

    def test_underscores(self):
        self.assertEqual(
            self.ai.normalize_message("buenos_dias"),
            "buenos dias"
        )

    def test_emojis(self):
        self.assertEqual(self.ai.normalize_message("Hola 😊"), "hola")

    def test_empty_message(self):
        self.assertEqual(
            self.ai.respond("  ¿?!  "),
            "Por favor, escribe un mensaje."
        )

    def test_preserve_original_message(self):
        message = "¡HÓLA!"
        self.ai.normalize_message(message)

        self.assertEqual(message, "¡HÓLA!")