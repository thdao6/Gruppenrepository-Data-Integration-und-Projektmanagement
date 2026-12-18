# World Café - Team 7 - 18.12.2026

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
- Feedback we got: Hinterfragt wurde, ob unsere API-Abrufe (Eurostat, OECD.. noch als Scraping zählen; positiv war, dass unsere Abrufe sparsam sind (wenige Anfragen, robots.txt-Prüfung, Timeout) und bei Fehlern sofort abbrechen, statt still falsche Daten zu speichern
- Ideas from other teams: Manche Teams hatten keine Sicherheitsmaßnahmen, andere nutzten Cache oder Retry.

## Table C · Cleaning
- Feedback we got: Unsere größte Überraschung war die Lücke 2022: Die OECD liefert für 2022 nur 3 von 40 Länderwerten (auch Deutschland fehlt), die Lücke liegt also schon in der Quelle und entsteht nicht beim Zusammenführen; Rückmeldung war, diese Lücke nicht aufzufüllen, sondern offen zu kennzeichnen und zu dokumentieren
- Ideas from other teams: fehlende Werte leer lassen und kennzeichnen statt 0 einzutragen; Ausfälle markieren statt löschen; Zahlen, die als Text vorliegen, in Zahlen umwandeln; unterschiedliche Spaltennamen in älteren Daten angleichen; alle Bereinigungsregeln in einer Markdown-Datei festhalten, damit die Schritte nachvollziehbar sind

## Table D · Integration
- Feedback we got: Nachgefragt wurde vor allem, warum 98 unserer 243 Zeilen nicht aus beiden Quellen Werte haben; Hinweis war, dass Ländercodes und -namen zwischen Eurostat und OECD übereinstimmen müssen und sich das mit einfacher Aufbereitung lösen lässt; außerdem, dass mehrere Werte zum gleichen Land und Jahr (bei Eurostat mehrere Kennzahlen) vor dem Join aggregiert oder getrennt werden müssen
- Ideas from other teams: Joins mit `validate="one_to_one"` absichern, damit der Code bei doppelten Schlüsseln abbricht; Match-Rate mit `indicator=True` prüfen und nicht gematchte Zeilen vor dem Export anzeigen lassen; Zahlen, die als Text vorliegen, vor dem Join umwandeln; Einheiten und Basisjahre angleichen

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
