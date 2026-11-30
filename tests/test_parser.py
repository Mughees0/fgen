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

    def test_component_definition(self):

        source = '''
component Arrow:
    text "↓"
'''

        ast = Parser(tokenize(source)).parse()

        self.assertEqual(ast[0]["type"], "component")
        self.assertEqual(ast[0]["value"], "Arrow")
        self.assertEqual(
            ast[0]["children"][0]["type"], "text"
        )

    def test_component_usage(self):

        source = '''
page Home:
    use Arrow
'''

        ast = Parser(tokenize(source)).parse()

        usage = ast[0]["children"][0]

        self.assertEqual(usage["type"], "use")
        self.assertEqual(usage["value"], "Arrow")

    def test_forward_reference(self):

        source = '''
page Home:
    use Arrow

component Arrow:
    text "↓"
'''

        ast = Parser(tokenize(source)).parse()

        self.assertEqual(ast[0]["type"], "page")
        self.assertEqual(ast[1]["type"], "component")

    def test_component_using_component(self):

        source = '''
component Header:
    use Logo
    text "Welcome"
'''

        ast = Parser(tokenize(source)).parse()

        self.assertEqual(
            ast[0]["children"][0]["type"], "use"
        )

    def test_nested_component(self):

        source = '''
page Home:
    component Arrow:
        text "↓"
'''

        with self.assertRaises(SyntaxError):
            Parser(tokenize(source)).parse()

    def test_invalid_component_property(self):

        source = '''
component Arrow:
    color blue
    text "↓"
'''

        with self.assertRaises(SyntaxError):
            Parser(tokenize(source)).parse()

    def test_invalid_usage_block(self):

        source = '''
use Arrow:
    size 24
'''

        with self.assertRaises(SyntaxError):
            Parser(tokenize(source)).parse()



    def test_component_without_body(self):

        source = "component Arrow:"

        with self.assertRaises(SyntaxError):
            Parser(tokenize(source)).parse()