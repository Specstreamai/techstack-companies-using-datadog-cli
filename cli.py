#!/usr/bin/env python3
"""Zero dependency Python CLI for Companies Using Amazon Web Services and Datadog Observability (2026 Sample) (SpecStream open sample)."""

import argparse
import csv
import json
import urllib.parse
import urllib.request
from pathlib import Path

SAMPLE_CSV = Path(__file__).resolve().parent / "sample.csv"
LIVE_PAGE = "/data/tech-stack-company-lists/companies-using-amazon-web-services-and-datadog"
FULL_DATASET_URL = "https://specstream.ai/data/tech-stack-company-lists/companies-using-amazon-web-services-and-datadog"
VERTICAL_HUB_URL = "https://specstream.ai/data/tech-stack-company-lists"


def load_local_rows() -> list[dict]:
    with SAMPLE_CSV.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def fetch_live_sample() -> dict:
    url = "https://specstream.ai/v1/data/lists/sample?page=" + urllib.parse.quote(LIVE_PAGE)
    req = urllib.request.Request(url, headers={"User-Agent": "specstream-sample-cli/1.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode("utf-8"))


def main() -> None:
    parser = argparse.ArgumentParser(description="Inspect Companies Using Amazon Web Services and Datadog Observability (2026 Sample) sample rows or query the live SpecStream API.")
    parser.add_argument("--limit", type=int, default=10, help="Number of rows to print")
    parser.add_argument("--search", type=str, default="", help="Case insensitive substring filter across all columns")
    parser.add_argument("--json", action="store_true", dest="as_json", help="Print output as JSON")
    parser.add_argument("--live", action="store_true", help="Fetch the live preview from specstream.ai")
    args = parser.parse_args()

    if args.live:
        data = fetch_live_sample()
        print(json.dumps(data, indent=2, ensure_ascii=False))
        return

    rows = load_local_rows()
    if args.search:
        q = args.search.lower()
        rows = [r for r in rows if any(q in str(v).lower() for v in r.values())]
    rows = rows[: max(1, args.limit)]

    if args.as_json:
        print(json.dumps(rows, indent=2, ensure_ascii=False))
    else:
        for i, r in enumerate(rows, 1):
            summary = " | ".join(f"{k}: {v}" for k, v in list(r.items())[:4])
            print(f"{i}. {summary}")
        print(f"\nFull verified dataset: {FULL_DATASET_URL}")
        print(f"Full vertical directory: {VERTICAL_HUB_URL}")


if __name__ == "__main__":
    main()
