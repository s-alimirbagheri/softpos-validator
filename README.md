# SoftPOS Transaction Validator (QA / CI Pipeline)

This project implements a QA-focused validation pipeline for SoftPOS-style transaction data.

It demonstrates how schema validation, business validation, structured error taxonomy, and CI-style quality gates can be designed before full automation.

## What This Project Demonstrates
- Input normalization and duplicate key detection
- Schema validation (missing / extra / empty keys)
- Business validation (ID, amount, currency, device, status)
- Error taxonomy with severity, owner, and test type
- Fail-fast logic for CI pipelines (P0 / P1 gating)
- Separation of validation, reporting, and rendering layers

## Validation Flow