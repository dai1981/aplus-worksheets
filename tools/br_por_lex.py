# -*- coding: utf-8 -*-
"""Língua Portuguesa: léxico（conjugação, plural, gênero, sílabas）。"""

# ------------------------------------------------------------ verbos
# pessoas: 0 eu, 1 tu, 2 ele/ela/você, 3 nós, 4 vós, 5 eles/elas/vocês
PERS = ["eu", "tu", "ele", "nós", "vós", "eles"]
PNAME = ["1ª pessoa do singular", "2ª pessoa do singular", "3ª pessoa do singular",
         "1ª pessoa do plural", "2ª pessoa do plural", "3ª pessoa do plural"]
TNAME = {"pres": "presente do indicativo", "pps": "pretérito perfeito do indicativo", "pim": "pretérito imperfeito do indicativo",
         "pmq": "pretérito mais-que-perfeito do indicativo", "fpr": "futuro do presente", "fpt": "futuro do pretérito",
         "sp": "presente do subjuntivo", "si": "pretérito imperfeito do subjuntivo", "sf": "futuro do subjuntivo"}
TSHORT = {"pres": "presente", "pps": "pretérito perfeito", "pim": "pretérito imperfeito", "fpr": "futuro do presente",
          "fpt": "futuro do pretérito", "sp": "presente do subjuntivo", "si": "imperfeito do subjuntivo", "sf": "futuro do subjuntivo",
          "pmq": "mais-que-perfeito"}
ACC = {"a": "á", "e": "é", "i": "í", "o": "ô", "u": "ú"}

IRR = {
    "ser": dict(pres="sou és é somos sois são", pps="fui foste foi fomos fostes foram", pim="era eras era éramos éreis eram",
                sp="seja sejas seja sejamos sejais sejam"),
    "estar": dict(pres="estou estás está estamos estais estão", pps="estive estiveste esteve estivemos estivestes estiveram",
                  sp="esteja estejas esteja estejamos estejais estejam"),
    "ter": dict(pres="tenho tens tem temos tendes têm", pps="tive tiveste teve tivemos tivestes tiveram", pim="tinha tinhas tinha tínhamos tínheis tinham"),
    "ir": dict(pres="vou vais vai vamos ides vão", pps="fui foste foi fomos fostes foram", sp="vá vás vá vamos vades vão"),
    "fazer": dict(pres="faço fazes faz fazemos fazeis fazem", pps="fiz fizeste fez fizemos fizestes fizeram", fut="far"),
    "dizer": dict(pres="digo dizes diz dizemos dizeis dizem", pps="disse disseste disse dissemos dissestes disseram", fut="dir"),
    "trazer": dict(pres="trago trazes traz trazemos trazeis trazem", pps="trouxe trouxeste trouxe trouxemos trouxestes trouxeram", fut="trar"),
    "poder": dict(pres="posso podes pode podemos podeis podem", pps="pude pudeste pôde pudemos pudestes puderam"),
    "querer": dict(pres="quero queres quer queremos quereis querem", pps="quis quiseste quis quisemos quisestes quiseram",
                   sp="queira queiras queira queiramos queirais queiram"),
    "saber": dict(pres="sei sabes sabe sabemos sabeis sabem", pps="soube soubeste soube soubemos soubestes souberam",
                  sp="saiba saibas saiba saibamos saibais saibam"),
    "ver": dict(pres="vejo vês vê vemos vedes veem", pps="vi viste viu vimos vistes viram"),
    "vir": dict(pres="venho vens vem vimos vindes vêm", pps="vim vieste veio viemos viestes vieram", pim="vinha vinhas vinha vínhamos vínheis vinham"),
    "dar": dict(pres="dou dás dá damos dais dão", pps="dei deste deu demos destes deram", sp="dê dês dê demos deis deem"),
    "pôr": dict(pres="ponho pões põe pomos pondes põem", pps="pus puseste pôs pusemos pusestes puseram", pim="punha punhas punha púnhamos púnheis punham", fut="por"),
    "ler": dict(pres="leio lês lê lemos ledes leem", pps="li leste leu lemos lestes leram"),
    "ouvir": dict(pres="ouço ouves ouve ouvimos ouvis ouvem"),
    "pedir": dict(pres="peço pedes pede pedimos pedis pedem"),
    "dormir": dict(pres="durmo dormes dorme dormimos dormis dormem"),
    "sair": dict(pres="saio sais sai saímos saís saem", pps="saí saíste saiu saímos saístes saíram", pim="saía saías saía saíamos saíeis saíam",
                 sf="sair saíres sair sairmos sairdes saírem"),
    "perder": dict(pres="perco perdes perde perdemos perdeis perdem"),
    "haver": dict(pres="hei hás há havemos haveis hão", pps="houve houveste houve houvemos houvestes houveram",
                  sp="haja hajas haja hajamos hajais hajam"),
}
for _v in IRR.values():
    for _k in list(_v):
        if _k != "fut":
            _v[_k] = _v[_k].split()


def conj(v):
    if v == "pôr":
        return "er"
    return v[-2:]


def conj_num(v):
    return {"ar": "1ª conjugação", "er": "2ª conjugação", "ir": "3ª conjugação"}[conj(v)]


def _soft(stem, before):
    """ortografia: car → qu, gar → gu, çar → c diante de e; cer → ç, ger/gir → j diante de a/o"""
    if before == "e":
        if stem.endswith("c"):
            return stem[:-1] + "qu"
        if stem.endswith("g"):
            return stem[:-1] + "gu"
        if stem.endswith("ç"):
            return stem[:-1] + "c"
    else:
        if stem.endswith("c"):
            return stem[:-1] + "ç"
        if stem.endswith("g"):
            return stem[:-1] + "j"
    return stem


def _pres(v):
    if v in IRR and "pres" in IRR[v]:
        return IRR[v]["pres"]
    r, c = v[:-2], conj(v)
    if c == "ar":
        return [r + "o", r + "as", r + "a", r + "amos", r + "ais", r + "am"]
    first = _soft(r, "o") + "o"
    if c == "er":
        return [first, r + "es", r + "e", r + "emos", r + "eis", r + "em"]
    return [first, r + "es", r + "e", r + "imos", r + "is", r + "em"]


def _pps(v):
    if v in IRR and "pps" in IRR[v]:
        return IRR[v]["pps"]
    r, c = v[:-2], conj(v)
    if c == "ar":
        return [_soft(r, "e") + "ei", r + "aste", r + "ou", r + "amos", r + "astes", r + "aram"]
    if c == "er":
        return [r + "i", r + "este", r + "eu", r + "emos", r + "estes", r + "eram"]
    return [r + "i", r + "iste", r + "iu", r + "imos", r + "istes", r + "iram"]


def _pim(v):
    if v in IRR and "pim" in IRR[v]:
        return IRR[v]["pim"]
    r, c = v[:-2], conj(v)
    if c == "ar":
        return [r + "ava", r + "avas", r + "ava", r + "ávamos", r + "áveis", r + "avam"]
    return [r + "ia", r + "ias", r + "ia", r + "íamos", r + "íeis", r + "iam"]


def _fstem(v):
    if v in IRR and "fut" in IRR[v]:
        return IRR[v]["fut"]
    return v


def _fpr(v):
    s = _fstem(v)
    return [s + "ei", s + "ás", s + "á", s + "emos", s + "eis", s + "ão"]


def _fpt(v):
    s = _fstem(v)
    return [s + "ia", s + "ias", s + "ia", s + "íamos", s + "íeis", s + "iam"]


def _sp(v):
    if v in IRR and "sp" in IRR[v]:
        return IRR[v]["sp"]
    r = _pres(v)[0][:-1]
    if conj(v) == "ar":
        r = _soft(r, "e")
        e = ["e", "es", "e", "emos", "eis", "em"]
    else:
        e = ["a", "as", "a", "amos", "ais", "am"]
    return [r + x for x in e]


def _tstem(v):
    """tema do pretérito: eles fizeram → fize"""
    return _pps(v)[5][:-3]


def _acc_last(s):
    for i in range(len(s) - 1, -1, -1):
        if s[i] in ACC:
            return s[:i] + ACC[s[i]] + s[i + 1:]
    return s


def _acc_t(v):
    t = _tstem(v)
    if t[-1] in "áéíóúâêô":
        return t
    if conj(v) == "er" and t.endswith("e") and (v not in IRR or "pps" not in IRR[v] or v == "ler"):
        return t[:-1] + "ê"
    return _acc_last(t)


def _si(v):
    t = _tstem(v)
    return [t + "sse", t + "sses", t + "sse", _acc_t(v) + "ssemos", _acc_t(v) + "sseis", t + "ssem"]


def _sf(v):
    if v in IRR and "sf" in IRR[v]:
        return IRR[v]["sf"]
    t = _tstem(v)
    return [t + "r", t + "res", t + "r", t + "rmos", t + "rdes", t + "rem"]


def _pmq(v):
    t = _tstem(v)
    return [t + "ra", t + "ras", t + "ra", _acc_t(v) + "ramos", _acc_t(v) + "reis", t + "ram"]


FN = {"pres": _pres, "pps": _pps, "pim": _pim, "fpr": _fpr, "fpt": _fpt, "sp": _sp, "si": _si, "sf": _sf, "pmq": _pmq}


def forms(v, t):
    return FN[t](v)


def form(v, t, p):
    return FN[t](v)[p]


PART_IRR = {"fazer": "feito", "dizer": "dito", "ver": "visto", "vir": "vindo", "pôr": "posto", "abrir": "aberto", "escrever": "escrito",
            "cobrir": "coberto", "ganhar": "ganho", "gastar": "gasto", "pagar": "pago"}


def part(v):
    if v in PART_IRR:
        return PART_IRR[v]
    return v[:-2] + ("ado" if conj(v) == "ar" else "ido")


def gerund(v):
    return (v[:-1] if v != "pôr" else "po") + "ndo"


# ------------------------------------------------------------ substantivos: (singular, plural, gênero)
NOMES = [("casa", "casas", "f"), ("livro", "livros", "m"), ("mesa", "mesas", "f"), ("menino", "meninos", "m"), ("flor", "flores", "f"),
         ("mar", "mares", "m"), ("luz", "luzes", "f"), ("nariz", "narizes", "m"), ("rapaz", "rapazes", "m"), ("país", "países", "m"),
         ("mês", "meses", "m"), ("lápis", "lápis", "m"), ("ônibus", "ônibus", "m"), ("tórax", "tórax", "m"), ("vírus", "vírus", "m"),
         ("tênis", "tênis", "m"), ("pires", "pires", "m"), ("homem", "homens", "m"), ("jardim", "jardins", "m"), ("trem", "trens", "m"),
         ("som", "sons", "m"), ("álbum", "álbuns", "m"), ("animal", "animais", "m"), ("jornal", "jornais", "m"), ("papel", "papéis", "m"),
         ("anel", "anéis", "m"), ("hotel", "hotéis", "m"), ("pastel", "pastéis", "m"), ("funil", "funis", "m"), ("barril", "barris", "m"),
         ("fóssil", "fósseis", "m"), ("réptil", "répteis", "m"), ("anzol", "anzóis", "m"), ("farol", "faróis", "m"), ("lençol", "lençóis", "m"),
         ("caracol", "caracóis", "m"), ("sol", "sóis", "m"), ("pão", "pães", "m"), ("cão", "cães", "m"), ("alemão", "alemães", "m"),
         ("capitão", "capitães", "m"), ("mão", "mãos", "f"), ("irmão", "irmãos", "m"), ("cidadão", "cidadãos", "m"), ("órgão", "órgãos", "m"),
         ("cristão", "cristãos", "m"), ("leão", "leões", "m"), ("limão", "limões", "m"), ("balão", "balões", "m"), ("avião", "aviões", "m"),
         ("botão", "botões", "m"), ("caminhão", "caminhões", "m"), ("melão", "melões", "m"), ("coração", "corações", "m"),
         ("chapéu", "chapéus", "m"), ("troféu", "troféus", "m"), ("pneu", "pneus", "m"), ("herói", "heróis", "m"), ("degrau", "degraus", "m"),
         ("colher", "colheres", "f"), ("mulher", "mulheres", "f"), ("cartaz", "cartazes", "m"), ("raiz", "raízes", "f"), ("cor", "cores", "f"),
         ("açúcar", "açúcares", "m"), ("túnel", "túneis", "m"), ("móvel", "móveis", "m"), ("gás", "gases", "m"), ("mamão", "mamões", "m")]
NOME = {s: (p, g) for s, p, g in NOMES}


def plural_rule(s):
    p = NOME[s][0]
    if p == s:
        return "Termina em s ou x e não é oxítona: o plural não muda, só o artigo (o %s, os %s)." % (s, s)
    if s.endswith("ão"):
        return "As palavras em -ão têm três plurais (-ões, -ães, -ãos); é preciso conhecer cada uma: %s → %s." % (s, p)
    if s.endswith("m"):
        return "Palavras terminadas em m trocam o m por ns: %s → %s." % (s, p)
    if s.endswith(("al", "ol", "ul", "el")):
        return "Palavras em -al, -el, -ol e -ul trocam o l por is: %s → %s." % (s, p)
    if s.endswith("il"):
        return "Em -il: oxítonas trocam o l por s (funil → funis); paroxítonas trocam -il por -eis (fóssil → fósseis)."
    if s.endswith(("r", "z", "s")):
        return "Palavras terminadas em r, z e s (oxítonas e monossílabos) ganham -es: %s → %s." % (s, p)
    return "Acrescenta-se s: %s → %s." % (s, p)


# ------------------------------------------------------------ sílabas（sílaba tônica em MAIÚSCULAS）
SIL = ("PÃO MÃE SOL MAR FLOR LUZ PÉ CÉU CHÁ TREM REI PAI "
       "ca-FÉ ja-ca-RÉ so-FÁ ba-Ú pa-ÍS a-vi-ÃO ma-ra-cu-JÁ a-ba-ca-XI sa-CI ta-TU u-ru-BU a-NEL pa-PEL ra-PAZ ca-LOR a-MOR "
       "fe-LIZ pin-CEL a-ni-MAL fu-NIL co-ra-ÇÃO ja-bu-TI pa-le-TÓ vo-VÓ vo-VÔ pi-co-LÉ chu-CHU nas-CER des-CER ca-mi-NHÃO a-DEUS "
       "CA-sa BO-la ME-sa GA-to ca-DER-no bo-NE-ca ja-NE-la es-CO-la me-NI-no a-MI-go LÁ-pis TÁ-xi a-ÇÚ-car FÁ-cil a-MÁ-vel "
       "CAR-ro CHA-ve FI-lho NI-nho QUEI-jo PEI-xe CAI-xa MUI-to a-BE-lha pa-LHA-ço gi-RA-fa ca-CHOR-ro ba-NA-na for-MI-ga "
       "bor-bo-LE-ta pi-PO-ca sa-Ú-de ra-I-nha co-E-lho sa-Í-da ju-Í-zo pis-CI-na ex-ce-LEN-te FLE-cha BLU-sa PRA-to LI-vro "
       "PLAN-ta ad-vo-GA-do RIT-mo ab-SUR-do ga-LI-nha mo-RAN-go cri-AN-ça OU-ro COU-ve pas-sa-RI-nho tra-ves-SEI-ro "
       "PÁS-sa-ro LÂM-pa-da MÁ-gi-co MÉ-di-co MÚ-si-ca ÁR-vo-re PÉ-ta-la SÁ-ba-do Ô-ni-bus FÓS-fo-ro MÁ-qui-na PÚ-bli-co "
       "SA-po BO-ca PA-to MA-la DA-do VA-ca FA-ca PI-pa BO-lo SU-co to-MA-te ma-CA-co ca-VA-lo LU-a pe-TE-ca a-ba-CA-te "
       "re-LÂM-pa-go XÍ-ca-ra ma-te-MÁ-ti-ca HÁ-bi-to es-PÍ-ri-to RÁ-pi-do Ó-cu-los SÍ-la-ba").split()


def _low(s):
    return s.lower()


SILAB = {}
for _w in SIL:
    _sy = _w.split("-")
    _t = [i for i, x in enumerate(_sy) if x != x.lower()]
    assert len(_t) == 1, _w
    _plain = "".join(_sy).lower()
    SILAB[_plain] = ("-".join(_sy).lower(), _t[0], len(_sy))


def tonic_class(w):
    sep, t, n = SILAB[w]
    if n == 1:
        return "monossílaba"
    k = n - 1 - t
    return {0: "oxítona", 1: "paroxítona", 2: "proparoxítona"}[k]


def n_name(n):
    return {1: "monossílaba", 2: "dissílaba", 3: "trissílaba"}.get(n, "polissílaba")
