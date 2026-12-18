#!/usr/bin/env python3
"""Wandelt die Fragen-Excel (Key-User SD) in data/fragen.json für das Lerntool um.

Aufruf (im Repo-Ordner):
    pip install openpyxl
    python tools/excel_zu_json.py "Pfad/zur/KeyUser_SD.xlsx"

Erwarteter Aufbau der Excel (erstes Tabellenblatt, ab Zeile 2):
    Spalte C: "Frage" oder "Antwort"
    Spalte E: Text. Fragen beginnen mit der Nummer ("12. ..."), Antworten haben
              keinen Buchstaben; die App vergibt A, B, C ... in Excel-Reihenfolge.
    Richtig-Markierung, vier Spalten: F = True/False, G = "YES", H = "X", K = "R"/"F".
    Es gilt die Mehrheit dieser vier Spalten; widersprechen sie sich, gibt das
    Skript eine Warnung aus (Beispiel: einzelnes "X" in Spalte H ohne die anderen).
Alle anderen Spalten werden ignoriert.

Die Anzahl richtiger Antworten wird aus den Markierungen berechnet.
Hinweise wie "Auf diese Frage gibt es 2 richtige Antworten" werden aus dem
Fragetext entfernt (die App zeigt den Hinweis selbst an). Weicht ein solcher
Hinweis von der Zahl der Markierungen ab, gibt das Skript eine Warnung aus.

Ergänzende Fragen aus tools/ergaenzungen.py werden hinten angehängt.

Bekannte Fehler im Lösungsschlüssel der Excel werden über KORREKTUREN (unten)
fest korrigiert, damit sie auch nach einem neuen Import erhalten bleiben.
"""
import json
import re
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ergaenzungen import ERGAENZUNGEN, als_fragen  # noqa: E402

try:
    import openpyxl
except ImportError:
    sys.exit("Bitte zuerst installieren:  pip install openpyxl")

SPALTE_TYP = 3       # C
SPALTE_TEXT = 5      # E
SPALTE_WAHR = 6      # F  True/False
SPALTE_YES = 7       # G  YES
SPALTE_X = 8         # H  X
SPALTE_RF = 11       # K  R/F

# Korrekturen am Lösungsschlüssel: Fragenummer -> Anfänge der Antworttexte, die richtig sind.
# Greift nur, wenn alle genannten Antworten in der Frage gefunden werden; sonst Warnung.
KORREKTUREN = {
    # Frage 239 fragt nach den falschen Aussagen; die Excel markiert die laut Buch
    # zutreffenden (S4605 S. 164, 194, 224, 246, 272). Abgestimmt mit Kevin am 15.12.2026.
    239: [
        "Beim Speichern des Sofortauftrags",
        "Ein Einteilungstyp wird nicht verwendet",
        "Jeder Verkaufsbeleg kann mit Bezug",
    ],
}

RE_FRAGE_NR = re.compile(r"^(\d+)\.\s*(.*)$", re.S)
RE_HINWEIS = re.compile(
    r"\s*(Hinweis:\s*Auf diese Frage gibt es\s*(\d+)\s*richtige Antworten\.?"
    r"|(\d+)\s*richtige Antworten\.?)\s*$",
    re.I,
)


def bereinigen(text):
    text = str(text).replace("\r", "").strip()
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\s*\n\s*", " ", text)
    return text


def wert(ws, zeile, spalte):
    v = ws.cell(zeile, spalte).value
    return "" if v is None else str(v).strip().lower()


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    quelle = Path(sys.argv[1])
    ziel = Path(sys.argv[2]) if len(sys.argv) > 2 else Path(__file__).resolve().parent.parent / "data" / "fragen.json"

    ws = openpyxl.load_workbook(quelle, data_only=True).worksheets[0]
    fragen, aktuell, warnungen = [], None, []

    for zeile in range(2, ws.max_row + 1):
        typ = wert(ws, zeile, SPALTE_TYP)
        roh = ws.cell(zeile, SPALTE_TEXT).value
        if roh is None or not str(roh).strip():
            continue
        text = bereinigen(roh)

        if typ == "antwort":
            if aktuell is None:
                warnungen.append(f"Excel-Zeile {zeile}: Antwort ohne vorherige Frage – übersprungen")
                continue
            stimmen = [
                wert(ws, zeile, SPALTE_WAHR) == "true",
                wert(ws, zeile, SPALTE_YES) == "yes",
                wert(ws, zeile, SPALTE_X) == "x",
                wert(ws, zeile, SPALTE_RF) == "r",
            ]
            richtig = sum(stimmen) >= 3
            if 0 < sum(stimmen) < 4:
                warnungen.append(
                    f"Frage {aktuell['nr']} (Excel-Zeile {zeile}): Markierungen widersprechen sich "
                    f"(F/G/H/K = {stimmen}) – gewertet als {'richtig' if richtig else 'falsch'}")
            buchst = chr(65 + len(aktuell["antworten"]))
            aktuell["antworten"].append({"id": buchst, "text": text, "richtig": richtig})
            continue

        if typ != "frage":
            warnungen.append(f"Excel-Zeile {zeile}: Spalte C ist weder 'Frage' noch 'Antwort' – übersprungen")
            continue

        nr = None
        m = RE_FRAGE_NR.match(text)
        if m:
            nr, text = int(m.group(1)), m.group(2)
        hinweis = None
        h = RE_HINWEIS.search(text)
        if h:
            hinweis = int(h.group(2) or h.group(3))
            text = text[: h.start()].strip()
        aktuell = {"nr": nr, "frage": text.strip(), "antworten": [], "_zeile": zeile, "_hinweis": hinweis}
        fragen.append(aktuell)

    ausgabe = []
    letzte_nr = 0
    for i, f in enumerate(fragen, start=1):
        if f["nr"] in KORREKTUREN:
            anfaenge = KORREKTUREN[f["nr"]]
            treffer = [a for a in f["antworten"] if any(a["text"].startswith(x) for x in anfaenge)]
            if len(treffer) == len(anfaenge):
                for a in f["antworten"]:
                    a["richtig"] = a in treffer
                warnungen.append(f"Frage {f['nr']}: Lösungsschlüssel per KORREKTUREN gesetzt")
            else:
                warnungen.append(f"Frage {f['nr']}: Korrektur passt nicht mehr zu den Antworttexten – nicht angewendet")
        anz = sum(a["richtig"] for a in f["antworten"])
        bez = f"Frage {f['nr'] or '(ohne Nr.)'} (Excel-Zeile {f['_zeile']})"
        if len(f["antworten"]) < 2:
            warnungen.append(f"{bez}: weniger als 2 Antworten – übersprungen")
            continue
        if anz == 0:
            warnungen.append(f"{bez}: keine richtige Antwort markiert – übersprungen")
            continue
        if f["_hinweis"] and f["_hinweis"] != anz:
            warnungen.append(f"{bez}: Text sagt {f['_hinweis']} richtige, markiert sind {anz} (es gilt die Markierung)")
        if f["nr"] is None:
            f["nr"] = letzte_nr + 1
            warnungen.append(f"{bez}: Frage hat keine Nummer – Nr. {f['nr']} angenommen")
        letzte_nr = f["nr"]
        ausgabe.append({
            "id": i,
            "nr": f["nr"],
            "frage": f["frage"],
            "antworten": f["antworten"],
            "anzahlRichtig": anz,
        })

    belegt = {f["nr"] for f in ausgabe}
    for e in ERGAENZUNGEN:
        if e["nr"] in belegt:
            warnungen.append(f"Ergänzung Nr. {e['nr']} kollidiert mit einer Excel-Frage – bitte in tools/ergaenzungen.py umnummerieren")
    ausgabe += als_fragen(len(ausgabe) + 1)

    daten = {"quelle": quelle.name, "erstellt": date.today().isoformat(), "fragen": ausgabe}
    ziel.parent.mkdir(parents=True, exist_ok=True)
    ziel.write_text(json.dumps(daten, ensure_ascii=False, indent=1), encoding="utf-8")

    print(f"{len(ausgabe)} Fragen nach {ziel} geschrieben.")
    for w in warnungen:
        print("WARNUNG:", w)


if __name__ == "__main__":
    main()
