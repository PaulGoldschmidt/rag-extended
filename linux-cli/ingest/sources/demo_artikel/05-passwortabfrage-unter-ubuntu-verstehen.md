# Warum Ubuntu nach dem Passwort fragt, obwohl Sie angemeldet sind

## Anmeldung und Administratorrechte sind unter Ubuntu getrennt

Wer von Windows kommt, wundert sich oft: Man ist doch längst angemeldet, und trotzdem fragt Ubuntu erneut nach dem Passwort. Der Grund ist eine klare Trennung zwischen zwei Arten von Tätigkeiten. Alltägliche Arbeit wie Dateien im eigenen Persönlichen Ordner speichern, im Browser surfen oder Programme starten läuft mit Ihren normalen Benutzerrechten. Dafür ist keine weitere Abfrage nötig.

Sobald eine Aktion aber das System selbst verändert, braucht sie Administratorrechte. Ubuntu gibt diese Rechte nicht dauerhaft, sondern nur auf Nachfrage und nur für die konkrete Aktion. Deshalb erscheint die Passwortabfrage genau in solchen Momenten. Das ähnelt der Benutzerkontensteuerung unter Windows, bei der ebenfalls ein Fenster um Bestätigung bittet, nur verlangt Ubuntu dabei das Passwort statt eines einfachen Klicks.

Wichtig: Ubuntu verwendet standardmäßig kein separates Root-Passwort. Gemeint ist immer Ihr eigenes Anmeldepasswort. Das gilt genauso für Linux Mint.

## Typische Situationen mit Passwortabfrage unter Ubuntu

Ubuntu fragt in der Regel dann nach dem Passwort, wenn Sie:

- Programme über das App Center oder im Terminal installieren oder entfernen
- Systemupdates über die Aktualisierungsverwaltung einspielen
- Treiber einrichten, zum Beispiel für die Grafikkarte
- Systemdateien außerhalb Ihres Persönlichen Ordners bearbeiten
- weitere Benutzerkonten anlegen oder Einstellungen für alle Benutzer ändern
- interne Festplatten oder Partitionen einbinden, die nicht Ihnen gehören

Daneben gibt es zwei Fälle, die nichts mit Administratorrechten zu tun haben, aber ebenfalls zur Passworteingabe führen. Erstens sperrt sich der Bildschirm nach einer Weile ohne Aktivität, danach ist zum Entsperren das Passwort nötig. Zweitens fragt Ubuntu manchmal nach dem Passwort für den Schlüsselbund. Das passiert vor allem, wenn die automatische Anmeldung aktiviert ist: Dann wird der Schlüsselbund mit gespeicherten WLAN- oder Browser-Passwörtern beim Start nicht automatisch entsperrt, und eine Anwendung bittet später darum.

## Passwortabfrage im Terminal mit sudo

Im Terminal stellen Sie einem Befehl das Wort `sudo` voran, wenn er Administratorrechte braucht. Ein typisches Beispiel ist das Aktualisieren der Paketlisten und das Installieren eines Programms:

```bash
sudo apt update
sudo apt install vlc
```

Beim ersten `sudo` fragt das Terminal nach Ihrem Passwort. Unter Ubuntu erscheinen beim Tippen oft keine Zeichen, nicht einmal Sternchen. Das ist kein Fehler: Tippen Sie das Passwort einfach blind und drücken Sie Enter. Linux Mint zeigt dagegen Sternchen an, damit Anfänger sehen, dass die Eingabe ankommt.

Nach erfolgreicher Eingabe merkt sich `sudo` die Bestätigung für einige Minuten im selben Terminalfenster. Folgebefehle laufen in dieser Zeit ohne neue Abfrage. Wenn Sie die gespeicherte Bestätigung sofort verwerfen möchten, hilft dieser Befehl:

```bash
sudo -k
```

Ob Ihr Konto überhaupt `sudo` verwenden darf, sehen Sie an den Gruppen, in denen Sie Mitglied sind. Das bei der Installation angelegte Konto gehört unter Ubuntu automatisch zur Gruppe `sudo`:

```bash
groups
```

## Passwortabfrage in der grafischen Oberfläche unter Ubuntu

Auch ohne Terminal kommt die Abfrage vor, dann als kleines Fenster auf dem Desktop. Dahinter steckt ein Dienst namens polkit. Er entscheidet, welche Programme welche Systemaktionen ausführen dürfen, und verlangt bei Bedarf Ihr Passwort. Im Ergebnis ist das dasselbe Prinzip wie bei `sudo`: Ohne Ihre ausdrückliche Bestätigung bekommt keine Anwendung erweiterte Rechte.

In den Einstellungen von Ubuntu sehen Sie manchmal zusätzlich eine Schaltfläche zum Entsperren, etwa im Bereich für Benutzer. Erst nach der Passworteingabe lassen sich dort Änderungen vornehmen, die das ganze System betreffen.

## Warum die Passwortabfrage Sie schützt

Die wiederholte Abfrage wirkt zunächst lästig, ist aber eine bewusste Schutzmaßnahme:

- Ein versehentlicher Klick oder ein falsch eingetippter Befehl kann das System nicht unbemerkt verändern.
- Schadsoftware, die mit Ihren normalen Rechten läuft, kann ohne Ihre Erlaubnis keine Systembereiche manipulieren.
- Andere Personen an Ihrem entsperrten Rechner können nicht einfach Software installieren oder Einstellungen für alle ändern.

Ein paar Gewohnheiten helfen im Alltag:

- Geben Sie Ihr Passwort nur ein, wenn Sie wissen, welche Aktion Sie gerade ausgelöst haben. Erscheint eine Abfrage aus heiterem Himmel, brechen Sie lieber ab.
- Verwenden Sie `sudo` nur für Befehle, die es wirklich brauchen, und nicht aus Gewohnheit vor jedem Befehl.
- Starten Sie normale grafische Programme nicht mit `sudo`, weil sonst Dateien in Ihrem Persönlichen Ordner dem Administrator gehören können.
- Wählen Sie ein Passwort, das Sie bequem tippen können, aber nicht leicht zu erraten ist, denn Sie werden es häufiger brauchen als unter Windows.
