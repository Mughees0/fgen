from html import escape

ELEMENTS = {
    "page": "main",
    "column": "div",
    "row": "div",
    "heading": "h1",
    "text": "p",
    "button": "button"
}

DEFAULT_STYLES = {
    "page": {
        "display": "flex",
        "flex-direction": "column",
        "min-height": "100vh"
    },

    "column": {
        "display": "flex",
        "flex-direction": "column"
    },

    "row": {
        "display": "flex",
        "flex-direction": "row"
    }
}

STYLE_PROPERTIES = {
    "size": "font-size",
    "width": "width",
    "height": "height",
    "padding": "padding",
    "spacing": "gap",
    "rounded": "border-radius",
    "color": "color",
    "background": "background-color",
    "align": "align-items",
    "justify": "justify-content"
}

PIXEL_PROPERTIES = {
    "size",
    "width",
    "height",
    "padding",
    "spacing",
    "rounded"
}

STYLE_VALUES = {
    "start": "flex-start",
    "end": "flex-end",
    "center": "center",
    "stretch": "stretch",
    "between": "space-between"
}


def generate_styles(node):

    styles = DEFAULT_STYLES.get(
        node["type"], {}
    ).copy()

    for name, value in node["properties"].items():

        css_property = STYLE_PROPERTIES[name]

        if name in PIXEL_PROPERTIES:
            css_value = f"{value}px"

        elif name in {"align", "justify"}:
            css_value = STYLE_VALUES[value]

        else:
            css_value = str(value)

        styles[css_property] = css_value

    if not styles:
        return ""

    return "; ".join(
        f"{name}: {value}"
        for name, value in styles.items()
    ) + ";"


def generate_element(node, depth=0):

    tag = ELEMENTS[node["type"]]
    indent = "    " * depth

    styles = generate_styles(node)

    attributes = ""

    if styles:
        attributes = f' style="{escape(styles, quote=True)}"'

    content = ""

    if node["type"] in {"heading", "text", "button"}:
        content = escape(node["value"])

    if node["children"]:

        children = []

        for child in node["children"]:
            children.append(
                generate_element(child, depth + 1)
            )

        children_html = "\n".join(children)

        return (
            f"{indent}<{tag}{attributes}>\n"
            f"{children_html}\n"
            f"{indent}</{tag}>"
        )

    return (
        f"{indent}<{tag}{attributes}>"
        f"{content}</{tag}>"
    )

def generate_html(ast):

    elements = []

    title = "Untitled"

    for node in ast:

        if node["type"] == "page":
            title = node["value"]
            break

    for node in ast:
        elements.append(generate_element(node, 2))

    body = "\n".join(elements)

    return f"""<!DOCTYPE html>
<html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>{escape(title)}</title>
        <style>
            * {{
                box-sizing: border-box;
            }}

            body {{
                margin: 0;
                font-family: system-ui, sans-serif;
            }}

            h1, p {{
                margin: 0;
            }}

            button {{
                font: inherit;
            }}
        </style>
    </head>
    <body>
{body}
    </body>
</html>
"""