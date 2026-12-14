
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

SOURCE_FILE = BASE_DIR / "practice-data (2).csv"
OWNERS_FILE = BASE_DIR / "synthetic-asset-ownership.csv"
OUTPUT_FILE = BASE_DIR / "asset-register.csv"

REQUIRED_COLUMNS = {
    "event_id",
    "asset",
    "service",
    "severity",
    "event_type",
    "decision",
}

def main():
    data = pd.read_csv(SOURCE_FILE)
    owners = pd.read_csv(OWNERS_FILE)

    missing_columns = REQUIRED_COLUMNS - set(data.columns)
    if missing_columns:
        raise ValueError(
            f"Missing required columns: {sorted(missing_columns)}"
        )

    if data["asset"].isna().any():
        raise ValueError("Source contains missing asset values.")

    if data["event_id"].duplicated().any():
        raise ValueError("Duplicate event IDs detected.")

    if owners["asset_id"].duplicated().any():
        raise ValueError("Duplicate asset ownership records detected.")

    if not owners["owner_data_type"].eq(
        "SYNTHETIC EXAMPLE"
    ).all():
        raise ValueError("Ownership records must be labelled synthetic.")

    asset_ids = set(data["asset"].unique())
    owner_ids = set(owners["asset_id"])

    if asset_ids != owner_ids:
        raise ValueError(
            "Asset IDs in source and ownership files do not match."
        )

    register = (
        data.groupby("asset")
        .agg(
            event_count=("event_id", "count"),
            services=(
                "service",
                lambda values: ", ".join(sorted(values.unique()))
            ),
        )
        .reset_index()
        .rename(columns={"asset": "asset_id"})
    )

    register = register.merge(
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

    register.to_csv(OUTPUT_FILE, index=False)

    print("Asset register generated successfully.")
    print(f"Assets processed: {len(register)}")
    print(f"Output: {OUTPUT_FILE}")

if __name__ == "__main__":
    main()
