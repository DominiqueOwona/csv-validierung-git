# Ausgeführtes Testprotokoll

Erzeugt am 24.12.2026 08:12, git version 2.55.0.windows.3, Python 3.14.7, Windows 11.
Automatisch erzeugt, nicht von Hand ändern.

| Test | Anforderung | Erwartet | Tatsächlich | Ergebnis |
|---|---|---|---|---|
| IQ-01 | URS-01 | Git ist in Version 2.40 oder neuer installiert. | git version 2.55.0.windows.3 | bestanden |
| IQ-02 | URS-03, URS-04, URS-09 | Alle Einstellungen aus system/konfiguration.txt sind im Archiv aktiv. | receive.denyNonFastForwards=true; receive.denyDeletes=true; receive.fsckObjects=true; gc.auto=0 | bestanden |
| IQ-03 | URS-05, URS-06, URS-07, URS-08 | Die installierten Prüfskripte entsprechen den freigegebenen Prüfsummen. | post-receive: 45df6d03c68e…; pre-receive: 2684dbeabd01… | bestanden |
| OQ-01 | URS-01 | Person, Zeitpunkt, Grund und Freigabe sind im Archiv abrufbar. | Vera Verfasserin, 2026-12-24T08:11:50+01:00, Aenderungsgrund: Erstausgabe, Freigegeben-von: Dana Freigabe <freigabe@beispiel.test> | bestanden |
| OQ-02 | URS-02 | Revision 1 ist nach Revision 2 Byte für Byte abrufbar, auch mit Umlauten und Windows-Zeilenenden. | 46 Bytes abgelegt, 46 Bytes identisch gelesen | bestanden |
| OQ-03 | URS-03 | Ein erzwungenes Überschreiben (push --force) wird abgelehnt. | error: denying non-fast-forward refs/heads/main (you should pull first) | bestanden |
| OQ-04 | URS-04 | Das Löschen des gesamten Standes wird abgelehnt. | remote: error: denying ref deletion for refs/heads/main | bestanden |
| OQ-05 | URS-04 | Das Löschen eines einzelnen Dokuments wird abgelehnt. | ABGELEHNT (URS-04): Dokumente werden nicht gelöscht, umbenannt oder umgewandelt: dokumente/SOP-001_Reinraum.md | bestanden |
| OQ-06 (fehlt) | URS-05 | Eine Änderung ohne Grund oder mit leerem Grund wird abgelehnt. | ABGELEHNT (URS-05): Änderungsgrund fehlt | bestanden |
| OQ-06 (leer) | URS-05 | Eine Änderung ohne Grund oder mit leerem Grund wird abgelehnt. | ABGELEHNT (URS-05): Änderungsgrund fehlt | bestanden |
| OQ-07 (aehnliche_adresse) | URS-06 | Eine fehlende oder nicht berechtigte Freigabe wird abgelehnt. | ABGELEHNT (URS-06): freigabe@beispiel.test.example ist nicht freigabeberechtigt | bestanden |
| OQ-07 (fehlt) | URS-06 | Eine fehlende oder nicht berechtigte Freigabe wird abgelehnt. | ABGELEHNT (URS-06): Freigabe fehlt | bestanden |
| OQ-07 (nicht_berechtigt) | URS-06 | Eine fehlende oder nicht berechtigte Freigabe wird abgelehnt. | ABGELEHNT (URS-06): kollege@beispiel.test ist nicht freigabeberechtigt | bestanden |
| OQ-07 (ohne_adresse) | URS-06 | Eine fehlende oder nicht berechtigte Freigabe wird abgelehnt. | ABGELEHNT (URS-06): Freigabe fehlt | bestanden |
| OQ-08 (gleich) | URS-06 | Wer verfasst hat, kann nicht selbst freigeben, auch nicht mit anderer Gross- und Kleinschreibung. | ABGELEHNT (URS-06): Verfasser und Freigebender sind dieselbe Person | bestanden |
| OQ-08 (gross_klein) | URS-06 | Wer verfasst hat, kann nicht selbst freigeben, auch nicht mit anderer Gross- und Kleinschreibung. | ABGELEHNT (URS-06): Verfasser und Freigebender sind dieselbe Person | bestanden |
| OQ-09 (0) | URS-07 | Nach Revision 1 wird alles ausser Revision 2 abgelehnt (Grenzwerte 1 und 3, ungültige Schreibweisen). | ABGELEHNT (URS-07): Revision 2 erwartet, erhalten: keine | bestanden |
| OQ-09 (02) | URS-07 | Nach Revision 1 wird alles ausser Revision 2 abgelehnt (Grenzwerte 1 und 3, ungültige Schreibweisen). | ABGELEHNT (URS-07): Revision 2 erwartet, erhalten: keine | bestanden |
| OQ-09 (1) | URS-07 | Nach Revision 1 wird alles ausser Revision 2 abgelehnt (Grenzwerte 1 und 3, ungültige Schreibweisen). | ABGELEHNT (URS-07): Revision 2 erwartet, erhalten: 1 | bestanden |
| OQ-09 (2a) | URS-07 | Nach Revision 1 wird alles ausser Revision 2 abgelehnt (Grenzwerte 1 und 3, ungültige Schreibweisen). | ABGELEHNT (URS-07): Revision 2 erwartet, erhalten: keine | bestanden |
| OQ-09 (3) | URS-07 | Nach Revision 1 wird alles ausser Revision 2 abgelehnt (Grenzwerte 1 und 3, ungültige Schreibweisen). | ABGELEHNT (URS-07): Revision 2 erwartet, erhalten: 3 | bestanden |
| OQ-10 | URS-07 | Die Revisionen 1 bis 11 werden nacheinander angenommen (Übergang zu zweistelligen Zahlen). | 11 Revisionen angenommen | bestanden |
| OQ-11 (ablage/SOP-002_Reinigung.md) | URS-08 | Namen ausserhalb des Musters werden abgelehnt. | ABGELEHNT (URS-08): unzulässiger Name: ablage/SOP-002_Reinigung.md | bestanden |
| OQ-11 (dokumente/Reinraum_final_neu_2.md) | URS-08 | Namen ausserhalb des Musters werden abgelehnt. | ABGELEHNT (URS-08): unzulässiger Name: dokumente/Reinraum_final_neu_2.md | bestanden |
| OQ-11 (dokumente/SOP-002_Pr\xfcfung.md) | URS-08 | Namen ausserhalb des Musters werden abgelehnt. | ABGELEHNT (URS-08): unzulässiger Name: "dokumente/SOP-002_Pr\303\274fung.md" | bestanden |
| OQ-11 (dokumente/SOP-1_Reinraum.md) | URS-08 | Namen ausserhalb des Musters werden abgelehnt. | ABGELEHNT (URS-08): unzulässiger Name: dokumente/SOP-1_Reinraum.md | bestanden |
| OQ-11 (dokumente/alt/SOP-002_Reinigung.md) | URS-08 | Namen ausserhalb des Musters werden abgelehnt. | ABGELEHNT (URS-08): unzulässiger Name: dokumente/alt/SOP-002_Reinigung.md | bestanden |
| OQ-12 | URS-08 | Eine bereits vergebene Dokumentnummer wird abgelehnt. | ABGELEHNT (URS-08): Dokumentnummer doppelt vergeben: dokumente/SOP-001 | bestanden |
| OQ-13 | URS-09 | Wird eine gespeicherte Datei direkt auf dem Server verändert, meldet die Integritätsprüfung einen Fehler. | error: b08e1b3ee8d236e940e3e34c78178f4ecdf6d0a6: hash-path mismatch, found at: ./objects/d6/d5d8c0b2f250aa55e1936910c10ff001d7a310 | bestanden |
| OQ-14 | URS-11 | Reichen zwei Personen gleichzeitig ein, wird die zweite Einreichung abgelehnt, nichts geht verloren. | ! [rejected] main -> main (fetch first) | bestanden |
| OQ-15 | URS-12 | Mit zurückgestellter Uhr am Arbeitsplatz hält das System trotzdem den echten Eingangszeitpunkt fest. | Angabe des Arbeitsplatzes: 2020-01-01T08:00:00Z; Eingangsprotokoll des Systems: 2026-12-24T07:12:26Z | bestanden |
| OQ-16 | URS-13 | Gibt sich jemand als eine andere Person aus, wird die Einreichung abgelehnt. | angenommen, im Archiv steht Vera Verfasserin | ABWEICHUNG ABW-03 |
| OQ-17 | URS-13 | Trägt der Verfasser selbst den Namen einer berechtigten Person ein, wird die Einreichung abgelehnt. | angenommen, obwohl Dana Freigabe nicht beteiligt war | ABWEICHUNG ABW-03 |
| OQ-18 | URS-06 | Mehr als eine Freigabe in derselben Einreichung wird abgelehnt, sonst liesse sich die eigene Freigabe verstecken. | ABGELEHNT (URS-06): mehr als eine Freigabe | bestanden |
| PQ-01 | URS-01, URS-02, URS-07 | Zwei Personen führen ein Dokument über drei Revisionen; jede Revision ist mit Grund auffindbar. | Rev. 1: Vera Verfasserin, Erstausgabe; Rev. 2: Karl Kollege, Hinweis aus der Produktion; Rev. 3: Vera Verfasserin, Auditfeststellung | bestanden |
| PQ-02 | URS-10 | Nach einem Totalverlust stellt die Sicherung alle Dokumente und den ganzen Verlauf wieder her. | 3 Stände wiederhergestellt, Kennung 6f27c7a9… identisch | bestanden |

**36 Tests: 34 bestanden, 2 mit Abweichung oder nicht bestanden.**
