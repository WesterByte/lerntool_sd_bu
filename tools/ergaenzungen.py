# -*- coding: utf-8 -*-
"""Ergänzende Fragen, die nicht in der Haupt-Excel (KeyUser_SD) stehen.

Quelle: Liste „SD_allgemein_2.xlsx“ (Kevin, 18.12.2026), Lösungen unverändert übernommen.
excel_zu_json.py hängt diese Fragen bei jedem Import hinten an data/fragen.json an,
damit sie nach einem neuen Excel-Import erhalten bleiben. Sie gehören nicht zum Fokus.

Felder: nr (fortlaufend nach den Excel-Fragen), quelle (Anzeige in der Karte),
frage, antworten = [(Text, richtig), ...] in fester Reihenfolge (A, B, …).
"""

RF = lambda richtig: [("Richtig", richtig), ("Falsch", not richtig)]

ERGAENZUNGEN = [
    dict(nr=245, quelle="Ergänzung (SD allgemein 2, Nr. 55)",
         frage="Welche der folgenden Aussagen trifft auf die Kommissionierung in einem mit "
               "SAP Extended Warehouse Management (EWM) verwalteten Lager zu?",
         antworten=[
             ("Die mit SAP EWM zu kommissionierende Menge wird dem Kundenauftrag entnommen", False),
             ("Bei der Warenausgangsbuchung in SAP EWM werden die dazugehörigen Lageraufgaben "
              "automatisch bestätigt.", False),
             ("SAP-EWM-Auslieferungsaufträge werden in Lageraufgaben gebündelt, auf deren Grundlage "
              "die Arbeitslast der Lagerressourcen gesteuert wird.", False),
             ("Wenn eine Auslieferung für die Kommissionierung relevant ist, werden die dazugehörigen "
              "Einzelheiten an SAP EWM übermittelt, wo ein Auslieferungsauftrag erstellt wird.", True),
         ]),
    dict(nr=246, quelle="Ergänzung (SD allgemein 2, Nr. 87)",
         frage="Im SAP EWM (Extended Warehouse Management) wird ein Auslieferungsauftrag zu der "
               "Lieferung angelegt. Richtig oder Falsch?",
         antworten=RF(True)),
    dict(nr=247, quelle="Ergänzung (SD allgemein 2, Nr. 91)",
         frage="Ein Auslieferungsauftrag enthält alle erforderlichen Daten zum Auslösen und Überwachen "
               "des vollständigen Auslieferungsprozesses. Richtig oder Falsch?",
         antworten=RF(True)),
    dict(nr=248, quelle="Ergänzung (SD allgemein 2, Nr. 112)",
         frage="Die Preisfindung (d. h. die Ermittlung der relevanten Preise, Steuern, Rabatte usw.) "
               "erfolgt in den meisten Verkaufsbelegen automatisch. Richtig oder Falsch?",
         antworten=RF(True)),
    dict(nr=249, quelle="Ergänzung (SD allgemein 2, Nr. 123)",
         frage="Da Versandstellen von entscheidender Bedeutung für den Prozess sind, versucht das System, "
               "die richtige Versandstelle für den jeweiligen Kundenauftrag automatisch zu ermitteln. "
               "Richtig oder Falsch?",
         antworten=RF(False)),
    dict(nr=250, quelle="Ergänzung (SD allgemein 2, Nr. 125)",
         frage="Die Routenfindung kann automatisch für jede lieferrelevante Position im Verkaufsbeleg "
               "erfolgen. Richtig oder Falsch?",
         antworten=RF(True)),
    dict(nr=251, quelle="Ergänzung (SD allgemein 2, Nr. 128)",
         frage="Das System muss die Versandstelle und die Route für jede einzelne Position im Verkaufsbeleg "
               "ermitteln, bevor die entsprechenden Zeitbausteine für die Terminierung verwendet werden "
               "können. Richtig oder Falsch?",
         antworten=RF(True)),
]


def als_fragen(start_id):
    """Ergänzungen im Format von data/fragen.json, ids ab start_id."""
    aus = []
    for i, e in enumerate(ERGAENZUNGEN):
        antworten = [{"id": chr(65 + j), "text": t, "richtig": r} for j, (t, r) in enumerate(e["antworten"])]
        aus.append({"id": start_id + i, "nr": e["nr"], "frage": e["frage"], "antworten": antworten,
                    "anzahlRichtig": sum(a["richtig"] for a in antworten), "quelle": e["quelle"]})
    return aus
