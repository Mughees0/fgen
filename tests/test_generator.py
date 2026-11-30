import unittest
from generator import generate_element, generate_styles


class TestGenerator(unittest.TestCase):

    def test_heading(self):

        node = {
            "type": "heading",
            "value": "Hello",
            "properties": {},
            "children": []
        }

        self.assertEqual(
            generate_element(node),
            "<h1>Hello</h1>"
        )

    def test_font_size(self):

        node = {
            "type": "heading",
            "value": "Hello",
            "properties": {"size": 32},
            "children": []
        }

        self.assertIn(
            "font-size: 32px;",
            generate_styles(node)
        )

    def test_column_layout(self):

        node = {
            "type": "column",
            "value": None,
            "properties": {},
            "children": []
        }

        styles = generate_styles(node)

        self.assertIn("display: flex;", styles)
        self.assertIn("flex-direction: column;", styles)

    def test_html_escaping(self):

        node = {
            "type": "text",
            "value": "<script>",
            "properties": {},
            "children": []
        }

        self.assertEqual(
            generate_element(node),
            "<p>&lt;script&gt;</p>"
        )

    def test_independent_styles(self):

        first = {
            "type": "column",
            "properties": {"spacing": 20}
        }

        second = {
            "type": "column",
            "properties": {}
        }

        generate_styles(first)

        self.assertNotIn(
            "gap:",
            generate_styles(second)
        )