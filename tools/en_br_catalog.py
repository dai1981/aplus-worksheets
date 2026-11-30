# -*- coding: utf-8 -*-
"""catalog.json に Brasil / Inglês の教科と学年を足す（content/br/english にある学年だけ）。何度実行しても同じ結果"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "content", "catalog.json")
SUBJ = {"country": "br", "slug": "english", "name": "Inglês",
        "intro": "Cada conteúdo traz uma explicação curta, 100 questões corrigidas na hora e uma atividade para imprimir, do 6º ano à 3ª série do Ensino Médio.\nAtividades de inglês com gabarito do 6º ano do Ensino Fundamental à 3ª série do Ensino Médio: cada conteúdo tem uma explicação breve em português, 100 questões de múltipla escolha de gramática, vocabulário, leitura e comunicação corrigidas na hora e uma atividade em A4 para imprimir. Os conteúdos seguem a BNCC de Língua Inglesa (Ensino Fundamental – Anos Finais) e de Linguagens e suas Tecnologias (Ensino Médio) e servem para praticar em aula, revisar em casa e se preparar para o ENEM e os vestibulares.",
        "sort": 3}
G = [("6-ano", "6º ano", 6, "Inglês do 6º ano: as primeiras palavras e frases – cumprimentar e se apresentar, números, cores, roupas, animais, família, escola, comida, tempo, horas, o verbo be, have got e can, casa, passatempos, cidade e compras."),
     ("7-ano", "7º ano", 7, "Inglês do 7º ano: pronomes e be, have got, plural, a/an e this/that, palavras interrogativas, possessivos e ’s, present simple na afirmativa, negativa e pergunta, advérbios de frequência, can, preposições, horas e datas, vocabulário, leitura e diálogos."),
     ("8-ano", "8º ano", 8, "Inglês do 8º ano: present continuous, simple past (be, verbos regulares e irregulares, did), some e any, comparativos e superlativos, o futuro, pronomes, vocabulário, leitura e diálogos."),
     ("9-ano", "9º ano", 9, "Inglês do 9º ano: present perfect com since e for, present perfect ou simple past, past continuous, condicional tipo 1, advérbios, orações relativas, modais, voz passiva, leitura e diálogos."),
     ("1-serie", "1ª série", 10, "Inglês da 1ª série do Ensino Médio: present perfect continuous, past perfect, condicionais tipo 2 e 3, discurso indireto, gerúndio e infinitivo, question tags, voz passiva, particípios, conectivos, phrasal verbs, falsos cognatos e cartas formais."),
     ("2-serie", "2ª série", 11, "Inglês da 2ª série do Ensino Médio: revisão dos tempos, modais no passado, I wish, condicionais mistos, future perfect, It’s time e had better, verbos introdutórios, colocações, erros frequentes, textos argumentativos e conectivos para redação."),
     ("3-serie", "3ª série", 12, "Inglês da 3ª série do Ensino Médio: inversão, frases de ênfase, passiva com verbos de opinião, vocabulário de economia, textos complexos e preparação para o ENEM e os vestibulares: gramática, vocabulário, erros para evitar e escrita.")]
c = json.load(open(P, encoding="utf-8"))
if not any(s["country"] == "br" and s["slug"] == "english" for s in c["subjects"]):
    c["subjects"].append(SUBJ)
else:
    c["subjects"] = [SUBJ if (s["country"] == "br" and s["slug"] == "english") else s for s in c["subjects"]]
have = {g["slug"] for g in c["grades"] if g["country"] == "br" and g["subject"] == "english"}
base = os.path.join(HERE, "..", "content", "br", "english")
for slug, name, sort, intro in G:
    if slug not in have and os.path.isdir(os.path.join(base, slug)):
        c["grades"].append({"country": "br", "subject": "english", "slug": slug, "name": name, "intro": intro, "sort": sort})
with open(P, "w", encoding="utf-8") as f:
    f.write(json.dumps(c, ensure_ascii=False, indent=1) + "\n")
print("ok", sorted({g["slug"] for g in c["grades"] if g["country"] == "br" and g["subject"] == "english"}))
