<img src="custom_components/hausarbeiten_manager/brand/icon.png" alt="Hausarbeiten Manager" width="96" height="96">

## Zentraler Urlaubsmodus · 0.5.0

Der Urlaubsmodus wird ausschließlich unter **Family Access → Einstellungen → Urlaubsmodus** bedient. Die eigenen Urlaubsmodus-Bereiche und Schalter entfallen aus Light Manager, Shutter Manager und Hausarbeiten. Die Option „Im Urlaub pausieren“ je Programm bleibt erhalten; Programme ohne diese Option laufen weiter. Hausarbeiten pausieren ohne Änderung ihres Wiederholungsrhythmus und laufen beim Ausschalten ab heute weiter.

Beim ersten Start wird ein bisher aktiver Urlaubsmodus einmalig zentral als aktiv übernommen. Vergangene Urlaubstage aus Hausarbeiten bleiben erhalten. Eine bewusste zentrale Änderung hat Vorrang vor später startenden Anwendungen. Bei vorübergehend fehlendem Family Access bleibt der zuletzt bestätigte Zustand erhalten.

**Update:** zuerst Family Access Manager 1.2.0, danach Light Manager 1.5.0, Shutter Manager 1.9.0 und Hausarbeiten 0.5.0 installieren. Anschließend Home Assistant neu starten und Browser/App vollständig neu laden. Der zentrale Schalter speichert sofort, unabhängig von noch ungespeicherten Rollenänderungen. Bedienen dürfen echte HA-Administratoren und Eigentümer.

Automationen können `family_access_manager.set_vacation` mit `enabled: true/false` verwenden. Die bisherigen Light-/Shutter-Dienste leiten an diesen Dienst weiter und behalten den ursprünglichen HA-Benutzerkontext: echte Administratoren oder vertrauenswürdige HA-Automationen dürfen schalten. Ein reines Anwendungs-Verwaltungsrecht berechtigt nicht zum globalen Umschalten. Alte lokale WebSocket-Schreibzugriffe und Sicherungswerte können den zentralen Modus nicht überschreiben.


# Hausarbeiten Manager

Lokaler Hausarbeitenkalender für Home Assistant. Eltern planen Aufgaben für Maximilian und Paul; die Kinder sehen ihre eigenen Aufgaben und können eigene Hausarbeiten anlegen. Wiederholungen, Urlaubszeiträume und Erledigungen werden lokal gespeichert.

## Version 0.1.1

- **Vera/Manuel:** einmalige und wiederkehrende Aufgaben für Maximilian, Paul oder beide Kinder anlegen, bearbeiten und löschen. Erledigungen für beide Kinder möglich.
- **Maximilian/Paul:** eigene Termine der nächsten sieben Tage sehen und abhaken. Selbst angelegte Aufgaben für sich selbst bearbeiten und löschen. Von Eltern zugewiesene Aufgaben dürfen erledigt, aber nicht umgeplant werden.
- **Kalenderkarte:** heute und die folgenden sechs Tage, gruppiert nach Datum. Es erscheinen nur Tage mit offenen Einträgen; leere Tage werden ausgeblendet. Erledigte Termine verschwinden. Jede Zuordnung an ein Kind hat eine eigene Erledigung: Bei einer Aufgabe für beide muss jedes Kind seinen Termin abhaken.
- **Wiederholungen:** einmalig; täglich/alle X Tage; wöchentlich/alle X Wochen an gewählten Wochentagen; erster bis fünfter oder letzter Wochentag im Monat, auch alle X Monate.
- **Urlaub:** Der zentrale Modus in Family Access pausiert die Hausarbeiten beider Kinder. Termine im Zeitraum entfallen, auch einmalige Aufgaben. Kein Nachholstapel und keine Verschiebung des Wiederholungsrhythmus. Nach dem Ende des Zeitraums laufen die regulären Termine weiter.
- **Native HA-Kalender:** je ein Kalender für Maximilian und Paul, zusätzlich zur interaktiven Karte.
- **Gestaltung:** kompakte Karte, Register und Zeilen im Stil von Light Manager und Shutter Manager. HA-Themenfarben, keine externen Frontend-Bibliotheken.

## Installation über Marketplace/HACS

1. Marketplace/HACS → ⋮ → Benutzerdefinierte Repositories.
2. Repository `https://github.com/v9h45n47mh-lab/hausarbeiten-manager` hinzufügen, Kategorie **Integration**.
3. **Hausarbeiten Manager** herunterladen und Home Assistant neu starten.
4. Einstellungen → Geräte & Dienste → Integration hinzufügen → **Hausarbeiten Manager**.
5. Vera, Manuel, Maximilian und Paul jeweils dem tatsächlichen, eigenen **HA-Benutzerkonto** zuordnen. Vier unterschiedliche Konten sind erforderlich. Es sind Benutzer-IDs, keine iPhone-Geräte-IDs. Änderungen sind später über die Optionen der Integration möglich.
6. Dashboard bearbeiten → Karte hinzufügen → Manuell:

```yaml
type: custom:hausarbeiten-manager-card
title: Hausarbeiten
```

Auf den Kinder-Dashboards dieselbe Karte einfügen. Die Ansicht richtet sich nach dem angemeldeten HA-Konto. Kein `person:`-Parameter und keine Namensauswahl im Kinder-Dashboard nötig. Die JavaScript-Karte wird mit der Integration automatisch geladen. Browser bzw. Companion-App nach dem HA-Neustart neu laden.

Bei manueller Installation den Ordner `custom_components/hausarbeiten_manager` nach `/config/custom_components/` kopieren, dann ab Schritt 3 fortfahren.

## Access Control

Für die Rollen von Maximilian und Paul (sowie eingeschränkte Elternrollen) unter **Advanced → Always allow (one pattern per line)** ergänzen:

```text
hausarbeiten_manager/*
```

Damit werden ausschließlich die Befehle dieser Integration zugelassen. Die Integration prüft bei JEDEM Abruf und Schreibaufruf die tatsächliche angemeldete Benutzer-ID: Kinder bekommen nur ihre eigenen Termine und dürfen weder für das andere Kind schreiben noch Urlaube ändern. Native HA-Administratoren dürfen die Aufgabenverwaltung verwenden; die globalen Urlaubseinstellungen werden ausschließlich in Family Access durch echte HA-Administratoren verwaltet. Auch Vera und Manuel erhalten die Elternfunktionen über die explizite Kontozuordnung, ohne HA-Administratoren sein zu müssen.

Für die zusätzlichen nativen Kalender die tatsächlichen Entitäts-IDs unter Entwicklerwerkzeuge → Zustände prüfen. Erwartet:

- `calendar.hausarbeiten_maximilian`
- `calendar.hausarbeiten_paul`

Maximilian nur seinen Kalender mit Lesen freigeben, Paul nur seinen, Eltern beide. Vorhandene Labels können hierfür verwendet werden. Die Rechte auf native Kalender werden von HA bzw. Access Control verwaltet; die eigene Karte filtert unabhängig davon im Backend. Ohne eine solche Einschränkung zeigt das normale HA-Berechtigungsmodell möglicherweise auch andere Kalender. Die Kontozuordnung allein ändert keine HA-Entitätsrechte.

## Aufgaben anlegen

In der Karte auf **+ Hausarbeit** klicken. Eltern wählen ein oder beide Kinder. Bei den Kindern ist nur die eigene Person zulässig.

- **Täglich:** Startdatum wählen, Wiederholung täglich, Abstand 1.
- **Alle zwei Wochen samstags:** Startdatum in der gewünschten ersten Woche, Wiederholung wöchentlich, Abstand 2, Wochentag Sa. Die erste Woche beginnt montags; es gibt keine Termine vor dem Startdatum.
- **Jeden zweiten Samstag im Monat:** Wiederholung bestimmter Wochentag im Monat, Abstand 1, Sa, Zweiter.
- **Einmalig:** Datum und einmalig wählen.

Ein fünfter Samstag erzeugt nur in Monaten mit fünf Samstagen einen Termin. Eine optionale Endgrenze gilt einschließlich dieses Tages.

## Erledigen und Bearbeiten

Das leere Kästchen neben einem Termin markiert genau diesen Termin für genau dieses Kind als erledigt. Er verschwindet nach erfolgreichem Speichern. Andere Termine derselben Serie und das andere Kind bleiben offen. Die Karte aktualisiert sich spätestens alle 15 Sekunden; nach eigenen Änderungen sofort.

Unter **Hausarbeiten / Meine Aufgaben** liegen die Vorlagen. Das Löschen einer Vorlage entfernt alle noch angezeigten Termine dieser Vorlage. Bestehende Erledigungsnachweise bleiben im lokalen Speicher erhalten; ein eigener Erledigungsverlauf ist in 0.1.0 noch nicht Teil der Oberfläche.

Die Standardansicht zeigt heute bis heute + 6 Tage. Frühere unerledigte Termine bleiben im nativen Kalender am ursprünglichen Datum sichtbar und werden nicht automatisch auf heute verschoben.

## Urlaubsmodus

Echte HA-Administratoren öffnen **Family Access → Einstellungen → Urlaubsmodus** und schalten den zentralen Modus ein oder aus. Das Ausschalten beendet einen laufenden Urlaub mit gestern. Die Hausarbeiten-App enthält keinen eigenen Urlaubsschalter. Bereits vergangene Urlaubstage bleiben gespeichert, damit ausgelassene Termine nicht nachträglich wieder erscheinen. Das Setzen eines Urlaubs kann keine vergangenen Tage nachträglich überspringen.

## Speicherung und Grenzen

Aufgaben, Erledigungen, Urlaubszeiträume und Revisionen werden über HA Store in `/config/.storage/hausarbeiten_manager` gespeichert und gehören in das HA-Backup. Die Integration hat keine Verbindung zur Haushalts-App und übernimmt bisherige Hausarbeiten nicht automatisch. Diese müssen zunächst neu angelegt werden; die alte Verwaltung erst nach dem Test abschalten. Der Spülmaschinendienst bleibt eine separate Integration.

Änderungen werden erst nach erfolgreichem Speichern an die Karte gemeldet. Gleichzeitige Änderungen werden über eine Revision geprüft; bei Konflikten neu laden und erneut bearbeiten. Ein geöffnetes Formular wird nicht durch Hintergrundaktualisierung überschrieben.

Grenzen: maximal 500 Vorlagen, keine zusätzlichen Erinnerungs-Pushes, kein Punktesystem, keine automatische Übernahme aus der Haushalts-App. Diese Version verwendet ganztägige Aufgaben ohne Uhrzeit.

## Validierung

25 Tests prüfen Wiederholungen (einschließlich Monatspositionen und Schaltjahr), Urlaubsverhalten, getrennte Erledigungen, JSON-Wiederherstellung und serverseitige Rechte. DOM-Prüfungen decken die Sieben-Tage-Ansicht, Abhaken, Eltern-/Kinderbedienelemente, sichere Textdarstellung und Benutzerwechsel ab.

```sh
python3 -m unittest discover -s tests -v
# Für die optionale Frontend-Entwicklungsprüfung linkedom installieren:
node tests/test_card.cjs
```

Python- und JavaScript-Syntax wurden geprüft. Ein Lauf in einer echten HA-Instanz und ein visueller Test mit deinen iPhones stehen aus.

## Neu in 0.1.1

- Urlaubsmodus und Urlaubsverwaltung befinden sich im Einstellungsbereich (Zahnrad).
- Einstellungen sehen und ändern ausschließlich die in der Integration zugeordneten Konten von Vera und Manuel. Andere Administratoren erhalten dadurch keinen Zugriff auf den Urlaubsmodus.
- Die Sieben-Tage-Ansicht blendet Tage ohne offene Einträge aus. Wird der letzte Termin eines Tages erledigt, verschwindet auch dessen Tagesüberschrift.
- Das vorgemerkte Logo wird mit dieser Version noch nicht erstellt.

## Neu in 0.1.2

Vera und Manuel legen Hausarbeiten unter Einstellungen (Zahnrad) an und verwalten sie dort. Kinder haben auf der Hauptseite **+ Einmalige Arbeit**, ausschließlich für sich selbst. Kinder können keine Wiederholungen anlegen. Tagesüberschriften sind auf- und zuklappbar. Gleichnamige Aufgaben eines Tages werden in der Elternansicht zusammengefasst; jedes Kind behält ein eigenes Häkchen. Bei mehreren gleichnamigen Aufgaben desselben Kindes am selben Tag erledigt dessen Häkchen alle dazugehörigen Termine. Die Erledigung für das andere Kind bleibt offen.

## Neu in 0.1.3

Versionsnummer nur in Einstellungen; kein Benutzername im Kartenkopf. Urlaubsmodus über den Schalter unter Einstellungen ein-/ausschalten. Kein Zeitraum, keine automatische Abschaltung. Während der Pause entfallen Hausarbeiten; nach Ausschalten laufen sie ab heute wieder im gewohnten Rhythmus. Vergangene pausierte Tage bleiben ausgelassen. Beim Update wird ein aktuell laufender alter Urlaubszeitraum zu einem dauerhaft eingeschalteten Schalter; zukünftige alte Urlaubsplanungen entfallen.

Nur Maximilian und Paul können jeweils eigene Termine abhaken. Vera und Manuel sehen die Zuordnung und verwalten Aufgaben, können aber keine Erledigungen vornehmen. Das wird im Backend geprüft.

## Logo ab 0.2.0

Eigenes Logo für Home Assistant und Marketplace: Aufgabenliste mit Häkchen und Besen, farblich passend zur Spülmaschinen-App. Die Markenbilder liegen als `brand/icon.png` (256 × 256) und `brand/icon@2x.png` (512 × 512) innerhalb der Integration. Die funktionale Logik ist unverändert.

Update im Marketplace installieren, Home Assistant neu starten und Dashboard/Companion-App neu laden. Das Dashboard-YAML bleibt gültig. Die tatsächliche Logoanzeige in deinem Marketplace bleibt vor Ort zu prüfen; zwischengespeicherte Bilder können verzögert aktualisiert werden.

## Wiederholung ab 0.2.0

Die Aufgabenanlage bietet ein Startdatum und den Schalter **Wiederkehrend**. Nach dem Einschalten erscheint **Wiederholen alle** mit einer Zahl von 1 bis 365 und der Einheit **Tag, Woche, Monat oder Jahr**. Es gibt keine Uhrzeiten und kein Ganztägig-Feld.

- Tag: alle X Tage ab dem Startdatum.
- Woche: alle X Wochen, mit einzeln anwählbaren Wochentagen M/D/M/D/F/S/S. Die Startwoche ist der Anker, Termine vor dem Startdatum entfallen.
- Monat: alle X Monate, entweder am Kalendertag des Startdatums oder an ausgewählten Wochentagen mit Erster/Zweiter/Dritter/Vierter/Fünfter/Letzter (z. B. jeden zweiten Samstag im Monat).
- Jahr: alle X Jahre am Tag und Monat des Startdatums.
- **Bis (optional)** begrenzt die Serie einschließlich des gewählten Datums; leer bedeutet ohne Enddatum. Ohne Wiederkehrend wird nur das Startdatum verwendet.

Kalendertage, die nicht existieren, werden übersprungen: Eine monatliche Aufgabe am 31. fällt z. B. im Februar aus; der jährliche 29. Februar erscheint nur in passenden Schaltjahren. Die Vorschau im Editor weist darauf hin.

Bestehende Serien und Erledigungen bleiben erhalten. Beim Bearbeiten einer bisherigen monatlichen Wochentagsregel wird deren Muster im neuen Editor vorbelegt. Kinder sehen weiterhin nur die Anlage einmaliger eigener Arbeiten; Wiederholungsregeln können nur über die Elternverwaltung angelegt werden.

33 Logiktests und Frontend-DOM-Prüfungen erfolgreich, einschließlich Monats-/Jahresabstand, Schaltjahren, alten Serien, Editor-Eingaben und Kinderrechten. Ein visueller Test im laufenden HA steht aus. Marketplace-Update installieren, HA neu starten und Dashboard/App neu laden. Das Dashboard-YAML bleibt gültig.

## Erledigt und wieder offen ab 0.2.1

Ein Klick auf das eigene Häkchen markiert den Termin als erledigt. Der Titel wird durchgestrichen und das Häkchen bleibt angehakt. Ein erneuter Klick öffnet diesen Termin wieder. Nur das jeweilige Kind darf seinen eigenen Termin umstellen; Vera und Manuel sehen den Status, dürfen aber weiterhin nicht für die Kinder abhaken oder wieder öffnen.

Erledigte Termine bleiben bis einschließlich ihres **Fälligkeitstags** sichtbar. Am Folgetag verschwinden sie aus der Sieben-Tage-Ansicht automatisch. Beispiel: Eine für Donnerstag fällige Arbeit wird bereits Dienstag erledigt; sie bleibt bis Donnerstag durchgestrichen und verschwindet Freitag. Der Status bleibt gespeichert, auch nach Neustart. Bestehende Erledigungen für heute und die nächsten sechs Tage erscheinen entsprechend wieder durchgestrichen.

Bei zusammengefassten Elternzeilen wird jedes fertige Kind einzeln markiert. Der gemeinsame Titel wird erst durchgestrichen, wenn alle zugehörigen Termine erledigt sind. Die Zähler zeigen nur die noch offenen Aufgaben. Auch Tage mit ausschließlich erledigten Aufgaben bleiben bis zum nächsten Tag sichtbar. Der native HA-Kalender enthält weiterhin nur offene Termine; die Durchstreichung betrifft die Manager-Karte.

Der neue WebSocket-Befehl heißt `hausarbeiten_manager/reopen`. Die bestehende Access-Control-Freigabe `hausarbeiten_manager/*` deckt ihn ab; bei expliziter Befehlsliste ergänzen. Benutzerprüfung, Revision und Speicherung erfolgen serverseitig wie beim Abhaken.

38 Logiktests und Frontend-DOM-Prüfungen erfolgreich: frühzeitiges Erledigen, Fälligkeitstag/Folgetag, Wiederöffnen, getrennte Kinder/Termine, Berechtigungen, Elternansicht und Zähler. Ein Live-Test in HA steht aus. Update im Marketplace installieren, HA neu starten und Dashboard/App neu laden. Dashboard-YAML und Benutzerzuordnung bleiben gültig.

## Abwechselnde Aufgaben ab 0.2.2

In der Elternverwaltung gibt es bei der Aufgabenanlage die Option **Abwechselnd** und die Auswahl **Wer beginnt?** (Paul oder Maximilian). Einschalten wählt beide Kinder und aktiviert Wiederkehrend. Danach wie gewohnt den Rhythmus festlegen, z. B. alle 1 Woche am Samstag. Wiederkehrend ausschalten deaktiviert auch Abwechselnd.

Beispiel mit Startkind Paul: erster fälliger Samstag Paul, zweiter Maximilian, dritter Paul. Nur das zuständige Kind sieht diesen Termin in seiner Ansicht und darf ihn abhaken oder wieder öffnen. Eltern sehen die jeweilige Zuordnung. Die übrigen Rechte bleiben gültig; Kinder können selbst keine abwechselnden Serien anlegen.

Der Wechsel richtet sich nach den **geplanten Terminen**, unabhängig davon, wann oder ob abgehakt wird. Bei mehreren ausgewählten Wochentagen wechselt die Zuständigkeit bei jedem einzelnen Termin. Ausgesetzte Urlaubstermine lassen den Kalender-Rhythmus unverändert weiterlaufen; Monate ohne gewählten Kalendertag bzw. Jahre ohne den 29. Februar enthalten dagegen keinen Termin und lösen keinen Wechsel aus.

Vorhandene Aufgaben werden nicht automatisch umgestellt. Erst die ausdrücklich aktivierte Option ändert die Zuordnung einer Serie; eine spätere Änderung an Startdatum, Wiederholung oder Startkind berechnet deren Zuständigkeit neu. Erledigungen bleiben mit ihrer bisherigen Termin-/Personenkennung gespeichert.

45 Logiktests und Frontend-DOM-Prüfungen erfolgreich, darunter Startkind, Wochenwechsel, alle Wiederholungsmuster, Monatslücken, Schaltjahre, Urlaub, berechtigte Erledigung/Wiederöffnung und unveränderte Altaufgaben. Ein Live-Test in HA steht aus. Marketplace-Update installieren, HA neu starten und Dashboard/App neu laden. Dashboard-YAML bleibt gültig.

## Kompakte Ansicht ab 0.2.3

Die separate Tabzeile „Nächste 7 Tage“ und der Aktualisieren-Button entfallen. Die Ansicht zeigt weiterhin die nächsten sieben Tage. Vera und Manuel erreichen Einstellungen über das Zahnrad im Kopf und wechseln per Zurück-Pfeil zur Übersicht. Kinder sehen kein Zahnrad. Die Versionsnummer steht ausschließlich in den Einstellungen.

Die automatische Aktualisierung alle 15 Sekunden bleibt bestehen. Zusätzlich kann die Ansicht über die Aktualisierungsfunktion der HA-App (nach unten ziehen, sofern dort verfügbar) neu geladen werden. Kein zusätzlicher Zieh-Handler in der Karte.

Frontend-DOM-Prüfungen und JavaScript-Syntaxprüfung erfolgreich. Marketplace-Update installieren, HA neu starten und Dashboard/App neu laden. Dashboard-YAML bleibt gültig.

## Live-Sync ab 0.2.4

Abhaken, Wiederöffnen, Änderungen an Aufgaben und Urlaubsmodus werden sofort an geöffnete Manager-Karten gemeldet. Jede Karte lädt anschließend ihren individuell gefilterten Stand. Der Server sendet im Abo nur eine leere Änderungsmeldung, keine gemeinsamen Aufgabenlisten. Die Benutzerprüfung bleibt im normalen Datenabruf und bei jeder Änderung serverseitig aktiv.

Die Verbindung nutzt den HA-WebSocket. Ein neues Abo sendet sofort ein Aktualisierungssignal, auch nach automatischem Wiederverbinden. Beim Entfernen einer Karte oder Benutzerwechsel wird das Abo beendet. Während eines Bearbeitungsdialogs werden dessen Eingaben erhalten und die Datenrevision aktualisiert; das Formular wird nicht durch Live-Updates ersetzt. Konkurrierende Änderungen am selben Termin können weiterhin einen erneuten Abruf erfordern. Die automatische Aktualisierung alle 15 Sekunden bleibt als Rückfallebene erhalten, etwa bei fehlender Abo-Freigabe. Hintergrund-Apps können durch das Betriebssystem pausiert werden; nach Rückkehr/Verbindungsaufbau wird nachgeladen.

**Access Control:** In den betroffenen Rollen unter Advanced → Always allow zusätzlich diese Zeile ergänzen:

```text
hausarbeiten_manager/subscribe
```

Bei einer Freigabe von `hausarbeiten_manager/*` ist keine weitere Befehlsfreigabe nötig. Vorhandene Entitätsrechte (z. B. Lesezugriff auf die eigene person-Entität für Abhaken) und die übrigen Befehlsfreigaben bleiben erforderlich.

Das Einstellungssymbol ist jetzt wie in der Spülmaschinen-App das ausgefüllte Zahnrad `mdi:cog`. Es bleibt ausschließlich Vera/Manuel sichtbar.

49 Python-Tests und beide Frontend-DOM-Prüfungen erfolgreich: Echtzeitmeldung beim Abhaken/Wiederöffnen, zwei Clients, individuelle Daten, Speicherfehler, Tageswechsel, erhaltene Formulare, Aktualisierungen während laufender Abrufe, Abo-Abmeldung und Rückfallebene. Ein Live-Test in einer laufenden HA-Instanz steht aus. Update im Marketplace installieren, HA neu starten und Dashboard/App neu laden. Das Dashboard-YAML bleibt gültig.

## Gemeinsame Oberfläche ab 0.3.0

Die Karte verwendet HA UI Kit **1.0.0**, fest mitgeliefert unter `frontend/family-ui/1.0.0/`. Navigation, Einstellungen, Klappbereiche, Symbole, Schrift, Farben und Abstände stammen aus dem gemeinsamen Modul. Die Versionszeile steht weiterhin nur in den Einstellungen für Vera/Manuel. Keine Zusatzinstallation, keine externen Laufzeitaufrufe. Bestehende Dashboard-YAML, Daten und Berechtigungen bleiben gültig. Nach dem Marketplace-Update HA neu starten und Dashboard/App neu laden.

## UI-Kit-Update 0.3.1

Die aktive Karte verwendet nun HA UI Kit **1.1.0** aus dem lokalen Ordner `frontend/family-ui/1.1.0/`. Die bisherigen Funktionen, Daten, Karten-YAML und Berechtigungen bleiben erhalten. Die neuen Programm- und Sortierkomponenten des Kits stehen mit zur Verfügung; diese Anwendungen besitzen keine Programm-Sortierfunktion.

## UI-Kit-Update 0.3.2

Aktive UI-Version: **1.2.1**, lokal unter `frontend/family-ui/1.2.1/`. Gemeinsame Bausteine für Aufgaben/Auswahlfelder beziehungsweise Statistik werden direkt genutzt. Daten, Funktionen, Karten-YAML und Berechtigungen bleiben gültig. Nach dem Update HA neu starten und Dashboard/App neu laden.

## Strikte UI-Kit-Übereinstimmung ab 0.4.0

Die Karten injizieren ausschließlich `UI_CSS` aus HA UI Kit 1.2.1. Es gibt keine lokalen visuellen CSS-Regeln. Aufgaben, Erledigungsereignisse, Wiederholungseditor und Dialoge beziehungsweise Verlaufsgruppen/Zähler und Statistiken verwenden die gemeinsamen Komponenten. Browserprüfungen liegen unter `tests/ui-browser.cjs` und laufen im Workflow „UI Kit browser verification“. Sie vergleichen die Gestaltung mit einer Kit-Referenzkarte bei 320/375/390/430/1100 px, hell/dunkel, einschließlich Dialogen, Rollenansichten und Live-Sync.


## Zentrale Rollenrechte

Rollenrechte: eigene Aufgaben, Verwaltung aller Aufgaben sowie Urlaub/Einstellungen. Die bestehende Zuordnung zwischen HA-Konto und Familienmitglied bleibt als Identitätszuordnung erhalten. Elternnamen vergeben bei aktiver zentraler Verwaltung keine zusätzlichen Rechte.

Berechtigungen werden jetzt in **Family Access → Anwendung → Rolle** verwaltet. Benutzer können mehrere Rollen erhalten; ihre Freigaben ergänzen sich. Vorhandene Anwendungsrechte werden einmalig in Rollen mit dem Zusatz „übernommen“ importiert und den bisherigen Benutzern zugeordnet. Dashboardfreigaben und die Aktivierung der Dashboardnavigation werden dadurch nicht verändert.

Zum Entziehen eines Rechts alle zugewiesenen Rollen einschließlich übernommener Rollen prüfen. Neue Benutzer erhalten nach der Übernahme keine automatischen Anwendungsrechte. Echte HA-Administratoren behalten Vollzugriff zur Wiederherstellung. Geräte-, Eigentümer- und externe Kontoberechtigungen gelten zusätzlich; eine Rolle erzeugt keine HA-Administratorrechte.

**Aktualisierung:** zuerst Family Access Manager 1.1.0 oder neuer, danach die beteiligten Anwendungen aktualisieren und Home Assistant neu starten. Solange Family Access nicht eingerichtet ist, bleibt die bisherige Rechtevergabe erhalten. Ist Family Access eingerichtet, aber nicht verfügbar oder zu alt, werden Anwendungsaktionen für normale Benutzer abgelehnt. Lokale Benutzer-/Personen-, Geräte- und Musikkontozuordnungen bleiben für Identität und Eigentum erhalten; Rechte werden zentral vergeben.


## Überfällige Aufgaben ab 0.5.1

Unerledigte Aufgaben bleiben nach ihrem Fälligkeitsdatum sichtbar. Überfällige Tagesgruppen stehen vor heute und der unveränderten Vorschau auf die nächsten sieben Tage. Das ursprüngliche Datum und die Einteilung bleiben erhalten; bei abwechselnden Aufgaben wird der Rhythmus nicht verschoben. Ältere offene Termine werden aus den gespeicherten Aufgaben wiederhergestellt, ohne zeitliche Abschneidegrenze von einer Woche oder einem Jahr.

Beim Erledigen eines überfälligen Termins verschwindet dieser aus der Liste. Für heutige und künftige Termine bleibt die bisherige Darstellung bestehen: erledigt durchgestrichen bis zum Tag nach der Fälligkeit, erneut anklicken öffnet wieder. Urlaubstage erzeugen keine nachzuholenden Aufgaben. Rechte, Eltern-Gruppierung und Live-Synchronisierung bleiben erhalten.

In HACS aktualisieren, Home Assistant neu starten und Dashboard/App neu laden. Keine neuen Helfer oder Berechtigungen nötig. Es erscheinen auch bisher ausgeblendete ältere, unerledigte Aufgaben.


## Überfällige Aufgaben ab 0.5.2: maximal zehn Tage

Nicht abgehakte Hausarbeiten bleiben bis einschließlich zum zehnten Kalendertag nach ihrer Fälligkeit sichtbar. Ab dem elften Tag verschwinden sie aus der Anzeige. Die Vorschau für heute und die nächsten sechs Tage bleibt erhalten. Beispiel: Fällig am 1. Januar → sichtbar bis einschließlich 11. Januar, ab 12. Januar ausgeblendet.

Die Begrenzung gilt für alle Benutzeransichten und Aufgabenarten. Ausgeblendete Termine werden weder gelöscht noch als erledigt markiert; Wiederholungen und die abwechselnde Einteilung laufen wie bisher weiter. Berechtigungen, Urlaubspausen und Live-Synchronisierung bleiben erhalten.

In HACS aktualisieren, Home Assistant neu starten und Dashboard/App neu laden. Keine neuen Helfer oder Berechtigungen nötig.
