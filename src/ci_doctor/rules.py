"""Detection rules for Android CI build failures.

This module provides pure-text analysis of log content. It never executes
log content, never uploads logs, never uses the network, and never applies fixes.
"""

import re
from typing import Dict, List

# Each rule is a function that takes log text and returns a list of finding dicts.
RULES = []


def _make_finding(category, description, lines_matched=None):
    return {
        "category": category,
        "description": description,
        "lines_matched": lines_matched or [],
    }


def detect_sdk_licence_errors(log_text):
    findings = []
    patterns = [
        r"You have not accepted the license",
        r"license.*not.*accepted",
        r"SDK licence.*not.*accepted",
        r"You have opted not to store the license",
        r"Failed to install the following SDK components",
    ]
    for pattern in patterns:
        for match in re.finditer(pattern, log_text, re.IGNORECASE):
            line = log_text[: match.start()].count("\n") + 1
            findings.append(_make_finding("sdk_licence", f"SDK licence error at line {line}", [line]))
    return findings


def detect_missing_sdk_or_build_tools(log_text):
    findings = []
    patterns = [
        r"SDK location not found",
        r"build-tools.*not found",
        r"Failed to find target",
        r"Please install.*SDK",
        r"Could not find.*build-tools",
        r"Failed to find package",
    ]
    for pattern in patterns:
        for match in re.finditer(pattern, log_text, re.IGNORECASE):
            line = log_text[: match.start()].count("\n") + 1
            findings.append(_make_finding("missing_sdk", f"Missing SDK/build-tools at line {line}", [line]))
    return findings


def detect_java_version_mismatch(log_text):
    findings = []
    patterns = [
        r"Java version.*mismatch",
        r"Unsupported Java",
        r"Gradle.*requires Java",
        r"Java heap space",
        r"org\.gradle\.api\.JavaVersionException",
    ]
    for pattern in patterns:
        for match in re.finditer(pattern, log_text, re.IGNORECASE):
            line = log_text[: match.start()].count("\n") + 1
            findings.append(_make_finding("java_version", f"Java version mismatch at line {line}", [line]))
    return findings


def detect_gradle_wrapper_issues(log_text):
    findings = []
    patterns = [
        r"Could not find or load main class.*GradleWrapperMain",
        r"gradlew.*Permission denied",
        r"gradle-wrapper\.jar.*not found",
        r"No such file or directory.*gradlew",
        r"bash: gradlew: Permission denied",
    ]
    for pattern in patterns:
        for match in re.finditer(pattern, log_text, re.IGNORECASE):
            line = log_text[: match.start()].count("\n") + 1
            findings.append(_make_finding("gradle_wrapper", f"Gradle wrapper issue at line {line}", [line]))
    return findings


def detect_dependency_resolution_failures(log_text):
    findings = []
    patterns = [
        r"Could not resolve",
        r"Could not find.*:.*:.*",
        r"Failed to resolve",
        r"Dependency resolution failed",
        r"Unable to resolve dependency",
    ]
    for pattern in patterns:
        for match in re.finditer(pattern, log_text, re.IGNORECASE):
            line = log_text[: match.start()].count("\n") + 1
            findings.append(_make_finding("dependency", f"Dependency resolution failure at line {line}", [line]))
    return findings


def detect_memory_daemon_failures(log_text):
    findings = []
    patterns = [
        r"OutOfMemoryError",
        r"Java heap space",
        r"GC overhead limit exceeded",
        r"Daemon.*disappeared",
        r"Could not connect to Gradle Daemon",
        r"Gradle build daemon disappeared",
    ]
    for pattern in patterns:
        for match in re.finditer(pattern, log_text, re.IGNORECASE):
            line = log_text[: match.start()].count("\n") + 1
            findings.append(_make_finding("memory_daemon", f"Memory/daemon failure at line {line}", [line]))
    return findings


def detect_manifest_merge_conflicts(log_text):
    findings = []
    patterns = [
        r"Manifest merger failed",
        r"AndroidManifest\.xml.*merge",
        r"merge.*conflict",
        r"tools:replace",
    ]
    for pattern in patterns:
        for match in re.finditer(pattern, log_text, re.IGNORECASE):
            line = log_text[: match.start()].count("\n") + 1
            findings.append(_make_finding("manifest_merge", f"Manifest merge conflict at line {line}", [line]))
    return findings


def detect_test_failures(log_text):
    findings = []
    patterns = [
        r"There were failing tests",
        r"Tests.*failed",
        r"BUILD FAILED.*test",
        r"Test.*FAILED",
        r"java\.lang\.AssertionError",
        r"JUnit",
    ]
    for pattern in patterns:
        for match in re.finditer(pattern, log_text, re.IGNORECASE):
            line = log_text[: match.start()].count("\n") + 1
            findings.append(_make_finding("test_failure", f"Test failure at line {line}", [line]))
    return findings


ALL_DETECTORS = [
    detect_sdk_licence_errors,
    detect_missing_sdk_or_build_tools,
    detect_java_version_mismatch,
    detect_gradle_wrapper_issues,
    detect_dependency_resolution_failures,
    detect_memory_daemon_failures,
    detect_manifest_merge_conflicts,
    detect_test_failures,
]


def analyze(log_text):
    """Run all detection rules on log_text and return a list of findings."""
    if not log_text or not log_text.strip():
        return []
    findings = []
    for detector in ALL_DETECTORS:
        findings.extend(detector(log_text))
    return findings
