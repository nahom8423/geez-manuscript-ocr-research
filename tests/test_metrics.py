import unittest

from scripts.metrics import character_error_rate, edit_distance, word_error_rate


class MetricsTests(unittest.TestCase):
    def test_edit_distance_identity(self):
        self.assertEqual(edit_distance("ሰላም", "ሰላም"), 0)

    def test_character_error_rate_one_substitution(self):
        self.assertAlmostEqual(character_error_rate("ሰለም", "ሰላም"), 1 / 3)

    def test_word_error_rate_one_substitution(self):
        self.assertEqual(word_error_rate("one three", "one two"), 0.5)

    def test_empty_reference_is_undefined(self):
        self.assertIsNone(character_error_rate("text", ""))
        self.assertIsNone(word_error_rate("text", ""))


if __name__ == "__main__":
    unittest.main()
