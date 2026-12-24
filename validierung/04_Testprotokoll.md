# 04 Testprotokoll

Die Tests sind ausführbar. Das Protokoll entsteht bei jedem Lauf neu und enthält je Test das erwartete und das tatsächliche Ergebnis.

| Lauf | Konfiguration | Ergebnis | Nachweis |
|---|---|---|---|
| 1 | 1.0 | 36 Tests: 32 bestanden, 4 nicht bestanden | [testprotokoll_konfiguration_1.0.md](../berichte/testprotokoll_konfiguration_1.0.md) |
| 2 | 1.1 | 36 Tests: 34 bestanden, 2 mit bekannter Abweichung (ABW-03) | [testprotokoll.md](../berichte/testprotokoll.md) |

| Teil | Datei | Inhalt |
|---|---|---|
| IQ | `tests/test_1_iq.py` | Version, Einstellungen, Prüfsummen der Prüfskripte |
| OQ | `tests/test_2_oq.py` | 18 Testfälle, die meisten mit unzulässigen Eingaben oder Umgehungsversuchen |
| PQ | `tests/test_3_pq.py` | Ein Dokument über drei Revisionen, Wiederherstellung nach Totalverlust |

Einige Testfälle laufen mit mehreren Eingaben. Deshalb ergeben 23 Testfälle 36 Tests.
