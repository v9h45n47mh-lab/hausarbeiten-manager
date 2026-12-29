# Änderungen

## 0.5.2

Nicht abgehakte Hausarbeiten bleiben bis einschließlich zum zehnten Kalendertag nach ihrer Fälligkeit sichtbar. Ab dem elften Tag verschwinden sie aus der Anzeige. Die Vorschau für heute und die nächsten sechs Tage bleibt erhalten. Beispiel: Fällig am 1. Januar → sichtbar bis einschließlich 11. Januar, ab 12. Januar ausgeblendet.

Die Begrenzung gilt für alle Benutzeransichten und Aufgabenarten. Ausgeblendete Termine werden weder gelöscht noch als erledigt markiert; Wiederholungen und die abwechselnde Einteilung laufen wie bisher weiter. Berechtigungen, Urlaubspausen und Live-Synchronisierung bleiben erhalten.

In HACS aktualisieren, Home Assistant neu starten und Dashboard/App neu laden. Keine neuen Helfer oder Berechtigungen nötig.


## 0.5.1

Unerledigte Aufgaben bleiben nach ihrem Fälligkeitsdatum sichtbar. Überfällige Tagesgruppen stehen vor heute und der unveränderten Vorschau auf die nächsten sieben Tage. Das ursprüngliche Datum und die Einteilung bleiben erhalten; bei abwechselnden Aufgaben wird der Rhythmus nicht verschoben. Ältere offene Termine werden aus den gespeicherten Aufgaben wiederhergestellt, ohne zeitliche Abschneidegrenze von einer Woche oder einem Jahr.

Beim Erledigen eines überfälligen Termins verschwindet dieser aus der Liste. Für heutige und künftige Termine bleibt die bisherige Darstellung bestehen: erledigt durchgestrichen bis zum Tag nach der Fälligkeit, erneut anklicken öffnet wieder. Urlaubstage erzeugen keine nachzuholenden Aufgaben. Rechte, Eltern-Gruppierung und Live-Synchronisierung bleiben erhalten.

In HACS aktualisieren, Home Assistant neu starten und Dashboard/App neu laden. Keine neuen Helfer oder Berechtigungen nötig. Es erscheinen auch bisher ausgeblendete ältere, unerledigte Aufgaben.


## 0.5.0

Der Urlaubsmodus wird ausschließlich unter **Family Access → Einstellungen → Urlaubsmodus** bedient. Die eigenen Urlaubsmodus-Bereiche und Schalter entfallen aus Light Manager, Shutter Manager und Hausarbeiten. Die Option „Im Urlaub pausieren“ je Programm bleibt erhalten; Programme ohne diese Option laufen weiter. Hausarbeiten pausieren ohne Änderung ihres Wiederholungsrhythmus und laufen beim Ausschalten ab heute weiter.

Beim ersten Start wird ein bisher aktiver Urlaubsmodus einmalig zentral als aktiv übernommen. Vergangene Urlaubstage aus Hausarbeiten bleiben erhalten. Eine bewusste zentrale Änderung hat Vorrang vor später startenden Anwendungen. Bei vorübergehend fehlendem Family Access bleibt der zuletzt bestätigte Zustand erhalten.

**Update:** zuerst Family Access Manager 1.2.0, danach Light Manager 1.5.0, Shutter Manager 1.9.0 und Hausarbeiten 0.5.0 installieren. Anschließend Home Assistant neu starten und Browser/App vollständig neu laden. Der zentrale Schalter speichert sofort, unabhängig von noch ungespeicherten Rollenänderungen. Bedienen dürfen echte HA-Administratoren und Eigentümer.

Automationen können `family_access_manager.set_vacation` mit `enabled: true/false` verwenden. Die bisherigen Light-/Shutter-Dienste leiten an diesen Dienst weiter und behalten den ursprünglichen HA-Benutzerkontext: echte Administratoren oder vertrauenswürdige HA-Automationen dürfen schalten. Ein reines Anwendungs-Verwaltungsrecht berechtigt nicht zum globalen Umschalten. Alte lokale WebSocket-Schreibzugriffe und Sicherungswerte können den zentralen Modus nicht überschreiben.


## 0.4.0

Rollenrechte: eigene Aufgaben, Verwaltung aller Aufgaben sowie Urlaub/Einstellungen. Die bestehende Zuordnung zwischen HA-Konto und Familienmitglied bleibt als Identitätszuordnung erhalten. Elternnamen vergeben bei aktiver zentraler Verwaltung keine zusätzlichen Rechte.

Berechtigungen werden jetzt in **Family Access → Anwendung → Rolle** verwaltet. Benutzer können mehrere Rollen erhalten; ihre Freigaben ergänzen sich. Vorhandene Anwendungsrechte werden einmalig in Rollen mit dem Zusatz „übernommen“ importiert und den bisherigen Benutzern zugeordnet. Dashboardfreigaben und die Aktivierung der Dashboardnavigation werden dadurch nicht verändert.

Zum Entziehen eines Rechts alle zugewiesenen Rollen einschließlich übernommener Rollen prüfen. Neue Benutzer erhalten nach der Übernahme keine automatischen Anwendungsrechte. Echte HA-Administratoren behalten Vollzugriff zur Wiederherstellung. Geräte-, Eigentümer- und externe Kontoberechtigungen gelten zusätzlich; eine Rolle erzeugt keine HA-Administratorrechte.

**Aktualisierung:** zuerst Family Access Manager 1.1.0 oder neuer, danach die beteiligten Anwendungen aktualisieren und Home Assistant neu starten. Solange Family Access nicht eingerichtet ist, bleibt die bisherige Rechtevergabe erhalten. Ist Family Access eingerichtet, aber nicht verfügbar oder zu alt, werden Anwendungsaktionen für normale Benutzer abgelehnt. Lokale Benutzer-/Personen-, Geräte- und Musikkontozuordnungen bleiben für Identität und Eigentum erhalten; Rechte werden zentral vergeben.


## 0.3.4

- Sämtliche lokalen visuellen CSS-Überschreibungen entfernt; Gestaltung ausschließlich aus HA UI Kit 1.2.1.
- Gemeinsame Wiederholungs-, Erledigungs-, Button-, Dialog- und Zählerbausteine direkt mit bestehenden Abläufen verbunden.
- Fachlogik, Berechtigungen, Live-Sync und NFC-Verarbeitung erhalten.

## 0.3.3

- „+ Hausarbeit“ in den Einstellungen verwendet den blauen Primärbutton aus HA UI Kit 1.2.0.

## 0.3.2

- HA UI Kit auf fest eingebundene Version 1.2.0 aktualisiert.
- Passende gemeinsame Aufgaben-, Auswahl- und Statistikbausteine direkt verwendet; lokale Kopien gemeinsamer Stile entfernt.
- Bestehende Aufgaben-, Live-Sync-, NFC- und Berechtigungslogik erhalten.

## 0.3.1

- Fest eingebundenes HA UI Kit auf 1.1.0 aktualisiert, einschließlich der neuesten gemeinsamen Komponenten und Symbole.
- Versionierter Modulpfad, Ressourcenkennung, Prüfsummen und Versionsanzeige aktualisiert. Funktionen und Berechtigungen bleiben unverändert.

## 0.3.0

- Vollständige Oberfläche auf lokal fest eingebundenes HA UI Kit 1.0.0 umgestellt: Navigation, Klappbereiche, Zeilen, Symbole, Farben, Schrift, Abstände und Versionsanzeige.
- Gemeinsame Buttons, Eingaben, Schalter und native Dialoge für Hausarbeiten; bestehende Aufgaben-, NFC- und Berechtigungslogik unverändert.
- Frontend-Verzeichnis liefert auch die versionierten Kit-Module aus; keine zusätzliche Integration und kein CDN erforderlich.

## 0.2.5

- Einstellungssymbol exakt wie im Shutter Manager: identisches SVG, 24 px, grau im Normalzustand und HA-Akzentfarbe mit getöntem Hintergrund bei geöffneten Einstellungen.

## 0.2.4

- Live-Sync für geöffnete Hausarbeiten-Karten: Änderungen lösen sofort einen individuell berechtigten Abruf aus.
- Neuer WebSocket-Befehl hausarbeiten_manager/subscribe. Es werden keine Aufgaben-/Benutzerdaten gemeinsam ausgesendet.
- Sofortiger Abruf beim Verbindungsaufbau/Wiederverbinden; Abos werden beim Entfernen oder Benutzerwechsel beendet.
- Geöffnete Formulare bleiben erhalten, Revisionen werden aktualisiert. Ältere Antworten überschreiben keine neueren Daten.
- Bestehender 15-Sekunden-Abruf als Rückfallebene bleibt aktiv.
- Einstellungssymbol wie bei Spülmaschine: mdi:cog.
- 49 Python-Tests und beide Frontend-Prüfungen erfolgreich.

## 0.2.3

- Tabzeile Nächste 7 Tage entfernt; die Sieben-Tage-Ansicht bleibt bestehen.
- Aktualisieren-Button und leerer Kartenfuß auf der Hauptseite entfernt.
- Eltern-Einstellungen jetzt über das Zahnrad im Kopf; dort führt ein Zurück-Pfeil wieder zur Übersicht.
- Versionsnummer bleibt nur in den Einstellungen sichtbar. Automatische Aktualisierung alle 15 Sekunden bleibt erhalten.

## 0.2.2

- Neue Option Abwechselnd für wiederkehrende Aufgaben, mit wählbarem Startkind Paul/Maximilian.
- Genau ein Kind je fälligem Termin; Wechsel nach geplantem Termin, unabhängig vom Abhaken oder Wiederöffnen.
- Funktioniert mit Tagen, Wochen, Monaten und Jahren. Bei mehreren Wochentagen wechselt der Dienst pro Termin.
- Urlaubsmodus verändert den festen Terminrhythmus nicht. Nicht existierende Kalenderdaten zählen nicht als Termin.
- Zuständigkeit wird beim Abhaken und Wiederöffnen serverseitig geprüft.
- Bisherige Aufgaben und die Zuordnung an beide Kinder bleiben unverändert, solange Abwechselnd nicht eingeschaltet wird.
- 45 Logiktests und Frontend-Prüfungen erfolgreich.

## 0.2.1

- Abgehakte Hausarbeiten bleiben durchgestrichen bis einschließlich ihres Fälligkeitstags sichtbar.
- Erneuter Klick öffnet die eigene Aufgabe wieder; serverseitig nur für das zugeteilte Kind erlaubt.
- Eltern sehen getrennte Erledigt-Markierungen für beide Kinder, haben weiterhin keine Häkchen zum Bedienen.
- Offene Zähler schließen erledigte Aufgaben aus. Automatisches Ausblenden am Tag nach Fälligkeit in der HA-Zeitzone.
- Bestehende gespeicherte Erledigungen werden ebenfalls berücksichtigt; keine Datenmigration erforderlich.
- 38 Logiktests und Frontend-Prüfungen erfolgreich.

## 0.2.0

- Neuer Wiederholungseditor nach Kalendermuster: Wiederkehrend, Wiederholen alle X Tag/Woche/Monat/Jahr, auswählbare Wochentage und optionales Bis-Datum.
- Monatlich am Tag des Startdatums oder an einem bestimmten Wochentag (z. B. zweiter/letzter Samstag); jährliche Wiederholungen ergänzt.
- Keine Felder für Uhrzeiten oder Ganztägig.
- Bestehende tägliche, wöchentliche und monatliche Aufgabenserien bleiben kompatibel; Erledigungen behalten ihre Serien-ID.
- Neues Marketplace-Logo mit Aufgabenliste und Besen in 256/512 Pixeln.
- Kinder können weiterhin nur einmalige eigene Arbeiten anlegen und nur ihre eigenen Aufgaben abhaken.
- 33 Logiktests und Frontend-Prüfungen erfolgreich.

## 0.1.3

- Versionsanzeige ausschließlich unter Einstellungen; Benutzername im Kopf entfernt.
- Urlaubsmodus als dauerhafter Ein/Aus-Schalter ohne Zeitraum im Stil des Shutter Managers.
- Nur Kinder dürfen ihre eigenen Aufgaben abhaken; Eltern sehen nur die Zuordnung.
- Bisher aktive Urlaubszeiträume werden in einen eingeschalteten Schalter übernommen; zukünftige Zeitplanungen entfallen. Vergangene Pausen bleiben erhalten.

## 0.1.2

- Elternverwaltung und Anlage von Hausarbeiten unter Einstellungen.
- Kinder erhalten auf der Hauptseite einen Button für eigene einmalige Arbeiten; Wiederholungen werden im Backend abgewiesen.
- Tage sind auf- und zuklappbar.
- Gleichnamige Aufgaben am selben Tag werden in der Elternansicht zusammengefasst, mit separaten Erledigungen je Kind.

## 0.1.1

- Urlaubsmodus in den Einstellungsbereich verschoben.
- Einstellungen ausschließlich für die zugeordneten Konten von Vera und Manuel, inklusive Backend-Prüfung.
- Nur Tage mit offenen Einträgen werden angezeigt; leere Tage entfallen.
- 25 Logiktests und erweiterte Frontend-DOM-Prüfungen erfolgreich.

## 0.1.0

- Hausarbeiten für Maximilian und Paul mit einmaligen und wiederkehrenden Terminen.
- Explizite Zuordnung der vier Familienmitglieder zu HA-Benutzerkonten.
- Elternverwaltung und backendseitig beschränkte Kinderansichten.
- Sieben-Tage-Kalender mit Erledigt-Häkchen, Urlaubspausen und nativen Kalendern.
- Lokale Speicherung und Karte im Manager-Stil.
