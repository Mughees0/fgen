import unittest
from compiler import compile_source


class TestCompiler(unittest.TestCase):


    def test_repeated_component(self):

        source = '''
component Arrow:
    text "Down":
        size 24

page Home:
    use Arrow
    use Arrow
'''

        expected = '''
page Home:
    text "Down":
        size 24
    text "Down":
        size 24
'''

        self.assertEqual(
            compile_source(source),
            compile_source(expected)
        )

    def test_nested_component_expansion(self):

        source = '''
page Home:
    use Header

component Header:
    use Logo
    text "Welcome"

component Logo:
    heading "Fgen"
'''

        expected = '''
page Home:
    heading "Fgen"
    text "Welcome"
'''

        self.assertEqual(
            compile_source(source),
            compile_source(expected)
        )

    def test_unused_component(self):

        source = '''
component Hidden:
    text "Invisible"

page Home:
    heading "Visible"
'''

        html = compile_source(source)

        self.assertNotIn("Invisible", html)
        self.assertIn("Visible", html)

    def test_undefined_component_compilation(self):

        source = '''
page Home:
    use Missing
'''

        with self.assertRaisesRegex(
            SyntaxError, "Undefined component"
        ):
            compile_source(source)

    def test_circular_component_compilation(self):

        source = '''
component A:
    use B

component B:
    use A

page Home:
    use A
'''

        with self.assertRaisesRegex(
            SyntaxError, "Circular component dependency"
        ):
            compile_source(source)

    def test_duplicate_component_compilation(self):

        source = '''
component Arrow:
    text "Down"

component Arrow:
    text "Up"

page Home:
    use Arrow
'''

        with self.assertRaisesRegex(
            SyntaxError, "Duplicate component"
        ):
            compile_source(source)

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