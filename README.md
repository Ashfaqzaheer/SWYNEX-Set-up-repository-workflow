# SWYNEX – Set Up Repository Workflow

## Project Overview

This project demonstrates a Git-based repository workflow with CSV validation, automated testing, Continuous Integration (CI), and release preparation.

The project uses synthetic practice data supplied with the assignment.

## Objectives

- Establish a structured Git branching strategy.
- Develop a Python CSV validation script.
- Automate validation tests using Python unittest.
- Configure GitHub Actions CI.
- Document the release workflow and protection policy.
- Record validation results and evidence.

## Project Structure

```text
SWYNEX-Set-up-repository-workflow/
├── Archive/                    # Original assignment inputs
├── data/                       # Working CSV datasets
├── scripts/                    # CSV validation script
├── tests/                      # Automated unit tests
├── evidence/                   # Validation results
├── docs/                       # Workflow and release documentation
├── .github/workflows/          # GitHub Actions configuration
├── .gitignore
└── README.md
```

## Technologies Used

- Git
- GitHub Actions
- Python 3
- Python csv module
- Python unittest
- CSV and JSON

## Setup Instructions

Check Python:

```bash
python3 --version
```

Run CSV validation:

```bash
python3 scripts/validate_csv.py data/practice-data.csv
```

Run automated tests:

```bash
python3 -m unittest discover -s tests -v
```

## Validation Results

Three test scenarios were executed:

| Test | Scenario | Expected behaviour | Result |
|---|---|---|---|
| T01 | Normal input | Accept valid CSV | PASS |
| T02 | Missing input | Reject missing file | PASS |
| T03 | Constraint violation | Reject negative duration | PASS |

The valid dataset contains 24 data records and five columns.

Detailed results are available in `evidence/validation-results.csv`.

## Branching Strategy

- `main`: Stable integration branch.
- `feature/*`: Feature development.
- `release/*`: Release preparation.

Feature changes are developed separately, tested, reviewed, and then merged into the main branch.

## CI Workflow

The GitHub Actions workflow runs automated unit tests and validates the practice CSV on configured push and pull-request events.

Workflow configuration: `.github/workflows/ci.yml`.

## Release Policy

The intended remote release policy requires:

- Pull requests before merging.
- At least one reviewer approval.
- Successful CI checks.
- No force pushes to the protected main branch.

See `docs/release-policy.md` for details.

## Assumptions and Limitations

- The supplied data is synthetic practice data.
- Allowed stage, status, and version values are derived from the supplied sample.
- The project is developed in a local Git environment.
- Remote GitHub branch protection and pull-request approvals are documented but not enforced locally.
- GitHub Actions execution requires a remote push and is not demonstrated in this local-only exercise.

## Project Status

CSV validation, three validation scenarios, automated unit tests, CI configuration, workflow documentation, and release policy have been prepared.
