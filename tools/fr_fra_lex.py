# -*- coding: utf-8 -*-
"""Français : conjugaison（verbes réguliers et irréguliers fréquents）et lexique de base."""
AP = "’"
VOY = "aeiouyéèêâîôûhAEIOUYÉÈÊÂÎÔH"
PERS = ["je", "tu", "il", "nous", "vous", "ils"]

# présent complet des verbes irréguliers
PRES = {
    "être": "suis es est sommes êtes sont", "avoir": "ai as a avons avez ont", "aller": "vais vas va allons allez vont",
    "faire": "fais fais fait faisons faites font", "dire": "dis dis dit disons dites disent",
    "venir": "viens viens vient venons venez viennent", "prendre": "prends prends prend prenons prenez prennent",
    "pouvoir": "peux peux peut pouvons pouvez peuvent", "vouloir": "veux veux veut voulons voulez veulent",
    "voir": "vois vois voit voyons voyez voient", "savoir": "sais sais sait savons savez savent",
    "mettre": "mets mets met mettons mettez mettent", "partir": "pars pars part partons partez partent",
    "devoir": "dois dois doit devons devez doivent", "lire": "lis lis lit lisons lisez lisent",
    "écrire": "écris écris écrit écrivons écrivez écrivent", "courir": "cours cours court courons courez courent",
    "dormir": "dors dors dort dormons dormez dorment", "boire": "bois bois boit buvons buvez boivent",
    "sortir": "sors sors sort sortons sortez sortent",
}
FUT = {"être": "ser", "avoir": "aur", "aller": "ir", "faire": "fer", "dire": "dir", "venir": "viendr", "prendre": "prendr",
       "pouvoir": "pourr", "vouloir": "voudr", "voir": "verr", "savoir": "saur", "mettre": "mettr", "partir": "partir",
       "devoir": "devr", "lire": "lir", "écrire": "écrir", "courir": "courr", "dormir": "dormir", "boire": "boir", "sortir": "sortir"}
PS = {"aller": "allai allas alla allâmes allâtes allèrent", "être": "fus fus fut fûmes fûtes furent", "avoir": "eus eus eut eûmes eûtes eurent", "faire": "fis fis fit fîmes fîtes firent",
      "dire": "dis dis dit dîmes dîtes dirent", "venir": "vins vins vint vînmes vîntes vinrent", "prendre": "pris pris prit prîmes prîtes prirent",
      "pouvoir": "pus pus put pûmes pûtes purent", "vouloir": "voulus voulus voulut voulûmes voulûtes voulurent",
      "voir": "vis vis vit vîmes vîtes virent", "savoir": "sus sus sut sûmes sûtes surent", "mettre": "mis mis mit mîmes mîtes mirent",
      "partir": "partis partis partit partîmes partîtes partirent", "devoir": "dus dus dut dûmes dûtes durent",
      "lire": "lus lus lut lûmes lûtes lurent", "écrire": "écrivis écrivis écrivit écrivîmes écrivîtes écrivirent",
      "courir": "courus courus courut courûmes courûtes coururent", "dormir": "dormis dormis dormit dormîmes dormîtes dormirent",
      "boire": "bus bus but bûmes bûtes burent", "sortir": "sortis sortis sortit sortîmes sortîtes sortirent"}
SUBJ = {"être": "sois sois soit soyons soyez soient", "avoir": "aie aies ait ayons ayez aient",
        "aller": "aille ailles aille allions alliez aillent", "faire": "fasse fasses fasse fassions fassiez fassent",
        "venir": "vienne viennes vienne venions veniez viennent", "prendre": "prenne prennes prenne prenions preniez prennent",
        "pouvoir": "puisse puisses puisse puissions puissiez puissent", "vouloir": "veuille veuilles veuille voulions vouliez veuillent",
        "voir": "voie voies voie voyions voyiez voient", "savoir": "sache saches sache sachions sachiez sachent",
        "devoir": "doive doives doive devions deviez doivent", "boire": "boive boives boive buvions buviez boivent"}
PP = {"être": "été", "avoir": "eu", "aller": "allé", "faire": "fait", "dire": "dit", "venir": "venu", "prendre": "pris", "pouvoir": "pu",
      "vouloir": "voulu", "voir": "vu", "savoir": "su", "mettre": "mis", "partir": "parti", "devoir": "dû", "lire": "lu", "écrire": "écrit",
      "courir": "couru", "dormir": "dormi", "boire": "bu", "sortir": "sorti"}
IMPER = {"être": "sois soyons soyez", "avoir": "aie ayons ayez", "aller": "va allons allez", "faire": "fais faisons faites",
         "dire": "dis disons dites", "savoir": "sache sachons sachez", "vouloir": "veuille veuillons veuillez"}
ETRE = {"aller", "venir", "partir", "arriver", "rentrer", "tomber", "sortir", "entrer", "rester", "monter", "descendre", "naître", "mourir"}
ER = ["parler", "chanter", "jouer", "regarder", "marcher", "danser", "aimer", "écouter", "arriver", "rentrer", "tomber", "donner", "porter",
      "trouver", "fermer", "habiter", "entrer", "rester", "monter", "dessiner", "travailler", "goûter", "visiter", "raconter", "demander", "cacher"]
IR = ["finir", "choisir", "grandir", "réussir", "remplir", "obéir", "punir", "rougir", "bâtir", "salir"]
IRREG = sorted(PRES)
# verbes employés seulement dans quelques phrases (hypothèse avec si) : ne pas les ajouter à IRREG
PRES.update({"comprendre": "comprends comprends comprend comprenons comprenez comprennent", "acheter": "achète achètes achète achetons achetez achètent",
             "voyager": "voyage voyages voyage voyageons voyagez voyagent"})
FUT.update({"comprendre": "comprendr", "acheter": "achèter"})
PP.update({"comprendre": "compris"})
PS.update({"comprendre": "compris compris comprit comprîmes comprîtes comprirent", "voyager": "voyageai voyageas voyagea voyageâmes voyageâtes voyagèrent"})
SUBJ.update({"comprendre": "comprenne comprennes comprenne comprenions compreniez comprennent"})
IMPF = {"voyager": "voyageais voyageais voyageait voyagions voyagiez voyageaient"}
TENSES = ["présent", "imparfait", "futur", "passé simple", "conditionnel présent", "subjonctif présent",
          "passé composé", "plus-que-parfait", "futur antérieur", "passé antérieur", "conditionnel passé"]
END = {"présent_er": "e es e ons ez ent", "présent_ir": "is is it issons issez issent", "imparfait": "ais ais ait ions iez aient",
       "futur": "ai as a ons ez ont", "conditionnel présent": "ais ais ait ions iez aient", "ps_er": "ai as a âmes âtes èrent",
       "ps_ir": "is is it îmes îtes irent", "subjonctif présent": "e es e ions iez ent"}


def group(v):
    if v == "aller":
        return 3
    if v.endswith("er"):
        return 1
    if v in IR:
        return 2
    return 3


def _e(k, p):
    return END[k].split()[p]


def present(v, p):
    if v in PRES:
        return PRES[v].split()[p]
    if group(v) == 1:
        return v[:-2] + _e("présent_er", p)
    return v[:-2] + _e("présent_ir", p)


def imparfait(v, p):
    if v in IMPF:
        return IMPF[v].split()[p]
    st = "ét" if v == "être" else present(v, 3)[:-3]
    return st + _e("imparfait", p)


def futur(v, p):
    st = FUT.get(v, v[:-1] if v.endswith("re") else v)
    return st + _e("futur", p)


def conditionnel(v, p):
    st = FUT.get(v, v[:-1] if v.endswith("re") else v)
    return st + _e("conditionnel présent", p)


def passe_simple(v, p):
    if v in PS:
        return PS[v].split()[p]
    if group(v) == 1:
        return v[:-2] + _e("ps_er", p)
    return v[:-2] + _e("ps_ir", p)


def subjonctif(v, p):
    if v in SUBJ:
        return SUBJ[v].split()[p]
    if p in (3, 4):
        return imparfait(v, p)  # nous chantions, vous finissiez
    st = present(v, 5)[:-3]
    return st + _e("subjonctif présent", p)


def pp(v):
    if v in PP:
        return PP[v]
    return v[:-2] + ("é" if group(v) == 1 else "i")


def aux(v):
    return "être" if v in ETRE else "avoir"


def agree(part, g, p):
    """participe passé accordé avec le sujet（g: 'm'|'f'）"""
    s = part
    if g == "f":
        s += "e"
    if p >= 3 and not s.endswith("s"):
        s += "s"
    return s


SIMPLE = {"présent": present, "imparfait": imparfait, "futur": futur, "passé simple": passe_simple,
          "conditionnel présent": conditionnel, "subjonctif présent": subjonctif}
COMP = {"passé composé": "présent", "plus-que-parfait": "imparfait", "futur antérieur": "futur",
        "passé antérieur": "passé simple", "conditionnel passé": "conditionnel présent"}


def form(v, t, p, g="m"):
    """forme verbale sans pronom"""
    if t in SIMPLE:
        return SIMPLE[t](v, p)
    a = aux(v)
    part = agree(pp(v), g, p) if a == "être" else pp(v)
    return SIMPLE[COMP[t]](a, p) + " " + part


def pron(p, g="m"):
    return PERS[p] if p not in (2, 5) else ({2: "il", 5: "ils"}[p] if g == "m" else {2: "elle", 5: "elles"}[p])


def with_pron(pr, f):
    if pr == "je" and f[0] in VOY:
        return "j" + AP + f
    return pr + " " + f


def full(v, t, p, g="m"):
    f = form(v, t, p, g)
    pr = pron(p, g)
    if t == "subjonctif présent":
        s = with_pron(pr, f)
        return ("qu" + AP + s) if s[0] in "ie" else "que " + s
    return with_pron(pr, f)


def imperatif(v, k):
    """k = 0 (tu), 1 (nous), 2 (vous)"""
    if v in IMPER:
        return IMPER[v].split()[k]
    p = [1, 3, 4][k]
    f = present(v, p)
    if k == 0 and group(v) == 1:
        f = f[:-1]
    return f


def infinitive_of():
    out = {}
    for v in IRREG + ER + IR:
        for t in SIMPLE:
            for p in range(6):
                out.setdefault(form(v, t, p), set()).add(v)
    return out


if __name__ == "__main__":
    for v in ["chanter", "finir", "être", "aller", "prendre", "aimer", "venir"]:
        for t in TENSES:
            print(v, t, " / ".join(full(v, t, p, "f" if p in (2, 5) else "m") for p in range(6)))
