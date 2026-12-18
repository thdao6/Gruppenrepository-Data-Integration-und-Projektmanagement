### 1. Why fetch the data this way? Warum habt ihr die Daten auf diese Weise abgerufen?
  • **Eurostat:** Es werden keine API-Aufrufe gemacht. Das Skript lädt das HTML eines Artikels und liest dessen 3 Tabellen aus. Sie decken 5 angezeigte Monate ab: Januar 2025, Oktober bis Dezember 2025 und Januar 2026. Eurostat hat zwar eine öffentliche Daten-API, aber dieses Skript nutzt sie nicht.
• **OECD:** Es wird 1 SDMX-API-Anfrage gestellt, das Diagramm wird nicht gescrapt. Die Anfrage filtert den IKT-Datensatz zu Unternehmen auf `G14_B` (Indikator), `PT_ENT` (Anteil in % der Unternehmen), `ACTIVITY=_T` (alle Wirtschaftszweige zusammen) und `SIZE_CLASS=S_GE10` (Unternehmen ab 10 Beschäftigten).

### 2. Wie rücksichtsvoll sind die Scraper bei jedem Durchlauf?
• **Eurostat:** Normalerweise 2 HTTP-Anfragen: eine für die robots.txt und eine für den Artikel. Das Skript schickt einen aussagekräftigen User-Agent mit, prüft die robots.txt und hat ein Timeout von 45 Sekunden. Eine Pause gibt es nicht, weil nur eine einzelne Seite abgerufen wird.
• **OECD:** 1 HTTP-Anfrage mit aussagekräftigem User-Agent und einem Timeout von 60 Sekunden. Die robots.txt wird nicht geprüft, und es gibt keine Pause. Pro Durchlauf ist es nur ein API-Aufruf.

### 3. What detects a bad run? Was erkennt einen fehlerhaften Durchlauf?
• **Eurostat:** Das Skript bricht mit einem Fehler ab, wenn es eines dieser Dinge nicht findet:
  - einen Artikeltitel
  - passende Tabellen
  - mindestens zwei Kopfzeilen in einer eingelesenen Tabelle
  - überhaupt Datensätze
  Der Testlauf hat 1.029 Zeilen und 11 Spalten geschrieben. Das Skript verlangt aber nicht genau 3 Tabellen und prüft weder die erwarteten Monate noch die erwartete Zeilenzahl. Außerdem hat die erzeugte CSV drei verschiedene Fußnoten-Texte („Data not available“) fälschlich als Länder bzw. Regionen übernommen.

• **OECD:** Das Skript bricht mit einem Fehler ab bei:
  - ungültigen URL-Parametern
  - HTTP- oder Netzwerkfehlern
  - ungültigem JSON
  - fehlender Antwortstruktur
  - leeren Beobachtungen
  - nicht passenden oder ungültigen Dimensions-Indizes
  Der Testlauf hat 136 Beobachtungen und 20 Spalten geschrieben. Verlangt wird nur, dass das Ergebnis nicht leer ist. Das Skript prüft weder, ob die erwarteten Länder und Monate vorhanden sind, noch, ob die Werte selbst gültig sind.
### 4. Will it collect the same data next month? Wird es nächsten Monat dieselben Daten sammeln?
• **Eurostat:** Die Standard-URL zeigt fest auf den Artikel 3-04032026-ap. Ein neuer Lauf holt also wieder dieselbe Veröffentlichung und keine neue. Außerdem hängt der Parser vom aktuellen HTML- und Tabellenaufbau des Artikels ab. Ändert Eurostat die Seite, bricht er.
• **OECD:** Die Standard-URL hat einen festen Zeitraum von 2020 bis 2024. Ein neuer Lauf kann nachträgliche Korrekturen (Revisionen) für diesen Zeitraum erfassen. 2025 und später kommen aber erst dazu, wenn jemand den Zeitraum in der URL anpasst. Die Reihenfolge der Dimensionen ist für genau diesen Datensatz fest im Code eingetragen.
• **Beide:** Sie schreiben immer in denselben festen Dateinamen. Ein erfolgreicher neuer Lauf überschreibt also die vorherige CSV. Keines der beiden Skripte speichert datierte Versionen (Snapshots).
