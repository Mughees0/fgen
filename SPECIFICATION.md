# Fgen Language Specification — v0.1.0

## 1. Source files

Source files conventionally use the `.ui` extension and UTF-8 encoding.

## 2. Indentation

- Each indentation level consists of four spaces.
- Tabs are prohibited in indentation.
- A colon introduces a nested block.
- Empty lines are ignored.
- Indentation determines element ownership.

## 3. Elements

| Element | Value | Children |
|---|---|---|
| page | Unquoted identifier | Yes |
| column | None | Yes |
| row | None | Yes |
| heading | Quoted string | No |
| text | Quoted string | No |
| button | Quoted string | No |

Containers require a nested block. Content elements may optionally contain styling properties.

Page elements cannot be nested.

## 4. Properties

| Property | Value type |
|---|---|
| size | Integer |
| width | Integer |
| height | Integer |
| padding | Integer |
| spacing | Integer |
| rounded | Integer |
| color | Identifier |
| background | Identifier |
| align | Identifier |
| justify | Identifier |

Numerical styling values represent nonnegative integer pixel measurements.

Color values are currently passed to the browser as CSS color identifiers.

## 5. Layout semantics

- Page: vertical layout with a minimum height of 100vh.
- Column: vertical layout.
- Row: horizontal layout.
- Align: positions children along the cross-axis.
- Justify: positions children along the main axis.
- Spacing: establishes gaps between children.

Valid alignment values are start, center, end and stretch.

Valid justification values are start, center, end and between.

Layout properties may only be applied to containers.

## 6. Validation

The compiler rejects:

- Unknown elements and properties.
- Invalid indentation.
- Unclosed strings.
- Incorrect property value types.
- Duplicate properties.
- Invalid alignment and justification values.
- Child elements inside content elements.

## 7. Compilation

The compiler converts source files into self-contained HTML documents with generated CSS.

## 8. Current limitations

The language does not yet support variables, functions, events, comments, escaped quotation marks, hexadecimal colors, responsive breakpoints or reusable components.

Multiple top-level page declarations are not yet strictly validated.

The specification is experimental and may evolve through community discussion.