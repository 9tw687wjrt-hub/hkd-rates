#!/usr/bin/env python3
"""Fetch the latest HKD exchange rates and append them to CSV files in data/.

Currencies in PER_UNITS (e.g. JPY) are quoted as HKD per N units of that currency
and saved to data/<code>_hkd.csv. All other currencies are quoted as foreign units
per 1 HKD and saved to data/hkd_<code>.csv.
"""
import csv
import json
import pathlib
import urllib.request

# Add more currency codes here, e.g. ["JPY", "USD", "EUR"]
CURRENCIES = ["JPY"]
# Currencies quoted as HKD per N units of the foreign currency
PER_UNITS = {"JPY": 100}

URL = "https://api.frankfurter.dev/v1/latest?base=HKD&symbols={symbols}"
DATA_DIR = pathlib.Path(__file__).parent / "data"


def append_rate(path, column, date, value):
    rows = []
    if path.exists():
        with path.open(newline="") as f:
            rows = list(csv.reader(f))[1:]
    if any(r[0] == date for r in rows):
        print(f"{path.name}: {date} already recorded")
        return
    rows.append([date, value])
    with path.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["date", column])
        w.writerows(rows)
    print(f"{path.name}: {date} = {value}")


def main():
    url = URL.format(symbols=",".join(CURRENCIES))
    with urllib.request.urlopen(url, timeout=30) as resp:
        payload = json.load(resp)
    date = payload["date"]
    DATA_DIR.mkdir(exist_ok=True)
    for code in CURRENCIES:
        rate = payload["rates"][code]  # foreign units per 1 HKD
        low = code.lower()
        if code in PER_UNITS:
            n = PER_UNITS[code]
            append_rate(DATA_DIR / f"{low}_hkd.csv", f"hkd_per_{n}_{low}", date, round(n / rate, 4))
        else:
            append_rate(DATA_DIR / f"hkd_{low}.csv", f"{low}_per_hkd", date, rate)


if __name__ == "__main__":
    main()
