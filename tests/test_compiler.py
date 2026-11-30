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

    def test_empty_program(self):

        html = compile_source("")

        self.assertIn("<body>", html)
        self.assertIn("</body>", html)