# 01 Vorgesehener Gebrauch und Anforderungen (URS)

## Vorgesehener Gebrauch

Ein kleiner Hersteller von Medizinprodukten will seine Arbeitsanweisungen (SOP) nicht mehr als Word-Dateien auf einem Laufwerk ablegen, sondern in einem zentralen Git-Archiv lenken. Das Unternehmen ist erfunden, das Archiv und alle Tests sind echt.

- **Im Umfang:** Einreichen, Freigeben, Versionieren, Wiederfinden und Sichern von SOP als Textdateien.
- **Nicht im Umfang:** Schulungsnachweise, Abweichungen, CAPA, Produktakten, elektronische Unterschriften nach 21 CFR Part 11.
- **Anwender:** Verfasser, Freigabeberechtigte, Systemverantwortung.

## Anforderungen

Bezug: ISO 13485:2016, 4.1.6 (Validierung von Software im Qualitätsmanagementsystem), 4.2.4 (Lenkung von Dokumenten), 4.2.5 (Lenkung von Aufzeichnungen), sowie ALCOA+ für die Datenintegrität.

| Nr. | Anforderung | Grund | Risiko |
|---|---|---|---|
| URS-01 | Zu jeder Änderung sind Person, Zeitpunkt und Grund abrufbar. | Audit Trail | R1 |
| URS-02 | Jede frühere Revision ist unverändert abrufbar, Byte für Byte. | Original, Enduring | R2 |
| URS-03 | Eingereichte Stände lassen sich nicht überschreiben. | Original | R1 |
| URS-04 | Eingereichte Dokumente und Stände lassen sich nicht löschen. | Enduring, Complete | R1 |
| URS-05 | Eine Änderung ohne Änderungsgrund wird abgelehnt. | Lenkung von Dokumenten | R3 |
| URS-06 | Nur eine berechtigte Person, die nicht selbst verfasst hat, kann freigeben. | Vier-Augen-Prinzip | R3 |
| URS-07 | Die Revision beginnt bei 1 und steigt mit jeder Änderung um genau 1. | Consistent | R4 |
| URS-08 | Dokumentnamen folgen dem Muster, Dokumentnummern sind eindeutig. | Available | R4 |
| URS-09 | Eine nachträgliche Veränderung gespeicherter Daten wird erkannt. | Accurate | R2 |
| URS-10 | Aus der Sicherung lässt sich der vollständige Stand wiederherstellen. | Enduring | R2 |
| URS-11 | Gleichzeitige Änderungen überschreiben sich nicht stillschweigend. | Complete | R2 |
| URS-12 | Der Zeitpunkt des Eingangs stammt vom System und ist vom Arbeitsplatz aus nicht beeinflussbar. | Contemporaneous | R1 |
| URS-13 | Das System prüft, dass Verfasser und Freigebende wirklich die genannten Personen sind. | Attributable | R5 |
