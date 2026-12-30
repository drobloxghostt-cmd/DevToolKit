import contextlib
import io
import tempfile
import unittest
from pathlib import Path

from devtoolkit.cli import main
from devtoolkit.scanner import scan_path, scan_text


class ScannerTests(unittest.TestCase):
    def test_detects_github_token_without_printing_it(self):
        token = "ghp_" + "A" * 30
        findings = scan_text(f'GITHUB_TOKEN="{token}"', "settings.env")
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0].rule, "github-token")
        self.assertNotIn(token, findings[0].message)

    def test_detects_aws_access_key(self):
        findings = scan_text("AWS_ACCESS_KEY_ID=AKIA1234567890ABCDEF")
        self.assertEqual([item.rule for item in findings], ["aws-access-key"])

    def test_detects_private_key_header(self):
        findings = scan_text("-----BEGIN OPENSSH PRIVATE KEY-----")
        self.assertEqual([item.rule for item in findings], ["private-key"])

    def test_detects_generic_secret_assignment(self):
        findings = scan_text('password = "supersecretvalue123"', "config.py")
        self.assertEqual(findings[0].rule, "generic-secret-assignment")

    def test_ignores_common_placeholders(self):
        findings = scan_text(
            'api_key = "YOUR_API_KEY_HERE"\npassword = "changeme"'
        )
        self.assertEqual(findings, [])

    def test_reports_line_numbers_and_relative_paths(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "config.py").write_text(
                'safe = True\npassword = "secretvalue123"\n',
                encoding="utf-8",
            )
            findings = scan_path(root)
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0].line, 2)
        self.assertEqual(findings[0].path, "config.py")

    def test_skips_ignored_directories(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            ignored = root / ".venv"
            ignored.mkdir()
            (ignored / "config.py").write_text(
                'password = "secretvalue123"', encoding="utf-8"
            )
            self.assertEqual(scan_path(root), [])

    def test_cli_json_output_does_not_expose_secret(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "settings.env"
            token = "ghp_" + "B" * 30
            target.write_text(f'GITHUB_TOKEN="{token}"', encoding="utf-8")
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                exit_code = main_for_path(target)
        self.assertEqual(exit_code, 1)
        self.assertNotIn(token, output.getvalue())
        self.assertIn('"github-token"', output.getvalue())

    def test_skips_unsupported_file_extensions(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "notes.bin").write_text(
                'password = "secretvalue123"', encoding="utf-8"
            )
            self.assertEqual(scan_path(root), [])

    def test_does_not_follow_symlinked_files(self):
        with tempfile.TemporaryDirectory() as directory:
            parent = Path(directory)
            root = parent / "scan-root"
            root.mkdir()
            outside = parent / "outside.env"
            outside.write_text('password = "secretvalue123"', encoding="utf-8")
            link = root / "linked.env"
            try:
                link.symlink_to(outside)
            except (OSError, NotImplementedError):
                self.skipTest("Symlinks are not supported on this platform")
            self.assertEqual(scan_path(root), [])

    def test_single_file_scan_reports_supported_text_files(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            target = root / "config.yaml"
            target.write_text('password = "secretvalue123"', encoding="utf-8")
            findings = scan_path(target)
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0].path, "config.yaml")


    def test_cli_sarif_output_is_valid_and_redacted(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "settings.env"
            token = "ghp_" + "C" * 30
            target.write_text(f'GITHUB_TOKEN="{token}"', encoding="utf-8")
            output = io.StringIO()
            import sys
            previous = sys.argv
            try:
                sys.argv = ["devtoolkit", str(target), "--sarif"]
                with contextlib.redirect_stdout(output):
                    exit_code = main()
            finally:
                sys.argv = previous
        report = __import__("json").loads(output.getvalue())
        self.assertEqual(exit_code, 1)
        self.assertEqual(report["version"], "2.1.0")
        result = report["runs"][0]["results"][0]
        self.assertEqual(result["ruleId"], "github-token")
        self.assertEqual(result["locations"][0]["physicalLocation"]["region"]["startLine"], 1)
        self.assertNotIn(token, output.getvalue())

    def test_cli_rejects_json_and_sarif_together(self):
        import sys
        previous = sys.argv
        try:
            sys.argv = ["devtoolkit", "--json", "--sarif"]
            with contextlib.redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit) as raised:
                    main()
        finally:
            sys.argv = previous
        self.assertEqual(raised.exception.code, 2)


def main_for_path(path):
    import sys

    previous = sys.argv
    try:
        sys.argv = ["devtoolkit", str(path), "--json"]
        return main()
    finally:
        sys.argv = previous


if __name__ == "__main__":
    unittest.main()
