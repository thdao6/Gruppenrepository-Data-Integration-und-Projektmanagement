#!/usr/bin/env python3
"""Download Eurostat monthly unemployment observations from a chosen year onward."""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode, urlsplit
from urllib.request import Request, urlopen
from urllib.robotparser import RobotFileParser


API_ROOT = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/"
DATASET = "une_rt_m"
ROBOTS_URL = "https://ec.europa.eu/robots.txt"
USER_AGENT = "EurostatUnemploymentHistoryDownloader/1.0"
TIMEOUT_SECONDS = 60
FIELDS = (
    "period",
    "geo_code",
    "geo",
    "age_code",
    "age",
    "sex_code",
    "sex",
    "unit_code",
    "unit",
    "measure",
    "value",
    "status",
)


def _robots_allows(url: str) -> bool:
    request = Request(ROBOTS_URL, headers={"User-Agent": USER_AGENT})
    parser = RobotFileParser()
    parser.set_url(ROBOTS_URL)
    try:
        with urlopen(request, timeout=TIMEOUT_SECONDS) as response:
            parser.parse(response.read().decode("utf-8", errors="replace").splitlines())
    except HTTPError as exc:
        if exc.code != 404:
            raise RuntimeError(f"Could not read Eurostat robots.txt: HTTP {exc.code}") from exc
        parser.parse([])
    except URLError as exc:
        raise RuntimeError(f"Could not read Eurostat robots.txt: {exc.reason}") from exc
    return parser.can_fetch(USER_AGENT, url)


def _fetch_dataset(start_year: int, end_year: int) -> dict:
    params = urlencode(
        {
            "freq": "M",
            "s_adj": "SA",
            "sinceTimePeriod": f"{start_year}-01",
            "untilTimePeriod": f"{end_year}-12",
            "format": "JSON",
        }
    )
    url = f"{API_ROOT}{DATASET}?{params}"
    if not _robots_allows(url):
        raise RuntimeError(f"Eurostat robots.txt disallows this API request: {url}")

    request = Request(
        url,
        headers={"User-Agent": USER_AGENT, "Accept": "application/json"},
    )
    try:
        with urlopen(request, timeout=TIMEOUT_SECONDS) as response:
            return json.load(response)
    except HTTPError as exc:
        detail = exc.read(1000).decode("utf-8", errors="replace")
        raise RuntimeError(f"Eurostat API returned HTTP {exc.code}: {detail}") from exc
    except URLError as exc:
        raise RuntimeError(f"Could not reach the Eurostat API: {exc.reason}") from exc
    except json.JSONDecodeError as exc:
        raise RuntimeError("The Eurostat API response was not valid JSON") from exc


def _selected_measure(age: str, unit: str, sex: str) -> str | None:
    if age == "TOTAL" and unit == "PC_ACT":
        return {
            "T": "Unemployment rate",
            "M": "Unemployment rate, males",
            "F": "Unemployment rate, females",
        }.get(sex)
    if age == "TOTAL" and unit == "THS_PER" and sex == "T":
        return "Unemployed persons, total"
    if age == "Y_LT25" and unit == "PC_ACT" and sex == "T":
        return "Youth unemployment rate"
    if age == "Y_LT25" and unit == "THS_PER" and sex == "T":
        return "Unemployed persons under 25"
    return None


def _observations(payload: dict) -> list[dict[str, str]]:
    dimensions = payload.get("id", [])
    sizes = payload.get("size", [])
    dimension_info = payload.get("dimension", {})
    values = payload.get("value", {})
    statuses = payload.get("status", {})
    if not dimensions or not sizes or not values:
        raise RuntimeError("Eurostat returned no data observations")
    if len(dimensions) != len(sizes):
        raise RuntimeError("Eurostat response has mismatched dimension metadata")

    codes_by_index: list[dict[int, str]] = []
    labels: dict[str, dict[str, str]] = {}
    for dimension in dimensions:
        category = dimension_info[dimension]["category"]
        index_map = category.get("index", {})
        codes_by_index.append({int(index): code for code, index in index_map.items()})
        labels[dimension] = category.get("label", {})

    rows: list[dict[str, str]] = []
    for encoded_index, value in values.items():
        remainder = int(encoded_index)
        coordinates = [0] * len(sizes)
        for position in range(len(sizes) - 1, -1, -1):
            coordinates[position] = remainder % sizes[position]
            remainder //= sizes[position]
        if remainder:
            raise RuntimeError(f"Invalid flattened observation index: {encoded_index}")

        observation: dict[str, str] = {}
        for dimension, coordinate, index_map in zip(dimensions, coordinates, codes_by_index):
            if coordinate not in index_map:
                raise RuntimeError(f"Missing category index for {dimension}={coordinate}")
            observation[dimension] = index_map[coordinate]

        age = observation.get("age", "")
        unit = observation.get("unit", "")
        sex = observation.get("sex", "")
        measure = _selected_measure(age, unit, sex)
        if measure is None:
            continue

        geo = observation.get("geo", "")
        rows.append(
            {
                "period": observation.get("time", ""),
                "geo_code": geo,
                "geo": labels.get("geo", {}).get(geo, geo),
                "age_code": age,
                "age": labels.get("age", {}).get(age, age),
                "sex_code": sex,
                "sex": labels.get("sex", {}).get(sex, sex),
                "unit_code": unit,
                "unit": labels.get("unit", {}).get(unit, unit),
                "measure": measure,
                "value": str(value),
                "status": statuses.get(encoded_index, ""),
            }
        )
    return rows


def scrape(start_year: int, end_year: int, output: Path) -> int:
    payload = _fetch_dataset(start_year, end_year)
    rows = _observations(payload)
    if not rows:
        raise RuntimeError("No matching unemployment observations were found")
    rows.sort(key=lambda row: (row["geo_code"], row["measure"], row["period"]))
    with output.open("w", newline="", encoding="utf-8-sig") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    return len(rows)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--from-year",
        type=int,
        default=2020,
        help="First year to include (default: 2020)",
    )
    parser.add_argument(
        "--to-year",
        type=int,
        default=2025,
        help="Last year to include (default: 2025)",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("eurostat_unemployment_from_2020.csv"),
        help="Output CSV path",
    )
    args = parser.parse_args()
    if not 1960 <= args.from_year <= 2100:
        parser.error("--from-year must be between 1960 and 2100")
    if not 1960 <= args.to_year <= 2100:
        parser.error("--to-year must be between 1960 and 2100")
    if args.from_year > args.to_year:
        parser.error("--from-year cannot be later than --to-year")

    try:
        count = scrape(args.from_year, args.to_year, args.output)
    except (RuntimeError, ValueError, OSError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    print(
        f"Saved {count} observations from {args.from_year}-01 "
        f"through {args.to_year}-12 to {args.output}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
