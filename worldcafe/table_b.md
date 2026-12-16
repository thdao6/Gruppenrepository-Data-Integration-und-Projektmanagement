### 1. Why fetch the data this way?  
   • Eurostat: Makes 0 API calls. It fetches the article HTML and extracts its 3 tables, covering 5 displayed months: Jan 2025, Oct–Dec 2025, and Jan 2026. A public Eurostat data API exists, but this script doesn’t use it.  
   • OECD: Makes 1 SDMX API request; it doesn’t scrape the chart. The request filters the businesses ICT dataset to G14_B, PT_ENT, ACTIVITY=_T, and SIZE_CLASS=S_GE10.
### 2. How polite is each run?  
   • Eurostat: Normally 2 HTTP requests—one for robots.txt, one for the article—with a descriptive User-Agent, a robots check, and a 45-second timeout. No delay; it’s a single-page fetch.
   • OECD: 1 HTTP request, descriptive User-Agent, 60-second timeout. No robots check and no delay. It’s one API call per run.
### 3. What detects a bad run?  
   • Eurostat: Errors if it can’t find an article title, any matching tables, at least two header rows in a parsed table, or any extracted records. The tested run wrote 1,029 rows and 11 columns. It does not require exactly 3 tables or verify the expected months/row counts. The generated CSV also treated 3 distinct “Data not available” footnote strings as geography values.
   • OECD: Errors on invalid URL parameters, HTTP/network failures, invalid JSON, missing response structure, empty observations, or mismatched/invalid dimension indexes. The tested run wrote 136 observations and 20 columns. It only requires a non-empty result; it doesn’t verify expected country/month coverage or check that observation values are valid.
### 4. Will it collect the same data next month?  
   • Eurostat: Its default URL is the fixed article 3-04032026-ap; rerunning it fetches that same release, not a new one. Its parser also depends on the article’s current HTML/table layout.
   • OECD: Its default URL encodes a fixed 2020–2024 time window. Rerunning can capture revisions to that period, but won’t include 2025 or later unless the URL’s time range is updated. Its dimension order is hard-coded for this dataset.
   • Both: Write to a fixed default filename, so a successful rerun overwrites the previous CSV; neither keeps dated snapshots.
