# LTS oder Nicht-LTS: Ubuntu-Versionen verständlich erklärt

## Was LTS bei Ubuntu bedeutet

Ubuntu wird nicht als ein einziges, endlos weiterlaufendes System verteilt, sondern in festen Versionen veröffentlicht. Alle sechs Monate erscheint eine neue Ubuntu-Version, jeweils im April und im Oktober. Jede vierte davon trägt den Zusatz LTS. Die Abkürzung steht für "Long Term Support", auf Deutsch Langzeitunterstützung.

Eine LTS-Version von Ubuntu erscheint alle zwei Jahre, immer im April eines geraden Jahres. Sie erhält fünf Jahre lang kostenlose Sicherheitsupdates und Fehlerkorrekturen. Die Versionen dazwischen nennt man Zwischenversionen oder Interim-Releases. Sie werden nur neun Monate lang gepflegt.

Die Versionsnummer verrät den Typ: Sie setzt sich aus Jahr und Monat der Veröffentlichung zusammen. Eine Nummer mit gerader Jahreszahl, die auf ".04" endet, gehört zu einer LTS-Version. Zusätzlich steht bei LTS-Versionen das Kürzel LTS direkt im Namen.

## Die wichtigsten Unterschiede zwischen LTS- und Nicht-LTS-Versionen von Ubuntu

- Unterstützungsdauer: Eine LTS-Version bekommt fünf Jahre Updates, eine Zwischenversion nur neun Monate.
- Aktualität: Zwischenversionen bringen einen neueren Kernel, eine neuere Version der Desktop-Oberfläche GNOME und neuere Programmpakete. Bei einer LTS-Version bleiben die Programmversionen in den Paketquellen weitgehend gleich, es kommen vor allem Sicherheits- und Fehlerkorrekturen.
- Stabilität: LTS-Versionen sind auf langen Betrieb ausgelegt. Viele Hersteller von Software und Treibern testen ihre Programme vorrangig auf der aktuellen LTS-Version.
- Aufwand: Wer eine Zwischenversion nutzt, muss etwa jedes halbe Jahr auf die nächste Ubuntu-Version wechseln. Mit einer LTS-Version reicht ein großer Versionswechsel alle zwei Jahre oder sogar seltener.

Damit auch neue Hardware mit einer LTS-Version funktioniert, liefert Ubuntu für die Desktop-Variante neuere Kernel und Grafiktreiber nach. Das nennt sich Hardware Enablement Stack (HWE) und kommt mit den Punkt-Versionen der LTS, die etwa halbjährlich erscheinen. Über das für private Nutzung kostenlose Abo Ubuntu Pro lässt sich der Sicherheitssupport einer LTS-Version zusätzlich über die fünf Jahre hinaus verlängern.

## Welche Ubuntu-Version Einsteiger wählen sollten

Für Umsteiger von Windows ist die Empfehlung eindeutig: immer die aktuelle LTS-Version von Ubuntu installieren. Sie läuft jahrelang ohne großen Versionswechsel, ist gut getestet und wird von Anleitungen und Hilfeforen am häufigsten beschrieben.

Eine Zwischenversion kann sinnvoll sein, wenn sehr neue Hardware unter der aktuellen LTS-Version noch nicht richtig läuft oder wenn man unbedingt die neuesten Funktionen der Desktop-Oberfläche ausprobieren möchte. Dann muss man aber bereit sein, regelmäßig zu aktualisieren.

Wichtig zu wissen: Eine LTS-Version bedeutet nicht, dass alle Programme veraltet sind. Firefox kommt unter Ubuntu als Snap-Paket und bleibt so auch auf einer LTS-Version aktuell. Weitere Anwendungen in neuen Versionen lassen sich als Snap oder Flatpak installieren, ohne das Grundsystem zu wechseln.

## Installierte Ubuntu-Version im Terminal prüfen

Welche Ubuntu-Version installiert ist, zeigt dieser Befehl:

```bash
lsb_release -a
```

Alternativ liefert diese Datei dieselbe Information:

```bash
cat /etc/os-release
```

Steht in der Ausgabe das Kürzel LTS hinter der Versionsnummer, handelt es sich um eine Langzeitversion. Fehlt es, läuft eine Zwischenversion mit kurzer Unterstützungsdauer.

## Upgrade auf eine neue Ubuntu-Version

Auf einer LTS-Version bietet Ubuntu in der Standardeinstellung nur das Upgrade auf die nächste LTS-Version an, und zwar erst, wenn deren erste Punkt-Version erschienen ist. Die Zwischenversionen werden dabei übersprungen. In der Anwendung "Anwendungen & Aktualisierungen" lässt sich im Reiter "Aktualisierungen" einstellen, ob man nur über LTS-Versionen oder über jede neue Version benachrichtigt werden möchte.

Wer eine Zwischenversion nutzt, muss vor Ablauf der neun Monate auf die nächste Version wechseln, sonst gibt es keine Sicherheitsupdates mehr. Dabei geht man Version für Version vor.

Vor jedem Versionswechsel gehört ein aktuelles Backup der eigenen Daten dazu. Danach bringt man das System auf den neuesten Stand und startet das Upgrade im Terminal:

```bash
sudo apt update
sudo apt full-upgrade
sudo do-release-upgrade
```

## LTS bei Linux Mint

Linux Mint basiert ausschließlich auf den LTS-Versionen von Ubuntu. Zwischenversionen im Ubuntu-Sinn gibt es bei Mint nicht. Jede Mint-Version wird so lange unterstützt wie die Ubuntu-LTS-Version, auf der sie aufbaut. Neue Mint-Versionen auf derselben Basis erscheinen etwa halbjährlich und lassen sich bequem über die Aktualisierungsverwaltung einspielen. Für Einsteiger mit Linux Mint entfällt damit die Entscheidung zwischen LTS und Nicht-LTS komplett.
