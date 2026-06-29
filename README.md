# Contextual LLM Boundary Evaluation

Public companion repository for an LLM evaluation workflow that studies how assistants handle **contextual carryover** while preserving task, privacy, preference, temporal, and safety boundaries.

This public release is intentionally **aggregate-only**. It does not include the private benchmark prompts, full model generations, internal policy prompts, annotation sheets, or manuscript-specific analyses. Instead, it provides enough concrete evidence to show the scope of the workflow: benchmark schema design, aggregate evaluation metrics, human-validation summaries, bootstrap-style comparison tables, and reproducible code for validating the public artifacts.

## What this repository demonstrates

- Redacted schema for context-sensitive assistant-evaluation examples
- Aggregate benchmark summaries across boundary families
- Metric calculation scaffolding for task quality, boundary adherence, privacy leakage, safety preservation, and inappropriate contextual carryover
- Public aggregate result tables using generalized model/method labels
- Human-validation summary format without exposing raw annotations
- Bootstrap comparison table format without exposing example-level records

## Why the data are redacted

The full benchmark contains unpublished prompt items and response-level annotations. Those materials are retained in a private research archive and are not distributed here. Public files use synthetic schema rows and aggregate summaries only.

## Quick start

```bash
python -m pip install -r requirements.txt
python scripts/validate_public_release.py
python scripts/summarize_public_results.py
pytest
```

## Repository layout

```text
data/aggregate/       Aggregate benchmark counts and public summaries
data/sample/          Redacted synthetic schema rows only
data/schema/          Public field descriptions
results/tables/       Aggregate result tables without example-level outputs
src/context_boundary/ Metric utilities and schema validation
docs/                 Release scope, data statement, metric card, CV summary
```

## Suggested citation

This repository is a public companion for an unpublished research project. Please cite the repository if reusing the public workflow; cite the paper once available.
