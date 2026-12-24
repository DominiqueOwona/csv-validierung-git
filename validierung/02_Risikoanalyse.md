# 02 Risikoanalyse

Leitfrage: Was passiert mit Produkt und Patient, wenn diese Funktion versagt? Danach richtet sich, wie gründlich geprüft wird.

## Bewertung

- **Schwere (S):** hoch = eine falsche Anweisung kann unbemerkt zu einem fehlerhaften Produkt führen; mittel = Verstoss gegen das Qualitätssystem ohne direkte Produktwirkung; niedrig = Mehraufwand.
- **Wahrscheinlichkeit (W)** und **Entdeckbarkeit (E):** hoch, mittel, niedrig. Eine niedrige Entdeckbarkeit erhöht das Risiko.
- **Priorität:** Gesamturteil aus S, W und E. Die Einstufung ist eine begründete Einschätzung, keine Messung.

| Risiko | Was könnte schiefgehen? | Mögliche Folge | S | W | E | Priorität | Massnahme im System | Tests |
|---|---|---|---|---|---|---|---|---|
| R1 | Der Verlauf wird verändert, gelöscht oder falsch datiert | Im Audit ist nicht belegbar, welche Anweisung wann galt | hoch | mittel | niedrig | **hoch** | Überschreiben und Löschen gesperrt, Eingangsprotokoll mit Serverzeit | OQ-01, 03, 04, 05, 15 |
| R2 | Ein Dokument geht verloren oder wird verfälscht | In der Produktion gilt eine falsche Anweisung | hoch | niedrig | mittel | **hoch** | Prüfsummen, Integritätsprüfung, Sicherung | OQ-02, 13, 14, PQ-02 |
| R3 | Eine Änderung gelangt ohne Grund oder ohne zweite Person ins Archiv | Fehler im Text bleibt unentdeckt | hoch | hoch | mittel | **hoch** | Eingangsprüfung (`pre-receive`) | OQ-06, 07, 08, 18 |
| R4 | Revision oder Nummer ist falsch oder doppelt | Zwei Fassungen im Umlauf | mittel | hoch | hoch | mittel | Eingangsprüfung | OQ-09 bis 12 |
| R5 | Jemand arbeitet unter fremdem Namen | Freigabe ist nicht zurechenbar | hoch | mittel | niedrig | **hoch** | **keine**, siehe ABW-03 | OQ-16, 17 |

## Restrisiko

R5 ist technisch nicht beherrscht. Solange das so ist, darf die Freigabe im Archiv eine Unterschrift nicht ersetzen (siehe [Validierungsbericht](07_Validierungsbericht.md)).
