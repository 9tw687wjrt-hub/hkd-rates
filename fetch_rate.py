#!/usr/bin/env python3
"""Fetch the latest HKD->JPY rate and append it to data/hkd_jpy.csv."""
import csv
import json
import pathlib
import urllib.request

URL = "https://api.frankfurter.dev/v1/latest?base=HKD&symbols=JPY"
CSV_PATH = pathlib.Path(__file__).parent / "data" / "hkd_jpy.csv"


def main():
    with urllib.request.urlopen(URL, timeout=30) as resp:
        payload = json.load(resp)
    date, rate = payload["date"], payload["rates"]["JPY"]

    CSV_PATH.parent.mkdir(exist_ok=True)
    rows = []
    if CSV_PATH.exists():
        with CSV_PATH.open(newline="") as f:
            rows = list(csv.reader(f))[1:]
    if any(r[0] == date for r in rows):
        print(f"{date} already recorded")
        return
    rows.append([date, rate])
    with CSV_PATH.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["date", "hkd_jpy"])
        w.writerows(rows)
    print(f"{date}: 1 HKD = {rate} JPY")


if __name__ == "__main__":
    main()
