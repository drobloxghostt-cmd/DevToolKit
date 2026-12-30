# Architecture

DevToolKit currently ships one small command-line utility: a local pattern-based secret scanner.

## Data flow

~~~text
CLI arguments
    |
    v
devtoolkit.cli.main()
    |
    v
scanner.scan_path(path)
    |
    +--> enumerate supported text files
    +--> skip known generated/dependency directories
    +--> read UTF-8 text (read-only)
    |
    v
scanner.scan_text(content, path)
    |
    +--> evaluate each line against named patterns
    +--> create Finding(path, line, rule, message)
    |
    v
CLI formatter
    +--> human-readable output
    +--> JSON output
~~~

## Modules

| Module | Responsibility |
|---|---|
| src/devtoolkit/cli.py | Argument parsing, exit codes, terminal and JSON formatting |
| src/devtoolkit/scanner.py | File discovery, pattern matching, finding model, JSON conversion |
| tests/test_scanner.py | Detection, exclusions, line-number, and output-redaction tests |

## Security properties

- The scanner is read-only; it does not modify source files.
- It makes no network requests.
- Findings contain a relative path, line number, rule identifier, and fixed message.
- Matched text is not stored in the Finding object or printed by the CLI.
- Symbolic links are skipped.

## Current limitations

Pattern matching cannot determine whether a credential is active, and it cannot guarantee detection of all secret formats. Encoded, split, generated, or unfamiliar credentials may be missed. Generic assignments can produce false positives.

Treat findings as review prompts, not definitive security verdicts. Use dedicated secret-scanning and credential-management tools for production security requirements.