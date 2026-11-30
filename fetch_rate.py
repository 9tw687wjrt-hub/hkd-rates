#!/usr/bin/env python3
"""Fetch the latest HKD exchange rates and append them to data/hkd_<code>.csv."""
import csv
import json
import pathlib
import urllib.request

# Add more currency codes here, e.g. ["JPY", "USD", "EUR"]
CURRENCIES = ["JPY"]

URL = "https://api.frankfurter.dev/v1/latest?base=HKD&symbols={symbols}"
DATA_DIR = pathlib.Path(__file__).parent / "data"


def append_rate(code, date, rate):
    path = DATA_DIR / f"hkd_{code.lower()}.csv"
    rows = []
    if path.exists():
        with path.open(newline="") as f:
            rows = list(csv.reader(f))[1:]
    if any(r[0] == date for r in rows):
        print(f"{code} {date} already recorded")
        return
    rows.append([date, rate])
    with path.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["date", f"hkd_{code.lower()}"])
        w.writerows(rows)
    print(f"{date}: 1 HKD = {rate} {code}")


def main():
    url = URL.format(symbols=",".join(CURRENCIES))
    with urllib.request.urlopen(url, timeout=30) as resp:
        payload = json.load(resp)
    DATA_DIR.mkdir(exist_ok=True)
    for code in CURRENCIES:
        append_rate(code, payload["date"], payload["rates"][code])


if __name__ == "__main__":
    main()
