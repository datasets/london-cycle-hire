"""Build daily Santander Cycles hires in London from the London Datastore.

The Datastore API (https://data.london.gov.uk/api/dataset/number-bicycle-hires) gives the current
download URL of TfL's workbook (its file name changes every month). From its 'Data' sheet this writes:
  data/daily.csv    hires per day since 30 July 2010
  data/monthly.csv  hires per month
  data/annual.csv   hires per calendar year (current year to date)
Needs openpyxl. Run: python3 scripts/build.py [path/to/workbook.xlsx]
"""
import csv
import datetime
import io
import json
import sys
import urllib.request
from collections import Counter
from pathlib import Path

import openpyxl

ROOT = Path(__file__).resolve().parent.parent
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
API = "https://data.london.gov.uk/api/dataset/number-bicycle-hires"


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read()


def main():
    if len(sys.argv) > 1:
        raw, url = Path(sys.argv[1]).read_bytes(), sys.argv[1]
    else:
        meta = json.loads(get(API))
        url = next(r["url"] for r in meta["resources"].values() if r["url"].endswith(".xlsx"))
        raw = get(url)
    wb = openpyxl.load_workbook(io.BytesIO(raw), read_only=True, data_only=True)
    rows = list(wb["Data"].iter_rows(values_only=True))
    head = next(r for r in rows if r and r[1] == "Day")
    assert head[2] == "Number of Bicycle Hires", head
    daily = [(r[1].date(), int(r[2])) for r in rows if r and isinstance(r[1], datetime.datetime) and r[2] is not None]
    daily.sort()
    if len(daily) < 5900 or daily[0][0] != datetime.date(2010, 7, 30):
        sys.exit(f"unexpected data: {len(daily)} days from {daily[0][0] if daily else None}")
    for (a, _), (b, _) in zip(daily, daily[1:]):
        assert (b - a).days == 1, f"gap or duplicate between {a} and {b}"
    months, years = Counter(), Counter()
    for d, n in daily:
        months[d.strftime("%Y-%m")] += n
        years[d.year] += n
    out = ROOT / "data"
    with open(out / "daily.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["date", "hires"])
        w.writerows([(d.isoformat(), n) for d, n in daily])
    with open(out / "monthly.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["month", "hires"])
        w.writerows(sorted(months.items()))
    last = daily[-1][0]
    with open(out / "annual.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["year", "hires", "complete"])
        for y in sorted(years):
            w.writerow([y, years[y], not (y == 2010 or (y == last.year and last != datetime.date(y, 12, 31)))])
    print(f"{len(daily)} days, {daily[0][0]} to {last}; source {url}")


if __name__ == "__main__":
    main()
