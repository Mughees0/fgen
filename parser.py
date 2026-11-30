from lexer import syntax_error


CONTAINERS = {"page", "column", "row"}

CONTENT = {"heading", "text", "button"}

PROPERTIES = {
    "size": "NUMBER",
    "width": "NUMBER",
    "height": "NUMBER",
    "padding": "NUMBER",
    "spacing": "NUMBER",
    "rounded": "NUMBER",
    "color": "IDENTIFIER",
    "background": "IDENTIFIER",
    "align": "IDENTIFIER",
    "justify": "IDENTIFIER"
}


def _error(message, token):
    return syntax_error(message, token.line, token.column)


class Parser:

    def __init__(self, tokens):
        self.tokens = tokens
        self.position = 0
        

    def current(self):
        return self.tokens[self.position]
    

    def advance(self):
        token = self.current()
        self.position += 1
        return token
    

    def expect(self, token_type):

        token = self.current()

        if token.kind != token_type:
            found = f"{token.kind} {token.value!r}" if token.value is not None else token.kind
            raise _error(f"Expected {token_type}, got {found}", token)

        return self.advance()


    def parse(self):

        document = []

        while self.current().kind != "EOF":

            element = self.parse_element(root=True)
            document.append(element)

        return document
    

    def parse_element(self, root=False):

        element = self.expect("KEYWORD")
        keyword = element.value

        if keyword not in CONTAINERS | CONTENT:
            raise _error(f"Invalid element: {keyword}", element)

        node = {
            "type": keyword,
            "value": None,
            "properties": {},
            "children": []
        }

        # Read page name
        if keyword == "page":

            if not root:
                raise _error("Page cannot be nested", element)

            node["value"] = self.expect("IDENTIFIER").value

        # Read content
        elif keyword in CONTENT:
            node["value"] = self.expect("STRING").value

        # Check for a nested block
        if self.current().kind == "COLON":

            self.advance()
            self.expect("NEWLINE")
            self.expect("INDENT")

            self.parse_block(node)

            self.expect("DEDENT")

        else:

            if keyword in CONTAINERS:
                raise _error(f"{keyword} requires a block", self.current())

            self.expect("NEWLINE")

        return node
    

    def parse_block(self, node):

        while self.current().kind != "DEDENT":

            token = self.current()

            if token.kind == "EOF":
                raise _error("Unclosed block", token)

            # Handle properties
            if token.kind == "KEYWORD" and token.value in PROPERTIES:

                self.parse_property(node)

            # Handle child elements
            else:

                if node["type"] in CONTENT:
                    raise _error("Content elements cannot contain children", token)

                child = self.parse_element()
                node["children"].append(child)


    def parse_property(self, node):

        property_token = self.expect("KEYWORD")
        name = property_token.value
        expected_type = PROPERTIES[name]
        value_token = self.expect(expected_type)
        value = value_token.value

        if name in node["properties"]:
            raise _error(f"Duplicate property: {name}", property_token)

        if name in {"align", "justify", "spacing"}:
            if node["type"] not in CONTAINERS:
                raise _error(f"{name} requires a layout container", property_token)

        if name == "align":
            if value not in {"start", "center", "end", "stretch"}:
                raise _error(f"Invalid alignment: {value}", value_token)

        if name == "justify":
            if value not in {"start", "center", "end", "between"}:
                raise _error(f"Invalid justification: {value}", value_token)

        node["properties"][name] = value

        self.expect("NEWLINE")
