### 1. What was the biggest surprise in your raw data?  
no surprises

### 2. Which rows did not match, and why not?
Eurostat — eurostat_unemployment_from_2020.csv

• 18,062 rows covering 82 months (2020-01 through 2026-10) and 38 geographies. Every value parses as a number.
• Coverage is uneven: the UK has only 9 of 82 months; Bosnia and Herzegovina (BA) has 69. Against a complete month-by-geography grid for each measure, 90–96 observations are absent per measure. Some other geographies are missing one month. These are absent records, not blank CSV values; the file alone can’t establish whether each absence is expected.
• Status codes are present on 20 rows (b: 14, d: 6); the status field is blank on the other 18,042. Blank status means no status flag was supplied, not a missing unemployment value.
• Values look numerically plausible for their units: rates are 1.7–44.7% depending on measure; unemployed-person counts are 2–23,041 thousand.

OECD — oecd_data.csv

• 136 rows for 40 geographies (38 countries plus EU27 and OECD aggregates), covering 2020–2024. Every OBS_VALUE parses as a number.
• A full 40-geography × 5-year grid would have 200 combinations; 64 have no row. The largest gap is 2022: only 3 of 40 combinations appear (Australia, Korea, and New Zealand). Counts by year: 2020 33, 2021 35, 2022 3, 2023 34, 2024 31. This 2022 gap is worth investigating against OECD metadata; a missing row may be unavailable data, not a scraper error.
• OBS_STATUS contains codes A (97), B (35), and D (4); these are status flags, not malformed numeric values. OBS_STATUS_2 is blank on 135 of 136 rows.
• If Türkiye appears garbled in a PowerShell display, that is a console encoding issue: the CSV is UTF-8 with a BOM, and the label is correctly stored.

So the main concern is coverage, especially the OECD 2022 gap and the Eurostat UK/Bosnia-and-Herzegovina gaps—not unreadable or malformed observation values.

### 3. Which rows did you remove, and why? Where is that written down?  
Keine Zeilen wurden entfernt, weil sie nicht zu beiden Quellen passten. Die Integration behielt Gebiet-Jahr-Kombinationen aus beiden Dateien bei; deshalb sind auch die 98 nicht gemeinsam gematchten Zeilen enthalten und durch match_status gekennzeichnet.  

Der Zeitraum wurde auf 2020–2025 begrenzt; die Quelldateien enthielten bereits Daten für diesen Zeitraum. Die Vorgehensweise steht in data_dictionary_oecd_eurostat_integrated.md unter Dataset overview. Die konkreten Zuordnungsstatus und Abweichungen sind in oecd_eurostat_integration_report.md dokumentiert.
