def collect_components(ast):

    components = {}
    render_nodes = []

    for node in ast:

        if node["type"] == "component":

            name = node["value"]

            if name in components:
                raise SyntaxError(
                    f"Duplicate component: {name}"
                )

            components[name] = node

        else:
            render_nodes.append(node)

    return components, render_nodes