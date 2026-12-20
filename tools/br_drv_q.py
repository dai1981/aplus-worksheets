# -*- coding: utf-8 -*-
"""Questões com imagem para o simulado do Detran (drv.py br): placas, semáforos e marcas na pista."""
from sci_common import item
import br_drv_signs as S
from us_dmv import near, dot, cap

KINDS = ["uma placa de regulamentação", "uma placa de advertência", "uma placa de indicação", "uma placa de obras"]


def kind(k):
    return S.GROUP_NAMES[S.SIGNS[k]["group"]]


def meaning(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = cap(S.SIGNS[k]["meaning"])
        w = near(R, [cap(S.SIGNS[x]["meaning"]) for x in pool if x != k], a)
        if not w:
            return None
        q = R.choice(["O que significa esta placa?", "O que indica esta placa?", "Qual é o significado desta placa?"])
        return item(S.one(k) + q, dot(a), [dot(x) for x in w], "É a placa «%s»: %s." % (S.SIGNS[k]["name"], S.SIGNS[k]["meaning"]))
    return f


def action(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = S.SIGNS[k]["action"]
        w = near(R, [S.SIGNS[x]["action"] for x in pool if x != k and S.SIGNS[x]["action"] != a], a)
        if not w:
            return None
        q = R.choice(["Você vê esta placa. O que você deve fazer?", "Como você deve agir diante desta placa?", "O que fazer ao ver esta placa?"])
        return item(S.one(k) + q, a, w, "A placa «%s» indica que %s. %s" % (S.SIGNS[k]["name"], S.SIGNS[k]["meaning"], a))
    return f


def name(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = S.SIGNS[k]["name"]
        w = near(R, [S.SIGNS[x]["name"] for x in pool if x != k], a)
        if not w:
            return None
        return item(S.one(k) + R.choice(["Qual é o nome desta placa?", "Como se chama esta placa?"]), a, w,
                    "É a placa «%s»: %s." % (a, S.SIGNS[k]["meaning"]))
    return f


def group_of(keys):
    def f(R, lv):
        k = R.choice(keys)
        a = kind(k)
        w = [x for x in KINDS if x != a]
        R.shuffle(w)
        return item(S.one(k) + "A que grupo pertence esta placa?", cap(a), [cap(x) for x in w[:3]],
                    "A placa «%s» é %s." % (S.SIGNS[k]["name"], a))
    return f


def pick(keys, pool, per=4):
    used = {}

    def f(R, lv):
        k = R.choice(keys)
        if used.get(k, 0) >= per:
            return None
        others = [x for x in pool if x != k and S.SIGNS[x]["meaning"] != S.SIGNS[k]["meaning"]]
        order = [k] + R.sample(others, 3)
        R.shuffle(order)
        letter = "ABCD"[order.index(k)]
        it = item("Qual placa significa: «%s»?%s" % (S.SIGNS[k]["meaning"], S.board(order)), letter, [x for x in "ABCD" if x != letter],
                  "A placa %s é «%s». As outras: %s." % (letter, S.SIGNS[k]["name"],
                                                       "; ".join("%s = %s" % ("ABCD"[i], S.SIGNS[x]["name"]) for i, x in enumerate(order) if x != k)))
        it["key"] = ",".join(order)
        used[k] = used.get(k, 0) + 1
        return it
    return f


def odd_kind(keys, pool, per=3):
    used = {}

    def f(R, lv):
        k = R.choice(keys)
        if used.get(k, 0) >= per:
            return None
        kk = kind(k)
        others = [x for x in pool if kind(x) != kk]
        order = [k] + R.sample(others, 3)
        R.shuffle(order)
        letter = "ABCD"[order.index(k)]
        it = item("Qual destas placas é %s?%s" % (kk, S.board(order)), letter, [x for x in "ABCD" if x != letter],
                  "A placa %s («%s») é %s. %s" % (letter, S.SIGNS[k]["name"], kk,
                                                 " ".join("A %s é %s." % ("ABCD"[i], kind(x)) for i, x in enumerate(order) if x != k)))
        it["key"] = ",".join(order)
        used[k] = used.get(k, 0) + 1
        return it
    return f


def pair(keys, per=6):
    used = {}

    def f(R, lv):
        a, b = R.sample(keys, 2)
        if used.get(a, 0) >= per or used.get(b, 0) >= per:
            return None
        ma, mb = S.SIGNS[a]["name"], S.SIGNS[b]["name"]
        o1, o2 = R.sample([S.SIGNS[x]["name"] for x in keys if x not in (a, b)], 2)
        ans = "1: %s; 2: %s" % (ma, mb)
        w = ["1: %s; 2: %s" % (mb, ma), "1: %s; 2: %s" % (ma, o1), "1: %s; 2: %s" % (o2, mb)]
        svg = ("<div class='qfig'><svg viewBox='0 0 210 128' class='nv' role='img' aria-label='duas placas' data-pf='lg'>"
               "<g>%s</g><g transform='translate(110 0)'>%s</g>%s%s</svg></div>" % (S.sign(a), S.sign(b), S.T(50, 122, "1", 16, "#333"), S.T(160, 122, "2", 16, "#333")))
        it = item("Quais nomes correspondem às placas 1 e 2?" + svg, ans, w,
                  "A placa 1 é «%s»: %s. A placa 2 é «%s»: %s." % (ma, S.SIGNS[a]["meaning"], mb, S.SIGNS[b]["meaning"]))
        it["key"] = a + "," + b
        used[a] = used.get(a, 0) + 1
        used[b] = used.get(b, 0) + 1
        return it
    return f


SHAPES = [("um círculo branco com borda vermelha", "regulamenta: proíbe, obriga ou limita algo"),
          ("um octógono vermelho com a palavra PARE", "obriga a parar"),
          ("um triângulo com o vértice para baixo e borda vermelha", "obriga a dar a preferência"),
          ("um losango amarelo com símbolo preto", "adverte sobre um perigo adiante"),
          ("um losango laranja", "avisa sobre obras na pista"),
          ("um retângulo verde com letras brancas", "orienta o destino numa rodovia"),
          ("um quadrado azul com um desenho branco", "indica um serviço auxiliar, como posto ou pronto-socorro"),
          ("um retângulo marrom", "indica um atrativo turístico")]


def shape(R, lv):
    s, m = R.choice(SHAPES)
    if R.random() < 0.5:
        w = [x[1] for x in SHAPES if x[0] != s]
        R.shuffle(w)
        return item("Uma placa tem esta forma: %s. O que ela faz?" % s, cap(m), [cap(x) for x in w[:3]], "%s: %s." % (cap(s), m))
    w = [cap(x[0]) for x in SHAPES if x[0] != s]
    R.shuffle(w)
    return item("Qual placa %s?" % m, cap(s), w[:3], "%s %s." % (cap(s), m))


# ---------- semáforos ----------
def lights(R, lv):
    key, st, nm, act = R.choice(S.LIGHTS)
    if R.random() < 0.6:
        w = near(R, [x[3] for x in S.LIGHTS if x[0] != key] + ["Seguir sem reduzir, porque você sempre tem a preferência.",
                                                              "Avançar devagar até o meio do cruzamento."], act)
        return item(S.light_svg(st) + "O semáforo está como na imagem. O que você faz?", act, w,
                    "No Brasil a ordem é verde, amarelo, vermelho e de novo verde. %s" % act)
    w = [cap(x[2]) for x in S.LIGHTS if x[0] != key] + ["A luz amarela intermitente"]
    R.shuffle(w)
    return item(S.light_svg(st) + "Que luz mostra este semáforo?", cap(nm), w[:3], "É %s. %s" % (nm, act))


SEQ = ["verde", "amarelo", "vermelho", "verde"]


def sequence(R, lv):
    i = R.randrange(3)
    a = cap(SEQ[i + 1])
    w = [x for x in ["Vermelho", "Vermelho e amarelo juntos", "Verde", "Amarelo", "Amarelo intermitente"] if x != a]
    R.shuffle(w)
    return item("Num semáforo comum, qual luz acende logo depois do %s?" % SEQ[i], a, w[:3],
                "A ordem é verde, amarelo, vermelho e de novo verde.")


FRENTE = ["um trator lento", "um caminhão", "um ciclista", "uma colheitadeira", "um ônibus", "uma carroça", "um ciclomotor"]
OBJ = [("ultrapassar esse veículo", "ultrapassar"), ("virar à esquerda numa estrada de terra", "virar à esquerda"), ("fazer o retorno", "fazer o retorno")]


def lane(R, lv):
    k = R.choice(list(S.CENTRE))
    want, nm = R.choice(OBJ)
    v = R.choice(FRENTE)
    ok = S.may_cross(k)
    a = "Sim, se não houver perigo" if ok else "Não, não posso cruzar esta linha"
    w = [x for x in ["Sim, se não houver perigo", "Não, não posso cruzar esta linha", "Sim, com o pisca-alerta ligado",
                     "Sim, se antes eu buzinar", "Sim, se o veículo da frente estiver devagar"] if x != a]
    R.shuffle(w)
    return item(S.centre_svg(k) + "Você está no carro azul, atrás de %s. No centro da pista há %s. Você quer %s. Pode cruzar a linha?"
                % (v, S.CENTRE[k][0], want), a, w[:3],
                "A linha amarela seccionada pode ser cruzada se não houver perigo. A linha contínua não pode ser cruzada, por exemplo para %s; "
                "na linha dupla vale a linha do seu lado." % nm)
