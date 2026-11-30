# Fgen — Frontend Generator

**Build websites without writing HTML or CSS.**

![Version](https://img.shields.io/badge/version-0.1.0-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Tests](https://img.shields.io/badge/tests-21%20passing-green)
![Dependencies](https://img.shields.io/badge/runtime%20dependencies-0-blue)

Fgen is an experimental, open-source, declarative frontend language that compiles human-readable instructions into native HTML and CSS.

## Why Fgen?

Frontend development should be about expressing ideas, not navigating implementation complexity.

Fgen aims to unify structure, styling, layout and eventually interactive behaviour into one natural and intuitive language.

The goal is not simply to write less code. It is to reduce the cognitive effort required to build user interfaces.

## See the difference

### Traditional HTML and CSS

```html
<div style="
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    gap: 20px;
">
    <h1 style="font-size: 40px; color: navy;">
        Hello World
    </h1>

    <button style="
        background-color: navy;
        color: white;
        padding: 12px;
        border-radius: 8px;
    ">
        Get started
    </button>
</div>
```

### Fgen

```text
column:
    align center
    justify center
    spacing 20

    heading "Hello World":
        size 40
        color navy

    button "Get started":
        background navy
        color white
        padding 12
        rounded 8
```

No closing tags. No CSS selectors. No frontend framework required.

## Getting started

### Requirements

- Python 3 (tested with Python 3.14)
- Git
- A web browser

No third-party runtime dependencies are required.

### Installation

```bash
git clone https://github.com/Mughees0/fgen.git
cd fgen
```

### Compile your first website

```bash
python3 compiler.py examples/hello.ui
```

Open the generated `index.html` in your browser.

### Specify an output file

```bash
python3 compiler.py examples/hello.ui -o website.html
```

### Check the version

```bash
python3 compiler.py --version
```

## Current features

- Human-readable declarative syntax
- Indentation-based hierarchy
- Nested UI elements
- Automatic horizontal and vertical layouts
- Declarative styling
- HTML and CSS compilation
- Command-line interface
- Programmatic compiler interface
- Automated testing
- Zero third-party runtime dependencies

## Compiler architecture

```text
Fgen source (.ui)
        |
        v
      Lexer
        |
        v
      Parser
        |
        v
 Abstract Syntax Tree
        |
        v
   Code Generator
        |
        v
    HTML + CSS
```

## Design philosophy

Fgen is built around six principles:

1. Human readability
2. Minimal syntax
3. Intention-driven development
4. Intelligent defaults
5. Predictable behaviour
6. Open-source collaboration

## Roadmap

- [x] Core compiler
- [x] Lexer and parser
- [x] Abstract syntax tree
- [x] HTML and CSS generation
- [x] Automatic layouts
- [x] Automated tests
- [ ] Images and hyperlinks
- [ ] Forms and inputs
- [ ] Responsive layouts
- [ ] Reusable components
- [ ] Variables and reactive state
- [ ] Interactive events
- [ ] Backend integration
- [ ] Package distribution
- [ ] VS Code extension
- [ ] Online playground

## Testing

```bash
python3 -m unittest discover -s tests -v
```

## Documentation

- [Language specification](SPECIFICATION.md)
- [Contribution guidelines](CONTRIBUTING.md)
- [Example programs](examples/)
- [Report an issue](https://github.com/Mughees0/fgen/issues)

## Contributing

Fgen is intended to evolve through open-source collaboration.

Developers interested in programming language design, compiler engineering, frontend development and developer experience are welcome to contribute.

Ideas, criticism, feature proposals, bug reports and pull requests are encouraged.

## Project status

**Experimental — v0.1.0**

Fgen currently supports static user interfaces. Interactive behaviour and advanced responsive layouts are planned for future releases.

The language specification may evolve as the project develops.

## License

Fgen is released under the [MIT License](LICENSE).