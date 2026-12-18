#!/usr/bin/env python3
"""Convert monthly Eurostat unemployment observations to annual averages."""

from __future__ import annotations

import argparse
import csv
import re
import sys
from collections import defaultdict
from decimal import Decimal, InvalidOperation
from pathlib import Path


SCRIPT_DIR = Path(__file__).resolve().parent
DEFAULT_INPUT = SCRIPT_DIR / "eurostat_unemployment_from_2020.csv"
DEFAULT_OUTPUT = SCRIPT_DIR / "eurostat_unemployment_annual_averages_2020_2025.csv"
GROUP_FIELDS = (
    "geo_code",
    "geo",
    "age_code",
    "age",
    "sex_code",
    "sex",
    "unit_code",
    "unit",
    "measure",
)
OUTPUT_FIELDS = (
    "year",
    *GROUP_FIELDS,
    "mean_monthly_value",
    "months_in_average",
    "periods_in_average",
    "source_status_flags",
)
PERIOD_PATTERN = re.compile(r"^\d{4}-(0[1-9]|1[0-2])$")


def _read_monthly_csv(path: Path) -> tuple[list[dict[str, str]], str]:
    with path.open("r", encoding="utf-8-sig", newline="") as source:
        sample = source.read(8192)
    if not sample:
        raise ValueError(f"Input CSV is empty: {path}")
    try:
        delimiter = csv.Sniffer().sniff(sample, delimiters=",;\t|").delimiter
    except csv.Error as exc:
        raise ValueError(f"Could not determine CSV delimiter in {path}") from exc

    with path.open("r", encoding="utf-8-sig", newline="") as source:
        reader = csv.DictReader(source, delimiter=delimiter)
        required = {"period", "value", *GROUP_FIELDS, "status"}
        missing = required - set(reader.fieldnames or [])
        if missing:
            raise ValueError(f"Input is missing columns: {', '.join(sorted(missing))}")
        return list(reader), delimiter


def _annual_averages(
    rows: list[dict[str, str]], start_year: int, end_year: int
) -> list[dict[str, str]]:
    grouped: dict[tuple[str, ...], list[tuple[str, Decimal, str]]] = defaultdict(list)

    for line_number, row in enumerate(rows, start=2):
        period = (row.get("period") or "").strip()
        if not PERIOD_PATTERN.fullmatch(period):
            raise ValueError(f"Invalid period on CSV row {line_number}: {period!r}")
        year = int(period[:4])
        if not start_year <= year <= end_year:
            continue

        raw_value = (row.get("value") or "").strip()
        try:
            value = Decimal(raw_value)
        except InvalidOperation as exc:
            raise ValueError(
                f"Invalid numeric value on CSV row {line_number}: {raw_value!r}"
            ) from exc
        if not value.is_finite():
            raise ValueError(f"Non-finite value on CSV row {line_number}: {raw_value!r}")

        key = (str(year), *(row[field].strip() for field in GROUP_FIELDS))
        grouped[key].append((period, value, (row.get("status") or "").strip()))

    output: list[dict[str, str]] = []
    for key, observations in sorted(grouped.items()):
        year, *dimension_values = key
        periods = sorted(period for period, _, _ in observations)
        average = sum((value for _, value, _ in observations), Decimal(0)) / len(observations)
        statuses = sorted({status for _, _, status in observations if status})
        record = dict(zip(("year", *GROUP_FIELDS), (year, *dimension_values)))
        record.update(
            {
                "mean_monthly_value": format(average.normalize(), "f"),
                "months_in_average": str(len(observations)),
                "periods_in_average": ",".join(periods),
                "source_status_flags": ",".join(statuses),
            }
        )
        output.append(record)
    return output


def convert(input_path: Path, output_path: Path, start_year: int, end_year: int) -> int:
    rows, _ = _read_monthly_csv(input_path)
    annual_rows = _annual_averages(rows, start_year, end_year)
    if not annual_rows:
        raise ValueError(f"No observations found for {start_year}–{end_year}")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8-sig", newline="") as destination:
        writer = csv.DictWriter(destination, fieldnames=OUTPUT_FIELDS)
        writer.writeheader()
        writer.writerows(annual_rows)
    return len(annual_rows)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT, help="Monthly source CSV")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT, help="Annual averages CSV")
    parser.add_argument("--from-year", type=int, default=2020, help="First year to include")
    parser.add_argument("--to-year", type=int, default=2025, help="Last year to include")
    args = parser.parse_args()
    if args.from_year > args.to_year:
        parser.error("--from-year cannot be later than --to-year")

    try:
        count = convert(args.input, args.output, args.from_year, args.to_year)
    except (OSError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    print(
        f"Saved {count} annual averages for {args.from_year}–{args.to_year} "
        f"to {args.output}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
