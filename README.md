# Sunset Circuit • GT Series

Version 20 des 3D-Rennspiels für den Browser. Fahre mit sieben Fahrzeugen auf fünf Strecken gegen drei KI-Gegner.

## Spiel starten

Lade über **Code → Download ZIP** das Projekt herunter, entpacke es und öffne `index.html` in einem aktuellen Browser mit WebGL 2. Lass den Ordner `assets` direkt neben `index.html`. Alle Spieldaten sind im Download enthalten. Du brauchst weder einen Build noch einen lokalen Webserver.

Auf dem Smartphone steuerst du im Querformat mit dem linken Joystick. Rechts liegen Gas, Bremse, Rückwärtsgang und Nitro. Das Zahnrad öffnet das Pausenmenü.

| Tastatur | Funktion |
| --- | --- |
| W oder ↑ | Gas |
| S oder ↓ | Bremsen und rückwärts fahren |
| A / D oder ← / → | Lenken |
| Umschalt oder Leertaste | Nitro |
| C | Kamera wechseln |
| R | Fahrzeug zurücksetzen |
| P oder Esc | Pause |

## Volumenlicht

Die Scheinwerfer aller Fahrzeuge und die Straßenlaternen werfen sichtbare Lichtkegel in den Dunst. In Moskau wechseln sich warme und kühle Lichtstreifen an der Tunneldecke ab. Auf den Tagesstrecken fallen Sonnenstrahlen durch Lücken zwischen Bäumen und Gebäuden.

Im Pausenmenü kannst du **Volumenlicht** ein- und ausschalten. Der Browser speichert deine Wahl, sofern lokaler Speicher verfügbar ist.

Das Spiel nutzt die Tiefentextur der Szene und berechnet die Lichtstreuung mit halber Breite und Höhe. Bis zu 40 Lichtkegel teilen sich einen Zeichenaufruf. Die Sonnenstrahlen werden nur in Blickrichtung der Sonne berechnet.

## Strecken

Sunset Circuit, Tokyo Pulse, Red Canyon, Frost Pass und Moskau mit Rotem Platz, Tunnel und Brücke.

## Dateien

- [index.html](index.html) startet das Spiel und lädt sechs Fahrzeugmodelle aus [assets](assets/).

Die beiden folgenden Dateien zeigen den Stand von Version 19.

- [GT-Series-v19-HUD.html](GT-Series-v19-HUD.html) zeigt die interaktiven Bedienelemente vor fünf Standbildern aus dem Spiel.
- [GT-Series-v19-Code.md](GT-Series-v19-Code.md) dokumentiert die Änderungen an HUD, Licht, Gelände und Reifeneffekten gegenüber Version 18.

## Optionale Einzeldatei

Mit `python3 tools/pack.py` kannst du die Einzeldatei `Sunset-Circuit-GT-v20.html` aus dem unveränderten Projekt wiederherstellen. Das Skript prüft die Prüfsumme vor dem Schreiben. Diese Datei lässt sich auch ohne den Ordner `assets` weitergeben.

## Quellen

Die Darstellung nutzt Three.js, die Fahrzeugkontakte basieren auf cannon-es. Angaben zu Fahrzeugmodellen, Urhebern, Bearbeitungen und Nutzungsbedingungen stehen im Quellenfenster des Spiels. Für die eingebetteten Inhalte gelten die jeweiligen Nutzungsbedingungen.
