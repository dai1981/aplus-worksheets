# -*- coding: utf-8 -*-
"""Simulado Detran, parte 2: preferência, velocidade e distância, ultrapassagem e circulação, parada e estacionamento (drv.py br legislacao-de-transito)."""
import drv
import br_drv_signs as S
import br_drv_q as Q
from sci_common import item
from br_drv_d1 import ctx, pick3, GEN, WX, brl, multa, NAT

U = lambda *a, **k: drv.U("br", *a, **k)
GENP = GEN + ["Você vai visitar seus pais no interior.", "Você leva a família para a praia."]


GENV = ["", "É dia e a pista está seca.", "Você está numa cidade que não conhece.", "Você está numa aula prática com o instrutor.",
        "O trânsito está tranquilo.", "Não há nenhuma placa por perto."]


def the(o):
    return ("o " + o[3:]) if o.startswith("um ") else (("a " + o[4:]) if o.startswith("uma ") else o)


def nat_txt(n_, f=1):
    p, _ = NAT[n_]
    return "infração %s (%d pontos, %s)" % (n_, p, multa(n_, f))


# ================================================================ preferência e cruzamentos
PREF_QA = [
    ("Num cruzamento sem sinalização, quem tem a preferência?", "O veículo que vem pela direita do condutor", ["O veículo que vem pela esquerda",
     "O veículo maior", "Quem chegar primeiro e buzinar"], "Art. 29, III, c: nos demais casos, a preferência é de quem vem pela direita."),
    ("Numa rotatória sem sinalização, quem tem a preferência?", "Quem já está circulando na rotatória", ["Quem vai entrar na rotatória",
     "Quem vem pela direita para entrar", "O veículo maior"], "Art. 29, III, b: no caso de rotatória, a preferência é de quem circula por ela."),
    ("Uma rodovia cruza uma estrada de terra sem sinalização. Quem tem a preferência?", "Quem está circulando pela rodovia",
     ["Quem vem pela estrada de terra", "Quem vem pela direita, em qualquer caso", "O veículo mais pesado"],
     "Art. 29, III, a: se apenas um dos fluxos vem de rodovia, a preferência é de quem circula por ela."),
    ("Uma ambulância com sirene e luz vermelha ligadas vem atrás de você. O que fazer?", "Deixar livre a faixa da esquerda, indo para a direita e parando se preciso",
     ["Acelerar para ficar à frente dela", "Parar onde estiver, mesmo no meio da pista", "Ligar o pisca-alerta e seguir na mesma faixa"],
     "Art. 29, VII: os condutores devem deixar livre a passagem pela faixa da esquerda, indo para a direita da via e parando, se necessário."),
    ("Você sai de uma garagem para a rua. Quem tem a preferência?", "Os veículos e pedestres que estão na rua e na calçada",
     ["Você, porque está saindo", "Quem vier pela sua esquerda", "Quem buzinar primeiro"],
     "Art. 36: quem entra na via vindo de um lote lindeiro (garagem, estacionamento) dá a preferência a veículos e pedestres."),
    ("Ao virar numa rua, há um pedestre atravessando. O que fazer?", "Dar a preferência ao pedestre", ["Buzinar para ele apressar",
     "Passar à frente dele se ele estiver no meio", "Passar devagar por trás dele"],
     "Nas conversões o pedestre que atravessa a via tem a preferência."),
    ("O que fazer ao se aproximar de uma faixa de pedestres sem semáforo com uma pessoa esperando?", "Parar e deixar a pessoa atravessar",
     ["Seguir, porque não há semáforo", "Buzinar para a pessoa esperar", "Reduzir e passar antes dela"],
     "Deixar de dar a preferência ao pedestre na faixa é infração gravíssima."),
    ("Para virar à direita, como você deve se posicionar?", "O mais próximo possível do bordo direito da pista", ["No centro da pista",
     "Na faixa da esquerda", "No acostamento"], "Art. 38, I: para virar à direita, aproxime-se o mais possível do bordo direito."),
    ("Numa via de mão dupla, como se posicionar para virar à esquerda?", "Junto ao eixo central da pista, do seu lado", ["Junto ao bordo direito",
     "Na contramão", "No acostamento da esquerda"], "Art. 38, II: em via de mão dupla, aproxime-se do eixo ou da linha divisória."),
    ("Numa via de sentido único, como se posicionar para virar à esquerda?", "Junto ao bordo esquerdo da pista", ["Junto ao bordo direito",
     "No meio da pista", "Na calçada"], "Art. 38, II: em via de sentido único, aproxime-se do bordo esquerdo."),
    ("Quando você deve ligar a seta (luz indicadora de direção)?", "Com antecedência, antes de virar ou mudar de faixa", ["Só durante a manobra",
     "Só à noite", "Só quando houver outro veículo atrás"], "Deixar de indicar com antecedência a manobra é infração grave."),
    ("Num cruzamento com semáforo apagado, o que vale?", "As placas do local e, se não houver, a preferência de quem vem pela direita",
     ["Quem chegar primeiro passa", "Quem estiver na via mais larga passa", "Todos devem buzinar"], "Sem semáforo, valem as regras gerais de preferência."),
]
PREF_TF = [
    "num cruzamento sem sinalização a preferência é de quem vem pela [direita|esquerda|via mais larga|frente]",
    "numa rotatória sem sinalização a preferência é de quem [já circula por ela|vai entrar nela|vem pela direita para entrar|tem o veículo maior]",
    "quando só um dos fluxos vem de rodovia, a preferência é de quem [circula pela rodovia|vem da estrada secundária|vem pela direita|chega primeiro]",
    "ao ouvir a sirene de uma ambulância, deve-se deixar livre a faixa da [esquerda|direita|ônibus|acostamento]",
    "quem sai de uma garagem para a via deve [dar a preferência|ter a preferência|buzinar e sair|ligar o farol alto]",
    "para virar à direita, aproxime-se do bordo [direito|esquerdo|central|oposto]",
    "numa via de mão dupla, para virar à esquerda, aproxime-se do [eixo central|bordo direito|acostamento|meio-fio da direita]",
    "deixar de dar a preferência ao pedestre na faixa é infração [gravíssima|leve|média|que não tem multa]",
    "a seta deve ser ligada [com antecedência|só durante a manobra|depois da manobra|só à noite]",
    ("o pedestre que atravessa tem a preferência quando o veículo vira", "o veículo que vira tem sempre a preferência sobre o pedestre"),
    ("com o semáforo apagado vale a regra geral de preferência", "com o semáforo apagado passa quem chegar primeiro"),
]

POS = ["sua direita", "sua esquerda", "frente"]


def crossing(R, lv):
    kind = R.choice(["simples", "simples", "rotatoria", "rodovia"])
    if kind == "rotatoria":
        a = "O veículo que já circula na rotatória"
        w = ["Você, porque vai entrar", "O veículo que vem pela sua direita para entrar", "Quem buzinar primeiro"]
        return item("Você vai entrar numa rotatória sem placas. Um carro já circula nela e se aproxima. Quem tem a preferência?", a, w,
                    "Art. 29, III, b: na rotatória a preferência é de quem circula por ela.")
    if kind == "rodovia":
        a = "O veículo que circula pela rodovia"
        w = ["Você, porque vem pela direita dele", "Você, porque chegou primeiro", "O veículo mais leve"]
        return item("Você sai de uma estrada de terra e chega a uma rodovia, num local sem placas. Um carro passa pela rodovia. Quem tem a preferência?", a, w,
                    "Art. 29, III, a: a preferência é de quem circula pela rodovia.")
    o = R.choice(["um carro", "uma moto", "um caminhão", "uma caminhonete", "um ônibus"])
    side = R.choice(["direita", "esquerda"])
    if side == "direita":
        a = "%s, porque vem pela sua direita" % the(o).capitalize()
        w = ["Você, porque o seu carro é menor", "Você, porque chegou primeiro", "Quem buzinar primeiro"]
        if o in ("um caminhão", "um ônibus"):
            w[0] = "Você, porque o seu carro é mais rápido"
    else:
        a = "Você, porque %s vem pela sua esquerda" % the(o)
        w = ["%s, porque é maior" % the(o).capitalize(), "%s, porque vem pela esquerda" % the(o).capitalize(), "Quem buzinar primeiro"]
    return item("Num cruzamento sem placas nem semáforo, %s chega pela sua %s ao mesmo tempo que você. Quem tem a preferência?" % (o, side), a, w,
                "Art. 29, III, c: sem sinalização, a preferência é de quem vem pela direita do condutor.")


SIGNQ = {"pare": "uma placa PARE", "dp": "uma placa «Dê a preferência»", None: "nenhuma placa"}
VEH = ["um carro", "uma moto", "um caminhão", "uma caminhonete", "um ônibus", "uma van"]


def crossing2(R, lv):
    mine = R.choice(["pare", "dp", None])
    other = R.choice(["pare", "dp", None]) if mine is None else None
    o = R.choice(VEH)
    side = R.choice(["direita", "esquerda"])
    if mine:
        a = "%s, porque há %s para você" % (the(o).capitalize(), SIGNQ[mine])
        why = "Quem tem a placa PARE ou «Dê a preferência» deve deixar passar os veículos da outra via, venham de onde vierem."
    elif other:
        a = "Você, porque a placa obriga o outro veículo a dar a preferência"
        why = "A placa do outro lado obriga %s a dar a preferência a você, mesmo vindo pela direita." % the(o)
    elif side == "direita":
        a = "%s, porque vem pela sua direita" % the(o).capitalize()
        why = "Sem placas, vale a regra da direita (art. 29, III, c)."
    else:
        a = "Você, porque %s vem pela sua esquerda" % the(o)
        why = "Sem placas, vale a regra da direita (art. 29, III, c): você está à direita do outro veículo."
    w = pick3(R, ["%s, porque vem pela sua direita" % the(o).capitalize(), "Você, porque %s vem pela sua esquerda" % the(o),
                  "%s, porque há %s para você" % (the(o).capitalize(), SIGNQ["pare"]), "Você, porque a placa obriga o outro veículo a dar a preferência",
                  "Quem chegar primeiro ao centro do cruzamento", "O veículo maior"], a)
    q = "Num cruzamento sem semáforo, %s. %s chega pela sua %s, %s. Quem tem a preferência?" % (
        "na sua via há %s" % SIGNQ[mine] if mine else "na sua via não há placa", o.capitalize(), side, "e na via dele há %s" % SIGNQ[other] if other else "e na via dele não há placa")
    return item(q, a, w, why)


EMERG = ["uma ambulância", "um caminhão dos bombeiros", "uma viatura da polícia", "uma viatura do SAMU"]


def emergency(R, lv):
    v = R.choice(EMERG)
    k = R.randrange(3)
    if k == 0:
        a = "Não, só tem a preferência com a sirene e a luz vermelha intermitente ligadas"
        w = ["Sim, sempre", "Sim, se for dia", "Sim, se estiver na faixa da esquerda"]
        return item("%s vem atrás de você com a sirene e as luzes desligadas. Ela tem a preferência de passagem?" % v.capitalize(), a, w,
                    "Art. 29, VII: os veículos de emergência têm preferência quando em serviço de urgência e identificados por alarme sonoro e luz vermelha intermitente.")
    if k == 1:
        a = "Vou para a direita e paro se for preciso, deixando a faixa da esquerda livre"
        w = ["Acelero para ficar na frente", "Paro no meio da faixa onde estou", "Ligo o pisca-alerta e continuo na faixa da esquerda"]
        f = R.choice(["na faixa da esquerda", "numa rua de duas faixas", "numa avenida movimentada", "na rodovia"])
        return item("Você está %s quando %s se aproxima por trás com a sirene e a luz vermelha ligadas. O que você faz?" % (f, v), a, w,
                    "Art. 29, VII, a: deixe livre a faixa da esquerda, indo para a direita da via e parando, se necessário.")
    a = "Aguardo e deixo o veículo de emergência passar, sem avançar o sinal vermelho de forma perigosa"
    w = ["Avanço o sinal vermelho rapidamente para abrir caminho", "Fico parado e buzino", "Dou ré sem olhar"]
    return item("Você está parado no sinal vermelho e %s com sirene ligada precisa passar. O que é mais seguro?" % v, a, w,
                "Facilite a passagem com segurança; não crie outro perigo para abrir caminho.")


PED = [("Um pedestre espera na faixa sem semáforo.", "Paro e deixo o pedestre atravessar"),
       ("Um pedestre já está atravessando na faixa sem semáforo.", "Paro e espero ele terminar a travessia"),
       ("O seu semáforo ficou verde, mas um idoso ainda não terminou a travessia.", "Espero o idoso terminar a travessia"),
       ("Você vai virar à direita e há pedestres atravessando a rua em que vai entrar.", "Dou a preferência aos pedestres"),
       ("Uma criança corre para a rua atrás de uma bola.", "Freio e paro, porque pode vir uma criança atrás"),
       ("Um cego com bengala branca está parado na esquina.", "Reduzo e paro se ele for atravessar")]


def pedestrian(R, lv):
    s, a = R.choice(PED)
    w = pick3(R, ["Buzino para apressar a travessia", "Passo devagar pela frente", "Sigo, porque o verde é meu",
                  "Passo por trás sem parar", "Acelero para passar antes"], a)
    return item(s + " O que você faz?", a, w,
                "O pedestre tem a preferência na faixa, nas conversões e quando não terminou a travessia, mesmo que o semáforo mude (art. 70). "
                "Deixar de dar a preferência ao pedestre na faixa é infração gravíssima.")


TURN = [("virar à direita", "Aproximar-se do bordo direito da pista"), ("virar à esquerda numa via de mão dupla", "Aproximar-se do eixo central, do seu lado"),
        ("virar à esquerda numa via de sentido único", "Aproximar-se do bordo esquerdo da pista")]


def turn(R, lv):
    t, a = R.choice(TURN)
    w = pick3(R, [x[1] for x in TURN] + ["Ficar no meio da pista e virar rápido", "Entrar no acostamento antes de virar"], a)
    return item("Você vai %s. Como deve se posicionar antes da manobra?" % t, a, w,
                "Art. 38: para virar à direita, bordo direito; à esquerda em mão dupla, eixo central; à esquerda em sentido único, bordo esquerdo.")


# ================================================================ velocidade e distância
VEL_QA = [
    ("Sem placa, qual é o limite numa via urbana de trânsito rápido?", "80 km/h", ["60 km/h", "100 km/h", "70 km/h"], "Art. 61: trânsito rápido 80, arterial 60, coletora 40, local 30."),
    ("Sem placa, qual é o limite numa via arterial?", "60 km/h", ["80 km/h", "40 km/h", "50 km/h"], "Art. 61: vias arteriais, 60 km/h."),
    ("Sem placa, qual é o limite numa via coletora?", "40 km/h", ["30 km/h", "60 km/h", "50 km/h"], "Art. 61: vias coletoras, 40 km/h."),
    ("Sem placa, qual é o limite numa via local?", "30 km/h", ["40 km/h", "20 km/h", "50 km/h"], "Art. 61: vias locais, 30 km/h."),
    ("Sem placa, qual é o limite de um carro numa rodovia de pista dupla?", "110 km/h", ["100 km/h", "120 km/h", "90 km/h"],
     "Art. 61: rodovias de pista dupla, 110 km/h para automóveis, camionetas e motocicletas; 90 km/h para os demais veículos."),
    ("Sem placa, qual é o limite de um carro numa rodovia de pista simples?", "100 km/h", ["110 km/h", "90 km/h", "80 km/h"],
     "Art. 61: rodovias de pista simples, 100 km/h para automóveis, camionetas e motocicletas; 90 km/h para os demais."),
    ("Sem placa, qual é o limite de um caminhão numa rodovia?", "90 km/h", ["110 km/h", "100 km/h", "80 km/h"], "Os demais veículos têm limite de 90 km/h nas rodovias."),
    ("Sem placa, qual é o limite numa estrada (via rural não pavimentada)?", "60 km/h", ["40 km/h", "80 km/h", "30 km/h"], "Art. 61: estradas, 60 km/h."),
    ("Qual é a velocidade mínima numa via?", "Metade da velocidade máxima", ["Um terço da velocidade máxima", "20 km/h em qualquer via",
     "Não existe velocidade mínima"], "Art. 62: a velocidade mínima não pode ser inferior à metade da máxima, respeitadas as condições da via."),
    ("O que é a regra dos dois segundos?", "Manter pelo menos dois segundos de distância do veículo da frente", ["Parar dois segundos na placa PARE",
     "Ligar a seta dois segundos antes", "Frear por dois segundos antes da curva"], "Escolha um ponto fixo: quando o veículo da frente passar por ele, conte dois segundos."),
    ("Com chuva, o que acontece com a distância de seguimento?", "Deve ser maior, porque a frenagem fica mais longa", ["Pode ser menor",
     "Continua igual", "Não importa com chuva"], "Com pista molhada, aumente a distância (por exemplo, quatro segundos)."),
    ("O que é a distância de parada?", "A distância de reação mais a distância de frenagem", ["Só a distância de frenagem", "A distância até o próximo semáforo",
     "A distância entre dois carros parados"], "Distância de parada = o que o carro anda enquanto você reage + o que anda freando."),
    ("Se a velocidade dobra, o que acontece com a distância de frenagem?", "Fica cerca de quatro vezes maior", ["Fica duas vezes maior", "Fica igual",
     "Fica pela metade"], "A frenagem cresce com o quadrado da velocidade."),
]
VEL_TF = [
    "sem placa, o limite numa via de trânsito rápido é [80 km/h|60 km/h|100 km/h|110 km/h]",
    "sem placa, o limite numa via arterial é [60 km/h|80 km/h|40 km/h|30 km/h]",
    "sem placa, o limite numa via coletora é [40 km/h|60 km/h|30 km/h|80 km/h]",
    "sem placa, o limite numa via local é [30 km/h|40 km/h|60 km/h|20 km/h]",
    "sem placa, um carro numa rodovia de pista dupla pode andar até [110 km/h|100 km/h|120 km/h|90 km/h]",
    "sem placa, um carro numa rodovia de pista simples pode andar até [100 km/h|110 km/h|80 km/h|120 km/h]",
    "sem placa, caminhões e ônibus nas rodovias podem andar até [90 km/h|110 km/h|100 km/h|120 km/h]",
    "a velocidade mínima é [a metade da máxima|um terço da máxima|sempre 20 km/h|igual à máxima]",
    "a distância de seguimento mínima recomendada em pista seca é de [dois segundos|meio segundo|dez segundos|um metro]",
    "se a velocidade dobra, a distância de frenagem fica [cerca de quatro vezes maior|duas vezes maior|igual|pela metade]",
    "ultrapassar o limite em até 20% é infração [média|leve|grave|gravíssima]",
    "ultrapassar o limite em mais de 50% é infração gravíssima, com multa multiplicada por [três|dez|cinco|dois] e suspensão",
    ("a placa de velocidade vale mais do que o limite geral da via", "o limite geral da via vale mais do que a placa"),
    ("com chuva a distância de seguimento deve aumentar", "com chuva a distância de seguimento pode diminuir"),
]

VIA = [("uma via urbana de trânsito rápido", 80), ("uma via arterial", 60), ("uma via coletora", 40), ("uma via local", 30),
       ("uma rodovia de pista dupla", 110), ("uma rodovia de pista simples", 100), ("uma estrada não pavimentada", 60)]


def via_limit(R, lv):
    v, lim = R.choice(VIA)
    veh = "um carro"
    if "rodovia" in v and R.random() < 0.35:
        veh, lim = R.choice(["um caminhão", "um ônibus"]), 90
    k = R.randrange(3)
    if k == 0:
        a = "%d km/h" % lim
        w = ["%d km/h" % x for x in sorted({30, 40, 60, 80, 90, 100, 110, 120} - {lim})]
        R.shuffle(w)
        return item("Você dirige %s por %s sem placa de velocidade. Qual é o limite?" % (veh, v), a, w[:3],
                    "Art. 61: o limite em %s para %s é %d km/h." % (v, veh, lim))
    if k == 1:
        a = "%d km/h" % (lim // 2)
        w = ["%d km/h" % x for x in sorted({lim // 3, lim // 4, lim - 20, 20, 30} - {lim // 2}) if x > 0]
        R.shuffle(w)
        return item("Você dirige %s por %s sem placa. Qual é a velocidade mínima, com boas condições?" % (veh, v), a, w[:3],
                    "Art. 62: a mínima é a metade da máxima. Máxima %d km/h, mínima %d km/h." % (lim, lim // 2))
    sp = lim + R.choice([5, 8, 12, 15, 20, 25, 30, 35, 45, 55])
    p = (sp - lim) * 100.0 / lim
    nat = "média" if p <= 20 else ("grave" if p <= 50 else "gravíssima")
    a = "Sim, infração %s" % nat
    w = [x for x in ["Sim, infração média", "Sim, infração grave", "Sim, infração gravíssima", "Não, porque não há placa"] if x != a]
    return item("Você dirige %s a %d km/h por %s, sem placa. Comete infração?" % (veh, sp, v), a, w,
                "Sem placa vale o limite geral de %d km/h. O excesso é de %.0f%%: infração %s." % (lim, p, nat))


def follow(R, lv):
    v = R.choice([36, 54, 72, 90, 108])
    s = R.choice([2, 2, 3, 4])
    ms = v / 3.6
    d = ms * s
    a = "Cerca de %d metros" % round(d)
    w = ["Cerca de %d metros" % x for x in sorted({round(d / 2), round(d * 2), round(d) + 10, max(5, round(d) - 10), round(ms)} - {round(d)})]
    R.shuffle(w)
    cond = {2: "Com a pista seca você mantém dois segundos de distância.", 3: "Com a pista molhada você mantém três segundos.",
            4: "Com chuva forte você mantém quatro segundos."}[s]
    return item("Você está a %d km/h. %s Quantos metros, mais ou menos, isso representa?" % (v, cond), a, w[:3],
                "%d km/h ÷ 3,6 = %d m/s. %d m/s × %d s ≈ %d m." % (v, round(ms), round(ms), s, round(d)))


def reaction(R, lv):
    v = R.choice([36, 54, 60, 72, 80, 90, 100, 108])
    t = R.choice([1, 1, 1.5, 2])
    ms = v / 3.6
    d = ms * t
    a = "Cerca de %d metros" % round(d)
    w = ["Cerca de %d metros" % x for x in sorted({round(d / 2), round(d * 2), round(d) + 8, max(3, round(d) - 8)} - {round(d)})]
    R.shuffle(w)
    tt = ("%s segundo" % ("%g" % t).replace(".", ",")) + ("s" if t != 1 else "")
    return item("A %d km/h, você leva %s para reagir e começar a frear. Quanto o carro anda nesse tempo?" % (v, tt), a, w[:3],
                "%d ÷ 3,6 ≈ %s m/s. Em %s: cerca de %d m." % (v, ("%.1f" % ms).replace(".", ","), tt, round(d)))


def square(R, lv):
    d0 = R.choice([10, 12, 15, 20, 25])
    v0 = R.choice([30, 40, 50])
    f = R.choice([2, 3])
    v1 = v0 * f
    d1 = d0 * f * f
    a = "Cerca de %d metros" % d1
    w = ["Cerca de %d metros" % x for x in sorted({d0 * f, d0 * f + d0, d1 * 2, d0 * (f + 1)} - {d1})]
    R.shuffle(w)
    return item("Um carro a %d km/h precisa de %d m para frear. A %d km/h, na mesma pista, de quanto precisa, mais ou menos?" % (v0, d0, v1), a, w[:3],
                "A velocidade ficou %d vezes maior; a frenagem fica %d × %d = %d vezes maior: %d × %d = %d m." % (f, f, f, f * f, d0, f * f, d1))


# ================================================================ ultrapassagem e circulação
ULT_QA = [
    ("Por qual lado se ultrapassa outro veículo?", "Pela esquerda", ["Pela direita", "Pelo lado que estiver livre", "Pelo acostamento"],
     "Art. 29, IX: a ultrapassagem é feita pela esquerda."),
    ("Quando é permitido ultrapassar pela direita?", "Quando o veículo da frente indica que vai virar à esquerda", ["Sempre que a faixa da direita estiver livre",
     "Quando o veículo da frente estiver devagar", "Nunca"], "Art. 29, IX: a exceção é o veículo que indicou a intenção de entrar à esquerda."),
    ("Você está sendo ultrapassado. O que fazer?", "Manter-me na minha faixa e não acelerar", ["Acelerar para não ser ultrapassado",
     "Ir para o centro da pista", "Frear bruscamente"], "Art. 30: quem é ultrapassado deve manter-se na faixa e não aumentar a velocidade."),
    ("Onde é proibido ultrapassar?", "Em curvas e aclives sem visibilidade, pontes, viadutos, túneis e passagens de nível", ["Em retas com boa visibilidade",
     "Em rodovias de pista dupla", "Em qualquer lugar durante o dia"], "Art. 32: é proibido ultrapassar nesses locais e nas faixas de pedestres."),
    ("Qual distância lateral mínima ao ultrapassar uma bicicleta?", "1,5 metro", ["50 centímetros", "1 metro", "3 metros"],
     "Art. 201: deixar de guardar 1,5 m ao passar ou ultrapassar bicicleta é infração média."),
    ("Pode transitar pelo acostamento para escapar de um congestionamento?", "Não, é infração gravíssima", ["Sim, se estiver com pressa",
     "Sim, com o pisca-alerta ligado", "Sim, de dia"], "Transitar pelo acostamento é infração gravíssima, com multa multiplicada por três."),
    ("Na rodovia, qual faixa os veículos mais lentos devem usar?", "A faixa da direita", ["A faixa da esquerda", "O acostamento", "A faixa do meio sempre"],
     "Os veículos mais lentos usam a faixa da direita; a da esquerda é para ultrapassar e para os mais rápidos."),
    ("O farol baixo durante o dia é obrigatório onde?", "Nas rodovias de pista simples fora das cidades e nos túneis", ["Em todas as ruas da cidade",
     "Só em rodovias de pista dupla", "Em nenhum lugar"], "Lei 14.071/2020: de dia, farol baixo (ou luz diurna) em rodovias de pista simples fora do perímetro urbano."),
    ("Qual é a penalidade por ultrapassar pela contramão em linha amarela contínua?", "Infração gravíssima com multa multiplicada por cinco",
     ["Infração leve", "Infração média", "Só uma advertência"], "Art. 203, V: gravíssima, multa vezes cinco (R$ 1.467,35)."),
    ("Antes de ultrapassar, o que você deve verificar?", "Se a faixa está livre numa distância suficiente e se ninguém está ultrapassando você",
     ["Só se o veículo da frente está devagar", "Só se há placa permitindo", "Só se é dia"], "Art. 29, X: certificar-se de que a manobra é segura."),
    ("De que lado da pista você deve circular numa via de mão dupla?", "Do lado direito", ["Do lado esquerdo", "No centro", "No lado que estiver livre"],
     "Art. 29, I: a circulação é feita pelo lado direito da via."),
]
ULT_TF = [
    "a ultrapassagem é feita pela [esquerda|direita|qualquer lado livre|faixa de ônibus]",
    "quem está sendo ultrapassado deve [manter-se na faixa e não acelerar|acelerar|ir para a esquerda|frear bruscamente]",
    "ao ultrapassar uma bicicleta é preciso deixar pelo menos [1,5 m|50 cm|30 cm|5 m] de distância lateral",
    "transitar pelo acostamento é infração [gravíssima|leve|média|que não tem multa]",
    "é proibido ultrapassar em [pontes, viadutos e túneis|retas com boa visibilidade|rodovias de pista dupla|qualquer via à noite]",
    "nas rodovias os veículos mais lentos usam a faixa da [direita|esquerda|central|ônibus]",
    "de dia, nas rodovias de pista simples fora das cidades, é obrigatório o farol [baixo|alto|de neblina|desligado]",
    "ultrapassar pela contramão em linha amarela contínua tem multa multiplicada por [cinco|dois|três|dez]",
    "o veículo deve circular pelo lado [direito|esquerdo|central|que quiser] da via",
    ("pode-se ultrapassar pela direita o veículo que indicou que vai virar à esquerda", "nunca se pode ultrapassar pela direita"),
    ("antes de ultrapassar é preciso ver se ninguém está ultrapassando você", "antes de ultrapassar basta ligar a seta"),
]

WHERE = [("numa curva sem visibilidade", False), ("numa ponte", False), ("num viaduto", False), ("num túnel", False), ("numa passagem de nível", False),
         ("numa reta com boa visibilidade e linha seccionada", True), ("num aclive sem visibilidade", False), ("perto de uma faixa de pedestres", False),
         ("numa rodovia de pista dupla, pela faixa da esquerda livre", True)]
SLOW = ["um caminhão carregado", "um trator", "um ônibus", "um carro devagar", "uma carroça"]


def overtake(R, lv):
    w_, ok = R.choice(WHERE)
    v = R.choice(SLOW)
    a = "Sim, se a faixa estiver livre e a manobra for segura" if ok else "Não, é proibido ultrapassar nesse local"
    w = [x for x in ["Sim, se a faixa estiver livre e a manobra for segura", "Não, é proibido ultrapassar nesse local",
                     "Sim, se eu buzinar antes", "Sim, com o pisca-alerta ligado", "Sim, pela direita"] if x != a]
    R.shuffle(w)
    return item("Você está atrás de %s %s. Pode ultrapassar?" % (v, w_), a, w[:3],
                "Art. 32: é proibido ultrapassar em curvas e aclives sem visibilidade, pontes, viadutos, túneis, passagens de nível e faixas de pedestres." if not ok
                else "Com linha seccionada (ou faixa livre no mesmo sentido) e boa visibilidade a ultrapassagem é permitida, se for segura.")


def bike_gap(R, lv):
    g = R.choice([30, 50, 80, 100, 120, 150, 180, 200])
    ok = g >= 150
    a = "Sim" if ok else "Não, a distância mínima é 1,5 m"
    w = [x for x in ["Sim", "Não, a distância mínima é 1,5 m", "Não, a distância mínima é 3 m", "Sim, se buzinar antes"] if x != a]
    gg = ("%d cm" % g) if g < 100 else (("%g m" % (g / 100.0)).replace(".", ","))
    return item("Você ultrapassa um ciclista deixando %s de distância lateral. Está correto?" % gg, a, w,
                "Art. 201: ao passar ou ultrapassar bicicleta é preciso guardar pelo menos 1,5 m. Desrespeitar é infração média.")


# ================================================================ parada e estacionamento
EST = [
    ("na esquina, a menos de 5 m do alinhamento da via transversal", "média"),
    ("afastado do meio-fio entre 50 cm e 1 m", "leve"),
    ("afastado do meio-fio a mais de 1 m", "grave"),
    ("junto a um hidrante de incêndio", "média"),
    ("na calçada", "grave"),
    ("sobre uma ciclovia", "grave"),
    ("na frente de uma garagem com guia rebaixada", "média"),
    ("em fila dupla, ao lado de outro carro estacionado", "grave"),
    ("num ponto de ônibus", "média"),
    ("num viaduto", "grave"),
    ("numa curva", "grave"),
    ("onde há a placa «Proibido estacionar»", "média"),
    ("onde há a placa «Proibido parar e estacionar»", "grave"),
    ("numa vaga para idosos, sem a credencial", "gravíssima"),
    ("numa vaga para pessoas com deficiência, sem a credencial", "gravíssima"),
    ("no acostamento, sem motivo de força maior", "leve"),
]
EST_QA = [
    ("Como estacionar numa via?", "Paralelo ao meio-fio, no sentido do fluxo, a até 50 cm dele", ["Atravessado na pista", "Contra o sentido do fluxo",
     "A 2 metros do meio-fio"], "Art. 48: o veículo deve ficar paralelo ao bordo, no sentido do fluxo; a mais de 50 cm já é infração."),
    ("Antes de abrir a porta do carro estacionado, o que fazer?", "Verificar se não vem veículo, ciclista ou pedestre", ["Abrir logo para sair rápido",
     "Buzinar e abrir", "Abrir só a porta da esquerda"], "Art. 49: abrir a porta, deixá-la aberta ou descer sem se certificar é infração."),
    ("Ao estacionar numa ladeira, o que você deve fazer?", "Puxar o freio de mão e virar as rodas para o meio-fio, engatando uma marcha", ["Deixar em ponto morto",
     "Deixar as rodas retas e sem freio de mão", "Ligar o pisca-alerta e sair"], "As rodas viradas e o freio de mão evitam que o carro desça sozinho."),
    ("O carro quebrou na pista. O que fazer primeiro?", "Ligar o pisca-alerta e sinalizar com o triângulo", ["Sair andando para pedir ajuda",
     "Deixar como está e esperar", "Ficar dentro do carro com as luzes apagadas"], "Imobilização de emergência: pisca-alerta e triângulo para avisar quem vem atrás."),
    ("A que distância do ponto de ônibus é proibido estacionar quando não há sinalização no chão?", "De 10 metros antes a 10 metros depois do ponto",
     ["De 2 metros antes a 2 metros depois", "De 50 metros antes a 50 metros depois", "Só em cima do ponto"],
     "Art. 181, XIII: sem marcação, o trecho vai de 10 m antes a 10 m depois do marco do ponto."),
    ("Estacionar numa vaga de idoso sem a credencial é qual infração?", "Gravíssima", ["Leve", "Média", "Grave"],
     "Estacionar em vaga reservada a idosos ou pessoas com deficiência sem a credencial é infração gravíssima."),
    ("O que pode acontecer com o veículo estacionado em local proibido?", "Pode ser removido, além da multa", ["Nada, só a multa",
     "O motorista perde a CNH na hora", "O veículo é leiloado no mesmo dia"], "Várias infrações de estacionamento preveem a remoção do veículo."),
]
EST_TF = [
    "estacionar a menos de 5 m da esquina é infração [média|leve|grave|gravíssima]",
    "estacionar entre 50 cm e 1 m do meio-fio é infração [leve|média|grave|gravíssima]",
    "estacionar a mais de 1 m do meio-fio é infração [grave|leve|média|gravíssima]",
    "estacionar na calçada é infração [grave|leve|média|gravíssima]",
    "estacionar em fila dupla é infração [grave|leve|média|gravíssima]",
    "estacionar numa vaga de idoso sem credencial é infração [gravíssima|leve|média|grave]",
    "estacionar junto a um hidrante é infração [média|leve|grave|gravíssima]",
    "o veículo deve ser estacionado [paralelo ao meio-fio, no sentido do fluxo|contra o sentido do fluxo|atravessado na via|a 2 m do meio-fio]",
    "sem marcação no chão, é proibido estacionar de 10 m antes a 10 m depois do [ponto de ônibus|semáforo|posto de gasolina|hidrante]",
    "numa ladeira, as rodas devem ficar viradas para o [meio-fio|centro da pista|lado de cima|lado que quiser]",
    ("antes de abrir a porta é preciso ver se não vem ninguém", "pode-se abrir a porta a qualquer momento, porque o carro está parado"),
    ("estacionar em local proibido pode levar à remoção do veículo", "estacionar em local proibido nunca leva à remoção do veículo"),
]


def park(R, lv):
    w_, nat = R.choice(EST)
    k = R.randrange(3)
    if k == 0:
        a = "Infração %s" % nat
        w = [x for x in ["Infração leve", "Infração média", "Infração grave", "Infração gravíssima"] if x != a]
        return item("Você estaciona %s. Qual é a natureza da infração?" % w_, a, w, "Estacionar %s é %s." % (w_, nat_txt(nat)))
    if k == 1:
        p, _ = NAT[nat]
        a = "%d pontos" % p
        w = [x for x in ["3 pontos", "4 pontos", "5 pontos", "7 pontos"] if x != a]
        return item("Quantos pontos você recebe por estacionar %s?" % w_, a, w, "É %s." % nat_txt(nat))
    a = multa(nat)
    w = [multa(x) for x in NAT if x != nat]
    return item("Qual é o valor da multa por estacionar %s?" % w_, a, w, "É %s." % nat_txt(nat))


def kerb(R, lv):
    c = R.choice([10, 20, 30, 40, 45, 60, 70, 80, 90, 120, 150, 200])
    if c <= 50:
        a, why = "Nenhuma, está correto", "Até 50 cm do meio-fio o estacionamento está correto."
    elif c <= 100:
        a, why = "Infração leve", "De 50 cm a 1 m do meio-fio: infração leve (3 pontos)."
    else:
        a, why = "Infração grave", "A mais de 1 m do meio-fio: infração grave (5 pontos)."
    w = [x for x in ["Nenhuma, está correto", "Infração leve", "Infração média", "Infração grave", "Infração gravíssima"] if x != a]
    R.shuffle(w)
    cc = ("%d cm" % c) if c < 100 else (("%g m" % (c / 100.0)).replace(".", ","))
    return item("Você estaciona paralelo ao meio-fio, no sentido do fluxo, a %s dele. Que infração é essa?" % cc, a, w[:3], why)


OKP = ["numa vaga de estacionamento regulamentado, respeitando o horário", "junto ao meio-fio, numa rua sem placa de proibição",
       "numa vaga comum de um estacionamento", "a 10 m da esquina, junto ao meio-fio, numa rua sem placa"]


def where_ok(R, lv):
    a = R.choice(OKP)
    w = [x[0] for x in R.sample(EST, 3)]
    return item("Em qual destes locais você pode estacionar o seu carro?", a[0].upper() + a[1:], [x[0].upper() + x[1:] for x in w],
                "Os outros locais são proibidos: %s." % "; ".join(w))


def two(R, lv):
    (w1, n1), (w2, n2) = R.sample(EST, 2)
    p = NAT[n1][0] + NAT[n2][0]
    a = "%d pontos" % p
    w = ["%d pontos" % x for x in sorted({p - 1, p + 1, p + 2, max(3, p - 2), p + 3} - {p})]
    R.shuffle(w)
    return item("No mesmo mês, você é multado por estacionar %s e por estacionar %s. Quantos pontos soma?" % (w1, w2), a, w[:3],
                "%s: %d pontos. %s: %d pontos. Total: %d pontos." % (n1.capitalize(), NAT[n1][0], n2.capitalize(), NAT[n2][0], p))


UNITS = [
    U("preferencia-e-cruzamentos", 1, "Preferência, cruzamentos, rotatórias e conversões", "Preferência e cruzamentos",
      "Simulado Detran: preferência de passagem, cruzamentos sem sinalização, rotatórias, rodovias, ambulâncias, pedestres e conversões à direita e à esquerda. 1000 questões.",
      "Sem placa, a preferência é de quem vem pela direita", "Preferência em cruzamentos, rotatórias e rodovias, veículos de emergência, pedestres, saída de garagem e posicionamento nas conversões.",
      "Normas gerais de circulação: preferência de passagem e conversões (arts. 29, 36, 37 e 38 do CTB)",
      ["Sem sinalização: na <b>rotatória</b>, quem já circula nela; vindo de <b>rodovia</b>, quem está na rodovia; nos demais casos, quem vem pela <b>direita</b>.",
       "Diante de <b>ambulância</b>, bombeiros ou polícia com sirene: deixe livre a faixa da esquerda e vá para a direita.",
       "Para virar à <b>direita</b>, bordo direito. À <b>esquerda</b>: eixo central na mão dupla, bordo esquerdo no sentido único."],
      [("Num cruzamento sem placas, um caminhão vem pela sua direita. Quem passa primeiro?", ["Sem sinalização vale a regra da direita", "O caminhão está à sua direita"],
        "O caminhão")],
      ["Achar que o veículo maior tem a preferência.", "Entrar na rotatória antes de quem já está circulando.", "Ficar na faixa da esquerda quando a ambulância chega."],
      [("Quem tem a preferência num cruzamento sem placas?", "Quem vem pela direita, salvo na rotatória (quem circula nela) e na rodovia (quem circula por ela)."),
       ("O pedestre tem a preferência quando eu viro?", "Sim. Nas conversões o pedestre que atravessa tem a preferência.")],
      dict(qa=PREF_QA, tf=PREF_TF, topic="a preferência de passagem", w_roman=4, w_count=3),
      [(14, ctx(crossing, GEN)), (22, ctx(crossing2, GEN)), (12, ctx(emergency, GEN)), (12, ctx(pedestrian, GEN)), (12, ctx(turn, GEN)), (8, ctx(Q.meaning(["pare", "de-a-preferencia", "rotatoria", "cruzamento", "via-lateral", "intersecao-t"],
                                                                     S.keys()), GEN)), (8, Q.pick(["pare", "de-a-preferencia", "rotatoria", "cruzamento"], S.keys()))]),
    U("velocidade-e-distancia", 2, "Velocidade máxima e mínima, distância de seguimento e de parada", "Velocidade e distância",
      "Simulado Detran: limites de velocidade do art. 61 (80, 60, 40, 30, 110, 100, 90), velocidade mínima, regra dos dois segundos, distância de parada e excesso de velocidade. 1000 questões.",
      "Trânsito rápido 80, arterial 60, coletora 40, local 30", "Limites sem placa nas vias urbanas e rurais, velocidade mínima, distância de seguimento, reação, frenagem e penalidades.",
      "Limites de velocidade (arts. 61 e 62), distância de segurança (art. 29, II) e excesso de velocidade (art. 218)",
      ["Sem placa, na cidade: <b>80</b> (trânsito rápido), <b>60</b> (arterial), <b>40</b> (coletora) e <b>30 km/h</b> (local).",
       "Nas rodovias: carros <b>110</b> em pista dupla e <b>100</b> em pista simples; caminhões e ônibus <b>90</b>. Estradas de terra: <b>60</b>.",
       "A velocidade mínima é a <b>metade</b> da máxima. Mantenha pelo menos <b>dois segundos</b> de distância (mais com chuva)."],
      [("A 72 km/h, quantos metros são dois segundos de distância?", ["72 ÷ 3,6 = 20 m/s", "20 × 2 = 40 m"], "Cerca de 40 metros")],
      ["Achar que caminhão pode andar a 110 km/h na rodovia.", "Manter a mesma distância com chuva.", "Achar que dobrar a velocidade dobra a frenagem."],
      [("Qual é o limite sem placa numa via urbana?", "Depende do tipo de via: 80, 60, 40 ou 30 km/h (trânsito rápido, arterial, coletora, local)."),
       ("Existe velocidade mínima?", "Sim: a metade da máxima, quando as condições permitem.")],
      dict(qa=VEL_QA, tf=VEL_TF, topic="a velocidade e a distância"),
      [(24, ctx(via_limit, GENV)), (12, ctx(follow, GENP)), (10, ctx(reaction, GENP)), (10, ctx(square, WX))]),
    U("ultrapassagem-e-circulacao", 3, "Ultrapassagem, faixas, acostamento, farol baixo e ciclistas", "Ultrapassagem e circulação",
      "Simulado Detran: ultrapassagem pela esquerda, locais proibidos, linha contínua, acostamento, faixa da direita, farol baixo nas rodovias e 1,5 m do ciclista. 1000 questões.",
      "Ultrapasse pela esquerda e só com segurança", "Como e onde ultrapassar, como agir ao ser ultrapassado, faixas das rodovias, acostamento, farol baixo de dia e distância do ciclista.",
      "Normas de circulação e ultrapassagem (arts. 29, 30, 32, 33 e 40 do CTB) e infrações dos arts. 193, 201 e 203",
      ["A ultrapassagem é pela <b>esquerda</b>. Pela direita, só se o veículo da frente indicou que vai virar à esquerda.",
       "É proibido ultrapassar em <b>curvas e aclives sem visibilidade, pontes, viadutos, túneis, passagens de nível</b> e faixas de pedestres.",
       "Ao passar por um <b>ciclista</b>, deixe <b>1,5 m</b>. De dia, nas rodovias de <b>pista simples</b> fora das cidades, use o <b>farol baixo</b>."],
      [("Você ultrapassa um ciclista a 80 cm de distância. Está certo?", ["O mínimo é 1,5 m", "80 cm é menos que 1,5 m"], "Não, é infração média")],
      ["Ultrapassar pela direita na rodovia.", "Acelerar quando está sendo ultrapassado.", "Usar o acostamento para fugir do congestionamento."],
      [("Posso cruzar a linha amarela contínua para ultrapassar?", "Não. Ultrapassar pela contramão em linha contínua é gravíssima, com multa vezes cinco."),
       ("Quando o farol baixo é obrigatório de dia?", "Nas rodovias de pista simples fora das cidades e nos túneis (veículos sem luz diurna).")],
      dict(qa=ULT_QA, tf=ULT_TF, topic="a ultrapassagem e a circulação"),
      [(24, ctx(overtake, GENP)), (14, ctx(bike_gap, GEN)), (14, ctx(Q.lane, GEN))]),
    U("parada-e-estacionamento", 4, "Parada e estacionamento: locais proibidos, infrações e pontos", "Parada e estacionamento",
      "Simulado Detran: como estacionar, esquina a 5 m, meio-fio, calçada, fila dupla, ponto de ônibus, hidrante, vagas de idosos, infrações, pontos e valores das multas. 1000 questões.",
      "Paralelo ao meio-fio, no sentido do fluxo", "Como parar e estacionar, os locais proibidos e a natureza, os pontos e o valor de cada infração de estacionamento.",
      "Parada e estacionamento (arts. 47 a 49 do CTB) e infrações do art. 181",
      ["<b>Parada</b> é só para embarque ou desembarque. <b>Estacionamento</b> é ficar mais tempo.",
       "Estacione <b>paralelo ao meio-fio</b>, no sentido do fluxo, a até <b>50 cm</b> dele. Entre 50 cm e 1 m é leve; a mais de 1 m, grave.",
       "Pontos: <b>leve 3</b>, <b>média 4</b>, <b>grave 5</b>, <b>gravíssima 7</b>. Vaga de idoso ou de pessoa com deficiência sem credencial: <b>gravíssima</b>."],
      [("Você estaciona na calçada e, no mesmo mês, a 3 m da esquina. Quantos pontos soma?", ["Calçada: grave, 5 pontos", "Esquina: média, 4 pontos"], "9 pontos")],
      ["Estacionar a mais de 50 cm do meio-fio achando que está certo.", "Parar alguns minutos em fila dupla.", "Abrir a porta sem olhar o ciclista que vem atrás."],
      [("Quanto custam as multas?", "Leve R$ 88,38; média R$ 130,16; grave R$ 195,23; gravíssima R$ 293,47 (algumas com multiplicador)."),
       ("Posso estacionar no acostamento?", "Só por motivo de força maior, como uma pane. Sem motivo, é infração leve.")],
      dict(qa=EST_QA, tf=EST_TF, topic="a parada e o estacionamento"),
      [(30, ctx(park, GEN)), (6, two), (12, ctx(kerb, GEN)), (12, where_ok), (8, ctx(Q.meaning(["proibido-estacionar", "proibido-parar-estacionar", "estacionamento-regulamentado"], S.keys()), GEN))]),
]
