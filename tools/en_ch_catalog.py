# -*- coding: utf-8 -*-
"""catalog.json に Schweiz / Englisch の教科と学年を足す（content/ch/english にある学年だけ）。何度実行しても同じ結果"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "content", "catalog.json")
SUBJ = {"country": "ch", "slug": "english", "name": "Englisch",
        "intro": "Jedes Thema mit kurzer Erklärung, 100 Aufgaben mit sofortiger Rückmeldung und Arbeitsblättern zum Ausdrucken – von der 3. Klasse bis zur Matura.\nArbeitsblätter Englisch mit Lösungen von der 3. Klasse bis zum Gymnasium: Zu jedem Thema gibt es eine kurze Erklärung auf Deutsch, 100 Multiple-Choice-Aufgaben zu Grammatik, Wortschatz, Leseverstehen und Kommunikation mit sofortiger Auswertung und Arbeitsblätter im A4-Format zum Ausdrucken. Die Themen folgen dem Lehrplan 21 (Englisch als erste Fremdsprache ab der 3. Klasse) und dem Rahmenlehrplan für die Gymnasialen Maturitätsschulen (EDK 2024) – zum Üben im Unterricht, zum Wiederholen zu Hause und zur Vorbereitung auf Prüfungen und die Matura.",
        "sort": 3}
INTRO = {
    "klasse-3": "Englisch 3. Klasse: die ersten Wörter und Sätze – sich begrüssen und vorstellen, Zahlen und Wochentage, Farben, Kleidung, Tiere, Familie, Schule, Essen und Wetter. Viele Bilder und kurze Aufgaben.",
    "klasse-4": "Englisch 4. Klasse: Zahlen bis 100, die Uhrzeit, I am / you are, have got und can, Haus, Hobbys, Stadt und Einkaufen sowie erste kurze Lesetexte.",
    "klasse-5": "Englisch 5. Klasse: to be, have got, Plural, a/an, Possessivbegleiter, Simple Present mit Fragen und Verneinung, can, Fragewörter, Präpositionen, Uhrzeit, Datum, Wortschatz, Lesen und Alltagsdialoge.",
    "klasse-6": "Englisch 6. Klasse: Present Progressive, Simple Past (be, regelmässige und unregelmässige Verben, did), some/any, Steigerung, will und going to, Pronomen, Wortschatz, Lesen und Dialoge.",
    "klasse-7": "Englisch 7. Klasse: Present Perfect mit since und for, Present Perfect oder Simple Past, Past Progressive, if-Sätze Typ 1, Adverbien, Relativsätze, Modalverben, Wortschatz, Lesen und Gespräche.",
    "klasse-8": "Englisch 8. Klasse: Present Perfect Progressive, Past Perfect, Passiv, if-Sätze Typ 2, indirekte Rede, Gerundium und Infinitiv, Question Tags, falsche Freunde, Wortschatz, Lesen und Sprachmittlung.",
    "klasse-9": "Englisch 9. Klasse: if-Sätze Typ 3, Passiv in allen Zeitformen, indirekte Fragen, Partizipien, Verbindungswörter, Phrasal Verbs, Wortbildung, Wortschatz, Lesen und formelle E-Mails.",
    "gymnasium-1": "Englisch im 1. Gymnasialjahr: alle Zeitformen im Überblick, Modalverben in der Vergangenheit, I wish und if only, Bedingungssätze, Kollokationen, typische Fehler, Lesen und formelle Sprache.",
    "gymnasium-2": "Englisch im 2. Gymnasialjahr: Future Perfect und Future Progressive, gemischte Bedingungssätze, It’s time und had better, Berichtsverben, Globalisierung und Verbindungswörter für die Erörterung.",
    "gymnasium-3": "Englisch im 3. Gymnasialjahr: Inversion, Cleft Sentences, Passiv mit Berichtsverben, Wortschatz Wirtschaft und Arbeitswelt, anspruchsvolle Lesetexte und formelle Texte.",
    "gymnasium-4": "Englisch im Maturajahr: Zeitformen und Bedingungssätze, Satzbau und Stil, indirekte Rede und Passiv, Wortschatz, typische Fehler und Textproduktion für die Matura.",
}
c = json.load(open(P, encoding="utf-8"))
if not any(s["country"] == "ch" and s["slug"] == "english" for s in c["subjects"]):
    c["subjects"].append(SUBJ)
else:
    c["subjects"] = [SUBJ if (s["country"] == "ch" and s["slug"] == "english") else s for s in c["subjects"]]
have = {g["slug"] for g in c["grades"] if g["country"] == "ch" and g["subject"] == "english"}
ref = {g["slug"]: g for g in c["grades"] if g["country"] == "ch" and g["subject"] == "mathematik"}
base = os.path.join(HERE, "..", "content", "ch", "english")
for slug, intro in INTRO.items():
    if slug not in have and os.path.isdir(os.path.join(base, slug)):
        c["grades"].append({"country": "ch", "subject": "english", "slug": slug, "name": ref[slug]["name"], "intro": intro, "sort": ref[slug]["sort"]})
with open(P, "w", encoding="utf-8") as f:
    f.write(json.dumps(c, ensure_ascii=False, indent=1) + "\n")
print("ok", sorted({g["slug"] for g in c["grades"] if g["country"] == "ch" and g["subject"] == "english"}))
