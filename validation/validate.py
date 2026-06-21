import pandas as pd
from pathlib import Path

invoice_file = Path(
    "silver/invoices/invoices.parquet"
)

df = pd.read_parquet(invoice_file)

errors = []

for _, row in df.iterrows():

    if row["invoice_amount"] <= 0:

        errors.append(
            {
                "invoice_id": row["invoice_id"],
                "error": "Invalid invoice amount"
            }
        )

report_df = pd.DataFrame(errors)

print(report_df)
report_path = Path(
    "reports/validation_report.csv"
)

report_df.to_csv(
    report_path,
    index=False
)

print(
    f"Validation report saved to {report_path}"
)