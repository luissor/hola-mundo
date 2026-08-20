import unittest

from src.main import count_words_and_characters


class CountWordsAndCharactersTests(unittest.TestCase):
    def test_counts_words_and_characters(self) -> None:
        self.assertEqual(count_words_and_characters("Hola mundo"), (2, 10))

    def test_ignores_whitespace_when_counting_words(self) -> None:
        self.assertEqual(count_words_and_characters("  Hola   mundo  "), (2, 16))

    def test_empty_text_returns_zero_counts(self) -> None:
        self.assertEqual(count_words_and_characters(""), (0, 0))

    def test_punctuation_is_counted_as_part_of_text(self) -> None:
        self.assertEqual(count_words_and_characters("Hola, mundo!"), (2, 12))


if __name__ == "__main__":
    unittest.main()
