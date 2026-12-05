from pathlib import Path
import pandas as pd

# Project root = parent directory of src/
ROOT = Path(__file__).resolve().parents[1]
RAW_FILE = ROOT / "data" / "raw" / "stay_listings.csv"
OUTPUT_FILE = ROOT / "data" / "cleaned" / "stay_listings_cleaned.csv"

def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Apply conservative cleaning and validation to the Airbnb listings data."""
    df = df.copy()

    # Normalize text identifiers and categorical columns.
    df["listing_id"] = df["listing_id"].astype("string").str.strip()
    df["city"] = df["city"].astype("category")
    df["property_type"] = df["property_type"].astype("category")

    # Store binary flags using a compact integer type.
    for column in ["superhost", "instant_book", "high_demand"]:
        df[column] = df[column].astype("int8")

    return df

def validate_data(df: pd.DataFrame) -> None:
    """Stop the pipeline if important quality checks fail."""
    if df.isna().any().any():
        raise ValueError("Missing values found.")
    if df.duplicated().any():
        raise ValueError("Duplicate rows found.")
    if df["listing_id"].duplicated().any():
        raise ValueError("Duplicate listing IDs found.")
    if not df["host_response_rate"].between(0, 100).all():
        raise ValueError("host_response_rate must be between 0 and 100.")
    if not df["review_score"].between(0, 5).all():
        raise ValueError("review_score must be between 0 and 5.")
    if not df["occupancy_rate_pct"].between(0, 100).all():
        raise ValueError("occupancy_rate_pct must be between 0 and 100.")
    for column in ["superhost", "instant_book", "high_demand"]:
        if not set(df[column].unique()).issubset({0, 1}):
            raise ValueError(f"{column} must contain only 0 and 1.")

if __name__ == "__main__":
    original = pd.read_csv(RAW_FILE)
    cleaned = clean_data(original)
    validate_data(cleaned)

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    cleaned.to_csv(OUTPUT_FILE, index=False)

    print(f"Original shape: {original.shape}")
    print(f"Cleaned shape:  {cleaned.shape}")
    print(f"Missing values: {cleaned.isna().sum().sum()}")
    print(f"Duplicate rows: {cleaned.duplicated().sum()}")
    print(f"Saved to: {OUTPUT_FILE.relative_to(ROOT)}")
