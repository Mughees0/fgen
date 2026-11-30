import unittest

from resolver import resolve_components
from lexer import tokenize
from parser import Parser
from resolver import (
    collect_components,
    validate_components,
    build_dependency_graph
)


class TestResolver(unittest.TestCase):

    def test_independent_component_instances(self):

        source = '''
component Arrow:
    text "Down":
        color blue

page Home:
    use Arrow
    use Arrow
'''

        ast = Parser(tokenize(source)).parse()

        resolved = resolve_components(ast)

        first = resolved[0]["children"][0]
        second = resolved[0]["children"][1]

        first["properties"]["color"] = "red"

        self.assertEqual(
            first["properties"]["color"], "red"
        )

        self.assertEqual(
            second["properties"]["color"], "blue"
        )

        self.assertIsNot(first, second)

        self.assertIsNot(
            first["properties"],
            second["properties"]
        )

    def validate_source(self, source):

        ast = Parser(tokenize(source)).parse()

        components, render_nodes = collect_components(ast)

        validate_components(components, render_nodes)

    def test_valid_dependency(self):

        source = '''
component Header:
    use Logo

component Logo:
    heading "Fgen"

page Home:
    use Header
'''

        self.validate_source(source)

    def test_undefined_component(self):

        source = '''
page Home:
    use Missing
'''

        with self.assertRaisesRegex(
            SyntaxError, "Undefined component: Missing"
        ):
            self.validate_source(source)

    def test_undefined_nested_reference(self):

        source = '''
component Header:
    column:
        use Missing
'''

        with self.assertRaisesRegex(
            SyntaxError, "Undefined component: Missing"
        ):
            self.validate_source(source)

    def test_self_reference(self):

        source = '''
component A:
    use A
'''

        with self.assertRaisesRegex(
            SyntaxError, "A -> A"
        ):
            self.validate_source(source)

    def test_circular_dependency(self):

        source = '''
component A:
    use B

component B:
    use C

component C:
    use A
'''

        with self.assertRaisesRegex(
            SyntaxError, "A -> B -> C -> A"
        ):
            self.validate_source(source)

    def test_shared_dependency(self):

        source = '''
component A:
    use B
    use C

component B:
    use D

component C:
    use D

component D:
    text "Shared component"

page Home:
    use A
'''

        self.validate_source(source)

    def test_case_sensitive_reference(self):

        source = '''
component Arrow:
    text "Down"

page Home:
    use arrow
'''

        with self.assertRaisesRegex(
            SyntaxError, "Undefined component: arrow"
        ):
            self.validate_source(source)

    def test_dependency_graph(self):

        source = '''
component A:
    use B
    use B

component B:
    text "Hello"
'''

        ast = Parser(tokenize(source)).parse()

        components, _ = collect_components(ast)

        graph = build_dependency_graph(components)

        self.assertEqual(
            graph,
            {"A": ["B"], "B": []}
        )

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