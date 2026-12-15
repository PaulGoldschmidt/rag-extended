# Videoschnitt unter Linux: Kdenlive und Shotcut statt Adobe Premiere

## Die Open-Source-Alternative zu Adobe Premiere

Adobe Premiere Pro gibt es nicht für Linux. Wer unter Windows mit Premiere Videos geschnitten hat, braucht unter Ubuntu oder Linux Mint deshalb ein anderes Schnittprogramm. Die etablierte Open-Source-Alternative für nicht-linearen Videoschnitt ist Kdenlive. Das Programm wird von der KDE-Community entwickelt, steht unter der Lizenz GPL-2.0-or-later und läuft unter Linux, Windows und macOS.

Als zweite Option bietet sich Shotcut an (Lizenz GPL-3.0-or-later). Shotcut ist ebenfalls plattformübergreifend und hat eine niedrigere Einstiegshürde als Kdenlive, bietet dafür aber weniger Effekt-Tiefe.

Kurz gesagt:

- Kdenlive: die richtige Wahl, wenn Sie wie in Premiere mit mehreren Spuren, Effekten, Übergängen und Titeln arbeiten möchten.
- Shotcut: gut für Einsteigerinnen und Einsteiger, die vor allem schneiden, kürzen und einfache Effekte nutzen wollen.

Beide Programme sind kostenlos, ohne Abo und ohne Konto nutzbar.

## Was Kdenlive für Premiere-Umsteiger bietet

Kdenlive arbeitet mit einer Zeitleiste aus mehreren Video- und Audiospuren, ähnlich wie Premiere. Typische Funktionen für den Alltag im Studium oder für eigene Projekte:

- Schnitt auf mehreren Spuren mit Werkzeugen zum Trennen, Verschieben und Trimmen von Clips
- Übergänge und Videoeffekte, zum Beispiel Farbkorrektur, Zuschneiden oder Unschärfe
- Keyframes, um Effekte und Positionen im Zeitverlauf zu animieren
- ein eingebauter Titel-Editor für Texteinblendungen
- Audiomixer zum Anpassen der Lautstärke einzelner Spuren
- Proxy-Clips: Kdenlive erzeugt auf Wunsch kleinere Arbeitskopien großer Videodateien, damit der Schnitt auch auf älteren Laptops flüssig bleibt. Beim Rendern wird trotzdem das Originalmaterial verwendet.

Kdenlive liest gängige Formate wie .mp4, .mov, .mkv, .avi und .webm. Fertige Videos exportieren Sie über den Dialog zum Rendern, typischerweise als .mp4, .mkv oder .webm.

## Kdenlive und Shotcut unter Ubuntu installieren

Unter Ubuntu finden Sie beide Programme im App Center: Suchen Sie nach dem Namen und klicken Sie auf Installieren. Alternativ installieren Sie sie im Terminal aus den Ubuntu-Paketquellen:

```bash
sudo apt update
sudo apt install kdenlive
```

Für Shotcut lautet der Befehl entsprechend:

```bash
sudo apt install shotcut
```

Beachten Sie: Die Version aus den Paketquellen einer LTS-Version ist oft nicht die neueste. Für Videoschnitt kann das relevant sein, weil neue Versionen häufig Fehler beheben und die Stabilität verbessern. Das App Center bietet oft eine aktuellere Snap-Version an.

## Installation unter Linux Mint

Linux Mint hat kein App Center, sondern die Anwendungsverwaltung. Dort sind Kdenlive und Shotcut ebenfalls zu finden, häufig sowohl als Systempaket als auch als Flatpak. Die Flatpak-Version ist meist aktueller. Da Flathub unter Linux Mint bereits eingerichtet ist, funktioniert auch die Installation im Terminal direkt:

```bash
flatpak install flathub org.kde.kdenlive
flatpak install flathub org.shotcut.Shotcut
```

Snap-Pakete sind unter Linux Mint standardmäßig nicht aktiviert, daher ist Flatpak dort der übliche Weg.

## Premiere-Projekte lassen sich nicht übernehmen

Ein wichtiger Punkt beim Umstieg: Weder Kdenlive noch Shotcut können Premiere-Projektdateien im Format .prproj öffnen. Bestehende Schnittprojekte müssen Sie in Kdenlive oder Shotcut neu aufbauen. Die eigentlichen Rohdaten (Videoclips, Musik, Bilder) können Sie aber ganz normal weiterverwenden.

Praktische Tipps für den Wechsel:

- Laufende Projekte am besten noch unter Windows in Premiere fertigstellen und als Video exportieren.
- Neue Projekte direkt in Kdenlive beginnen, statt alte Schnitte mühsam nachzubauen.
- Kdenlive vorher unter Windows ausprobieren, da es dort ebenfalls läuft. So gewöhnen Sie sich an die Bedienung, bevor Sie komplett auf Linux wechseln.
- Viele Tastenkürzel unterscheiden sich von Premiere. In den Einstellungen von Kdenlive können Sie Tastenkürzel anpassen.

## Kdenlive oder Shotcut: Welches Programm passt?

Für die meisten Umsteiger von Adobe Premiere ist Kdenlive die passende Antwort, weil es dem Funktionsumfang eines professionellen Schnittprogramms am nächsten kommt. Wenn Sie nur gelegentlich ein kurzes Video für eine Präsentation, ein Referat oder soziale Medien schneiden, ist Shotcut wegen der einfacheren Oberfläche oft der schnellere Einstieg. Da beide Programme frei sind, können Sie ohne Risiko beide installieren und mit einem kleinen Testprojekt vergleichen.
