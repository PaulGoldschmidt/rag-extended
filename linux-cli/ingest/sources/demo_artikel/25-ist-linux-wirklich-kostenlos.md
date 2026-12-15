# Ist Linux wirklich kostenlos? Kosten und Lizenzen beim Umstieg von Windows

Viele, die von Windows kommen, sind misstrauisch: Ein komplettes Betriebssystem ohne Preisschild, wo ist der Haken? Die kurze Antwort lautet: Linux ist tatsächlich kostenfrei. Distributionen wie Ubuntu oder Linux Mint kosten nichts, es gibt kein Abo und keinen Lizenzschlüssel. Dieser Artikel erklärt, warum das so ist und an welchen Stellen trotzdem Kosten auftauchen können.

## Was "kostenfrei" bei Linux und Ubuntu konkret bedeutet

Ubuntu Desktop lässt sich herunterladen, auf einen USB-Stick schreiben und installieren, ohne dass dafür Geld fällig wird. Das gilt auch für Linux Mint. Für den Alltag bedeutet das:

- Keine Lizenzgebühr beim Kauf oder bei der Installation.
- Kein Abonnement und keine Aktivierung mit Produktschlüssel.
- Updates, auch große Versionssprünge auf das nächste LTS-Release, sind ebenfalls kostenfrei.
- Ein und derselbe Download darf auf beliebig vielen Rechnern installiert werden, etwa auf dem eigenen Laptop, dem PC der Eltern und einem alten Zweitgerät.

Auch die mitgelieferten Programme kosten nichts. LibreOffice, Firefox, Thunderbird, der Dateimanager oder der Bildbetrachter sind Teil der Distribution, und weitere Software aus dem App-Zentrum oder per APT ist in aller Regel ebenfalls kostenlos.

## Freie Lizenzen unter Linux: mehr als nur kostenlos

Linux und die meisten Programme einer Distribution stehen unter Open-Source-Lizenzen, zum Beispiel der GNU GPL. Diese Lizenzen regeln nicht nur den Preis, sondern vor allem Freiheiten. Man darf die Software:

- für jeden Zweck nutzen, privat wie im Studium,
- weitergeben, zum Beispiel einen Installationsstick an Freunde verleihen,
- untersuchen, weil der Quellcode offen liegt,
- verändern und die geänderte Fassung unter den Bedingungen der jeweiligen Lizenz weiterverbreiten.

Finanziert wird die Entwicklung auf mehreren Wegen: Firmen wie Canonical (hinter Ubuntu) verdienen mit Dienstleistungen für Unternehmen, viele Hersteller bezahlen Entwickler, die am Linux-Kernel mitarbeiten, und Projekte wie Linux Mint leben stark von freiwilligen Spenden. Eine Spende ist nett, aber nie Voraussetzung für die Nutzung.

## Wo unter Linux doch Kosten entstehen können

Ganz ohne Ausgaben geht es nicht in jedem Fall. Mögliche Kostenpunkte sind:

- Kommerzieller Support: Unternehmen schließen Supportverträge ab, bei Ubuntu etwa über Ubuntu Pro. Für Privatpersonen ist Ubuntu Pro auf einer begrenzten Zahl von Geräten kostenlos nutzbar, man braucht dafür nur ein Konto.
- Kommerzielle Programme: Einzelne Anwendungen, Spiele oder Cloud-Dienste kosten unter Linux genauso Geld wie unter Windows. Das liegt am Hersteller, nicht am Betriebssystem.
- Spezialhardware: Sehr selten gibt es Geräte, deren Linux-Treiber nur als kostenpflichtiges Paket vom Hersteller angeboten werden.
- Vorinstallierte Rechner: Wer ein Notebook mit vorinstalliertem Linux kauft, bezahlt die Hardware und eventuell den Service des Händlers, nicht das System selbst.

Ob Ubuntu Pro auf dem eigenen Rechner aktiv ist, zeigt dieser Befehl im Terminal:

```bash
pro status
```

## Treiber und Codecs unter Ubuntu: meist kostenlos nachrüstbar

Manche Windows-Umsteiger befürchten, dass Grafiktreiber oder Multimedia-Unterstützung extra kosten. Unter Ubuntu ist das nicht so. Proprietäre Treiber, zum Beispiel für NVIDIA-Grafikkarten, sind zwar nicht quelloffen, aber kostenlos. Ubuntu bietet sie im Programm "Zusätzliche Treiber" an. Im Terminal listet folgender Befehl passende Treiber für die eigene Hardware auf:

```bash
ubuntu-drivers devices
```

Codecs für gängige Audio- und Videoformate lassen sich unter Ubuntu ebenfalls kostenlos nachinstallieren:

```bash
sudo apt install ubuntu-restricted-extras
```

Linux Mint fragt bei der Installation, ob Multimedia-Codecs gleich mit eingerichtet werden sollen, und bringt mit der Treiberverwaltung ein eigenes grafisches Werkzeug für Treiber mit.

## Die eigentliche Investition beim Linux-Umstieg: Zeit

Die größte "versteckte" Ausgabe ist meist nicht Geld, sondern Zeit. Wer von Windows wechselt, muss sich an eine neue Oberfläche, die Paketverwaltung und gelegentlich das Terminal gewöhnen. Für manche Windows-Programme braucht es eine freie Alternative, und das Einarbeiten darin dauert etwas.

Diese Zeit lohnt sich in der Regel: Für den privaten Alltag und das Studium fallen unter Linux praktisch nie Lizenzkosten an, und das gesparte Geld für Betriebssystem und Office-Lizenzen bleibt im Budget. Wer unsicher ist, kann Ubuntu oder Linux Mint vorher kostenlos als Live-System vom USB-Stick ausprobieren, ohne etwas am Rechner zu verändern.
