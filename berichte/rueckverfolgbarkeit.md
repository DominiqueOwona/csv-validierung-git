# Rückverfolgbarkeitsmatrix

Erzeugt am 24.12.2026 08:12, git version 2.55.0.windows.3, Python 3.14.7, Windows 11.
Automatisch erzeugt, nicht von Hand ändern.

| Anforderung | Inhalt | Tests | Status |
|---|---|---|---|
| URS-01 | Zu jeder Änderung sind Person, Zeitpunkt und Grund abrufbar. | IQ-01, OQ-01, PQ-01 | erfüllt |
| URS-02 | Jede frühere Revision ist unverändert abrufbar, Byte für Byte. | OQ-02, PQ-01 | erfüllt |
| URS-03 | Eingereichte Stände lassen sich nicht überschreiben. | IQ-02, OQ-03 | erfüllt |
| URS-04 | Eingereichte Dokumente und Stände lassen sich nicht löschen. | IQ-02, OQ-04, OQ-05 | erfüllt |
| URS-05 | Eine Änderung ohne Änderungsgrund wird abgelehnt. | IQ-03, OQ-06 | erfüllt |
| URS-06 | Nur eine berechtigte Person, die nicht selbst verfasst hat, kann freigeben. | IQ-03, OQ-07, OQ-08, OQ-18 | erfüllt |
| URS-07 | Die Revision beginnt bei 1 und steigt mit jeder Änderung um genau 1. | IQ-03, OQ-09, OQ-10, PQ-01 | erfüllt |
| URS-08 | Dokumentnamen folgen dem Muster, Dokumentnummern sind eindeutig. | IQ-03, OQ-11, OQ-12 | erfüllt |
| URS-09 | Eine nachträgliche Veränderung gespeicherter Daten wird erkannt. | IQ-02, OQ-13 | erfüllt |
| URS-10 | Aus der Sicherung lässt sich der vollständige Stand wiederherstellen. | PQ-02 | erfüllt |
| URS-11 | Gleichzeitige Änderungen überschreiben sich nicht stillschweigend. | OQ-14 | erfüllt |
| URS-12 | Der Zeitpunkt des Eingangs stammt vom System und ist vom Arbeitsplatz aus nicht beeinflussbar. | OQ-15 | erfüllt |
| URS-13 | Das System prüft, dass Verfasser und Freigebende wirklich die genannten Personen sind. | OQ-16, OQ-17 | ABWEICHUNG ABW-03 |
