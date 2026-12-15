# Unter Ubuntu auf die Windows-Partition zugreifen

Wer Ubuntu neben Windows installiert hat (Dual-Boot), möchte oft an Dokumente, Fotos oder Downloads auf der Windows-Partition herankommen. Das klappt in der Regel ohne zusätzliche Software, denn Windows speichert seine Daten im Dateisystem NTFS, und Ubuntu kann NTFS lesen und beschreiben. Eine Sache solltest du vorher in Windows erledigen: den Schnellstart ausschalten. Warum das wichtig ist, erklärt der Abschnitt weiter unten.

## NTFS-Unterstützung unter Ubuntu und Linux Mint

Ubuntu und Linux Mint bringen die Unterstützung für NTFS von Haus aus mit. Das Paket ntfs-3g ist standardmäßig installiert und sorgt dafür, dass Linux Windows-Partitionen lesen und beschreiben kann. Du musst also nichts nachinstallieren. Der Zugriff funktioniert im Alltag zuverlässig, solange Windows vorher vollständig heruntergefahren wurde. Genau an diesem Punkt entstehen die meisten Probleme.

## Windows-Partition im Dateimanager von Ubuntu öffnen

Der einfachste Weg unter Ubuntu führt über den Dateimanager "Dateien" (Nautilus). Die Windows-Partition erscheint dort als eigener Eintrag, meist mit ihrer Größe oder einem Namen wie "Windows" oder "OS". Je nach Ubuntu-Version steht sie direkt in der Seitenleiste oder unter einem Punkt wie "Andere Orte". Ein Klick auf den Eintrag bindet die Partition ein (unter Linux sagt man "einhängen"). Eventuell fragt Ubuntu dabei nach deinem Passwort.

Unter Linux Mint heißt der Dateimanager Nemo. Dort findest du die Windows-Partition in der Seitenleiste im Bereich "Geräte", auch hier genügt ein Klick.

Nach dem Einhängen liegt die Partition unter /media/ gefolgt von deinem Benutzernamen und dem Namen der Partition. Deine eigenen Windows-Dateien findest du im Ordner "Users" und darin in deinem Windows-Benutzerordner. Zum Aushängen klickst du in der Seitenleiste auf das kleine Auswurf-Symbol neben dem Eintrag.

## Schnellstart in Windows deaktivieren, damit Ubuntu sicher schreiben kann

Windows fährt mit aktiviertem Schnellstart nicht wirklich herunter. Es sichert einen Teil des Systemzustands ähnlich wie beim Ruhezustand und lässt die NTFS-Partition in einem Zustand zurück, den Linux als inkonsistent ansieht. Ubuntu bindet die Partition dann oft nur lesend ein oder verweigert das Einhängen ganz. Änderst du in diesem Zustand trotzdem Dateien, kann Windows beim nächsten Start Teile davon überschreiben. Im schlimmsten Fall droht Datenverlust.

So schaltest du den Schnellstart in Windows ab:

- Die Systemsteuerung öffnen und "Energieoptionen" wählen.
- Links auf "Auswählen, was beim Drücken des Netzschalters geschehen soll" klicken.
- Auf "Einige Einstellungen sind momentan nicht verfügbar" klicken (dafür sind Administratorrechte nötig).
- Den Haken bei "Schnellstart aktivieren (empfohlen)" entfernen und die Änderungen speichern.

Der Ruhezustand von Windows hat denselben Effekt. Fahre Windows deshalb vor dem Wechsel zu Ubuntu immer vollständig herunter. Ein vollständiges Herunterfahren erreichst du auch einmalig, indem du beim Klick auf "Herunterfahren" die Umschalttaste gedrückt hältst. Nach großen Windows-Updates lohnt sich ein kurzer Kontrollblick, ob der Schnellstart noch ausgeschaltet ist.

## Windows-Partition unter Ubuntu im Terminal nur lesend einbinden

Bist du unsicher, ob Windows sauber heruntergefahren wurde, bindest du die Partition unter Ubuntu nur lesend ein. Dann kannst du Dateien herauskopieren, aber nichts auf der Windows-Partition verändern. Zuerst findest du heraus, welche Partition die richtige ist:

```bash
lsblk -f
```

Suche in der Spalte FSTYPE nach "ntfs". Kleine NTFS-Partitionen von wenigen hundert Megabyte enthalten meist die Windows-Wiederherstellung, die große Partition ist das eigentliche Laufwerk C:. Ihren Namen (zum Beispiel nvme0n1p3 oder sda3) setzt du in die folgenden Befehle ein:

```bash
sudo mkdir -p /mnt/windows
sudo mount -t ntfs-3g -o ro /dev/nvme0n1p3 /mnt/windows
```

Die Option ro steht für "read only", also nur lesen. Deine Dateien liegen danach unter /mnt/windows. Wenn du fertig bist, hängst du die Partition wieder aus:

```bash
sudo umount /mnt/windows
```

## Häufige Stolpersteine mit der Windows-Partition unter Ubuntu

- BitLocker: Ist das Windows-Laufwerk mit BitLocker oder der Geräteverschlüsselung von Windows geschützt, sieht Ubuntu nur verschlüsselte Daten. Ohne den BitLocker-Wiederherstellungsschlüssel (er ist oft im Microsoft-Konto hinterlegt) kommst du von Ubuntu aus nicht an die Dateien.
- Systemordner: Ändere oder lösche nichts in Ordnern wie "Windows" oder "Program Files". Kopiere nur deine eigenen Dateien aus dem Benutzerordner.
- Dateirechte: NTFS kennt die Linux-Dateirechte nicht. Lege deshalb keine Linux-Programme oder Konfigurationsdateien auf der Windows-Partition ab, sondern nutze sie nur für den Datenaustausch.
- Fehlermeldung beim Einhängen: Meldet Ubuntu, dass Windows im Ruhezustand ist oder das Dateisystem unsauber ist, starte Windows noch einmal und fahre es vollständig herunter.
