import unittest
from lexer import tokenize


class TestLexer(unittest.TestCase):

    def test_component_parameters(self):

        tokens = tokenize("component Stage(name, shade):")

        expected = [
            ("KEYWORD", "component"),
            ("IDENTIFIER", "Stage"),
            ("LPAREN", "("),
            ("IDENTIFIER", "name"),
            ("COMMA", ","),
            ("IDENTIFIER", "shade"),
            ("RPAREN", ")"),
            ("COLON", ":"),
            ("NEWLINE", "\n"),
            ("EOF", None)
        ]

        self.assertEqual(tokens, expected)

    def test_component_arguments(self):

        tokens = tokenize('use Stage("Lexer", navy, 20)')

        expected = [
            ("KEYWORD", "use"),
            ("IDENTIFIER", "Stage"),
            ("LPAREN", "("),
            ("STRING", "Lexer"),
            ("COMMA", ","),
            ("IDENTIFIER", "navy"),
            ("COMMA", ","),
            ("NUMBER", 20),
            ("RPAREN", ")"),
            ("NEWLINE", "\n"),
            ("EOF", None)
        ]

        self.assertEqual(tokens, expected)

    def test_empty_argument_list(self):

        tokens = tokenize("use Arrow()")

        expected = [
            ("KEYWORD", "use"),
            ("IDENTIFIER", "Arrow"),
            ("LPAREN", "("),
            ("RPAREN", ")"),
            ("NEWLINE", "\n"),
            ("EOF", None)
        ]

        self.assertEqual(tokens, expected)

    def test_punctuation_inside_string(self):

        tokens = tokenize('text "Hello, World (Fgen)"')

        self.assertIn(
            ("STRING", "Hello, World (Fgen)"),
            tokens
        )

    def test_inline_comments_preserve_instruction_boundaries(self):
        uncommented = 'column:\n    text "Hello"\n    size 20'
        commented = 'column: // Start column\n    text "Hello" // Body\n    size 20 // EOF'
        self.assertEqual(tokenize(commented), tokenize(uncommented))

    def test_standalone_comments_do_not_change_indentation(self):
        uncommented = 'column:\n    text "First"\n    text "Second"\nheading "After"'
        commented = (
            '// Leading comment\n'
            'column:\n'
            '  // No block yet\n'
            '    text "First"\n'
            '// No dedent yet\n'
            '        // No nested block\n'
            '    text "Second"\n'
            'heading "After"\n'
            '// At EOF'
        )
        self.assertEqual(tokenize(commented), tokenize(uncommented))
        self.assertEqual(tokenize('// Only comment'), [("EOF", None)])

    def test_comment_delimiter_inside_string_remains_literal(self):
        literal = 'text "chapter//section"'
        tokens = tokenize(literal + ' // Outside the string')
        self.assertIn(("STRING", "chapter//section"), tokens)
        self.assertEqual(tokens, tokenize(literal))

    def test_lone_slash_is_still_invalid(self):
        with self.assertRaisesRegex(SyntaxError, "Unexpected character: /"):
            tokenize('heading "Keep the error" /')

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
