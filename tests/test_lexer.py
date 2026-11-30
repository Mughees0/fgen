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

    def test_component_definition(self):

        source = 'component Arrow:\n    text "↓"'

        expected = [
            ("KEYWORD", "component"),
            ("IDENTIFIER", "Arrow"),
            ("COLON", ":"),
            ("NEWLINE", "\n"),
            ("INDENT", 4),
            ("KEYWORD", "text"),
            ("STRING", "↓"),
            ("NEWLINE", "\n"),
            ("DEDENT", 0),
            ("EOF", None)
        ]

        self.assertEqual(tokenize(source), expected)

    def test_component_usage(self):

        expected = [
            ("KEYWORD", "use"),
            ("IDENTIFIER", "Arrow"),
            ("NEWLINE", "\n"),
            ("EOF", None)
        ]

        self.assertEqual(tokenize("use Arrow"), expected)

    def test_component_name_case_sensitivity(self):

        tokens = tokenize("use Arrow\nuse arrow")

        self.assertIn(("IDENTIFIER", "Arrow"), tokens)
        self.assertIn(("IDENTIFIER", "arrow"), tokens)