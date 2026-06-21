import pandas as pd
import requests
from pathlib import Path

gold_file = Path(
    "gold/invoices/quickbooks_invoices.parquet"
)

df = pd.read_parquet(gold_file)

for _, row in df.iterrows():

    payload = row.to_dict()

    response = requests.post(
        "http://127.0.0.1:8000/quickbooks/invoices",
        json=payload
    )

    print(response.json())

print("Load completed")