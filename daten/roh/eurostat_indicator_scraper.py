#!/usr/bin/env python3
"""Scrape the published tables from a Eurostat euro-indicator article."""

from __future__ import annotations

import argparse
import csv
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import Request, urlopen
from urllib.robotparser import RobotFileParser


DEFAULT_URL = "https://ec.europa.eu/eurostat/web/products-euro-indicators/w/3-04032026-ap"
USER_AGENT = "EurostatIndicatorTableScraper/1.0"
TIMEOUT_SECONDS = 45
CSV_FIELDS = (
    "page_url",
    "release_date",
    "reference_period",
    "article_title",
    "table_id",
    "table_title",
    "geo",
    "series",
    "unit",
    "period",
    "value",
)


class ArticleParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.tables: list[dict[str, object]] = []
        self._table: dict[str, object] | None = None
        self._row: list[dict[str, object]] | None = None
        self._cell: dict[str, object] | None = None
        self._capture: dict[str, object] | None = None
        self.title = ""
        self.article_title = ""
        self.description = ""
        self.release_meta: list[str] = []
        self.reference_period = ""

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attributes = dict(attrs)
        classes = attributes.get("class", "") or ""

        if tag == "meta":
            prop = (attributes.get("property") or attributes.get("name") or "").lower()
            if prop in {"og:description", "description"}:
                self.description = attributes.get("content", "") or self.description
        elif tag in {"title", "h1"}:
            self._capture = {"tag": tag, "text": []}
        elif tag == "span" and "ecl-page-header__meta-item" in classes:
            self._capture = {"tag": tag, "kind": "release_meta", "text": []}
        elif tag == "span" and "ecl-label" in classes and not self.reference_period:
            self._capture = {"tag": tag, "kind": "reference_period", "text": []}

        if tag == "table" and attributes.get("data-variable"):
            self._table = {"id": attributes["data-variable"], "rows": []}
        elif self._table is not None and tag == "tr":
            self._row = []
        elif self._table is not None and self._row is not None and tag in {"th", "td"}:
            self._cell = {
                "tag": tag,
                "class": classes,
                "text": [],
                "colspan": self._span(attributes.get("colspan")),
                "rowspan": self._span(attributes.get("rowspan")),
            }
        elif self._cell is not None and tag == "br":
            self._cell["text"].append(" ")

    def handle_data(self, data: str) -> None:
        if self._capture is not None:
            self._capture["text"].append(data)
        if self._cell is not None:
            self._cell["text"].append(data)

    def handle_endtag(self, tag: str) -> None:
        if self._capture is not None and tag == self._capture["tag"]:
            text = self._clean(self._capture["text"])
            kind = self._capture.get("kind")
            if self._capture["tag"] == "title":
                self.title = text
            elif self._capture["tag"] == "h1":
                self.article_title = text
            elif kind == "release_meta" and text:
                self.release_meta.append(text)
            elif kind == "reference_period":
                self.reference_period = text
            self._capture = None

        if tag in {"th", "td"} and self._cell is not None and self._row is not None:
            self._cell["text"] = self._clean(self._cell["text"])
            self._row.append(self._cell)
            self._cell = None
        elif tag == "tr" and self._table is not None and self._row is not None:
            self._table["rows"].append(self._row)
            self._row = None
        elif tag == "table" and self._table is not None:
            self.tables.append(self._table)
            self._table = None

    @staticmethod
    def _span(value: str | None) -> int:
        try:
            return max(1, int(value or "1"))
        except ValueError:
            return 1

    @staticmethod
    def _clean(parts: object) -> str:
        return " ".join(" ".join(parts).split())


def _read_page(url: str) -> str:
    parts = urlsplit(url)
    if parts.scheme != "https" or parts.hostname != "ec.europa.eu":
        raise ValueError("Use an HTTPS Eurostat article URL on ec.europa.eu")

    robots_url = f"{parts.scheme}://{parts.netloc}/robots.txt"
    robots_request = Request(robots_url, headers={"User-Agent": USER_AGENT})
    robots = RobotFileParser()
    robots.set_url(robots_url)
    try:
        with urlopen(robots_request, timeout=TIMEOUT_SECONDS) as response:
            robots.parse(response.read().decode("utf-8", errors="replace").splitlines())
    except HTTPError as exc:
        if exc.code != 404:
            raise RuntimeError(f"Could not read Eurostat robots.txt: HTTP {exc.code}") from exc
        robots.parse([])
    except URLError as exc:
        raise RuntimeError(f"Could not read Eurostat robots.txt: {exc.reason}") from exc

    if not robots.can_fetch(USER_AGENT, url):
        raise RuntimeError(f"Eurostat robots.txt disallows this page: {url}")

    request = Request(url, headers={"User-Agent": USER_AGENT, "Accept": "text/html"})
    try:
        with urlopen(request, timeout=TIMEOUT_SECONDS) as response:
            encoding = response.headers.get_content_charset() or "utf-8"
            return response.read().decode(encoding, errors="replace")
    except HTTPError as exc:
        raise RuntimeError(f"Eurostat returned HTTP {exc.code} for the article") from exc
    except URLError as exc:
        raise RuntimeError(f"Could not reach Eurostat: {exc.reason}") from exc


def _expand(cells: list[dict[str, object]]) -> list[str]:
    expanded: list[str] = []
    for cell in cells:
        expanded.extend([cell["text"]] * int(cell["colspan"]))
    return expanded


def _table_records(
    table: dict[str, object],
    page_url: str,
    release_date: str,
    reference_period: str,
    article_title: str,
) -> list[dict[str, str]]:
    rows = table["rows"]
    table_id = str(table["id"])
    title = ""
    header_rows: list[list[dict[str, object]]] = []
    data_rows: list[list[dict[str, object]]] = []
    found_data = False

    for row in rows:
        if not found_data and any(
            cell["tag"] == "td" for cell in row
        ):
            found_data = True
        if found_data:
            data_rows.append(row)
        elif not title and any("title" in str(cell["class"]).split() for cell in row):
            title = " ".join(cell["text"] for cell in row if cell["text"]).strip()
        else:
            header_rows.append(row)

    if not title:
        title = table_id
    if len(header_rows) < 2:
        raise RuntimeError(f"Table {table_id} did not contain two header rows")

    group_headers = _expand(header_rows[0])
    period_headers = _expand(header_rows[1])
    if len(period_headers) == len(group_headers) - 1:
        period_headers.insert(0, "")

    records: list[dict[str, str]] = []
    for row in data_rows:
        values = _expand(row)
        if len(values) < 2:
            continue
        geo = values[0]
        for column, value in enumerate(values[1:], start=1):
            if not value:
                continue
            series = group_headers[column] if column < len(group_headers) else ""
            period = period_headers[column] if column < len(period_headers) else ""
            unit = ""
            if "rate" in series.lower() or "(%)" in series:
                unit = "%"
            elif "persons" in series.lower():
                unit = "thousand persons"
            elif series.lower() in {"males", "females"} and "(%)" in title:
                unit = "%"
            records.append(
                {
                    "page_url": page_url,
                    "release_date": release_date,
                    "reference_period": reference_period,
                    "article_title": article_title,
                    "table_id": table_id,
                    "table_title": title,
                    "geo": geo,
                    "series": series or title,
                    "unit": unit,
                    "period": period,
                    "value": value,
                }
            )
    return records


def scrape(url: str, output: Path) -> int:
    parser = ArticleParser()
    parser.feed(_read_page(url))
    parser.close()

    if not parser.article_title:
        raise RuntimeError("Could not find the article title in the page")
    if not parser.tables:
        raise RuntimeError("No published data tables found on the page")

    release_date = parser.release_meta[1] if len(parser.release_meta) > 1 else ""
    records: list[dict[str, str]] = []
    for table in parser.tables:
        records.extend(
            _table_records(
                table,
                url,
                release_date,
                parser.reference_period,
                parser.article_title,
            )
        )
    if not records:
        raise RuntimeError("The page contained tables, but no data rows were extracted")

    with output.open("w", newline="", encoding="utf-8-sig") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=CSV_FIELDS)
        writer.writeheader()
        writer.writerows(records)
    return len(records)


def main() -> int:
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--url", default=DEFAULT_URL, help="Eurostat article URL")
    cli.add_argument(
        "--output",
        type=Path,
        default=Path("eurostat_3-04032026-ap.csv"),
        help="Output CSV path (default: eurostat_3-04032026-ap.csv)",
    )
    args = cli.parse_args()

    try:
        count = scrape(args.url, args.output)
    except (RuntimeError, ValueError, OSError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    print(f"Saved {count} observations to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
