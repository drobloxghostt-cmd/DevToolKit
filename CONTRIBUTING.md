# Contributing to DevToolKit

Thanks for taking the time to improve DevToolKit. Contributions should keep the project small, understandable, tested, and safe by default.

## Before you start

- Search existing issues and pull requests to avoid duplicate work.
- Open an issue first for large features or changes to the scanner's detection behavior.
- Never commit real credentials, private keys, personal data, or private repository contents.

## Development setup

DevToolKit supports Python 3.10 and newer.

```bash
git clone https://github.com/drobloxghostt-cmd/DevToolKit.git
cd DevToolKit
python -m pip install -e .
```

## Run the tests

```bash
python -m unittest discover -s tests -v
```

## Pull request checklist

- [ ] The change solves a clearly described problem.
- [ ] Tests cover new behavior and relevant edge cases.
- [ ] Documentation and examples are updated when needed.
- [ ] No real credentials or sensitive data are included.
- [ ] The change does not print matched secret values.
- [ ] The test suite passes locally.

## Scanner design principles

- Keep scanning local and read-only.
- Do not send file contents to external services.
- Report locations and rule names, never matched secret values.
- Document known limitations and possible false positives.
- Prefer clear, focused rules over claims of complete detection.

## Questions

Open an issue with the context, expected behavior, and a minimal reproducible example. For security concerns, follow [SECURITY.md](SECURITY.md) instead of posting sensitive details publicly.
