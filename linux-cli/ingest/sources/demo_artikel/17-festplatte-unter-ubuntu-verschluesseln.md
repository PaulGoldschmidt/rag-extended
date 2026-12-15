# Festplatte unter Ubuntu verschlüsseln: LUKS bei der Installation und verschlüsselte Ordner

## Festplattenverschlüsselung unter Ubuntu: was LUKS ist

Wer von Windows kommt, kennt vielleicht BitLocker. Unter Ubuntu und den meisten anderen Linux-Distributionen übernimmt LUKS diese Aufgabe. LUKS steht für "Linux Unified Key Setup" und ist der Standard für die vollständige Festplattenverschlüsselung unter Linux. Ist die Festplatte mit LUKS verschlüsselt, fragt Ubuntu bei jedem Start nach einer Passphrase, bevor das System überhaupt hochfährt.

Der Nutzen ist klar: Wird ein Laptop gestohlen oder geht er verloren, kann niemand die Daten auslesen, auch nicht durch Ausbauen der SSD. Wichtig ist aber die Grenze: Die Verschlüsselung schützt die Daten nur, solange der Rechner ausgeschaltet ist. Im laufenden, entsperrten Zustand sind die Dateien ganz normal lesbar. Auf aktuellen Prozessoren mit Hardwareunterstützung für AES merkt man im Alltag kaum einen Geschwindigkeitsunterschied.

## Verschlüsselung bei der Ubuntu-Installation aktivieren

Am einfachsten ist es, die Verschlüsselung direkt bei der Installation von Ubuntu einzuschalten. Der Ablauf im Installer sieht ungefähr so aus:

- Im Schritt "Installationsart" die Option wählen, mit der Ubuntu die gesamte Festplatte nutzt.
- Auf "Erweiterte Funktionen" klicken.
- Dort "LVM und Verschlüsselung" für die neue Ubuntu-Installation aktivieren (die genaue Beschriftung unterscheidet sich je nach Version leicht).
- Eine sichere Passphrase festlegen, die der Installer oft "Sicherheitsschlüssel" nennt.

Ubuntu richtet dann automatisch eine LUKS-verschlüsselte Partition ein und legt darin per LVM die Systempartition an. Nur ein kleiner Startbereich bleibt unverschlüsselt, damit der Rechner überhaupt booten kann.

Zu beachten: Diese bequeme Option gibt es in der Regel nur, wenn Ubuntu die ganze Festplatte bekommt. Bei einer Installation neben Windows (Dualboot) bietet der Installer sie meist nicht direkt an.

Unter Linux Mint funktioniert es sehr ähnlich. Auch dort findet man bei der Wahl der Installationsart den Knopf "Erweiterte Funktionen" und kann LVM zusammen mit der Verschlüsselung der neuen Installation aktivieren.

## LUKS-Verschlüsselung unter Ubuntu prüfen und Passphrase ändern

Ob ein bestehendes Ubuntu-System verschlüsselt ist, zeigt dieser Befehl im Terminal:

```bash
lsblk -f
```

Steht bei einer Partition in der Spalte FSTYPE der Eintrag `crypto_LUKS`, ist sie mit LUKS verschlüsselt.

Die Passphrase lässt sich später ändern. Grafisch geht das mit der Anwendung "Laufwerke": verschlüsselte Partition auswählen, über das Zahnrad-Menü die Passphrase ändern. Im Terminal nutzt man `cryptsetup` und gibt die verschlüsselte Partition an, die `lsblk -f` angezeigt hat (der Gerätename unten ist nur ein Beispiel):

```bash
sudo cryptsetup luksChangeKey /dev/nvme0n1p3
```

Der Befehl fragt zuerst nach der alten und dann nach der neuen Passphrase.

Ganz wichtig: Wer die Passphrase vergisst, kommt nicht mehr an seine Daten. Es gibt keine Hintertür. Die Passphrase gehört daher in einen Passwortmanager oder auf einen Zettel an einem sicheren Ort. Regelmäßige Backups auf ein externes Laufwerk sind trotzdem Pflicht, denn Verschlüsselung ersetzt keine Datensicherung.

## Ubuntu nachträglich verschlüsseln: einzelne Ordner mit gocryptfs oder cryfs

Ein bereits installiertes Ubuntu nachträglich komplett zu verschlüsseln ist deutlich aufwändiger und für Einsteiger nicht empfehlenswert. Der sauberere Weg ist meist: Daten sichern, Ubuntu mit aktivierter Verschlüsselung neu installieren, Daten zurückspielen.

Wer nur bestimmte Dateien schützen möchte, zum Beispiel Unterlagen im Cloud-Ordner, kann stattdessen einzelne Verzeichnisse verschlüsseln, ohne das Gesamtsystem anzufassen. Dafür eignen sich `gocryptfs` und `cryfs`. Beide legen einen verschlüsselten Ordner an, der beim Öffnen als normaler Ordner eingebunden wird. Sie sind in den Paketquellen von Ubuntu enthalten:

```bash
sudo apt install gocryptfs
```

Ein Beispiel mit gocryptfs: Zuerst wird der verschlüsselte Speicherordner angelegt und eingerichtet, dabei fragt gocryptfs nach einem Passwort. Danach wird er in einen leeren Ordner eingebunden:

```bash
mkdir ~/Tresor.verschluesselt ~/Tresor
gocryptfs -init ~/Tresor.verschluesselt
gocryptfs ~/Tresor.verschluesselt ~/Tresor
```

Alles, was man jetzt in `~/Tresor` ablegt, landet verschlüsselt in `~/Tresor.verschluesselt`. Zum Schließen hängt man den Ordner wieder aus:

```bash
fusermount3 -u ~/Tresor
```

Der Unterschied der beiden Programme: gocryptfs verschlüsselt Dateiinhalte und Dateinamen, Dateigrößen und Ordnerstruktur bleiben aber erkennbar. cryfs verbirgt zusätzlich diese Informationen, ist dafür etwas langsamer. Wer lieber mit der Maus arbeitet, kann das Programm Sirikali installieren, das beide Werkzeuge über eine grafische Oberfläche bedient.
