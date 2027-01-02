# Thailand-Reise 2026/27

Tagesplan und Reservierungsliste als Webseite (GitHub Pages).

- `index.html`: Übersicht der ganzen Reise mit eigener Karte, Kilometern, Nächten und Fortschritt nach Datum
- `bangkok.html`: Teil 1, Bangkok (31.12.–03.01.)
- `hua-hin.html`: Teil 2, Hua Hin & Sam Roi Yot (03.–05.01.)
- `khao-sok.html`: Teil 3, Cheow-Lan-See und Fahrt nach Ao Nang (06.01.)
- `krabi.html`: Teil 4, Krabi-Region ab Ao Nang (06.–07.01., wird ergänzt)
- `koh-lanta.html`: Teil 5, Koh Lanta und Rückreise über Bangkok (14.–18.01., offene Punkte markiert)
- `reservierungen.html`: Was gebucht ist und was noch offen ist

Jeder Tag hat eine Karte (OpenStreetMap über Leaflet) mit nummerierten Stationen, Cafés und Lokalen, eine Gesamtroute und Etappen mit Hinweis, ob Öffis, zu Fuß oder Grab. Hell ist Standard, Dunkel per Schalter oben rechts.

## Bauen

`src/build.sh` erzeugt alle Seiten neu.

- `src/overview.py` + `src/geo.json`: Startseite mit gezeichneter Karte (Küstenlinien aus Natural Earth, Phi Phi von Hand)
- `src/lib.py`: gemeinsamer Seitenrahmen, Karten, Links, Hell/Dunkel
- `src/bangkok.py`, `src/huahin.py`, `src/khaosok.py`, `src/krabi.py`, `src/lanta.py`: Daten der Tage (Stationen, Koordinaten, Essen & Kaffee, Etappen)
- `src/res.py`: Reservierungsliste
- `src/offline.py`: Offline-Modus. Erzeugt `sw.js`, `manifest.webmanifest` und `version.json` und hängt das Skript an jede Seite. Mit Netz immer die neueste Version, ohne Netz (oder nach 4 Sekunden ohne Antwort) die gespeicherte
- `vendor/`: Leaflet 1.9.4, liegt im Repo, damit die Karten offline gehen
- `src/version.py`: hängt `?v=…` an interne Links, damit nach Updates keine alte Seite aus dem Browser-Cache kommt
