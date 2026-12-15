# Welches Linux passt auf mein Smartphone?

## Linux auf dem Smartphone: was ist realistisch?

Wer am Laptop von Windows auf Ubuntu oder Linux Mint umgestiegen ist, fragt sich oft, ob das auch auf dem Smartphone geht. Die ehrliche Antwort: Ein klassisches Desktop-Linux wie Ubuntu lässt sich auf den meisten Handys nicht einfach installieren. Android selbst nutzt zwar den Linux-Kernel, ist aber stark auf Google-Dienste ausgerichtet. Für Einsteigerinnen und Einsteiger ist deshalb meist ein freies, datensparsames Android-System der beste Weg. Es sieht vertraut aus, die gewohnten Apps laufen weiterhin, und die Abhängigkeit von Google sinkt deutlich.

Die wichtigsten Optionen für das Smartphone sind:

- /e/OS (Murena): der einfachste Einstieg, auch vorinstalliert kaufbar
- LineageOS: freies Android für viele vorhandene Geräte
- GrapheneOS: maximaler Datenschutz, nur für Google-Pixel-Geräte
- PostmarketOS: echtes mobiles Linux, vor allem für Bastler auf dem PinePhone

## /e/OS: der einfachste Einstieg für das Smartphone

/e/OS ist ein Android ohne Google, entwickelt von der e Foundation und vertrieben von der Firma Murena. Optisch und in der Bedienung ist es sehr nah an einem normalen Android. Statt der Google-Dienste kommt eine freie Ersatzschicht (microG) zum Einsatz, sodass viele gewohnte Apps trotzdem funktionieren. Apps installiert man über einen eigenen Store, der sowohl freie als auch bekannte Apps anbietet.

Der große Vorteil für Umsteiger: Man muss nichts selbst flashen. Murena verkauft Smartphones mit vorinstalliertem /e/OS, zum Beispiel das Fairphone 4, das Fairphone 5, das Murena One sowie ausgewählte Pixel-Modelle. Wer kein Risiko eingehen möchte, kauft also einfach ein solches Gerät. Auf vielen weiteren Geräten lässt sich /e/OS auch selbst installieren, dafür gelten aber ähnliche Voraussetzungen wie bei LineageOS.

## LineageOS: freies Android für vorhandene Smartphones

LineageOS ist ein sogenanntes Custom-ROM, also ein alternatives Betriebssystem auf Android-Basis. Es ist schlank, bekommt regelmäßig Sicherheitsupdates und kann ältere Geräte noch lange nutzbar halten, wenn der Hersteller keine Updates mehr liefert. Google-Apps sind standardmäßig nicht enthalten.

Bevor man sich für LineageOS entscheidet, sollte man Folgendes beachten:

- Das Gerät muss offiziell unterstützt werden. Die Liste der unterstützten Modelle pflegt das Projekt selbst.
- Der Bootloader des Smartphones muss sich entsperren lassen. Manche Hersteller oder Mobilfunkanbieter verhindern das.
- Beim Entsperren des Bootloaders werden in der Regel alle Daten auf dem Gerät gelöscht. Vorher unbedingt ein Backup von Fotos, Kontakten und Chats anlegen.
- Einzelne Apps, etwa manche Banking-Apps, können auf einem Custom-ROM eingeschränkt laufen oder den Dienst verweigern.

Für Einsteiger ist LineageOS machbar, wenn man sich genau an die Anleitung für das eigene Modell hält und sich etwas Zeit nimmt.

## GrapheneOS, PostmarketOS und Ubuntu Touch auf dem Smartphone

Wer ein Google Pixel besitzt und besonders viel Wert auf Sicherheit und Datenschutz legt, ist mit GrapheneOS gut beraten. Es läuft ausschließlich auf Pixel-Geräten, härtet das System stark ab und erlaubt nach der Installation das erneute Sperren des Bootloaders. Die Einrichtung setzt etwas technisches Vorwissen voraus.

Echtes mobiles Linux bietet PostmarketOS. Es basiert auf Alpine Linux und bringt eine Linux-Distribution im eigentlichen Sinne auf das Smartphone. Am besten funktioniert es auf dem PinePhone, das genau dafür gebaut wurde. Für den Alltag ist es noch experimentell: Telefonie, Akkulaufzeit und App-Auswahl sind nicht mit Android vergleichbar. Eine weitere Option ist Ubuntu Touch, das von der UBports-Community gepflegt wird und auf einer kleinen Auswahl von Geräten läuft.

## Vorbereitung unter Ubuntu: adb und fastboot

Für die Installation von LineageOS oder einem selbst installierten /e/OS braucht man meist die Werkzeuge adb und fastboot. Unter Ubuntu und Linux Mint stehen sie in den normalen Paketquellen bereit:

```bash
sudo apt update
sudo apt install adb fastboot
```

Danach aktiviert man auf dem Smartphone die Entwickleroptionen und darin das USB-Debugging. Ob der Computer das Gerät per USB-Kabel erkennt, prüft man so:

```bash
adb devices
```

Erscheint das Gerät in der Liste, ist die Verbindung bereit. Alle weiteren Schritte sollten genau nach der offiziellen Anleitung des jeweiligen Projekts für das eigene Modell erfolgen.

## Kurze Empfehlung für Smartphone-Einsteiger

- Am einfachsten: ein Smartphone mit vorinstalliertem /e/OS von Murena kaufen.
- Vorhandenes Gerät weiter nutzen: LineageOS, sofern das Modell unterstützt wird und der Bootloader entsperrt werden kann.
- Maximaler Datenschutz auf einem Pixel: GrapheneOS.
- Neugier auf echtes Linux in der Hosentasche: PostmarketOS auf dem PinePhone.
