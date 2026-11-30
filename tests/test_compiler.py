import unittest
from compiler import compile_source


class TestCompiler(unittest.TestCase):

    def test_complete_page(self):

        source = """
page Home:
    background white

    column:
        spacing 20

        heading "Hello":
            size 32
            color navy

        button "Continue"
"""

        html = compile_source(source)

        self.assertIn("<!DOCTYPE html>", html)
        self.assertIn("<title>Home</title>", html)
        self.assertIn("background-color: white;", html)
        self.assertIn("font-size: 32px;", html)
        self.assertIn("color: navy;", html)
        self.assertIn("gap: 20px;", html)
        self.assertIn("<button>Continue</button>", html)

    def test_invalid_program(self):

        source = 'heading 123'

        with self.assertRaises(SyntaxError):
            compile_source(source)

    def test_reports_error_locations(self):
        cases = [
            ('column:\n\n    heading @', 'Unexpected character', 3, 13),
            ('column:\n    heading "Hello', 'Unclosed string', 2, 13),
            ('column:\n  heading "Hello"', 'Expected four spaces', 2, 3),
            ('column:\n\theading "Hello"', 'Use spaces instead of tabs', 2, 1),
            ('column:\n    heading 123', 'Expected STRING', 2, 13),
            ('column:\n    align banana', 'Invalid alignment', 2, 11),
            ('column:', 'Expected INDENT', 1, 8),
        ]
        for source, message, line, column in cases:
            with self.subTest(source=source):
                with self.assertRaisesRegex(
                    SyntaxError, f"{message}.*line {line}, column {column}"
                ):
                    compile_source(source)

    def test_empty_program(self):

        html = compile_source("")

        self.assertIn("<body>", html)
        self.assertIn("</body>", html)
