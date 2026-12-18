Der Agentur-Scraper lädt die CSV für „Arbeitslosigkeit und Unterbeschäftigung – Aktuelle Eckwerte“ direkt vom BA-Datenendpunkt herunter; er liest nicht die HTML-Seite aus. Er unterstützt nur die Deutschland-Ansicht und speichert die unveränderte CSV standardmäßig als arbeitsagentur_aktuelle_eckwerte.csv im aktuellen Arbeitsverzeichnis.

Wichtig: Die robots.txt des Datenendpunkts (statistik-dr.arbeitsagentur.de) weist automatisierte Zugriffe mit Disallow: / zurück. Das Skript prüft diese Regel nicht.
