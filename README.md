# SWYNEX Technologies — Task 01: Inventory Lab Assets

## Project Overview

This project was completed as part of the SWYNEX Technologies Cyber Security Internship.

The objective is to inspect the supplied synthetic practice dataset, identify unique lab assets, document their observed services and event counts, and produce a structured asset register.

## Project Objectives

- Identify all unique assets in the supplied dataset.
- Record the services associated with each asset.
- Calculate the number of events recorded per asset.
- Include clearly labelled synthetic ownership examples because ownership was not included in the source.
- Validate the resulting asset register.
- Maintain traceability between original inputs and generated output.

## Project Files

| File | Description |
|---|---|
| `practice-data.csv` | Original supplied practice dataset |
| `synthetic-asset-ownership.csv` | Supplemental synthetic ownership examples |
| `asset-register.csv` | Generated asset register |
| `build_register.py` | Python script used to generate the register |
| `validation-evidence.md` | Validation cases and results |
| `workflow.md` | Original-to-output processing workflow |
| `requirements.txt` | Python dependency list |
| `.gitignore` | Git ignore configuration |

## Dataset Summary

The supplied dataset contains 24 event records and 6 columns:

- `event_id`
- `asset`
- `service`
- `severity`
- `event_type`
- `decision`

The three unique assets and their event counts are:

| Asset ID | Event Count |
|---|---:|
| LAB-01 | 8 |
| LAB-02 | 10 |
| LAB-03 | 6 |

## Ownership Data Notice

The original dataset does not contain asset ownership information.

The supplemental file `synthetic-asset-ownership.csv` contains illustrative ownership examples added to demonstrate how ownership information can be represented in an asset register.

Every supplemental ownership entry is labelled `SYNTHETIC EXAMPLE`. These are not verified owners and must not be represented as actual SWYNEX asset ownership records.

## Requirements

- Python 3.9 or later
- pandas

Install the dependency:

```bash
pip install -r requirements.txt
```

## How to Reproduce

Keep the input CSV, ownership CSV, and Python script in the same directory.

Run:

```bash
python build_register.py
```

The script validates the inputs and generates `asset-register.csv`.

## Validation

Six validation checks are implemented in the script and documented in `validation-evidence.md`:

1. Required source columns.
2. Missing values in required source and ownership fields.
3. Duplicate event IDs.
4. Unique asset extraction and event/service summary.
5. One-to-one match between assets and supplemental ownership examples.
6. Explicit synthetic labelling of every supplemental owner.

## Scope and Limitations

- This exercise uses the supplied synthetic practice dataset.
- No production systems were accessed.
- No credentials or personal information were collected.
- Actual ownership information was not supplied.
- Synthetic ownership examples are illustrative only and are not verified organizational records.
- The register reflects only the information available in the practice dataset and the clearly labelled supplemental examples.

## Conclusion

The project produces a reproducible asset register for the three lab assets found in the supplied dataset. It records event counts and observed services while keeping supplemental synthetic ownership information clearly distinguished from source data.

**Project:** SWYNEX Cyber Security Internship — Task 01  
**Task:** Inventory Lab Assets
