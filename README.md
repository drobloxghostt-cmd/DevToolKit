<div align="center">

<img src="assets/devtoolkit-banner.svg" alt="DevToolKit — Useful tools. Smoother workflows." width="100%" />

### Small, focused utilities for safer developer workflows.

[![CI](https://github.com/drobloxghostt-cmd/DevToolKit/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/drobloxghostt-cmd/DevToolKit/actions/workflows/tests.yml)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-7C3AED.svg)](LICENSE)
[![Issues](https://img.shields.io/github/issues/drobloxghostt-cmd/DevToolKit)](https://github.com/drobloxghostt-cmd/DevToolKit/issues)
[![Last commit](https://img.shields.io/github/last-commit/drobloxghostt-cmd/DevToolKit)](https://github.com/drobloxghostt-cmd/DevToolKit/commits/main)

**Useful by design. Local by default. Open to everyone.**

[Quick start](#-quick-start) · [Try the browser demo](demo/) · [Features](#-the-first-tool-local-secret-scanner) · [Architecture](docs/architecture.md) · [Roadmap](#-roadmap) · [Contributing](CONTRIBUTING.md)

</div>

---

## ✦ What is DevToolKit?

DevToolKit is an open-source collection of small developer utilities built around one idea: everyday tools should be easy to understand, quick to run, and predictable.

The project is intentionally **local-first**. The first utility runs on your machine, reads files without modifying them, and does not upload file contents.

> [!NOTE]
> DevToolKit is in early development. The scanner is an initial utility, not a complete security product. Review its limitations before relying on its results.

## 🔐 The first tool: Local Secret Scanner

Find common patterns that may indicate credentials were accidentally committed to a project.

| Capability | Current behavior |
|---|---|
| GitHub token patterns | Detects selected token prefixes |
| AWS access-key IDs | Detects the common AKIA pattern |
| Private-key headers | Detects common PEM/OpenSSH headers |
| Generic assignments | Checks selected names such as password, api_key, and client_secret |
| Output | Human-readable terminal output or JSON |
| Privacy | Reports location and rule, never the matched value |
| Network | No network requests |
| File handling | Read-only; skips common generated and dependency folders |

### Try it in your browser

Open the **[interactive browser demo](demo/)** to paste sample text or select local text files. The demo runs locally in your browser tab, makes no network requests, and never displays matched values. See [demo privacy and limitations](docs/browser-demo.md).

### CLI example

~~~text
$ devtoolkit ./sample-project

Found 2 possible credential exposure(s):
  config/settings.py:18  [generic-secret-assignment]
  .env.example:7         [github-token]

Review each match manually. No matched secret values are displayed.
~~~

*Illustrative output only; exact findings depend on the files being scanned.*

## 🚀 Quick start

**Requirements:** Python 3.10 or newer.

~~~bash
git clone https://github.com/drobloxghostt-cmd/DevToolKit.git
cd DevToolKit
python -m pip install -e .
~~~

Scan the current directory:

~~~bash
devtoolkit .
~~~

Scan one file or another directory:

~~~bash
devtoolkit ./src
~~~

Get JSON output for scripts and automation:

~~~bash
devtoolkit . --json
~~~

Export [SARIF 2.1.0](https://sarifweb.azurewebsites.net/) for compatible code-scanning tools:

~~~bash
devtoolkit . --sarif > devtoolkit.sarif
~~~

The SARIF report includes rule IDs, file locations, and line numbers—not matched credential values. The command returns exit code `1` when findings are present, even when the report is successfully generated.

Check the installed version:

~~~bash
devtoolkit --version
~~~

Run the test suite from a source checkout:

~~~bash
python -m unittest discover -s tests -v
~~~

### Exit codes

| Code | Meaning |
|:---:|---|
| 0 | No supported patterns found |
| 1 | One or more possible findings reported |
| 2 | A path or access error occurred |

## 🧩 Design principles

- **Local-first:** file contents stay on the machine running the scanner.
- **Read-only:** scanning does not edit or delete files.
- **Redacted output:** matched credential values are never printed.
- **Small surface area:** standard-library runtime; no external service required.
- **Honest detection:** pattern matching is useful, but it is not proof that a secret is valid or exhaustive coverage.

Read the [architecture overview](docs/architecture.md) and [detection scope](docs/detection-rules.md) for implementation details.

## 🗺️ Roadmap

| Status | Milestone |
|:---:|---|
| 🟡 | Initial local secret scanner and command-line interface |
| 🟡 | Unit tests and Python CI matrix |
| 🟡 | Contributor, security, and architecture documentation |
| 🟡 | Dependency-free browser demo |
| ⬜ | User-configurable ignore rules |
| ⬜ | SARIF output for compatible code-scanning workflows |
| ⬜ | More focused utilities shaped by real user feedback |
| ⬜ | First tagged release after validation |

🟡 = implemented in the current development branch; not necessarily merged or released. ⬜ = planned.

## 🧪 Quality and development

The GitHub Actions workflow runs the unit tests across supported Python versions and checks that the package builds. Check the [Actions tab](https://github.com/drobloxghostt-cmd/DevToolKit/actions) for the latest result.

For local development:

~~~bash
python -m pip install -e .
python -m unittest discover -s tests -v
python -m pip install build
python -m build
~~~

## 🤝 Contributing

Contributions are welcome—especially reproducible bug reports, focused tests, documentation improvements, and practical feature proposals.

1. Read [CONTRIBUTING.md](CONTRIBUTING.md).
2. Search existing [issues](https://github.com/drobloxghostt-cmd/DevToolKit/issues).
3. Open an issue to discuss larger changes.
4. Include tests and update docs when behavior changes.

Please never submit real credentials, private keys, or sensitive repository contents. See [SECURITY.md](SECURITY.md) for responsible reporting guidance.

## 📄 License

DevToolKit is released under the [MIT License](LICENSE).

---

<div align="center">

**Build small. Build useful. Build in the open.**

If this project is useful, consider starring it or sharing a constructive suggestion.

[⬆ Back to top](#devtoolkit)

</div>
