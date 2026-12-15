# Von Windows zu Ubuntu: die wichtigsten Unterschiede im Alltag

Wer von Windows auf Ubuntu umsteigt, findet sich auf dem Desktop meist schnell zurecht: Es gibt Fenster, einen Dateimanager, einen Browser und eine Anwendungsübersicht statt des Startmenüs. Die größten Unterschiede liegen weniger in der Optik als in drei Bereichen: wie Software auf den Rechner kommt, wie Dateien und Rechte organisiert sind und welche Rolle das Terminal spielt. Dieser Artikel erklärt diese Punkte für Ubuntu Desktop und nennt die Stellen, an denen Linux Mint anders aussieht.

## Software installieren unter Ubuntu: Paketverwaltung statt .exe-Datei

Unter Windows lädt man Programme oft einzeln von Herstellerseiten herunter und startet einen Installer. Unter Ubuntu ist das die Ausnahme. Programme kommen aus zentralen, geprüften Paketquellen, und die Paketverwaltung kümmert sich um Download, Installation, Abhängigkeiten und spätere Updates.

Für den Einstieg gibt es drei Wege:

- Das App-Zentrum: eine grafische Oberfläche ähnlich einem App-Store. Programm suchen, auf "Installieren" klicken, Passwort eingeben, fertig.
- APT: die klassische Paketverwaltung von Ubuntu, die meist im Terminal genutzt wird.
- Snap und Flatpak: Paketformate, die ein Programm samt seinen Bibliotheken mitbringen. Ubuntu setzt standardmäßig auf Snap, Flatpak lässt sich nachrüsten.

Ein Programm per APT zu installieren sieht zum Beispiel so aus:

```bash
sudo apt update
sudo apt install vlc
```

Der erste Befehl aktualisiert die Liste der verfügbaren Pakete, der zweite installiert den VLC-Mediaplayer. Wer ein gewohntes Windows-Programm nicht im App-Zentrum findet, sucht am besten nach einer freien Alternative, statt wahllos Dateien aus dem Internet zu installieren.

## Dateisystem und Rechte unter Ubuntu

Ubuntu kennt keine Laufwerksbuchstaben wie C: oder D:. Alles hängt in einem einzigen Verzeichnisbaum, der beim Wurzelverzeichnis "/" beginnt. Die eigenen Dateien liegen im persönlichen Ordner (Home-Verzeichnis) unter /home/benutzername, dort finden sich auch Ordner wie Dokumente, Bilder und Downloads. USB-Sticks und externe Festplatten erscheinen im Dateimanager in der Seitenleiste und werden unter /media/benutzername eingebunden.

Linux trennt dabei strikt zwischen dem eigenen Bereich und dem System:

- Im Home-Verzeichnis darf man frei lesen, schreiben und löschen.
- Systemordner wie /etc oder /usr gehören dem Administrator (root). Normale Benutzer können sie meist lesen, aber nicht verändern.
- Für Änderungen am System, etwa Installationen oder Updates, fragt Ubuntu nach dem eigenen Passwort. Im Terminal geschieht das über den Befehl sudo.

Diese Rechte schützen das System: Ein versehentlicher Klick oder ein Schadprogramm im Benutzerkonto kann nicht ohne Weiteres Systemdateien beschädigen. Das Passwort sollte man deshalb nur eingeben, wenn man selbst eine Änderung angestoßen hat und weiß, was sie bewirkt.

Zwei weitere Eigenheiten: Linux unterscheidet bei Dateinamen zwischen Groß- und Kleinschreibung, "Notizen.txt" und "notizen.txt" sind also zwei verschiedene Dateien. Außerdem sind Dateien und Ordner versteckt, deren Name mit einem Punkt beginnt. Im Dateimanager blendet die Tastenkombination Strg+H sie ein und aus.

## Das Terminal unter Ubuntu: hilfreich, aber kein Muss

Das Terminal ist unter Linux deutlich präsenter als die Eingabeaufforderung unter Windows. Viele Anleitungen zeigen Befehle, weil sie sich exakt kopieren lassen und auf jeder Ubuntu-Installation gleich funktionieren. Für den Alltag ist es trotzdem keine Pflicht: Der GNOME-Desktop von Ubuntu deckt Surfen, Office, Dateiverwaltung, Einstellungen und Updates vollständig grafisch ab.

Geöffnet wird das Terminal mit Strg+Alt+T oder über die Anwendungsübersicht. Ein paar harmlose Befehle zum Ausprobieren:

```bash
pwd
ls
cd Dokumente
```

pwd zeigt den aktuellen Ordner, ls listet dessen Inhalt auf und cd wechselt in einen anderen Ordner. Ein guter Grundsatz für Einsteiger: nur Befehle ausführen, die man versteht, und bei sudo besonders genau hinschauen.

## Updates, Office-Dateien und Hardware unter Ubuntu

Updates erledigt unter Ubuntu die Paketverwaltung für das gesamte System auf einmal: Betriebssystem und installierte Programme werden gemeinsam aktualisiert. Die Anwendung "Software-Aktualisierung" meldet sich von selbst, alternativ geht es im Terminal:

```bash
sudo apt update
sudo apt upgrade
```

Snap-Pakete aktualisieren sich zusätzlich automatisch im Hintergrund.

Vorhandene Office-Dokumente lassen sich weiter nutzen. LibreOffice öffnet und speichert .docx-, .xlsx- und .pptx-Dateien. Es ist bei vielen Installationen bereits dabei und lässt sich sonst über das App-Zentrum nachinstallieren. Bei komplexen Layouts können kleine Abweichungen auftreten.

USB-Sticks, Mäuse, Tastaturen und die meisten Drucker werden in der Regel ohne separate Treiberinstallation erkannt, weil die nötigen Treiber bereits im System enthalten sind. Für manche Grafikkarten oder WLAN-Chips bietet das Werkzeug "Zusätzliche Treiber" passende proprietäre Treiber an.

## Was bei Linux Mint anders ist

Linux Mint basiert auf Ubuntu, die Grundlagen zu Paketverwaltung, Rechten und Terminal gelten dort genauso. Unterschiede gibt es vor allem bei der Oberfläche:

- Der Cinnamon-Desktop ist mit Startmenü unten links und Taskleiste stark an Windows angelehnt.
- Programme installiert man über die "Anwendungsverwaltung". Sie bietet APT-Pakete und Flatpaks an, Snap ist ab Werk deaktiviert.
- Updates laufen über die "Aktualisierungsverwaltung".
- LibreOffice ist bei Linux Mint vorinstalliert.
