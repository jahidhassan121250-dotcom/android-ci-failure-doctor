"""Unit tests for ci_doctor.rules detection module."""

import unittest

from ci_doctor.rules import analyze


class TestRules(unittest.TestCase):
    def test_multiple_detections(self):
        log = (
            "You have not accepted the license agreements.\n"
            "Could not resolve:com.example:lib:1.0\n"
            "java.lang.OutOfMemoryError: Java heap space\n"
            "Manifest merger failed with errors\n"
            "There were failing tests\n"
        )
        findings = analyze(log)
        categories = {f["category"] for f in findings}
        self.assertIn("sdk_licence", categories)
        self.assertIn("dependency", categories)
        self.assertIn("memory_daemon", categories)
        self.assertIn("manifest_merge", categories)
        self.assertIn("test_failure", categories)
        self.assertGreater(len(findings), 4)

    def test_wrapper_permission(self):
        log = "bash: gradlew: Permission denied\n"
        findings = analyze(log)
        categories = {f["category"] for f in findings}
        self.assertIn("gradle_wrapper", categories)

    def test_missing_sdkmanager_package(self):
        log = "Warning: Failed to find package 'tools'\\n"
        findings = analyze(log)
        categories = {f["category"] for f in findings}
        self.assertIn("missing_sdk", categories)

    def test_clean_log(self):
        log = "BUILD SUCCESSFUL in 42s\n58 actionable tasks: 12 executed, 46 up-to-date\n"
        findings = analyze(log)
        self.assertEqual(findings, [])

    def test_invalid_input(self):
        self.assertEqual(analyze(""), [])
        self.assertEqual(analyze("   \n  "), [])
        self.assertEqual(analyze(None), [])

    def test_not_echoing_sample_token(self):
        log = "BUILD FAILED\nerror: could not read token ghp_ABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890\n"
        findings = analyze(log)
        output = str(findings)
        self.assertNotIn("ghp_ABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890", output)


if __name__ == "__main__":
    unittest.main()
