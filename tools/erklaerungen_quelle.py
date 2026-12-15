# -*- coding: utf-8 -*-
"""Erzeugt data/erklaerungen.json aus den Erklärungen in erklaerungen_texte.py.

Fundstellen sind gedruckte Seitenzahlen der Teilnehmerhandbücher
(gedruckte Seite = PDF-Seite − 8). Kapitel und Lektion werden aus dem
Inhaltsverzeichnis unten ergänzt.

Bewusst keine wörtlichen Auszüge aus den Schulungsunterlagen, nur Fundstellen
und eigene Kurzbegründungen. Die PDFs selbst gehören nicht ins Repository.

Aufruf:  python tools/erklaerungen_quelle.py
Prüft, dass jede Antwort eine Begründung hat und „Richtig/Falsch“ zum
Lösungsschlüssel in data/fragen.json passt, und schreibt data/erklaerungen.json.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from erklaerungen_texte import E  # noqa: E402

BUECHER = {
    "S46000": "S46000 – Grundlagen von SAP S/4HANA Sales (Teilnehmerhandbuch, Col26)",
    "S46001": "S46001 – Das Konzept von Available-to-Promise (ATP) in SAP S/4HANA Sales (Teilnehmerhandbuch, Col26)",
    "S4605": "S4605 – Verkaufsprozesse in SAP S/4HANA Sales (Teilnehmerhandbuch, Col26)",
}

TOC = {
  "S46000": [
    ("K", 1, "Kapitel 1: Erste Schritte in SAP S/4HANA Sales"),
    ("L", 3, "SAP S/4HANA Sales erkunden"),
    ("L", 5, "Im SAP Fiori Launchpad navigieren"),
    ("L", 14, "Organisationseinheiten in SAP S/4HANA Sales identifizieren"),
    ("K", 35, "Kapitel 2: Ausführen eines Auftragsabwicklungsprozesses in SAP S/4HANA Sales"),
    ("L", 37, "Den Auftragsabwicklungsprozess beschreiben"),
    ("L", 40, "Kundenauftragsabwicklung ausführen"),
    ("L", 57, "Der Versandprozess"),
    ("L", 69, "Durchführung der Fakturierung und Integration in SAP S/4HANA Finance"),
    ("L", 79, "Zusammenfassung des Vertriebsprozesses"),
    ("K", 89, "Kapitel 3: Pflegen der Stammdaten in SAP S/4HANA Sales"),
    ("L", 91, "Ermitteln der Datenquelle für Verkaufsbelege"),
    ("L", 93, "Geschäftspartner-Stammdaten bearbeiten"),
    ("L", 109, "Materialstammdaten pflegen"),
    ("L", 119, "Konditionsstammdaten für die Preisfindung bearbeiten"),
    ("K", 137, "Kapitel 4: Verwenden von Presales-Belegen in SAP S/4HANA Sales"),
    ("L", 138, "Presales-Belege verwenden"),
    ("K", 153, "Kapitel 5: Vertriebsanalysen und -überwachung in SAP S/4HANA Sales nutzen"),
    ("L", 155, "Erste Schritte mit SAP Smart Business für SAP S/4HANA Sales"),
    ("L", 157, "Monitoring-Apps in SAP S/4HANA Sales verwenden"),
    ("L", 163, "Integrierte Analyse verwenden"),
  ],
  "S46001": [
    ("K", 1, "Kapitel 1: Einführung in das Konzept einer Available-to-Promise-Prüfung (ATP-Prüfung)"),
    ("L", 2, "Available-to-Promise-Prüfung (ATP-Prüfung) in SAP S/4HANA Sales ausführen"),
    ("K", 31, "Kapitel 2: Analyse des Konzepts einer Available-to-Promise-Prüfung (ATP-Prüfung)"),
    ("L", 33, "Grundlegendes Verständnis von Available-to-Promise (ATP)"),
    ("L", 51, "Verfügbarkeitsprüfung (ATP-Prüfung) eines Kundenauftrags überprüfen"),
    ("K", 71, "Kapitel 3: Das Konzept der Rückstandsbearbeitung (BOP) erläutern"),
    ("L", 73, "Grundlegendes Verständnis der Rückstandsbearbeitung (BOP)"),
    ("L", 79, "Ergebnisse eines Rückstandsbearbeitungslaufs (BOP-Laufs) überprüfen"),
  ],
  "S4605": [
    ("K", 1, "Kapitel 1: Kursüberblick"),
    ("L", 3, "Kursüberblick"),
    ("K", 5, "Kapitel 2: Einführung"),
    ("L", 6, "Einführung in den Vertriebsprozess"),
    ("K", 27, "Kapitel 3: Unternehmensstrukturen im Vertrieb"),
    ("L", 28, "Unternehmensstrukturen im Vertrieb"),
    ("K", 53, "Kapitel 4: Kundenauftragsabwicklung"),
    ("L", 54, "Datenquelle – Konzept des Kunden und SAP Business Partner im Vertrieb"),
    ("K", 87, "Kapitel 5: Steuerung von Verkaufsbelegen"),
    ("L", 88, "Steuerung von Verkaufsbelegen – Verkaufsbelegart"),
    ("L", 104, "Steuerung von Verkaufsbelegen – Positionstyp"),
    ("L", 132, "Steuerung von Verkaufsbelegen – Einteilungstypen"),
    ("L", 149, "Auftragsbearbeitung – Besonderheiten"),
    ("K", 165, "Kapitel 6: Datenfluss"),
    ("L", 166, "Datenfluss in der Anwendung"),
    ("L", 183, "Kopiersteuerung"),
    ("K", 195, "Kapitel 7: Besondere Geschäftsvorfälle"),
    ("L", 196, "Besondere Geschäftsvorfälle"),
    ("K", 225, "Kapitel 8: Unvollständigkeit"),
    ("L", 226, "Konfiguration des Unvollständigkeitsschemas"),
    ("K", 247, "Kapitel 9: Partnerrollen im Vertrieb"),
    ("L", 249, "Funktion und Bedeutung der Partnerrollen"),
    ("L", 253, "Konfiguration der Partnerrollen und -findung"),
    ("K", 273, "Kapitel 10: Rahmenverträge"),
    ("L", 274, "Lieferpläne und Mengenkontrakte"),
    ("L", 294, "Wertkontrakte"),
    ("K", 331, "Kapitel 11: Materialsubstitution, Listung und Ausschluss"),
    ("L", 332, "Materialfindung"),
    ("L", 348, "Materiallistung und -ausschluss"),
    ("K", 365, "Kapitel 12: Naturalrabatt"),
    ("L", 366, "Naturalrabatt"),
    ("K", 383, "Kapitel 13: Workshop Verkauf"),
    ("L", 384, "Workshop Verkauf: Szenario Mitarbeiterverkauf"),
    ("L", 408, "Workshop Verkauf: Stücklistenszenario"),
    ("L", 443, "Workshop Verkauf: Materialfindungsszenario"),
    ("K", 471, "Kapitel 14: Anhang"),
    ("L", 473, "Anhang: Technische Zusatzinformation"),
  ],
}

SEITEN_MAX = {"S46000": 172, "S46001": 87, "S4605": 478}


def fnv1a(text):
    """Gleicher Hash wie hash() in app.js (FNV-1a über UTF-16-Codeeinheiten)."""
    h = 0x811C9DC5
    daten = text.encode("utf-16-le")
    for i in range(0, len(daten), 2):
        h ^= daten[i] | (daten[i + 1] << 8)
        h = (h * 0x01000193) & 0xFFFFFFFF
    return "%08x" % h


def fundort(buch, seite):
    kapitel = lektion = None
    for art, ab, titel in TOC[buch]:
        if ab <= seite:
            if art == "K":
                kapitel, lektion = titel, None
            else:
                lektion = titel
    return kapitel, lektion


def fundstellen(refs):
    gruppen = []
    for buch, seite in sorted(set(refs), key=lambda r: (r[0], r[1])):
        kapitel, lektion = fundort(buch, seite)
        if gruppen and gruppen[-1]["buch"] == buch and gruppen[-1]["lektion"] == lektion:
            gruppen[-1]["seiten"].append(seite)
        else:
            gruppen.append({"buch": buch, "kapitel": kapitel, "lektion": lektion, "seiten": [seite]})
    return gruppen


def main():
    basis = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
    fragen = json.load(open(os.path.join(basis, "data", "fragen.json"), encoding="utf-8"))["fragen"]
    fehler = []
    aus = []
    for q in fragen:
        e = E.get(q["nr"])
        if not e:
            fehler.append("Frage %s: keine Erklärung" % q["nr"])
            continue
        for buch, seite in e["ref"]:
            if buch not in TOC or not 1 <= seite <= SEITEN_MAX[buch]:
                fehler.append("Frage %s: ungültige Fundstelle %s S.%s" % (q["nr"], buch, seite))
        ids = {a["id"] for a in q["antworten"]}
        for k in e:
            if len(k) == 1 and k.isupper() and k not in ids:
                fehler.append("Frage %s: Begründung %s ohne passende Antwort" % (q["nr"], k))
        antworten = {}
        for a in q["antworten"]:
            text = e.get(a["id"])
            if not text:
                fehler.append("Frage %s: Antwort %s ohne Begründung" % (q["nr"], a["id"]))
                continue
            if text.startswith("Richtig") != a["richtig"]:
                fehler.append("Frage %s: Antwort %s passt nicht zum Lösungsschlüssel" % (q["nr"], a["id"]))
            antworten[a["id"]] = text
        key = fnv1a(q["frage"] + "|" + "|".join(a["text"] for a in q["antworten"]))
        eintrag = {"nr": q["nr"], "key": key, "fundstellen": fundstellen(e["ref"]),
                   "antworten": antworten, "offeneFrage": e["frage"]}
        if e.get("hinweis"):
            eintrag["hinweis"] = e["hinweis"]
        aus.append(eintrag)
    if fehler:
        print("\n".join(fehler))
        sys.exit(1)
    ziel = os.path.join(basis, "data", "erklaerungen.json")
    with open(ziel, "w", encoding="utf-8") as f:
        json.dump({"buecher": BUECHER, "erklaerungen": aus}, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print("%d Erklärungen geschrieben: %s" % (len(aus), ziel))


if __name__ == "__main__":
    main()
