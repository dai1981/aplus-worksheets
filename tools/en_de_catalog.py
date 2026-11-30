# -*- coding: utf-8 -*-
"""catalog.json に Deutschland / Englisch の教科と学年を足す（content/de/english にある学年だけ）。何度実行しても同じ結果"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "content", "catalog.json")
SUBJ = {"country": "de", "slug": "english", "name": "Englisch",
        "intro": "Kurze Erklärung, 100 Aufgaben mit sofortiger Korrektur und Arbeitsblatt zum Drucken, Klasse 3 bis 13.\nEnglisch-Arbeitsblätter für die Grundschule (Klasse 3–4) und die weiterführende Schule bis zum Abitur (Klasse 5–13) mit Lösungen: zu jedem Thema eine kurze Erklärung auf Deutsch, 100 Übungsaufgaben zu Grammatik, Wortschatz, Leseverstehen und Alltagsgesprächen mit sofortiger Rückmeldung und ein Arbeitsblatt zum Ausdrucken (A4). Passend zu den KMK-Bildungsstandards für den Mittleren Schulabschluss und die Allgemeine Hochschulreife.",
        "sort": 3}
INTRO = {
    3: "Englisch Klasse 3: die ersten Wörter und Sätze – sich vorstellen, Zahlen, Farben, Tiere, Familie, Essen und Kleidung. Mit Bildern und sehr kurzen Aufgaben.",
    4: "Englisch Klasse 4: Zahlen bis 100, Uhrzeit, Haus, Hobbys, Einkaufen und erste Sätze im Simple Present – Ziel ist das Niveau A1 am Ende der Grundschule.",
    5: "Englisch Klasse 5: to be, have got, Plural, Simple Present mit Fragen und Verneinung, can, Fragewörter, Präpositionen, Uhrzeit sowie Wortschatz, Lesen und Alltagsgespräche.",
    6: "Englisch Klasse 6: Present Progressive, Simple Past (regelmäßig und unregelmäßig), some und any, much und many, Steigerung der Adjektive, going to und will sowie Lesen und Dialoge.",
    7: "Englisch Klasse 7: Present Perfect mit since und for, Past Progressive, if-Sätze Typ 1, Adverbien, Relativsätze, Modalverben und ihre Ersatzformen sowie Lesen und Wegbeschreibungen.",
    8: "Englisch Klasse 8: Present Perfect Progressive, Past Perfect, Passiv, if-Sätze Typ 2, indirekte Rede, Gerundium, Question Tags, falsche Freunde und Leseverstehen.",
    9: "Englisch Klasse 9: if-Sätze Typ 3, Passiv in allen Zeiten, indirekte Rede mit Zeitverschiebung, indirekte Fragen und Aufforderungen, Verbindungswörter, Phrasal Verbs und längere Texte.",
    10: "Englisch Klasse 10: alle Zeitformen im Überblick, Wortbildung, Kollokationen, typische Fehler, formelle E-Mails, Umwelt und Gesellschaft sowie Leseverstehen – Vorbereitung auf den Mittleren Schulabschluss.",
    11: "Englisch Klasse 11 (Einführungsphase): Future Perfect und Future Progressive, gemischte Bedingungssätze, It’s time und I’d rather, Berichtsverben, Globalisierung und Migration sowie Verbindungswörter für die Erörterung.",
    12: "Englisch Klasse 12: Inversion, Cleft Sentences, Passiv mit Berichtsverben, Wirtschaft und Arbeitswelt, anspruchsvolle Texte auf Abiturniveau sowie Sprachmittlung und formelle Texte.",
    13: "Englisch Klasse 13: Wiederholung fürs Abitur – Zeitformen und Bedingungssätze, Satzbau und Stil, indirekte Rede und Passiv, Abiturwortschatz, typische Fehler und Sprachmittlung.",
}
c = json.load(open(P, encoding="utf-8"))
c["subjects"] = [s for s in c["subjects"] if not (s["country"] == "de" and s["slug"] == "english")] + [SUBJ] if not any(s["country"] == "de" and s["slug"] == "english" for s in c["subjects"]) else [SUBJ if (s["country"] == "de" and s["slug"] == "english") else s for s in c["subjects"]]
have = {g["slug"] for g in c["grades"] if g["country"] == "de" and g["subject"] == "english"}
base = os.path.join(HERE, "..", "content", "de", "english")
for n in range(3, 14):
    slug = "klasse-%d" % n
    if slug not in have and os.path.isdir(os.path.join(base, slug)):
        c["grades"].append({"country": "de", "subject": "english", "slug": slug, "name": "Klasse %d" % n, "intro": INTRO[n], "sort": n})
with open(P, "w", encoding="utf-8") as f:
    f.write(json.dumps(c, ensure_ascii=False, indent=1) + "\n")
print("ok", sorted(have | {g["slug"] for g in c["grades"] if g["country"] == "de" and g["subject"] == "english"}))
