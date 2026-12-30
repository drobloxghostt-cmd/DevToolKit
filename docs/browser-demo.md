# Browser demo

DevToolKit includes a dependency-free browser preview at [demo/index.html](../demo/index.html).

## Run it

Open `demo/index.html` directly in a modern browser, or serve the repository root with any static file server and visit `/demo/`.

The preview supports pasted text and user-selected files (up to 2 MiB each). It runs its pattern checks in the browser tab, has no network API calls, and does not modify selected files. The browser's file picker is user-controlled.

## Security and limitations

- The demo does not upload file contents. Its Content Security Policy sets `connect-src 'none'`.
- Findings show a filename, line number, rule, and generic message—not matched values.
- The browser preview is intentionally small and is not a replacement for the Python CLI or a dedicated secret-scanning product.
- Pattern matching is incomplete and can produce false positives. Do not treat a clean result as proof that a repository contains no secrets.
- Avoid selecting sensitive files on shared or untrusted devices.
