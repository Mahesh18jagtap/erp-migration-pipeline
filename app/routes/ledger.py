import json
from pathlib import Path

DATA_FILE = Path("app/data/ledger.json")

def get_ledger():
    with open(DATA_FILE, "r") as file:
        return json.load(file)