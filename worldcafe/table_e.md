### 1. What is one row of your dataset? How many rows and columns, which time span?
```
│ Spalte                                        │ Bedeutung                                                                                     │
├───────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────────────────────┤
│ geo_code_eurostat, geo_name_eurostat          │ Eurostat-Gebietscode und -Name, z. B. AT, Austria                                             │
├───────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────────────────────┤
│ crosswalk_iso3                                │ Zugeordneter ISO3-Code, z. B. AUT                                                             │
├───────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────────────────────┤
│ ref_area_oecd, geo_name_oecd                  │ OECD-Code und -Name des zugeordneten Gebiets                                                  │
├───────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────────────────────┤
│ year                                          │ Jahr der Beobachtung                                                                          │
├───────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────────────────────┤
│ match_status                                  │ Gibt an, ob beide Quellen ein passendes Gebiet bzw. einen Wert haben; die Statuswerte erkläre │
│                                               │ ich unten                                                                                     │
├───────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────────────────────┤
│ oecd_ai_enterprises_percent                   │ OECD-Anteil der Unternehmen, die KI nutzen, in Prozent                                        │
├───────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────────────────────┤
│ oecd_obs_status                               │ Statuskennzeichen aus der OECD-Quelle, z. B. A                                                │
├───────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────────────────────┤
│ eu_unemployment_rate                          │ Eurostat-Arbeitslosenquote insgesamt                                                          │
├───────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────────────────────┤
│ eu_unemployment_rate_female,                  │ Arbeitslosenquote für Frauen bzw. Männer                                                      │
│ eu_unemployment_rate_male                     │                                                                                               │
├───────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────────────────────┤
│ eu_youth_unemployment_rate                    │ Jugendarbeitslosenquote                                                                       │
├───────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────────────────────┤
│ eu_unemployed_total_thousands                 │ Zahl der Arbeitslosen insgesamt, in Tausend                                                   │
├───────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────────────────────┤
│ eu_unemployed_under25_thousands               │ Zahl der Arbeitslosen unter 25, in Tausend                                                    │
├───────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────────────────────┤
│ *_months                                      │ Anzahl der Monatswerte, aus denen der jeweilige Eurostat-Jahresdurchschnitt berechnet wurde   │
├───────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────────────────────┤
│ *_status_flags                                │ Vorhandene Eurostat-Statuskennzeichen der Monatswerte; leer bedeutet, dass keine Kennzeichen  │
│                                               │ überliefert wurden                                                                            │
└───────────────────────────────────────────────┴───────────────────────
```
### 2. Could someone use it with nothing but your README and data dictionary?

### 3. Under which licence do you publish it, and do your sources allow that?
Unter der MIT Lizenzen werden die Ergebnisse publiziert, unter folgende Bedigungen:  
1. Originalquelle und Urheber nennen.
2. Lizenzbedingungen angeben.
3. Änderungen und Bearbeitungen kennzeichnen.
4. Einschränkungen für Drittanbieter-Daten beachten.
5. Keine geschützten Logos oder Marken ohne Erlaubnis verwenden.
   
### 4. Which of your research questions can it answer, and where are its limits?

