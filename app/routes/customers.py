import json
from pathlib import Path

DATA_FILE = Path("app/data/customers.json")

def get_customers():
    with open(DATA_FILE, "r") as file:
        return json.load(file)