# Fgen — Frontend Generator

**Build websites without writing HTML or CSS.**

Fgen is an open-source, declarative frontend language designed to make user interface development natural, intuitive and accessible.

Its mission is to eliminate unnecessary frontend complexity by allowing developers to describe their intentions while the compiler handles the underlying web technologies.

# UI Language

**Build websites without writing HTML or CSS.**

An experimental, open-source, declarative frontend language designed to make user interface development natural, readable and intuitive.

## Motivation

Frontend development requires developers to translate simple visual intentions into increasingly complex implementation details.

This project explores a different approach: developers describe what they want to build, and the compiler handles the underlying web technologies.

## Example

```text
page Home:
    background whitesmoke
    padding 40
    spacing 24
    align center
    justify center

    heading "Hello World":
        size 40
        color navy

    text "Built without HTML or CSS"

    row:
        spacing 16

        button "Continue":
            background navy
            color white
            rounded 8
            padding 12

        button "Cancel":
            rounded 8
            padding 12
```

## Getting started

Python 3 is required. The compiler has no third-party dependencies and has been tested with Python 3.14.

Run the following command from the repository directory:

```bash
python3 compiler.py examples/hello.ui
```

Open the generated `index.html` in your browser.

To specify an output file:

```bash
python3 compiler.py examples/hello.ui -o website.html
```

## Current features

- Indentation-based syntax
- Nested UI elements
- Automatic horizontal and vertical layouts
- Declarative styling
- HTML and CSS generation
- Command-line compiler
- Automated testing

## Architecture

Source code → Lexer → Parser → Abstract Syntax Tree → HTML and CSS Generator

## Roadmap

- Images and links
- Responsive layouts
- Forms and inputs
- Variables and state
- Interactive events
- Reusable components
- Backend integration
- Editor support
- Online playground

## Contributing

Contributions, ideas, bug reports and language-design proposals are welcome.

Run the test suite before submitting changes:

```bash
python3 -m unittest discover -s tests -v
```

See CONTRIBUTING.md for further information.

## Project status

Version 0.1.0 — Experimental.

The language is currently intended for static UI development. Syntax and features may change as the project evolves.