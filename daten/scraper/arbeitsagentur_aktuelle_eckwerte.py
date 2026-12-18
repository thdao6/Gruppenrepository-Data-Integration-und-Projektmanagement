#!/usr/bin/env python3
"""Download the Germany CSV export for the BA "Aktuelle Eckwerte" page."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import parse_qs, unquote, urlsplit
from urllib.request import Request, urlopen


DEFAULT_PAGE_URL = (
    "https://statistik.arbeitsagentur.de/DE/Navigation/Statistiken/"
    "Fachstatistiken/Arbeitsuche-Arbeitslosigkeit-Unterbeschaeftigung/"
    "Aktuelle-Eckwerte-Nav.html?"
    "DR_Gebietsstruktur%3Dd%26Gebiete_Region%3DDeutschland%26"
    "DR_Region%3Dd%26DR_Region_d%3Dd%26mapHadSelection%3Dfalse"
)
CSV_URL = (
    "https://statistik-dr.arbeitsagentur.de/bifrontend/bids-api/"
    "ct/v1/tableFetch/csv/EckwerteTabelleALOD"
)
USER_AGENT = "BA-AktuelleEckwerteDownloader/1.0"


def _page_parameters(page_url: str) -> dict[str, str]:
    query = urlsplit(page_url).query
    # The supplied link encodes the complete query string as one value.
    if "%3d" in query.lower() and "%26" in query.lower():
        query = unquote(query)
    return {
        key: values[-1]
        for key, values in parse_qs(query, keep_blank_values=True).items()
        if values
    }


def _validate_page_url(page_url: str) -> None:
    parts = urlsplit(page_url)
    if parts.hostname != "statistik.arbeitsagentur.de" or not parts.path.endswith(
        "/Aktuelle-Eckwerte-Nav.html"
    ):
        raise ValueError("Provide the Bundesagentur für Arbeit Aktuelle-Eckwerte page URL")

    params = _page_parameters(page_url)
    structure = params.get("DR_Gebietsstruktur", "d")
    region = params.get("Gebiete_Region", "Deutschland")
    if structure != "d" or region.lower() != "deutschland":
        raise ValueError(
            "This scraper currently supports the Germany view "
            "(DR_Gebietsstruktur=d, Gebiete_Region=Deutschland)"
        )


def download_csv(page_url: str, output: Path) -> int:
    _validate_page_url(page_url)
    request = Request(
        CSV_URL,
        headers={
            "Accept": "text/csv",
            "User-Agent": USER_AGENT,
        },
    )
    try:
        with urlopen(request, timeout=60) as response:
            content_type = response.headers.get("Content-Type", "")
            data = response.read()
    except HTTPError as exc:
        details = exc.read(1000).decode("utf-8", errors="replace")
        raise RuntimeError(f"BA data service returned HTTP {exc.code}: {details}") from exc
    except URLError as exc:
        raise RuntimeError(f"Could not reach the BA data service: {exc.reason}") from exc

    if "text/csv" not in content_type.lower():
        preview = data[:250].decode("utf-8", errors="replace")
        raise RuntimeError(
            f"Expected CSV from the BA data service, got {content_type or 'unknown type'}: "
            f"{preview}"
        )
    if not data:
        raise RuntimeError("The BA data service returned an empty CSV")

    output.write_bytes(data)
    return len(data)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--url", default=DEFAULT_PAGE_URL, help="Aktuelle-Eckwerte page URL")
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("arbeitsagentur_aktuelle_eckwerte.csv"),
        help="Output CSV path (default: arbeitsagentur_aktuelle_eckwerte.csv)",
    )
    args = parser.parse_args()

    try:
        size = download_csv(args.url, args.output)
    except (ValueError, RuntimeError, OSError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    print(f"Saved {size:,} bytes to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
