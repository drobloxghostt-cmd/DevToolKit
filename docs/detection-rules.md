# Detection scope

The initial scanner uses a small set of regular-expression patterns. A match means “review this line,” not “a valid credential was confirmed.”

| Rule ID | What it looks for | Important limitation |
|---|---|---|
| github-token | Selected GitHub token prefixes | Does not cover every token format or prove validity |
| aws-access-key | Common AKIA access-key ID shape | Does not detect the associated secret key |
| private-key | Common RSA, EC, and OpenSSH private-key headers | Does not parse or validate key material |
| generic-secret-assignment | Selected secret-like variable names assigned a sufficiently long value | Can miss custom names and can produce false positives |

## Files considered

The scanner considers a defined set of common text-file extensions plus .env and Dockerfile. It skips common generated/dependency directories such as .git, .venv, node_modules, dist, and build.

## Safe output

The scanner reports the file path, line number, rule identifier, and a fixed explanatory message. It does not include the matched credential text.

## Responsible use

- Review every finding manually.
- Do not put real credentials in test fixtures or public issues.
- If a real credential has been exposed, revoke or rotate it using the provider's official process.
- Do not rely on this early-stage utility as your only security control.

## SARIF output

Use `devtoolkit . --sarif` to emit a SARIF 2.1.0 report for compatible code-scanning tools. The report contains rule IDs, file URIs, line numbers, and fixed messages only. It does not include matched credential values. JSON and SARIF output modes are mutually exclusive.
