# Data Dictionary: OECD–Eurostat Integrated Annual Data

## Dataset overview

**File:** `oecd_eurostat_integrated_annual_2020_2025.csv`

Each row represents one geographic area and year, from 2020 through 2025. The file is a wide-format, full outer join of:

- OECD annual data on the percentage of businesses using AI, for all activities and businesses with at least 10 employees.
- Eurostat annual averages of monthly unemployment observations.

The join uses geography codes (including an explicit Eurostat-to-OECD code crosswalk) and year. A row is retained if its geography-year combination appears in either source. Missing values are empty CSV cells; they do not mean zero.

The current file has 243 rows. Of these, 145 have values from both sources at the geography-year level. Availability of individual Eurostat measures can still differ within those rows.

## Fields

| Field | Description | Units / interpretation |
|---|---|---|
| `geo_code_eurostat` | Eurostat geography code. For OECD-only country rows, this is populated from the reverse crosswalk when available. | Eurostat code; e.g. `AT`. |
| `geo_name_eurostat` | Eurostat geography name. For OECD-only country rows, populated from the Eurostat data when a reverse match exists. | Text. |
| `crosswalk_iso3` | Code used to associate Eurostat and OECD geographies. For unmatched or aggregate rows, it may be a candidate/reference code rather than proof of a matched observation. | Usually OECD ISO3; aggregate codes may also occur. |
| `ref_area_oecd` | OECD reference-area code, or the OECD code corresponding to the Eurostat area when no OECD observation exists for that year. | OECD area code; e.g. `AUT`. |
| `geo_name_oecd` | OECD geography label when available in the OECD source. | Text; may be blank if the OECD source has no such label. |
| `year` | Reference year. | Calendar year, 2020–2025. |
| `match_status` | Describes whether the area is matched and whether source values are available for this year. See [Match status values](#match-status-values). | Category. |
| `oecd_ai_enterprises_percent` | OECD observation for businesses using AI. | Percent, as supplied by the OECD source. |
| `oecd_obs_status` | OECD observation-status code carried over from the source. | Source code; not transformed. |
| `eu_unemployment_rate` | Annual average unemployment rate, total. | Percent; arithmetic mean of available monthly values. |
| `eu_unemployment_rate_months` | Number of monthly observations used for `eu_unemployment_rate`. | Count of months. |
| `eu_unemployment_rate_status_flags` | Distinct, non-empty Eurostat status flags found among the monthly observations used for the annual value. | Source flags, comma-separated; blank if none. |
| `eu_unemployment_rate_female` | Annual average unemployment rate for females. | Percent; arithmetic mean of available monthly values. |
| `eu_unemployment_rate_female_months` | Number of monthly observations used for the female rate. | Count of months. |
| `eu_unemployment_rate_female_status_flags` | Distinct, non-empty source flags for the female-rate observations. | Source flags, comma-separated; blank if none. |
| `eu_unemployment_rate_male` | Annual average unemployment rate for males. | Percent; arithmetic mean of available monthly values. |
| `eu_unemployment_rate_male_months` | Number of monthly observations used for the male rate. | Count of months. |
| `eu_unemployment_rate_male_status_flags` | Distinct, non-empty source flags for the male-rate observations. | Source flags, comma-separated; blank if none. |
| `eu_youth_unemployment_rate` | Annual average youth unemployment rate. | Percent; arithmetic mean of available monthly values. |
| `eu_youth_unemployment_rate_months` | Number of monthly observations used for the youth rate. | Count of months. |
| `eu_youth_unemployment_rate_status_flags` | Distinct, non-empty source flags for the youth-rate observations. | Source flags, comma-separated; blank if none. |
| `eu_unemployed_total_thousands` | Annual average number of unemployed persons, total. | Thousands of persons; arithmetic mean of available monthly values. |
| `eu_unemployed_total_thousands_months` | Number of monthly observations used for the total unemployed-persons value. | Count of months. |
| `eu_unemployed_total_thousands_status_flags` | Distinct, non-empty source flags for the total unemployed-persons observations. | Source flags, comma-separated; blank if none. |
| `eu_unemployed_under25_thousands` | Annual average number of unemployed persons under 25. | Thousands of persons; arithmetic mean of available monthly values. |
| `eu_unemployed_under25_thousands_months` | Number of monthly observations used for the under-25 value. | Count of months. |
| `eu_unemployed_under25_thousands_status_flags` | Distinct, non-empty source flags for the under-25 observations. | Source flags, comma-separated; blank if none. |

## Match status values

| Value | Meaning |
|---|---|
| `matched country` | A country-year exists in both sources. |
| `matched aggregate (EU27)` | Eurostat `EU27_2020` is paired with OECD `EU27` for that year. This is an aggregate, not a country. |
| `matched geography; OECD value missing this year` | The geography has an OECD counterpart, but the OECD observation is absent for this year. |
| `matched geography; Eurostat value missing this year` | The geography has a Eurostat counterpart, but the Eurostat observation is absent for this year. |
| `Eurostat-only geography` | A Eurostat geography has no country-code counterpart among the OECD areas in these input data. |
| `OECD-only geography` | An OECD geography has no country-code counterpart among the Eurostat areas in these input data. |
| `Eurostat aggregate without OECD counterpart` | A Eurostat aggregate, currently `EA21`, has no corresponding OECD aggregate in the input data. |
| `OECD aggregate without Eurostat counterpart` | The OECD aggregate `OECD` has no corresponding Eurostat aggregate in the input data. |

## Source and calculation notes

- OECD input: `oecd_data.csv`; annual observations, total activity, businesses with 10 or more employees. The AI-use percentage is copied from `OBS_VALUE`; its source status is copied from `OBS_STATUS`.
- Eurostat input: `eurostat_unemployment_annual_averages_2020_2025.csv`; annual values are simple arithmetic means of available monthly observations. The month count and source flags are retained.
- The Eurostat averages are not imputed or denominator-weighted. Depending on the geography, measure, and year, fewer than 12 months may contribute.
- The two sources measure different things. Their values are aligned by geography and year for comparison; they are not components of a single metric.
- The joined data are an unbalanced country/aggregate panel. In particular, the three OECD observations in 2022 have no matching Eurostat geography-year observations in this dataset.
- A geography match does not imply that every Eurostat measure is present for that row. Check each measure's value and `*_months` field separately.
