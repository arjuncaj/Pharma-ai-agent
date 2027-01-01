# Pharma AI Agent

Learning project: small Python tools for checking drug information,
built while studying agentic AI for pharmaceutical automation.

## What it does so far
- Structured drug profiles with warnings and interactions
- Reusable drug-check functions that flag missing data
- Fetches public drug labels from the openFDA API
- Stores drug checks in SQLite and lists records needing review

## Design principle: human review
The agent never guesses. If warnings, dose or interactions are
missing, the record is flagged for human review instead of being
filled in automatically.

## Data
Synthetic examples and public openFDA data only.
No patient data, no confidential company data.