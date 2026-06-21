import pandas as pd
from pathlib import Path

# -------------------------------
# Read Bronze Data
# -------------------------------

bronze_file = Path(
    "bronze/invoices/2026-06-21/invoices.json"
)

df = pd.read_json(bronze_file)

print("\n=== RAW DATA ===")
print(df)

# -------------------------------
# Rename Columns
# -------------------------------

df = df.rename(
    columns={
        "invoice_amt": "invoice_amount",
        "txn_date": "transaction_date"
    }
)

# -------------------------------
# Clean Currency Values
# -------------------------------
# Examples:
# ₹12000  -> 12000
# $500    -> 500
# â‚¹12000 -> 12000

df["invoice_amount"] = (
    df["invoice_amount"]
    .astype(str)
    .str.replace(r"[^\d.]", "", regex=True)
)

df["invoice_amount"] = pd.to_numeric(
    df["invoice_amount"],
    errors="coerce"
)

# -------------------------------
# Standardize Dates
# -------------------------------

df["transaction_date"] = pd.to_datetime(
    df["transaction_date"],
    dayfirst=True,
    errors="coerce"
)

df["transaction_date"] = (
    df["transaction_date"]
    .dt.strftime("%Y-%m-%d")
)

# -------------------------------
# Data Quality Checks
# -------------------------------

print("\n=== CLEANED DATA ===")
print(df)

print("\n=== DATA TYPES ===")
print(df.dtypes)

# -------------------------------
# Create Silver Folder
# -------------------------------

silver_dir = Path("silver/invoices")

silver_dir.mkdir(
    parents=True,
    exist_ok=True
)

# -------------------------------
# Save Parquet File
# -------------------------------

output_file = silver_dir / "invoices.parquet"

df.to_parquet(
    output_file,
    index=False
)

print("\n✅ Silver file created successfully!")
print(f"Saved at: {output_file}")