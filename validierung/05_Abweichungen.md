# 05 Abweichungen und Massnahmen

| Nr. | Test | Anforderung | Schwere | Status |
|---|---|---|---|---|
| ABW-01 | OQ-18 | URS-06 | hoch | behoben, erneut geprüft |
| ABW-02 | OQ-15 | URS-12 | hoch | behoben, erneut geprüft |
| ABW-03 | OQ-16, OQ-17 | URS-13 | hoch | **offen**, Einsatz eingeschränkt |

## ABW-01: Eigene Freigabe liess sich verstecken

- **Feststellung:** Eine Einreichung mit zwei Freigaben wurde angenommen. Die erste stammte vom Verfasser selbst, die zweite von einer erfundenen Person.
- **Ursache:** Das Prüfskript ging von genau einer Freigabe aus. Bei zwei Einträgen genügte ihm eine berechtigte Adresse, und der Vergleich mit dem Verfasser verglich zwei Adressen mit einer.
- **Korrektur:** Mehr als eine Freigabe wird abgelehnt.
- **Vorbeugung:** Der Umgehungsversuch bleibt als Test OQ-18 dauerhaft im Bestand.
- **Wirksamkeit:** Lauf 2, OQ-18 bestanden, alle übrigen Tests wiederholt.

## ABW-02: Zeitpunkt kam vom Arbeitsplatz

- **Feststellung:** Mit zurückgestellter Uhr trug der Eintrag das Datum 1. Januar 2020.
- **Ursache:** Git übernimmt die Zeit des Arbeitsplatzes. Das ist so vorgesehen, für einen Audit Trail aber ungeeignet.
- **Korrektur:** Der Server schreibt jeden Eingang mit eigener Uhrzeit in ein Eingangsprotokoll (`post-receive`).
- **Wirksamkeit:** Lauf 2, OQ-15 bestanden. Massgebend ist künftig das Eingangsprotokoll, nicht das Datum im Eintrag.

## ABW-03: Identität wird nicht geprüft

- **Feststellung:** Wer einen fremden Namen einträgt, wird unter diesem Namen geführt. Ebenso lässt sich eine berechtigte Person als Freigebende eintragen, die das Dokument nie gesehen hat.
- **Ursache:** Name und Adresse sind in Git frei wählbare Angaben. Ein Prüfskript, das nur Text vergleicht, kann das nicht lösen.
- **Bewertung:** Die Freigabe ist nicht zurechenbar (ALCOA+: *Attributable*). Als elektronische Unterschrift ist sie ungeeignet.
- **Sofortmassnahme:** Freigaben werden ausserhalb des Archivs unterschrieben.
- **Dauerhafte Lösung, noch nicht umgesetzt:** persönliche Anmeldung am Server und signierte Einträge, deren Schlüssel der Server prüft; oder ein eQMS mit geprüfter elektronischer Unterschrift.
- **Überwachung:** OQ-16 und OQ-17 sind als bekannte Abweichung markiert. Ändert sich das Verhalten, schlägt der Lauf fehl.
