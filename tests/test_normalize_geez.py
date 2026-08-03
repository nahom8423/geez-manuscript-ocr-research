import unittest

from scripts.normalize_geez import normalize_geez


class NormalizeGeezTests(unittest.TestCase):
    def test_removes_invisible_formatting_characters(self):
        self.assertEqual(normalize_geez("ሰ\u200bላም"), "ሰላም")

    def test_normalizes_spacing_around_ethiopic_wordspace(self):
        self.assertEqual(normalize_geez("ሰላም  ፡   ለኪ"), "ሰላም፡ ለኪ")

    def test_preserves_nonempty_lines_by_default(self):
        self.assertEqual(normalize_geez("  ሀ  \n\n  ለ  "), "ሀ\nለ")

    def test_can_flatten_line_breaks(self):
        self.assertEqual(normalize_geez("ሀ\nለ", preserve_line_breaks=False), "ሀ ለ")


if __name__ == "__main__":
    unittest.main()
