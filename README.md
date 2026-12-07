# Code scanning fixtures

This repository exercises GitHub's CodeQL default setup. `scan_fixtures.py`
contains two intentional findings. It uses only Python's standard library,
works on fixed sample data, and does not render HTML or open network connections.
The examples are for static analysis, not for use in an application.

After CodeQL finishes scanning `main`, open [Code scanning alerts](https://github.com/namzo/test-repo-code-scanning/security/code-scanning).
The expected Python alerts are:

| Alert | Rule |
|---|---|
| Bad HTML filtering regexp | `py/bad-tag-filter` |
| Use of insecure SSL/TLS version | `py/insecure-protocol` |

Use one alert to try dismissal and reopening. To test automatic closure, remove
one fixture and its now-unused import in a pull request, merge it, and wait for
CodeQL to rescan `main`. The alert should be marked fixed while the other remains
open.
