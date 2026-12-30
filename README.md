<div align="center">

<img src="assets/devtoolkit-banner.svg" alt="DevToolKit — Useful tools. Smoother workflows." width="100%" />

### Practical, local-first utilities for developers.

[![Status](https://img.shields.io/badge/status-early%20development-orange?style=for-the-badge)](https://github.com/drobloxghostt-cmd/DevToolKit)
[![Python](https://img.shields.io/badge/python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-MIT-22c55e?style=for-the-badge)](LICENSE)
[![Issues](https://img.shields.io/github/issues/drobloxghostt-cmd/DevToolKit?style=for-the-badge&logo=github)](https://github.com/drobloxghostt-cmd/DevToolKit/issues)

**Build smarter. Keep useful tools close.**

[Explore](#-what-is-devtoolkit) · [Try the scanner](#-quick-start) · [Roadmap](#-roadmap) · [Contribute](#-contributing)

</div>

---

## ✨ What is DevToolKit?

DevToolKit is an open-source project for small, practical developer utilities. The focus is on tools that are understandable, easy to run, and useful in everyday workflows.

## 🔐 First utility: Local Secret Scanner

A lightweight command-line scanner that checks supported text files for common signs of accidentally exposed credentials.

- Detects several recognizable patterns, including GitHub tokens, AWS access-key IDs, private-key headers, and generic secret assignments.
- Reports the file, line number, and rule—**not the matched credential value**.
- Runs locally and makes no network requests.
- Supports readable terminal output and JSON output.
- Uses only the Python standard library at runtime.

> **Important:** This is an early, pattern-based helper—not a complete secret-detection or security product. It can produce false positives and miss unfamiliar formats. Review findings manually.

## 🚀 Quick start

Requires Python 3.10 or newer.

Clone the repository and install the project in editable mode:

```bash
git clone https://github.com/drobloxghostt-cmd/DevToolKit.git
cd DevToolKit
python -m pip install -e .
```

Scan the current directory:

```bash
devtoolkit .
```

Scan a specific file or folder:

```bash
devtoolkit ./src
```

Get machine-readable output:

```bash
devtoolkit . --json
```

Run the test suite:

```bash
python -m unittest discover -s tests -v
```

The scanner exits with code **0** when no supported patterns are found, **1** when findings are reported, and **2** for a path or access error.

## 🧭 Roadmap

| Status | Milestone |
|:---:|---|
| 🟡 | First local secret-scanning utility — initial implementation |
| ⬜ | Expand test coverage and add more documented test cases |
| ⬜ | Add configurable ignore rules |
| ⬜ | Add more small developer utilities based on community feedback |
| ⬜ | Publish versioned releases and contribution guidance |

## 🧪 Quality checks

GitHub Actions is configured to run the Python unit tests on Python 3.10, 3.11, and 3.12 for pushes to the main/feature branches and pull requests.

## 🤝 Contributing

Bug reports, thoughtful suggestions, and improvements are welcome.

1. Check existing [issues](https://github.com/drobloxghostt-cmd/DevToolKit/issues).
2. Open an issue with a clear use case or reproducible problem.
3. For substantial changes, discuss the approach before opening a pull request.
4. Include tests and update documentation when changing behavior.

Please read [SECURITY.md](SECURITY.md) before reporting a security concern.

## 📌 Project status

DevToolKit is in early development. The scanner is an initial utility and should not be treated as a replacement for a dedicated secrets-management or security-scanning solution.

---

<div align="center">

**Small tools. Clear behavior. Better workflows.**

Made with curiosity and a love for building useful things.

[⬆ Back to top](#-devtoolkit)

</div>
