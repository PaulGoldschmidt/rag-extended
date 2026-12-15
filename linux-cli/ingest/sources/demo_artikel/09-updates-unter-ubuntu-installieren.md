# Updates unter Ubuntu installieren: wie es geht und warum es wichtig ist

## Warum Updates unter Ubuntu wichtig sind

Wer von Windows kommt, kennt Updates oft als lästige Unterbrechung. Unter Ubuntu und anderen Linux-Distributionen sind sie aber genauso wichtig, vor allem für die Sicherheit des Systems. Updates schließen Sicherheitslücken im Kernel, in Systembibliotheken und in Anwendungen wie dem Browser oder dem Mailprogramm. Linux ist zwar weniger anfällig für klassische Windows-Schadsoftware, aber nicht immun: Auch unter Linux werden regelmäßig Schwachstellen gefunden und dann mit Updates behoben.

Neben der Sicherheit bringen Updates auch Fehlerbehebungen und manchmal kleine Verbesserungen. Ein großer Vorteil gegenüber Windows: Unter Ubuntu kommen Systemupdates und die meisten Programmupdates aus derselben Paketquelle. Man muss also nicht jedes Programm einzeln auf neue Versionen prüfen.

## Updates unter Ubuntu grafisch installieren

Für Einsteiger ist der grafische Weg am einfachsten. Ubuntu bringt dafür die Anwendung "Software-Aktualisierung" mit. Sie meldet sich von selbst, wenn neue Updates bereitstehen, und lässt sich auch jederzeit über die Anwendungsübersicht starten. Ein Klick auf "Jetzt installieren" reicht, danach fragt Ubuntu nach dem eigenen Passwort.

Ubuntu installiert wichtige Sicherheitsupdates in der Standardeinstellung bereits automatisch im Hintergrund. Wie oft nach Updates gesucht wird, lässt sich in der Anwendung "Anwendungen & Aktualisierungen" im Reiter "Aktualisierungen" einstellen.

Unter Linux Mint heißt das entsprechende Werkzeug "Aktualisierungsverwaltung". Es sitzt als Symbol in der Leiste unten rechts und zeigt die verfügbaren Updates übersichtlich an. Die Bedienung ist ähnlich: Liste ansehen, auf "Aktualisierungen installieren" klicken, Passwort eingeben.

## Updates unter Ubuntu im Terminal mit apt installieren

Im Terminal erledigt man Updates mit dem Paketverwalter apt. Das geht in zwei Schritten. Zuerst lädt apt die aktuellen Paketlisten aus den Paketquellen, danach installiert der Befehl `apt upgrade` alle verfügbaren neuen Versionen:

```bash
sudo apt update
sudo apt upgrade
```

Der erste Befehl ändert noch nichts am System, er holt nur die Information, welche Pakete neuer sind. Erst `sudo apt upgrade` installiert die Updates. Vorher zeigt apt eine Liste der betroffenen Pakete und fragt nach einer Bestätigung, die man mit "J" (bzw. "Y" bei englischer Systemsprache) beantwortet.

Wer vorher nur sehen möchte, welche Pakete aktualisiert werden können, nutzt:

```bash
apt list --upgradable
```

Manchmal hält `apt upgrade` einzelne Pakete zurück, etwa wenn dafür neue Abhängigkeiten installiert oder alte entfernt werden müssen. Dann hilft:

```bash
sudo apt full-upgrade
```

Nach größeren Updates bleiben gelegentlich nicht mehr benötigte Pakete übrig, zum Beispiel alte Kernel. Diese lassen sich mit `sudo apt autoremove` aufräumen. Wurde der Kernel aktualisiert, sollte man den Rechner neu starten, damit die neue Version aktiv wird. Die Software-Aktualisierung weist darauf auch selbst hin.

## Snap- und Flatpak-Programme unter Ubuntu aktualisieren

Nicht alle Programme kommen über apt. Ubuntu liefert einige Anwendungen, zum Beispiel Firefox, als Snap-Paket aus. Snaps aktualisieren sich normalerweise automatisch im Hintergrund. Wer ein Update sofort anstoßen möchte, nutzt:

```bash
sudo snap refresh
```

Unter Linux Mint gibt es keine vorinstallierten Snaps, dafür ist dort Flatpak eingerichtet. Flatpak-Programme lassen sich in der Aktualisierungsverwaltung mit aktualisieren oder im Terminal so:

```bash
flatpak update
```

## Wie oft man Ubuntu aktualisieren sollte und was Distributions-Upgrades sind

Als Faustregel gilt: mindestens einmal pro Woche Updates installieren, am besten aber immer dann, wenn die Software-Aktualisierung sich meldet. So bleibt die Sicherheit hoch und die einzelnen Updates bleiben klein.

Davon zu unterscheiden ist ein Distributions-Upgrade, also der Wechsel auf eine neue Ubuntu-Version, zum Beispiel von einer LTS-Version auf die nächste. Das ist ein deutlich größerer Schritt als ein normales Update, weil sehr viele Pakete gleichzeitig ausgetauscht werden. Vor einem solchen Upgrade sollte unbedingt ein aktuelles Backup der eigenen Daten bestehen. Unter Ubuntu bietet die Software-Aktualisierung ein solches Upgrade an, sobald es freigegeben ist. Im Terminal startet man es mit:

```bash
sudo do-release-upgrade
```

Vorher sollten alle normalen Updates mit `sudo apt update` und `sudo apt upgrade` installiert sein. Wer eine LTS-Version nutzt, muss nicht sofort wechseln: LTS-Versionen erhalten über mehrere Jahre Sicherheitsupdates. Linux Mint bringt für Versionswechsel eigene Werkzeuge und Anleitungen mit, auch dort gilt: erst Backup, dann Upgrade.
