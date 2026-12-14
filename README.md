
# SWYNEX Technologies — Task 01: Inventory Lab Assets

## Project Overview

This project was completed as part of the SWYNEX Technologies Cyber Security Internship.

The objective is to inspect a supplied synthetic practice dataset, identify unique lab assets, document their observed services and event counts, and produce a structured asset register.

## Project Objectives

- Identify all unique assets in the supplied dataset.
- Record the services associated with each asset.
- Calculate the number of events recorded per asset.
- Include clearly labelled synthetic ownership examples.
- Validate the resulting asset register.
- Maintain traceability between original inputs and generated output.

## Project Files

| File | Description |
|---|---|
| `practice-data (2).csv` | Original supplied practice dataset |
| `synthetic-asset-ownership.csv` | Supplemental synthetic ownership examples |
| `asset-register.csv` | Final generated asset register |
| `build_register.py` | Python script used to generate the register |
| `validation-evidence.md` | Validation cases and results |
| `workflow.md` | Original-to-output processing workflow |
| `requirements.txt` | Python dependency list |
| `.gitignore` | Git ignore configuration |

## Dataset Summary

The supplied dataset contains:

- 24 event records.
- 3 unique lab assets.
- 6 columns: `event_id`, `asset`, `service`, `severity`, `event_type`, and `decision`.

Identified assets:

| Asset ID | Event Count |
|---|---:|
| LAB-01 | 8 |
| LAB-02 | 10 |
| LAB-03 | 6 |

## Ownership Data Notice

The original dataset does not contain asset ownership information.

To demonstrate how ownership information can be incorporated, a supplemental file named `synthetic-asset-ownership.csv` was created.

All ownership entries are explicitly labelled `SYNTHETIC EXAMPLE`.

These entries are illustrative only. They are not verified owners or official SWYNEX asset records.

## Requirements

- Python 3.9 or later
- pandas

Install the dependency:

```bash
pip install -r requirements.txt
```

## How to Run

Keep all project files in the same directory.

Run:

```bash
python build_register.py
```

The script processes the supplied practice dataset and synthetic ownership file, performs validation checks, and generates:

`asset-register.csv`

## Validation

Six validation checks were documented:

1. Required source columns.
2. Distinct asset extraction.
3. Duplicate event IDs.
4. Missing source values.
5. Synthetic owner mapping.
6. Explicit synthetic data labelling.

All six documented checks passed.

See `validation-evidence.md` for details.

## Scope and Limitations

- This exercise uses only the supplied synthetic practice dataset.
- No production systems were accessed.
- No credentials or personal information were collected.
- Ownership information was not available in the original dataset.
- Synthetic ownership examples must not be treated as verified organizational records.
- The asset register reflects only information available in the practice dataset.

## Conclusion

The exercise successfully produced a structured asset register containing three unique lab assets, their observed services, event counts, and clearly identified synthetic ownership examples.

The processing script and supporting documentation make the workflow reproducible.

**Project:** SWYNEX Cyber Security Internship — Task 01  
**Task:** Inventory Lab Assets
