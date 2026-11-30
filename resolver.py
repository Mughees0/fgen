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

def find_references(node):

    references = []

    if node["type"] == "use":
        references.append(node["value"])

    for child in node["children"]:
        references.extend(find_references(child))

    return references

def build_dependency_graph(components):

    graph = {}

    for name, node in components.items():

        references = find_references(node)

        graph[name] = list(dict.fromkeys(references))

    return graph

def validate_references(nodes, components):

    for node in nodes:

        references = find_references(node)

        for name in references:

            if name not in components:
                raise SyntaxError(
                    f"Undefined component: {name}"
                )

def validate_cycles(graph):

    visiting = set()
    visited = set()
    path = []

    def visit(name):

        if name in visiting:

            start = path.index(name)

            cycle = path[start:] + [name]

            raise SyntaxError(
                "Circular component dependency: "
                + " -> ".join(cycle)
            )

        if name in visited:
            return

        visiting.add(name)
        path.append(name)

        for dependency in graph[name]:
            visit(dependency)

        path.pop()
        visiting.remove(name)

        visited.add(name)

    for name in graph:
        visit(name)


def validate_components(components, render_nodes):

    # Validate references inside component definitions
    validate_references(
        components.values(),
        components
    )

    # Validate references inside renderable elements
    validate_references(
        render_nodes,
        components
    )

    # Build dependency graph
    graph = build_dependency_graph(components)

    # Detect circular dependencies
    validate_cycles(graph)

def expand_nodes(nodes, components):

    expanded = []

    for node in nodes:

        if node["type"] == "use":

            name = node["value"]

            component = components[name]

            children = expand_nodes(
                component["children"],
                components
            )

            expanded.extend(children)

        else:

            new_node = {
                "type": node["type"],
                "value": node["value"],
                "properties": node["properties"].copy(),
                "children": expand_nodes(
                    node["children"],
                    components
                )
            }

            expanded.append(new_node)

    return expanded


def resolve_components(ast):

    components, render_nodes = collect_components(ast)

    validate_components(components, render_nodes)

    expanded_ast = expand_nodes(
        render_nodes,
        components
    )

    return expanded_ast