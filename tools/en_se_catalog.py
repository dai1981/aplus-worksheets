# -*- coding: utf-8 -*-
"""catalog.json に Sverige / Engelska の教科と学年を足す（content/pl/english にある学年だけ）。何度実行しても同じ結果"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "content", "catalog.json")
SUBJ = {"country": "se", "slug": "english", "name": "Engelska",
        "intro": "Gratis arbetsblad i engelska från årskurs 1 till gymnasiet: kort genomgång på svenska, 100 övningsuppgifter som rättas direkt och ett A4-arbetsblad med facit för varje område.\nGratis arbetsblad i engelska för grundskolan (årskurs 1–9) och gymnasiet (Engelska nivå 1–3): grammatik, ordförråd, läsförståelse, samtal och skrivande, med en kort genomgång på svenska, 100 flervalsuppgifter som rättas direkt och ett A4-arbetsblad att skriva ut. Områdena följer kursplanen i engelska (Lgr22) och ämnesplanen för gymnasieskolan (Gy25), hjälper inför de nationella proven i årskurs 6 och 9 och tar särskilt upp typiska fel för svensktalande, som since och for, omvänd ordföljd efter tidsuttryck och falska vänner.",
        "sort": 3}
G = [("arskurs-1", "Årskurs 1", 1, "Engelska i årskurs 1: hälsa och presentera sig, siffror till 20, veckodagar, färger, kläder, djur, familj, kroppen, skolsaker, mat och väder."),
     ("arskurs-2", "Årskurs 2", 2, "Engelska i årskurs 2: tal till 100, klockan, to be, have got och can, hemmet, fritid, staden, handla och att läsa korta texter."),
     ("arskurs-3", "Årskurs 3", 3, "Engelska i årskurs 3: pronomen och to be, have got, plural, a/an och this/that, my, his, her och genitiv, present simple med frågor och nekande, always och never, can och can’t."),
     ("arskurs-4", "Årskurs 4", 4, "Engelska i årskurs 4: frågeord, prepositioner för tid och plats, klockan och datum, ord om skolan, familjen, hemmet och fritiden, läsförståelse och vardagssamtal."),
     ("arskurs-5", "Årskurs 5", 5, "Engelska i årskurs 5: present continuous, simple eller continuous, past simple med was/were och regelbundna och oregelbundna verb, some och any, komparation, will och going to, pronomen, ordförråd, läsning och samtal."),
     ("arskurs-6", "Årskurs 6", 6, "Engelska i årskurs 6 inför det nationella provet: present perfect med since och for, perfect eller past simple, past continuous, if-satser typ 1, adverb, relativsatser, modala verb, ordförråd, läsförståelse och samtal."),
     ("arskurs-7", "Årskurs 7", 7, "Engelska i årskurs 7: present perfect continuous, past perfect, passiv, if-satser typ 2, indirekt tal, -ing eller to, question tags, falska vänner, ordförråd, läsförståelse och att förklara och formulera om."),
     ("arskurs-8", "Årskurs 8", 8, "Engelska i årskurs 8: if-satser typ 3, passiv i alla tider, indirekta frågor, participkonstruktioner, sambandsord, phrasal verbs, ordbildning, faktatexter och formella mejl."),
     ("arskurs-9", "Årskurs 9", 9, "Engelska i årskurs 9 inför det nationella provet: tempus i översikt, modala verb i dåtid, I wish, if-satser, kollokationer, vanliga fel för svensktalande, ordförråd, åsikter och argument och formellt språk."),
     ("engelska-1", "Engelska nivå 1", 10, "Engelska nivå 1 i gymnasiet: future perfect och future continuous, blandade if-satser, It’s time och I’d rather, rapporterande verb, globalisering och migration och sambandsord i argumenterande text."),
     ("engelska-2", "Engelska nivå 2", 11, "Engelska nivå 2 i gymnasiet: inversion, cleft sentences, passiv med rapporterande verb, ekonomi och arbetsliv, krävande texter och formella texter."),
     ("engelska-3", "Engelska nivå 3", 12, "Engelska nivå 3 i gymnasiet: repetition av tempus och if-satser, meningsbyggnad och stil, indirekt tal och passiv, ordförråd för högre nivå, vanliga fel och att skriva på högre nivå.")]
c = json.load(open(P, encoding="utf-8"))
if not any(s["country"] == "se" and s["slug"] == "english" for s in c["subjects"]):
    c["subjects"].append(SUBJ)
else:
    c["subjects"] = [SUBJ if (s["country"] == "se" and s["slug"] == "english") else s for s in c["subjects"]]
have = {g["slug"] for g in c["grades"] if g["country"] == "se" and g["subject"] == "english"}
base = os.path.join(HERE, "..", "content", "se", "english")
for slug, name, sort, intro in G:
    if slug not in have and os.path.isdir(os.path.join(base, slug)):
        c["grades"].append({"country": "se", "subject": "english", "slug": slug, "name": name, "intro": intro, "sort": sort})
with open(P, "w", encoding="utf-8") as f:
    f.write(json.dumps(c, ensure_ascii=False, indent=1) + "\n")
print("ok", sorted({g["slug"] for g in c["grades"] if g["country"] == "se" and g["subject"] == "english"}))
