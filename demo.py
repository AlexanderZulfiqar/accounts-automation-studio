import csv
from datetime import date, timedelta
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DEFAULT_DAYS = 30
SUPPLIER_TERMS = {"Northstar": 60, "Harbour": DEFAULT_DAYS}
STORE_OVERRIDES = {("Riverbend Auto", "Harbour"): 45}


def main():
    with (ROOT / "sample-export.csv").open(newline="", encoding="utf-8") as source:
        rows = list(csv.DictReader(source))

    references = {row["reference"] for row in rows}
    if len(references) != len(rows):
        raise ValueError("Duplicate transaction reference. Review the source export.")

    print("Riverbend Auto | Fictional October 2026 statement | AUD")
    included = Decimal("0.00")
    held = Decimal("0.00")
    for row in rows:
        amount = Decimal(row["amount"])
        supplier = row["supplier"]
        if supplier not in SUPPLIER_TERMS:
            held += amount
            print(f'{row["reference"]} | Held for review | {amount:,.2f}')
            continue
        terms = STORE_OVERRIDES.get((row["store"], supplier), SUPPLIER_TERMS[supplier])
        due = date.fromisoformat(row["date"]) + timedelta(days=terms)
        included += amount
        print(f'{row["reference"]} | {row["description"]} | {due} | {amount:,.2f}')

    source_total = sum(Decimal(row["amount"]) for row in rows)
    if included + held != source_total:
        raise ValueError("Statement and held amounts do not reconcile to the source.")
    print(f"Statement total: {included:,.2f} | Held: {held:,.2f}")


if __name__ == "__main__":
    main()
