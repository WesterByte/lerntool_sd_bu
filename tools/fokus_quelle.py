# -*- coding: utf-8 -*-
"""Erzeugt data/fokus.json: die 60 Fragen der Prüfung „SD-KU-Prüfung 1“ für den Reiter „Fokus“.

Jede Prüfungsfrage ist einer Frage aus data/fragen.json zugeordnet (Nummer im Katalog).
Manche Fragen standen in der Prüfung leicht abgewandelt (andere oder weniger Antworten);
das steht als kurzer Hinweis dabei und wird im Fokus-Modus nach dem Prüfen angezeigt.

Aufruf:  python tools/fokus_quelle.py
Prüft, dass jede Nummer existiert und keine doppelt vorkommt, und schreibt den
Schlüssel (gleicher Hash wie in app.js), damit die Zuordnung auch nach einer
Umnummerierung der Excel erhalten bleibt.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from erklaerungen_quelle import fnv1a  # noqa: E402

QUELLE = "SD-KU-Prüfung 1"

# (Position in der Prüfung, Nummer im Fragenkatalog, Hinweis zur Prüfungsfassung oder "")
FOKUS = [
    (1, 18, ""),
    (2, 8, "In der Prüfung stand statt „drei Ebenen: Kopf, Position und Einteilung“ die falsche Antwort "
           "„Beim Verkauf von Serviceprodukten wird der Warenausgang gegen die Faktura gebucht.“"),
    (3, 13, ""),
    (4, 140, ""),
    (5, 158, "In der Prüfung ohne „Ladegruppe“, dort mit 2 richtigen Antworten (Transportgruppe, Verfügbarkeitsprüfung)."),
    (6, 33, ""),
    (7, 204, ""),
    (8, 187, ""),
    (9, 42, ""),
    (10, 156, ""),
    (11, 182, ""),
    (12, 179, ""),
    (13, 174, ""),
    (14, 180, ""),
    (15, 87, "Achtung: In der Prüfung wurden „Bestandsmenge wird aktualisiert“ und „Fakturavorrat wird aktualisiert“ "
             "angekreuzt, der Lösungsschlüssel hier nennt „Wertänderung“ und „Bestandsmenge“. Die Prüfung hatte "
             "insgesamt 2 Fehler (einer davon im Verkaufsprozess), daher ist unklar, welche Fassung zählt."),
    (16, 186, ""),
    (17, 183, ""),
    (18, 170, ""),
    (19, 206, ""),
    (20, 17, ""),
    (21, 14, ""),
    (22, 151, ""),
    (23, 157, ""),
    (24, 165, ""),
    (25, 101, ""),
    (26, 171, ""),
    (27, 159, ""),
    (28, 123, ""),
    (29, 194, ""),
    (30, 21, ""),
    (31, 172, ""),
    (32, 185, ""),
    (33, 27, ""),
    (34, 178, ""),
    (35, 50, ""),
    (36, 188, ""),
    (37, 195, ""),
    (38, 41, "In der Prüfung stand statt „Materialbestände in alternativen Auslieferungswerken“ die falsche Antwort "
             "„Versandbedingung des Kunden“."),
    (39, 44, ""),
    (40, 3, "Achtung: In der Prüfung lautete die Frage „Wie viele bestätigte Einteilungen …?“, angekreuzt war "
            "„Drei“. Die Einteilung zum Wunschlieferdatum hat aber die bestätigte Menge 0, bestätigt sind nur die "
            "beiden Einteilungen am 30. Januar und 15. Februar. In dieser Fassung wäre also „Zwei“ richtig; "
            "das ist vermutlich der eine Fehler der Prüfung bei den Prüfmechanismen."),
    (41, 160, "In der Prüfung als Einfachauswahl ohne „für jeden Mandanten“; richtig war dort "
              "„unabhängig von Organisationseinheiten“."),
    (42, 142, ""),
    (43, 189, ""),
    (44, 52, ""),
    (45, 23, "In der Prüfung ohne die Antworten zu Konditionen und zu Kopf/Position, dafür die falsche Antwort "
             "„Beim Verkauf von Services werden Fakturabelege in der Regel mit Bezug auf Auslieferungen erstellt.“ "
             "Dort 2 richtige Antworten."),
    (46, 184, ""),
    (47, 6, ""),
    (48, 5, "In der Prüfung stand statt der Antwort zu mehreren Sparten in einem Auftrag die richtige Antwort "
            "„Jede zulässige Kombination aus Verkaufsorganisation und Vertriebsweg wird als Vertriebslinie bezeichnet.“"),
    (49, 209, ""),
    (50, 143, "In der Prüfung ohne „Liste aller Bestandsbewegungen“, dort mit 2 richtigen Antworten."),
    (51, 95, ""),
    (52, 91, ""),
    (53, 29, ""),
    (54, 145, ""),
    (55, 34, "In der Prüfung ohne „Kundenstamm des Warenempfängers“, dort mit 2 richtigen Antworten "
             "(Materialstamm, Kunden-Material-Informationsstammsatz)."),
    (56, 148, "In der Prüfung statt der Antworten zur Versandstelle und zu unterschiedlichen Warenempfängern die "
              "falschen Antworten „Eine Auslieferungsposition kann eine oder mehrere Einteilungen haben“ und "
              "„Es ist nicht möglich, eine Auslieferung mit Bezug auf viele Kundenaufträge anzulegen“."),
    (57, 12, ""),
    (58, 177, ""),
    (59, 16, "In der Prüfung stand statt der Antwort zum Einstiegsbildschirm die falsche Antwort "
             "„Ein Vertriebsbereich kann mehreren Buchungskreisen zugeordnet werden.“"),
    (60, 200, ""),
]


def main():
    basis = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
    with open(os.path.join(basis, "fragen.json"), encoding="utf-8") as f:
        fragen = {q["nr"]: q for q in json.load(f)["fragen"]}
    fehler = []
    nrs = [nr for _, nr, _ in FOKUS]
    if [p for p, _, _ in FOKUS] != list(range(1, len(FOKUS) + 1)):
        fehler.append("Positionen sind nicht lückenlos 1..N")
    doppelt = sorted({n for n in nrs if nrs.count(n) > 1})
    if doppelt:
        fehler.append("Doppelte Katalognummern: %s" % doppelt)
    liste = []
    for pos, nr, hinweis in FOKUS:
        q = fragen.get(nr)
        if not q:
            fehler.append("Frage %d (Prüfung %d) fehlt im Katalog" % (nr, pos))
            continue
        key = fnv1a(q["frage"] + "|" + "|".join(a["text"] for a in q["antworten"]))
        e = {"pos": pos, "nr": nr, "key": key}
        if hinweis:
            e["hinweis"] = hinweis
        liste.append(e)
    if fehler:
        print("\n".join(fehler))
        sys.exit(1)
    with open(os.path.join(basis, "fokus.json"), "w", encoding="utf-8") as f:
        json.dump({"quelle": QUELLE, "fragen": liste}, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print("data/fokus.json: %d Fragen" % len(liste))


if __name__ == "__main__":
    main()
