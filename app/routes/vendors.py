import json
from pathlib import Path

DATA_FILE = Path("app/data/vendors.json")

def get_vendors():
    with open(DATA_FILE, "r") as file:
        return json.load(file)