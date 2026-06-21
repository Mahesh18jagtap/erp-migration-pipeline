import json
from pathlib import Path

DATA_FILE = Path("app/data/invoices.json")

def get_invoices():
    with open(DATA_FILE, "r") as file:
        return json.load(file)