import unittest

from textutils import slugify


class TestSlugify(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(slugify("Hello World"), "hello-world")

    def test_strips_punctuation(self):
        self.assertEqual(slugify("  Café & Bar!!  "), "caf-bar")

    def test_collapses_separators(self):
        self.assertEqual(slugify("a---b   c"), "a-b-c")


if __name__ == "__main__":
    unittest.main()
