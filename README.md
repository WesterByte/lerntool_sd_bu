# SD-Lerntool

Eine kleine Web-App zum Lernen der Multiple-Choice-Fragen zu SAP S/4HANA Sales (SD) aus der
Excel-Datei. Läuft im Browser auf PC, Android und iPhone, ohne Anmeldung. Der Lernfortschritt
wird nur lokal im Browser des jeweiligen Geräts gespeichert (Speicher-Key `lerntool.sd.v1`,
getrennt von anderen Lerntools auf derselben Domain).

## Funktionen

- **Lernmodus:** Karten durchgehen, sofortiges Feedback mit Erklärung. Falsch beantwortete
  Karten kommen nach drei weiteren Karten erneut und beim nächsten Lernen zuerst. Eine Karte
  gilt als „gelernt“, wenn sie 3× hintereinander richtig beantwortet wurde.
- **Prüfungssimulation:** 60 zufällige Fragen, 90-Minuten-Timer, automatische Abgabe
  bei Ablauf. Keine Teilpunkte: eine Frage zählt nur, wenn alle Antworten exakt stimmen.
  Bestanden ab 55 %, mit Auszeichnung ab 75 %. Auswertung mit Fehlern und richtigen Lösungen.
- **Erklärungen** (Reiter oben, mit Suche): pro Frage die Fundstelle in den Teilnehmerhandbüchern
  S46000, S46001 und S4605 (Buch, Kapitel, Lektion, Seite), eine kurze Begründung, warum jede
  Antwort richtig oder falsch ist, und eine offene Frage zum Selbst-Beantworten. Im Lernmodus nach
  dem Prüfen und in der Prüfungsauswertung als aufklappbarer Bereich.
- **Fokus** (Reiter oben): Lernmodus und Prüfungssimulation (alle 60 Fragen, 90 Minuten, gleiche
  Regeln) nur mit den Fragen der Prüfung „SD-KU-Prüfung 1“, mit eigenem Lernstand-Überblick. Der Fortschritt ist derselbe wie im normalen Lernmodus. Wo eine Frage
  in der Prüfung abgewandelt war (andere oder weniger Antworten), steht nach dem Prüfen ein Hinweis.
- Hinweis „X richtige Antworten“ bei Fragen mit mehreren richtigen Antworten.
- Als App installierbar („Zum Home-Bildschirm“) und offline nutzbar.

## Nutzen / Teilen

Nach dem Einschalten von GitHub Pages ist die App erreichbar unter:
`https://westerbyte.github.io/lerntool_sd_bu/`

**Auf dem Handy installieren:**
- iPhone (Safari): Teilen-Symbol → „Zum Home-Bildschirm“
- Android (Chrome): Menü ⋮ → „App installieren“ bzw. „Zum Startbildschirm hinzufügen“

## GitHub Pages einschalten (einmalig)

1. Im Repository oben auf **Settings** klicken.
2. Links im Menü **Pages** wählen.
3. Unter „Build and deployment“ → **Source**: „Deploy from a branch“.
4. **Branch**: `main`, Ordner `/ (root)` → **Save**.
5. Nach 1–2 Minuten erscheint oben der Link zur Seite.

## Fragen aktualisieren

Die Fragen liegen in `data/fragen.json` und werden aus der Excel erzeugt:

```bash
pip install openpyxl
python tools/excel_zu_json.py "Pfad/zur/KeyUser_SD_mit Auswertung 1.xlsx"
```

Erwartet wird (erstes Tabellenblatt): Spalte C = „Frage“ bzw. „Antwort“, Spalte E = Text.
Richtig ist eine Antwort, wenn die Mehrheit der Markierungen in F („true“), G („yes“),
H („x“) und K („r“) dafür spricht; Abweichungen zwischen den Spalten meldet das Skript.
Ein Satz „Hinweis: Auf diese Frage gibt es N richtige Antworten“ wird aus dem Fragetext
entfernt und mit den Markierungen abgeglichen.

Fragen, die nicht in dieser Excel stehen (z. B. aus der Liste „SD allgemein 2“), stehen in
`tools/ergaenzungen.py` (Nr. 245 ff.) und werden bei jedem Import automatisch hinten angehängt.
Sie zählen zum Lernmodus und zur Prüfungssimulation, nicht zum Fokus.

Danach `data/fragen.json` committen. Der Lernfortschritt bleibt erhalten, solange der
Fragetext gleich bleibt. Wenn `app.js` oder `style.css` geändert werden, in `sw.js` die
Versionsnummer bei `CACHE` erhöhen, damit installierte Apps die neue Version laden.

## Erklärungen bearbeiten

Die Erklärungen stehen lesbar in `tools/erklaerungen_texte.py` (pro Frage Fundstellen als
(Buch, gedruckte Seite), Begründung je Antwort, offene Frage, optional ein Hinweis). Das
Inhaltsverzeichnis der Bücher steht in `tools/erklaerungen_quelle.py`. Nach einer Änderung

```bash
python tools/erklaerungen_quelle.py
```

ausführen und `data/erklaerungen.json` committen. Das Skript prüft, dass jede Antwort eine
Begründung hat, „Richtig/Falsch“ zum Lösungsschlüssel passt und die Seiten im Buch liegen.

Seitenzahlen sind die gedruckten Seiten der Teilnehmerhandbücher (Col26).
Im PDF gilt: **PDF-Seite = gedruckte Seite + 8** (bei allen drei Büchern geprüft).

Die Erklärungen hängen am Fragetext: Ändert sich eine Frage in der Excel, verschwindet ihre
Erklärung, bis sie in der Quelle angepasst ist. Bitte keine wörtlichen Auszüge aus den Büchern
aufnehmen und die PDFs nicht ins Repository legen (das Repository ist öffentlich; `.gitignore`
schließt `*.pdf` und `*.xlsx` aus).

## Fokus-Fragen bearbeiten

Die Zuordnung der Prüfungsfragen zu den Katalognummern und die Hinweise stehen in
`tools/fokus_quelle.py`. Nach einer Änderung

```bash
python tools/fokus_quelle.py
```

ausführen und `data/fokus.json` committen.

## Lokal ausprobieren

```bash
python -m http.server 8000
```
Dann http://localhost:8000 öffnen (direktes Öffnen der HTML-Datei funktioniert nicht,
weil die Fragen per `fetch` geladen werden).
