import unittest
from lexer import tokenize
from parser import Parser


class TestParser(unittest.TestCase):

    def test_heading(self):

        ast = Parser(
            tokenize('heading "Hello"')
        ).parse()

        self.assertEqual(ast[0]["type"], "heading")
        self.assertEqual(ast[0]["value"], "Hello")

    def test_nested_elements(self):

        source = """
column:
    heading "Hello"
    text "Welcome"
"""

        ast = Parser(tokenize(source)).parse()

        column = ast[0]

        self.assertEqual(column["type"], "column")
        self.assertEqual(len(column["children"]), 2)

        self.assertEqual(
            column["children"][0]["type"],
            "heading"
        )

    def test_properties(self):

        source = """
heading "Hello":
    size 32
    color blue
"""

        ast = Parser(tokenize(source)).parse()

        self.assertEqual(
            ast[0]["properties"],
            {"size": 32, "color": "blue"}
        )

    def test_invalid_property_type(self):

        source = """
heading "Hello":
    size blue
"""

        with self.assertRaises(SyntaxError):
            Parser(tokenize(source)).parse()

    def test_invalid_alignment(self):

        source = """
column:
    align banana
"""

        with self.assertRaises(SyntaxError):
            Parser(tokenize(source)).parse()

    def test_duplicate_property(self):

        source = """
heading "Hello":
    size 32
    size 40
"""

        with self.assertRaises(SyntaxError):
            Parser(tokenize(source)).parse()

    def test_invalid_child(self):

        source = """
heading "Hello":
    text "Invalid child"
"""

        with self.assertRaises(SyntaxError):
            Parser(tokenize(source)).parse()