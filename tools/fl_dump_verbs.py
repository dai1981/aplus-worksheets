# -*- coding: utf-8 -*-
"""
One-time dump of verb tables for the foreign-language units (Spanish, French, Italian, Portuguese)
from verbecc (pip install verbecc --break-system-packages). Output: tools/fl_data/<lang>_verbs.json
  {infinitive: {"en": gloss, "pres": [6], "pret": [6], "imp": [6], "fut": [6], "cond": [6], "subj": [6],
                "imper": {"tu": .., "tu_neg": ..}, "ger": .., "pp": ..}}
Persons: 0 1st sg, 1 2nd sg (tú/tu), 2 3rd sg, 3 1st pl, 4 2nd pl (vosotros/vous), 5 3rd pl.
  python3 tools/fl_dump_verbs.py es
"""
import json, os, sys, logging
logging.disable(logging.CRITICAL)
HERE = os.path.dirname(os.path.abspath(__file__))

ES = {
 "hablar": "to speak", "estudiar": "to study", "trabajar": "to work", "escuchar": "to listen", "mirar": "to look at / watch",
 "comprar": "to buy", "cocinar": "to cook", "bailar": "to dance", "cantar": "to sing", "nadar": "to swim", "viajar": "to travel",
 "llamar": "to call", "llegar": "to arrive", "tomar": "to take / drink", "visitar": "to visit", "ayudar": "to help", "esperar": "to wait / hope",
 "necesitar": "to need", "usar": "to use", "ganar": "to win / earn", "terminar": "to finish", "preparar": "to prepare", "limpiar": "to clean",
 "caminar": "to walk", "descansar": "to rest", "desayunar": "to have breakfast", "cenar": "to have dinner", "buscar": "to look for",
 "practicar": "to practise", "tocar": "to play (an instrument) / touch", "pagar": "to pay", "jugar": "to play (a game / sport)",
 "empezar": "to begin", "almorzar": "to have lunch", "pensar": "to think", "cerrar": "to close", "despertar": "to wake (someone) up",
 "contar": "to count / tell", "encontrar": "to find", "recordar": "to remember", "costar": "to cost", "mostrar": "to show",
 "comer": "to eat", "beber": "to drink", "leer": "to read", "aprender": "to learn", "correr": "to run", "vender": "to sell",
 "comprender": "to understand", "creer": "to believe", "deber": "must / to owe", "romper": "to break", "volver": "to return",
 "querer": "to want / love", "entender": "to understand", "perder": "to lose", "poder": "can / to be able to", "tener": "to have",
 "hacer": "to do / make", "poner": "to put", "saber": "to know (facts)", "conocer": "to know (people / places)", "ver": "to see",
 "traer": "to bring", "ser": "to be (permanent)", "estar": "to be (state / location)", "haber": "to have (auxiliary)",
 "vivir": "to live", "escribir": "to write", "abrir": "to open", "recibir": "to receive", "subir": "to go up", "compartir": "to share",
 "decidir": "to decide", "dormir": "to sleep", "pedir": "to ask for / order", "servir": "to serve", "repetir": "to repeat",
 "preferir": "to prefer", "sentir": "to feel", "seguir": "to follow / continue", "venir": "to come", "salir": "to go out / leave",
 "decir": "to say / tell", "ir": "to go", "oír": "to hear", "conducir": "to drive", "dar": "to give", "morir": "to die",
 "levantar": "to lift / raise", "lavar": "to wash", "duchar": "to shower", "acostar": "to put to bed", "vestir": "to dress",
 "llevar": "to wear / carry", "sacar": "to take out / get (a grade)", "olvidar": "to forget", "enviar": "to send", "construir": "to build",
 "elegir": "to choose", "reír": "to laugh", "caer": "to fall", "proteger": "to protect", "reciclar": "to recycle", "ahorrar": "to save (money / energy)",
}
FR = {
 "parler": "to speak", "aimer": "to like / love", "habiter": "to live", "travailler": "to work", "écouter": "to listen", "regarder": "to watch",
 "jouer": "to play", "manger": "to eat", "nager": "to swim", "voyager": "to travel", "chanter": "to sing", "danser": "to dance",
 "acheter": "to buy", "préférer": "to prefer", "commencer": "to begin", "appeler": "to call", "jeter": "to throw", "payer": "to pay",
 "envoyer": "to send", "arriver": "to arrive", "rester": "to stay", "entrer": "to go in", "rentrer": "to go home", "tomber": "to fall",
 "visiter": "to visit (a place)", "donner": "to give", "trouver": "to find", "porter": "to wear / carry", "oublier": "to forget",
 "étudier": "to study", "penser": "to think", "chercher": "to look for", "laver": "to wash", "lever": "to raise", "réveiller": "to wake (someone)",
 "coucher": "to put to bed", "promener": "to walk (a dog)", "finir": "to finish", "choisir": "to choose", "réussir": "to succeed",
 "grandir": "to grow up", "remplir": "to fill", "vendre": "to sell", "attendre": "to wait for", "répondre": "to answer", "entendre": "to hear",
 "perdre": "to lose", "descendre": "to go down", "être": "to be", "avoir": "to have", "aller": "to go", "faire": "to do / make",
 "venir": "to come", "devenir": "to become", "revenir": "to come back", "tenir": "to hold", "pouvoir": "can / to be able to",
 "vouloir": "to want", "devoir": "must / to have to", "savoir": "to know (facts)", "connaître": "to know (people / places)",
 "prendre": "to take", "apprendre": "to learn", "comprendre": "to understand", "mettre": "to put / put on", "dire": "to say / tell",
 "lire": "to read", "écrire": "to write", "voir": "to see", "boire": "to drink", "sortir": "to go out", "partir": "to leave",
 "dormir": "to sleep", "courir": "to run", "ouvrir": "to open", "offrir": "to offer", "recevoir": "to receive", "croire": "to believe",
 "vivre": "to live", "suivre": "to follow", "naître": "to be born", "mourir": "to die", "monter": "to go up", "conduire": "to drive",
 "recycler": "to recycle", "protéger": "to protect", "économiser": "to save", "habiller": "to dress", "amuser": "to amuse", "dépêcher": "to hurry",
 "fermer": "to close", "préparer": "to prepare", "ranger": "to tidy", "nettoyer": "to clean", "inviter": "to invite", "brosser": "to brush",
 "doucher": "to shower", "reposer": "to rest", "aider": "to help", "gagner": "to win", "marcher": "to walk", "cuisiner": "to cook",
 "dessiner": "to draw", "rencontrer": "to meet", "utiliser": "to use", "téléphoner": "to phone", "quitter": "to leave (a place)",
 "passer": "to spend / pass", "montrer": "to show", "expliquer": "to explain", "demander": "to ask", "raconter": "to tell (a story)",
 "rendre": "to give back", "construire": "to build", "découvrir": "to discover", "servir": "to serve", "sentir": "to feel / smell",
 "écrire": "to write", "essayer": "to try", "nettoyer": "to clean", "plaire": "to please", "sourire": "to smile", "rire": "to laugh",
}
IT = {}
LISTS = {"es": ES, "fr": FR}

K = {
 "es": {"pres": ("indicativo", "presente"), "pret": ("indicativo", "pretérito-perfecto-simple"), "imp": ("indicativo", "pretérito-imperfecto"),
        "fut": ("indicativo", "futuro"), "cond": ("condicional", "presente"), "subj": ("subjuntivo", "presente"),
        "subj_imp": ("subjuntivo", "pretérito-imperfecto-1")},
 "fr": {"pres": ("indicatif", "présent"), "imp": ("indicatif", "imparfait"), "fut": ("indicatif", "futur-simple"),
        "cond": ("conditionnel", "présent"), "subj": ("subjonctif", "présent"), "ps": ("indicatif", "passé-simple")},
}
FIXES = {"es": {"comprender": {"pp": "comprendido"}, "despertar": {"pp": "despertado"}, "elegir": {"pp": "elegido"},
               "reír": {"pret": ["reí", "reíste", "rio", "reímos", "reísteis", "rieron"]}}}
PR = {"es": ["yo", "tú", "él", "nosotros", "vosotros", "ellos"], "fr": ["je", "tu", "il", "nous", "vous", "ils"]}


def strip(lang, s, pr):
    s = s.strip()
    for p in ([pr, "j'", "j’", "que " + pr, "qu'" + pr, "qu’" + pr, "que j'", "que j’"] if lang == "fr" else [pr]):
        pass
    w = s.split()
    if lang == "fr":
        if w[0] in ("que", "qu'il", "qu'ils", "qu’il", "qu’ils"):
            w = w[1:] if w[0] == "que" else w[1:]
        if w and (w[0].startswith("j'") or w[0].startswith("j’")):
            return w[0][2:] if len(w) == 1 else " ".join([w[0][2:]] + w[1:])
    if w and w[0] == pr:
        w = w[1:]
    return " ".join(w)


def table(lang, d, mood, tense):
    rows = d["moods"][mood][tense]
    want = PR[lang]
    out = []
    for p in want:
        hit = [r for r in rows if r.get("pr") == p and r.get("g", "m") == "m"] or [r for r in rows if r.get("pr") == p]
        if not hit and lang == "fr":
            hit = [r for r in rows if r.get("pr") in (p, "j'", "j’") and r.get("p") == str(want.index(p) % 3 + 1) and r.get("n") == ("s" if want.index(p) < 3 else "p")]
        if not hit:
            hit = [r for r in rows if r.get("p") == str(want.index(p) % 3 + 1) and r.get("n") == ("s" if want.index(p) < 3 else "p")]
        c = hit[0]["c"][0]
        out.append(strip(lang, c, p))
    return out


def main(lang):
    from verbecc import CompleteConjugator
    cj = CompleteConjugator(lang=lang)
    res = {}
    for v, en in LISTS[lang].items():
        d = json.loads(str(cj.conjugate(v)))
        assert not d["verb"]["predicted"], v
        e = {"en": en}
        for k, (m, t) in K[lang].items():
            try:
                e[k] = table(lang, d, m, t)
            except Exception as ex:
                print("skip", v, k, ex)
        if lang == "es":
            e["ger"] = d["moods"]["gerundio"]["gerundio"][0]["c"][0] if isinstance(d["moods"]["gerundio"]["gerundio"][0], dict) else d["moods"]["gerundio"]["gerundio"][0]
            e["pp"] = d["moods"]["participo"]["participo"][0]["c"][0] if isinstance(d["moods"]["participo"]["participo"][0], dict) else d["moods"]["participo"]["participo"][0]
            imp = d["moods"]["imperativo"]
            e["imper"] = {}
            for kk, src in (("tu", "afirmativo"), ("tu_neg", "negativo")):
                r = [x for x in imp[src] if x.get("pr") == "tú"]
                if r:
                    e["imper"][kk] = r[0]["c"][0].replace("tú", "").strip()
        else:
            pp = d["moods"]["participe"]["participe-passé"]
            e["pp"] = (pp[0]["c"][0] if isinstance(pp[0], dict) else pp[0])
            pc = d["moods"]["indicatif"]["passé-composé"]
            first = [x for x in pc if x.get("p") == "3" and x.get("n") == "s" and x.get("g", "m") == "m"][0]["c"][0]
            e["aux"] = "être" if " est " in " " + first + " " else "avoir"
            try:
                ip = d["moods"]["imperatif"]["imperatif-présent"]
                ip = [x["c"][0] if isinstance(x, dict) else x for x in ip]
                e["imper"] = ip[:3]
            except Exception as ex:
                print("no imper", v, ex)
        e.update(FIXES.get(lang, {}).get(v, {}))
        res[v] = e
    out = os.path.join(HERE, "fl_data", lang + "_verbs.json")
    json.dump(res, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=0, sort_keys=True)
    print("wrote", out, len(res))


if __name__ == "__main__":
    main(sys.argv[1])
