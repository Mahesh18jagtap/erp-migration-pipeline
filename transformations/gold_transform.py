import pandas as pd
from pathlib import Path

silver_file = Path(
    "silver/invoices/invoices.parquet"
)

df = pd.read_parquet(silver_file)

gold_df = df.rename(
    columns={
        "invoice_id": "DocNumber",
        "cust_id": "CustomerRef",
        "invoice_amount": "Amount",
        "transaction_date": "TxnDate"
    }
)

gold_dir = Path("gold/invoices")
gold_dir.mkdir(
    parents=True,
    exist_ok=True
)

output_file = (
    gold_dir / "quickbooks_invoices.parquet"
)

gold_df.to_parquet(
    output_file,
    index=False
)

print("Gold layer created successfully")
print(gold_df.head())