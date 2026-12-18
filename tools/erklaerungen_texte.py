# -*- coding: utf-8 -*-
"""Texte der Erklärungen (wird von erklaerungen_quelle.py eingelesen).

E[Nr] = dict(ref=[(Buch, gedruckte Seite), ...], A="Richtig. …", B="Falsch. …", …,
             frage="offene Frage", hinweis="optional")
Die Buchstaben A, B, C … entsprechen der Reihenfolge der Antworten in der Excel.
Nur eigene Formulierungen, keine Zitate aus den Schulungsunterlagen.
In den Texten nie auf Buchstaben anderer Antworten verweisen: die App mischt die Antworten.
"""
E = {}

E[1] = dict(ref=[("S46000",163),("S46000",3)],
 A="Falsch. Aggregate werden bei der Abfrage gebildet, CDS-Views lesen aber die Einzelbelege und speichern keine vorab verdichteten Summen.",
 B="Richtig. Die eingebettete Analyse in SAP S/4HANA greift über CDS-Views in Echtzeit auf die aktuellen Bewegungsdaten in der HANA-Datenbank zu.",
 C="Falsch. Zusammengefasste Daten sind typisch für klassische Data-Warehouse-Ansätze, nicht für die eingebettete Analyse.",
 D="Falsch. Die Daten werden nicht in ein separates System repliziert, sondern direkt im operativen System gelesen.",
 hinweis="CDS wird in den Büchern nicht namentlich erklärt; das Buch beschreibt die analytischen Apps, die auf Echtzeitdaten arbeiten.",
 frage="Welchen Vorteil hat es für den Vertrieb, wenn Auswertungen direkt auf den operativen Belegdaten laufen?")

E[2] = dict(ref=[("S46000",95),("S4605",249),("S4605",257)],
 A="Richtig. Ein Auftraggeber kann im Kundenstamm mehrere Warenempfänger als Partner haben; bei der Auftragserfassung wird dann einer ausgewählt.",
 B="Falsch. Eine feste Obergrenze von vier Warenempfängern gibt es nicht.",
 C="Falsch. Laut Lösungsschlüssel gehört der Warenempfänger auch hier zu den Pflichtpartnern des Verkaufsbelegs, unabhängig davon, ob später geliefert wird.",
 D="Richtig. Ohne Warenempfänger kann das System weder Versandstelle noch Lieferadresse bestimmen; ein lieferrelevanter Auftrag ist damit unvollständig und nicht anlegbar.",
 frage="Woher kommen beim Anlegen eines Auftrags Warenempfänger, Rechnungsempfänger und Regulierer?")

E[3] = dict(ref=[("S46000",47),("S46001",4),("S46001",55)],
 A="Richtig. Eine Einteilung hält den Wunsch (100 Stück zum 15. Januar, unbestätigt) fest, zwei weitere die bestätigten Teilmengen zum 30. Januar und 15. Februar.",
 B="Falsch. Zwei Einteilungen würden nur die beiden Teillieferungen abbilden; die Einteilung für den ursprünglichen Wunschtermin bleibt aber zusätzlich bestehen.",
 C="Falsch. Eine einzige Einteilung reicht nur, wenn die ganze Menge zum Wunschtermin bestätigt werden kann.",
 D="Falsch. Es gibt nur einen Wunschtermin und zwei Teilbestätigungen, also keine vierte Einteilung.",
 frage="Welche Informationen stehen in einer Einteilung und warum braucht eine lieferbare Position mindestens eine?")

E[4] = dict(ref=[("S4605",151),("S4605",152),("S4605",204)],
 A="Falsch. Gelöschte Positionen hinterlassen keine Spur; die Entscheidung soll aber nachvollziehbar dokumentiert sein.",
 B="Falsch. Eine Nullmenge erklärt nicht, warum die Gutschrift abgelehnt wurde, und ist kein vorgesehener Weg.",
 C="Falsch. Ein Nullpreis wäre eine Manipulation des Werts, keine Dokumentation der Ablehnung.",
 D="Richtig. Mit einem Absagegrund wird die Position abgelehnt, nicht weiter in Folgebelege kopiert und der Grund bleibt im Beleg sichtbar.",
 frage="Welche Wirkung hat ein Absagegrund auf den Status und den Nettowert eines Verkaufsbelegs?")

E[5] = dict(ref=[("S46000",16),("S46000",17),("S46000",18)],
 A="Richtig. Über die spartenübergreifende Abwicklung im Customizing lassen sich Materialien verschiedener Sparten in einem Auftrag erfassen.",
 B="Richtig. Ein Vertriebsbereich ist die Kombination aus Verkaufsorganisation, Vertriebsweg und Sparte.",
 C="Falsch. Das beschreibt die Sparte (Produktgruppe). Der Vertriebsweg beschreibt, auf welchem Weg Waren den Kunden erreichen, z. B. Großhandel oder Direktverkauf.",
 D="Falsch. Gerade für unterschiedliche Marktsegmente kann je Vertriebsweg anders bepreist werden.",
 E="Richtig. Ohne Sparte gibt es keinen Vertriebsbereich, und ohne Vertriebsbereich lassen sich keine Verkaufsbelege anlegen.",
 frage="Nennen Sie je ein Beispiel, wofür Vertriebsweg und Sparte in einem Unternehmen stehen könnten.")

E[6] = dict(ref=[("S46001",34),("S46001",37),("S46001",46),("S46001",49)],
 A="Richtig. Bei Komplettlieferung sucht die Prüfung den ersten Termin, an dem die ganze Menge verfügbar ist. Nach der kumulierten ATP-Logik reicht das erst nach den Zugängen aus beiden Bestellungen.",
 B="Falsch. Die Prüfung rechnet nicht mit einer Gesamtbilanz über den Monat, sondern zeitpunktbezogen mit der kumulierten ATP-Menge; zum Wunschtermin ist der Bestand bereits durch bestätigte Bedarfe gebunden.",
 C="Falsch. Ein anderer Prüfumfang kann keinen Bestand herbeizaubern; die vorhandenen Bedarfe binden die Menge trotzdem.",
 D="Richtig. Werden bestehende Bestätigungen anderer Aufträge reduziert (z. B. per Rückstandsbearbeitung), wird Menge frei und eine erneute Prüfung kann früher bestätigen.",
 frage="Warum rechnet die ATP-Prüfung mit kumulierten Mengen und nicht nur mit dem aktuellen Bestand?")

E[7] = dict(ref=[("S46001",2),("S46001",35),("S46001",44)],
 A="Falsch. Welche Bestandsarten zählen, ist über den Prüfumfang im Customizing einstellbar; Q-Bestand kann einbezogen werden.",
 B="Richtig. Der Prüfumfang legt fest, welche Bestände, Zugänge und Abgänge in die Prüfung eingehen.",
 C="Falsch. Das Feld Verfügbarkeitsprüfung (Prüfgruppe) steht in der Sicht Vertrieb: allg./Werk und nicht in der Verkaufsorganisationssicht 1.",
 D="Richtig. Optional kann mit Wiederbeschaffungszeit geprüft werden: Was nach deren Ende benötigt wird, gilt als verfügbar.",
 frage="Welche zwei Schlüssel bestimmen zusammen den Prüfumfang einer Verfügbarkeitsprüfung im Vertrieb?")

E[8] = dict(ref=[("S46000",69),("S46000",70)],
 A="Richtig. Beim Sichern der Faktura entsteht der Buchhaltungsbeleg; offene Posten und Zahlungseingang werden in der Finanzbuchhaltung bearbeitet.",
 B="Richtig. Lieferungen mit gleichen Kopfdaten (z. B. Regulierer, Zahlungsbedingung, Fakturadatum) können in einer Faktura gesammelt werden.",
 C="Falsch. Einteilungen gibt es nur im Verkaufsbeleg. Eine Faktura hat Kopf und Positionen.",
 D="Falsch. Faktura und Verkaufsbeleg sind verschiedene Belegtypen mit eigenen Arten (Fakturaart vs. Verkaufsbelegart).",
 frage="Welche Felder müssen bei Lieferungen übereinstimmen, damit sie in einer Faktura zusammengefasst werden können?")

E[9] = dict(ref=[("S46000",69),("S46000",102)],
 A="Falsch. Der Zahlungslauf verarbeitet nur die offenen Posten; eine falsche Konditionsgrundlage im Vertriebsbeleg wird dort nicht korrigiert.",
 B="Richtig. Ist die Faktura an die Buchhaltung übergeben, bleibt sie unverändert. Man storniert sie, korrigiert die Zahlungsbedingung im Auftrag und fakturiert neu.",
 C="Falsch. Stammdatenänderungen wirken nicht automatisch auf bereits angelegte Belege.",
 D="Falsch. Nach der Übergabe an die Buchhaltung sind preis- und buchungsrelevante Daten der Faktura nicht mehr änderbar.",
 hinweis="Das Buch erklärt Storno nicht ausführlich; die Regel, dass Stammdatenänderungen nicht in bestehende Belege wirken, steht im Kapitel zu Kundenstammdaten.",
 frage="Warum ist eine an die Buchhaltung übergebene Faktura nicht mehr direkt änderbar?")

E[10] = dict(ref=[("S4605",149),("S46000",47)],
 A="Richtig. Abweichende Zahlungsbedingungen auf Positionsebene sind ein Splitkriterium; die Positionen landen dann in getrennten Fakturen.",
 B="Falsch. Die Reihenfolge ist umgekehrt: Das Auslieferwerk ist Grundlage für die Versandstellenfindung, nicht umgekehrt.",
 C="Falsch. Eine Änderung auf Positionsebene gilt nur für diese Position; der Kopf bleibt, wie er ist.",
 D="Richtig. Der Kopf zeigt Summenwerte aller Positionen; ändert sich ein Positionspreis, wird der Gesamtwert neu ermittelt.",
 frage="Welche Daten in einem Auftrag dürfen auf Positionsebene vom Kopf abweichen, und wovon hängt das ab?")

E[11] = dict(ref=[("S46000",40),("S46001",4),("S46001",34)],
 A="Richtig. Jede Position hat einen Wunschtermin; die Verfügbarkeitsprüfung kann einen späteren bestätigten Termin liefern.",
 B="Falsch. Auch Dienstleistungen können über passende Positionstypen im Terminauftrag verkauft werden.",
 C="Falsch. Die Auftragsart allein verschafft keine Priorität in der Verfügbarkeitsprüfung.",
 D="Richtig. Der Auftraggeber ist Pflicht; aus seinem Stamm werden die weiteren Partner und viele Vorschlagswerte gelesen.",
 frage="Welche Daten zieht das System automatisch in den Terminauftrag, sobald der Auftraggeber eingegeben ist?")

E[12] = dict(ref=[("S46001",37),("S46001",44),("S46001",35)],
 A="Richtig. Mit oder ohne Wiederbeschaffungszeit zu prüfen, ist eine Einstellung des Prüfumfangs.",
 B="Falsch. In der Regel läuft zuerst die Terminierung (Rückwärtsterminierung zum Materialbereitstellungsdatum), danach prüft das System die Verfügbarkeit zu diesem Datum.",
 C="Falsch. Qualitätsprüfbestand kann über den Prüfumfang einbezogen werden.",
 D="Richtig. Welche Bestände, Zugänge und Abgänge zählen, wird im Customizing des Prüfumfangs festgelegt.",
 frage="Welches Datum ist der Bedarfstermin der Verfügbarkeitsprüfung und wie wird es ermittelt?")

E[13] = dict(ref=[("S4605",29),("S46000",16)],
 A="Richtig. Auf Ebene des Buchungskreises werden Bilanz und GuV für die gesetzlichen Anforderungen erstellt.",
 B="Richtig. Der Buchungskreis ist eine rechtlich selbständige Einheit mit eigener Buchhaltung.",
 C="Falsch. Jede Verkaufsorganisation ist genau einem Buchungskreis zugeordnet; darüber laufen Umsätze und Forderungen in die richtige Buchhaltung.",
 D="Falsch. Der Buchungskreis wird nicht erfasst, sondern über die Verkaufsorganisation des Belegs abgeleitet.",
 frage="Über welche Zuordnung findet das System den Buchungskreis zu einem Kundenauftrag?")

E[14] = dict(ref=[("S46000",20),("S46000",24)],
 A="Falsch. Lagerorte werden nicht der Versandstelle zugeordnet; die Versandstelle hängt am Werk.",
 B="Falsch. Eine direkte Zuordnung zum Buchungskreis gibt es nicht.",
 C="Falsch. Vertriebswege sind Vertriebs-, nicht Versandorganisation.",
 D="Richtig. Eine Versandstelle wird mindestens einem Werk zugeordnet und kann auch für mehrere Werke zuständig sein.",
 frage="Welche drei Kriterien bestimmen im Auftrag die Versandstelle?")

E[15] = dict(ref=[("S46000",158),("S46000",172)],
 A="Falsch. Der Vertriebsbereich eines Verkaufsbelegs ist fest und kann auch mit dieser App nicht geändert werden.",
 B="Falsch. Die App betrachtet Kundenaufträge und ihre Erfüllungshindernisse, nicht die Fakturaüberwachung.",
 C="Falsch. Das Bearbeiten von Zahlungsbedingungen ist keine Aufgabe dieser Monitoring-App.",
 D="Richtig. Die App zeigt Aufträge, deren Erfüllung gefährdet ist, und hebt kritische Phasen hervor.",
 E="Richtig. Sie zeigt Hindernisse wie Liefer- oder Fakturasperren und unterstützt beim Beheben.",
 hinweis="In der Excel ist in Spalte H zusätzlich „Überwachung von Fakturen“ mit X markiert. Das Buch (S46000 S. 158) bestätigt die Wertung der übrigen Spalten: Die App dient zum Überwachen von Aufträgen in kritischen Phasen und zum Beheben von Hindernissen wie Sperren, nicht zur Fakturaüberwachung.",
 frage="Welche typischen Hindernisse können die Erfüllung eines Kundenauftrags blockieren?")

E[16] = dict(ref=[("S46000",18),("S46000",41)],
 A="Falsch. Der Vertriebsbereich gilt für den ganzen Beleg, nicht je Position.",
 B="Falsch. Er kann auch ermittelt werden, z. B. aus Vorschlagswerten oder dem Kundenstamm des Auftraggebers.",
 C="Richtig. Jeder Verkaufsbeleg gehört genau zu einem Vertriebsbereich, und diese Zuordnung lässt sich danach nicht mehr ändern.",
 D="Falsch. Eine nachträgliche Änderung ist nicht möglich.",
 frage="Welche Prüfungen führt das System auf Basis des Vertriebsbereichs beim Anlegen eines Auftrags durch?")

E[17] = dict(ref=[("S46000",95),("S4605",257)],
 A="Falsch. Gleich sind die beiden nur, wenn der Kundenstamm das so vorsieht; das System nimmt das nicht einfach an.",
 B="Falsch. Der Warenempfänger muss schon im Auftrag stehen, weil die Lieferung darauf aufbaut.",
 C="Richtig. Die Partnerfindung liest den Warenempfänger aus den Partnerrollen im Kundenstamm des Auftraggebers; gibt es mehrere, bietet das System eine Auswahl an.",
 D="Falsch. Der Auftrag lässt sich sichern, weil der Warenempfänger automatisch gefunden wird.",
 frage="Was passiert bei der Auftragserfassung, wenn im Kundenstamm mehrere Warenempfänger hinterlegt sind?")

E[18] = dict(ref=[("S46000",57)],
 A="Falsch. Der Warenausgang schließt den Versandprozess ab.",
 B="Richtig. Mit dem Anlegen der Auslieferung beginnt der Versandprozess.",
 C="Falsch. Kommissioniert wird auf Basis einer bereits angelegten Auslieferung.",
 D="Falsch. Der Kundenauftrag gehört zum Verkauf, nicht zur Lieferabwicklung.",
 frage="Welche Schritte folgen in der Versandabwicklung auf das Anlegen der Auslieferung?")

E[19] = dict(ref=[("S46000",20),("S46001",37)],
 A="Richtig. Die Ladezeit hängt von der Versandstelle (und Ladegruppe) ab.",
 B="Richtig. Die Richtzeit für Kommissionieren und Verpacken wird ebenfalls über die Versandstelle ermittelt.",
 C="Falsch. Die Transportdispositionsvorlaufzeit kommt von der Route.",
 D="Falsch. Die Transitzeit kommt ebenfalls von der Route.",
 hinweis="Die einzelnen Zeiten der Versandterminierung werden in den vorliegenden Büchern nur am Rand erwähnt; die Zuordnung ist allgemeines SAP-SD-Wissen.",
 frage="Welche vier Zeiten nutzt die Versand- und Transportterminierung und woher kommen sie jeweils?")

E[20] = dict(ref=[("S46000",110),("S46000",114)],
 A="Falsch. In Vertrieb: allg./Werk stehen werksbezogene Daten wie Ladegruppe und Verfügbarkeitsprüfung.",
 B="Richtig. Das Auslieferungswerk wird je Verkaufsorganisation und Vertriebsweg in Vertrieb: VerkOrg 1 gepflegt.",
 C="Falsch. Grunddaten 1 enthält organisationsunabhängige Daten wie Basismengeneinheit.",
 D="Falsch. Vertriebstext enthält nur Texte für Verkaufsbelege.",
 frage="Warum wird das Auslieferungswerk je Vertriebslinie und nicht je Werk gepflegt?")

E[21] = dict(ref=[("S46000",110),("S46000",116)],
 A="Falsch. Sparte und Basismengeneinheit stehen in Grunddaten 1.",
 B="Falsch. Verfügbarkeitsprüfung und Ladegruppe stehen in Vertrieb: allg./Werk.",
 C="Richtig. Materialpreisgruppe und Positionstypengruppe sind vertriebslinienbezogene Gruppierungen in VerkaufsorgDaten 2.",
 D="Falsch. Auslieferungswerk und Steuerklassifikation stehen in VerkaufsorgDaten 1.",
 frage="Wofür wird die Positionstypengruppe im Verkaufsbeleg benötigt?")

E[22] = dict(ref=[("S46001",37),("S46001",42)],
 A="Richtig. Geprüft wird zum Materialbereitstellungsdatum, weil die Ware dann für Kommissionieren und Verpacken bereitstehen muss.",
 B="Falsch. Normalerweise wird zuerst terminiert und dann zum ermittelten Datum geprüft.",
 C="Falsch. Aus dem Wunschlieferdatum wird mit der Transitzeit das Warenausgangsdatum berechnet, nicht das Ladedatum.",
 D="Falsch. Lieferungen werden zum Lieferanlagedatum (in der Regel das frühere von Materialbereitstellungs- und Transportdispositionsdatum) fällig, nicht zwingend am Materialbereitstellungsdatum.",
 frage="Wie rechnet die Rückwärtsterminierung vom Wunschlieferdatum bis zum Materialbereitstellungsdatum?")

E[23] = dict(ref=[("S46000",62),("S46000",69),("S46000",70)],
 A="Falsch. Der Warenausgang wird in der Auslieferung gebucht, vor der Fakturierung.",
 B="Richtig. Beim Sichern der Faktura wird normalerweise automatisch ein Buchhaltungsbeleg erzeugt.",
 C="Falsch. Je nach Customizing können Konditionen in der Faktura geändert werden, solange sie noch nicht an die Buchhaltung übergeben ist.",
 D="Richtig. Eine Faktura besteht aus Kopf und Positionen.",
 E="Richtig. Mehrere Lieferungen lassen sich in einer Faktura zusammenfassen, wenn die splitrelevanten Felder übereinstimmen.",
 frage="Welche Folgebelege können beim Sichern einer Faktura im Rechnungswesen entstehen?")

E[24] = dict(ref=[("S46000",25),("S4605",13)],
 A="Richtig. Im Fiori Launchpad lassen sich benutzerspezifische Standardwerte, z. B. die Verkaufsbelegart, hinterlegen.",
 B="Richtig. Die Auftragsart kann beim Anlegen manuell eingegeben bzw. ausgewählt werden.",
 C="Falsch. Es gibt keinen Standardwert der Auftragsart je Verkaufsorganisation; welche Belegarten erlaubt sind, regelt das Customizing.",
 D="Falsch. Der Kundenstamm enthält keine Verkaufsbelegart.",
 frage="Welche Vorschlagswerte haben Sie in den Übungen im Fiori Launchpad gepflegt, und welchen Nutzen hat das?")

E[25] = dict(ref=[("S46001",34),("S46001",36),("S46001",52)],
 A="Richtig. Die Verfügbarkeitsübersicht mit Ergebnis und Prüfumfang lässt sich aus dem Auftrag heraus jederzeit erneut aufrufen.",
 B="Falsch. Die Prüfung läuft automatisch bei der Positionserfassung; ist der Wunschtermin nicht haltbar, zeigt das System es direkt an.",
 C="Richtig. Sie läuft automatisch beim Anlegen der Position und kann manuell wiederholt werden.",
 D="Richtig. Das Werk kann in der Position manuell geändert werden; danach wird für dieses Werk geprüft.",
 E="Richtig. Ohne erweiterte ATP (aATP, z. B. mit alternativer Bestätigungsquelle) prüft das System nur das Werk der Position.",
 frage="Woran erkennen Sie in der Auftragsposition, dass der Wunschtermin nicht bestätigt werden konnte?")

E[26] = dict(ref=[("S46000",109),("S46000",69)],
 A="Falsch. NORM ist eine allgemeine Materialart; für Dienstleistungen ist DIEN vorgesehen.",
 B="Falsch. Dienstleistungen werden nicht geliefert, deshalb gibt es auch keine Auslieferung.",
 C="Richtig. Auch ein Dienstleistungsmaterial braucht Vertriebssichten im Materialstamm, sonst kann es nicht in Verkaufsbelegen verwendet werden.",
 D="Richtig. Ohne Lieferung wird auftragsbezogen fakturiert, also mit Bezug auf den Kundenauftrag.",
 frage="Welcher Unterschied besteht im Belegfluss zwischen dem Verkauf eines Lagermaterials und einer Dienstleistung?")

E[27] = dict(ref=[("S46001",37),("S46001",42)],
 A="Falsch. Das Erfassungsdatum ist nur der Startpunkt; geprüft wird zu dem Termin, an dem das Material gebraucht wird.",
 B="Richtig. Das Materialbereitstellungsdatum ist der Bedarfstermin der Verfügbarkeitsprüfung.",
 C="Falsch. Zum Ladedatum muss das Material bereits kommissioniert und verpackt sein.",
 D="Falsch. Das Lieferanlagedatum ist nicht der Prüftermin der Verfügbarkeitsprüfung.",
 frage="Warum ist das Materialbereitstellungsdatum der sinnvollste Prüftermin?")

E[28] = dict(ref=[("S46000",95),("S4605",251)],
 A="Falsch. Ein Ansprechpartner ist hilfreich, aber keine Pflichtrolle.",
 B="Falsch. Der Vertriebsbeauftragte ist eine optionale Partnerrolle.",
 C="Richtig. Der Regulierer begleicht die Rechnung und ist Pflichtpartner.",
 D="Richtig. Der Rechnungsempfänger erhält die Faktura und ist Pflichtpartner.",
 E="Richtig. Der Warenempfänger erhält die Ware und ist Pflichtpartner.",
 frage="Nennen Sie die vier Pflicht-Partnerrollen im Verkauf und die Aufgabe jeder Rolle.")

E[29] = dict(ref=[("S46000",62),("S46000",63)],
 A="Falsch. Die Liefermenge wird bei der Kommissionierung an die kommissionierte Menge angepasst, nicht erst durch den Warenausgang.",
 B="Richtig. Nach dem Warenausgang ist die Lieferung fakturarelevant und erscheint im Fakturavorrat.",
 C="Richtig. Der Bestand im Werk wird um die gelieferte Menge reduziert.",
 D="Falsch. Der Warenausgang erzeugt einen Buchhaltungsbeleg (Bestandsabgang gegen Bestandsveränderung bzw. Umsatzkosten).",
 frage="Welche Belege und Aktualisierungen entstehen durch die Warenausgangsbuchung?")

E[30] = dict(ref=[("S46000",98),("S4605",55),("S4605",88)],
 A="Richtig. Die Versandbedingung kann laut Customizing der Verkaufsbelegart aus dem Kundenstamm vorgeschlagen werden, und zwar je nach Einstellung vom Auftraggeber oder vom Warenempfänger.",
 B="Falsch. Zahlungsbedingungen kommen aus den Vertriebsbereichsdaten des Auftraggebers.",
 C="Falsch. Das Auslieferungswerk kommt aus Kunden-Material-Info, Warenempfängerstamm oder Materialstamm, nicht über eine Einstellung der Belegart.",
 D="Falsch. Incoterms kommen aus dem Auftraggeber-Stamm.",
 frage="Wofür nutzt das System die Versandbedingung im weiteren Prozess?")

E[31] = dict(ref=[("S4605",166),("S46000",80)],
 A="Falsch. Fälligkeiten zeigt der Belegfluss nicht; er zeigt nur, welche Belege bereits existieren.",
 B="Richtig. Zu jedem Beleg im Fluss wird der Status angezeigt, z. B. erledigt oder offen.",
 C="Richtig. Ausgehend vom gewählten Beleg sieht man Vorgänger und Folgebelege im Überblick.",
 D="Falsch. Änderungen sieht man über die Änderungsbelege des jeweiligen Belegs, nicht im Belegfluss.",
 frage="Wie unterscheiden sich Belegfluss und Prozessablauf in der Darstellung?")

E[32] = dict(ref=[("S46000",25),("S4605",13)],
 A="Richtig. Standardwerte werden im Benutzerprofil gespeichert und gelten nur für diesen Benutzer.",
 B="Richtig. Häufig gleiche Eingaben werden vorgeschlagen; das spart Zeit und vermeidet Tippfehler.",
 C="Falsch. Sie bleiben dauerhaft gespeichert, auch über Abmeldungen hinweg.",
 D="Falsch. Sie können jederzeit in den Einstellungen geändert werden.",
 frage="Welche Standardwerte wären für Ihre tägliche Arbeit im Vertrieb sinnvoll?")

E[33] = dict(ref=[("S46000",47),("S46000",18)],
 A="Richtig. Der Vertriebsbereich gehört zu den Kopfdaten und gilt für den ganzen Beleg.",
 B="Falsch. Der Vertriebsbereich kann nach dem Anlegen nicht mehr geändert werden.",
 C="Falsch. Der Auftraggeber ist Kopfpartner und gilt für alle Positionen.",
 D="Richtig. Einteilungen enthalten die bestätigten Mengen und Termine.",
 frage="Welche Daten stehen typischerweise im Kopf, welche in der Position und welche in der Einteilung?")

E[34] = dict(ref=[("S46001",36)],
 A="Falsch. Für das Auslieferungswerk zählt der Warenempfänger, nicht der Auftraggeber.",
 B="Richtig. Der Materialstamm (VerkOrg 1) ist die dritte und letzte Quelle.",
 C="Falsch. Ein Positionsvorschlag schlägt Materialien vor, aber keine Werke.",
 D="Richtig. Die Kunden-Material-Info hat die höchste Priorität.",
 E="Richtig. Der Kundenstamm des Warenempfängers kommt an zweiter Stelle.",
 hinweis="Der Fragetext in der Excel spricht von 2 richtigen Antworten, markiert sind aber 3. Das Buch (S46001 S. 36) bestätigt die drei Markierungen: Kunden-Material-Info, Kundenstamm des Warenempfängers und Materialstamm, in dieser Reihenfolge.",
 frage="In welcher Reihenfolge prüft das System die drei Quellen für das Auslieferungswerk?")

E[35] = dict(ref=[("S46000",17),("S4605",35)],
 A="Richtig. Ohne spartenübergreifende Erfassung im Customizing dürfen nur Materialien der Sparte aus dem Vertriebsbereich bestellt werden.",
 B="Falsch. Verkaufsbüro und Verkäufergruppe sind optionale Organisationseinheiten.",
 C="Falsch. Gerade beim spartenübergreifenden Szenario dürfen die Positionssparten vom Kopf abweichen.",
 D="Falsch. Der Vertriebsbereich kann auch aus Vorschlagswerten oder dem Kundenstamm abgeleitet werden; Pflicht auf dem Einstiegsbild ist er nicht.",
 frage="Welche Folgen hat es für Statistik und Preisfindung, wenn Positionen spartenübergreifend erfasst werden?")

E[36] = dict(ref=[("S4605",226),("S4605",229)],
 A="Falsch. Unvollständigkeitsschemata gibt es auch für andere Verkaufsbelege, Lieferungen und Partner.",
 B="Falsch. Das Protokoll kann jederzeit während der Bearbeitung aufgerufen werden.",
 C="Richtig. Fehlt eine Angabe im Stamm, muss sie in jedem neuen Beleg nachgetragen werden, bis der Stamm korrigiert ist.",
 D="Richtig. Welche Felder geprüft werden, legt das Unvollständigkeitsschema im Customizing fest.",
 frage="Welche Folgen kann ein unvollständiger Auftrag für Lieferung und Fakturierung haben?")

E[37] = dict(ref=[("S46000",93),("S4605",67)],
 A="Falsch. Incoterms sind Vertriebsdaten und hängen nicht am Buchungskreis.",
 B="Falsch. Je Auslieferungswerk können keine Incoterms im Kundenstamm hinterlegt werden.",
 C="Richtig. Zahlungsbedingungen werden in den Vertriebsbereichsdaten gepflegt, also je Verkaufsorganisation getrennt.",
 D="Richtig. Auch die Incoterms stehen in den Vertriebsbereichsdaten und können je Verkaufsorganisation abweichen.",
 frage="Welche weiteren Daten im Kundenstamm können je Vertriebsbereich unterschiedlich gepflegt werden?")

E[38] = dict(ref=[("S46000",98),("S46000",93)],
 A="Richtig. Partnerrollen werden je Vertriebsbereich gepflegt.",
 B="Richtig. Versanddaten wie Versandbedingung und Auslieferungswerk gehören zu den Vertriebsbereichsdaten.",
 C="Richtig. Fakturadaten wie Incoterms und Zahlungsbedingungen gehören zu den Vertriebsbereichsdaten.",
 D="Falsch. Abladestellen sind allgemeine Daten des Kunden.",
 E="Falsch. Exportdaten (Außenhandel) gehören ebenfalls zu den allgemeinen Daten.",
 frage="Welche Daten des Kunden gehören in die Buchungskreisdaten?")

E[39] = dict(ref=[("S4605",198),("S4605",204),("S4605",214)],
 A="Falsch. Die Nachlieferung wird mit Bezug auf die Retoure angelegt, damit Menge und Grund nachvollziehbar zur Reklamation passen. Außerdem ist Ersatz nicht Pflicht.",
 B="Falsch. Laut Lösungsschlüssel erfolgt die Erstattung über die Gutschrift (Fakturabeleg) mit Bezug auf den Retourenauftrag; eine zusätzliche Gutschriftsanforderung ist hier nicht der vorgesehene Weg.",
 C="Richtig. Die Gutschrift wird mit Bezug auf die Retoure erstellt und erstattet den Kaufpreis.",
 D="Richtig. Wünscht der Kunde Ersatz, wird eine kostenlose Nachlieferung mit Bezug auf die Retoure angelegt.",
 frage="Welche Folgebelege entstehen im Retourenprozess vom Retourenauftrag bis zur Erstattung?")

E[40] = dict(ref=[("S46000",57),("S46001",66)],
 A="Falsch. Zusammengeführt werden Positionen mit gleicher Versandstelle, gleichem Warenempfänger und gleichem Termin; das Werk ist kein Muss-Kriterium.",
 B="Richtig. Lieferungen können über Sammelverarbeitung bzw. Hintergrundjobs angelegt werden.",
 C="Richtig. Bei Teillieferungen oder verschiedenen Versandstellen entstehen mehrere Lieferungen zu einem Auftrag.",
 D="Falsch. Positionen können auf mehrere Lieferungen aufgeteilt werden.",
 hinweis="Das Buch beschreibt nur Grundzüge der Lieferanlage; die Split- und Zusammenführungskriterien sind allgemeines SAP-Wissen.",
 frage="Welche Kriterien müssen übereinstimmen, damit Auftragspositionen in einer Lieferung landen?")

E[41] = dict(ref=[("S46001",35),("S46001",40),("S46001",53)],
 A="Falsch. Der Prüfumfang betrachtet das Werk der Position; alternative Werke prüft nur die erweiterte ATP mit alternativen Quellen.",
 B="Richtig. Reservierungen aus der Materialwirtschaft können als Abgänge im Prüfumfang berücksichtigt werden.",
 C="Falsch. Die Lieferpriorität spielt bei der Rückstandsbearbeitung eine Rolle, nicht im Prüfumfang.",
 D="Richtig. Geplante Zugänge aus Bestellungen können im Prüfumfang als Zugänge zählen.",
 frage="Welche Zugänge und Abgänge würden Sie für einen Handelsartikel in den Prüfumfang aufnehmen?")

E[42] = dict(ref=[("S46000",139),("S46000",140)],
 A="Falsch. Angebotsmengen können auch teilweise übernommen werden; die Position bleibt dann teilweise referenziert.",
 B="Richtig. Im Standard ist eine Anfrageposition schon nach dem ersten Bezug erledigt.",
 C="Richtig. Mit einem Absagegrund werden offene Angebotspositionen erledigt.",
 D="Falsch. Ein Angebot kann auch ohne vorherige Anfrage angelegt werden.",
 frage="Warum ist ein Absagegrund für die Vertriebsanalyse wertvoll?")

E[43] = dict(ref=[("S46000",19),("S46000",57)],
 A="Falsch. Unterschiedliche Incoterms führen zu getrennten Lieferungen.",
 B="Falsch. Eine Lieferung wird von genau einer Versandstelle bearbeitet.",
 C="Falsch. Die Versandstelle wird bereits im Auftrag je Position ermittelt und in die Lieferung übernommen, nicht in der Lieferung selbst gefunden.",
 D="Richtig. Die Route ist ein Kopfmerkmal; eine Lieferung hat genau eine Route.",
 hinweis="Die Routenfindung wird in den Büchern nur in Übungen gestreift.",
 frage="Woraus ermittelt das System die Route im Kundenauftrag?")

E[44] = dict(ref=[("S46000",119),("S46000",121),("S4605",55)],
 A="Richtig. Frachtkosten werden über Frachtkonditionen ermittelt.",
 B="Richtig. Preise kommen aus Preiskonditionssätzen.",
 C="Richtig. Rabatte und Zuschläge sind Konditionsarten mit eigenen Sätzen.",
 D="Falsch. Die Versandbedingung kommt aus Kundenstamm bzw. Verkaufsbelegart.",
 E="Falsch. Das Volumen kommt aus dem Materialstamm.",
 frage="Welche Rolle spielen Zugriffsfolgen bei der Suche nach Konditionssätzen?")

E[45] = dict(ref=[("S46000",38),("S4605",6)],
 A="Richtig. Die Gutschrift (Fakturabeleg) wird am Ende angelegt und erstattet den Betrag.",
 B="Falsch. Der Kunde behält die Ware, deshalb gibt es keine Rücksendung.",
 C="Richtig. Die Gutschriftsanforderung ist der Verkaufsbeleg, auf dessen Basis die Gutschrift erzeugt wird.",
 D="Falsch. Es kommt keine Ware zurück, also gibt es keinen Wareneingang.",
 frage="Warum ist die Gutschriftsanforderung oft zunächst mit einer Fakturasperre versehen?")

E[46] = dict(ref=[("S46000",58),("S46000",47)],
 A="Richtig. Teillieferungen oder unterschiedliche Versandstellen führen zu mehreren Lieferungen je Auftrag.",
 B="Falsch. Positionen mehrerer Aufträge können zusammengeführt werden, wenn die Kopfkriterien gleich sind.",
 C="Falsch. Lieferbelege haben nur Kopf und Position, keine Einteilungen.",
 D="Falsch. Aus Einteilungen werden Lieferpositionen; eine Auftragsposition kann mehrere Lieferpositionen ergeben.",
 frage="Welche Daten wandern aus der Einteilung in die Lieferposition?")

E[47] = dict(ref=[("S46000",109),("S46000",116),("S4605",450)],
 A="Richtig. Kopiert werden nur die Sichten, die beim Anlegen ausgewählt sind.",
 B="Falsch. Alle ausgewählten Sichten können aus dem Vorlagematerial kopiert werden.",
 C="Richtig. Organisationsabhängige Daten werden nur übernommen, wenn die passenden Organisationsebenen der Vorlage angegeben sind.",
 D="Falsch. Externe Nummernvergabe verhindert das Kopieren nicht.",
 frage="Welche Organisationsebenen brauchen Sie für die Vertriebssichten eines Materials?")

E[48] = dict(ref=[("S46000",16),("S46000",19),("S4605",31)],
 A="Richtig. Ein Buchungskreis kann mehrere Verkaufsorganisationen haben.",
 B="Richtig. Jede Verkaufsorganisation gehört zu genau einem Buchungskreis.",
 C="Falsch. Eine Verkaufsorganisation kann mehrere Vertriebswege haben.",
 D="Falsch. Eine Verkaufsorganisation kann in mehreren Vertriebsbereichen vorkommen.",
 E="Richtig. Einer Vertriebslinie können mehrere Auslieferungswerke zugeordnet sein.",
 frage="Zeichnen Sie die Organisationsstruktur von Buchungskreis bis Versandstelle mit ihren Zuordnungen.")

E[49] = dict(ref=[("S46000",19),("S46001",40)],
 A="Richtig. Die Bestandsführung führt Mengen je Werk und Lagerort.",
 B="Falsch. „Lagerebene“ ist keine Ebene der Bestandsführung.",
 C="Falsch. Lagertypen gehören zur Lagerverwaltung (WM/EWM), nicht zur Bestandsführung.",
 D="Falsch. Lagerplätze gehören ebenfalls zur Lagerverwaltung.",
 frage="Was ist der Unterschied zwischen Bestandsführung und Lagerverwaltung?")

E[50] = dict(ref=[("S46000",37),("S4605",170)],
 A="Falsch. Häufig gehen Presales-Belege wie Anfrage und Angebot voraus.",
 B="Richtig. Jeder Schritt erzeugt einen Beleg; zusammen bilden sie den Belegfluss.",
 C="Falsch. Der Prozess umfasst Verkauf, Versand und Fakturierung; die Rechnungsprüfung gehört zum Einkauf.",
 D="Falsch. Nach der Lieferung folgen Fakturierung und Zahlungseingang.",
 frage="Welche Belege entstehen typischerweise vom Angebot bis zum Zahlungseingang?")

E[51] = dict(ref=[("S46000",139),("S46000",148)],
 A="Falsch. Eine neu angelegte Anfrage ist offen.",
 B="Falsch. Ein Angebot ohne Bezug ändert den Status der Anfrage nicht.",
 C="Richtig. Im Standard erledigt der erste Bezug die Anfrageposition.",
 D="Falsch. Das Ablaufen des Gültigkeitsdatums setzt den Status nicht auf erledigt.",
 frage="Wie unterscheidet sich die Erledigungsregel von Anfrage und Angebot im Standard?")

E[52] = dict(ref=[("S46000",37),("S46000",79)],
 A="Richtig. Das ist der Standardablauf vom Presales bis zur Zahlung.",
 B="Falsch. Die Reihenfolge ist durcheinander; der Auftrag steht vor der Lieferung.",
 C="Falsch. Fakturiert wird erst nach dem Versand.",
 D="Falsch. Die Zahlung kommt nach der Fakturierung, nicht vor der Lieferung.",
 frage="Wo wird der Prozess an andere Bereiche wie Materialwirtschaft und Finanzwesen übergeben?")

E[53] = dict(ref=[("S46001",36),("S4605",55)],
 A="Richtig. Die Kunden-Material-Info hat Vorrang vor Kunden- und Materialstamm, z. B. beim Auslieferungswerk.",
 B="Richtig. Über die Kundenmaterialnummer kann das eigene Material im Auftrag gefunden werden.",
 C="Falsch. Der Infosatz ist kein zweiter vollständiger Materialstamm, sondern enthält nur abweichende Daten für diese Kombination.",
 D="Falsch. Er ist auch keine zweite Kopie der Kundendaten.",
 frage="Welche Daten würden Sie in einer Kunden-Material-Info pflegen?")

E[54] = dict(ref=[("S46000",80),("S4605",166)],
 A="Falsch. Folgebelege werden in den jeweiligen Apps angelegt, nicht im Belegfluss.",
 B="Richtig. Über den Status der Belege lässt sich der Prozess verfolgen.",
 C="Falsch. Belege lassen sich zwar aus dem Belegfluss öffnen, das ist aber nicht sein Zweck.",
 D="Richtig. Er zeigt die Historie aus Vorgänger- und Folgebelegen.",
 frage="Woher kennt das System die Verknüpfungen zwischen den Belegen?")

E[55] = dict(ref=[("S46000",19),("S4605",37)],
 A="Falsch. Einem Werk können mehrere Versandstellen zugeordnet sein.",
 B="Falsch. Ein Werk gehört genau zu einem Buchungskreis.",
 C="Richtig. Ein Werk kann Auslieferungswerk für mehrere Vertriebslinien sein.",
 D="Falsch. Werke werden Buchungskreis, Vertriebslinien und Versandstellen zugeordnet.",
 frage="Warum muss ein Werk einer Vertriebslinie zugeordnet sein, um als Auslieferungswerk zu gelten?")

E[56] = dict(ref=[("S46000",5),("S46000",6),("S46000",8)],
 A="Richtig. In den Einstellungen lassen sich Standardwerte für Felder wie Verkaufsorganisation pflegen.",
 B="Falsch. Gruppen bzw. Bereiche können personalisiert und umbenannt werden.",
 C="Richtig. Jede App erscheint als Kachel; Kacheln lassen sich gruppieren, verschieben und entfernen.",
 D="Richtig. Kataloge enthalten alle Kacheln, die die Rolle des Benutzers zulässt.",
 E="Falsch. Für Überwachung und Analyse sind analytische Apps vorgesehen, nicht transaktionale.",
 frage="Wie hängen Benutzerrolle, Katalog und Kacheln zusammen?")

E[57] = dict(ref=[("S46000",41),("S46000",139),("S4605",168)],
 A="Richtig. Beim Anlegen mit Bezug lassen sich Positionen auswählen und Mengen anpassen.",
 B="Richtig. Fehlt der Vertriebsbereich, kann er aus den Vertriebsbereichsdaten des Auftraggebers abgeleitet werden.",
 C="Richtig. Angebot mit Bezug auf Angebot geht, wenn die Kopiersteuerung diese Kombination erlaubt.",
 D="Falsch. Kundenindividuelle Preise werden über Konditionssätze automatisch gefunden.",
 E="Falsch. Als Vorlage dienen je nach Kopiersteuerung auch andere Belegarten, z. B. Anfragen oder Kontrakte.",
 frage="Welche Daten kopiert das System beim Anlegen mit Bezug, und wo wird das gesteuert?")

E[58] = dict(ref=[("S46000",95),("S4605",59),("S4605",257)],
 A="Falsch. Auch bei kostenlosen Aufträgen werden die Pflichtpartner ermittelt.",
 B="Richtig. Die übrigen Pflichtpartner werden aus dem Stamm des Auftraggebers gelesen.",
 C="Falsch. Der Auftraggeber steht nur im Kopf und gilt für den ganzen Beleg.",
 D="Richtig. Bei mehreren möglichen Warenempfängern fragt das System nach.",
 frage="Welche Partnerrollen dürfen in Auftragspositionen vom Kopf abweichen?")

E[59] = dict(ref=[("S4605",56),("S4605",58)],
 A="Falsch. Acht wäre eine Pflege je Buchungskreis und Verkaufsorganisation, betrifft aber nur bereichsabhängige Daten.",
 B="Richtig. Allgemeine Daten (Name, Adresse, Bankverbindung) gelten mandantenweit und werden nur einmal gepflegt.",
 C="Falsch. Zweimal betrifft nur die Buchungskreisdaten.",
 D="Falsch. Viermal betrifft nur die Vertriebsbereichsdaten, und auch die nur, wenn alle Verkaufsorganisationen den Kunden beliefern.",
 frage="Wie oft müssten in diesem Szenario Buchungskreisdaten und Vertriebsbereichsdaten gepflegt werden?")

E[60] = dict(ref=[("S46000",5)],
 A="Richtig. UX steht für User Experience.",
 B="Falsch. GUI ist die grafische Oberfläche, z. B. SAP GUI.",
 C="Falsch. UI steht nur für User Interface, nicht für das ganze Nutzungserlebnis.",
 D="Falsch. SUE ist keine gebräuchliche Abkürzung.",
 frage="Worin unterscheiden sich UI und UX?")

E[61] = dict(ref=[("S46000",5)],
 A="Richtig. SAP Fiori stellt den Benutzer und seine Rolle in den Mittelpunkt.",
 B="Falsch. Die UX richtet sich an Anwender im Unternehmen, nicht an Kunden.",
 C="Falsch. Lieferanten sind nicht die Zielgruppe der Oberfläche.",
 D="Falsch. Geschäftspartner sind Stammdaten, keine Zielgruppe der UX.",
 frage="Welche Vorteile bringt eine rollenbasierte Oberfläche im Alltag?")

E[62] = dict(ref=[("S46000",5)],
 A="Richtig. Gelegenheitsnutzer brauchen einfache, selbsterklärende Apps.",
 B="Richtig. Experten (Key-User) arbeiten intensiv mit dem System.",
 C="Richtig. Entwickler gelten in dieser Einteilung ebenfalls als Benutzertyp.",
 D="Falsch. Administrator ist laut Lösungsschlüssel kein eigener Benutzertyp dieser Einteilung.",
 E="Falsch. Programmierer ist kein eigener Typ; gemeint ist der Entwickler.",
 hinweis="Das Buch nennt Gelegenheitsnutzer und Business-/Key-User; die vollständige Dreiteilung stammt aus dem Lösungsschlüssel.",
 frage="Welche Anforderungen hat ein Gelegenheitsnutzer an eine App im Vergleich zu einem Experten?")

E[63] = dict(ref=[("S46000",5)],
 A="Richtig. Rollenbasiert ist ein Gestaltungsprinzip von SAP Fiori.",
 B="Richtig. Einfach ist ein Gestaltungsprinzip.",
 C="Richtig. Einheitlich (kohärent) ist ein Gestaltungsprinzip.",
 D="Falsch. „Mehrheitlich“ ist kein Prinzip.",
 E="Falsch. Mandanten sind eine technische Systemebene, kein UX-Prinzip.",
 hinweis="Zu den Fiori-Prinzipien gehören außerdem adaptiv und ansprechend (allgemeines SAP-Wissen).",
 frage="Nennen Sie alle fünf Gestaltungsprinzipien von SAP Fiori.")

E[64] = dict(ref=[("S46000",5),("S46000",32)],
 A="Richtig. Transaktionale Apps dienen zum Anlegen, Ändern und Anzeigen.",
 B="Richtig. Infoblätter zeigen Kontextinformationen zu Objekten.",
 C="Richtig. Analytische Apps visualisieren Kennzahlen und Trends.",
 D="Falsch. Benutzerfreundlich ist eine Eigenschaft, keine App-Art.",
 frage="Welche App-Art würden Sie zur Überwachung offener Aufträge nutzen?")

E[65] = dict(ref=[("S46000",8)],
 A="Richtig. Personalisieren geht nur, wenn die Funktion in der Launchpad-Konfiguration erlaubt ist.",
 B="Falsch. Die Personalisierung kann zentral eingeschränkt werden.",
 frage="Welche Personalisierungen kann ein Benutzer an der Startseite vornehmen?")

E[66] = dict(ref=[("S46000",14),("S46000",19)],
 A="Richtig. Vertrieb nutzt eigene Einheiten (z. B. Verkaufsorganisation, Versandstelle) und gemeinsame wie Buchungskreis und Werk.",
 B="Falsch. Verkaufsorganisation, Vertriebsweg und Sparte sind vertriebseigene Einheiten.",
 C="Falsch. Buchungskreis und Werk kommen aus Finanzwesen und Logistik.",
 frage="Welche Organisationseinheiten teilt sich der Vertrieb mit Finanzwesen und Materialwirtschaft?")

E[67] = dict(ref=[("S46000",16),("S46000",19),("S4605",31)],
 A="Richtig. Einem Buchungskreis können mehrere Verkaufsorganisationen zugeordnet sein (aus Sicht des Buchungskreises formuliert).",
 B="Falsch. Eine Verkaufsorganisation kann über mehrere Vertriebswege verkaufen.",
 C="Richtig. Jede Verkaufsorganisation gehört zu genau einem Buchungskreis.",
 D="Richtig. Eine Vertriebslinie kann mehrere Auslieferungswerke haben.",
 frage="Wofür ist eine Verkaufsorganisation rechtlich und organisatorisch verantwortlich?")

E[68] = dict(ref=[("S46000",18),("S46000",20)],
 A="Falsch. Ein Lagerort ist eine logische Unterteilung des Bestands im Werk, nicht zwingend ein physischer Ort.",
 B="Richtig. Ohne Werk keine Bestände und keine Auslieferung.",
 C="Richtig. Die Versandstelle ist die oberste Einheit im Versand und bearbeitet Lieferungen.",
 D="Falsch. Eine Versandstelle kann mehreren Werken zugeordnet sein.",
 frage="Nach welchen Kriterien kann ein Unternehmen mehrere Versandstellen in einem Werk einrichten?")

E[69] = dict(ref=[("S46000",18),("S4605",30)],
 A="Richtig. Der Vertriebsweg ist Bestandteil des Vertriebsbereichs.",
 B="Richtig. Die Verkaufsorganisation ist Bestandteil des Vertriebsbereichs.",
 C="Richtig. Die Sparte ist Bestandteil des Vertriebsbereichs.",
 D="Falsch. Die Versandstelle gehört zur Versandorganisation.",
 E="Falsch. Das Auslieferungswerk ist der Vertriebslinie zugeordnet, aber nicht Teil des Vertriebsbereichs.",
 frage="Welche Stammdaten werden je Vertriebsbereich gepflegt?")

E[70] = dict(ref=[("S46000",16),("S46000",34)],
 A="Richtig. Über Vertriebswege lassen sich Zuständigkeiten abgrenzen.",
 B="Richtig. Preise können je Vertriebsweg unterschiedlich sein.",
 C="Richtig. Statistiken lassen sich nach Vertriebswegen auswerten.",
 D="Falsch. Der Vertriebsweg beschreibt den Weg zum Kunden, er „vertreibt“ nicht selbst.",
 E="Falsch. Konditionen verhandelt die Verkaufsorganisation, nicht der Vertriebsweg.",
 frage="Nennen Sie typische Vertriebswege in einem Industrieunternehmen.")

E[71] = dict(ref=[("S46000",138),("S46000",37)],
 A="Richtig. Mailing-Aktionen gehören zur Vorverkaufsphase.",
 B="Richtig. Anfragen sind Presales-Belege.",
 C="Richtig. Angebote sind Presales-Belege.",
 D="Falsch. Der Auftrag ist bereits die verbindliche Bestellung.",
 E="Falsch. Die Lieferung gehört zum Versand.",
 frage="Warum ist es sinnvoll, Presales-Belege im System zu erfassen, obwohl sie nicht verpflichtend sind?")

E[72] = dict(ref=[("S46000",40),("S46000",47)],
 A="Richtig. Kunde und Materialien gehören zum Kern des Auftrags.",
 B="Richtig. Liefertermine und -mengen stehen in den Einteilungen.",
 C="Richtig. Versanddaten wie Versandstelle und Route stehen im Auftrag.",
 D="Richtig. Fakturadaten wie Zahlungsbedingungen und Preise stehen im Auftrag.",
 E="Falsch. Lieferantendaten gehören in Einkaufsbelege.",
 frage="Welche dieser Informationen stammen aus Stammdaten, welche aus der Erfassung?")

E[73] = dict(ref=[("S46000",57)],
 A="Richtig. Kommissionieren wird über die Lieferung gesteuert.",
 B="Richtig. Verpacken gehört zu den Lieferaktivitäten.",
 C="Richtig. Die Lieferung ist Grundlage für die Transportplanung.",
 D="Richtig. Der Warenausgang wird aus der Lieferung gebucht.",
 E="Falsch. Wareneingänge gehören zur Beschaffung (bzw. zur Anlieferung).",
 F="Falsch. Beschaffung gehört zu Einkauf und Disposition.",
 frage="In welcher Reihenfolge laufen diese Schritte in der Praxis ab?")

E[74] = dict(ref=[("S46000",57),("S46000",62)],
 A="Richtig. Die Lieferanlage ist der erste Schritt des Versands.",
 B="Richtig. Kommissionieren gehört zur Versandabwicklung.",
 C="Richtig. Verpacken gehört zur Versandabwicklung.",
 D="Richtig. Der Warenausgang schließt den Versand ab.",
 E="Falsch. Der Wareneingang gehört zur Beschaffung.",
 F="Falsch. Die Fakturierung folgt nach dem Versand als eigener Prozessschritt.",
 frage="Welche Organisationseinheit ist für die Versandabwicklung verantwortlich?")

E[75] = dict(ref=[("S46000",69),("S46000",70)],
 A="Richtig. Rechnungen für Waren (lieferbezogen) und Dienstleistungen (auftragsbezogen).",
 B="Richtig. Gut- und Lastschriften sind ebenfalls Fakturabelege.",
 C="Richtig. Fakturen können storniert werden; dabei entsteht ein Stornobeleg.",
 D="Richtig. Beim Sichern wird automatisch an das Rechnungswesen übergeben.",
 E="Falsch. Aufträge entstehen im Verkauf, nicht in der Fakturierung.",
 frage="Welche Informationen werden bei der Fakturierung aus den Vorgängerbelegen übernommen?")

E[76] = dict(ref=[("S46000",79),("S46000",70)],
 A="Richtig. Auftrag, Lieferung, Faktura und daraus der Buchhaltungsbeleg.",
 B="Falsch. Die Faktura kommt nach der Lieferung.",
 C="Falsch. Der Auftrag steht am Anfang.",
 D="Falsch. Der Buchhaltungsbeleg der Faktura entsteht erst mit der Faktura.",
 frage="Welcher Buchhaltungsbeleg entsteht schon vor der Faktura im Prozess?")

E[77] = dict(ref=[("S46000",47),("S46000",58),("S46000",139)],
 A="Richtig. Ein Auftrag kann sich auf mehrere Angebote beziehen.",
 B="Falsch. Ein Angebot kann über Teilmengen in mehrere Aufträge übernommen werden.",
 C="Richtig. Gleiche Versandkriterien vorausgesetzt, können Aufträge in einer Lieferung landen.",
 D="Richtig. Z. B. bei Teillieferungen entstehen mehrere Lieferungen.",
 E="Falsch. Die Lieferung hat keine Einteilungen.",
 frage="Wann ist es sinnvoll, mehrere Aufträge in einer Lieferung zusammenzufassen?")

E[78] = dict(ref=[("S46000",25),("S46000",27)],
 A="Richtig. Über Benutzersymbol, Einstellungen und Standardwerte (Vorschlagswerte) wird der Wert für alle Apps gepflegt.",
 B="Falsch. Unter Benutzerprofil stehen keine Feld-Standardwerte.",
 C="Falsch. „Häufig verwendet“ listet nur zuletzt genutzte Apps.",
 D="Falsch. Eingabehilfen gelten nur für das jeweilige Feld im Moment, nicht app-übergreifend.",
 frage="Wie unterscheidet sich ein Standardwert von einem im Feld gespeicherten Verlaufswert?")

E[79] = dict(ref=[("S46000",47)],
 A="Richtig. Der Kopf gilt für den ganzen Beleg.",
 B="Richtig. Positionen enthalten Material, Menge und Preis.",
 C="Richtig. Einteilungen enthalten Termine und bestätigte Mengen.",
 D="Falsch. Positionsdetails sind ein Bild, keine eigene Ebene.",
 E="Falsch. Eine Zubehörebene gibt es nicht.",
 frage="Welche Positionen brauchen keine Einteilung?")

E[80] = dict(ref=[("S46000",47)],
 A="Richtig. Die Belegnummer identifiziert den ganzen Beleg.",
 B="Richtig. Der Auftraggeber gilt für den ganzen Beleg.",
 C="Falsch. Materialnummern stehen in den Positionen.",
 D="Falsch. Liefereinteilungen gehören zur Einteilungsebene.",
 frage="Nennen Sie weitere typische Kopfdaten eines Kundenauftrags.")

E[81] = dict(ref=[("S46000",47),("S4605",7)],
 A="Richtig. Ein Kopf mit mindestens einer Position ist zulässig.",
 B="Richtig. Ein Kopf mit beliebig vielen Positionen ist der Normalfall.",
 C="Falsch. Es gibt immer nur einen Kopf je Beleg.",
 D="Falsch. Eine einzige Position reicht.",
 frage="Warum braucht ein Verkaufsbeleg mindestens eine Position?")

E[82] = dict(ref=[("S46000",41),("S46000",98)],
 A="Falsch. Ein Verkaufsbeleg ohne Vertriebsbereich ist nicht möglich.",
 B="Richtig. Das System leitet den Vertriebsbereich aus den Vertriebsbereichsdaten des Auftraggebers ab; bei mehreren Möglichkeiten fragt es nach.",
 C="Falsch. Pflicht ist der Vertriebsbereich im Beleg, aber nicht zwingend als Eingabe im Einstiegsbild.",
 D="Falsch. Ein Rückgriff auf den letzten Auftrag findet nicht statt.",
 frage="Was passiert, wenn der Auftraggeber in mehreren Vertriebsbereichen gepflegt ist?")

E[83] = dict(ref=[("S46000",58)],
 A="Richtig. Der Lieferkopf enthält z. B. Warenempfänger und Versandtermine.",
 B="Richtig. Lieferpositionen enthalten Material und Menge.",
 C="Falsch. Lieferbelege haben keine Einteilungen.",
 D="Falsch. Eine Zusatzdatenebene gibt es nicht.",
 frage="Warum braucht der Lieferbeleg keine Einteilungsebene?")

E[84] = dict(ref=[("S46000",58)],
 A="Richtig. Eine Lieferung gehört zu genau einer Versandstelle.",
 B="Richtig. Die Positionen müssen zum selben Termin fällig sein.",
 C="Richtig. Ware an verschiedene Adressen passt nicht in eine Lieferung.",
 D="Falsch. Das Auftragsdatum spielt keine Rolle.",
 E="Falsch. Lieferungen enthalten oft verschiedene Materialien.",
 hinweis="Die Zusammenführungskriterien werden im Buch nicht aufgezählt; es handelt sich um allgemeines SAP-Wissen.",
 frage="Wie würden Sie vorgehen, wenn zwei Aufträge zwar gleiche Kriterien haben, aber nicht in einer Lieferung landen?")

E[85] = dict(ref=[("S46000",58),("S46000",20)],
 A="Falsch. Zahlungsbedingungen sind ein Fakturasplitkriterium, nicht für die Lieferung.",
 B="Richtig. Der Warenempfänger muss gleich sein.",
 C="Falsch. Das Werk ist auf Positionsebene, Positionen aus verschiedenen Werken sind möglich.",
 D="Richtig. Eine Lieferung hat genau eine Versandstelle.",
 E="Richtig. Die Route ist ein Kopfmerkmal der Lieferung.",
 hinweis="Allgemeines SAP-Wissen; das Buch nennt nur Versandstelle und Lieferkopfdaten.",
 frage="Welche Splitkriterien gelten bei der Fakturierung im Vergleich zur Lieferung?")

E[86] = dict(ref=[("S46000",62),("S46000",63)],
 A="Richtig. Der Lieferbedarf in der Disposition wird reduziert.",
 B="Richtig. Die Bestandsmenge sinkt.",
 C="Falsch. Es entsteht immer ein Buchhaltungsbeleg für den Bestandswert.",
 D="Falsch. Der Status der Lieferung wird aktualisiert, ganz erledigt ist sie aber erst nach der Fakturierung.",
 frage="Warum ist der Warenausgang für die Disposition wichtig?")

E[87] = dict(ref=[("S46000",62)],
 A="Falsch. Die Lieferbedarfe werden durch den Warenausgang reduziert.",
 B="Richtig. Die Wertänderung wird auf den Bestandskonten gebucht.",
 C="Richtig. Die Bestandsmenge wird aktualisiert.",
 D="Falsch. Fakturiert wird hier die Lieferung, nicht der Kundenauftrag; der Fakturavorrat bezieht sich auf die Lieferung.",
 frage="Welche Konten werden beim Warenausgang typischerweise angesprochen?")

E[88] = dict(ref=[("S46000",40),("S46000",62)],
 A="Falsch. Der Bestand wird beim Warenausgang aktualisiert, nicht bei der Fakturierung.",
 B="Falsch. Aufträge werden als Verkaufsbelege erfasst; Auslieferungen sind Folgebelege.",
 C="Richtig. Teillieferungen führen zu mehreren Lieferungen je Position.",
 D="Falsch. Übertragen werden Lieferungen an die Lagerverwaltung, nicht Anforderungen aus dem Auftrag.",
 frage="An welche Prozesse übergibt der Kundenauftrag seine Bedarfe?")

E[89] = dict(ref=[("S46000",62)],
 A="Richtig. Der Bestandswert wird auf dem Bestandskonto vermindert.",
 B="Richtig. Gegenbuchung auf einem Konto der Finanzbuchhaltung (Bestandsveränderung bzw. Umsatzkosten).",
 C="Falsch. Bankkonten werden beim Zahlungseingang bebucht.",
 D="Falsch. Lieferantenkonten betreffen den Einkauf.",
 frage="Welche Buchung entsteht später bei der Fakturierung?")

E[90] = dict(ref=[("S46000",62),("S46000",63)],
 A="Richtig. Bestand und Lieferbedarf werden aktualisiert.",
 B="Richtig. Der bewertete Bestand wird um den Wert reduziert.",
 C="Richtig. Je nach Einstellung entstehen auch Belege für die Kostenrechnung.",
 D="Richtig. Die Lieferung wird in den Fakturavorrat aufgenommen.",
 E="Richtig. Der Status aller zugehörigen Belege wird aktualisiert.",
 F="Falsch. Anlieferungen gehören zum Wareneingang.",
 G="Falsch. Anfragen sind von der Lieferung unabhängig.",
 frage="Welche dieser Auswirkungen betreffen das Rechnungswesen, welche die Logistik?")

E[91] = dict(ref=[("S46001",36)],
 A="Falsch. Der Auftraggeber ist keine Quelle für das Werk; zählt der Warenempfänger.",
 B="Falsch. Positionsvorschläge liefern Materialien, aber kein Werk.",
 C="Falsch. Der Auftraggeber spielt für die Werksfindung keine Rolle.",
 D="Richtig. Neben dem Materialstamm sind Kunden-Material-Info und Warenempfängerstamm die Quellen.",
 frage="Warum wird das Werk aus dem Warenempfänger und nicht aus dem Auftraggeber gelesen?")

E[92] = dict(ref=[("S46000",69),("S46000",94)],
 A="Richtig. Lieferbezogen für Waren, auftragsbezogen z. B. für Dienstleistungen.",
 B="Richtig. Teilfakturierung einer Lieferung ist möglich.",
 C="Falsch. Mehrere Lieferungen können in einer Faktura zusammengefasst werden.",
 D="Richtig. Über Geschäftspartnerrollen wird der Partner mit Vertrieb, Buchhaltung oder Einkauf verbunden.",
 frage="Welche Geschäftspartnerrollen braucht ein Kunde, der beliefert wird und Rechnungen bezahlt?")

E[93] = dict(ref=[("S46000",69),("S46000",70)],
 A="Richtig. Der Regulierer muss gleich sein.",
 B="Richtig. Das Fakturadatum muss gleich sein.",
 C="Richtig. Das Empfangsland muss gleich sein (z. B. wegen Steuern).",
 D="Falsch. Lieferungen verschiedener Auftraggeber können bei gleichem Regulierer zusammengefasst werden.",
 E="Falsch. Unterschiedliche Warenempfänger verhindern eine Sammelrechnung nicht.",
 frage="Warum ist der Regulierer ein Splitkriterium, der Warenempfänger aber nicht?")

E[94] = dict(ref=[("S46000",94),("S46000",121)],
 A="Richtig. Die Rolle beschreibt, in welchem Zusammenhang ein Partner auftritt, z. B. als Kunde oder Lieferant.",
 B="Richtig. Allgemeine Daten gelten mandantenweit für alle Bereiche.",
 C="Falsch. Preise werden in der Regel automatisch über Konditionen ermittelt.",
 frage="Welche Vorteile hat es, wenn ein Geschäftspartner Kunde und Lieferant zugleich ist?")

E[95] = dict(ref=[("S46000",41),("S46000",91)],
 A="Falsch. Einkaufsinfosätze gehören zur Beschaffung.",
 B="Richtig. Materialdaten kommen aus dem Materialstamm.",
 C="Richtig. Preise, Rabatte und Zuschläge kommen aus Konditionssätzen.",
 D="Richtig. Bei Anlage mit Bezug werden Daten aus dem Vorgängerbeleg übernommen.",
 E="Falsch. Lieferantenstammdaten betreffen den Einkauf.",
 frage="Welche weitere Datenquelle neben Material- und Konditionsstamm liefert die Partner?")

E[96] = dict(ref=[("S46000",69)],
 A="Richtig. Fakturen haben einen Kopf.",
 B="Richtig. Fakturen haben Positionen.",
 C="Falsch. Einteilungen gibt es nur im Verkaufsbeleg.",
 D="Falsch. Eine Zusatzdatenebene gibt es nicht.",
 frage="Welche Daten stehen im Fakturakopf?")

E[97] = dict(ref=[("S46000",70)],
 A="Richtig. Der Status wird in allen verbundenen Belegen aktualisiert.",
 B="Richtig. Das Kreditlimit wird fortgeschrieben, wenn die Kreditprüfung aktiv ist.",
 C="Falsch. Bestand und Lieferbedarf werden beim Warenausgang aktualisiert.",
 frage="Welche Belege entstehen beim Sichern einer Faktura im Rechnungswesen?")

E[98] = dict(ref=[("S46000",70)],
 A="Richtig. Ein Buchhaltungsbeleg (Forderung gegen Erlös) wird erzeugt.",
 B="Richtig. Je nach Einrichtung entstehen Belege für die Ergebnisrechnung.",
 C="Richtig. Das Kreditkonto des Kunden wird aktualisiert.",
 D="Richtig. Die Status von Auftrag und Lieferung werden fortgeschrieben.",
 E="Falsch. Bestand und Bedarfe ändern sich beim Warenausgang.",
 F="Falsch. Der bewertete Bestand ändert sich ebenfalls beim Warenausgang.",
 frage="Wie unterscheiden sich die Buchungen von Warenausgang und Faktura?")

E[99] = dict(ref=[("S46000",91),("S4605",55)],
 A="Richtig. Partner- und Kundendaten.",
 B="Richtig. Materialdaten.",
 C="Richtig. Kunden-Material-Infos mit Vorrang vor den Stammdaten.",
 D="Richtig. Konditionen für Preise und Rabatte.",
 E="Richtig. Nachrichtenstammsätze steuern die Ausgabe.",
 F="Richtig. Steuerungstabellen aus dem Customizing (z. B. Belegart, Positionstyp).",
 G="Falsch. Anfragen sind Belege, keine Stammdaten.",
 frage="Welche dieser Quellen pflegt der Fachbereich, welche das Customizing?")

E[100] = dict(ref=[("S46000",93),("S4605",57),("S4605",58)],
 A="Richtig. Person ist ein Geschäftspartnertyp.",
 B="Richtig. Organisation ist ein Geschäftspartnertyp.",
 C="Richtig. Gruppe ist ein Geschäftspartnertyp.",
 D="Falsch. Ein Paar wird als Gruppe angelegt.",
 E="Falsch. Ein Unternehmen wird als Organisation angelegt.",
 frage="Welche Felder unterscheiden sich beim Anlegen einer Person und einer Organisation?")

E[101] = dict(ref=[("S46000",121),("S46000",120)],
 A="Falsch. Eine Registerkarte Fakturabeleg zeigt keine Preisfindung.",
 B="Richtig. Die Konditionen der Position zeigen die einzelnen Preiselemente.",
 C="Falsch. Ein Kostenanalyseblatt ist keine Vertriebsfunktion für Auftragspreise.",
 D="Falsch. Kopfkonditionen zeigen Summen; ein Drilldown auf Positionen ist dort nicht der Weg.",
 frage="Welche Konditionsarten erwarten Sie in einer typischen Preisfindung?")

E[102] = dict(ref=[("S46000",17),("S4605",88)],
 A="Richtig. Bei spartenbezogener Abwicklung lassen sich abweichende Sparten unterbinden.",
 B="Richtig. Die Kopfsparte kann in alle Positionen übernommen werden.",
 C="Falsch. Die Positionssparte kommt aus dem Materialstamm, nicht aus der Kunden-Material-Info.",
 D="Falsch. Eine überschreibbare Meldung wäre eine Warnung; eine Fehlermeldung lässt sich gerade nicht übergehen.",
 frage="Welche Einstellung würden Sie für ein Unternehmen mit mehreren Produktsparten wählen?")

E[103] = dict(ref=[("S46000",93),("S46000",94)],
 A="Richtig. Allgemeine Daten gelten mandantenweit.",
 B="Richtig. Vertriebsbereichsdaten für Verkaufsprozesse.",
 C="Richtig. Buchungskreisdaten für die Buchhaltung.",
 D="Falsch. Einkaufsorganisationsdaten gehören zum Lieferanten.",
 E="Falsch. Allgemeine Daten sind mandantenweit; eine eigene Kategorie „Mandantendaten“ gibt es nicht.",
 frage="Welche Daten des Kunden gehören in welche Kategorie?")

E[104] = dict(ref=[("S4605",265)],
 A="Richtig. Mit F4 (Wertehilfe) öffnen sich die Suchmöglichkeiten.",
 B="Falsch. F1 zeigt die Feldhilfe, keine Datensätze.",
 C="Falsch. Eine Funktion „Daten auswählen“ gibt es nicht in allen Apps.",
 D="Falsch. Das Lupensymbol öffnet die Wertehilfe mit Suchmöglichkeiten, nicht nur zuletzt genutzte Sätze.",
 hinweis="Bedienhinweise wie F4 sind in den Büchern nur in den Übungen erwähnt.",
 frage="Wie können Sie in der Wertehilfe nach einem Kunden suchen, dessen Nummer Sie nicht kennen?")

E[105] = dict(ref=[("S46000",18),("S46000",93)],
 A="Richtig. Vertriebsbereichsdaten gelten je Vertriebsbereich.",
 B="Falsch. Je Buchungskreis gelten die Buchungskreisdaten.",
 C="Falsch. Lagerorte haben mit Kundendaten nichts zu tun.",
 frage="Nennen Sie drei Felder, die je Vertriebsbereich gepflegt werden.")

E[106] = dict(ref=[("S46000",94),("S46000",98)],
 A="Richtig. Registerkarte Aufträge (z. B. Verkaufsbüro, Kundenschema).",
 B="Richtig. Registerkarte Versand (z. B. Versandbedingung, Auslieferungswerk).",
 C="Richtig. Registerkarte Fakturierung (z. B. Incoterms, Zahlungsbedingungen).",
 D="Richtig. Registerkarte Partnerrollen.",
 E="Falsch. Einkauf gehört zur Lieferantenrolle.",
 F="Falsch. Konditionen sind eigene Stammsätze, keine Registerkarte im Kundenstamm.",
 frage="Ordnen Sie Zahlungsbedingung, Versandbedingung und Kundenschema den Registerkarten zu.")

E[107] = dict(ref=[("S46000",94),("S46000",95),("S4605",59)],
 A="Richtig. Pflichtpartner.",
 B="Richtig. Pflichtpartner.",
 C="Richtig. Pflichtpartner.",
 D="Richtig. Pflichtpartner.",
 E="Falsch. Der Lieferant ist eine Einkaufsrolle.",
 F="Falsch. Der Spediteur ist optional.",
 frage="Welche dieser vier Rollen ist der Ankerpunkt für die Ermittlung der anderen?")

E[108] = dict(ref=[("S46000",109),("S46000",110)],
 A="Richtig. Grunddaten gelten mandantenweit.",
 B="Richtig. Vertriebssichten hängen von Verkaufsorganisation und Vertriebsweg ab.",
 C="Falsch. Die Materialart steuert, welche Sichten angeboten werden.",
 D="Falsch. Sichten können später ergänzt werden.",
 frage="Welche Sichten braucht ein Handelsartikel mindestens für den Verkauf?")

E[109] = dict(ref=[("S46001",36),("S4605",55)],
 A="Richtig. Die Kunden-Material-Info gilt für einen bestimmten Kunden in Kombination mit einem Material.",
 B="Richtig. Sie gilt für ein bestimmtes Material in Kombination mit einem Kunden.",
 C="Falsch. Konditionen sind eigene Stammsätze und nicht Teil der Kunden-Material-Info.",
 frage="Nennen Sie zwei Felder, die nur für eine bestimmte Kunde-Material-Kombination sinnvoll sind.")

E[110] = dict(ref=[("S46000",39),("S46001",49)],
 A="Falsch. EWM-Auslieferungsaufträge entstehen aus der Lieferung, nicht direkt aus dem Auftrag.",
 B="Richtig. Die Verfügbarkeitsprüfung läuft direkt bei der Auftragserfassung.",
 C="Falsch. Der Auftrag kann eine Bestellanforderung auslösen, aber nicht den gesamten Fremdbeschaffungsprozess bearbeiten und überwachen.",
 D="Falsch. Fertigungsaufträge entstehen über die Disposition, nicht direkt aus dem Auftrag.",
 E="Richtig. Bedarfe aus dem Auftrag werden an die Disposition übergeben.",
 frage="Wie hängen Verfügbarkeitsprüfung und Bedarfsübergabe zusammen?")

E[111] = dict(ref=[("S46000",119)],
 A="Richtig. Preise sind Konditionsstammdaten.",
 B="Richtig. Zu- und Abschläge sind Konditionsstammdaten.",
 C="Richtig. Fracht ist Konditionsstammdatum.",
 D="Richtig. Steuern sind Konditionsstammdaten.",
 E="Falsch. Das Volumen steht im Materialstamm.",
 F="Falsch. Sparten sind Organisationseinheiten.",
 frage="Von welchen Kriterien können Konditionssätze abhängen?")

E[112] = dict(ref=[("S4605",6),("S46000",79)],
 A="Falsch. Fakturen sind Fakturabelege mit eigener Fakturaart.",
 B="Richtig. Die Retoure ist eine Verkaufsbelegart.",
 C="Falsch. Die Gutschrift ist ein Fakturabeleg; Verkaufsbeleg wäre die Gutschriftsanforderung.",
 D="Richtig. Der Terminauftrag ist eine Verkaufsbelegart.",
 frage="Ordnen Sie Gutschriftsanforderung, Gutschrift, Retoure und Retourenanlieferung den Belegtypen zu.")

E[113] = dict(ref=[("S46000",120)],
 A="Richtig. Die Konditionsklasse unterscheidet z. B. Preis und Rabatt.",
 B="Richtig. Ob und welche Staffeln erlaubt sind, regelt die Konditionsart.",
 C="Richtig. Die Konditionsart legt die Ebene (Kopf, Position) fest.",
 D="Richtig. Ein vorgeschlagener Gültigkeitszeitraum gehört zu den Eigenschaften.",
 E="Falsch. Lieferungen sind Belege, keine Eigenschaft der Konditionsart.",
 frage="Welche Konditionsart würden Sie für einen kundenindividuellen Rabatt anlegen?")

E[114] = dict(ref=[("S46000",121),("S4605",372)],
 A="Richtig. Die Preisfindung nutzt die Konditionstechnik (Schema, Konditionsart, Zugriffsfolge, Konditionstabelle).",
 B="Falsch. „Stammdatentechnik“ ist kein SAP-Begriff.",
 C="Falsch. „Verkaufstechnik“ ist kein SAP-Begriff.",
 D="Falsch. „Preisfindungstechnik“ ist kein eigener Begriff.",
 frage="Welche weiteren Funktionen im Vertrieb nutzen die Konditionstechnik?")

E[115] = dict(ref=[("S46000",120)],
 A="Richtig. Konditionssätze haben einen Gültigkeitszeitraum.",
 B="Falsch. Für denselben Schlüssel überschneiden sich Gültigkeitszeiträume nicht; ein neuer Satz begrenzt den alten.",
 C="Richtig. Je Konditionsschlüssel gilt zu jedem Zeitpunkt nur ein Satz.",
 frage="Was passiert mit einem alten Preis, wenn Sie einen neuen mit überlappendem Zeitraum anlegen?")

E[116] = dict(ref=[("S4605",32),("S4605",55),("S4605",89)],
 A="Falsch. Ein repräsentativer Vertriebsweg dient gerade dazu, Stammdaten gemeinsam zu nutzen; wer sie unterscheiden will, verzichtet darauf.",
 B="Richtig. Stammdaten der Referenzsparte gelten für alle Sparten, die auf sie verweisen.",
 C="Richtig. Nachrichten werden z. B. per Druck, E-Mail oder EDI an den Kunden ausgegeben.",
 D="Richtig. Auch die Nachrichtenfindung nutzt die Konditionstechnik.",
 E="Richtig. Positionsvorschläge können bei der Auftragserfassung verwendet werden.",
 hinweis="Gemeinsame Stammdaten über Referenz-Vertriebswege und -Sparten werden im Buch nur kurz gestreift; das ist allgemeines SAP-Wissen.",
 frage="Wann lohnt sich ein gemeinsamer (repräsentativer) Vertriebsweg?")

E[117] = dict(ref=[("S4605",89)],
 A="Richtig. RSNAST00 verarbeitet anstehende Nachrichten im Hintergrund.",
 B="Falsch. NASTRA00 ist kein Standardprogramm.",
 C="Falsch. STRANA00 ist kein Standardprogramm.",
 hinweis="Das Programm wird in den Büchern nicht genannt (allgemeines SAP-Wissen aus der klassischen Nachrichtensteuerung).",
 frage="Wann ist der Versand per Hintergrundprogramm sinnvoller als beim Sichern?")

E[118] = dict(ref=[("S4605",226)],
 A="Richtig. Das Unvollständigkeitsprotokoll listet fehlende Pflichtangaben auf.",
 B="Falsch. Ein „Fehlerprotokoll“ ist nicht die richtige Bezeichnung.",
 C="Falsch. Der Unvollständigkeitsstatus zeigt nur, ob etwas fehlt, nicht welche Felder.",
 frage="Wie können Sie aus dem Protokoll direkt zum fehlenden Feld springen?")

E[119] = dict(ref=[("S46000",19)],
 A="Richtig. Das Werk bestimmt den Abgangsort und ist damit für die Steuerfindung relevant.",
 B="Richtig. Geprüft wird im Werk der Position.",
 C="Richtig. Das Werk ist ein Kriterium der Versandstellenfindung.",
 D="Falsch. Für die Fakturabuchung ist das Werk nicht maßgeblich.",
 frage="Warum ist das Abgangsland für die Steuerfindung wichtig?")

E[120] = dict(ref=[("S46001",36),("S46000",47)],
 A="Richtig. Das Werk wird je Position ermittelt.",
 B="Falsch. Im Kopf gibt es kein Werk.",
 C="Falsch. Die Einteilung übernimmt das Werk der Position.",
 D="Falsch. „Werksebene“ ist keine Belegebene.",
 frage="Welche Vorteile hat es, das Werk je Position festzulegen?")

E[121] = dict(ref=[("S46001",36)],
 A="Richtig. Kunden-Material-Info, dann Warenempfänger, dann Material.",
 B="Falsch. Der Auftraggeber ist keine Quelle.",
 C="Falsch. Die Reihenfolge ist umgekehrt.",
 D="Falsch. Der Auftraggeber ist keine Quelle.",
 frage="Welches Werk wird gefunden, wenn nur der Materialstamm ein Werk enthält?")

E[122] = dict(ref=[("S46000",20),("S4605",395)],
 A="Richtig. Ladezeit und Richtzeit hängen an der Versandstelle.",
 B="Richtig. Die Abgangszone der Versandstelle fließt in die Routenfindung ein.",
 C="Richtig. Lieferungen werden je Versandstelle angelegt.",
 D="Falsch. Die Anlieferterminierung betrifft den Wareneingang.",
 frage="Welche weiteren Daten werden in der Versandstelle gepflegt?")

E[123] = dict(ref=[("S46000",120),("S46000",121)],
 A="Richtig. Preise werden üblicherweise je Verkaufsorganisation und Vertriebsweg gepflegt.",
 B="Falsch. Konditionssätze haben einen Gültigkeitszeitraum.",
 C="Falsch. Staffeln sind auch bei Preisen möglich.",
 D="Richtig. Konditionssätze können kundenindividuell sein.",
 frage="Wie würden Sie einen Sonderpreis für einen Kunden bis Jahresende abbilden?")

E[124] = dict(ref=[("S4605",55),("S4605",395)],
 A="Richtig. Die Versandbedingung (aus Kundenstamm bzw. Belegart) ist ein Kriterium.",
 B="Richtig. Die Ladegruppe kommt aus dem Materialstamm.",
 C="Richtig. Das Auslieferungswerk ist das dritte Kriterium.",
 D="Falsch. Lieferanten haben im Verkauf keine Rolle.",
 frage="Welche Versandstelle erwarten Sie bei Versandbedingung „sofort“ und Ladegruppe „Kran“?")

E[125] = dict(ref=[("S4605",251),("S4605",21)],
 A="Falsch. Erlöskonten sind Sachkonten ohne Personenbezug.",
 B="Falsch. EWM verwaltet Lager, nicht Vertriebsmitarbeiter.",
 C="Richtig. Als Partnerrolle (z. B. Vertriebsbeauftragter) im Auftrag.",
 D="Richtig. Als Partner im Kundenstamm, von wo er in den Auftrag übernommen wird.",
 frage="Wofür nutzen Unternehmen die Partnerrolle Vertriebsbeauftragter in Auswertungen?")

E[126] = dict(ref=[("S4605",395),("S4605",61)],
 A="Richtig. Die Abgangszone der Versandstelle.",
 B="Richtig. Die Versandbedingung.",
 C="Richtig. Die Transportgruppe aus dem Materialstamm.",
 D="Richtig. Die Transportzone des Warenempfängers.",
 E="Falsch. Die Ladegruppe dient der Versandstellenfindung, nicht der Routenfindung.",
 hinweis="Die Routenfindung wird in den Büchern nicht im Detail erklärt (allgemeines SAP-Wissen).",
 frage="Vergleichen Sie die Kriterien der Versandstellenfindung mit denen der Routenfindung.")

E[127] = dict(ref=[("S46001",37)],
 A="Richtig. Die Richtzeit (Kommissionieren und Verpacken) ist ein Zeitbaustein.",
 B="Richtig. Die Ladezeit ist ein Zeitbaustein.",
 C="Richtig. Die Transportdispositionsvorlaufzeit ist ein Zeitbaustein.",
 D="Richtig. Die Transitzeit ist ein Zeitbaustein.",
 E="Falsch. Das Wunschlieferdatum ist der Ausgangspunkt, kein Zeitbaustein.",
 hinweis="Die Zeitbausteine werden im Buch nur im Zusammenhang mit der ATP-Prüfung erwähnt (allgemeines SAP-Wissen).",
 frage="Welche Termine ergeben sich aus diesen vier Zeiten?")

E[128] = dict(ref=[("S46001",3),("S46001",37)],
 A="Richtig. Ein anderes Werk kann eine andere Versandstelle und Route und damit andere Zeiten ergeben.",
 B="Falsch. Das Datum, an dem die Ware das Werk verlässt, ist das Warenausgangsdatum.",
 C="Falsch. Das beschreibt die Transitzeit; die Transportdispositionsvorlaufzeit ist die Zeit zum Organisieren des Transports.",
 D="Richtig. Vom Ladedatum rechnet das System mit der Richtzeit zurück auf das Materialbereitstellungsdatum.",
 frage="Wie verändert sich die Terminierung, wenn die Versandstelle eine längere Richtzeit hat?")

E[129] = dict(ref=[("S46001",4),("S46001",37)],
 A="Richtig. Eine Einteilung zum Wunschtermin ohne Bestätigung und mindestens eine bestätigte Einteilung zum späteren Termin.",
 B="Falsch. Drei entstehen nur bei Teillieferungen.",
 C="Falsch. Bei Vorwärtsterminierung ist der Wunschtermin nicht haltbar, daher bleibt er als eigene Einteilung stehen.",
 frage="Wann führt das System eine Vorwärtsterminierung durch?")

E[130] = dict(ref=[("S46001",3),("S46001",37)],
 A="Richtig. Ein anderer Wunschtermin verschiebt das Materialbereitstellungsdatum und damit das Prüfergebnis.",
 B="Richtig. Verschiedene Termine führen zu verschiedenen Lieferungen.",
 C="Falsch. Das System beginnt mit der Rückwärtsterminierung; vorwärts nur, wenn rückwärts ein Termin in der Vergangenheit herauskommt.",
 D="Falsch. Bereits erfasste Positionen behalten ihren Termin; das System übernimmt Kopfänderungen nicht automatisch in die Positionen.",
 frage="Was passiert, wenn das Materialbereitstellungsdatum bei der Rückwärtsterminierung in der Vergangenheit liegt?")

E[131] = dict(ref=[("S46001",34)],
 A="Richtig. Das Material muss eine Prüfgruppe haben, die eine Prüfung verlangt.",
 B="Richtig. Die Prüfung muss im Customizing für den Vorgang (z. B. Einteilungstyp) aktiviert sein.",
 C="Falsch. Im Kundenstamm wird die Verfügbarkeitsprüfung nicht aktiviert.",
 frage="Wo im Materialstamm wird die Prüfgruppe gepflegt?")

E[132] = dict(ref=[("S46001",37)],
 A="Richtig. Geprüft wird zum Materialbereitstellungsdatum.",
 B="Falsch. Das Transportdispositionsdatum betrifft die Organisation des Transports.",
 C="Falsch. Zum Ladedatum muss die Ware schon bereitstehen.",
 frage="Wie verhält sich das Lieferanlagedatum zum Materialbereitstellungsdatum?")

E[133] = dict(ref=[("S46001",36),("S46001",37)],
 A="Richtig. Zuerst wird rückwärts terminiert.",
 B="Falsch. Vorwärts erst, wenn rückwärts nicht reicht.",
 C="Richtig. Geprüft wird im Werk der Position (ggf. auch Lagerort).",
 D="Richtig. Der Prüfumfang wird im Customizing eingestellt.",
 frage="Wann wird zusätzlich auf Lagerortebene geprüft?")

E[134] = dict(ref=[("S46001",38),("S46001",40)],
 A="Richtig. Bestände (z. B. frei verwendbar).",
 B="Richtig. Zugänge (z. B. Bestellungen, Fertigungsaufträge).",
 C="Richtig. Abgänge (z. B. Kundenaufträge, Lieferungen).",
 D="Richtig. Reservierungen sind ein Abgang aus der Materialwirtschaft.",
 E="Falsch. Gesperrter Bestand ist laut Lösungsschlüssel kein Bestandteil dieser Auswahl.",
 F="Falsch. Prüflosbestände sind laut Lösungsschlüssel ebenfalls nicht gemeint.",
 hinweis="Technisch lassen sich auch gesperrte Bestände oder Q-Bestand in den Prüfumfang aufnehmen; die Frage zielt auf die Grundkategorien.",
 frage="Warum nimmt man gesperrten Bestand normalerweise nicht in den Prüfumfang auf?")

E[135] = dict(ref=[("S46001",48),("S46001",49)],
 A="Richtig. Die Kunden-Material-Info kann Teilliefervereinbarungen je Material enthalten und hat Vorrang.",
 B="Falsch. Der Materialstamm enthält keine Liefervereinbarung mit dem Kunden.",
 C="Falsch. Lieferanten haben im Verkauf keine Rolle.",
 D="Richtig. Der Kundenstamm enthält Komplettlieferung und Teillieferungsregel.",
 frage="Welche Quelle hat Vorrang für die Teilliefervereinbarung einer Position?")

E[136] = dict(ref=[("S46001",48),("S46001",49)],
 A="Richtig. Das Kennzeichen kann aus dem Kundenstamm vorgeschlagen werden.",
 B="Richtig. Im Auftragskopf kann es gesetzt oder geändert werden.",
 C="Falsch. Die Kunden-Material-Info enthält Teillieferregeln je Position, aber nicht das Komplettlieferungskennzeichen.",
 D="Falsch. Der Materialstamm enthält keine Liefervereinbarung.",
 frage="Wie unterscheiden sich Komplettlieferung (Kopf) und Teillieferung (Position)?")

E[137] = dict(ref=[("S46001",48),("S46001",49)],
 A="Falsch. Teillieferregeln gelten je Position, nicht je Einteilung.",
 B="Falsch. Die Komplettlieferung ist ein Kopfmerkmal; die Kunden-Material-Info steuert nur Positionen.",
 C="Falsch. Die Regeln kommen aus dem Auftraggeber bzw. der Kunden-Material-Info.",
 D="Richtig. Das Kennzeichen ist im Auftrag auf der Registerkarte Versand sichtbar.",
 frage="Was passiert bei Komplettlieferung, wenn eine Position nicht verfügbar ist?")

E[138] = dict(ref=[("S4605",89),("S4605",55)],
 A="Falsch. Nachrichten können auch zeitversetzt verarbeitet werden.",
 B="Richtig. Eine Druckvorschau ist möglich.",
 C="Richtig. Druck, E-Mail und EDI sind typische Kanäle.",
 D="Falsch. Die Verarbeitung kann automatisch laufen.",
 hinweis="Die Nachrichtensteuerung wird in den Büchern nur als Grundfunktion erwähnt.",
 frage="Welche Nachrichten erhält ein Kunde typischerweise im Vertriebsprozess?")

E[139] = dict(ref=[("S4605",171)],
 A="Richtig. Der Belegfluss zeigt Vorgänger und Folgebelege.",
 B="Falsch. Stammdaten werden in eigenen Apps gepflegt.",
 C="Richtig. Aus dem Belegfluss kann man in die Belege verzweigen.",
 D="Falsch. Der Status ergibt sich aus der Bearbeitung und kann im Belegfluss nicht geändert werden.",
 frage="Wie finden Sie über den Belegfluss die Faktura zu einem Auftrag?")

E[140] = dict(ref=[("S46001",76),("S46001",77)],
 A="Richtig. Das Segment wählt Bedarfe nach Kriterien wie Material oder Kunde aus.",
 B="Richtig. Ein Priorisierer sortiert die Bedarfe, z. B. nach Lieferpriorität.",
 C="Falsch. Die Bestätigungsstrategie wird in der BOP-Variante dem Segment zugeordnet, nicht im Segment selbst gesteuert.",
 D="Falsch. Die Massenprüfung ist der BOP-Lauf, nicht das Segment.",
 frage="Nennen Sie die Bestätigungsstrategien der Rückstandsbearbeitung und ihre Wirkung.")

E[141] = dict(ref=[("S46001",37)],
 A="Falsch. Rechnung: 31.1. minus 6 Tage Transit = Warenausgang 25.1., minus 1 Tag Laden = Ladedatum 24.1., minus 4 Tage Richtzeit = Materialbereitstellung 20.1.; Transportdisposition 24.1. minus 2 = 22.1. Lieferanlage am früheren Datum, also 20.1.",
 B="Falsch. Da die Rückwärtsterminierung kein Datum vor dem 17.1. ergibt, ist keine Vorwärtsterminierung nötig.",
 C="Richtig. Das früheste der beiden Daten (Materialbereitstellung 20.1., Transportdisposition 22.1.) ist das Lieferanlagedatum.",
 D="Richtig. Alle Termine liegen nach dem Erfassungstag; bei vorhandenem Material kann der Wunschtermin bestätigt werden.",
 frage="Berechnen Sie die Termine neu, wenn die Transitzeit 12 Tage beträgt.")

E[142] = dict(ref=[("S46000",94),("S4605",79)],
 A="Falsch. Typen sind Person, Organisation, Gruppe.",
 B="Falsch. Partnerfunktionen (bzw. -rollen im Beleg) sind etwas anderes, z. B. Warenempfänger.",
 C="Falsch. Die Gruppierung steuert den Nummernkreis.",
 D="Richtig. Kunde (FLCU01) und FI-Debitor (FLCU00) sind Geschäftspartnerrollen.",
 frage="Welche Daten pflegt man in der Rolle Kunde, welche in der Rolle FI-Debitor?")

E[143] = dict(ref=[("S4605",207),("S4605",211)],
 A="Richtig. Bestände werden je Werk (und Lagerort) angezeigt.",
 B="Falsch. Die ATP-Menge zeigt die Verfügbarkeitsübersicht, nicht diese App.",
 C="Falsch. Zukünftige Bedarfe zeigt die Bedarfs-/Bestandsliste.",
 D="Richtig. Der frei verwendbare Bestand wird angezeigt.",
 E="Richtig. Über die App lassen sich die Materialbelege bzw. Bewegungen aufrufen.",
 frage="Welche App würden Sie nutzen, um zukünftige Zu- und Abgänge zu sehen?")

E[144] = dict(ref=[("S46000",70)],
 A="Richtig. Die Status von Lieferung und Auftrag werden zurückgesetzt; danach kann neu fakturiert werden.",
 B="Falsch. Der Originalbeleg bleibt unverändert; ein eigener Stornobeleg kehrt die Buchung um.",
 C="Falsch. Ein Storno ist keine Gutschrift.",
 D="Falsch. Es entsteht ein eigener Stornobeleg, keine zusätzliche Position.",
 hinweis="Stornierungen werden in den Büchern nicht ausführlich behandelt.",
 frage="Wann storniert man eine Faktura und wann erstellt man eine Gutschrift?")

E[145] = dict(ref=[("S46000",93),("S4605",58)],
 A="Falsch. Lieferant ist eine Geschäftspartnerrolle, kein Typ.",
 B="Richtig. Person ist ein Geschäftspartnertyp.",
 C="Falsch. Kunde ist eine Geschäftspartnerrolle, kein Typ.",
 D="Richtig. Gruppe ist ein Geschäftspartnertyp.",
 E="Richtig. Organisation ist ein Geschäftspartnertyp.",
 frage="Wie unterscheiden sich Geschäftspartnertyp und Geschäftspartnerrolle?")

E[146] = dict(ref=[("S46000",57),("S46000",58)],
 A="Falsch. Umgekehrt: Lieferungen haben keine Einteilungen.",
 B="Richtig. Material, Mengen und Partner werden aus dem Auftrag übernommen.",
 C="Richtig. Die Lieferung ist der zentrale Beleg des Versands.",
 D="Falsch. Zuständig ist die Versandstelle, nicht die Verkaufsorganisation.",
 frage="Welche Daten in der Lieferung lassen sich noch ändern, welche nicht?")

E[147] = dict(ref=[("S46000",14)],
 A="Richtig. Vertriebseigene Einheiten plus Buchungskreis und Werk aus anderen Bereichen.",
 B="Falsch. Buchungskreis und Werk kommen aus anderen Bereichen.",
 C="Falsch. Verkaufsorganisation, Vertriebsweg und Sparte sind vertriebseigen.",
 frage="Welche Organisationseinheiten sind ausschließlich für den Vertrieb vorgesehen?")

E[148] = dict(ref=[("S46000",19),("S46000",57)],
 A="Falsch. Die Versandstelle ist ein Kopfmerkmal und kann in der bestehenden Lieferung nicht geändert werden.",
 B="Falsch. Zusammenfassen geht nur bei gleichem Warenempfänger.",
 C="Richtig. Jede Lieferung gehört zu genau einer Versandstelle.",
 D="Richtig. Bei Anlage mit Auftragsbezug werden die relevanten Daten übernommen.",
 frage="Was tun Sie, wenn eine Lieferung von einer anderen Versandstelle verschickt werden soll?")

E[149] = dict(ref=[("S46001",4),("S46001",6)],
 A="Falsch. Das Bild für Liefervorschläge erscheint, wenn nicht genug Menge da ist; hier ist nur der Termin das Problem.",
 B="Richtig. Neben der unbestätigten Einteilung zum Wunschtermin entsteht eine bestätigte Einteilung zum frühestmöglichen Termin.",
 C="Falsch. Ein zu früher Termin ist keine Unvollständigkeit.",
 frage="Woran erkennen Sie in der Einteilungsübersicht, welche Menge bestätigt ist?")

E[150] = dict(ref=[("S46000",41),("S46000",91)],
 A="Richtig. Daten kommen aus Vorgängerbelegen oder Stammdaten.",
 B="Falsch. Eine Faktura übernimmt Daten aus Auftrag und Lieferung.",
 C="Richtig. Die meisten Daten werden vorgeschlagen und können oft geändert werden.",
 D="Falsch. Allgemeine Daten wie die Adresse werden sehr wohl in den Beleg übernommen.",
 E="Falsch. Ein Auftrag kann sich auch auf mehrere Angebote beziehen.",
 frage="Welche Daten im Auftrag würden Sie typischerweise manuell überschreiben?")

E[151] = dict(ref=[("S46001",38),("S46001",41),("S46001",53)],
 A="Falsch. Bestätigt wird höchstens die bestellte Menge.",
 B="Richtig. Insgesamt sind 210 Stück Zugang/Bestand gegen 190 Stück Bedarf vorhanden; 10 Stück können bestätigt werden.",
 C="Falsch. Die Menge reicht aus, ggf. aber erst zu einem späteren Termin.",
 D="Richtig. Ist die Menge zum Wunschtermin noch gebunden, wird vorwärts auf den Termin des nächsten Zugangs terminiert.",
 frage="Ab welchem Zeitpunkt wären die 10 Stück in diesem Beispiel sicher verfügbar?")

E[152] = dict(ref=[("S4605",150),("S4605",151),("S4605",152)],
 A="Falsch. Abgelehnte Positionen werden nicht fakturiert.",
 B="Richtig. Gutschriftsanforderungen erhalten im Standard eine Fakturasperre zur Prüfung.",
 C="Falsch. Solange die Sperre gesetzt ist, wird nicht fakturiert.",
 D="Richtig. Der Auftragsgrund ist ein Pflichtfeld im Unvollständigkeitsschema.",
 frage="Wer gibt eine Gutschriftsanforderung frei und wie?")

E[153] = dict(ref=[("S4605",56),("S4605",58)],
 A="Richtig. Allgemeine Daten werden nur einmal angelegt.",
 B="Falsch. Zweimal betrifft höchstens Buchungskreisdaten.",
 C="Falsch. Dafür gibt es keinen Grund.",
 D="Falsch. Viermal betrifft die Vertriebsbereichsdaten.",
 frage="Wie oft müssten in diesem Fall die Vertriebsbereichsdaten gepflegt werden?")

E[154] = dict(ref=[("S46000",19),("S46000",58)],
 A="Falsch. Zahlungsbedingungen trennen Fakturen, nicht Lieferungen.",
 B="Falsch. Lagerorte sind Positionsdaten in der Lieferung.",
 C="Richtig. Verschiedene Versandstellen erzwingen verschiedene Lieferungen.",
 D="Falsch. Positionen aus verschiedenen Werken können in einer Lieferung stehen, wenn die Versandstelle passt.",
 frage="Welche weiteren Kopfkriterien können zu einem Liefersplit führen?")

E[155] = dict(ref=[("S46000",39),("S46001",49)],
 A="Falsch. Der Weg ist umgekehrt: Ein Planauftrag wird in einen Fertigungsauftrag umgesetzt.",
 B="Richtig. Termin und Menge des Fertigungsauftrags werden in den Auftrag zurückgemeldet.",
 C="Falsch. Kundeneinzelfertigung bucht in Kundeneinzelbestand, nicht in frei verwendbaren Bestand.",
 D="Richtig. Der Auftrag erzeugt einen Kundeneinzelbedarf in der Disposition.",
 hinweis="Kundeneinzelfertigung wird in den Büchern nur über die Bedarfsübergabe erwähnt (allgemeines SAP-Wissen).",
 frage="Welcher Unterschied besteht zwischen anonymer Lagerfertigung und Kundeneinzelfertigung?")

E[156] = dict(ref=[("S46000",18)],
 A="Richtig. Teil des Vertriebsbereichs.",
 B="Falsch. Lagerort gehört zur Bestandsführung.",
 C="Richtig. Teil des Vertriebsbereichs.",
 D="Falsch. Versandstelle gehört zum Versand.",
 E="Richtig. Teil des Vertriebsbereichs.",
 frage="Welche Daten im System sind vertriebsbereichsabhängig?")

E[157] = dict(ref=[("S46000",139),("S4605",183)],
 A="Falsch. Gutschriftsanforderungen sind keine Vorlage für Angebote.",
 B="Falsch. Lieferungen sind Folgebelege, keine Vorlage für Angebote.",
 C="Richtig. Angebote werden typischerweise mit Bezug auf Anfragen angelegt.",
 D="Falsch. Fakturen sind keine Vorlage für Angebote.",
 frage="Welche Kopiersteuerung braucht es für Angebot mit Bezug auf Anfrage?")

E[158] = dict(ref=[("S46000",110)],
 A="Richtig. Die Prüfgruppe der Verfügbarkeitsprüfung ist werksabhängig.",
 B="Falsch. Die Steuerklassifikation steht in VerkOrg 1.",
 C="Richtig. Die Transportgruppe ist werksbezogen gepflegt.",
 D="Falsch. Die Positionstypengruppe steht in VerkOrg 2.",
 E="Richtig. Die Ladegruppe ist werksbezogen gepflegt.",
 frage="Welche Findungen nutzen Ladegruppe und Transportgruppe?")

E[159] = dict(ref=[("S46000",40),("S46000",47)],
 A="Falsch. Bestätigte Mengen und Termine stehen in den Einteilungen.",
 B="Richtig. Alle Einzelheiten zu Materialien und Dienstleistungen sind erfasst.",
 C="Falsch. Lagerware wird lieferbezogen fakturiert.",
 D="Richtig. Der Auftrag enthält alle Daten für die weitere Abwicklung.",
 frage="Wann wird ein Kundenauftrag auftragsbezogen fakturiert?")

E[160] = dict(ref=[("S46000",110),("S46000",14)],
 A="Falsch. Werksdaten sind eigene Sichten.",
 B="Richtig. Grunddaten gelten für den gesamten Mandanten.",
 C="Richtig. Sie sind von Organisationseinheiten unabhängig.",
 D="Falsch. Das gilt für die Vertriebssichten.",
 E="Falsch. Grunddaten sind nicht buchungskreisabhängig.",
 frage="Welche Felder gehören zu den Grunddaten eines Materials?")

E[161] = dict(ref=[("S46000",19),("S46000",20)],
 A="Falsch. Eine Versandstelle kann für mehrere Werke zuständig sein.",
 B="Richtig. Jede Lieferung gehört zu genau einer Versandstelle.",
 C="Falsch. Bestand wird in Werk und Lagerort geführt.",
 D="Richtig. Die Versandstelle ist die höchste Einheit im Versand.",
 frage="Welche Beispiele für unterschiedliche Versandstellen in einem Werk kennen Sie?")

E[162] = dict(ref=[("S46000",19),("S46001",36)],
 A="Falsch. Der Lagerort gehört zur Bestandsführung; EWM hat eigene Lagerstrukturen.",
 B="Richtig. Für die Bestandsführung braucht jedes Werk mindestens einen Lagerort.",
 C="Richtig. Bestandsmengen werden je Lagerort geführt.",
 D="Falsch. Lagerorte gehören zu einem Werk, nicht direkt zu einem Buchungskreis.",
 frage="Wann wird der Lagerort im Vertriebsprozess bestimmt?")

E[163] = dict(ref=[("S4605",55)],
 A="Richtig. Häufig gleiche Materialkombinationen lassen sich mit einem Positionsvorschlag schneller erfassen.",
 B="Richtig. Ein Positionsvorschlag kann als Empfehlung für eine Erstbestellung dienen.",
 C="Falsch. Kundenmaterialnummern kommen aus der Kunden-Material-Info.",
 D="Falsch. Kundenindividuelle Preise sind Konditionssätze.",
 frage="Wie wird ein Positionsvorschlag einem Kunden zugeordnet?")

E[164] = dict(ref=[("S4605",6),("S4605",134),("S4605",215)],
 A="Richtig. Beide sind Verkaufsbelegarten.",
 B="Richtig. Retouren können mit Bezug auf Auftrag oder Faktura angelegt werden.",
 C="Falsch. Die Retourengutschrift wird mit Bezug auf die Retoure (Verkaufsbeleg) angelegt.",
 D="Richtig. Gutschriftsanforderungen können mit Bezug auf Faktura oder Auftrag angelegt werden.",
 E="Falsch. Retouren gehen im Standard in den gesperrten Bestand zur Prüfung.",
 frage="Warum wird Retourenware zunächst in den gesperrten Bestand gebucht?")

E[165] = dict(ref=[("S46001",36)],
 A="Falsch. Die Reihenfolge ist umgekehrt.",
 B="Richtig. Kunden-Material-Info, Warenempfänger, Materialstamm.",
 C="Falsch. Nicht der Auftraggeber, sondern der Warenempfänger.",
 D="Falsch. Die Kunden-Material-Info hat die höchste Priorität und wird zuerst geprüft.",
 frage="Wann kann man das Auslieferungswerk in der Position überschreiben?")

E[166] = dict(ref=[("S46000",16),("S46000",17)],
 A="Richtig. Der Vertriebsbereich braucht alle drei Bestandteile.",
 B="Richtig. Ohne Sparte kein Vertriebsbereich, also kein Auftrag.",
 C="Falsch. Die Sparte ist immer nötig, unabhängig von den Vertriebswegen.",
 D="Richtig. Eine übergreifende Sparte (z. B. 00) kann mehrere Produktlinien zusammenfassen.",
 frage="Was bedeutet die Sparte 00 in den Übungssystemen?")

E[167] = dict(ref=[("S46000",14),("S46000",15)],
 A="Falsch. Der Vertrieb hat eigene Einheiten.",
 B="Falsch. Es werden auch Einheiten aus anderen Modulen genutzt.",
 C="Richtig. Buchungskreis und Werk werden gemeinsam genutzt.",
 D="Richtig. Verkaufsorganisation, Vertriebsweg und Sparte sind eigene Einheiten.",
 frage="Wofür nutzt das SAP-System die Organisationseinheiten auch bei Berechtigungen?")

E[168] = dict(ref=[("S46000",95),("S46000",98),("S4605",257)],
 A="Falsch. Vertriebsbereichsdaten können je Bereich verschieden sein.",
 B="Richtig. Über die Feldsteuerung lassen sich Felder ausblenden.",
 C="Richtig. Vertriebsbereichsdaten hängen an Verkaufsorganisation, Vertriebsweg und Sparte.",
 D="Richtig. Mehrere Warenempfänger können als Partner gepflegt werden.",
 E="Falsch. Partnerrollen können jederzeit ergänzt werden.",
 frage="Welche Feldsteuerung würden Sie für Kundenstämme Ihres Unternehmens einrichten?")

E[169] = dict(ref=[("S4605",168),("S4605",151),("S46000",40)],
 A="Richtig. Mehrere Angebote können in einem Auftrag zusammengefasst werden.",
 B="Falsch. Absagen setzt Positionen auf erledigt; Löschen ist ein eigener Schritt.",
 C="Richtig. Ein Angebot kann Grundlage für mehrere Aufträge sein.",
 D="Falsch. Ist die ganze Menge schon geliefert, kann die Position nicht mehr abgesagt werden.",
 E="Richtig. Der Auftrag dokumentiert den Bedarf und stößt Preisfindung, Verfügbarkeitsprüfung und Terminierung an.",
 frage="Wann würden Sie einen Auftrag absagen und wann löschen?")

E[170] = dict(ref=[("S46000",110),("S46000",116)],
 A="Falsch. Vertrieb: allg./Werk wird je Werk angelegt.",
 B="Falsch. Grunddaten gelten mandantenweit.",
 C="Richtig. VerkaufsorgDaten 1 und 2 je Verkaufsorganisation und Vertriebsweg.",
 D="Richtig. Ohne diese Sichten lässt sich das Material nicht in dieser Vertriebslinie verkaufen.",
 frage="Warum muss die Sparte nicht als Organisationsebene angegeben werden?")

E[171] = dict(ref=[("S46000",19),("S46000",20)],
 A="Richtig. Ohne Versandstelle keine Lieferung.",
 B="Falsch. Die Versandstelle wird dem Werk zugeordnet, nicht einem Lagerort.",
 C="Falsch. Die Versandstelle steht in der Auftragsposition.",
 D="Richtig. Mehrere Werke sind möglich.",
 E="Richtig. Jede Lieferung hat genau eine Versandstelle.",
 frage="Was folgt daraus, dass die Versandstelle auf Positionsebene im Auftrag steht?")

E[172] = dict(ref=[("S46000",3),("S46000",37)],
 A="Falsch. Bezugsquellenermittlung gehört zum Einkauf.",
 B="Richtig. Presales gehört zum Vertrieb.",
 C="Richtig. Der Versand gehört zu SAP S/4HANA Sales.",
 D="Falsch. Rechnungsprüfung gehört zum Einkauf.",
 E="Richtig. Der Vertrieb (Verkauf) ist der Kern.",
 frage="Welche Prozesse gehören im Gegenzug zu Sourcing and Procurement?")

E[173] = dict(ref=[("S46000",121)],
 A="Richtig. Die Positionskonditionen zeigen die Preisfindung je Position.",
 B="Falsch. Die Analyse der Preisfindung wird auf Positionsebene aufgerufen, nicht über die Kopfkonditionen.",
 C="Richtig. Die Kopfkonditionen zeigen die Werte des ganzen Auftrags.",
 D="Falsch. Preise werden je Position ermittelt, nicht je Einteilung.",
 frage="Welches Datum steuert, welcher Konditionssatz gefunden wird?")

E[174] = dict(ref=[("S46001",41),("S46001",42),("S46001",53)],
 A="Falsch. Zum Wunschtermin ist der Bestand durch den Auftrag über 100 Stück gebunden.",
 B="Falsch. Zum Wunschtermin ist keine freie Menge vorhanden.",
 C="Falsch. Der Kunde akzeptiert Teillieferungen; dann wird die erste Teilmenge so früh wie möglich bestätigt.",
 D="Richtig. Nach Abzug der Bedarfe bleiben aus jeder Bestellung 10 Stück frei; beide Termine liegen nach dem Wunschtermin.",
 frage="Rechnen Sie nach, wie viel jede Bestellung nach Abzug der vorhandenen Aufträge noch liefert.")

E[175] = dict(ref=[("S4605",171),("S46000",80)],
 A="Richtig. Belegdaten wie das Erstellungsdatum werden angezeigt.",
 B="Falsch. Lieferungen haben keine Zahlungsbedingung.",
 C="Richtig. Der Gesamtstatus jedes Belegs wird angezeigt.",
 D="Richtig. Belegnummern werden angezeigt.",
 E="Falsch. Der anlegende Benutzer wird im Belegfluss nicht angezeigt.",
 frage="Welcher Status hat die Lieferung direkt nach dem Anlegen?")

E[176] = dict(ref=[("S46001",37)],
 A="Richtig. Rückwärts wird vom Wunschlieferdatum gerechnet.",
 B="Richtig. Vorwärts wird vom (neuen) Materialbereitstellungsdatum gerechnet.",
 C="Falsch. Ziel ist ein termingerechter Ablauf, nicht die Kostenminimierung.",
 D="Falsch. Zuerst wird rückwärts terminiert.",
 frage="Welche Termine liegen zwischen Materialbereitstellungsdatum und Lieferdatum?")

E[177] = dict(ref=[("S46000",80)],
 A="Richtig. Er zeigt die Historie der Vorgänger- und Folgebelege.",
 B="Falsch. Folgebelege werden in den Apps angelegt.",
 C="Falsch. Im Gegenteil: Man kann zu den Infoblättern navigieren.",
 D="Richtig. Über den Status lässt sich der Prozess überwachen.",
 frage="Welche Vorteile hat die grafische Darstellung des Prozessablaufs?")

E[178] = dict(ref=[("S46000",19),("S46000",20)],
 A="Falsch. Eine Versandstelle kann für mehrere Werke zuständig sein.",
 B="Richtig. Höchste Einheit im Versand.",
 C="Falsch. Bestand wird in Werk und Lagerort geführt.",
 D="Richtig. Genau eine Versandstelle je Lieferung.",
 frage="Wie wird die Versandstelle im Auftrag gefunden?")

E[179] = dict(ref=[("S46000",40),("S46000",57),("S46000",121)],
 A="Falsch. Kommissionierung läuft über die Lieferung.",
 B="Richtig. Die Preisfindung läuft im Auftrag.",
 C="Richtig. Bedarfe werden an die Disposition übergeben.",
 D="Richtig. Die Verfügbarkeitsprüfung läuft im Auftrag.",
 E="Falsch. Fremdbeschaffung wird im Einkauf bearbeitet.",
 frage="Welche Funktionen laufen erst in der Lieferung?")

E[180] = dict(ref=[("S4605",250),("S4605",257)],
 A="Falsch. Erlöskonten sind Sachkonten.",
 B="Falsch. Die Kunden-Material-Info enthält keine Partner.",
 C="Richtig. Als Partnerrolle Spediteur im Auftrag.",
 D="Richtig. Als Partner im Kundenstamm, von wo er in den Auftrag übernommen wird.",
 frage="Aus welchem Stammsatz wird der Spediteur typischerweise ermittelt?")

E[181] = dict(ref=[("S46000",6),("S46000",7),("S46000",8)],
 A="Falsch. Für Überwachung und Analyse sind analytische Apps gedacht.",
 B="Richtig. Benutzer können Kacheln hinzufügen und entfernen.",
 C="Richtig. Ein Katalog bündelt Apps, die einem Benutzer bereitgestellt werden.",
 D="Richtig. Die Startseite zeigt Kacheln und Links zum Starten von Apps.",
 E="Falsch. Einer Rolle können mehrere Kataloge zugeordnet werden.",
 frage="Wie bekommt ein neuer Mitarbeiter im Vertrieb Zugriff auf die richtigen Apps?")

E[182] = dict(ref=[("S46000",139),("S46000",140),("S46000",148)],
 A="Falsch. Je nach Kopiersteuerung können auch andere Belegarten referenziert werden, z. B. Anfragen.",
 B="Richtig. Die zu übernehmende Menge kann je Position geändert werden.",
 C="Richtig. Ein Absagegrund schließt eine teilreferenzierte Angebotsposition ab.",
 D="Richtig. Im Standard ist die Anfrageposition mit dem ersten Bezug abgeschlossen.",
 E="Falsch. Kundenindividuelle Preise werden über Konditionssätze automatisch gefunden.",
 frage="Welchen Referenzstatus hat ein Angebot, aus dem nur ein Teil übernommen wurde?")

E[183] = dict(ref=[("S46000",57),("S46000",62)],
 A="Falsch. Bedarfe gehen an die Disposition, nicht an die Finanzbuchhaltung.",
 B="Richtig. Teillieferungen ergeben mehrere Lieferungen je Position.",
 C="Falsch. Der Bestand ändert sich beim Warenausgang.",
 D="Falsch. Kommissionierdaten stehen in der Lieferung.",
 frage="In welchem Beleg wird die kommissionierte Menge erfasst?")

E[184] = dict(ref=[("S46000",110),("S46000",114)],
 A="Falsch. Grunddaten 1 ist organisationsunabhängig.",
 B="Falsch. Vertriebstext enthält nur Texte.",
 C="Richtig. Das Auslieferungswerk steht in VerkOrg 1.",
 D="Falsch. allg./Werk enthält werksbezogene Daten wie die Ladegruppe.",
 frage="Welche weiteren Felder stehen in Vertrieb: VerkOrg 1?")

E[185] = dict(ref=[("S46001",37),("S46001",42)],
 A="Falsch. Aus den Bestellungen bleiben nach Abzug der Bedarfe 20 Stück frei.",
 B="Falsch. Zum Wunschtermin ist der Bestand bereits gebunden.",
 C="Richtig. Die Terminierung beginnt immer rückwärts vom Wunschlieferdatum.",
 D="Richtig. Zum Wunschtermin ist keine freie Menge da; bestätigt wird erst zu den Zugangsterminen.",
 frage="Wie viele Einteilungen entstehen in diesem Beispiel und mit welchen Mengen?")

E[186] = dict(ref=[("S46000",40),("S46000",47),("S4605",168)],
 A="Falsch. Z. B. Dienstleistungs- oder Textpositionen werden nicht geliefert.",
 B="Richtig. Ein Angebot kann Grundlage für mehrere Aufträge sein.",
 C="Richtig. Ein Auftrag kann sich auf mehrere Angebote beziehen.",
 D="Richtig. Der Auftrag dokumentiert den Bedarf und stößt Preisfindung, Nachrichtenausgabe und Terminierung an.",
 E="Falsch. Teillieferungen werden als Einteilungen einer Position abgebildet, nicht als eigene Positionen.",
 frage="Welche Positionstypen sind nicht lieferrelevant?")

E[187] = dict(ref=[("S46000",16),("S46000",19),("S4605",31)],
 A="Falsch. Eine Verkaufsorganisation kann in mehreren Vertriebsbereichen vorkommen.",
 B="Richtig. Genau ein Buchungskreis je Verkaufsorganisation.",
 C="Richtig. Eine Vertriebslinie kann mehrere Auslieferungswerke haben.",
 D="Richtig. Ein Buchungskreis kann mehrere Verkaufsorganisationen haben.",
 E="Falsch. Mehrere Vertriebswege sind möglich.",
 frage="Wie viele Vertriebsbereiche ergeben sich aus 2 Verkaufsorganisationen, 2 Vertriebswegen und 1 Sparte?")

E[188] = dict(ref=[("S46000",80)],
 A="Falsch. Der Status lässt sich im Prozessablauf nicht ändern.",
 B="Richtig. Aus dem Prozessablauf kann man zu den Infoblättern der Belege navigieren.",
 C="Richtig. Vorgänger- und Folgebelege werden angezeigt.",
 D="Falsch. Stammdaten werden in eigenen Apps gepflegt.",
 frage="Wie zeigt der Prozessablauf an, dass ein Beleg noch offen ist?")

E[189] = dict(ref=[("S46000",95),("S4605",59)],
 A="Richtig. Pflichtpartner.",
 B="Falsch. Optional.",
 C="Richtig. Pflichtpartner.",
 D="Richtig. Pflichtpartner.",
 E="Falsch. Optional.",
 frage="Welche vierte Pflichtrolle fehlt in dieser Liste?")

E[190] = dict(ref=[("S4605",252),("S4605",255)],
 A="Falsch. Im Partnerschema können weitere Rollen (z. B. Spediteur, Ansprechpartner) zugeordnet werden.",
 B="Falsch. Partner auf Positionsebene sind möglich, aber nicht Pflicht.",
 C="Richtig. Pflichtrollen werden im Partnerschema festgelegt.",
 frage="Auf welchen Ebenen kann es eigene Partnerschemata geben?")

E[191] = dict(ref=[("S4605",88),("S4605",91)],
 A="Richtig. Die Belegart steuert den Nummernkreis.",
 B="Richtig. Die Vorschlagsfakturaart hängt an der Belegart.",
 C="Richtig. Die Vorschlagslieferart hängt an der Belegart.",
 D="Falsch. Lieferanten gibt es im Verkauf nicht.",
 E="Falsch. Der Buchungskreis kommt aus der Verkaufsorganisation.",
 frage="Warum legt man neue Verkaufsbelegarten am besten als Kopie an?")

E[192] = dict(ref=[("S46001",36)],
 A="Falsch. Der Auftraggeber ist keine Quelle.",
 B="Falsch. Nicht der Auftraggeber, sondern der Warenempfänger.",
 C="Richtig. Kunden-Material-Info, Warenempfänger, Materialstamm.",
 D="Falsch. Die Reihenfolge ist umgekehrt.",
 frage="Was passiert, wenn in keiner Quelle ein Werk gepflegt ist?")

E[193] = dict(ref=[("S46000",47)],
 A="Falsch. Der Kopf enthält allgemeine Daten.",
 B="Falsch. Die Position enthält Material und Gesamtmenge.",
 C="Richtig. Liefermengen und -termine stehen in den Einteilungen.",
 frage="Warum braucht eine Position mehrere Einteilungen, wenn in Teilen geliefert wird?")

E[194] = dict(ref=[("S46001",48),("S46001",49)],
 A="Richtig. Die Teilliefervereinbarung kann aus dem Auftraggeber-Stamm vorgeschlagen werden.",
 B="Falsch. Komplettlieferung ist ein Kopfkennzeichen und steht nicht in der Kunden-Material-Info.",
 C="Falsch. Die Regel gilt je Position, nicht je Einteilung.",
 D="Falsch. Bei Komplettlieferung wartet der ganze Auftrag, bis alles lieferbar ist.",
 frage="Welche Teilliefervereinbarungen gibt es (z. B. eine Lieferung, beliebig viele)?")

E[195] = dict(ref=[("S46000",41),("S46000",91)],
 A="Falsch. Allgemeine Daten wie die Adresse werden in den Beleg übernommen.",
 B="Richtig. Die meisten Daten werden vorgeschlagen und können überschrieben werden.",
 C="Falsch. Ein Auftrag kann sich auf mehrere Angebote beziehen.",
 D="Richtig. Daten kommen aus Vorgängerbelegen oder Stammdaten.",
 frage="Welche Daten im Auftrag kommen aus dem Angebot, welche aus den Stammdaten?")

E[196] = dict(ref=[("S4605",229)],
 A="Falsch. Genau das ist möglich.",
 B="Richtig. Unvollständigkeitsschemata gibt es für Kopf, Position und Einteilung.",
 frage="Wie wird ein Unvollständigkeitsschema einer Verkaufsbelegart zugeordnet?")

E[197] = dict(ref=[("S4605",275)],
 A="Falsch. Die Termine im Lieferplan sind fest, nicht variabel.",
 B="Richtig. Liefermengen sind bereits geplant.",
 C="Richtig. Feste Liefertermine sind bereits geplant.",
 D="Falsch. Die Mengen sind bereits geplant.",
 frage="Wie unterscheidet sich ein Lieferplan von einem Mengenkontrakt?")

E[198] = dict(ref=[("S4605",296)],
 A="Falsch. Die Buchungskreiswährung ist für die Buchhaltung maßgeblich, nicht für den Kontrakt.",
 B="Falsch. Die Kostenrechnungskreiswährung spielt hier keine Rolle.",
 C="Falsch. Abrufe können in anderer Währung erfolgen, fortgeschrieben wird aber in der Kontraktwährung.",
 D="Richtig. Fortgeschrieben wird in der Belegwährung des Kontrakts.",
 frage="Was prüft das System beim Abruf aus einem Wertkontrakt?")

E[199] = dict(ref=[("S4605",348),("S4605",349)],
 A="Falsch. Eine Preisliste steuert Preise, nicht die erlaubten Materialien.",
 B="Falsch. Eine Konditionsliste ist eine Auswertung von Konditionen.",
 C="Falsch. Eine Sortimentsliste ist hier nicht das vorgesehene Werkzeug.",
 D="Falsch. Der Materialausschluss verbietet bestimmte Materialien, er erlaubt nicht nur bestimmte.",
 E="Richtig. Mit der Materiallistung darf der Kunde nur die gelisteten Materialien erhalten.",
 frage="Wie unterscheiden sich Materiallistung und Materialausschluss in der Wirkung?")

E[200] = dict(ref=[("S46000",14)],
 A="Falsch. Der Vertrieb hat eigene Einheiten.",
 B="Falsch. Buchungskreis und Werk kommen aus anderen Bereichen.",
 C="Richtig. Eine Kombination aus eigenen und gemeinsam genutzten Einheiten.",
 frage="Welche gemeinsam genutzte Einheit verbindet Vertrieb und Finanzwesen?")

E[201] = dict(ref=[("S4605",30),("S4605",91)],
 A="Richtig. Verkaufsbelegarten lassen sich je Verkaufsorganisation zulassen.",
 B="Falsch. Das Verkaufsbüro ist keine Ebene für die Zulassung von Belegarten.",
 C="Richtig. Belegarten lassen sich je Sparte zulassen.",
 D="Richtig. Belegarten lassen sich je Vertriebsweg zulassen.",
 E="Falsch. Die Verkäufergruppe ist ebenfalls keine Ebene dafür.",
 hinweis="Die Zuordnung zulässiger Verkaufsbelegarten zu Vertriebsbereichen ist allgemeines SAP-Customizing-Wissen.",
 frage="Warum kann es sinnvoll sein, bestimmte Belegarten nur in einem Vertriebsweg zuzulassen?")

E[202] = dict(ref=[("S4605",150),("S4605",151)],
 A="Richtig. Liefer- und Fakturasperren gehören zu den Hilfen der Auftragsbearbeitung.",
 B="Falsch. Freigabeverfahren gehören zum Einkauf.",
 C="Richtig. Das Kundenstammblatt (Kundeninfo) unterstützt bei der Erfassung.",
 D="Richtig. Mit der Schnelländerung lassen sich z. B. mehrere Positionen auf einmal absagen.",
 E="Falsch. EDI ist ein Übertragungsweg, keine Erfassungshilfe.",
 frage="Welche Positionen eines Auftrags würden Sie mit der Schnelländerung bearbeiten?")

E[203] = dict(ref=[("S4605",109),("S4605",110)],
 A="Richtig. Für Haupt- und Unterpositionen müssen Positionstypen definiert und zugeordnet werden.",
 B="Falsch. Nur die Hauptposition reicht nicht.",
 C="Falsch. Nur die Unterpositionen reichen nicht.",
 frage="Welche Positionstypen nutzt das System für Haupt- und Unterpositionen einer Stückliste?")

E[204] = dict(ref=[("S46000",158),("S46000",161)],
 A="Falsch. Der Vertriebsbereich ist fest.",
 B="Richtig. Unvollständige Aufträge werden angezeigt und können vervollständigt werden.",
 C="Richtig. Aufträge in kritischen Phasen werden überwacht.",
 D="Falsch. Fakturen werden in dieser App nicht überwacht.",
 E="Richtig. Aufträge mit Hindernissen (z. B. Sperren) werden angezeigt.",
 frage="Welche Probleme zeigt die App typischerweise an?")

E[205] = dict(ref=[("S4605",171)],
 A="Richtig. Der Belegfluss wird je Position fortgeschrieben.",
 B="Falsch. „Auftragsentwicklung“ ist keine Ebene.",
 C="Falsch. Einteilungen werden im Belegfluss nicht fortgeschrieben.",
 D="Richtig. Der Belegfluss wird für den Gesamtbeleg fortgeschrieben.",
 frage="Wo legt man fest, ob der Belegfluss fortgeschrieben wird?")

E[206] = dict(ref=[("S46000",47),("S4605",252)],
 A="Falsch. Bestätigte Mengen und Termine stehen in den Einteilungen.",
 B="Richtig. Kostenlose Positionen gibt es über eigene Positionstypen.",
 C="Falsch. Bedarfe können auch über Beschaffung gedeckt werden, z. B. Fremdbeschaffung.",
 D="Richtig. Partner wie der Warenempfänger können auf Positionsebene abweichen.",
 frage="Wann hat eine Auftragsposition einen anderen Warenempfänger als der Kopf?")

E[207] = dict(ref=[("S4605",31),("S4605",34),("S4605",109)],
 A="Falsch. Ein Auftrag gehört zu genau einem Vertriebsbereich.",
 B="Richtig. Vorschlagswerte erleichtern die Erfassung.",
 C="Falsch. Der Vertriebsbereich kann auch ermittelt werden.",
 D="Falsch. Ein Material gehört immer genau einer Sparte an.",
 E="Richtig. Vertriebsrelevante Stücklistenkomponenten werden als Unterpositionen übernommen.",
 F="Falsch. Je Verkaufsorganisation können eigene Stammdaten gepflegt werden; Pflicht ist das nicht.",
 frage="Woran erkennt das System, welche Stücklistenkomponenten vertriebsrelevant sind?")

E[208] = dict(ref=[("S4605",7),("S46000",47)],
 A="Falsch. Kunden- und Materialdaten stehen in Kopf und Position.",
 B="Richtig. Versand- und Beschaffungsdaten; jede lieferbare Position braucht mindestens eine Einteilung.",
 C="Falsch. Eine Position kann mehrere Einteilungen haben.",
 D="Falsch. Gleicher Fehler: mehrere Einteilungen sind möglich.",
 frage="Was steuert der Einteilungstyp?")

E[209] = dict(ref=[("S46000",57),("S46000",58)],
 A="Richtig. Die Lieferung ist der zentrale Versandbeleg.",
 B="Falsch. Zuständig ist die Versandstelle.",
 C="Falsch. Lieferungen haben keine Einteilungen.",
 D="Richtig. Daten werden aus dem Auftrag übernommen.",
 frage="Welche Daten kommen in der Lieferung neu hinzu, die im Auftrag noch nicht standen?")

E[210] = dict(ref=[("S4605",36),("S46000",18)],
 A="Richtig. Das Werk muss als Auslieferungswerk einer Vertriebslinie zugeordnet werden.",
 B="Falsch. „Betriebswerk“ ist kein Vertriebsbegriff.",
 C="Falsch. Produktionswerk ist kein Vertriebs-Customizing.",
 frage="Welche weiteren Zuordnungen braucht ein Werk für den Versand?")

E[211] = dict(ref=[("S4605",198)],
 A="Richtig. Konsignationsretoure KR, Sonderbestand beim Kunden wird wieder aufgebaut, Gutschrift folgt.",
 B="Falsch. KBR ist keine Standard-Belegart für diesen Vorgang.",
 C="Falsch. Aufgebaut wird der Sonderbestand beim Kunden, nicht der Werksbestand.",
 frage="Welche vier Konsignationsvorgänge gibt es und welcher davon ist fakturarelevant?")

E[212] = dict(ref=[("S4605",106),("S4605",108)],
 A="Richtig. Die Verkaufsbelegart ist ein Kriterium.",
 B="Richtig. Die Positionsverwendung ist ein Kriterium.",
 C="Richtig. Die Positionstypengruppe aus dem Materialstamm ist ein Kriterium.",
 D="Richtig. Der Positionstyp der übergeordneten Position ist ein Kriterium.",
 E="Falsch. Untergeordnete Positionen spielen keine Rolle.",
 F="Falsch. Eine „Positionsgruppe“ gibt es hier nicht.",
 frage="Welche Positionstypen würden Sie für Haupt- und Naturalrabattposition erwarten?")

E[213] = dict(ref=[("S46000",163)],
 A="Falsch. Das ist eine transaktionale App.",
 B="Falsch. Hier werden Pläne gepflegt, aber nicht mit Istwerten verglichen.",
 C="Falsch. Diese App überwacht die Auftragserfüllung.",
 D="Richtig. Diese analytische App vergleicht Plan- und Istwerte.",
 hinweis="Das Buch nennt Vertriebspläne bei den analytischen Apps; den App-Namen Plan/Ist kennt es nicht wörtlich.",
 frage="Welche Kennzahlen würden Sie im Plan/Ist-Vergleich verfolgen?")

E[214] = dict(ref=[("S4605",185),("S4605",193)],
 A="Falsch. Die Positionstypenfindung ist ein eigenes Customizing.",
 B="Falsch. Stammdaten werden nicht in der Kopiersteuerung gepflegt.",
 C="Richtig. Kopierbedingungen werden in der Kopiersteuerung hinterlegt.",
 frage="Welche Prüfung führt eine typische Kopierbedingung auf Positionsebene durch?")

E[215] = dict(ref=[("S4605",348),("S4605",366),("S4605",372),("S4605",330)],
 A="Falsch. Bei Listung sind nur gelistete Produkte erlaubt.",
 B="Richtig. Naturalrabatt erzeugt Unterpositionen für das Rabattmaterial.",
 C="Richtig. Die Produktselektion erzeugt Unterpositionen für das Substitutionsmaterial.",
 D="Falsch. Beim WK1 erfolgt die Positionstypenfindung über die Positionsverwendung, nicht über die Positionstypengruppe.",
 E="Falsch. Ausschluss verbietet Materialien, er substituiert nichts.",
 F="Falsch. Bei der Dreingabe bekommt der Kunde dasselbe Produkt und zahlt für einen Teil der Menge nicht; ein zusätzliches anderes Produkt ist das nicht.",
 G="Richtig. Beim Ausschluss bleibt alles erlaubt, was nicht ausgeschlossen ist.",
 frage="Erklären Sie den Unterschied zwischen Dreingabe und Draufgabe.")

E[216] = dict(ref=[("S46001",36),("S4605",437)],
 A="Falsch. Das Werk allein reicht nicht.",
 B="Falsch. Die Versandstelle ist kein Kriterium der Lagernummernfindung.",
 C="Richtig. Die Lagernummer wird über Werk und Lagerort bestimmt.",
 D="Falsch. Der Vertriebsweg spielt hier keine Rolle.",
 hinweis="EWM wird in den Büchern nicht behandelt; die Zuordnung Werk/Lagerort zur Lagernummer ist allgemeines SAP-Wissen.",
 frage="Wann wird der Lagerort im Vertriebsprozess ermittelt?")

E[217] = dict(ref=[("S46001",38),("S46001",53)],
 A="Falsch. Die Materialart ist kein Element des Prüfumfangs.",
 B="Richtig. Reservierungen können als Bedarf berücksichtigt werden.",
 C="Falsch. Die Lieferpriorität spielt erst bei der Rückstandsbearbeitung eine Rolle, nicht im Prüfumfang.",
 D="Richtig. Bereits vorhandene Kundenaufträge sind Bedarfe, die der Prüfumfang einbeziehen kann.",
 E="Richtig. Bestellungen sind geplante Zugänge, die berücksichtigt werden können.",
 frage="Welche Zugänge und Bedarfe würden Sie für ein lagerhaltiges Handelsmaterial in den Prüfumfang aufnehmen?")

E[218] = dict(ref=[("S46000",163),("S46000",39)],
 A="Richtig. Die S/4HANA-Schicht verbindet Transaktion und Analyse in Echtzeit auf denselben Daten.",
 B="Falsch. Die ABAP-Schicht ist die Laufzeitumgebung, nicht das verbindende Konzept.",
 C="Falsch. Das klassische SAP ERP trennt operatives und analytisches Reporting stärker.",
 hinweis="Die Bezeichnung „S4/HANA-Schicht“ stammt aus dem Fragenkatalog; das Buch beschreibt nur das Prinzip der Echtzeitanalyse.",
 frage="Welchen Vorteil bringt Echtzeitanalyse auf operativen Daten für die Vertriebssteuerung?")

E[219] = dict(ref=[("S46000",57),("S46000",79)],
 A="Richtig. In EWM entsteht aus der Lieferung ein Auslieferungsauftrag, der die Kommissionierung steuert.",
 B="Falsch. Lageraufträge bündeln Lageraufgaben, sie sind nicht die Grundlage.",
 C="Falsch. Der Warenausgangsbeleg entsteht erst am Ende.",
 D="Falsch. Lageraufgaben werden erst aus dem Auslieferungsauftrag erzeugt.",
 hinweis="EWM wird in den Büchern nur am Rande behandelt; die Belegkette ist allgemeines SAP-Wissen.",
 frage="Welche Belege entstehen in EWM nacheinander bis zum Warenausgang?")

E[220] = dict(ref=[("S4605",86),("S4605",164)],
 A="Richtig. Die Aussage stimmt nicht: Zum Absagen ordnet man einen Absagegrund zu, keinen Auftragsgrund.",
 B="Richtig. Die Aussage stimmt nicht: Die Incoterms kommen vom Auftraggeber.",
 C="Richtig. Die Aussage stimmt nicht: Ein Geschäftspartner kann mehrere Rollen haben.",
 D="Falsch. Die Aussage stimmt: Ein Geschäftspartner hat genau einen Typ (Person, Organisation oder Gruppe).",
 hinweis="Gesucht sind die unzutreffenden Aussagen; „Richtig“ heißt hier: die Aussage ist falsch und muss markiert werden.",
 frage="Welche Wirkung hat ein Absagegrund auf die Folgebelege?")

E[221] = dict(ref=[("S46000",62)],
 A="Falsch. Ein Lagerauftrag bucht keinen Warenausgang.",
 B="Falsch. Lageraufträge lösen die Buchung nicht aus.",
 C="Richtig. Die EWM-Auslieferung löst die Warenausgangsbuchung in der Bestandsführung aus.",
 D="Falsch. Der Auslieferungsauftrag ist Grundlage der Kommissionierung, er bucht nicht.",
 hinweis="Die EWM-Belegkette ist allgemeines SAP-Wissen; das Buch beschreibt nur die Folgen der Warenausgangsbuchung.",
 frage="Welche Folgen hat die Warenausgangsbuchung in Bestand und Buchhaltung?")

E[222] = dict(ref=[("S4605",163),("S4605",164),("S4605",246)],
 A="Falsch. Die Aussage stimmt: Der Positionstyp steuert abweichende kaufmännische Daten auf Positionsebene.",
 B="Richtig. Die Aussage stimmt nicht: Das Wunschlieferdatum kann über die Verkaufsbelegart vorgeschlagen werden.",
 C="Falsch. Die Aussage stimmt: Aus dem Protokoll kann direkt in die passenden Bilder gesprungen werden.",
 D="Falsch. Die Aussage stimmt: Der Positionstyp steuert die Preisfindung.",
 E="Richtig. Die Aussage stimmt nicht: Sobald Folgebelege existieren, ist der Auftraggeber nicht mehr änderbar.",
 F="Richtig. Die Aussage stimmt nicht: Welche Felder geprüft werden, legt man im Schema selbst fest.",
 hinweis="Gesucht sind die unzutreffenden Aussagen; „Richtig“ heißt hier: die Aussage ist falsch und muss markiert werden.",
 frage="Wie wird das Unvollständigkeitsschema einer Verkaufsbelegart zugeordnet?")

E[223] = dict(ref=[("S4605",366),("S4605",367)],
 A="Falsch. Das ist keine Form des Naturalrabatts.",
 B="Richtig. Dreingabe: Ein Teil der bestellten Menge wird nicht berechnet.",
 C="Falsch. Das ist keine Form des Naturalrabatts.",
 D="Richtig. Draufgabe: Zusätzliche Ware wird kostenlos mitgeliefert.",
 frage="Wie erscheint eine Draufgabe im Kundenauftrag?")

E[224] = dict(ref=[("S46000",18),("S46001",36),("S46001",37)],
 A="Falsch. Gerade dann braucht man keine eigenen Stammdaten je Sparte; man arbeitet mit einer gemeinsamen Sparte.",
 B="Richtig. Werke, aus denen ausgeliefert wird, heißen Auslieferungswerke.",
 C="Richtig. Die Kunden-Material-Info hat Vorrang vor Kunden- und Materialstamm.",
 D="Falsch. Vorwärtsterminierung rechnet vom frühesten möglichen Termin aus, nicht vom Wunschtermin.",
 E="Richtig. In der Verkaufsbelegart lässt sich spartenübergreifendes Verkaufen steuern.",
 hinweis="Die spartenübergreifende Abwicklung ist allgemeines SAP-Customizing-Wissen.",
 frage="Wann greift das System auf Vorwärtsterminierung zurück?")

E[225] = dict(ref=[("S46000",57)],
 A="Falsch. Die Fakturierung folgt nach dem Versand.",
 B="Falsch. Verpacken ist ein späterer Schritt.",
 C="Richtig. Das Anlegen der Auslieferung ist der erste Schritt im Versand.",
 D="Falsch. Kommissionierung setzt eine Auslieferung voraus.",
 frage="Welche Schritte steuert die Auslieferung danach?")

E[226] = dict(ref=[("S46000",69),("S46000",138),("S46001",37)],
 A="Richtig. Sammelbearbeitung legt viele Fakturen in einem Lauf an.",
 B="Falsch. Die Transportdispositionsvorlaufzeit kommt aus der Route.",
 C="Richtig. Folgebelege können für ausgewählte Belege gesammelt angelegt werden.",
 D="Richtig. Das System bündelt oder trennt Folgebelege automatisch nach Splitkriterien.",
 E="Falsch. Anfragen und Angebote sind optional.",
 hinweis="Die Herkunft der Vorlaufzeiten (Route bzw. Versandstelle) ist allgemeines SAP-Wissen.",
 frage="Welche Zeiten werden von der Route und welche von der Versandstelle bestimmt?")

E[227] = dict(ref=[("S4605",197),("S4605",224)],
 A="Falsch. Konsignationsware bleibt Eigentum des Lieferanten, bis sie entnommen wird.",
 B="Falsch. Die Beschickung ist nicht fakturarelevant.",
 C="Richtig. Die Entnahme läuft mit Lieferung, Warenausgang und Rechnung.",
 frage="Warum ist die Konsignationsbeschickung nicht fakturarelevant?")

E[228] = dict(ref=[("S4605",339),("S4605",363)],
 A="Falsch. Diesen Begriff gibt es nicht.",
 B="Falsch. Ausschluss ist eine eigene Funktion, keine Technik der Materialfindung.",
 C="Richtig. Die Materialfindung nutzt die Konditionstechnik.",
 frage="Aus welchen Elementen besteht die Konditionstechnik?")

E[229] = dict(ref=[("S46000",156),("S46000",38)],
 A="Richtig. Die Materialart DIEN liefert passende Vorschläge für Dienstleistungen.",
 B="Richtig. Ein Storno erzeugt einen eigenen Stornobeleg mit Gegenbuchung.",
 C="Falsch. Anforderungen haben in der Regel eine Fakturasperre und werden erst nach Freigabe fakturiert.",
 D="Falsch. Die Gutschrift entsteht erst später mit Bezug auf die Retoure.",
 E="Richtig. Aus einem Datenpunkt kann direkt in die passende App gesprungen werden.",
 hinweis="Materialart DIEN und Fakturastorno sind allgemeines SAP-Wissen.",
 frage="Warum tragen Gut- und Lastschriftsanforderungen meist eine Fakturasperre?")

E[230] = dict(ref=[("S4605",132),("S4605",164)],
 A="Falsch. Die Positionsverwendung dient der Positionstypenfindung.",
 B="Richtig. Das Dispositionsmerkmal aus dem Materialstamm wird verwendet.",
 C="Falsch. Die Positionstypengruppe dient der Positionstypenfindung.",
 D="Richtig. Der Positionstyp ist ein Kriterium.",
 frage="Welche Einteilungstypen erwarten Sie für lagerhaltige Ware mit Disposition?")

E[231] = dict(ref=[("S4605",276),("S4605",329)],
 A="Richtig. Lieferungen erfolgen über Kontraktabrufe.",
 B="Richtig. Ein Kontrakt hat keine Einteilungen und damit keine Liefermengen.",
 C="Falsch. Feste Termine und Mengen hat der Lieferplan.",
 frage="Worin unterscheidet sich ein Mengenkontrakt von einem Lieferplan?")

E[232] = dict(ref=[("S4605",333),("S4605",363)],
 A="Richtig. Bei manueller Substitution wählt der Anwender aus einer Liste.",
 B="Falsch. Eine teilautomatische Strategie gibt es nicht.",
 C="Richtig. Bei automatischer Substitution ersetzt das System selbst.",
 frage="Welche Substitutionsgründe gehören zur manuellen und welche zur automatischen Produktselektion?")

E[233] = dict(ref=[("S4605",363)],
 A="Falsch. Es gibt nicht drei.",
 B="Falsch. Es gibt nicht nur eine.",
 C="Richtig. Manuelle und automatische Substitution.",
 D="Falsch. Es gibt zwei festgelegte Strategien.",
 frage="Wann bietet sich manuelle Substitution an?")

E[234] = dict(ref=[("S4605",171),("S4605",194)],
 A="Richtig. Der Belegfluss zeigt Mengen und Werte je Position.",
 B="Falsch. Richtung vertauscht: Es geht vom Quell- zum Zielbeleg.",
 C="Richtig. Er zeigt, was vom Quell- in den Zielbeleg übernommen wurde.",
 frage="Wo finden Sie den Belegfluss in den Fiori-Apps?")

E[235] = dict(ref=[("S4605",295),("S4605",296)],
 A="Richtig. Ein Sortimentsbaustein oder eine Produkthierarchie kann zugeordnet werden.",
 B="Richtig. Beide gemeinsam sind ebenfalls möglich.",
 C="Falsch. Es gibt keinen Zwang, beides zuzuordnen.",
 D="Falsch. Die Formulierung „nur eine Produkthierarchie“ schränkt unzulässig ein.",
 frage="Wie wirkt sich ein Sortimentsbaustein beim Kontraktabruf aus?")

E[236] = dict(ref=[("S4605",274),("S4605",275)],
 A="Richtig. Ein Lieferplan hat feste Termine und Mengen in seinen Einteilungen.",
 B="Falsch. Abrufe braucht der Kontrakt, nicht der Lieferplan.",
 C="Falsch. Der Lieferplan zeigt auch gelieferte Mengen.",
 frage="Wann wählen Sie einen Lieferplan statt eines Kontrakts?")

E[237] = dict(ref=[("S46000",69),("S46000",58),("S46000",93),("S46000",79)],
 A="Richtig. Beim Sichern der Faktura entstehen die Belege fürs Rechnungswesen automatisch.",
 B="Falsch. Eine Lieferung kann mehrere Aufträge bündeln.",
 C="Richtig. Jede Einteilung kann zur Lieferposition werden.",
 D="Richtig. Kunden und Lieferanten werden als Geschäftspartner geführt.",
 E="Falsch. Lageraufgaben werden in Lageraufträgen gebündelt, nicht in Ressourcen.",
 frage="Unter welchen Bedingungen fasst das System mehrere Aufträge in einer Lieferung zusammen?")

E[238] = dict(ref=[("S46000",94),("S46000",95),("S46001",36)],
 A="Falsch. Allgemeine Daten gelten für den gesamten Mandanten, nicht je Bewertungskreis.",
 B="Falsch. Die Kunden-Material-Info hat immer Vorrang, nicht nur wenn sonst nichts gefunden wird.",
 C="Falsch. Preise lassen sich auch manuell erfassen oder ändern.",
 D="Richtig. Geschäftspartner werden über Rollen mit anderen Komponenten verbunden.",
 E="Richtig. Eine Rolle steht für einen Geschäftskontext, z. B. Kunde oder Lieferant.",
 frage="Welche Geschäftspartnerrollen braucht ein Kunde im Vertrieb mindestens?")

E[239] = dict(ref=[("S4605",164),("S4605",194),("S4605",224),("S4605",246),("S4605",272)],
 A="Richtig. Die Aussage stimmt nicht: Beim Sofortauftrag erhält der Kunde keine Rechnung, das gibt es nur beim Barverkauf.",
 B="Richtig. Die Aussage stimmt nicht: Einteilungstypen gibt es auch ohne Auslieferung, z. B. bei Leistungspositionen.",
 C="Richtig. Die Aussage stimmt nicht: Kopieren mit Bezug setzt eine passende Kopiersteuerung voraus.",
 D="Falsch. Die Aussage stimmt: Eigene Mitarbeiter können Rollen der Partnerart Personal übernehmen.",
 E="Falsch. Die Aussage stimmt: Ein Einteilungstyp hängt immer an einem Positionstyp.",
 F="Falsch. Die Aussage stimmt: Über Dialog Unvollständigkeit in der Belegart steuert man, ob unvollständige Belege gesichert werden dürfen.",
 hinweis="Gesucht sind die unzutreffenden Aussagen; „Richtig“ heißt hier: die Aussage ist falsch und muss markiert werden. Die Excel markiert hier die zutreffenden Aussagen; der Lösungsschlüssel wurde im Konverter nach dem Buch korrigiert.",
 frage="Wann ist eine Kopiersteuerung zwischen zwei Verkaufsbelegarten nötig?")

E[240] = dict(ref=[("S4605",249),("S4605",250)],
 A="Falsch. Der Warenempfänger erhält die Ware.",
 B="Falsch. Der Auftraggeber erteilt den Auftrag.",
 C="Richtig. Der Rechnungsempfänger erhält die Rechnung.",
 D="Falsch. Der Regulierer bezahlt die Rechnung.",
 frage="Welche vier Pflichtpartnerrollen gibt es im Verkauf?")

E[241] = dict(ref=[("S4605",132),("S46001",33)],
 A="Falsch. Zuerst entsteht der Kundeneinzelbedarf, erst dieser geht an die Disposition.",
 B="Richtig. Kundenauftrag, Kundeneinzelbedarf, Disposition, Planauftrag, Fertigungsauftrag, Rückmeldung der Bestätigung.",
 hinweis="Die Kundeneinzelfertigung wird in den Büchern nicht im Detail behandelt; die Reihenfolge ist allgemeines SAP-Wissen.",
 frage="Wodurch wird im Kundenauftrag die Kundeneinzelfertigung ausgelöst?")

E[242] = dict(ref=[("S4605",294),("S4605",295)],
 A="Falsch. Feste Termine und Mengen hat ein Lieferplan.",
 B="Richtig. Lieferungen erfolgen über Abrufe gegen den Wertkontrakt.",
 C="Falsch. Er lässt sich über Sortimentsbaustein oder Produkthierarchie einschränken.",
 D="Richtig. Der Kunde verpflichtet sich auf einen Zielwert im Zeitraum.",
 frage="Wie wird der Abrufwert gegen den Zielwert fortgeschrieben?")

E[243] = dict(ref=[("S46001",77),("S46001",83)],
 A="Falsch. Ein Segment ist nur ein Teil der Variante.",
 B="Richtig. Die BOP-Variante bündelt diese Einstellungen.",
 C="Falsch. Der Lauf führt eine Variante aus.",
 frage="Welche Bestätigungsstrategien kann ein BOP-Segment verwenden?")

E[244] = dict(ref=[("S4605",31),("S46000",7),("S46000",15)],
 A="Richtig. Die Aussage stimmt nicht: Ein Beleg gehört zu genau einem Vertriebsbereich.",
 B="Richtig. Die Aussage stimmt so nicht: Ob personalisiert werden darf, hängt von der Berechtigung ab.",
 C="Falsch. Die Aussage stimmt: Der Buchungskreis ist die kleinste Einheit mit eigener vollständiger Buchhaltung.",
 hinweis="Gesucht sind die unzutreffenden Aussagen; „Richtig“ heißt hier: die Aussage ist falsch und muss markiert werden.",
 frage="Wie viele Buchungskreise kann eine Verkaufsorganisation haben?")

# ---- Ergänzungen (tools/ergaenzungen.py, Liste SD allgemein 2) ----

E[245] = dict(ref=[("S46000",57),("S46000",79)],
 A="Falsch. EWM arbeitet mit der Auslieferung, nicht mit dem Kundenauftrag; die Kommissioniermenge kommt aus der Lieferung.",
 B="Falsch. Lageraufgaben werden bei der Kommissionierung bestätigt; erst danach wird der Warenausgang gebucht. Die Buchung bestätigt sie nicht nachträglich.",
 C="Falsch. Gebündelt werden Lageraufgaben in Lageraufträgen; die Lageraufträge sind die Arbeitspakete für die Lagerressourcen.",
 D="Richtig. Ist die Auslieferung kommissionierrelevant, gehen ihre Daten an EWM, und dort entsteht ein Auslieferungsauftrag.",
 hinweis="EWM wird in den Büchern nur am Rande behandelt; die Belegkette Lieferung → Auslieferungsauftrag → Lageraufgaben/Lageraufträge ist allgemeines SAP-Wissen.",
 frage="In welcher Reihenfolge entstehen Auslieferungsauftrag, Lageraufgaben und Lageraufträge in EWM?")

E[246] = dict(ref=[("S46000",57),("S46000",79)],
 A="Richtig. Zur kommissionierrelevanten Lieferung aus SAP S/4HANA wird in EWM ein Auslieferungsauftrag angelegt.",
 B="Falsch. Die Aussage stimmt: Grundlage in EWM ist der Auslieferungsauftrag zur Lieferung.",
 hinweis="EWM wird in den Büchern nur am Rande behandelt (allgemeines SAP-Wissen).",
 frage="Aus welchem Beleg in SAP S/4HANA entsteht der EWM-Auslieferungsauftrag?")

E[247] = dict(ref=[("S46000",57),("S46000",79)],
 A="Richtig. Der Auslieferungsauftrag bündelt in EWM alle Daten, die zum Anstoßen und Überwachen der Auslieferung nötig sind.",
 B="Falsch. Die Aussage stimmt: Der Auslieferungsauftrag ist in EWM der zentrale Beleg für den gesamten Auslieferungsprozess.",
 hinweis="EWM wird in den Büchern nur am Rande behandelt (allgemeines SAP-Wissen).",
 frage="Welche Folgebelege erzeugt EWM aus dem Auslieferungsauftrag?")

E[248] = dict(ref=[("S46000",121)],
 A="Richtig. In den meisten Verkaufsbelegen ermittelt das System Preise, Steuern und Rabatte automatisch über die Konditionstechnik.",
 B="Falsch. Die Aussage stimmt; je nach Einstellung und Berechtigung lassen sich die Werte zusätzlich manuell ändern.",
 hinweis="Achtung Wortlaut: „in den meisten Verkaufsbelegen“ stimmt, „generell“ oder „immer“ wäre falsch.",
 frage="Woher nimmt die automatische Preisfindung ihre Werte?")

E[249] = dict(ref=[("S46000",41),("S4605",21),("S4605",395)],
 A="Falsch. Laut Lösungsschlüssel stimmt die Aussage so nicht: Die Versandstelle wird nicht für den Auftrag als Ganzes ermittelt, sondern je lieferrelevanter Position.",
 B="Richtig. Die Versandstelle wird automatisch ermittelt, aber auf Positionsebene (aus Versandbedingung, Ladegruppe und Auslieferungswerk), nicht einmal je Kundenauftrag.",
 hinweis="Fangfrage über die Belegebene: Werk, Versandstelle und Route stehen in der Position. Der Lösungsschlüssel der Liste wurde unverändert übernommen.",
 frage="Warum kann ein Kundenauftrag Positionen mit unterschiedlichen Versandstellen haben?")

E[250] = dict(ref=[("S4605",21),("S4605",395)],
 A="Richtig. Die Route wird wie die Versandstelle je lieferrelevanter Position automatisch ermittelt.",
 B="Falsch. Die Aussage stimmt: Die Routenfindung läuft automatisch auf Positionsebene.",
 hinweis="Die Routenfindung wird in den Büchern nicht im Detail erklärt (allgemeines SAP-Wissen).",
 frage="Welche Kriterien nutzt die Routenfindung?")

E[251] = dict(ref=[("S46001",37),("S4605",21)],
 A="Richtig. Richtzeit und Ladezeit hängen an der Versandstelle, Transportdispositionsvorlaufzeit und Transitzeit an der Route; ohne beide fehlen der Terminierung die Zeiten.",
 B="Falsch. Die Aussage stimmt: Erst mit Versandstelle und Route je Position stehen die Zeitbausteine für die Terminierung fest.",
 hinweis="Die Zeitbausteine werden im Buch nur im Zusammenhang mit der ATP-Prüfung erwähnt (allgemeines SAP-Wissen).",
 frage="Welcher Zeitbaustein kommt von der Versandstelle, welcher von der Route?")
