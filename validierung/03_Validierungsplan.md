# 03 Validierungsplan

## Gegenstand

| Baustein | Einordnung nach GAMP 5 | Folge für die Prüfung |
|---|---|---|
| Git (Standardprogramm) | Kategorie 3 | Version feststellen, genutzte Funktionen prüfen |
| Einstellungen des Archivs (`system/konfiguration.txt`) | Kategorie 4, konfiguriert | Jede Einstellung kontrollieren und ihre Wirkung prüfen |
| Prüfskripte (`system/hooks/`) | Kategorie 5, selbst geschrieben | Am gründlichsten: Regeln, Grenzwerte, Negativfälle, Umgehungsversuche |

Die Einordnung ist meine eigene. Den Leitfaden wende ich hier sinngemäss an, eine Schulung dazu habe ich nicht absolviert.

## Vorgehen

1. Anforderungen festlegen ([01](01_Anforderungen_URS.md)) und Risiken bewerten ([02](02_Risikoanalyse.md)).
2. **IQ:** Sind Version, Einstellungen und Prüfskripte so installiert wie vorgesehen?
3. **OQ:** Arbeitet jede Funktion wie gefordert, auch an den Grenzen und bei falscher Bedienung?
4. **PQ:** Trägt das System den Ablauf im Alltag, einschliesslich Wiederherstellung?
5. Abweichungen erfassen, Ursache klären, Massnahme umsetzen, erneut prüfen ([05](05_Abweichungen.md)).
6. Bericht mit Entscheid über die Freigabe ([07](07_Validierungsbericht.md)).

## Annahmekriterien, vor der Prüfung festgelegt

- Jede Anforderung hat mindestens einen Test.
- Tests zu Risiken mit Priorität hoch sind bestanden, oder der Einsatz wird so eingeschränkt, dass das Risiko beherrscht ist.
- Jede Abweichung ist dokumentiert und bewertet.
- Nach jeder Änderung an Einstellungen oder Prüfskripten laufen **alle** Tests erneut.

## Testumgebung und Daten

Jeder Test erhält eine eigene Kopie des Archivs. Personen und Dokumente sind erfunden. Die persönliche Git-Konfiguration des Rechners wird ausgeschlossen.

## Rollen

| Rolle | Person |
|---|---|
| Verfasser und Tester | Dominique Owona Ozele |
| Unabhängige Prüfung | **nicht besetzt** (Einpersonenprojekt) |
| Freigabe | **nicht besetzt** |

In einem Unternehmen dürften diese Rollen nicht bei einer Person liegen.
