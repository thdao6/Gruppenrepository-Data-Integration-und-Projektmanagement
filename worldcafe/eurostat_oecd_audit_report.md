# Eurostat and OECD CSV audit

This report checks the saved CSVs for numeric-value validity, duplicate observations, status fields, and coverage gaps.
Coverage gaps are calculated as absent records from a rectangular geography-by-time grid; absent records are not automatically errors.

## Eurostat unemployment CSV

- File: `C:\Users\daoth\eurostat_unemployment_from_2020.csv`
- Rows: **18,062**; columns: **12**.
- Periods: **82** (2020-01 to 2026-10).
- Geographies: **38**.
- Blank or nonnumeric `value` cells: **0**.
- Duplicate observation keys: **0**.
- `value` unit interpretation: person counts are in thousands; rate measures are percentages.

### Measure coverage

| Measure | Rows | Geographies | Potential geo-month cells | Absent rows | Numeric range |
|---|---:|---:|---:|---:|---:|
| Unemployed persons under 25 | 2,938 | 37 | 3,034 | 96 | 2–5055 |
  - Incomplete geo coverage for **Unemployed persons under 25**: BA 69/82, BE 81/82, CH 81/82, CY 81/82, HR 81/82, MK 81/82, MT 81/82, RO 81/82, SI 81/82, TR 81/82, UK 9/82, US 81/82.
| Unemployed persons, total | 3,026 | 38 | 3,116 | 90 | 8–23041 |
  - Incomplete geo coverage for **Unemployed persons, total**: BA 69/82, CH 81/82, MT 81/82, TR 81/82, UK 9/82, US 81/82.
| Unemployment rate | 3,026 | 38 | 3,116 | 90 | 1.8–20.3 |
  - Incomplete geo coverage for **Unemployment rate**: BA 69/82, CH 81/82, MT 81/82, TR 81/82, UK 9/82, US 81/82.
| Unemployment rate, females | 3,026 | 38 | 3,116 | 90 | 1.8–24.2 |
  - Incomplete geo coverage for **Unemployment rate, females**: BA 69/82, CH 81/82, MT 81/82, TR 81/82, UK 9/82, US 81/82.
| Unemployment rate, males | 3,026 | 38 | 3,116 | 90 | 1.7–18.1 |
  - Incomplete geo coverage for **Unemployment rate, males**: BA 69/82, CH 81/82, MT 81/82, TR 81/82, UK 9/82, US 81/82.
| Youth unemployment rate | 3,020 | 38 | 3,116 | 96 | 2.7–44.7 |
  - Incomplete geo coverage for **Youth unemployment rate**: BA 69/82, BE 81/82, CH 81/82, CY 81/82, HR 81/82, MK 81/82, MT 81/82, RO 81/82, SI 81/82, TR 81/82, UK 9/82, US 81/82.

### Status flags

- `status` counts: (blank)=18,042, b=14, d=6.
- Blank status fields mean no status flag was present in the CSV; they are not blank observation values.
- Non-empty codes are retained as source flags and should be interpreted using Eurostat metadata.

## OECD Data Kitchen CSV

- File: `C:\Users\daoth\oecd_data.csv`
- Rows: **136**; columns: **20**.
- Years: **5** (2020 to 2024).
- Geographies: **40** (38 country/area entries plus EU27 and OECD aggregates, if present).
- Blank or nonnumeric `OBS_VALUE` cells: **0**.
- Duplicate observation keys: **0**.
- `OBS_STATUS_2` blank: **135/136** rows.
- Numeric range: **1.3826–32.91**.

### Year coverage

| Year | Observations | Geographies with data | Potential geo-year pairs | Missing pairs |
|---:|---:|---:|---:|---:|
| 2020 | 33 | 33 | 40 | 7 |
| 2021 | 35 | 35 | 40 | 5 |
| 2022 | 3 | 3 | 40 | 37 |
| 2023 | 34 | 34 | 40 | 6 |
| 2024 | 31 | 31 | 40 | 9 |

Missing geography/year combinations:

- **2020:** BRA (Brazil), CAN (Canada), CHE (Switzerland), GRC (Greece), JPN (Japan), NZL (New Zealand), USA (United States).
- **2021:** AUS (Australia), COL (Colombia), GBR (United Kingdom), ISR (Israel), NZL (New Zealand).
- **2022:** AUT (Austria), BEL (Belgium), BGR (Bulgaria), BRA (Brazil), CAN (Canada), CHE (Switzerland), COL (Colombia), CZE (Czechia), DEU (Germany), DNK (Denmark), ESP (Spain), EST (Estonia), EU27 (European Union (27 countries)), FIN (Finland), FRA (France), GBR (United Kingdom), GRC (Greece), HRV (Croatia), HUN (Hungary), IRL (Ireland), ISR (Israel), ITA (Italy), JPN (Japan), LTU (Lithuania), LUX (Luxembourg), LVA (Latvia), NLD (Netherlands), NOR (Norway), OECD (OECD), POL (Poland), PRT (Portugal), ROU (Romania), SVK (Slovak Republic), SVN (Slovenia), SWE (Sweden), TUR (Türkiye), USA (United States).
- **2023:** AUS (Australia), COL (Colombia), GBR (United Kingdom), ISR (Israel), NZL (New Zealand), USA (United States).
- **2024:** AUS (Australia), CAN (Canada), CHE (Switzerland), COL (Colombia), GBR (United Kingdom), ISR (Israel), JPN (Japan), NZL (New Zealand), USA (United States).

### Status flags

- `OBS_STATUS` counts: A=97, B=35, D=4.
- Status codes are source metadata, not malformed numeric values; consult the OECD dataset metadata for their meanings.
