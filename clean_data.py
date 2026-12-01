"""
Palmer Penguins: data cleaning script
Downloads the public CSV, checks data quality, cleans missing values and types,
and writes a cleaned CSV to data/processed/.
"""
from pathlib import Path
import pandas as pd

DATA_URL = "https://raw.githubusercontent.com/allisonhorst/palmerpenguins/main/inst/extdata/penguins.csv"
PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = PROJECT_ROOT / "data" / "raw"
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"


def clean_penguins():
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    raw_path = RAW_DIR / "penguins.csv"
    if not raw_path.exists():
        print("Downloading Palmer Penguins dataset...")
        df = pd.read_csv(DATA_URL)
        df.to_csv(raw_path, index=False)
    else:
        df = pd.read_csv(raw_path)

    print("\n--- Original dataset ---")
    print("Shape:", df.shape)
    print("\nMissing values per column:")
    print(df.isna().sum())
    print("\nOriginal data types:")
    print(df.dtypes)

    numeric_cols = [
        "bill_length_mm", "bill_depth_mm",
        "flipper_length_mm", "body_mass_g"
    ]
    categorical_cols = ["species", "island", "sex"]

    # Remove records with no physical measurements at all.
    all_measurements_missing = df[numeric_cols].isna().all(axis=1)
    removed_rows = int(all_measurements_missing.sum())
    df = df.loc[~all_measurements_missing].copy()

    # Convert measurement columns to numeric; invalid strings become missing.
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Fill numeric gaps with the median for the same species.
    # If a species has no available value, use the overall median.
    for col in numeric_cols:
        species_medians = df.groupby("species", observed=True)[col].transform("median")
        df[col] = df[col].fillna(species_medians)
        df[col] = df[col].fillna(df[col].median())

    # Fill missing category values with the most frequent category (mode).
    for col in categorical_cols:
        df[col] = df[col].astype("string").str.strip()
        mode_values = df[col].mode(dropna=True)
        if not mode_values.empty:
            df[col] = df[col].fillna(mode_values.iloc[0])

    # Explicit, useful data types.
    for col in categorical_cols:
        df[col] = df[col].astype("category")
    df["year"] = pd.to_numeric(df["year"], errors="coerce").astype("Int64")

    # Basic validation before saving.
    assert df.isna().sum().sum() == 0, "Missing values remain after cleaning."
    assert df["species"].nunique() == 3, "Unexpected species categories found."

    output_path = PROCESSED_DIR / "penguins_cleaned.csv"
    df.to_csv(output_path, index=False)

    print("\n--- Cleaning summary ---")
    print("Rows removed (all four measurements missing):", removed_rows)
    print("Cleaned shape:", df.shape)
    print("\nRemaining missing values:")
    print(df.isna().sum())
    print("\nCleaned data types:")
    print(df.dtypes)
    print("\nSpecies counts:")
    print(df["species"].value_counts())
    print(f"\nCleaned file saved to: {output_path}")
    return df


if __name__ == "__main__":
    clean_penguins()
