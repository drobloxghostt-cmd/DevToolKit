# Security

## Reporting a vulnerability

Please do not publish live credentials, private keys, or exploitable details in a public issue. Contact the repository maintainer privately through GitHub to report a security concern.

## Local secret scanner

The first DevToolKit utility is a lightweight, local pattern scanner. It is a helpful reminder, not a complete secret-detection system. It can produce false positives and miss unfamiliar credential formats.

- File contents are processed locally by the command.
- The scanner does not make network requests.
- Findings include file paths, line numbers, rule names, and messages—not matched secret values.
- Always review results and use your provider's credential-rotation process if a real secret was exposed.
