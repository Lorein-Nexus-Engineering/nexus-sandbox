# RFC-001 Sandbox Proof: Brittle Variable Extraction

## 1. Core Objective

This isolated environment demonstrates the current technical debt (`DEBT-001`)
affecting variable extraction via basic regular expressions.

## 2. Execution and Verification

The test suite validates the happy path while mapping the strict failure case
encountered when a user provides a malformed template syntax string.

Run the local idempotent evaluation loop using:

```bash
pytest test_bench.py
```

If you are at the root of the repo `nexus-sandbox`, you can run:

```bash
pytest rfc/rfc-001-regex-fix/test_bench.py
```
