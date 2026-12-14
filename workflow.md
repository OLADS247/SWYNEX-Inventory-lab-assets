
# Original-to-Output Workflow — Task 01

## 1. Overview

This document explains how the supplied practice dataset was transformed into the final lab asset register.

## 2. Input Files

### Original Input
`practice-data (2).csv`

Contains 24 synthetic event records and the following fields:

- event_id
- asset
- service
- severity
- event_type
- decision

### Supplemental Input
`synthetic-asset-ownership.csv`

Contains illustrative ownership examples for the three identified assets.

All entries are labelled `SYNTHETIC EXAMPLE` because actual ownership information was not provided.

## 3. Processing Steps

1. Load the original CSV dataset.
2. Check that all required columns exist.
3. Check for missing asset values and duplicate event IDs.
4. Extract unique asset identifiers.
5. Count the number of event records associated with each asset.
6. Identify the services associated with each asset.
7. Load the supplemental synthetic ownership data.
8. Validate that each asset has exactly one ownership example.
9. Confirm that all ownership entries are labelled synthetic.
10. Combine the asset information and ownership examples.
11. Export the final asset register as `asset-register.csv`.

## 4. Output Summary

The final register contains three unique assets:

| Asset | Event Count |
|---|---:|
| LAB-01 | 8 |
| LAB-02 | 10 |
| LAB-03 | 6 |

## 5. Validation

Six validation checks were performed and documented in `validation-evidence.md`.

All six checks passed.

## 6. Reproduction Instructions

Requirements:
- Python 3.9 or later
- pandas

Install dependencies:

`pip install -r requirements.txt`

Run the processing script:

`python build_register.py`

The script generates `asset-register.csv` in the project directory.

## 7. Limitations

- The source dataset is synthetic practice data.
- No actual organizational infrastructure was inspected.
- Actual asset ownership was not supplied.
- Ownership examples were added only to demonstrate the inventory workflow.
- Results should not be interpreted as a real-world SWYNEX infrastructure inventory.

## 8. Conclusion

The workflow transforms the supplied practice dataset into a structured, reproducible asset register while preserving source traceability and clearly distinguishing supplied information from synthetic additions.
