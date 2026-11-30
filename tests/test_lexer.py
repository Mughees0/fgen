import unittest
from lexer import Token, tokenize


class TestLexer(unittest.TestCase):

    def test_heading(self):

        source = 'heading "Hello"'

        expected = [
            Token("KEYWORD", "heading", 1, 1),
            Token("STRING", "Hello", 1, 9),
            Token("NEWLINE", "\n", 1, 16),
            Token("EOF", None, 1, 16)
        ]

        self.assertEqual(tokenize(source), expected)

    def test_number(self):

        tokens = tokenize("size 32")

        self.assertIn(Token("NUMBER", 32, 1, 6), tokens)

    def test_indentation(self):

        source = 'column:\n    heading "Hello"'

        tokens = tokenize(source)

        self.assertIn(Token("INDENT", 4, 2, 5), tokens)
        self.assertIn(Token("DEDENT", 0, 2, 20), tokens)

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
