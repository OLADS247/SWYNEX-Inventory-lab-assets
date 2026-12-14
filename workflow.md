# Original-to-Output Workflow — Task 01

## 1. Overview

This document explains how the supplied practice dataset is transformed into the lab asset register.

## 2. Input Files

### Original Input

`practice-data.csv`

The supplied synthetic dataset contains 24 event records and these fields:

- `event_id`
- `asset`
- `service`
- `severity`
- `event_type`
- `decision`

### Supplemental Input

`synthetic-asset-ownership.csv`

This file contains illustrative ownership examples for the three identified assets. All entries are labelled `SYNTHETIC EXAMPLE` because actual ownership information was not included in the supplied dataset.

## 3. Processing Steps

1. Load `practice-data.csv`.
2. Load `synthetic-asset-ownership.csv`.
3. Check that all required columns exist in both inputs.
4. Check for missing values in required fields.
5. Check for duplicate event IDs.
6. Extract unique asset identifiers.
7. Count the event records associated with each asset.
8. Summarize the services observed for each asset.
9. Check that each asset has exactly one matching supplemental ownership example.
10. Confirm that every supplemental ownership entry is labelled synthetic.
11. Combine the asset summary and supplemental ownership examples.
12. Export the result as `asset-register.csv`.

## 4. Output Summary

The supplied dataset contains three unique assets:

| Asset | Event Count |
|---|---:|
| LAB-01 | 8 |
| LAB-02 | 10 |
| LAB-03 | 6 |

The output columns are:

- `asset_id`
- `owner`
- `owner_data_type`
- `ownership_status`
- `related_event_count`
- `services_observed`
- `asset_id_source`
- `owner_source`

## 5. Validation

The script implements six checks. Their expected and observed results are recorded in `validation-evidence.md`.

## 6. Reproduction Instructions

Requirements:

- Python 3.9 or later
- pandas

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the script from the project directory:

```bash
python build_register.py
```

The script generates or refreshes `asset-register.csv` in the same directory.

## 7. Limitations

- The source dataset is synthetic practice data.
- No actual organizational infrastructure was inspected.
- Actual asset ownership was not supplied.
- Supplemental ownership examples were added only to demonstrate the inventory workflow.
- The supplemental ownership examples must not be interpreted as verified SWYNEX ownership records.

## 8. Conclusion

The workflow transforms the supplied practice dataset into a structured, reproducible asset register while preserving source traceability and clearly distinguishing source information from synthetic additions.
