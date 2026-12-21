# -*- coding: utf-8 -*-
"""Österreich: catalog.json の教科と学年を content/at から作り直す（教科を足したら実行）。  python3 tools/at_catalog.py"""
import glob
import json
import os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
import at_common as A

SUBJ = {
    "deutsch": ("Deutsch", 0,
                "Deutsch-Arbeitsblätter mit Lösungen von der 1. Klasse Volksschule bis zur Matura: Rechtschreibung, Grammatik, Zeichensetzung, Wortschatz, Lesen und Literatur, Schreiben sowie Sprechen und Zuhören. Zu jedem Thema eine kurze Erklärung, 100 Übungsaufgaben mit sofortiger Rückmeldung und ein Arbeitsblatt zum Ausdrucken (A4). Passend zu den österreichischen Lehrplänen für Deutsch und zur standardisierten Reifeprüfung."),
    "mathematik": ("Mathematik", 1,
                   "Mathematik-Arbeitsblätter mit Lösungen von der 1. Klasse Volksschule bis zur 8. Klasse AHS: zu jedem Thema eine kurze Erklärung, 100 Übungsaufgaben mit sofortiger Rückmeldung und ein Arbeitsblatt zum Ausdrucken (A4). Passend zum Lehrplan der Volksschule, zum Lehrplan der Mittelschule und AHS-Unterstufe (2023) und zu den Grundkompetenzen der standardisierten Reifeprüfung."),
    "science": ("Naturwissenschaften", 2,
                "Arbeitsblätter für Sachunterricht (Volksschule), Biologie und Umweltbildung, Physik und Chemie (Mittelschule und AHS) mit Lösungen: zu jedem Thema eine kurze Erklärung, 100 Übungsaufgaben online mit sofortiger Rückmeldung und ein Arbeitsblatt zum Ausdrucken (A4). Passend zu den österreichischen Lehrplänen von der Volksschule bis zur AHS-Oberstufe."),
    "english": ("Englisch", 3,
                "Englisch-Arbeitsblätter mit Lösungen von der Volksschule bis zur Matura: zu jedem Thema eine kurze Erklärung auf Deutsch, 100 Übungsaufgaben zu Grammatik, Wortschatz, Leseverstehen und Kommunikation mit sofortiger Rückmeldung und ein Arbeitsblatt zum Ausdrucken (A4). Passend zu den österreichischen Lehrplänen für Englisch (Lebende Fremdsprache) und zur standardisierten Reifeprüfung."),
    "informatik": ("Informatik", 4,
                   "Arbeitsblätter mit Lösungen für Digitale Grundbildung (Mittelschule und AHS-Unterstufe) und Informatik (AHS-Oberstufe): zu jedem Thema eine kurze Erklärung, 100 Übungsaufgaben mit sofortiger Rückmeldung und ein Arbeitsblatt zum Ausdrucken (A4). Algorithmen und Programmieren mit Python, Codierung, Netzwerke, Datenbanken, Datenschutz und Sicherheit."),
}
LP = {"deutsch": ("Deutsch %s nach dem Lehrplan der Volksschule", "Deutsch %s nach dem Lehrplan der Sekundarstufe I", "Deutsch %s nach dem Lehrplan der AHS-Oberstufe"),
      "mathematik": ("Mathematik %s nach dem Lehrplan der Volksschule", "Mathematik %s nach dem Lehrplan der Sekundarstufe I", "Mathematik %s nach dem Lehrplan der AHS-Oberstufe"),
      "science": ("Sachunterricht %s nach dem Lehrplan der Volksschule", "Biologie, Physik und Chemie %s nach dem Lehrplan der Sekundarstufe I", "Biologie, Chemie und Physik %s nach dem Lehrplan der AHS-Oberstufe"),
      "english": ("Englisch %s nach dem Lehrplan der Volksschule", "Englisch %s nach dem Lehrplan der Sekundarstufe I", "Englisch %s nach dem Lehrplan der AHS-Oberstufe"),
      "informatik": ("Informatik %s", "Digitale Grundbildung %s nach dem Lehrplan der Sekundarstufe I", "Informatik %s nach dem Lehrplan der AHS-Oberstufe")}


def main():
    p = os.path.join(ROOT, "content", "catalog.json")
    c = json.load(open(p))
    have = [s for s in SUBJ if glob.glob(os.path.join(ROOT, "content", "at", s, "*", "*.json"))]
    c["subjects"] = [x for x in c["subjects"] if not (x["country"] == "at" and x["slug"] in SUBJ)]
    c["grades"] = [x for x in c["grades"] if not (x["country"] == "at" and x.get("subject") in SUBJ)]
    for s in have:
        name, sort, intro = SUBJ[s]
        c["subjects"].append({"country": "at", "slug": s, "name": name, "intro": intro, "sort": sort})
        for n in range(1, 13):
            fs = glob.glob(os.path.join(ROOT, "content", "at", s, "schulstufe-%d" % n, "*.json"))
            if not fs:
                continue
            us = sorted((json.load(open(f)) for f in fs), key=lambda u: u["sort"])
            lp = LP[s][0 if n <= 4 else 1 if n <= 8 else 2] % A.GNAME[n]
            intro = "%s: %s. Zu jedem Thema 100 Übungsaufgaben mit Lösungen zum Ausdrucken.%s" % (
                lp, ", ".join(u["short_title"] for u in us), " Mit Vorbereitung auf die Matura." if n == 12 else "")
            c["grades"].append({"country": "at", "subject": s, "slug": "schulstufe-%d" % n, "name": A.GNAME[n], "intro": intro, "sort": n})
    json.dump(c, open(p, "w"), ensure_ascii=False, indent=1)
    print("at:", have)


if __name__ == "__main__":
    main()
