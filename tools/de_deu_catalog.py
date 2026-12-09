# -*- coding: utf-8 -*-
"""catalog.json に Deutschland / Deutsch の教科と学年を足す（content/de/deutsch にある学年だけ）。何度実行しても同じ結果"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "content", "catalog.json")
SUBJ = {"country": "de", "slug": "deutsch", "name": "Deutsch",
        "intro": "Kurze Erklärung, 100 Aufgaben mit sofortiger Korrektur und Arbeitsblatt zum Drucken, Klasse 1 bis 13.\nDeutsch-Arbeitsblätter mit Lösungen von der Grundschule bis zum Abitur: Rechtschreibung, Grammatik, Zeichensetzung, Wortschatz, Lesen und Literatur, Schreiben sowie Sprechen und Zuhören. Zu jedem Thema eine kurze Erklärung, 100 Übungsaufgaben mit sofortiger Rückmeldung und ein Arbeitsblatt zum Ausdrucken (A4). Passend zu den KMK-Bildungsstandards im Fach Deutsch.",
        "sort": 0}
INTRO = {
    1: "Deutsch Klasse 1: Anlaute und Endlaute, Selbstlaute und Mitlaute, Silben, das ABC, Nomen mit Begleiter, Satzzeichen und Reimwörter – mit Bildern und sehr kurzen Aufgaben.",
    2: "Deutsch Klasse 2: ABC und Wörterbuch, Einzahl und Mehrzahl, Nomen, Verben und Adjektive, zusammengesetzte Nomen, Gegenteile, Wortfamilien, Satzarten und Wörter mit ck und tz.",
    3: "Deutsch Klasse 3: Wortarten, Personalpronomen, Präsens, Präteritum und Perfekt, Steigerung, wörtliche Rede, Subjekt und Prädikat, doppelte Mitlaute, ie und Dehnungs-h sowie Wortfelder.",
    4: "Deutsch Klasse 4: die vier Fälle, Zeitformen, Satzglieder, s-Laute, Ableiten und Verlängern, das und dass, Vorsilben und Nachsilben sowie Märchen und Fabeln.",
    5: "Deutsch Klasse 5: Wortarten im Überblick, Kasus und Präpositionen, die sechs Zeitformen, Adverbiale, Kommasetzung, Groß- und Kleinschreibung, Gedichte sowie Bericht und Beschreibung.",
    6: "Deutsch Klasse 6: Aktiv und Passiv, Attribute, Haupt- und Nebensätze, Relativsätze, Fremdwörter sowie Vergleich und Metapher.",
    7: "Deutsch Klasse 7: Konjunktiv II, Adverbialsätze, Komma bei Infinitivgruppen und Appositionen, Erzählperspektive, Stilmittel, Balladen und Argumentieren.",
    8: "Deutsch Klasse 8: Konjunktiv I und indirekte Rede, Passiv in allen Zeitformen, Kurzgeschichte und Novelle, Metrum, Rhetorik, Erörtern, Erzähltechniken und Zeitungstexte.",
    9: "Deutsch Klasse 9: Sprachvarietäten, Drama, Literaturepochen von Barock bis Klassik, Kommasetzung im Überblick, Bewerbung und Lebenslauf sowie Zitieren.",
    10: "Deutsch Klasse 10: Literaturepochen von der Romantik bis zur Nachkriegszeit, Kommunikationsmodelle, Sprachwandel, Gedichte analysieren, Rhetorik und Sachtexte – Vorbereitung auf den Mittleren Schulabschluss.",
    11: "Deutsch Klasse 11 (Einführungsphase): Aufklärung, Sturm und Drang und Klassik, Erzähltexte und Argumentationen analysieren, Sprache und Denken sowie Dramen analysieren.",
    12: "Deutsch Klasse 12: Romantik, Realismus und Moderne, Gedichte im Epochenvergleich, Spracherwerb, Gesprächsanalyse sowie Sprachwandel und Sprachkritik.",
    13: "Deutsch Klasse 13: Operatoren im Abitur, Interpretieren und Erörtern, Literatur nach 1945, Redeanalyse sowie Sprache, Medien und Gesellschaft – Vorbereitung auf das Abitur.",
}
c = json.load(open(P, encoding="utf-8"))
if any(s["country"] == "de" and s["slug"] == "deutsch" for s in c["subjects"]):
    c["subjects"] = [SUBJ if (s["country"] == "de" and s["slug"] == "deutsch") else s for s in c["subjects"]]
else:
    c["subjects"].append(SUBJ)
have = {g["slug"] for g in c["grades"] if g["country"] == "de" and g["subject"] == "deutsch"}
base = os.path.join(HERE, "..", "content", "de", "deutsch")
for n in range(1, 14):
    slug = "klasse-%d" % n
    if slug not in have and os.path.isdir(os.path.join(base, slug)):
        c["grades"].append({"country": "de", "subject": "deutsch", "slug": slug, "name": "Klasse %d" % n, "intro": INTRO[n], "sort": n})
with open(P, "w", encoding="utf-8") as f:
    f.write(json.dumps(c, ensure_ascii=False, indent=1) + "\n")
print("ok")
