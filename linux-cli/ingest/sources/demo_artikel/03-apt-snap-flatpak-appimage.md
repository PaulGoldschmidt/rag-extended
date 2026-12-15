# APT, Snap, Flatpak und AppImage: Software unter Ubuntu installieren

Wer von Windows kommt, lädt Programme meist als Installationsdatei von einer Webseite herunter. Unter Ubuntu gibt es stattdessen mehrere Paketformate nebeneinander. Dieser Artikel erklärt die Unterschiede zwischen APT, Snap, Flatpak und AppImage und gibt eine einfache Faustregel, wann welches Format sinnvoll ist.

## APT: die klassische Paketverwaltung von Ubuntu

APT ist die Paketverwaltung, die Ubuntu von Debian übernommen hat. Sie installiert Pakete im Format .deb aus den offiziellen Paketquellen der Distribution. Die Programme werden fest ins System eingebunden und teilen sich gemeinsame Bibliotheken. Das spart Speicherplatz, und APT löst Abhängigkeiten automatisch auf.

Der Nachteil: Die Programmversionen sind an die jeweilige Ubuntu-Version gebunden. Innerhalb einer Version gibt es Sicherheitsupdates, aber meist keine neuen Hauptversionen einer Anwendung. Für Systemwerkzeuge und Kommandozeilenprogramme ist das eher ein Vorteil, weil sie stabil bleiben.

Typische APT-Befehle unter Ubuntu und Linux Mint:

```bash
sudo apt update            # Paketlisten aktualisieren
apt search htop            # nach einem Paket suchen
sudo apt install htop      # Paket installieren
sudo apt upgrade           # alle installierten Pakete aktualisieren
sudo apt remove htop       # Paket entfernen
```

## Snap: das Containerformat von Canonical unter Ubuntu

Snap wurde von Canonical entwickelt, der Firma hinter Ubuntu. Ein Snap-Paket bringt seine eigenen Abhängigkeiten mit und läuft in einer Sandbox, also abgeschottet vom restlichen System. Dadurch funktioniert dasselbe Paket auf vielen Distributionen gleich, und Entwickler können neue Versionen direkt ausliefern. Snaps aktualisieren sich automatisch im Hintergrund.

Unter Ubuntu ist Snap vorinstalliert. Die vorinstallierte Softwareverwaltung zeigt vor allem Snaps an, und auch Firefox wird unter Ubuntu standardmäßig als Snap ausgeliefert. Nachteile sind ein höherer Platzbedarf, ein etwas langsamerer erster Programmstart und ein Store, den Canonical zentral betreibt.

```bash
snap find vlc              # im Snap Store suchen
sudo snap install vlc      # Snap installieren
snap list                  # installierte Snaps anzeigen
sudo snap refresh          # Updates sofort einspielen
sudo snap remove vlc       # Snap entfernen
```

Linux Mint verzichtet bewusst auf Snap: Es ist dort nicht vorinstalliert und wird standardmäßig blockiert. Mint setzt stattdessen auf Flatpak.

## Flatpak und Flathub unter Ubuntu und Linux Mint

Flatpak verfolgt eine ähnliche Idee wie Snap: Anwendungen laufen in einer Sandbox und bringen ihre Abhängigkeiten mit. Flatpak wird aber von der Community entwickelt und ist nicht an eine einzelne Firma gebunden. Die wichtigste Quelle ist Flathub, ein zentrales Verzeichnis mit sehr vielen Desktop-Anwendungen. Gemeinsame Grundlagen wie Grafikbibliotheken liegen in sogenannten Runtimes, die sich mehrere Programme teilen.

Unter Linux Mint ist Flatpak samt Flathub bereits eingerichtet, die Anwendungsverwaltung zeigt Flatpaks direkt an. Unter Ubuntu muss Flatpak zuerst installiert werden:

```bash
sudo apt install flatpak
sudo apt install gnome-software-plugin-flatpak
```

Das zweite Paket ist optional und macht Flatpaks in der grafischen Anwendung GNOME Software sichtbar. Danach wird Flathub einmalig als Quelle hinzugefügt, den passenden Befehl nennt die Einrichtungsanleitung von Flathub für Ubuntu. Anschließend den Rechner neu starten. Danach funktionieren zum Beispiel diese Befehle:

```bash
flatpak install flathub org.gimp.GIMP   # GIMP aus Flathub installieren
flatpak run org.gimp.GIMP               # Programm starten
flatpak update                          # alle Flatpaks aktualisieren
flatpak list                            # installierte Flatpaks anzeigen
```

Installierte Flatpaks erscheinen ganz normal im Anwendungsmenü.

## AppImage: Programme als einzelne Datei unter Linux

Ein AppImage ist eine einzelne Datei, die das Programm samt Abhängigkeiten enthält. Es wird nicht installiert, sondern direkt ausgeführt, ähnlich einer portablen Programmversion unter Windows. Das ist praktisch, um eine Anwendung kurz zu testen oder eine bestimmte Version zu nutzen. Es gibt aber keine zentrale Paketquelle und meist keine automatischen Updates. Außerdem läuft ein AppImage normalerweise ohne Sandbox. Lade AppImages deshalb nur von der offiziellen Seite des Herstellers herunter.

So startest du ein AppImage unter Ubuntu:

```bash
chmod +x Programm.AppImage   # Datei ausführbar machen
./Programm.AppImage          # Programm starten
```

Im Dateimanager lässt sich die Datei auch über ihre Eigenschaften als ausführbar markieren. Viele AppImages benötigen FUSE in Version 2, das auf neueren Ubuntu-Versionen nicht mehr vorinstalliert ist. Das Paket heißt je nach Version libfuse2 oder libfuse2t64. Startet ein AppImage nicht, hilft meist die Installation dieses Pakets mit APT.

## Faustregel: Wann APT, Snap, Flatpak oder AppImage?

- APT für Systemwerkzeuge, Kommandozeilenprogramme und Entwicklungswerkzeuge wie Compiler. Sie sind so am besten ins System integriert.
- Flatpak oder Snap für Desktop-Anwendungen, besonders wenn du eine aktuellere Version als in den Paketquellen möchtest, etwa bei Messengern oder Grafikprogrammen. Unter Ubuntu ist Snap schon vorhanden, unter Linux Mint ist Flatpak der naheliegende Weg.
- AppImage nur, wenn ein Programm in keinem anderen Format angeboten wird oder du eine Version nur kurz ausprobieren willst.
- Installiere dasselbe Programm nicht parallel in mehreren Formaten. Sonst erscheinen doppelte Einträge im Menü, und Einstellungen liegen an verschiedenen Orten.

Mit `snap list`, `flatpak list` und `apt list --installed` prüfst du, in welchem Format ein Programm auf deinem Ubuntu installiert ist.
