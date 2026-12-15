# WLAN funktioniert nach der Installation nicht: Schritt für Schritt prüfen

Nach dem Wechsel von Windows zu Linux ist ein fehlendes WLAN eines der häufigsten Probleme. Meist steckt keine große Sache dahinter: Entweder ist das Funkmodul nur ausgeschaltet, oder für den WLAN-Chip fehlt ein passender Treiber. Die folgenden Schritte gehen von Ubuntu aus und nennen Unterschiede zu Linux Mint, wo es sie gibt.

## Schritt 1: Unter Ubuntu prüfen, ob WLAN eingeschaltet ist

Bevor du nach Treibern suchst, lohnt sich ein Blick auf die einfachen Dinge. Unter Ubuntu öffnest du oben rechts die Schnelleinstellungen. Dort sollte WLAN aktiv und der Flugmodus ausgeschaltet sein. Unter Linux Mint findest du das Netzwerk-Symbol unten rechts in der Leiste.

Viele Laptops haben außerdem eine Funktaste (oft eine Fn-Kombination mit Antennensymbol) oder einen kleinen Schalter am Gehäuse. Ob das WLAN blockiert ist, zeigt dieser Befehl im Terminal:

```bash
rfkill list
```

Steht beim WLAN-Eintrag "Soft blocked: yes", ist das Funkmodul per Software gesperrt. Das hebst du so auf:

```bash
sudo rfkill unblock wifi
```

Steht dort "Hard blocked: yes", musst du die Funktaste oder den Schalter am Gerät betätigen. Ein Befehl hilft in diesem Fall nicht.

## Schritt 2: Unter Ubuntu prüfen, ob ein WLAN-Adapter erkannt wird

Als Nächstes klärst du, ob Linux den Adapter überhaupt sieht. Öffne die Einstellungen von Ubuntu. Fehlt dort der Bereich WLAN oder erscheint der Hinweis, dass kein WLAN-Adapter gefunden wurde, erkennt das System keine Drahtlos-Hardware.

Im Terminal geht es genauer:

```bash
ip a
nmcli device status
```

WLAN-Schnittstellen beginnen meist mit "wl", zum Beispiel wlp2s0. Taucht keine solche Schnittstelle auf und zeigt nmcli kein Gerät vom Typ wifi, fehlt sehr wahrscheinlich der Treiber.

## Schritt 3: Den WLAN-Chip und seinen Treiber unter Linux herausfinden

Für eine gezielte Lösung brauchst du den genauen Namen des WLAN-Chips. Bei eingebauten Karten zeigt ihn dieser Befehl:

```bash
lspci -k | grep -A 3 -i network
```

In der Ausgabe stehen Hersteller und Modell, zum Beispiel Intel, Realtek, MediaTek oder Broadcom. Die Zeile "Kernel driver in use" verrät, ob bereits ein Treiber geladen ist. Fehlt diese Zeile, ist kein Treiber aktiv. Bei USB-WLAN-Sticks nutzt du stattdessen:

```bash
lsusb
```

Intel-Chips funktionieren unter Ubuntu fast immer ohne Zusatzarbeit. Bei Broadcom und manchen Realtek-Modellen ist dagegen häufig ein zusätzlicher Treiber nötig.

## Schritt 4: Fehlende WLAN-Treiber unter Ubuntu und Linux Mint installieren

Für die Installation brauchst du vorübergehend eine andere Internetverbindung. Am einfachsten ist ein Netzwerkkabel am Router. Alternativ schließt du ein Android-Smartphone per USB-Kabel an und aktivierst dort USB-Tethering. Ubuntu erkennt das meist sofort als kabelgebundene Verbindung.

Bring das System danach auf den aktuellen Stand, denn ein neuerer Kernel bringt oft schon Unterstützung für deinen Chip mit:

```bash
sudo apt update
sudo apt upgrade
```

Öffne anschließend unter Ubuntu das Programm "Anwendungen & Aktualisierungen" (englisch "Software & Updates") und wechsle in den Reiter "Zusätzliche Treiber". Dort listet Ubuntu proprietäre Treiber auf, die zu deiner Hardware passen, etwa für Broadcom-Karten. Unter Linux Mint heißt das entsprechende Werkzeug "Treiberverwaltung". Unter Ubuntu klappt dieselbe Prüfung auch im Terminal:

```bash
ubuntu-drivers devices
```

Für viele Broadcom-Chips ist das Paket bcmwl-kernel-source der passende Treiber:

```bash
sudo apt install bcmwl-kernel-source
```

Ist Secure Boot aktiv, fragt Ubuntu bei solchen Treibern nach einem Passwort. Beim nächsten Neustart erscheint ein blauer Bildschirm (MOK-Verwaltung), in dem du "Enroll MOK" wählst und dieses Passwort eingibst. Starte nach jeder Treiberinstallation den Rechner neu.

## Schritt 5: Wenn der WLAN-Adapter erkannt wird, aber keine Verbindung klappt

Ist die WLAN-Schnittstelle unter Ubuntu vorhanden, aber die Verbindung scheitert, prüfe zuerst das WLAN-Passwort. In den WLAN-Einstellungen kannst du ein gespeichertes Netzwerk über das Zahnrad-Symbol vergessen und dich danach neu verbinden. Hilft das nicht, starte den Netzwerkdienst neu:

```bash
sudo systemctl restart NetworkManager
```

Führen alle Schritte nicht zum Ziel, suche in Community-Foren und Wikis gezielt nach dem Chip-Namen aus lspci oder lsusb, zusammen mit dem Wort Ubuntu. Mit dem exakten Modell findest du deutlich schneller eine passende Lösung als mit der allgemeinen Beschreibung "WLAN geht nicht".
