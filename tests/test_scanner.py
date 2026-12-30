import unittest

from devtoolkit.scanner import scan_text

class ScannerTests(unittest.TestCase):
    def test_detects_github_token_without_printing_it(self):
        token = "ghp_" + "A" *  thirty = "A" * 30
        findings = scan_text(f'GITHUB_TOKEN="{token}"', "settings.env")
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0].rule, "github-token")
        self.assertNotIn(token, findings[0].message)

    def test_detects_generic_secret_assignment(self):
        findings = scan_text('password = "supersecretvalue123"', "config.py")
        self.assertEqual(findings[0].rule, "generic-secret-assignment")

    def test_ignores_common_placeholders(self):
        findings = scan_text('api_key = "YOUR_API_KEY_HERE"\npassword = "changeme"')
        self.assertEqual(findings, [])

    def test_reports_line_numbers(self):
        findings = scan_text("safe = True\npassword = \"secretvalue123\"")
        self.assertEqual(findings[0].line, 2)

if __name__ == "__main__":
    unittest.main()
