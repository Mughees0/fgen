import unittest
from lexer import tokenize


class TestLexer(unittest.TestCase):

    def test_heading(self):

        source = 'heading "Hello"'

        expected = [
            ("KEYWORD", "heading"),
            ("STRING", "Hello"),
            ("NEWLINE", "\n"),
            ("EOF", None)
        ]

        self.assertEqual(tokenize(source), expected)

    def test_number(self):

        tokens = tokenize("size 32")

        self.assertIn(("NUMBER", 32), tokens)

    def test_indentation(self):

        source = 'column:\n    heading "Hello"'

        tokens = tokenize(source)

        self.assertIn(("INDENT", 4), tokens)
        self.assertIn(("DEDENT", 0), tokens)

    def test_invalid_indentation(self):

        source = 'column:\n  heading "Hello"'

        with self.assertRaises(SyntaxError):
            tokenize(source)

    def test_unclosed_string(self):

        with self.assertRaises(SyntaxError):
            tokenize('heading "Hello')

    def test_unexpected_character(self):

        with self.assertRaises(SyntaxError):
            tokenize("@")