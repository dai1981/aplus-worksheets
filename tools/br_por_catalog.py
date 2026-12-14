# -*- coding: utf-8 -*-
"""catalog.json に Brasil / Língua Portuguesa の教科と学年を足す（content/br/portugues にある学年だけ）。何度実行しても同じ結果"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "content", "catalog.json")
SUBJ = {"country": "br", "slug": "portugues", "name": "Língua Portuguesa",
        "intro": "Uma lição curta, 100 exercícios corrigidos na hora e uma folha para imprimir, do 1º ano do Ensino Fundamental à 3ª série do Ensino Médio.\nAtividades de Língua Portuguesa com gabarito: alfabeto e sílabas, ortografia e acentuação, classes de palavras, verbos, sintaxe, crase, concordância e regência, gêneros textuais, figuras de linguagem, literatura brasileira e portuguesa e redação do ENEM. Para cada tema, uma lição curta, 100 exercícios com correção imediata e uma folha para imprimir (A4). De acordo com a BNCC.",
        "sort": 0}
G = [("1-ano", "1º ano", 1, "Língua Portuguesa 1º ano: alfabeto, vogais e consoantes, sílabas, rimas, letra maiúscula, palavras e frases e textos do dia a dia, com exercícios curtos."),
     ("2-ano", "2º ano", 2, "Língua Portuguesa 2º ano: ordem alfabética, sílabas, dígrafos, m antes de p e b, pontuação, masculino e feminino, sinônimos e antônimos e gêneros textuais."),
     ("3-ano", "3º ano", 3, "Língua Portuguesa 3º ano: r e rr, s, ss, c e ç, sílaba tônica, substantivos, adjetivos, pronomes pessoais, tempos verbais, diálogo e fábulas."),
     ("4-ano", "4º ano", 4, "Língua Portuguesa 4º ano: acentuação, x e ch, g e j, s e z, gênero, número e grau, conjugações e tempos verbais, pronomes, prefixos e sufixos e discurso direto e indireto."),
     ("5-ano", "5º ano", 5, "Língua Portuguesa 5º ano: acentuação gráfica, mal e mau, mas e mais, os porquês, classes de palavras, modos verbais, concordância, conjunções e linguagem figurada."),
     ("6-ano", "6º ano", 6, "Língua Portuguesa 6º ano: substantivos e adjetivos, numerais, verbos regulares e irregulares, pronomes, frase, oração e período, figuras de linguagem e notícia."),
     ("7-ano", "7º ano", 7, "Língua Portuguesa 7º ano: sujeito e predicado, tipos de predicado, transitividade verbal, advérbios, preposições, coesão textual e fato e opinião."),
     ("8-ano", "8º ano", 8, "Língua Portuguesa 8º ano: complemento nominal, termos acessórios e vocativo, vozes verbais, orações coordenadas, crase, colocação pronominal e vírgula."),
     ("9-ano", "9º ano", 9, "Língua Portuguesa 9º ano: orações subordinadas substantivas, adjetivas e adverbiais, regência, concordância, texto dissertativo-argumentativo e formas nominais."),
     ("1-serie", "1ª série", 10, "Língua Portuguesa 1ª série: funções da linguagem, variação linguística, figuras de linguagem, versificação, Trovadorismo, Quinhentismo, Barroco, Arcadismo e parônimos."),
     ("2-serie", "2ª série", 11, "Língua Portuguesa 2ª série: Romantismo, Realismo e Naturalismo, Parnasianismo e Simbolismo, Pré-Modernismo, coesão e coerência e gêneros argumentativos."),
     ("3-serie", "3ª série", 12, "Língua Portuguesa 3ª série: Semana de 22 e Modernismo, Geração de 30 e de 45, literaturas de língua portuguesa, redação do ENEM, interpretação de textos e revisão gramatical.")]
c = json.load(open(P, encoding="utf-8"))
if any(s["country"] == "br" and s["slug"] == "portugues" for s in c["subjects"]):
    c["subjects"] = [SUBJ if (s["country"] == "br" and s["slug"] == "portugues") else s for s in c["subjects"]]
else:
    c["subjects"].append(SUBJ)
have = {g["slug"] for g in c["grades"] if g["country"] == "br" and g["subject"] == "portugues"}
base = os.path.join(HERE, "..", "content", "br", "portugues")
for slug, name, sort, intro in G:
    if slug not in have and os.path.isdir(os.path.join(base, slug)):
        c["grades"].append({"country": "br", "subject": "portugues", "slug": slug, "name": name, "intro": intro, "sort": sort})
with open(P, "w", encoding="utf-8") as f:
    f.write(json.dumps(c, ensure_ascii=False, indent=1) + "\n")
print("ok")
