"""Create a synthetic 2024 transaction file. No real account data is used.

Symbols are drawn at random from data/symbols.csv. A small share of rows gets a
made-up symbol, so the ETL step has unmatched records to handle.
"""

import csv
import random
from datetime import datetime, timedelta

SEED = 2024
N_ROWS = 2000
N_SYMBOLS = 120
UNKNOWN_SHARE = 0.03
OUTPUT = "data/transactions_synthetic.csv"


def main():
    rng = random.Random(SEED)
    with open("data/symbols.csv", encoding="utf-8-sig", newline="") as f:
        symbols = [row["symbol"] for row in csv.DictReader(f, delimiter=";")]
    traded = rng.sample(symbols, N_SYMBOLS)

    start = datetime(2024, 1, 1)
    trading_days = [d for d in (start + timedelta(days=i) for i in range(366)) if d.weekday() < 5]

    rows = []
    for _ in range(N_ROWS):
        when = rng.choice(trading_days) + timedelta(hours=9, seconds=rng.randrange(8 * 3600))
        kind = rng.choices(["BUY", "SELL", "DIVIDEND"], weights=[48, 47, 5])[0]
        unknown = rng.random() < UNKNOWN_SHARE
        symbol = f"UNKNOWN{rng.randint(1, 5)}" if unknown else rng.choice(traded)
        rows.append((when, kind, symbol, rng.randint(1, 100)))
    rows.sort()

    with open(OUTPUT, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, delimiter=";")
        writer.writerow(["IDTransaction", "Date", "TransactionType", "Symbol", "Unit"])
        for i, (when, kind, symbol, unit) in enumerate(rows, start=1):
            writer.writerow([i, when.strftime("%d/%m/%Y %H:%M:%S"), kind, symbol, unit])
    print(f"Wrote {len(rows)} synthetic transactions to {OUTPUT}")


if __name__ == "__main__":
    main()
