# Android CI Failure Doctor

A local-only CLI tool that helps diagnose common Android CI build failures by analyzing log files.

## Overview

Android CI Failure Doctor reads build logs (from a file or stdin) and detects common failure patterns:

- **SDK licence errors** - Missing or unaccepted SDK licences
- **Missing SDK/build-tools** - SDK components not installed
- **Java version mismatch** - Incompatible Java/Gradle versions
- **Missing/non-executable Gradle wrapper** - Gradle wrapper issues
- **Dependency resolution failures** - Cannot download dependencies
- **Memory/daemon failures** - Out of memory or daemon crashes
- **Manifest merge conflicts** - AndroidManifest.xml merge issues
- **Test failures** - Unit/instrumentation test failures

## Installation

```bash
pip install -e .
```

## Usage

```bash
# Analyze a log file
ci-doctor path/to/build.log

# Analyze from stdin
cat build.log | ci-doctor -

# Output as JSON
ci-doctor --format json build.log
```

## Requirements

- Python 3.9+

## Safety

This tool is designed to be safe by default:

- **Never executes log content** - Logs are parsed, not executed
- **Never uploads logs** - Everything stays local
- **Never uses network** - No network calls are made
- **Never applies fixes** - Read-only analysis only

## Development

```bash
git clone https://github.com/jahidhassan121250-dotcom/android-ci-failure-doctor.git
cd android-ci-failure-doctor
pip install -e .
python -m pytest tests/
```

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
