# 07 Validierungsbericht

Stand: 24.12.2026, Konfiguration 1.1

## Ergebnis

- 13 Anforderungen, alle mit mindestens einem Test.
- 12 erfüllt, 1 nicht erfüllt (URS-13).
- 36 Tests: 34 bestanden, 2 mit bekannter Abweichung.
- 3 Abweichungen: 2 behoben und erneut geprüft, 1 offen.

## Empfehlung

**Bedingt geeignet.** Das Archiv eignet sich zum Versionieren, Wiederfinden und Sichern von Arbeitsanweisungen. Als alleiniger Nachweis der Freigabe eignet es sich **nicht**, weil die Identität der Beteiligten nicht geprüft wird (ABW-03).

Bedingungen für den Einsatz:

1. Freigaben werden ausserhalb des Archivs unterschrieben.
2. Für Zeitangaben gilt das Eingangsprotokoll des Servers.
3. Nur die Systemverantwortung hat Zugriff auf den Server. Wer dort Dateien ändern darf, kann die Regeln umgehen.
4. Neben den Dokumenten werden auch Eingangsprotokoll, Einstellungen und Prüfskripte gesichert. PQ-02 prüft nur die Dokumente und ihren Verlauf.

## Aufrechterhaltung des validierten Zustands

- **Änderungen:** Neue Git-Version, geänderte Einstellung oder geändertes Prüfskript bedeuten Bewertung, Anpassung der Prüfsummen und vollständige Wiederholung der Tests.
- **Regelmässige Überprüfung, jährlich:** Abweichungen, Änderungen, Zugriffsrechte, Liste der Freigabeberechtigten, Probe der Wiederherstellung.
- **Integritätsprüfung:** `git fsck --full`, vorgeschlagen wöchentlich.

## Nicht geprüft

- Betrieb über das Netzwerk (SSH oder HTTPS), Anmeldung und Zugriffsrechte des Servers.
- Grosse Datenmengen, viele gleichzeitige Anwender, Langzeitbetrieb.
- Bedienbarkeit für Personen ohne Git-Kenntnisse. Für die Produktion wäre das vermutlich die grösste Hürde.

## Freigabe

| Rolle | Name | Datum | Unterschrift |
|---|---|---|---|
| Verfasser | Dominique Owona Ozele | | |
| Unabhängige Prüfung | offen | | |
| Freigabe | offen | | |

Ohne die beiden offenen Rollen bleibt dieser Bericht eine Empfehlung und keine Freigabe.
