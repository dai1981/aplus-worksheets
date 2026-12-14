# -*- coding: utf-8 -*-
"""Língua Portuguesa: geradores de questões（R = random.Random）。todos devolvem um item ou None。"""
import re
from br_sci import it, gq
import br_por_lex as L

g = gq


def cap(s):
    return s[0].upper() + s[1:]


def _w3(R, a, pool):
    w = sorted({x for x in pool if x and x.lower() != a.lower()})
    if len(w) < 3:
        return None
    return R.sample(w, 3)


def nums(n, lo=1):
    return [str(x) for x in (n - 1, n + 1, n + 2, n - 2, n + 3) if x >= lo and x != n][:3]


# ------------------------------------------------------------ alfabeto
ABC = "abcdefghijklmnopqrstuvwxyz"
VOG = set("aeiouáéíóúâêôãõ")
PAL1 = ["abelha", "bola", "casa", "dado", "elefante", "faca", "gato", "hipopótamo", "igreja", "jacaré", "kiwi", "leão", "macaco", "navio",
        "ovo", "pato", "queijo", "rato", "sapo", "tatu", "uva", "vaca", "xícara", "zebra", "anel", "boneca", "caju", "dente", "escola",
        "foca", "girafa", "janela", "lua", "mala", "ninho", "ônibus", "pipoca", "rede", "sol", "tomate", "urso", "violão", "fada", "barco",
        "cavalo", "dinossauro", "estrela", "formiga", "jabuti", "limão", "mel", "nuvem", "peixe", "roda", "sino", "tesoura", "vela"]


def letra(R):
    i = R.randrange(1, len(ABC) - 1)
    c = ABC[i]
    if R.random() < 0.5:
        a = ABC[i + 1]
        pool = [ABC[i - 1], ABC[(i + 2) % 26], ABC[(i + 3) % 26], ABC[(i + 4) % 26]]
        q = "No alfabeto, que letra vem logo depois de %s?" % g(c)
    else:
        a = ABC[i - 1]
        pool = [ABC[i + 1], ABC[i - 2] if i > 1 else "z", ABC[(i + 2) % 26], ABC[(i + 3) % 26]]
        q = "No alfabeto, que letra vem logo antes de %s?" % g(c)
    w = _w3(R, a, pool)
    return it(q, a, w, "No alfabeto: … %s, %s, %s …" % (ABC[i - 1], c, ABC[i + 1])) if w else None


def entre(R):
    i = R.randrange(1, len(ABC) - 1)
    a = ABC[i]
    w = _w3(R, a, [ABC[i - 1], ABC[i + 1], ABC[(i + 2) % 26], ABC[i - 2] if i > 1 else "y"])
    return it("Que letra fica entre %s e %s no alfabeto?" % (g(ABC[i - 1]), g(ABC[i + 1])), a, w, "%s, %s, %s." % (ABC[i - 1], a, ABC[i + 1])) if w else None


def vogais(R):
    w = R.choice(PAL1)
    n = sum(1 for c in w if c in VOG)
    if R.random() < 0.5:
        return it("Quantas vogais tem a palavra %s?" % g(w), str(n), nums(n), "%s: as vogais são %s." % (g(w), ", ".join(c for c in w if c in VOG)))
    n2 = len(w) - n
    return it("Quantas consoantes tem a palavra %s?" % g(w), str(n2), nums(n2), "%s: as consoantes são %s." % (g(w), ", ".join(c for c in w if c not in VOG)))


def letras(R):
    w = R.choice(PAL1)
    n = len(w)
    return it("Quantas letras tem a palavra %s?" % g(w), str(n), nums(n), "%s tem %d letras: %s." % (g(w), n, "-".join(w)))


def inicial(R):
    w = R.choice(PAL1)
    a = w[0] if w[0] in ABC else {"ô": "o"}.get(w[0], w[0])
    pool = [c for c in ABC if c != a]
    return it("Com que letra começa a palavra %s?" % g(w), a, R.sample(pool, 3), "%s começa com a letra %s." % (g(w), g(a)))


def final(R):
    w = R.choice(PAL1)
    a = w[-1]
    pool = [c for c in "aeioulmrsz" if c != a]
    return it("Com que letra termina a palavra %s?" % g(w), a, R.sample(pool, 3), "%s termina com a letra %s." % (g(w), g(a)))


def _key(w):
    t = str.maketrans("áéíóúâêôãõç", "aeiouaeoaoc")
    return w.translate(t)


def ordem(R, second=False):
    for _ in range(60):
        ws = R.sample(PAL1, 4)
        f = {x[0] for x in ws}
        if not second and len(f) == 4:
            break
        if second:
            c = R.choice(ABC)
            grp = [x for x in PAL1 + PAL2 if _key(x)[0] == c]
            if len(grp) >= 4:
                ws = R.sample(grp, 4)
                if len({_key(x)[:2] for x in ws}) == 4:
                    break
    else:
        return None
    a = min(ws, key=_key)
    last = max(ws, key=_key)
    if R.random() < 0.5 or second:
        return it("Qual destas palavras vem primeiro na ordem alfabética: %s?" % ", ".join(ws), a, [x for x in ws if x != a],
                  "Em ordem alfabética: %s." % ", ".join(sorted(ws, key=_key)))
    return it("Qual destas palavras vem por último na ordem alfabética: %s?" % ", ".join(ws), last, [x for x in ws if x != last],
              "Em ordem alfabética: %s." % ", ".join(sorted(ws, key=_key)))


PAL2 = ["bala", "banana", "barco", "bebê", "bico", "boca", "bolo", "bruxa", "cabra", "caderno", "cama", "copo", "cuca", "carro", "chave",
        "macaco", "manga", "meia", "mico", "moto", "mula", "pato", "peixe", "pipa", "pote", "porta", "prato", "pulga", "sala", "sapo",
        "selo", "sino", "sopa", "suco", "tapete", "teia", "tigre", "toalha", "trem", "tucano", "gato", "gelo", "girafa", "goiaba", "gude"]


def ordem2(R):
    return ordem(R, True)


# ------------------------------------------------------------ sílabas
SIMPLES = [w for w in L.SILAB if L.SILAB[w][2] >= 2]


def _bad_splits(R, word, good):
    pos, k = [], 0
    for c in good:
        if c == "-":
            pos.append(k)
        else:
            k += 1
    out = set()
    for _ in range(50):
        pp = list(pos)
        if not pp:
            break
        j = R.randrange(len(pp))
        pp[j] += R.choice([-1, 1])
        if pp[j] <= 0 or pp[j] >= len(word) or len(set(pp)) < len(pp):
            continue
        pp = sorted(pp)
        s, last = [], 0
        for x in pp:
            s.append(word[last:x])
            last = x
        s.append(word[last:])
        cand = "-".join(s)
        if cand != good:
            out.add(cand)
    out.discard(good)
    return sorted(out)


def silabas(R, kind=None, words=None):
    w = R.choice(words or SIMPLES)
    good, t, n = L.SILAB[w]
    kind = kind or R.choice(["div", "num", "first"])
    if kind == "div":
        bad = _bad_splits(R, w, good) + [w, "-".join(w)] if len(w) <= 4 else _bad_splits(R, w, good)
        if len(bad) < 3:
            return None
        return it("Como se separam as sílabas da palavra %s?" % g(w), good, R.sample(bad, 3), "%s: %d sílabas." % (good, n))
    if kind == "num":
        return it("Quantas sílabas tem a palavra %s?" % g(w), str(n), nums(n), "%s: %d sílabas." % (good, n))
    if kind == "nome":
        names = ["monossílaba", "dissílaba", "trissílaba", "polissílaba"]
        a = L.n_name(n)
        return it("Quanto ao número de sílabas, a palavra %s é:" % g(w), a, [x for x in names if x != a], "%s tem %d sílaba%s: é %s." % (good, n, "s" if n > 1 else "", a))
    sy = good.split("-")
    if kind == "last":
        a = sy[-1]
        pool = sy[:-1] + [w[-len(a) - 1:], w[-len(a) + 1:], w[-2:]]
        ww = _w3(R, a, pool)
        return it("Qual é a última sílaba da palavra %s?" % g(w), a, ww, "%s: a última sílaba é %s." % (good, g(a))) if ww else None
    a = sy[0]
    pool = [w[:len(a) - 1], w[:len(a) + 1], w[:len(a) + 2], sy[-1], sy[1]]
    ww = _w3(R, a, [x for x in pool if x and len(x) > 0])
    if not ww:
        return None
    return it("Qual é a primeira sílaba da palavra %s?" % g(w), a, ww, "%s: a primeira sílaba é %s." % (good, g(a)))


def tonica(R, kind=None):
    w = R.choice([x for x in SIMPLES])
    good, t, n = L.SILAB[w]
    sy = good.split("-")
    kind = kind or R.choice(["sil", "classe"])
    cls = L.tonic_class(w)
    if kind == "sil":
        a = sy[t]
        ww = _w3(R, a, sy + [w[:2], w[-2:]])
        return it("Qual é a sílaba tônica (a mais forte) da palavra %s?" % g(w), a, ww,
                  "%s: a sílaba mais forte é %s, por isso a palavra é %s." % (good, g(a), cls)) if ww else None
    names = ["oxítona", "paroxítona", "proparoxítona", "monossílaba"]
    rule = {"oxítona": "a sílaba tônica é a última", "paroxítona": "a sílaba tônica é a penúltima", "proparoxítona": "a sílaba tônica é a antepenúltima"}[cls]
    return it("A palavra %s é:" % g(w), cls, [x for x in names if x != cls], "%s: %s (%s), então é %s." % (good, rule, sy[t], cls))


def tonica_qual(R):
    cls = R.choice(["oxítona", "paroxítona", "proparoxítona"])
    good = [w for w in SIMPLES if L.tonic_class(w) == cls]
    bad = [w for w in SIMPLES if L.tonic_class(w) != cls]
    a = R.choice(good)
    return it("Qual destas palavras é %s?" % cls, a, R.sample(bad, 3), "%s → %s: é %s." % (g(a), L.SILAB[a][0], cls))


# ------------------------------------------------------------ rimas
RIMAS = [["janela", "panela", "canela", "amarela", "vela", "aquarela"], ["bola", "cola", "escola", "sacola", "mola", "viola"],
         ["sapato", "gato", "pato", "rato", "prato", "mato"], ["flor", "amor", "cor", "calor", "sabor", "tambor"],
         ["dente", "quente", "gente", "presente", "semente", "contente"], ["dia", "alegria", "fantasia", "magia", "poesia", "melancia"],
         ["mar", "cantar", "sonhar", "olhar", "luar", "jantar"], ["ninho", "caminho", "passarinho", "carinho", "vizinho", "sozinho"],
         ["cama", "lama", "chama", "grama", "pijama", "escama"], ["boneca", "peteca", "caneca", "sapeca", "perereca", "biblioteca"],
         ["rio", "frio", "navio", "assobio", "pavio", "fio"], ["foguete", "sorvete", "tapete", "bilhete"],
         ["coração", "limão", "feijão", "balão", "avião", "pião"], ["chuva", "uva", "luva"]]


def rima_com(R):
    fam = R.choice(RIMAS)
    w, a = R.sample(fam, 2)
    other = [x for r in RIMAS if r is not fam for x in r]
    return it("Qual palavra rima com %s?" % g(w), a, R.sample(other, 3), "%s e %s terminam com o mesmo som: rimam." % (g(w), g(a)))


def nao_rima(R):
    fam = R.choice([r for r in RIMAS if len(r) >= 4])
    three = R.sample(fam, 3)
    a = R.choice([x for r in RIMAS if r is not fam for x in r])
    return it("Qual palavra NÃO rima com as outras: %s?" % ", ".join(sorted(three + [a])), a, three,
              "%s rimam entre si; %s tem outro som no final." % (", ".join(g(x) for x in three), g(a)))


ESQ = {"AABB": "rimas emparelhadas", "ABAB": "rimas alternadas (cruzadas)", "ABBA": "rimas interpoladas (opostas)"}


def esquema(R):
    sch = R.choice(sorted(ESQ))
    fa, fb = R.sample([r for r in RIMAS if len(r) >= 4], 2)
    a2, b2 = R.sample(fa, 2), R.sample(fb, 2)
    seq, ia, ib = [], 0, 0
    for c in sch:
        if c == "A":
            seq.append(a2[ia])
            ia += 1
        else:
            seq.append(b2[ib])
            ib += 1
    a = ESQ[sch]
    return it("As palavras finais de quatro versos são: %s. Que tipo de rima é?" % ", ".join(seq), a,
              [x for x in ESQ.values() if x != a] + ["versos brancos (sem rima)"], "O esquema é %s: %s." % (sch, a))


# ------------------------------------------------------------ escrita e lacunas
def escrita(rows):
    """rows: [(correta, [erradas…], explicação)]"""
    def mk(R):
        a, bad, e = R.choice(rows)
        if len(bad) < 3:
            return None
        if R.random() < 0.6:
            return it("Qual palavra está escrita corretamente?", a, R.sample(bad, 3), e)
        b = R.choice(bad)
        ok = [x[0] for x in rows if x[0] != a]
        return it("Qual palavra está escrita de forma errada?", b, R.sample(ok, 3), "%s está errada: o certo é %s. %s" % (g(b), g(a), e))
    return mk


def lacuna(rows, q="Complete: %s", full=True):
    """rows: [(frase com ____, resposta, [erradas], explicação)]。full: metade das perguntas mostra a frase inteira"""
    def mk(R):
        s, a, bad, e = R.choice(rows)
        w = list(bad)[:3] if len(bad) <= 3 else R.sample(list(bad), 3)
        if full and R.random() < 0.5:
            return it("Qual frase está correta?", s.replace("____", a), [s.replace("____", x) for x in w], e)
        return it(q % s, a, w, e)
    return mk


# ------------------------------------------------------------ verbos
NOMES_F = ["Ana", "Júlia", "Beatriz", "Maria", "Laura", "Clara", "Luísa", "Helena"]
NOMES_M = ["Pedro", "Lucas", "Gabriel", "Rafael", "Miguel", "Davi", "Arthur", "Heitor"]
PL5 = ["Os alunos", "Ana e Pedro", "As crianças", "Meus primos", "Eles", "Os vizinhos"]
COMPL = {
    "falar": "com a professora", "cantar": "uma música", "jogar": "bola no quintal", "comer": "uma maçã", "estudar": "matemática",
    "comprar": "pão na padaria", "chegar": "cedo à escola", "brincar": "no parque", "trabalhar": "no jardim", "dançar": "na festa",
    "desenhar": "um castelo", "nadar": "na piscina", "andar": "de bicicleta", "ajudar": "a avó", "limpar": "o quarto", "lavar": "a louça",
    "ficar": "em casa", "tocar": "violão", "viajar": "de ônibus", "começar": "um livro novo", "pagar": "a conta", "procurar": "as chaves",
    "esperar": "o ônibus", "beber": "suco de caju", "correr": "no parque", "vender": "bolos na feira", "escrever": "uma carta",
    "aprender": "uma música nova", "entender": "a lição", "receber": "uma carta", "abrir": "a janela", "partir": "cedo",
    "dividir": "o lanche com os colegas", "assistir": "ao jogo", "escolher": "um livro na biblioteca", "proteger": "as plantas do jardim",
    "estar": "em casa", "ter": "aula de inglês", "ir": "ao cinema", "fazer": "um bolo", "dizer": "a verdade", "poder": "sair cedo",
    "querer": "um sorvete", "saber": "a resposta", "ver": "o arco-íris", "vir": "à festa", "dar": "um presente à mãe", "trazer": "o lanche",
    "pôr": "a mesa", "ler": "um livro", "ouvir": "música", "pedir": "ajuda", "dormir": "cedo", "sair": "com os amigos", "perder": "o ônibus"}
REG = [v for v in COMPL if v not in L.IRR]
IRRV = [v for v in COMPL if v in L.IRR]
CUE = {"pres": "Todos os dias, %s ____ %s.", "pps": "Ontem, %s ____ %s.", "pim": "Antigamente, %s ____ %s com frequência.",
       "fpr": "Amanhã, %s ____ %s.", "fpt": "Com mais tempo, %s ____ %s.", "sp": "A professora quer que %s ____ %s.",
       "si": "A professora queria que %s ____ %s.", "sf": "Quando %s ____ %s, vamos comemorar."}
P4 = [0, 2, 3, 5]


def subject(p, key):
    h = sum(map(ord, key))
    if p == 0:
        return "eu"
    if p == 3:
        return "nós"
    if p == 2:
        return (NOMES_F + NOMES_M)[h % 16]
    return PL5[h % len(PL5)]


def mid(s):
    return s if s.split()[0] in NOMES_F + NOMES_M else s[0].lower() + s[1:]


def coniuga(R, tenses, verbs=None):
    v = R.choice(verbs or REG)
    t = R.choice(tenses)
    p = R.choice(P4)
    sj = subject(p, v + t)
    a = L.form(v, t, p)
    pool = [L.form(v, t, q) for q in P4 if q != p]
    pool += [L.form(v, tt, p) for tt in ("pres", "pps", "pim", "fpr", "fpt", "sp", "si") if tt != t]
    w = []
    rest = [x for x in pool if x != a]
    R.shuffle(rest)
    for x in rest:
        if x not in w:
            w.append(x)
        if len(w) == 3:
            break
    if len(w) < 3:
        return None
    frase = CUE[t] % (mid(sj), COMPL[v])
    q = "Complete com o verbo %s no %s: %s" % (g(v), L.TNAME[t], frase)
    e = "%s, %s do verbo %s: %s." % (cap(L.TNAME[t]), L.PNAME[p], g(v), g(a))
    return it(q, a, w, e)


def all_forms(v, tenses):
    out = {}
    for t in tenses:
        for p in range(6):
            out.setdefault(L.form(v, t, p), set()).add((t, p))
    return out


def tempo_de(R, tenses, verbs=None, short=False):
    v = R.choice(verbs or REG + IRRV)
    t = R.choice(tenses)
    p = R.choice(P4)
    f = L.form(v, t, p)
    af = all_forms(v, list(L.FN))
    if {tt for tt, _ in af[f]} != {t}:
        return None
    names = L.TSHORT if short else L.TNAME
    w = _w3(R, names[t], [names[x] for x in tenses if x != t])
    if not w:
        return None
    return it("Em que tempo está a forma verbal %s (verbo %s)?" % (g(f), g(v)), names[t], w,
              "%s está no %s, %s, do verbo %s." % (g(f), L.TNAME[t], L.PNAME[p], g(v)))


def pessoa_de(R, tenses, verbs=None):
    v = R.choice(verbs or REG + IRRV)
    t = R.choice(tenses)
    p = R.choice(P4)
    fs = L.forms(v, t)
    f = fs[p]
    if [fs[q] for q in P4].count(f) != 1:
        return None
    w = [L.PNAME[q] for q in P4 if q != p]
    return it("Em que pessoa está a forma %s (%s)?" % (g(f), L.TNAME[t]), L.PNAME[p], w,
              "%s está na %s: %s %s." % (g(f), L.PNAME[p], "ele/ela" if p == 2 else "eles/elas" if p == 5 else L.PERS[p], f))


def infinitivo_de(R, tenses, verbs=None):
    vs = verbs or REG + IRRV
    v = R.choice(vs)
    t = R.choice(tenses)
    p = R.choice(P4)
    f = L.form(v, t, p)
    if any(f in L.forms(o, tt) for o in COMPL if o != v for tt in L.FN):
        return None
    same = [o for o in vs if o != v and L.conj(o) == L.conj(v)]
    other = [o for o in vs if o != v and o not in same]
    w = R.sample(same, 2) + [R.choice(other)] if len(same) >= 2 and other else R.sample([o for o in vs if o != v], 3)
    return it("Qual é o infinitivo da forma verbal %s?" % g(f), v, w, "%s é uma forma do verbo %s (%s)." % (g(f), g(v), L.TNAME[t]))


def conjugacao_de(R, verbs=None):
    v = R.choice(verbs or list(COMPL) + ["cair", "sorrir", "construir", "vender", "beber"])
    a = L.conj_num(v)
    e = {"ar": "Termina em -ar: 1ª conjugação.", "er": "Termina em -er: 2ª conjugação.", "ir": "Termina em -ir: 3ª conjugação."}[L.conj(v)]
    if v == "pôr":
        e = "O verbo pôr (e seus derivados, como compor e repor) pertence à 2ª conjugação: vem do antigo «poer»."
    return it("A que conjugação pertence o verbo %s?" % g(v), a, [x for x in ("1ª conjugação", "2ª conjugação", "3ª conjugação", "4ª conjugação") if x != a], e)


def participio(R, verbs=None):
    v = R.choice(verbs or list(L.PART_IRR) + ["falar", "comer", "partir", "vender", "dormir", "estudar"])
    a = L.part(v)
    st = v[:-2] if v != "pôr" else "p"
    pool = [st + "ado", st + "ido", st + "ito", st + "to", st + "eito"]
    w = _w3(R, a, pool)
    if not w:
        return None
    return it("Qual é o particípio do verbo %s?" % g(v), a, w, "Particípio de %s: %s (eu tenho %s)." % (g(v), g(a), a))


def gerundio(R):
    v = R.choice(list(COMPL))
    a = L.gerund(v)
    st = v[:-2] if v != "pôr" else "p"
    w = _w3(R, a, [st + "ando", st + "endo", st + "indo", v + "do", st + "ondo"])
    return it("Qual é o gerúndio do verbo %s?" % g(v), a, w, "Gerúndio: %s (estou %s)." % (g(a), a)) if w else None


# ------------------------------------------------------------ substantivos
def plural(R, kinds=None):
    rows = [x for x in L.NOMES if kinds is None or any(x[0].endswith(k) for k in kinds)]
    s, p, gg = R.choice(rows)
    pool = [s + "s", s + "es", s[:-1] + "is" if s[-1] in "lm" else s + "is"]
    if s.endswith("ão"):
        pool += [s[:-2] + "ões", s[:-2] + "ães", s[:-2] + "ãos"]
    if s.endswith("m"):
        pool += [s + "s", s[:-1] + "ns", s + "es"]
    if s.endswith("l"):
        pool += [s[:-1] + "is", s + "es", s + "s", s[:-2] + "éis", s[:-2] + "eis"]
    if s.endswith(("s", "x")):
        pool += [s + "es", s + "ses", s[:-1] + "es"]
    pool = [x for x in pool if x != p]
    w = _w3(R, p, pool)
    if not w:
        return None
    art = "os" if gg == "m" else "as"
    return it("Qual é o plural de %s?" % g(s), p, w, "%s → %s %s. %s" % (g(s), art, p, L.plural_rule(s)))


def tagq(R, bank, cats, q, defs=None, rev=None, lab=None, ask=None):
    s = R.choice(bank)
    plain, spans = parse(s)
    spans = [(t, c) for t, c in spans if c in (ask or cats)]
    if not spans:
        return None
    if rev and R.random() < 0.35:
        c = R.choice(sorted({c for _, c in spans}))
        good = [t for t, cc in spans if cc == c]
        if len(good) != 1:
            return None
        _, allsp = parse(s)
        w = sorted({t for t, cc in allsp if cc != c and t != good[0]})
        if len(w) < 3:
            return None
        w = R.sample(w, 3)
        lc = lab[c] if lab else c
        return it(rev % (g(plain), lc), good[0], w, "%s é %s.%s" % (g(good[0]), lc, (" " + defs[c]) if defs and c in defs else ""))
    t, c = R.choice(spans)
    if sum(1 for tt, _ in spans if tt == t) > 1:
        return None
    w = _w3(R, c, cats)
    if not w:
        return None
    return it(q % (g(plain), g(t)), c, w, "%s é %s.%s" % (g(t), lab[c] if lab else c, (" " + defs[c]) if defs and c in defs else ""))


def parse(s):
    spans = re.findall(r"\[([^|\]]+)\|([^\]]+)\]", s)
    plain = re.sub(r"\[([^|\]]+)\|[^\]]+\]", r"\1", s)
    return plain, spans


import br_por_bank as B  # noqa: E402


def classe(R, cats=None, rev=True, ask=None):
    c = cats or B.POS_CATS
    return tagq(R, B.POS, c, "Na frase %s, qual é a classe gramatical de %s?", B.POS_DEF,
                "Na frase %s, qual palavra é %s?" if rev else None, B.POS_LAB, ask)


def termo(R, cats=None, rev=True, ask=None):
    c = cats or B.TER_CATS
    return tagq(R, B.TER, c, "Na oração %s, qual é a função sintática de %s?", B.TER_DEF,
                "Na oração %s, qual é %s?" if rev else None, B.TER_LAB, ask)


# ------------------------------------------------------------ acentuação
STRIP = str.maketrans("áéíóúâêôàãõ", "aeiouaeoaao")


def strip_acc(w):
    return w.translate(STRIP)


SWAP = {"á": "â", "â": "á", "é": "ê", "ê": "é", "ó": "ô", "ô": "ó", "í": "i", "ú": "u", "ã": "a", "õ": "o"}


def acento_bad(w):
    out = set()
    out.add(strip_acc(w))
    for i, c in enumerate(w):
        if c in SWAP:
            out.add(w[:i] + SWAP[c] + w[i + 1:])
    base = strip_acc(w)
    vs = [i for i, c in enumerate(base) if c in "aeiou"]
    acc = {"a": "á", "e": "é", "i": "í", "o": "ó", "u": "ú"}
    for i in vs:
        cand = base[:i] + acc[base[i]] + base[i + 1:]
        out.add(cand)
    out.discard(w)
    return sorted(out)


def acentos(words):
    def mk(R):
        w = R.choice(words)
        bad = acento_bad(w)
        if len(bad) < 3:
            return None
        if R.random() < 0.6:
            return it("Qual é a forma correta, com o acento certo?", w, R.sample(bad, 3), "Escreve-se %s." % g(w))
        b = R.choice(bad)
        return it("Qual palavra está acentuada de forma errada?", b, R.sample([x for x in words if x != w], 3), "O certo é %s." % g(w))
    return mk


def precisa(acc, noacc, why=None):
    """acc: palavras acentuadas; noacc: palavras que se escrevem sem acento。mostra tudo sem acento"""
    def mk(R):
        if R.random() < 0.55:
            a = R.choice(acc)
            w = R.sample(noacc, 3)
            e = "Escreve-se %s%s; %s não levam acento." % (g(a), (" (" + why[a] + ")") if why and a in why else "", ", ".join(g(x) for x in w))
            return it("Escritas sem acento, qual destas palavras deveria ter acento gráfico?", strip_acc(a), w, e)
        a = R.choice(noacc)
        w = R.sample(acc, 3)
        return it("Escritas sem acento, qual destas palavras NÃO leva acento gráfico?", a, [strip_acc(x) for x in w],
                  "%s não leva acento; as outras se escrevem %s." % (g(a), ", ".join(g(x) for x in w)))
    return mk


def achar(R, cat, bank=None, lab=None):
    """só a pergunta inversa: «Na frase …, qual palavra é um adjetivo?»"""
    bank = bank or B.POS
    lab = lab or B.POS_LAB
    s = R.choice(bank)
    plain, spans = parse(s)
    good = [t for t, c in spans if c == cat]
    if len(good) != 1:
        return None
    w = sorted({t for t, c in spans if c != cat and t != good[0]})
    if len(w) < 3:
        return None
    return it("Na frase %s, qual palavra é %s?" % (g(plain), lab[cat]), good[0], R.sample(w, 3), "%s é %s." % (g(good[0]), lab[cat]))


def lac(rows, q="Complete: %s"):
    """rows: [(frase com ____, resposta, [erradas…], explicação)]。erradas ≥ 3"""
    return lacuna(rows, q)
