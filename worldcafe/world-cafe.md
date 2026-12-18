# World Café

## Who sat where
| Member | Round 1 | Round 2 | Round 3 |
|--------|---------|---------|---------|
| The Ha | B       | C       | D       |
| Melike | E       | A       | B       |
| Beyza  | A       | D       | E       |
| Mirace | C       | B       | A       |

## Table A · Sources and licences
- Feedback we got: Positiv war, dass wir Quellen ohne Einschränkungen bei der Veröffentlichung verwendet haben (Eurostat, OECD, BA-Statistik), so können wir unseren Datensatz ohne Lizenzprobleme veröffentlichen.
- Ideas from other teams: Bei Quellen ohne offene Lizenz beim Betreiber um Erlaubnis fragen, durch Nachfragen kann man eventuell sogar an mehr Daten gelangen; bei gescrapten Daten erst die Nutzungsbedingungen prüfen und nur öffentliche Spalten verwenden; Daten, die man nicht veröffentlichen darf, nur intern nutzen und nur eigene Auswertungen veröffentlichen; Lizenz jeder Quelle direkt im Respository festhalten.

## Table B · Web scraping
- Feedback we got: Eurostat prüft zuerst die robots.txt, OECD per API; wenige Anfragen, Timeout bis 60 s; Abbruch bei fehlendem Titel, fehlenden Tabellen oder leeren Daten
- Ideas from other teams: robots.txt beachten und Pausen einbauen; 3 Wiederholungsversuche mit wachsenden Pausen; eigene Fehlermeldungen („Hat sich die Seite geändert?“); Stopp bei geänderter Tabellenanzahl; bei Scraping-Verbot Daten nicht veröffentlichen

## Table C · Cleaning
- Feedback we got: 2022 fehlen die KI-Daten schon in der Quelle, die Lücke entsteht nicht beim Zusammenführen
- Ideas from other teams: fehlende Werte leer lassen und kennzeichnen statt 0 eintragen; Ausfälle markieren statt löschen; Text in Zahlen umwandeln; unterschiedliche Spaltennamen angleichen; Bereinigungsregeln in einer Markdown-Datei festhalten

## Table D · Integration
- Feedback we got: Schlüssel = Gebietscode + Jahr (bei Eurostat erst mit Kennzahl eindeutig); 243 Zeilen, keine doppelten Schlüssel; 98 Zeilen ohne Werte aus beiden Quellen
- Ideas from other teams: `validate="one_to_one"` und `assert is_unique` nutzen; Match-Rate mit `indicator=True` prüfen; über Codes statt Namen verbinden; Einheiten, Stichtage und Basisjahre angleichen

## Table E · Dataset
- Feedback we got: KI-Nutzung und Arbeitsmarkt in Deutschland aus mehreren Quellen, README mit Data Dictionary
- Ideas from other teams: README auf Englisch; Veröffentlichung auf Zenodo (DOI, zitierbar); dokumentieren, wie man den Datensatz neu erzeugt und erweitert

## Harvest
- Patterns: offene Quellen plus ein Scraper, fehlende Werte markieren statt löschen, Schlüssel meist Jahr (+ Gebiet) · solutions: `validate=` und `assert` beim Zusammenführen, Wiederholungsversuche mit Pausen und klare Fehlermeldungen im Scraper · open questions: Wie stark verzerrt die fehlende KI-Erhebung 2022 die Zeitreihe? Wie gehen wir mit dem Bruch durch den neuen EU-Unternehmensbegriff ab 2025 um?

## Next steps
- [ ] #12 Check robots.txt first
- [ ] Wiederholungsversuche mit wachsenden Pausen in die Scraper einbauen
- [ ] Eurostat über die offizielle API statt per Artikel-Scraping abrufen
- [ ] Wertebereich prüfen (KI-Anteil 0–100 %, Datensatz nicht leer)
- [ ] `validate=` beim Zusammenführen ergänzen
- [ ] Rohdaten mit Datum speichern statt die CSV zu überschreiben
- [ ] README auf Englisch übersetzen und Datensatz auf Zenodo veröffentlichen
