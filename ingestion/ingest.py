import requests
import json
from pathlib import Path
from datetime import datetime

BASE_URL = "http://127.0.0.1:8000"

ENDPOINTS = [
    "customers",
    "vendors",
    "invoices",
    "ledger"
]

today = datetime.now().strftime("%Y-%m-%d")

for endpoint in ENDPOINTS:

    response = requests.get(f"{BASE_URL}/{endpoint}")

    data = response.json()

    output_dir = Path(f"bronze/{endpoint}/{today}")
    output_dir.mkdir(parents=True, exist_ok=True)

    output_file = output_dir / f"{endpoint}.json"

    with open(output_file, "w") as file:
        json.dump(data, file, indent=4)

    print(f"Saved {endpoint}")