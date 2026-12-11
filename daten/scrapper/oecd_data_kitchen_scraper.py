#!/usr/bin/env python3
"""Download the data selected by an OECD Data Kitchen explorer URL as CSV."""

from __future__ import annotations

import argparse
import csv
import json
import sys
from datetime import datetime
from pathlib import Path
from urllib.error import HTTPError, URLError

from urllib.parse import parse_qs, quote, urlsplit
from urllib.request import Request, urlopen


DEFAULT_URL = (
    "https://goingdigital.oecd.org/datakitchen/#/explorer/5/ict/indicator/"
    "explore/en?mainCubeId=OECD.STI.DEP%2FDSD_ICT_B%40DF_BUSINESSES"
    "&mainIndId=G14_B&mainBreakdowns=ACTIVITY%3A_T.SIZE_CLASS%3AS_GE10"
    "&pairBreakdowns=GEO_AREA%3A_Z.AGE%3AY16T74.SEX%3A_T."
    "EDUCATION_LEVEL%3A_T.INCOME_GROUP%3A_T.EMP_STATUS%3A_T"
    "&sizeBreakdowns=GEO_AREA%3A_Z.AGE%3AY16T74.SEX%3A_T."
    "EDUCATION_LEVEL%3A_T.INCOME_GROUP%3A_T.EMP_STATUS%3A_T"
    "&lollipop=ACTIVITY&time=1577833200360.1735686000360"
    "&chart=heatmap&fontSize=12&palette=normal&lastDates=true"
    "&timeScale=A&mainUnit=PT_ENT&pairUnit=PT_POP&sizeUnit=PT_POP"
    "&utRange=true"
)

API_ROOT = "https://sdmx.oecd.org"
# Dimension order for OECD.STI.DEP/DSD_ICT_B@DF_BUSINESSES.
DIMENSIONS = (
    "REF_AREA",
    "FREQ",
    "MEASURE",
    "UNIT_MEASURE",
    "ACTIVITY",
    "SIZE_CLASS",
    "TIME_PERIOD",
)


def _route_params(url: str) -> dict[str, str]:
    fragment = urlsplit(url).fragment
    _, separator, query = fragment.partition("?")
    if not separator:
        raise ValueError("The URL must include explorer query parameters after '#'")
    return {key: values[-1] for key, values in parse_qs(query).items() if values}


def _selected_breakdowns(value: str) -> dict[str, str]:
    result: dict[str, str] = {}
    for selection in value.split("."):
        if not selection:
            continue
        dimension, separator, code = selection.partition(":")
        if not separator or not dimension or not code:
            raise ValueError(f"Invalid breakdown selection: {selection!r}")
        result[dimension] = code.replace(" ", "+")
    return result


def _period_bounds(params: dict[str, str]) -> tuple[int | None, int | None]:
    values = params.get("time", "").split(".")
    try:
        timestamps = [int(value) for value in values if value]
    except ValueError as exc:
        raise ValueError("The URL's 'time' parameter must contain epoch milliseconds") from exc
    if len(timestamps) < 2:
        return None, None

    # Data Kitchen stores the browser's local midnight as epoch milliseconds.
    start = datetime.fromtimestamp(min(timestamps) / 1000).date()
    end = datetime.fromtimestamp(max(timestamps) / 1000).date()
    start_year = start.year
    end_year = end.year - (1 if (end.month, end.day) == (1, 1) else 0)
    return start_year, end_year


def _request_data(url: str) -> dict:
    params = _route_params(url)
    cube_id = params.get("mainCubeId")
    indicator = params.get("mainIndId")
    if not cube_id or "/" not in cube_id or not indicator:
        raise ValueError("The URL must contain mainCubeId and mainIndId")

    filters = {"MEASURE": indicator}
    if params.get("mainUnit"):
        filters["UNIT_MEASURE"] = params["mainUnit"]
    filters.update(_selected_breakdowns(params.get("mainBreakdowns", "")))

    unknown_dimensions = set(filters) - set(DIMENSIONS)
    if unknown_dimensions:
        raise ValueError(
            "This scraper is configured for the businesses ICT dataset; "
            f"unsupported dimensions: {', '.join(sorted(unknown_dimensions))}"
        )

    key = ".".join(quote(filters.get(dimension, ""), safe="+") for dimension in DIMENSIONS)
    source_and_flow = cube_id.replace("/", ",", 1)
    api_url = (
        f"{API_ROOT}/public/rest/data/{quote(source_and_flow, safe=',@')}/"
        f"{key}/latest?dimensionAtObservation=AllDimensions"
    )
    start_year, end_year = _period_bounds(params)
    if start_year is not None and end_year is not None:
        api_url += f"&startPeriod={start_year}&endPeriod={end_year}"

    request = Request(
        api_url,
        headers={
            "Accept": "application/vnd.sdmx.data+json; charset=utf-8; version=2",
            "User-Agent": "OECD-Data-Kitchen-CSV-downloader/1.0",
        },
    )
    try:
        with urlopen(request, timeout=60) as response:
            return json.load(response)
    except HTTPError as exc:
        body = exc.read(1000).decode("utf-8", errors="replace")
        raise RuntimeError(f"OECD API returned HTTP {exc.code}: {body}") from exc
    except URLError as exc:
        raise RuntimeError(f"Could not reach the OECD API: {exc.reason}") from exc
    except json.JSONDecodeError as exc:
        raise RuntimeError("The OECD API response was not valid JSON") from exc


def _flatten_response(payload: dict) -> tuple[list[str], list[dict[str, object]]]:
    data = payload.get("data", {})
    structures = data.get("structures", [])
    datasets = data.get("dataSets", [])
    if not structures or not datasets:
        raise RuntimeError("The OECD API response did not contain a data structure")

    structure = structures[0]
    dimensions = structure.get("dimensions", {}).get("observation", [])
    attributes = structure.get("attributes", {}).get("observation", [])
    observations = datasets[0].get("observations", {})
    if not observations:
        raise RuntimeError("No observations returned; check the indicator, filters, and date range")

    def label(item: dict) -> str:
        names = item.get("names", {})
        return names.get("en") or item.get("name") or item["id"]

    columns = [dimension["id"] for dimension in dimensions]
    columns.extend(f"{dimension['id']}_LABEL" for dimension in dimensions)
    columns.append("OBS_VALUE")
    columns.extend(attribute["id"] for attribute in attributes)

    rows: list[dict[str, object]] = []
    for key, encoded_observation in observations.items():
        indexes = [int(index) for index in key.split(":")]
        if len(indexes) != len(dimensions):
            raise RuntimeError(f"Unexpected observation key shape: {key!r}")

        row: dict[str, object] = {}
        for dimension, index in zip(dimensions, indexes):
            values = dimension.get("values") or []
            if index >= len(values):
                raise RuntimeError(f"Invalid {dimension['id']} index in observation {key!r}")
            value = values[index]
            row[dimension["id"]] = value["id"]
            row[f"{dimension['id']}_LABEL"] = label(value)

        row["OBS_VALUE"] = encoded_observation[0]
        for index, attribute in enumerate(attributes, start=1):
            value_index = encoded_observation[index] if index < len(encoded_observation) else None
            values = attribute.get("values") or []
            row[attribute["id"]] = (
                values[value_index]["id"]
                if isinstance(value_index, int) and value_index < len(values)
                else ""
            )
        rows.append(row)
    return columns, rows


def scrape(url: str, output: Path) -> int:
    payload = _request_data(url)
    columns, rows = _flatten_response(payload)
    with output.open("w", newline="", encoding="utf-8-sig") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=columns, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)
    return len(rows)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--url", default=DEFAULT_URL, help="OECD Data Kitchen explorer URL")
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("oecd_data.csv"),
        help="CSV output path (default: oecd_data.csv)",
    )
    args = parser.parse_args()

    try:
        count = scrape(args.url, args.output)
    except (ValueError, RuntimeError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    print(f"Saved {count} observations to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
