#!/usr/bin/env python3
"""Audit value validity and coverage in the Eurostat and OECD scraper CSVs."""

from __future__ import annotations

import argparse
import csv
import sys
from collections import Counter, defaultdict
from decimal import Decimal, InvalidOperation
from pathlib import Path


EUROSTAT_FIELDS = {
    "period",
    "geo_code",
    "geo",
    "age_code",
    "sex_code",
    "unit_code",
    "measure",
    "value",
    "status",
}
OECD_FIELDS = {
    "REF_AREA",
    "REF_AREA_LABEL",
    "MEASURE",
    "UNIT_MEASURE",
    "ACTIVITY",
    "SIZE_CLASS",
    "TIME_PERIOD",
    "OBS_VALUE",
    "OBS_STATUS",
    "OBS_STATUS_2",
}
EUROSTAT_KEY = (
    "period",
    "geo_code",
    "age_code",
    "sex_code",
    "unit_code",
    "measure",
)
OECD_KEY = (
    "REF_AREA",
    "FREQ",
    "MEASURE",
    "UNIT_MEASURE",
    "ACTIVITY",
    "SIZE_CLASS",
    "TIME_PERIOD",
)


def read_csv(path: Path, required: set[str]) -> tuple[list[dict[str, str]], list[str]]:
    if not path.is_file():
        raise FileNotFoundError(f"CSV file not found: {path}")
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        fields = reader.fieldnames or []
        missing = required - set(fields)
        if missing:
            raise ValueError(f"{path} is missing required columns: {', '.join(sorted(missing))}")
        return list(reader), fields


def parse_numbers(rows: list[dict[str, str]], field: str) -> tuple[list[Decimal], int]:
    numbers: list[Decimal] = []
    invalid = 0
    for row in rows:
        raw = (row.get(field) or "").strip()
        if not raw:
            invalid += 1
            continue
        try:
            number = Decimal(raw)
        except InvalidOperation:
            invalid += 1
            continue
        if not number.is_finite():
            invalid += 1
            continue
        numbers.append(number)
    return numbers, invalid


def duplicate_count(rows: list[dict[str, str]], key_fields: tuple[str, ...]) -> int:
    counts = Counter(tuple(row.get(field, "") for field in key_fields) for row in rows)
    return sum(count - 1 for count in counts.values() if count > 1)


def format_number(value: Decimal) -> str:
    return format(value, "f")


def eurostat_report(path: Path) -> list[str]:
    rows, fields = read_csv(path, EUROSTAT_FIELDS)
    numbers, invalid = parse_numbers(rows, "value")
    periods = sorted({row["period"] for row in rows if row["period"]})
    statuses = Counter(row["status"].strip() or "(blank)" for row in rows)
    lines = [
        "## Eurostat unemployment CSV",
        "",
        f"- File: `{path}`",
        f"- Rows: **{len(rows):,}**; columns: **{len(fields)}**.",
        f"- Periods: **{len(periods)}** ({periods[0]} to {periods[-1]}).",
        f"- Geographies: **{len({row['geo_code'] for row in rows})}**.",
        f"- Blank or nonnumeric `value` cells: **{invalid}**.",
        f"- Duplicate observation keys: **{duplicate_count(rows, EUROSTAT_KEY)}**.",
        "- `value` unit interpretation: person counts are in thousands; rate measures are percentages.",
        "",
        "### Measure coverage",
        "",
        "| Measure | Rows | Geographies | Potential geo-month cells | Absent rows | Numeric range |",
        "|---|---:|---:|---:|---:|---:|",
    ]

    measures = sorted({row["measure"] for row in rows})
    for measure in measures:
        subset = [row for row in rows if row["measure"] == measure]
        geos = sorted({row["geo_code"] for row in subset})
        expected = len(geos) * len(periods)
        subset_numbers, _ = parse_numbers(subset, "value")
        value_range = (
            f"{format_number(min(subset_numbers))}–{format_number(max(subset_numbers))}"
            if subset_numbers
            else "n/a"
        )
        lines.append(
            f"| {measure} | {len(subset):,} | {len(geos)} | {expected:,} "
            f"| {expected - len(subset):,} | {value_range} |"
        )

        per_geo = Counter(row["geo_code"] for row in subset)
        short = [(geo, per_geo[geo]) for geo in geos if per_geo[geo] < len(periods)]
        if short:
            details = ", ".join(
                f"{geo} {count}/{len(periods)}" for geo, count in short
            )
            lines.append(f"  - Incomplete geo coverage for **{measure}**: {details}.")

    lines.extend(
        [
            "",
            "### Status flags",
            "",
            f"- `status` counts: {', '.join(f'{key}={value:,}' for key, value in sorted(statuses.items()))}.",
            "- Blank status fields mean no status flag was present in the CSV; they are not blank observation values.",
            "- Non-empty codes are retained as source flags and should be interpreted using Eurostat metadata.",
            "",
        ]
    )
    return lines


def oecd_report(path: Path) -> list[str]:
    rows, fields = read_csv(path, OECD_FIELDS)
    if "FREQ" not in fields:
        raise ValueError(f"{path} is missing required dimension column FREQ")
    numbers, invalid = parse_numbers(rows, "OBS_VALUE")
    years = sorted({row["TIME_PERIOD"] for row in rows if row["TIME_PERIOD"]})
    geos = sorted({row["REF_AREA"] for row in rows if row["REF_AREA"]})
    labels = {
        row["REF_AREA"]: row["REF_AREA_LABEL"]
        for row in rows
        if row["REF_AREA"] and row["REF_AREA_LABEL"]
    }
    statuses = Counter(row["OBS_STATUS"].strip() or "(blank)" for row in rows)
    status2_blank = sum(not row.get("OBS_STATUS_2", "").strip() for row in rows)
    observed = {
        (row["REF_AREA"], row["TIME_PERIOD"])
        for row in rows
        if row["REF_AREA"] and row["TIME_PERIOD"]
    }
    expected = {(geo, year) for geo in geos for year in years}
    missing = expected - observed
    by_year = Counter(row["TIME_PERIOD"] for row in rows)
    lines = [
        "## OECD Data Kitchen CSV",
        "",
        f"- File: `{path}`",
        f"- Rows: **{len(rows):,}**; columns: **{len(fields)}**.",
        f"- Years: **{len(years)}** ({years[0]} to {years[-1]}).",
        f"- Geographies: **{len(geos)}** ({len(geos) - 2} country/area entries plus EU27 and OECD aggregates, if present).",
        f"- Blank or nonnumeric `OBS_VALUE` cells: **{invalid}**.",
        f"- Duplicate observation keys: **{duplicate_count(rows, OECD_KEY)}**.",
        f"- `OBS_STATUS_2` blank: **{status2_blank:,}/{len(rows):,}** rows.",
        f"- Numeric range: **{format_number(min(numbers))}–{format_number(max(numbers))}**.",
        "",
        "### Year coverage",
        "",
        "| Year | Observations | Geographies with data | Potential geo-year pairs | Missing pairs |",
        "|---:|---:|---:|---:|---:|",
    ]
    for year in years:
        present = {geo for geo, candidate_year in observed if candidate_year == year}
        lines.append(
            f"| {year} | {by_year[year]:,} | {len(present)} | {len(geos)} "
            f"| {len(geos) - len(present)} |"
        )

    missing_by_year: dict[str, list[str]] = defaultdict(list)
    for geo, year in sorted(missing, key=lambda pair: (pair[1], pair[0])):
        missing_by_year[year].append(f"{geo} ({labels.get(geo, geo)})")
    lines.extend(["", "Missing geography/year combinations:", ""])
    if missing_by_year:
        for year in years:
            absent = missing_by_year.get(year)
            if absent:
                lines.append(f"- **{year}:** {', '.join(absent)}.")
    else:
        lines.append("- None.")

    lines.extend(
        [
            "",
            "### Status flags",
            "",
            f"- `OBS_STATUS` counts: {', '.join(f'{key}={value:,}' for key, value in sorted(statuses.items()))}.",
            "- Status codes are source metadata, not malformed numeric values; consult the OECD dataset metadata for their meanings.",
            "",
        ]
    )
    return lines


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--eurostat",
        type=Path,
        default=Path("eurostat_unemployment_from_2020.csv"),
        help="Eurostat unemployment CSV",
    )
    parser.add_argument(
        "--oecd",
        type=Path,
        default=Path("oecd_data.csv"),
        help="OECD Data Kitchen CSV",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("eurostat_oecd_audit_report.md"),
        help="Markdown report path",
    )
    args = parser.parse_args()

    try:
        lines = [
            "# Eurostat and OECD CSV audit",
            "",
            "This report checks the saved CSVs for numeric-value validity, duplicate observations, status fields, and coverage gaps.",
            "Coverage gaps are calculated as absent records from a rectangular geography-by-time grid; absent records are not automatically errors.",
            "",
        ]
        lines.extend(eurostat_report(args.eurostat))
        lines.extend(oecd_report(args.oecd))
        args.output.write_text("\n".join(lines), encoding="utf-8")
    except (OSError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    print(f"Audit report saved to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
