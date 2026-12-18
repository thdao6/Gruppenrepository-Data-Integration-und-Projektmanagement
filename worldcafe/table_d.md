### 1. What is your key, and is it unique on both sides?  
Die CSVs definieren keinen formalen Primärschlüssel. Die natürlichen zusammengesetzten Schlüssel für eine Beobachtung sind:  
• Eurostat: geo_code + period + age_code + sex_code + unit_code + measure  
Beispiel: Land × Monat × Altersgruppe × Geschlecht × Einheit × Kennzahl. freq=M und s_adj=SA sind im Scraper fest eingestellt und deshalb nicht als CSV-Spalten enthalten.  
• OECD: REF_AREA + FREQ + MEASURE + UNIT_MEASURE + ACTIVITY + SIZE_CLASS + TIME_PERIOD  
Beispiel: Gebiet × Häufigkeit × Kennzahl × Einheit × Aktivität × Größenklasse × Jahr.  
### 2. Which rows did not match, and why not?
Die integrierte Datei enthält 243 Zeilen für alle Gebiet-Jahr-Kombinationen, die in mindestens einer Quelle vorkommen.  

Davon haben 98 Zeilen keine Werte aus beiden Quellen gleichzeitig. Das liegt daran, dass 42 zugeordnete Gebiet-Jahr-Kombinationen keinen OECD-Wert für das jeweilige Jahr haben, 29 Zeilen Eurostat-Gebiete ohne OECD-Gegenstück betreffen und 16 OECD-Gebiete ohne Eurostat-Gegenstück. Weitere 11 Zeilen sind Aggregate ohne Gegenstück (6 Eurostat, 5 OECD)
### 3. Did you join on codes or on names? How did you check the matches?
Für einen zuverlässigen Join würde ich einen expliziten Ländercode-Crosswalk verwenden: Eurostat verwendet hier meist zweistellige Codes,
OECD dreistellige, z. B. DE ↔ DEU. Danach würde ich die Treffer, nicht zugeordneten Länder und Aggregate wie EU27/OECD getrennt ausweisen.  
### 4. What else had to be aligned: units, time zones, granularity?
die datensätze haven verschiedene messwerte: jährlich und monatlich.  Deshalb müssen monatliche werte zu jährlich umgewandlet werden (durchschnittlich).
