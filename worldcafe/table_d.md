### 1. What is your key, and is it unique on both sides?  
Der Verknüpfungsschlüssel ist Gebietscode + Jahr.
• OECD-Quelldatei: REF_AREA + TIME_PERIOD ist eindeutig.
• Eurostat-Jahresdatei: geo_code + year allein ist nicht eindeutig, da mehrere Kennzahlen pro Gebiet und Jahr vorliegen. Eindeutig ist geo_code + year + measure.
• Integrierte Datei: Nach dem Zusammenführen gibt es eine Zeile pro Gebiet und Jahr. Die 243 Zeilen wurden auf doppelte Schlüssel geprüft; es gab keine.
### 2. Which rows did not match, and why not?
Die integrierte Datei enthält 243 Zeilen für alle Gebiet-Jahr-Kombinationen, die in mindestens einer Quelle vorkommen.  

Davon haben 98 Zeilen keine Werte aus beiden Quellen gleichzeitig. Das liegt daran, dass 42 zugeordnete Gebiet-Jahr-Kombinationen keinen OECD-Wert für das jeweilige Jahr haben, 29 Zeilen Eurostat-Gebiete ohne OECD-Gegenstück betreffen und 16 OECD-Gebiete ohne Eurostat-Gegenstück. Weitere 11 Zeilen sind Aggregate ohne Gegenstück (6 Eurostat, 5 OECD)

### 3. Did you join on codes or on names? How did you check the matches?
Der Join erfolgte über Gebietscodes und Jahr, nicht über Namen. Eurostat-Codes wurden über einen Crosswalk den OECD-Codes zugeordnet, z. B. EL → GRC und UK → GBR; EU27 wurde als Aggregat separat zugeordnet. Die Namen dienen nur zur Anzeige.

### 4. What else had to be aligned: units, time zones, granularity?
die datensätze haven verschiedene messwerte: jährlich und monatlich.  Deshalb müssen monatliche werte zu jährlich umgewandelt werden (durchschnittlich).
