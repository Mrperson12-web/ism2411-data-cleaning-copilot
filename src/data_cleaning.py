# Load the raw sales file and return the data as a pandas DataFrame.
# This script cleans a messy sales dataset by standardizing fields,
# handling missing values, and removing invalid sales records.

import pandas as pd



# Load the raw sales file and parse its whitespace-separated fields.
# The raw file contains quoted text and inconsistent/missing values.
# Load the raw sales file while preserving missing values.
# The file is comma-separated, but contains extra spaces around fields.
def load_data(file_path: str):
    """Load the messy sales data into a pandas DataFrame."""
    df = pd.read_csv(
        file_path,
        skipinitialspace=True,
        na_values=["-"]
    )

    return df


# Standardize column names by removing whitespace and using lowercase underscores.
def clean_column_names(df):
    """Standardize column names for consistent Python use."""
    df = df.copy()

    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    return df
# Strip extra whitespace from product names and categories.
# This keeps text values consistent for analysis.
def clean_text_columns(df):
    """Remove leading and trailing whitespace from text fields."""
    df = df.copy()

    df["prodname"] = df["prodname"].str.strip()
    df["category"] = df["category"].str.strip()

    return df


# Convert price and quantity to numbers and remove missing values.
# Missing prices or quantities cannot be used reliably for sales analysis.
def handle_missing_values(df):
    """Convert numeric fields and remove rows with missing price or quantity."""
    df = df.copy()

    df["price"] = pd.to_numeric(df["price"], errors="coerce")
    df["qty"] = pd.to_numeric(df["qty"], errors="coerce")

    df = df.dropna(subset=["price", "qty"])

    return df


# Remove negative prices and quantities.
# Negative sales values are treated as data-entry errors.
def remove_invalid_rows(df):
    """Remove rows with negative prices or quantities."""
    df = df.copy()

    df = df[(df["price"] >= 0) & (df["qty"] >= 0)]

    return df


# Run the complete cleaning pipeline when this file is executed directly.
if __name__ == "__main__":
    raw_path = "data/raw/sales_data_raw.csv"
    cleaned_path = "data/processed/sales_data_clean.csv"

    df_raw = load_data(raw_path)
    df_clean = clean_column_names(df_raw)
    df_clean = clean_text_columns(df_clean)
    df_clean = handle_missing_values(df_clean)
    df_clean = remove_invalid_rows(df_clean)

    df_clean.to_csv(cleaned_path, index=False)

    print("Cleaning complete. First few rows:")
    print(df_clean.head())