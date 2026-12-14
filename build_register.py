import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

SOURCE_FILE = BASE_DIR / "practice-data.csv"
OWNERS_FILE = BASE_DIR / "synthetic-asset-ownership.csv"
OUTPUT_FILE = BASE_DIR / "asset-register.csv"

REQUIRED_SOURCE_COLUMNS = {
    "event_id",
    "asset",
    "service",
    "severity",
    "event_type",
    "decision",
}
REQUIRED_OWNER_COLUMNS = {"asset_id", "owner", "owner_data_type"}


def main():
    data = pd.read_csv(SOURCE_FILE)
    owners = pd.read_csv(OWNERS_FILE)

    missing_columns = REQUIRED_SOURCE_COLUMNS - set(data.columns)
    if missing_columns:
        raise ValueError(
            f"Missing required source columns: {sorted(missing_columns)}"
        )

    missing_owner_columns = REQUIRED_OWNER_COLUMNS - set(owners.columns)
    if missing_owner_columns:
        raise ValueError(
            f"Missing required ownership columns: {sorted(missing_owner_columns)}"
        )

    # V-01: Confirm the source contains all required columns.
    print("V-01 PASS: Required source columns are present.")

    # V-02: Check for missing values in required source and owner fields.
    if data[list(REQUIRED_SOURCE_COLUMNS)].isna().any().any():
        raise ValueError("Missing values found in required source fields.")
    if owners[list(REQUIRED_OWNER_COLUMNS)].isna().any().any():
        raise ValueError("Missing values found in required ownership fields.")
    print("V-02 PASS: No missing values in required fields.")

    # V-03: Event IDs must be unique.
    if data["event_id"].duplicated().any():
        raise ValueError("Duplicate event IDs detected.")
    print("V-03 PASS: Event IDs are unique.")

    # V-04: Extract and count the unique assets.
    asset_summary = (
        data.groupby("asset")
        .agg(
            related_event_count=("event_id", "count"),
            services_observed=(
                "service",
                lambda values: "; ".join(sorted(values.unique()))
            ),
        )
        .reset_index()
        .rename(columns={"asset": "asset_id"})
    )
    if asset_summary["asset_id"].duplicated().any():
        raise ValueError("Duplicate asset IDs found in the asset summary.")
    print(
        f"V-04 PASS: Identified {len(asset_summary)} unique assets "
        "and summarized their events and services."
    )

    # V-05: Each asset must have exactly one matching ownership example.
    if owners["asset_id"].duplicated().any():
        raise ValueError("Duplicate asset ownership records detected.")
    if set(asset_summary["asset_id"]) != set(owners["asset_id"]):
        raise ValueError(
            "Asset IDs in source and ownership files do not match."
        )
    print("V-05 PASS: Ownership examples match assets one-to-one.")

    # V-06: Every supplemental owner must be clearly labelled synthetic.
    if not owners["owner_data_type"].eq("SYNTHETIC EXAMPLE").all():
        raise ValueError(
            "Every supplemental ownership record must be labelled "
            "'SYNTHETIC EXAMPLE'."
        )
    print("V-06 PASS: All supplemental ownership records are labelled synthetic.")

    register = asset_summary.merge(
        owners,
        on="asset_id",
        how="left",
        validate="one_to_one",
    )

    register["ownership_status"] = (
        "Synthetic owner example - not verified"
    )
    register["asset_id_source"] = "Supplied practice-data.csv"
    register["owner_source"] = "synthetic-asset-ownership.csv"

    # Keep the output schema consistent with the committed asset register.
    register = register[
        [
            "asset_id",
            "owner",
            "owner_data_type",
            "ownership_status",
            "related_event_count",
            "services_observed",
            "asset_id_source",
            "owner_source",
        ]
    ]

    register.to_csv(OUTPUT_FILE, index=False)

    print("\nAsset register generated successfully.")
    print(f"Assets processed: {len(register)}")
    print(f"Output: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
