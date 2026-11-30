# Contributing

This project aims to make frontend development simpler, more natural and accessible.

Contributions are welcome in the following areas:

- Compiler development
- Language design
- Bug fixes
- Automated testing
- Documentation
- Example projects
- Developer tooling

## Development process

1. Fork the repository.
2. Clone your fork.
3. Create a branch for your changes.
4. Implement your changes.
5. Add tests for new behaviour.
6. Run the complete test suite.
7. Submit a pull request.

## Testing

```bash
python3 -m unittest discover -s tests -v
```

Existing tests should continue to pass unless a behavioural change has been explicitly agreed upon.

## Language design principles

New features should prioritize:

- Human readability.
- Minimal syntax.
- Predictable behaviour.
- Sensible defaults.
- Reduced implementation complexity.
- Accessibility and interoperability.

Significant syntax changes should be discussed before implementation.

The objective is not merely to shorten HTML and CSS, but to reduce the cognitive effort involved in creating user interfaces.