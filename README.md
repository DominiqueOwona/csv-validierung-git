# Validierung eines Dokumentenarchivs auf Git

Übungsprojekt zur **Computer System Validation (CSV)**: Eignet sich Git, um Arbeitsanweisungen in einem kleinen Medizinprodukte-Betrieb zu lenken? Der Betrieb ist erfunden, das System und die Tests sind echt.

**Kurzantwort: bedingt.** Von 13 Anforderungen sind 12 erfüllt. Offen ist die wichtigste Schwäche: Das Archiv prüft nicht, ob Verfasser und Freigebende wirklich die genannten Personen sind.

Das Projekt ist keine berufliche Validierung und kein geprüftes Muster für den Einsatz im Betrieb.

## Dokumente

| Nr. | Dokument | Frage |
|---|---|---|
| 01 | [Vorgesehener Gebrauch und Anforderungen](validierung/01_Anforderungen_URS.md) | Was muss das System können? |
| 02 | [Risikoanalyse](validierung/02_Risikoanalyse.md) | Was könnte schiefgehen, und wie schlimm wäre das? |
| 03 | [Validierungsplan](validierung/03_Validierungsplan.md) | Was wird wie geprüft, nach welchen Kriterien? |
| 04 | [Testprotokoll](validierung/04_Testprotokoll.md) | Was wurde erwartet, was ist geschehen? |
| 05 | [Abweichungen und Massnahmen](validierung/05_Abweichungen.md) | Was hat nicht funktioniert, und was folgt daraus? |
| 06 | [Rückverfolgbarkeit](validierung/06_Rueckverfolgbarkeit.md) | Ist jede Anforderung geprüft? |
| 07 | [Validierungsbericht](validierung/07_Validierungsbericht.md) | Darf man das System einsetzen, und wie? |

## Was die Prüfung gezeigt hat

| Nr. | Abweichung | Stand |
|---|---|---|
| ABW-01 | Mit einer zweiten Freigabe liess sich die eigene Freigabe verstecken | behoben in Konfiguration 1.1 |
| ABW-02 | Der Zeitpunkt stammte vom Arbeitsplatz und war frei wählbar | behoben in Konfiguration 1.1 |
| ABW-03 | Identität von Verfasser und Freigebenden wird nicht geprüft | offen, Einsatz eingeschränkt |

## Ausführen

Voraussetzung: Git ab 2.40 und Python. Geprüft unter Windows 11 mit Python 3.14 sowie in GitHub Actions unter Linux und Windows mit Python 3.13.

```bash
pip install -r requirements-dev.txt
python ausfuehren.py
```

Der Lauf dauert unter Windows etwa eine Minute und schreibt Protokoll und Matrix nach `berichte/`.

## Aufbau

- `system/`: Einstellungen, Prüfskripte und Liste der Freigabeberechtigten, also das validierte System
- `system/frueher/`: Prüfskript der Konfiguration 1.0 mit ABW-01, zum Nachvollziehen
- `tests/`: IQ, OQ und PQ mit pytest
- `validierung/`: die sieben Dokumente
- `berichte/`: erzeugte Nachweise

## Orientierung

ISO 13485:2016 (4.1.6, 4.2.4, 4.2.5), ISO/TR 80002-2, der risikobasierte Ansatz von GAMP 5 und die Grundsätze von ALCOA+. Normtexte sind nicht wiedergegeben.
