### 1. What was the biggest surprise in your raw data?  Was war die größte Überraschung in deine Rohdaten
Die größte Überraschung war die Datenlücke für 2022: Obwohl beide Datensätze den Zeitraum 2020–2025 abdecken, enthält die OECD-Datei für 2022 nur drei Beobachtungen – für Australien, Korea und Neuseeland. Da diese Gebiete in der Eurostat-Datei keine passenden Gegenstücke haben, gibt es für 2022 keinen einzigen gemeinsamen Gebiet-Jahr-Wert. Das ist eine Lücke der Quelldaten, kein Fehler beim Zusammenführen.

### 2. Which rows did not match, and why not? Welche Zeile haben nicht geeignet, und warum?
Es wurden 98 Gebiet-Jahr-Zeilen nicht zwischen beiden Quellen gematcht. Sie sind trotzdem in der integrierten Datei enthalten:
```
┌────────┬────────────────────────────────────────────────────────────┬─────────────────────────────────────────────────────────────────────────┐
│ Zeilen │ Was passt nicht?                                           │ Grund                                                                   │
├────────┼────────────────────────────────────────────────────────────┼─────────────────────────────────────────────────────────────────────────┤
│     42 │ Gebiet ist zuordenbar, aber der OECD-Wert fehlt für dieses │ Lücken in der OECD-Jahresabdeckung                                      │
│        │ Jahr                                                       │                                                                         │
├────────┼────────────────────────────────────────────────────────────┼─────────────────────────────────────────────────────────────────────────┤
│     29 │ Eurostat-Gebiete ohne OECD-Gegenstück                      │ BA, CY, IS, MK und MT kommen nicht im OECD-Datensatz vor                │
├────────┼────────────────────────────────────────────────────────────┼─────────────────────────────────────────────────────────────────────────┤
│     16 │ OECD-Gebiete ohne Eurostat-Gegenstück                      │ AUS, BRA, CAN, COL, ISR, KOR, NZL sowie das OECD-Aggregat fehlen bei    │
│        │                                                            │ Eurostat                                                                │
├────────┼────────────────────────────────────────────────────────────┼─────────────────────────────────────────────────────────────────────────┤
│      6 │ Eurostat-Aggregat EA21                                     │ Kein entsprechendes OECD-Aggregat                                       │
├────────┼────────────────────────────────────────────────────────────┼─────────────────────────────────────────────────────────────────────────┤
│      5 │ OECD-Aggregat OECD                                         │ Kein entsprechendes Eurostat-Aggregat                                   │
└────────┴────────────────────────────────────────────────────────────┴─────────────────────────────────────────────────────────────────────────┘
```
Besonders auffällig ist 2022: Die OECD hat nur drei Beobachtungen, für Australien, Korea und Neuseeland; für diese Gebiete gibt es in diesem Datensatz keine passenden Eurostat-Zeilen. Daher gibt es für 2022 keine gemeinsame Gebiet-Jahr-Zeile.  

Die Gründe stehen auch im Integrationsbericht unter „Status der integrierten Zeilen“ und in den Abschnitten zu Gebieten ohne Gegenstück.

### 3. Which rows did you remove, and why? Where is that written down?  Welche Zeile hast du entfernt, warum? Und wo wurde das geschrieben
Keine Zeilen wurden entfernt, weil sie nicht zu beiden Quellen passten. Die Integration behielt Gebiet-Jahr-Kombinationen aus beiden Dateien bei; deshalb sind auch die 98 nicht gemeinsam gematchten Zeilen enthalten und durch match_status gekennzeichnet.  

Der Zeitraum wurde auf 2020–2025 begrenzt; die Quelldateien enthielten bereits Daten für diesen Zeitraum. Die Vorgehensweise steht in data_dictionary_oecd_eurostat_integrated.md unter Dataset overview. Die konkreten Zuordnungsstatus und Abweichungen sind in oecd_eurostat_integration_report.md dokumentiert.

### 4. Which rule would stop your notebook if next month’s data were broken? 4. Welche Regel würde Ihr Notebook anhalten, wenn die Daten des nächsten Monats fehlerhaft wären?
Der Eurostat-Jahresumrechner stoppt bei fehlenden Pflichtspalten, ungültigem Monatsformat oder nicht numerischen bzw. unendlichen Werten.

Eine fehlende Monatsbeobachtung stoppt ihn aber nicht: Er berechnet den Durchschnitt aus den vorhandenen Monaten und vermerkt deren Anzahl. Eine Regel, die eine Mindestzahl an Monaten verlangt oder fehlende Monate als Fehler behandelt, ist derzeit nicht eingebaut
