# Validation Evidence — Task 01: Inventory Lab Assets

## 1. Purpose

This document records the validation checks implemented in `build_register.py` for the supplied practice dataset and the supplemental synthetic ownership examples.

## 2. Validation Results

| Test ID | Validation Case | Expected Result | Observed Result | Status |
|---|---|---|---|---|
| V-01 | Required input columns | All six source columns and all three ownership columns exist | All required columns are present in both input files | PASS |
| V-02 | Missing values | No missing values in any required source or ownership field | No missing values detected in required fields | PASS |
| V-03 | Duplicate event IDs | Every event ID is unique | No duplicate event IDs detected | PASS |
| V-04 | Asset extraction and summary | Three unique assets with correct event counts and observed services | LAB-01: 8; LAB-02: 10; LAB-03: 6 | PASS |
| V-05 | Ownership mapping | Each source asset has exactly one matching supplemental ownership record; no duplicate owner asset IDs | All three assets matched one-to-one | PASS |
| V-06 | Synthetic ownership labelling | Every supplemental owner record is labelled `SYNTHETIC EXAMPLE` | All three supplemental records carry the required label | PASS |

## 3. Dataset Summary

- Total source records: 24
- Unique assets: 3
- LAB-01 records: 8
- LAB-02 records: 10
- LAB-03 records: 6

## 4. How to Reproduce the Checks

Install the dependency:

```bash
pip install -r requirements.txt
```

Run the validation and register-generation script:

```bash
python build_register.py
```

The script prints a PASS message for each check. It stops with an error if a required validation fails and writes `asset-register.csv` only after the checks and ownership merge succeed.

## 5. Evidence and Limitations

The observed results above describe the supplied practice dataset and the supplemental ownership example file in this repository.

The original dataset does not contain ownership information. The three ownership names are synthetic examples created for this exercise. They are not verified SWYNEX owners and must not be represented as actual organizational records.

No production systems were accessed, and no credentials or personal information were used.

## 6. Conclusion

All six documented validation checks pass for the current project inputs. The generated register records the three identified lab assets, their event counts and observed services, while clearly distinguishing synthetic ownership examples from source data.
