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
- Feedback we got: Unser Datensatz ist gut dokumentiert; die Ordnerstruktur im Repository könnte aber übersichtlicher sein.
- Ideas from other teams: Datensatz öffentlich zugänglich machen und das README eventl. auf Englisch schreiben, damit er für möglichst viele nutzbar ist.

## Harvest
- Patterns: Jedes Team hat seine Rohdaten inzwischen zusammen, und fast alle sind auf einem ähnlichen Stand, sodass bald die Analyse beginnen kann; Lizenzen waren dabei eines der Probleme, offene Quellen sparen Aufwand.
- Solutions: bei Betreibern nachfragen, Cache und Retry beim Abruf, Joins mit `validate=` absichern, fehlende Werte kennzeichnen statt löschen. 
 Open questions: Wie stark verzerrt die Lücke 2022 unsere Auswertung, und reichen sechs Jahre (2020–2025) für eine belastbare Aussage?

## Next steps
Repository vom persönlichen Account lösen: alle Teammitglieder als Collaborators mit Schreibrechten eintragen
Pipeline vervollständigen: alle Skripte vom Abruf bis zum fertigen Datensatz ins Repo legen
Repository ordnen und strukturieren
Datensatz finalisieren und online veröffentlichen in betracht ziehen
Dokumentation abschließen (README, Quellen, Lizenzen, Data Dictionary)
Analyse planen: Forschungsfrage schärfen und Methoden festlegen
