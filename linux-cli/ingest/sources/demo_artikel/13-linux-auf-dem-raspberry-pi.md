# Welche Linux-Distribution läuft am besten auf einem Raspberry Pi?

## Raspberry Pi OS: die Standardwahl für den Raspberry Pi

Für die meisten Einsteiger ist Raspberry Pi OS die beste Wahl auf einem Raspberry Pi. Es ist das offizielle Betriebssystem, das direkt von den Machern des Raspberry Pi gepflegt wird. Technisch basiert Raspberry Pi OS auf Debian, also auf derselben Familie, zu der auch Ubuntu und Linux Mint gehören. Wer schon ein wenig mit Ubuntu gearbeitet hat, findet sich deshalb schnell zurecht: Programme werden ebenfalls mit `apt` installiert, und viele Befehle sind identisch.

Der größte Vorteil von Raspberry Pi OS ist die Hardware-Unterstützung. Grafik, WLAN, Bluetooth, Kameramodule und die GPIO-Pins zum Basteln sind genau auf die Platine abgestimmt und funktionieren ohne Nacharbeit. Neue Modelle werden hier zuerst unterstützt, und die meisten Anleitungen für Bastelprojekte gehen davon aus, dass Raspberry Pi OS installiert ist.

Raspberry Pi OS gibt es in mehreren Varianten:

- mit Desktop, für den Einsatz mit Monitor, Maus und Tastatur
- mit Desktop und zusätzlicher empfohlener Software, etwa für Schule und Lernen
- als Lite-Variante ohne grafische Oberfläche, ideal für kleine Server, die nur per Netzwerk bedient werden

Auf neueren Modellen empfiehlt sich die 64-Bit-Version, ältere Platinen mit wenig Arbeitsspeicher laufen auch mit der 32-Bit-Version gut.

## Ubuntu auf dem Raspberry Pi: dasselbe System wie auf dem Laptop

Wer auf dem Laptop bereits Ubuntu nutzt und auf dem Raspberry Pi die gleiche Umgebung haben möchte, kann Ubuntu für Raspberry Pi installieren. Canonical bietet dafür sowohl Ubuntu Server als auch Ubuntu Desktop für die ARM-Architektur an. Der Vorteil: gleiche Paketversionen, gleiche Werkzeuge und gleiche Gewohnheiten auf beiden Geräten. Für die Desktop-Variante sollte es allerdings ein neueres Modell mit ausreichend Arbeitsspeicher sein, auf älteren Platinen fühlt sich die Oberfläche träge an.

Ein Unterschied zum Laptop betrifft Linux Mint: Für Mint gibt es keine offizielle Version für ARM-Prozessoren, sie läuft also nicht auf dem Raspberry Pi. Wer am PC Mint verwendet, greift auf dem Pi am besten zu Raspberry Pi OS, das sich durch die gemeinsame Debian-Basis sehr ähnlich anfühlt.

## DietPi für schlanke Server und NAS auf dem Raspberry Pi

Soll der Raspberry Pi als Dauerläufer im Hintergrund arbeiten, zum Beispiel als kleiner Dateiserver (NAS), Medienserver oder Werbeblocker im Heimnetz, ist DietPi eine beliebte Alternative. DietPi basiert ebenfalls auf Debian, ist aber stark abgespeckt und braucht sehr wenig Arbeitsspeicher und Speicherplatz. Über ein menügeführtes Werkzeug lassen sich gängige Serverdienste mit wenigen Auswahlschritten einrichten, ohne alles von Hand konfigurieren zu müssen. Für den Einstieg mit Desktop ist DietPi weniger geeignet, für Server- und NAS-Szenarien dagegen sehr praktisch.

## Raspberry Pi OS oder Ubuntu mit dem Raspberry Pi Imager installieren

Am einfachsten installieren Sie ein System mit dem Raspberry Pi Imager. Das Programm gibt es für Windows, macOS und Ubuntu. Der Ablauf:

- Modell des Raspberry Pi auswählen
- Betriebssystem auswählen, zum Beispiel Raspberry Pi OS, Ubuntu oder eine andere Distribution aus der Liste
- microSD-Karte als Ziel wählen
- in den Einstellungen Benutzername, Passwort, WLAN und Tastaturlayout festlegen und bei Bedarf SSH aktivieren

Auf Ubuntu lässt sich der Imager direkt aus den Paketquellen installieren:

```bash
sudo apt install rpi-imager
```

Die Voreinstellungen sind besonders nützlich, wenn der Raspberry Pi ohne Monitor betrieben werden soll. Dann ist er nach dem ersten Start direkt im Netzwerk erreichbar.

## Nach dem ersten Start auf dem Raspberry Pi: System prüfen und aktualisieren

Nach dem ersten Start lohnt sich ein Blick darauf, welches System und welche Architektur tatsächlich laufen:

```bash
cat /etc/os-release
uname -m
```

Zeigt `uname -m` den Wert `aarch64`, läuft ein 64-Bit-System. Anschließend sollten Sie das System auf den neuesten Stand bringen, das funktioniert unter Raspberry Pi OS und Ubuntu gleich:

```bash
sudo apt update
sudo apt full-upgrade
```

Unter Raspberry Pi OS gibt es zusätzlich ein Konfigurationswerkzeug im Terminal, mit dem sich Einstellungen wie Hostname, Schnittstellen oder Lokalisierung bequem ändern lassen:

```bash
sudo raspi-config
```

Kurz zusammengefasst: Raspberry Pi OS ist die sichere Standardwahl, Ubuntu passt für alle, die dasselbe System wie auf dem Laptop wollen, und DietPi ist ideal für schlanke Server.
