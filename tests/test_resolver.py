import unittest

from lexer import tokenize
from parser import Parser
from resolver import collect_components


class TestResolver(unittest.TestCase):

    def test_collect_component(self):

        source = '''
component Arrow:
    text "↓"
'''

        ast = Parser(tokenize(source)).parse()

        components, render_nodes = collect_components(ast)

        self.assertIn("Arrow", components)
        self.assertEqual(render_nodes, [])

    def test_separate_renderable_nodes(self):

        source = '''
component Arrow:
    text "↓"

page Home:
    use Arrow
'''

        ast = Parser(tokenize(source)).parse()

        components, render_nodes = collect_components(ast)

        self.assertEqual(len(components), 1)
        self.assertEqual(len(render_nodes), 1)
        self.assertEqual(render_nodes[0]["type"], "page")

    def test_duplicate_component(self):

        source = '''
component Arrow:
    text "↓"

component Arrow:
    text "↑"
'''

        ast = Parser(tokenize(source)).parse()

        with self.assertRaises(SyntaxError):
            collect_components(ast)

    def test_case_sensitive_names(self):

        source = '''
component Arrow:
    text "↓"

component arrow:
    text "↑"
'''

        ast = Parser(tokenize(source)).parse()

        components, _ = collect_components(ast)

        self.assertEqual(len(components), 2)

    def test_forward_reference_collection(self):

        source = '''
page Home:
    use Arrow

component Arrow:
    text "↓"
'''

        ast = Parser(tokenize(source)).parse()

        components, render_nodes = collect_components(ast)

        self.assertIn("Arrow", components)
        self.assertEqual(render_nodes[0]["type"], "page")