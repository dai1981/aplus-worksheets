# -*- coding: utf-8 -*-
"""Simulado Detran, parte 1: placas de regulamentação, de advertência e de indicação, semáforos, gestos do agente e marcas viárias (drv.py br sinalizacao)."""
import drv
import br_drv_signs as S
import br_drv_q as Q
from sci_common import item
from us_dmv import near

REG, ADV, OBR, IND = S.keys("regulamentacao"), S.keys("advertencia"), S.keys("obras"), S.keys("indicacao")
ALL = list(S.SIGNS)


def U(*a, **k):
    return drv.U("br", *a, **k)


def ctx(f, opts):
    def g(R, lv):
        it = f(R, lv)
        if it:
            c = R.choice(opts)
            if c:
                it["q"] = c + " " + it["q"]
        return it
    g.__name__ = f.__name__
    return g


def pick3(R, ws, a):
    w = [x for x in dict.fromkeys(ws) if x != a]
    R.shuffle(w)
    return w[:3] if len(w) >= 3 else None


GEN = ["", "Você dirige um carro de passeio.", "Você leva dois passageiros.", "Você dirige o carro de um amigo.", "Você está numa aula prática com o instrutor.",
       "Você vai para o trabalho.", "Você volta de uma viagem.", "Você está numa cidade que não conhece."]
WX = ["", "É noite.", "Está chovendo.", "Há neblina.", "É de manhã cedo.", "O sol está baixo e ofusca."]


def brl(x):
    s = "%.2f" % x
    i, d = s.split(".")
    i = int(i)
    t = "{:,}".format(i).replace(",", ".")
    return "R$ %s,%s" % (t, d)


# valores do art. 258 do CTB
NAT = {"leve": (3, 88.38), "média": (4, 130.16), "grave": (5, 195.23), "gravíssima": (7, 293.47)}


def multa(nat, fator=1):
    return brl(NAT[nat][1] * fator)


def speed_class(lim, v):
    """art. 218: até 20% média; de 20% a 50% grave; acima de 50% gravíssima x3 com suspensão"""
    p = (v - lim) * 100.0 / lim
    if p <= 20:
        return "média", 4, multa("média"), False
    if p <= 50:
        return "grave", 5, multa("grave"), False
    return "gravíssima", 7, multa("gravíssima", 3), True


# ================================================================ regulamentação
REG_QA = [
    ("Qual é a forma da placa «Parada obrigatória»?", "Um octógono vermelho com a palavra PARE", ["Um triângulo com o vértice para baixo",
     "Um círculo branco com borda vermelha", "Um losango amarelo"], "A placa R-1 é a única octogonal: fundo vermelho e a palavra PARE em branco."),
    ("O que você deve fazer diante da placa PARE?", "Parar totalmente, mesmo que a via esteja livre, e só seguir quando for seguro",
     ["Parar só se vier outro veículo", "Reduzir a velocidade sem parar se a via estiver livre", "Buzinar e passar devagar"],
     "Na parada obrigatória o veículo precisa parar por completo antes da linha de retenção."),
    ("O que você deve fazer diante da placa «Dê a preferência»?", "Reduzir e parar só se for preciso para dar a preferência",
     ["Parar sempre por três segundos", "Acelerar para entrar antes", "Buzinar para avisar"],
     "Com a placa R-2 você para apenas se vier veículo pela outra via."),
    ("O que indica uma placa circular branca com borda vermelha?", "Uma regulamentação: proibição, obrigação ou limite",
     ["Uma advertência de perigo", "Um serviço auxiliar", "Um atrativo turístico"],
     "As placas de regulamentação são, em geral, circulares, com fundo branco e borda vermelha."),
    ("O que indica a tarja vermelha diagonal numa placa de regulamentação?", "Que aquilo que está desenhado é proibido",
     ["Que aquilo que está desenhado é obrigatório", "Que a placa está fora de uso", "Que há uma obra adiante"],
     "A tarja vermelha indica proibição. Sem a tarja, a placa obriga ou permite (por exemplo, «Vire à direita» ou «Estacionamento regulamentado»)."),
    ("Com a placa «Proibido estacionar», você pode parar para um passageiro descer?", "Sim, a parada para embarque ou desembarque é permitida",
     ["Não, a parada também é proibida", "Sim, mas só à noite", "Não, só com o pisca-alerta ligado"],
     "A placa R-6a proíbe estacionar, mas não proíbe a parada para embarque ou desembarque."),
    ("Com a placa «Proibido parar e estacionar», você pode parar para um passageiro descer?", "Não, a parada também é proibida",
     ["Sim, por até um minuto", "Sim, se ficar ao volante", "Sim, com o pisca-alerta ligado"],
     "A placa R-6c (com um X) proíbe a parada e o estacionamento."),
    ("O que é «parada» no Código de Trânsito?", "A imobilização pelo tempo necessário para embarque ou desembarque de passageiros",
     ["Qualquer imobilização de até 10 minutos", "A imobilização com o motor desligado", "A imobilização durante a noite"],
     "Parada é a imobilização só pelo tempo estritamente necessário para embarque ou desembarque. Mais do que isso é estacionamento."),
    ("O que significa a placa «Sentido proibido»?", "Que é proibido entrar na via neste sentido", ["Que é proibido estacionar", "Que a via está fechada para pedestres",
     "Que é obrigatório parar"], "A placa R-3 tem fundo vermelho e uma faixa branca horizontal."),
    ("Qual é a diferença entre a placa «Sentido de circulação da via» e «Sentido proibido»?", "A primeira indica o sentido permitido; a segunda proíbe entrar",
     ["As duas proíbem entrar", "A primeira é de advertência e a segunda de indicação", "Não há diferença"],
     "R-24a mostra a seta do sentido em que se pode circular; R-3 proíbe a entrada naquele sentido."),
    ("Como é a placa «Estacionamento regulamentado»?", "Um círculo com borda vermelha e a letra E, sem tarja", ["Um quadrado azul com a letra P",
     "Um círculo com a letra E cortada por uma tarja", "Um losango amarelo com a letra E"],
     "Sem tarja, a letra E indica estacionamento permitido nas condições informadas na placa (horário, tempo, tipo de veículo)."),
    ("A placa «Velocidade máxima permitida» indica 60 km/h. Com chuva forte, o que você faz?", "Reduzo a velocidade abaixo de 60 km/h",
     ["Mantenho 60 km/h, porque é o limite", "Posso ir a 70 km/h com cuidado", "Ligo o pisca-alerta e mantenho 60 km/h"],
     "A placa indica o máximo. Com chuva, neblina ou pista ruim, a velocidade deve ser menor."),
    ("A placa «Proibido acionar buzina» vale para que situação?", "Para o trecho sinalizado, por exemplo perto de hospitais", ["Só para caminhões",
     "Só entre meia-noite e cinco horas", "Só em rodovias"], "A placa R-20 proíbe a buzina no trecho sinalizado."),
    ("A placa «Altura máxima permitida» mostra 3,5 m. Seu caminhão com a carga mede 3,8 m. O que fazer?", "Não passar e procurar outro caminho",
     ["Passar bem devagar", "Passar pelo centro da pista", "Pedir para alguém observar e passar"], "Com 3,8 m o veículo é mais alto do que o permitido."),
    ("Qual placa obriga você a seguir em frente?", "Um círculo com borda vermelha e uma seta para cima", ["Um quadrado azul com uma seta para cima",
     "Um losango amarelo com uma seta para cima", "Um círculo com uma seta para cima cortada por uma tarja"],
     "No Brasil as placas de obrigação também são circulares, com borda vermelha e sem tarja."),
]
REG_TF = [
    "a placa de parada obrigatória tem a forma de um [octógono|triângulo|círculo|losango]",
    "a placa «Dê a preferência» é um triângulo com o vértice para [baixo|cima|a esquerda|a direita]",
    "as placas de regulamentação têm, em geral, fundo [branco e borda vermelha|amarelo e borda preta|azul e borda branca|verde e letras brancas]",
    "a tarja vermelha diagonal numa placa de regulamentação indica [proibição|obrigação|advertência|indicação de serviço]",
    "a placa «Proibido estacionar» permite [a parada para embarque e desembarque|estacionar por até 30 minutos|estacionar à noite|estacionar com o pisca-alerta]",
    "a placa «Proibido parar e estacionar» tem a letra E cortada por [um X|uma tarja só|uma seta|um círculo]",
    "a placa «Sentido proibido» tem fundo [vermelho e uma faixa branca horizontal|branco e uma seta preta|azul e uma seta branca|amarelo e uma faixa preta]",
    "a placa «Velocidade máxima permitida» indica [o limite máximo|a velocidade recomendada|a velocidade mínima|a velocidade média]",
    "a placa «Proibido ultrapassar» proíbe [passar à frente de outros veículos|mudar de faixa para a direita|parar|virar à direita]",
    "na placa PARE o veículo deve [parar totalmente|apenas reduzir|buzinar|ligar o pisca-alerta]",
    ("as placas de obrigação, como «Vire à direita», também têm borda vermelha", "as placas de obrigação, como «Vire à direita», têm fundo azul"),
    ("a placa «Estacionamento regulamentado» não tem tarja", "a placa «Estacionamento regulamentado» tem uma tarja vermelha"),
    ("parada é a imobilização pelo tempo necessário para embarque ou desembarque", "parada é qualquer imobilização de até 10 minutos"),
]

STAT = [("proibido-parar-estacionar", "Proibido parar e estacionar"), ("proibido-estacionar", "Proibido estacionar")]
WANT = [("deixar um passageiro descer", "parada"), ("buscar uma criança que espera na calçada", "parada"), ("deixar a sua mãe na porta do hospital", "parada"),
        ("deixar o carro uma hora para fazer compras", "est"), ("ir à padaria e deixar o carro", "est"), ("deixar o carro a noite toda", "est"),
        ("esperar um amigo por 20 minutos com o motor ligado", "est")]


def halt_scene(R, lv):
    key, nm = R.choice(STAT)
    want, x = R.choice(WANT)
    if key == "proibido-parar-estacionar":
        a, why = "Não", "Esta placa proíbe parar e estacionar: você não pode imobilizar o veículo nem por um momento."
    elif x == "parada":
        a, why = "Sim", "É só o tempo de embarque ou desembarque. A placa proíbe estacionar, não parar."
    else:
        a, why = "Não", "Ficar mais tempo do que o embarque ou o desembarque é estacionar. A placa proíbe."
    w = {"Sim": ["Não", "Só com o pisca-alerta ligado", "Só com o motor desligado"],
         "Não": ["Sim", "Só com o pisca-alerta ligado", "Só com o motor desligado"]}[a]
    return item(S.one(key) + "Há esta placa. Você quer %s. É permitido?" % want, a, w, why)


DIAS = ["segunda-feira", "terça-feira", "quarta-feira", "quinta-feira", "sexta-feira", "sábado", "domingo"]


def panel(R, lv):
    ini, fim = R.choice([(7, 19), (8, 18), (9, 20), (7, 12), (14, 20)])
    dias = R.choice([("de segunda a sexta", range(5)), ("de segunda a sábado", range(6)), ("todos os dias", range(7))])
    d = R.randrange(7)
    h = R.choice([6, 7, 8, 10, 12, 13, 15, 18, 19, 21, 23])
    key = R.choice(["proibido-estacionar", "proibido-parar-estacionar"])
    ok = not (d in dias[1] and ini <= h < fim)
    a = "Sim, porque a proibição não vale neste dia e horário" if ok else "Não, porque a proibição vale neste dia e horário"
    w = [x for x in ["Sim, porque a proibição não vale neste dia e horário", "Não, porque a proibição vale neste dia e horário",
                     "Não, a proibição vale sempre", "Sim, mas só com o pisca-alerta ligado"] if x != a]
    return item(S.one(key) + "Abaixo da placa há uma informação complementar: «%s, %dh às %dh». Hoje é %s e são %dh. Você pode estacionar aí?"
                % (dias[0], ini, fim, DIAS[d], h), a, w,
                "A informação complementar limita a proibição a esses dias e horários. %s, %dh: a proibição %s."
                % (DIAS[d].capitalize(), h, "não vale" if ok else "vale"))


LIMS = [30, 40, 50, 60, 80, 90, 100, 110]


def speed_scene(R, lv):
    lim = R.choice(LIMS)
    pct = R.choice([5, 10, 15, 18, 25, 30, 40, 45, 55, 60, 70, 80])
    v = int(round(lim * (1 + pct / 100.0)))
    nat, pts, val, susp = speed_class(lim, v)
    over = (v - lim) * 100.0 / lim
    k = R.randrange(3)
    sg = S.one("velocidade-maxima-%d" % lim) if lim in (60, 80) else ""
    if k == 0:
        a = "Infração %s" % nat
        w = [x for x in ["Infração leve", "Infração média", "Infração grave", "Infração gravíssima"] if x != a]
        return item(sg + "O limite é %d km/h e o radar registrou %d km/h (velocidade já considerada). Qual é a natureza da infração?" % (lim, v), a, w,
                    "Excesso de %s%%: até 20%% é média, de 20%% a 50%% é grave e acima de 50%% é gravíssima." % ("%.0f" % over))
    if k == 1:
        a = "%s e %d pontos" % (val, pts)
        cands = ["%s e %d pontos" % (multa(n_), p_) for n_, (p_, _) in NAT.items()] + ["%s e 7 pontos" % multa("gravíssima", 3)]
        w = pick3(R, cands, a)
        return item(sg + "O limite é %d km/h e você foi registrado a %d km/h. Qual é a penalidade?" % (lim, v), a, w,
                    "Excesso de %.0f%%: infração %s, %s e %d pontos%s." % (over, nat, val, pts, ", além da suspensão do direito de dirigir" if susp else ""))
    a = "Sim" if susp else "Não"
    w = ["Não", "Só se for reincidente", "Só em rodovia"] if susp else ["Sim", "Sim, por 12 meses", "Sim, por 30 dias"]
    return item(sg + "Você passa a %d km/h onde o limite é %d km/h. Essa infração prevê a suspensão do direito de dirigir?" % (v, lim), a, w,
                "A suspensão está prevista só quando o excesso passa de 50%%. Aqui o excesso é de %.0f%%." % over)


# ================================================================ advertência
ADV_QA = [
    ("Qual é a forma das placas de advertência?", "Um losango (quadrado apoiado num vértice) amarelo com símbolos pretos",
     ["Um círculo branco com borda vermelha", "Um triângulo com borda vermelha", "Um retângulo verde"],
     "As placas de advertência são, em geral, losangos amarelos com borda e símbolos pretos."),
    ("Para que servem as placas de advertência?", "Para alertar sobre perigos ou condições da via adiante", ["Para proibir manobras",
     "Para indicar serviços", "Para mostrar o destino"], "Elas não proíbem nada: pedem atenção e redução da velocidade."),
    ("Qual é a cor de fundo das placas de obras?", "Laranja", ["Amarela", "Branca", "Azul"], "A sinalização temporária de obras usa o fundo laranja."),
    ("O que fazer diante da placa «Área escolar»?", "Reduzir a velocidade e estar pronto para parar", ["Buzinar para avisar as crianças",
     "Acelerar para passar logo", "Ligar o farol alto"], "Crianças podem atravessar de repente."),
    ("O que fazer antes de uma placa «Declive acentuado»?", "Reduzir a marcha antes da descida e usar o freio motor",
     ["Descer em ponto morto para economizar", "Frear sem parar até o fim", "Engatar a marcha mais alta"],
     "Descer em ponto morto (banguela) é proibido e perigoso; o freio motor ajuda a controlar a velocidade."),
    ("O que indica a Cruz de Santo André?", "O local de uma passagem de nível; o trem tem a preferência", ["Um cruzamento em que você tem a preferência",
     "Uma rua sem saída", "O fim das proibições"], "Diante da passagem de nível pare se vier trem e cruze só com os trilhos livres."),
    ("Um animal surge na pista à sua frente. O que é mais seguro?", "Frear firme mantendo o volante reto", ["Dar uma guinada brusca",
     "Acelerar para passar antes", "Soltar o volante"], "Uma guinada pode jogar o carro contra outro veículo ou fora da pista."),
    ("O que significa a placa «Pista escorregadia»?", "Que a pista pode ficar escorregadia, sobretudo com chuva", ["Que é obrigatório usar correntes",
     "Que há um lava-rápido", "Que é proibido ultrapassar"], "Reduza a velocidade e evite freadas e manobras bruscas."),
    ("A placa «Saliência ou lombada» avisa sobre o quê?", "Uma lombada adiante", ["Uma curva fechada", "Uma ponte estreita", "Um buraco na pista"],
     "Reduza a velocidade antes da lombada para não perder o controle nem danificar o veículo."),
    ("Diante da placa «Ponte estreita» vem um caminhão em sentido contrário. O que fazer?", "Reduzir e, se não houver espaço, esperar ele passar",
     ["Entrar primeiro porque você chegou antes", "Buzinar e passar", "Acelerar para passar antes"], "Numa ponte estreita só cabe um veículo com segurança."),
    ("O que você faz ao ver a placa «Semáforo à frente»?", "Reduzo e me preparo para parar", ["Acelero para pegar o verde", "Ligo o pisca-alerta",
     "Mudo para a faixa da esquerda"], "A placa avisa que há um semáforo depois de uma curva ou num local de pouca visibilidade."),
    ("O que significa a placa «Fim de pista dupla»?", "Que o canteiro central acaba e a pista passa a ter os dois sentidos",
     ["Que começa uma rodovia com canteiro", "Que a pista vai ficar só para ônibus", "Que termina a área urbana"],
     "Depois dela, os veículos em sentido contrário passam ao seu lado, sem canteiro."),
]
ADV_TF = [
    "as placas de advertência são losangos de fundo [amarelo|azul|branco|verde]",
    "a sinalização de obras tem o fundo [laranja|amarelo|azul|verde]",
    "a Cruz de Santo André marca o local de uma [passagem de nível|rotatória|ponte estreita|área escolar]",
    "na passagem de nível a preferência é [do trem|de quem chega primeiro|do veículo maior|de quem vem pela direita]",
    "descer uma serra em ponto morto é [proibido e perigoso|recomendado para economizar|permitido só de dia|obrigatório para caminhões]",
    "diante de uma placa de advertência o condutor deve [redobrar a atenção e reduzir a velocidade|parar sempre|buzinar|ligar o farol alto]",
    "diante de um animal na pista é mais seguro [frear sem desviar bruscamente|dar uma guinada|acelerar|soltar o volante]",
    "a placa «Área escolar» mostra [duas crianças|um ônibus|um semáforo|uma bicicleta]",
    "a placa «Trânsito de ciclistas» lembra que se ultrapassa o ciclista a pelo menos [1,5 m|50 cm|30 cm|5 m] de distância lateral",
    "a placa «Início de pista dupla» indica que adiante há [um canteiro central separando os sentidos|duas faixas no mesmo sentido para ônibus|uma rotatória|um pedágio]",
    ("as placas de advertência não proíbem nada", "as placas de advertência obrigam sempre a parar"),
    ("numa ponte estreita pode ser preciso esperar o veículo que vem em sentido contrário", "numa ponte estreita quem vem de carro tem sempre a preferência"),
]

HAZ = [("animais", "Animais que podem atravessar"), ("area-escolar", "Crianças perto de uma escola"), ("pista-escorregadia", "Pista escorregadia"),
       ("obras", "Obras na pista"), ("pedestres", "Pedestres atravessando"), ("ciclistas", "Ciclistas na via"),
       ("passagem-nivel", "Passagem de nível sem cancela"), ("declive-acentuado", "Uma descida forte"), ("estreitamento", "A pista fica mais estreita"),
       ("lombada", "Uma lombada"), ("semaforo-a-frente", "Um semáforo"), ("curva-acentuada", "Uma curva fechada à direita"),
       ("curva-em-s", "Duas curvas em sentidos opostos"), ("rotatoria", "Uma rotatória"), ("ponte-estreita", "Uma ponte estreita"),
       ("intersecao-t", "O fim da via, com saída para os dois lados"), ("fim-pista-dupla", "O fim do canteiro central")]


def hazard(R, lv):
    k, a = R.choice(HAZ)
    w = near(R, [x[1] for x in HAZ if x[0] != k], a)
    return item(S.one(k) + "Sobre que perigo esta placa avisa?", a, w, "Placa «%s»: %s." % (S.SIGNS[k]["name"], S.SIGNS[k]["meaning"]))


def dist_time(R, lv):
    d = R.choice([80, 100, 120, 150, 180, 200, 250])
    v = R.choice([36, 54, 60, 72, 80, 90, 100, 108])
    k = R.choice(ADV[:16])
    ms = v / 3.6
    s = round(d / ms)
    if s < 2:
        return None
    a = "Cerca de %d segundos" % s
    w = ["Cerca de %d segundos" % x for x in sorted({max(1, s - 3), s + 3, s * 2, max(1, s // 2), s + 6}) if x != s]
    R.shuffle(w)
    f = ("%.1f" % ms).replace(".", ",")
    return item(S.one(k) + "Você está a %d km/h e vê esta placa, colocada a %d m do perigo. Em quanto tempo, mais ou menos, você chega ao perigo se não reduzir?"
                % (v, d), a, w[:3], "%d km/h ÷ 3,6 ≈ %s m/s. %d ÷ %s ≈ %d segundos." % (v, f, d, f, s))


# ================================================================ indicação e cores
IND_QA = [
    ("Qual é a cor das placas de orientação de destino nas rodovias?", "Verde com letras brancas", ["Azul com letras brancas", "Marrom com letras brancas",
     "Amarela com letras pretas"], "Nas rodovias as placas de orientação de destino têm fundo verde."),
    ("Qual é a cor das placas de serviços auxiliares, como posto e pronto-socorro?", "Azul com desenho branco", ["Verde com desenho branco",
     "Marrom com desenho branco", "Laranja com desenho preto"], "Serviços auxiliares: fundo azul com pictograma branco."),
    ("Qual é a cor das placas de atrativos turísticos?", "Marrom", ["Verde", "Azul", "Amarela"], "Pontos turísticos e culturais usam fundo marrom."),
    ("Como são as placas educativas?", "Fundo branco com letras pretas", ["Fundo verde com letras brancas", "Fundo amarelo com letras pretas",
     "Fundo vermelho com letras brancas"], "As placas educativas trazem mensagens como «Use o cinto de segurança»."),
    ("O que indica a placa de identificação de rodovia com «BR»?", "Que a rodovia é federal", ["Que a rodovia é estadual", "Que a rodovia é municipal",
     "Que a rodovia é particular"], "BR identifica as rodovias federais; as estaduais usam a sigla do estado, por exemplo SP ou MG."),
    ("Para que serve um marco quilométrico?", "Para mostrar a localização na rodovia, útil para pedir socorro", ["Para indicar o limite de velocidade",
     "Para indicar a distância até o posto", "Para indicar o fim da rodovia"], "Informar o quilômetro ajuda o socorro a chegar mais rápido."),
    ("O que você deve fazer com uma placa de indicação de destino que aparece cedo, antes da saída?", "Escolher a faixa com antecedência",
     ["Mudar de faixa só em cima da saída", "Parar no acostamento para ler", "Ignorar até ver a saída"],
     "As placas de orientação aparecem antes para que você se posicione sem manobras bruscas."),
    ("As placas de obras são de qual grupo?", "Sinalização temporária de obras, com fundo laranja", ["Placas de indicação de serviços",
     "Placas educativas", "Placas de atrativos turísticos"], "Na sinalização de obras, as placas de advertência e de regulamentação podem ter fundo laranja."),
]
IND_TF = [
    "as placas de orientação de destino nas rodovias têm fundo [verde|azul|marrom|laranja]",
    "as placas de serviços auxiliares têm fundo [azul|verde|marrom|branco]",
    "as placas de atrativos turísticos têm fundo [marrom|verde|azul|amarelo]",
    "as placas educativas têm fundo [branco com letras pretas|azul com letras brancas|verde com letras brancas|amarelo com letras pretas]",
    "a sigla BR na placa de identificação indica uma rodovia [federal|estadual|municipal|particular]",
    "o marco quilométrico informa [a localização na rodovia|o limite de velocidade|o número de faixas|a cidade mais próxima]",
    "a sinalização de obras tem fundo [laranja|azul|verde|marrom]",
    ("a placa de indicação não proíbe nem obriga", "a placa de indicação obriga a seguir para o destino indicado"),
    ("as placas de destino aparecem antes da saída para você escolher a faixa", "as placas de destino aparecem só depois da saída"),
]

COLOURS = [("verde com letras brancas", "orientação de destino em rodovia"), ("azul com desenho branco", "serviço auxiliar"),
           ("marrom", "atrativo turístico"), ("branco com letras pretas", "mensagem educativa"), ("laranja", "obras na pista"),
           ("amarelo com símbolo preto, em forma de losango", "advertência de perigo")]


def colour(R, lv):
    c, m = R.choice(COLOURS)
    if R.random() < 0.5:
        w = [x[1] for x in COLOURS if x[0] != c]
        R.shuffle(w)
        return item("Uma placa tem fundo %s. Que tipo de mensagem ela traz?" % c, m.capitalize(), [x.capitalize() for x in w[:3]], "Fundo %s: %s." % (c, m))
    w = [x[0].capitalize() for x in COLOURS if x[0] != c]
    R.shuffle(w)
    return item("Qual é a cor de fundo de uma placa de %s?" % m, c.capitalize(), w[:3], "Fundo %s: %s." % (c, m))


def group_text(R, lv):
    k = R.choice(ALL)
    a = Q.kind(k)
    w = [x for x in Q.KINDS if x != a]
    R.shuffle(w)
    return item("A placa «%s» é de qual grupo?" % S.SIGNS[k]["name"], a[0].upper() + a[1:], [x[0].upper() + x[1:] for x in w[:3]],
                "A placa «%s» é %s: %s." % (S.SIGNS[k]["name"], a, S.SIGNS[k]["meaning"]))


NEED = [("abastecer o carro", "posto-abastecimento"), ("encontrar atendimento médico de emergência", "pronto-socorro"),
        ("visitar uma cachoeira famosa da região", "atrativo-turistico"), ("saber se você está numa rodovia federal", "identificacao-rodovia"),
        ("saber para que lado fica a cidade de Campinas", "destino")]


def need(R, lv):
    want, k = R.choice(NEED)
    others = [x for x in IND + REG[:6] + ADV[:6] if x != k]
    order = [k] + R.sample(others, 3)
    R.shuffle(order)
    letter = "ABCD"[order.index(k)]
    it = item("Você precisa %s. Qual placa ajuda?%s" % (want, S.board(order)), letter, [x for x in "ABCD" if x != letter],
              "A placa %s é «%s»: %s." % (letter, S.SIGNS[k]["name"], S.SIGNS[k]["meaning"]))
    it["key"] = ",".join(order)
    return it


def km_marker(R, lv):
    a_, b_ = sorted(R.sample(range(20, 600, 5), 2))
    d = b_ - a_
    v = R.choice([60, 80, 90, 100, 110])
    t = d * 60.0 / v
    if t > 300 or t < 5:
        return None
    m = int(round(t))
    a = "Cerca de %d minutos" % m
    w = ["Cerca de %d minutos" % x for x in sorted({m + 10, max(1, m - 10), m * 2, max(1, m // 2), m + 20}) if x != m]
    R.shuffle(w)
    return item("Você passa pelo marco do km %d de uma rodovia e vai sair no km %d. A uma média de %d km/h, quanto tempo leva?" % (a_, b_, v), a, w[:3],
                "Distância: %d − %d = %d km. Tempo: %d ÷ %d × 60 ≈ %d minutos." % (b_, a_, d, d, v, m))


# ================================================================ semáforos, agentes e marcas
MARK_QA = [
    ("Qual é a ordem de prevalência da sinalização no Código de Trânsito?", "Ordens do agente, depois o semáforo, depois as outras placas e marcas",
     ["Semáforo, depois o agente, depois as placas", "Placas, depois o semáforo, depois o agente", "Marcas na pista, depois as placas, depois o agente"],
     "Art. 89: as ordens do agente prevalecem sobre os outros sinais; o semáforo prevalece sobre os demais sinais; os sinais prevalecem sobre as normas gerais."),
    ("O semáforo está verde, mas o agente levanta o braço na vertical. O que fazer?", "Parar, porque a ordem do agente prevalece",
     ["Seguir, porque o verde prevalece", "Buzinar e seguir", "Reduzir e seguir devagar"], "Braço levantado na vertical: ordem de parada para todos os veículos."),
    ("O que significa um silvo breve do apito do agente?", "Siga", ["Pare", "Diminua a marcha", "Acenda a lanterna"],
     "Um silvo breve: siga. Dois silvos breves: pare. Um silvo longo: diminua a marcha."),
    ("O que significam dois silvos breves do apito do agente?", "Pare", ["Siga", "Diminua a marcha", "Encoste à direita"],
     "Dois silvos breves: pare."),
    ("O que significa um silvo longo do apito do agente?", "Diminua a marcha", ["Siga", "Pare", "Acenda o farol alto"],
     "Um silvo longo: diminua a marcha."),
    ("O que significa o braço do agente estendido na horizontal, com movimentos de cima para baixo?", "Diminua a velocidade",
     ["Siga em frente mais rápido", "Pare imediatamente", "Vire à direita"], "O movimento vertical com o braço estendido pede para diminuir a velocidade."),
    ("O que separa as linhas amarelas no centro da pista?", "Fluxos de sentidos opostos", ["Fluxos do mesmo sentido", "A faixa de ônibus da faixa comum",
     "O estacionamento da pista"], "Linhas longitudinais amarelas separam sentidos opostos; as brancas separam faixas do mesmo sentido."),
    ("Você pode cruzar uma linha amarela contínua para ultrapassar?", "Não, a linha contínua proíbe a ultrapassagem", ["Sim, se a via estiver livre",
     "Sim, de dia", "Sim, se ligar o pisca-alerta"], "Ultrapassar pela contramão em linha contínua amarela é infração gravíssima, com multa multiplicada por cinco."),
    ("O que é a marcação de área de conflito (quadriculado amarelo no cruzamento)?", "Uma área em que não se pode parar o veículo",
     ["Uma área de estacionamento", "Uma faixa só para ônibus", "Um local para fazer o retorno"],
     "Só entre no cruzamento se puder sair dele; parar sobre a área de conflito bloqueia o trânsito."),
    ("Para que serve a linha de retenção (linha branca transversal antes do cruzamento)?", "Para indicar onde o veículo deve parar",
     ["Para indicar o início de uma faixa de ônibus", "Para indicar onde se pode estacionar", "Para indicar o fim da via"],
     "Com o vermelho ou a placa PARE, o veículo para antes da linha de retenção."),
    ("O que fazer com a luz amarela intermitente?", "Seguir com atenção, respeitando as regras de preferência", ["Parar sempre por três segundos",
     "Acelerar porque a via é sua", "Seguir sem reduzir"], "O amarelo intermitente pede atenção; vale a preferência das placas ou da regra geral."),
    ("O que significa a cor vermelha pintada numa faixa ao lado da pista?", "Uma ciclofaixa, faixa reservada às bicicletas", ["Uma faixa de ônibus",
     "Uma faixa de estacionamento", "Uma faixa de emergência"], "O vermelho no pavimento destaca a ciclofaixa."),
]
MARK_TF = [
    "as linhas longitudinais amarelas separam fluxos de [sentidos opostos|mesmo sentido|ônibus e carros|bicicletas e carros]",
    "as linhas longitudinais brancas separam fluxos de [mesmo sentido|sentidos opostos|pedestres e carros|veículos pesados]",
    "a linha seccionada no centro da pista [permite a ultrapassagem quando for seguro|proíbe sempre a ultrapassagem|proíbe parar|indica uma faixa de ônibus]",
    "as ordens do agente de trânsito prevalecem sobre [o semáforo e as placas|nada|só as marcas na pista|só as placas de indicação]",
    "o semáforo prevalece sobre [as placas e as marcas na pista|as ordens do agente|nenhum outro sinal|só as placas de indicação]",
    "dois silvos breves do apito do agente significam [pare|siga|diminua a marcha|acenda a lanterna]",
    "um silvo breve do apito do agente significa [siga|pare|diminua a marcha|encoste]",
    "o braço do agente levantado na vertical é ordem de [parada para todos os veículos|seguir para todos|diminuir a velocidade|virar à direita]",
    "no Brasil, depois do verde o semáforo acende o [amarelo|vermelho|vermelho e amarelo juntos|verde intermitente]",
    "a luz amarela do semáforo indica [atenção, devendo parar se for seguro|que se deve acelerar|que a preferência é sua|que o semáforo está quebrado]",
    "não se pode parar sobre a marcação de área de conflito, que é [amarela|branca|azul|vermelha]",
    "a ciclofaixa é destacada no pavimento com a cor [vermelha|azul|amarela|verde]",
    ("na linha dupla mista vale a linha do seu lado", "na linha dupla mista vale sempre a linha seccionada"),
    ("avançar o sinal vermelho é infração gravíssima", "avançar o sinal vermelho é infração leve"),
]

ORDEM = ["As ordens do agente de trânsito", "As indicações do semáforo", "As placas e as marcas na pista"]
CASE = [("o semáforo está verde e o agente faz sinal de parada", "Paro, porque prevalece a ordem do agente"),
        ("o semáforo está vermelho e o agente manda seguir", "Sigo, porque prevalece a ordem do agente"),
        ("há uma placa PARE, mas o semáforo do cruzamento está verde", "Sigo, porque o semáforo prevalece sobre a placa"),
        ("a placa indica 60 km/h e a pintura no chão indica 40 km/h", "Respeito o que está regulamentado pela placa e reduzo se for preciso")]


def prevalence(R, lv):
    if R.random() < 0.5:
        i, j = sorted(R.sample(range(len(ORDEM)), 2))
        a = ORDEM[i]
        w = pick3(R, [ORDEM[j], "Os dois valem igual", "O que estiver mais perto"], a)
        return item("Dão ordens diferentes: %s e %s. O que você deve obedecer?" % (ORDEM[i].lower(), ORDEM[j].lower()), a, w,
                    "Art. 89 do CTB: agente, depois semáforo, depois os demais sinais.")
    c = R.choice(CASE[:3])
    w = pick3(R, [x[1] for x in CASE if x[1] != c[1]] + ["Paro, porque a placa prevalece sobre o semáforo", "Sigo, porque o semáforo prevalece sobre o agente"], c[1])
    return item("Num cruzamento %s. O que você faz?" % c[0], c[1], w, "Art. 89 do CTB: agente, depois semáforo, depois os demais sinais.")


WHISTLE = [("um silvo breve", "Siga"), ("dois silvos breves", "Pare"), ("um silvo longo", "Diminua a marcha")]


def whistle(R, lv):
    s, a = R.choice(WHISTLE)
    w = [x for x in ["Siga", "Pare", "Diminua a marcha", "Acenda a lanterna", "Encoste à direita"] if x != a]
    R.shuffle(w)
    return item("O agente de trânsito dá %s com o apito. O que isso significa?" % s, a, w[:3],
                "Um silvo breve: siga. Dois silvos breves: pare. Um silvo longo: diminua a marcha.")


def yellow_scene(R, lv):
    v = R.choice([30, 40, 50, 60, 70])
    d = R.choice([5, 10, 15, 30, 45, 60])
    stop = (v / 3.6) * 1.0 + (v / 3.6) ** 2 / (2 * 6.5)
    ok = d >= stop
    a = "Paro antes da linha de retenção" if ok else "Sigo com atenção, porque não dá para parar com segurança"
    w = [x for x in ["Paro antes da linha de retenção", "Sigo com atenção, porque não dá para parar com segurança",
                     "Acelero para passar antes do vermelho", "Paro em cima da faixa de pedestres"] if x != a]
    return item(S.light_svg([None, "on", None]) + "Você está a %d km/h e a luz fica amarela quando você está a %d m da linha de retenção. O que é mais correto?"
                % (v, d), a, w,
                "A %d km/h você precisa de uns %d m para parar (reação de 1 segundo mais a frenagem). %s"
                % (v, round(stop), "Dá para parar com segurança." if ok else "Não dá para parar com segurança."))


UNITS = [
    U("placas-de-regulamentacao", 1, "Placas de regulamentação: PARE, preferência, proibições e velocidade", "Placas de regulamentação",
      "Simulado Detran: placas de regulamentação, PARE, Dê a preferência, proibido estacionar, proibido parar e estacionar, velocidade máxima, multas e pontos. 1000 questões.",
      "Círculo com borda vermelha: regulamenta", "PARE e Dê a preferência, proibido estacionar ou parar, informações complementares, velocidade máxima e penalidades por excesso.",
      "Placas de regulamentação do Manual Brasileiro de Sinalização de Trânsito e art. 218 do CTB",
      ["As placas de <b>regulamentação</b> são, em geral, círculos brancos com <b>borda vermelha</b>. Com a <b>tarja</b> diagonal, proíbem; sem tarja, obrigam ou permitem.",
       "<b>PARE</b> (octógono): parada total sempre. <b>Dê a preferência</b> (triângulo invertido): você para só se for preciso.",
       "<b>Proibido estacionar</b>: pode parar para embarque e desembarque. <b>Proibido parar e estacionar</b> (letra E com um X): não pode nem parar."],
      [("O limite é 60 km/h e o radar registra 81 km/h. Qual é a natureza da infração?", ["Excesso: 21 km/h", "21 ÷ 60 = 35%, entre 20% e 50%"], "Grave (5 pontos)")],
      ["Passar devagar pela placa PARE sem parar totalmente.", "Achar que «Proibido estacionar» também proíbe a parada.",
       "Esquecer a informação complementar de dia e horário abaixo da placa."],
      [("Qual é a diferença entre parar e estacionar?", "Parar é imobilizar o veículo só para embarque ou desembarque. Ficar mais tempo é estacionar."),
       ("Quanto custa a multa por excesso de velocidade?", "Até 20% acima do limite: média (R$ 130,16). De 20% a 50%: grave (R$ 195,23). Acima de 50%: gravíssima com multa vezes três e suspensão.")],
      dict(qa=REG_QA, tf=REG_TF, topic="as placas de regulamentação"),
      [(12, ctx(Q.meaning(REG), GEN)), (10, ctx(Q.action(REG), GEN)), (8, Q.name(REG)), (10, Q.pick(REG, ALL)), (6, Q.odd_kind(REG, ALL)),
       (6, Q.pair(REG)), (5, Q.shape), (14, ctx(halt_scene, GEN)), (16, ctx(panel, GEN)), (22, ctx(speed_scene, GEN))]),
    U("placas-de-advertencia", 2, "Placas de advertência: curvas, cruzamentos, animais e obras", "Placas de advertência",
      "Simulado Detran: placas de advertência, losango amarelo, curvas, cruzamentos, lombada, animais, passagem de nível, área escolar e obras. 1000 questões com respostas.",
      "Losango amarelo: perigo adiante", "Reconhecer as placas de advertência e de obras, saber como agir diante de curvas, animais, lombadas, pontes e passagens de nível.",
      "Placas de advertência e sinalização de obras do Manual Brasileiro de Sinalização de Trânsito",
      ["As placas de <b>advertência</b> são losangos <b>amarelos</b> com símbolo preto. Não proíbem nada, mas pedem <b>atenção</b> e redução da velocidade.",
       "A sinalização de <b>obras</b> tem fundo <b>laranja</b>.",
       "Na <b>passagem de nível</b> o trem tem a preferência. Pare, olhe e escute antes de cruzar."],
      [("Você está a 72 km/h e vê uma placa de advertência a 100 m do perigo. Em quantos segundos chega lá?", ["72 ÷ 3,6 = 20 m/s", "100 ÷ 20 = 5 segundos"], "Cerca de 5 segundos")],
      ["Só reduzir a velocidade quando o perigo já está à vista.", "Dar uma guinada diante de um animal em vez de frear.",
       "Descer a serra em ponto morto."],
      [("Uma placa de advertência obriga a parar?", "Não. Ela pede atenção e uma velocidade adequada."),
       ("Por que a placa de obras é laranja?", "Porque é sinalização temporária: ela avisa sobre uma situação que vai acabar, como obras ou desvios.")],
      dict(qa=ADV_QA, tf=ADV_TF, topic="as placas de advertência"),
      [(14, ctx(Q.meaning(ADV + OBR), GEN)), (10, ctx(Q.action(ADV + OBR), GEN)), (8, Q.name(ADV + OBR)), (12, Q.pick(ADV + OBR, ALL)),
       (8, Q.odd_kind(ADV + OBR, ALL)), (6, Q.pair(ADV + OBR)), (10, ctx(hazard, WX)), (16, ctx(dist_time, GEN))]),
    U("placas-de-indicacao-e-cores", 3, "Placas de indicação, serviços, turismo e cores das placas", "Placas de indicação e cores",
      "Simulado Detran: placas de indicação, orientação de destino, serviços auxiliares, atrativos turísticos, placas educativas, cores e formas das placas. 1000 questões.",
      "Verde destino, azul serviço, marrom turismo", "Cores e formas das placas, orientação de destino, identificação de rodovias, serviços auxiliares, atrativos turísticos e placas educativas.",
      "Placas de indicação, serviços auxiliares, atrativos turísticos e placas educativas do Manual Brasileiro de Sinalização de Trânsito",
      ["<b>Verde</b> com letras brancas: orientação de destino em rodovias. <b>Azul</b> com desenho branco: serviços auxiliares.",
       "<b>Marrom</b>: atrativos turísticos. <b>Branco</b> com letras pretas: placas educativas.",
       "<b>Amarelo</b> em losango: advertência. <b>Laranja</b>: obras. <b>Círculo com borda vermelha</b>: regulamentação."],
      [("Você passa pelo km 120 e vai sair no km 165, a uma média de 90 km/h. Quanto tempo leva?", ["165 − 120 = 45 km", "45 ÷ 90 = 0,5 hora"], "Cerca de 30 minutos")],
      ["Confundir a placa azul de serviço com a placa verde de destino.", "Mudar de faixa em cima da saída por não ter lido a placa antes.",
       "Achar que uma placa de indicação obriga a seguir por aquele caminho."],
      [("O que significa BR na placa?", "Que a rodovia é federal. Rodovias estaduais usam a sigla do estado."),
       ("Para que serve o marco quilométrico?", "Para saber onde você está na rodovia e informar o local quando pedir socorro.")],
      dict(qa=IND_QA, tf=IND_TF, topic="as placas de indicação"),
      [(10, ctx(Q.meaning(IND + OBR), GEN)), (6, ctx(Q.action(IND), GEN)), (6, Q.name(IND + OBR)), (8, Q.pick(IND, ALL)), (12, Q.group_of(ALL)),
       (10, Q.odd_kind(IND + REG, ALL)), (12, Q.shape), (14, colour), (6, km_marker), (14, group_text), (10, ctx(need, GEN)), (6, ctx(Q.meaning(REG + ADV, ALL), GEN))]),
    U("semaforos-agentes-e-marcas-viarias", 4, "Semáforos, gestos e apito do agente e marcas viárias", "Semáforos, agentes e marcas viárias",
      "Simulado Detran: semáforos, amarelo intermitente, gestos e silvos de apito do agente, prevalência da sinalização, linhas amarelas e brancas, área de conflito. 1000 questões.",
      "Agente, semáforo, placas e marcas", "Luz amarela, gestos e apito do agente, ordem de prevalência, linhas contínuas e seccionadas, linha de retenção e área de conflito.",
      "Sinalização semafórica, gestos e sinais sonoros do agente, sinalização horizontal e art. 89 do CTB",
      ["No Brasil o semáforo vai do <b>verde ao amarelo e depois ao vermelho</b>. Com o amarelo, pare se puder fazer isso com segurança.",
       "<b>Prevalência</b> (art. 89): ordens do <b>agente</b>, depois o <b>semáforo</b>, depois as outras placas e marcas.",
       "Apito: <b>um silvo breve</b>, siga; <b>dois breves</b>, pare; <b>um longo</b>, diminua a marcha. Linhas <b>amarelas</b> separam sentidos opostos; <b>brancas</b>, o mesmo sentido."],
      [("O semáforo está verde, mas o agente levanta o braço na vertical. O que fazer?", ["A ordem do agente prevalece", "Braço na vertical: parada"],
        "Paro antes do cruzamento")],
      ["Acelerar no amarelo quando dá para parar.", "Achar que o amarelo intermitente dá a preferência.", "Cruzar a linha amarela contínua para ultrapassar um caminhão lento."],
      [("Posso passar no amarelo?", "Só se você já estiver tão perto da linha de retenção que não dê para parar com segurança."),
       ("O agente e o semáforo mandam coisas diferentes. Quem eu obedeço?", "O agente: as ordens dele prevalecem sobre o semáforo.")],
      dict(qa=MARK_QA, tf=MARK_TF, topic="os semáforos e as marcas viárias"),
      [(12, ctx(Q.lights, GEN)), (6, ctx(Q.sequence, GEN)), (22, ctx(Q.lane, GEN)), (12, ctx(whistle, GEN)), (12, ctx(yellow_scene, GEN)),
       (12, ctx(prevalence, GEN))]),
]
