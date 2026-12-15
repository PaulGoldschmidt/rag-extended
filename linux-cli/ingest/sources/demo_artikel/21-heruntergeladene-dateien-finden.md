# Heruntergeladene Dateien unter Ubuntu finden

## Der Ordner "Downloads" unter Ubuntu

Unter Windows landen Dateien aus dem Browser normalerweise in `C:\Users\<Name>\Downloads`. Ubuntu macht es sehr ähnlich: Jeder Benutzer hat ein persönliches Verzeichnis, den sogenannten Home-Ordner, und darin liegt standardmäßig der Ordner "Downloads". Der vollständige Pfad lautet:

```bash
/home/<benutzername>/Downloads
```

Statt `/home/<benutzername>` schreibt man unter Linux oft einfach eine Tilde `~`. Die Kurzform `~/Downloads` meint also genau denselben Ordner. Die Tilde tippt man auf einer deutschen Tastatur mit AltGr und der Plus-Taste.

Auch wenn Ubuntu auf Deutsch eingestellt ist, heißt der Ordner "Downloads". Andere Standardordner werden dagegen übersetzt, zum Beispiel "Dokumente", "Bilder" und "Musik". Wichtig für Umsteiger: Linux unterscheidet Groß- und Kleinschreibung. "Downloads" und "downloads" wären zwei verschiedene Ordner.

## Heruntergeladene Dateien im Dateimanager von Ubuntu öffnen

Der Dateimanager heißt unter Ubuntu "Dateien". Man startet ihn über das Ordnersymbol im Dock oder drückt die Super-Taste (die Windows-Taste) und tippt "Dateien". In der Seitenleiste links steht der Eintrag "Downloads". Ein Klick darauf zeigt alle heruntergeladenen Dateien.

Ein paar nützliche Handgriffe in "Dateien":

- Mit der Listenansicht und einem Klick auf die Spalte "Geändert" stehen die neuesten Downloads oben.
- Wer einfach lostippt, startet eine Suche im aktuellen Ordner. So findet man eine bestimmte Datei schnell, auch wenn der Download-Ordner sehr voll ist.
- Mit Strg+L erscheint eine Adresszeile, in die man einen Pfad wie `~/Downloads` direkt eingeben kann.

Unter Linux Mint funktioniert das genauso, nur heißt der Dateimanager dort je nach Edition anders, unter Cinnamon zum Beispiel "Nemo". Auch dort steht "Downloads" in der Seitenleiste.

## Downloads unter Ubuntu im Terminal finden

Im Terminal wechselt man mit `cd` in den Download-Ordner und lässt sich den Inhalt anzeigen. Die Option `-lt` sortiert nach Änderungszeit, die neuesten Dateien stehen also oben:

```bash
cd ~/Downloads
ls -lt
```

Den Ordner direkt im grafischen Dateimanager öffnen kann man vom Terminal aus mit:

```bash
xdg-open ~/Downloads
```

Wer sich nicht sicher ist, welcher Ordner auf dem eigenen System als Download-Ordner eingetragen ist, fragt das so ab:

```bash
xdg-user-dir DOWNLOAD
```

Der Befehl gibt den vollständigen Pfad aus. Das ist praktisch, falls der Ordner einmal umbenannt oder verschoben wurde.

Ist eine Datei gar nicht im Download-Ordner, hilft eine Suche im gesamten Home-Ordner. Die Option `-iname` ignoriert dabei Groß- und Kleinschreibung, die Sternchen stehen für beliebige Zeichen davor und danach:

```bash
find ~ -iname "*rechnung*"
```

## Den Download-Ordner im Browser ändern

Wohin eine Datei gespeichert wird, entscheidet der Browser. Unter Ubuntu ist Firefox vorinstalliert, und auch er nutzt standardmäßig `~/Downloads`. Den Speicherort ändert man in Firefox so: Menü öffnen, "Einstellungen" wählen, im Bereich "Allgemein" zum Abschnitt "Dateien und Anwendungen" scrollen. Dort lässt sich ein anderer Ordner festlegen oder einstellen, dass Firefox jedes Mal nachfragt, wo eine Datei gespeichert werden soll.

Die Liste der letzten Downloads zeigt Firefox über das Pfeilsymbol in der Symbolleiste. Ein Klick auf das Ordnersymbol neben einem Eintrag öffnet den passenden Ordner direkt im Dateimanager. Das ist der schnellste Weg, wenn man nicht mehr weiß, wo eine Datei gelandet ist.

Andere Browser wie Chromium oder Google Chrome haben in ihren Einstellungen ebenfalls einen Bereich "Downloads", in dem der Speicherort festgelegt wird. Jeder Browser speichert diese Einstellung für sich. Wer zwei Browser nutzt und bei einem den Ordner ändert, findet die Dateien des anderen weiterhin in `~/Downloads`.

## Ordnung im Download-Ordner unter Ubuntu

Der Download-Ordner wird schnell voll, weil Browser, Mailprogramme und Messenger dort ablegen. Ubuntu räumt ihn nicht von selbst auf. Es lohnt sich, wichtige Dateien regelmäßig in passende Ordner wie "Dokumente" oder "Bilder" zu verschieben und Installationsdateien, die man nicht mehr braucht, in den Papierkorb zu legen. Im Dateimanager geht das mit der Entf-Taste. Gelöschte Dateien bleiben im Papierkorb, bis man ihn leert, und lassen sich bis dahin wiederherstellen.
