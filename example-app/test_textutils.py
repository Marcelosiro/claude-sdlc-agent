import unittest

from textutils import slugify


class TestSlugify(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(slugify("Hello World"), "hello-world")

    def test_strips_punctuation(self):
        self.assertEqual(slugify("  Café & Bar!!  "), "caf-bar")

    def test_collapses_separators(self):
        self.assertEqual(slugify("a---b   c"), "a-b-c")

    def test_max_length_cuts_on_word_boundary(self):
        self.assertEqual(slugify("hello wonderful world", max_length=13), "hello")

    def test_max_length_no_trailing_hyphen(self):
        result = slugify("hello wonderful world", max_length=13)
        self.assertFalse(result.endswith("-"))

    def test_max_length_unset_unchanged(self):
        self.assertEqual(slugify("hello wonderful world"), "hello-wonderful-world")


if __name__ == "__main__":
    unittest.main()
