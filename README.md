# Nexus Sandbox Environment

This repository is the centralized, isolated container for all engineering
simulations, benchmarking, and Request For Comments (RFC) validation scripts.

## 1. Safety Rules

- Do not import production components inside sandbox scripts.
- Ensure all test runners utilize zero external network state.
- All test scripts must remain 100% idempotent.
