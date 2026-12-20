# -*- coding: utf-8 -*-
"""
Placas para o simulado do Detran (drv.py br), desenhadas num quadrado 100 x 100.
Grupos do Manual Brasileiro de Sinalização de Trânsito (CONTRAN):
  regulamentação (círculo branco com borda vermelha; R-1 octógono PARE, R-2 triângulo invertido),
  advertência (losango amarelo), obras (losango laranja), indicação (verde, azul, marrom, branca).
No Brasil se circula pela direita; na rotatória se gira no sentido anti-horário.
  SIGNS[key] : group, name, meaning, action, draw
"""
import uk_drv_signs as UK
import us_dmv_signs as US
import de_drv_signs as DE
from us_dmv_signs import T, poly, rect, circ, path, arrow, octagon, light, person, bike, car

RED, BLK, WHT, YEL = UK.RED, UK.BLK, UK.WHT, "#ffcc00"
ORG, GRN, BLU, BRN = "#f47b20", "#00704a", "#0b4ea2", "#6b3e1e"
ring, bar = UK.ring, UK.bar

SIGNS = {}


def S(key, group, name, meaning, action, draw):
    SIGNS[key] = dict(key=key, group=group, name=name, meaning=meaning, action=action, draw=draw)


def us(k):
    return US.SIGNS[k]["draw"]


def diamond(fill=YEL):
    return US.diamond(fill)


def letter_e(extra=""):
    return ring(T(50, 66, "E", 46) + extra)


def xcross():
    return path("M24 24L76 76M76 24L24 76", RED, 8)


def speed(v):
    return lambda: ring(T(50, 58, str(v), 34 if v < 100 else 28) + T(50, 76, "km/h", 12))


def horn():
    return poly([(30, 44), (42, 44), (64, 32), (64, 68), (42, 56), (30, 56)], BLK) + rect(64, 38, 6, 24, BLK, r=1)


def rodovia(num="116"):
    return (path("M14 16H86Q86 34 92 40Q86 74 50 94Q14 74 8 40Q14 34 14 16Z", BLK, 2.5, WHT)
            + T(50, 46, "BR", 18) + T(50, 72, num, 22))


def destino():
    return (rect(4, 22, 92, 56, GRN, WHT, 2, 5) + T(42, 46, "Campinas", 14, WHT) + T(42, 66, "25 km", 13, WHT)
            + poly([(78, 42), (88, 52), (78, 62)], WHT))


def bump():
    return diamond() + path("M22 64H38Q50 40 62 64H78", BLK, 7)


def lombada_reg():
    return ring(path("M22 62H38Q50 38 62 62H78", BLK, 7))


def school_zone():
    return diamond() + person(40, 30, 0.8) + person(62, 36, 0.65)


def animal():
    g = diamond() + rect(28, 40, 40, 20, BLK, r=8) + rect(62, 32, 14, 14, BLK, r=4)
    for x in (32, 42, 54, 62):
        g += rect(x, 58, 5, 16, BLK, r=1)
    return g + path("M28 44L20 60", BLK, 3)


def loco_diamond():
    return diamond() + UK.loco(30, 44)


def narrowing():
    return diamond() + path("M32 84V62L40 42V16M68 84V62L60 42V16", BLK, 6)


def educativa():
    return rect(4, 20, 92, 60, WHT, BLK, 2.5, 4) + T(50, 45, "USE O CINTO", 11) + T(50, 62, "DE SEGURANÇA", 10)


def servico(sym):
    return rect(10, 10, 80, 80, BLU, WHT, 2, 6) + sym


def pump():
    return rect(30, 24, 26, 54, WHT, r=3) + rect(35, 30, 16, 14, BLU, r=1) + path("M56 34H66V68Q66 74 72 72V44", WHT, 4)


def cross():
    return rect(22, 40, 56, 20, WHT, r=1) + rect(40, 22, 20, 56, WHT, r=1)


def turistico():
    return rect(6, 18, 88, 64, BRN, WHT, 2, 5) + poly([(18, 70), (36, 38), (50, 58), (62, 44), (82, 70)], WHT) + circ(74, 32, 7, WHT)


def obras():
    return diamond(ORG) + person(50, 22, 1.0, walk=False) + path("M30 84L70 84", BLK, 4)


def obras_desvio():
    return rect(4, 26, 92, 48, ORG, BLK, 2, 4) + T(40, 56, "DESVIO", 14) + poly([(74, 42), (88, 50), (74, 58)], BLK)


# ================================================================ regulamentação
S("pare", "regulamentacao", "Parada obrigatória (R-1)", "você deve parar o veículo antes de entrar na via",
  "Parar totalmente antes da linha de retenção e só seguir quando for seguro.", lambda: octagon(RED) + T(50, 61, "PARE", 28, WHT))
S("de-a-preferencia", "regulamentacao", "Dê a preferência (R-2)", "você deve dar a preferência aos veículos da outra via",
  "Reduzir a velocidade e parar se for preciso para dar a preferência.",
  lambda: poly([(3, 8), (97, 8), (50, 94)], RED, WHT, 1) + poly([(19, 17), (81, 17), (50, 72)], WHT))
S("sentido-proibido", "regulamentacao", "Sentido proibido (R-3)", "é proibido seguir nesta via neste sentido",
  "Não entrar na via e procurar outro caminho.", UK.SIGNS["no-entry"]["draw"])
S("proibido-virar-esquerda", "regulamentacao", "Proibido virar à esquerda (R-4a)", "é proibido virar à esquerda",
  "Seguir em frente ou virar à direita.", UK.SIGNS["no-left-turn"]["draw"])
S("proibido-retornar", "regulamentacao", "Proibido retornar à esquerda (R-5a)", "é proibido fazer o retorno",
  "Não fazer o retorno aqui; procurar um local permitido.", UK.SIGNS["no-u-turn"]["draw"])
S("proibido-estacionar", "regulamentacao", "Proibido estacionar (R-6a)", "é proibido estacionar, mas a parada é permitida",
  "Não estacionar; pode parar só para embarque ou desembarque.", lambda: letter_e(bar()))
S("estacionamento-regulamentado", "regulamentacao", "Estacionamento regulamentado (R-6b)", "é permitido estacionar, nas condições indicadas na placa",
  "Estacionar respeitando os horários e as regras indicadas.", lambda: letter_e())
S("proibido-parar-estacionar", "regulamentacao", "Proibido parar e estacionar (R-6c)", "são proibidos a parada e o estacionamento",
  "Não parar nem estacionar, nem para embarque ou desembarque.", lambda: letter_e(xcross()))
S("proibido-ultrapassar", "regulamentacao", "Proibido ultrapassar (R-7)", "é proibido ultrapassar outros veículos",
  "Ficar atrás do veículo da frente até o fim da proibição.", lambda: ring(UK.car_rear(25, 37, BLK) + UK.car_rear(53, 37, RED) + bar()))
S("proibido-buzinar", "regulamentacao", "Proibido acionar buzina ou sinal sonoro (R-20)", "é proibido usar a buzina",
  "Não usar a buzina neste trecho.", lambda: ring(horn() + bar()))
S("velocidade-maxima-60", "regulamentacao", "Velocidade máxima permitida (R-19), 60 km/h", "a velocidade máxima neste trecho é 60 km/h",
  "Não passar de 60 km/h e reduzir mais se as condições exigirem.", speed(60))
S("velocidade-maxima-80", "regulamentacao", "Velocidade máxima permitida (R-19), 80 km/h", "a velocidade máxima neste trecho é 80 km/h",
  "Não passar de 80 km/h e reduzir mais se as condições exigirem.", speed(80))
S("proibido-bicicletas", "regulamentacao", "Proibido trânsito de bicicletas (R-12)", "bicicletas não podem circular aqui",
  "Se estiver de bicicleta, descer e empurrá-la ou usar outra via.", lambda: ring(bike(32, 64, 0.95) + bar()))
S("proibido-pedestres", "regulamentacao", "Proibido trânsito de pedestres (R-29)", "pedestres não podem passar aqui",
  "Se estiver a pé, usar outro caminho.", lambda: ring(person(54, 20, 1.15) + bar()))
S("altura-maxima", "regulamentacao", "Altura máxima permitida (R-15)", "veículos mais altos que 3,5 m não podem passar",
  "Não entrar se o veículo com a carga tiver mais de 3,5 m de altura.",
  lambda: ring(T(50, 60, "3,5 m", 20) + arrow("M50 36V30", (50, 22), 270, 3, 8) + arrow("M50 66V72", (50, 80), 90, 3, 8)))
S("sentido-circulacao", "regulamentacao", "Sentido de circulação da via (R-24a)", "a via tem sentido único, na direção da seta",
  "Circular só no sentido indicado pela seta.", lambda: ring(arrow("M24 50H64", (78, 50), 0, 8, 16)))
S("vire-a-direita", "regulamentacao", "Vire à direita (R-25b)", "é obrigatório virar à direita",
  "Virar à direita no próximo cruzamento.", lambda: ring(arrow("M42 74V50Q42 42 50 42H58", (70, 42), 0, 8, 14)))
S("siga-em-frente", "regulamentacao", "Siga em frente (R-26)", "é obrigatório seguir em frente",
  "Seguir em frente, sem virar.", lambda: ring(arrow("M50 78V36", (50, 22), 270, 8, 16)))
S("duplo-sentido", "regulamentacao", "Duplo sentido de circulação (R-28)", "a via tem trânsito nos dois sentidos",
  "Manter-se à direita da via, porque vêm veículos em sentido contrário.",
  lambda: ring(arrow("M40 78V34", (40, 22), 270, 6, 13) + arrow("M60 22V66", (60, 78), 90, 6, 13)))
S("ciclovia", "regulamentacao", "Circulação exclusiva de bicicletas (R-34)", "a via ou a faixa é só para bicicletas",
  "Não circular com veículo motorizado por ali.", lambda: ring(bike(32, 64, 0.95)))

# ================================================================ advertência
S("curva-direita", "advertencia", "Curva à direita (A-2b)", "há uma curva à direita adiante",
  "Reduzir a velocidade antes da curva e manter-se na sua faixa.", us("curve-right"))
S("curva-acentuada", "advertencia", "Curva acentuada à direita (A-1b)", "há uma curva fechada à direita adiante",
  "Reduzir bastante a velocidade antes da curva.", us("sharp-turn"))
S("curva-em-s", "advertencia", "Curva em S", "há duas curvas seguidas, em sentidos opostos",
  "Reduzir a velocidade antes das curvas e não ultrapassar.", us("reverse-curve"))
S("pista-sinuosa", "advertencia", "Pista sinuosa", "há várias curvas seguidas adiante",
  "Reduzir a velocidade e não ultrapassar nas curvas.", us("winding-road"))
S("cruzamento", "advertencia", "Cruzamento de vias (A-6)", "há um cruzamento adiante",
  "Reduzir a velocidade e observar os veículos da via transversal.", us("crossroad"))
S("via-lateral", "advertencia", "Via lateral à direita", "uma via chega pela direita adiante",
  "Observar os veículos que podem entrar pela via lateral.", us("side-road"))
S("intersecao-t", "advertencia", "Interseção em T", "a via termina adiante e é preciso virar à direita ou à esquerda",
  "Reduzir a velocidade e preparar-se para virar.", us("t-intersection"))
S("bifurcacao", "advertencia", "Bifurcação em Y", "a via se divide em duas adiante",
  "Reduzir a velocidade e escolher a direção com antecedência.", us("y-intersection"))
S("rotatoria", "advertencia", "Interseção em círculo (rotatória)", "há uma rotatória adiante",
  "Reduzir a velocidade e dar a preferência a quem já circula na rotatória.", us("roundabout"))
S("semaforo-a-frente", "advertencia", "Semáforo à frente", "há um semáforo adiante",
  "Reduzir a velocidade e preparar-se para parar.", us("signal-ahead"))
S("pista-escorregadia", "advertencia", "Pista escorregadia (A-28)", "a pista pode estar escorregadia, sobretudo com chuva",
  "Reduzir a velocidade e evitar freadas e manobras bruscas.", us("slippery"))
S("pedestres", "advertencia", "Passagem sinalizada de pedestres", "há uma faixa de pedestres adiante",
  "Reduzir a velocidade e dar a preferência aos pedestres.", us("pedestrian-crossing"))
S("ciclistas", "advertencia", "Trânsito de ciclistas (A-30a)", "pode haver ciclistas na via",
  "Atenção aos ciclistas; ultrapassar a 1,5 m de distância lateral, no mínimo.", us("bicycle-crossing"))
S("area-escolar", "advertencia", "Área escolar (A-33a)", "há uma escola perto e pode haver crianças na via",
  "Reduzir a velocidade e estar pronto para parar.", school_zone)
S("ponte-estreita", "advertencia", "Ponte estreita (A-22)", "a ponte adiante é mais estreita que a pista",
  "Reduzir a velocidade e verificar se há espaço antes de entrar.", us("narrow-bridge"))
S("declive-acentuado", "advertencia", "Declive acentuado", "há uma descida forte adiante",
  "Reduzir a marcha antes da descida e usar o freio motor.", us("hill"))
S("lombada", "advertencia", "Saliência ou lombada (A-18)", "há uma lombada adiante",
  "Reduzir a velocidade antes da lombada.", bump)
S("animais", "advertencia", "Animais (A-35)", "podem atravessar animais na pista",
  "Reduzir a velocidade e redobrar a atenção, sobretudo à noite.", animal)
S("passagem-nivel", "advertencia", "Passagem de nível sem barreira (A-39)", "há uma passagem de nível sem cancela adiante",
  "Reduzir a velocidade, olhar e ouvir; parar se vier trem.", loco_diamond)
S("cruz-santo-andre", "advertencia", "Cruz de Santo André (A-41)", "marca o local da passagem de nível; o trem tem a preferência",
  "Parar se vier trem e só cruzar com os trilhos livres.", DE.andreas)
S("estreitamento", "advertencia", "Estreitamento de pista ao centro", "a pista fica mais estreita dos dois lados",
  "Reduzir a velocidade e, se preciso, esperar o veículo que vem em sentido contrário.", narrowing)
S("sentido-duplo", "advertencia", "Sentido duplo", "adiante a via passa a ter trânsito nos dois sentidos",
  "Manter-se à direita e não ultrapassar sem visibilidade.", us("two-way-traffic"))
S("inicio-pista-dupla", "advertencia", "Início de pista dupla", "adiante a pista é dividida por um canteiro central",
  "Manter-se do lado direito do canteiro.", us("divided-highway"))
S("fim-pista-dupla", "advertencia", "Fim de pista dupla", "o canteiro central termina e a pista passa a ter os dois sentidos",
  "Manter-se à direita, porque virão veículos em sentido contrário.", us("divided-highway-ends"))

# ================================================================ obras
S("obras", "obras", "Obras", "há obras na pista ou perto dela",
  "Reduzir a velocidade e seguir a sinalização provisória.", obras)
S("desvio", "obras", "Desvio", "a pista está interditada e é preciso seguir por outro caminho",
  "Seguir as placas de desvio.", obras_desvio)

# ================================================================ indicação
S("identificacao-rodovia", "indicacao", "Identificação de rodovia", "você está numa rodovia federal (BR)",
  "Usar a placa para conferir o caminho.", lambda: rodovia())
S("destino", "indicacao", "Placa de orientação de destino", "a direção e a distância até uma cidade",
  "Usar a placa para escolher a faixa e a saída com antecedência.", destino)
S("posto-abastecimento", "indicacao", "Serviço auxiliar: posto de abastecimento", "há um posto de combustível próximo",
  "Seguir a placa se precisar abastecer.", lambda: servico(pump()))
S("pronto-socorro", "indicacao", "Serviço auxiliar: pronto-socorro", "há atendimento médico de emergência próximo",
  "Seguir a placa se precisar de atendimento médico.", lambda: servico(cross()))
S("atrativo-turistico", "indicacao", "Atrativo turístico", "há um ponto turístico próximo",
  "Seguir a placa para chegar ao atrativo.", turistico)
S("educativa", "indicacao", "Placa educativa", "uma mensagem para educar condutores e pedestres",
  "Seguir o conselho da placa.", educativa)

GROUP_NAMES = {"regulamentacao": "uma placa de regulamentação", "advertencia": "uma placa de advertência", "obras": "uma placa de obras",
               "indicacao": "uma placa de indicação"}


def sign(key):
    return SIGNS[key]["draw"]()


def one(key, size=150):
    return "<div class='qfig'><svg viewBox='0 0 100 100' width='%d' role='img' aria-label='Placa de trânsito'>%s</svg></div>" % (size, sign(key))


def board(keys):
    W = 110 * len(keys) - 10
    g = []
    for i, k in enumerate(keys):
        g.append("<g transform='translate(%d 0)'>%s</g>" % (110 * i, sign(k)))
        g.append(T(110 * i + 50, 122, "ABCD"[i], 16, "#333"))
    return ("<div class='qfig'><svg viewBox='0 0 %d 128' class='nv' role='img' aria-label='quatro placas de A a D' data-pf='xl'>%s</svg></div>"
            % (W, "".join(g)))


def keys(group=None):
    return [k for k in SIGNS if group is None or SIGNS[k]["group"] == group]


# ---------- semáforo (no Brasil: verde, amarelo, vermelho e de novo verde) ----------
LIGHTS = [
    ("vermelho", ["on", None, None], "a luz vermelha", "Parar antes da faixa de retenção e esperar a luz verde."),
    ("amarelo", [None, "on", None], "a luz amarela", "Parar, se for possível parar com segurança; o amarelo indica atenção."),
    ("verde", [None, None, "on"], "a luz verde", "Seguir se a via estiver livre, dando a preferência aos pedestres ao virar."),
]


def light_svg(states, flash=False):
    return "<div class='qfig'><svg viewBox='0 0 100 100' width='120' role='img' aria-label='semáforo'>%s</svg></div>" % light(states, flash)


# ---------- marcas no centro da pista (amarelas: separam sentidos opostos) ----------
CENTRE = {
    "continua": ("uma linha amarela simples contínua", "S", False),
    "dupla": ("uma linha amarela dupla contínua", "SS", False),
    "seccionada": ("uma linha amarela simples seccionada", "B", True),
    "mista-secc": ("uma linha amarela dupla, seccionada do seu lado", "BS", True),
    "mista-cont": ("uma linha amarela dupla, contínua do seu lado", "SB", False),
}


def centre_svg(kind):
    Y = "#f2c200"
    g = rect(40, 0, 120, 160, "#5b5f63", r=0) + path("M44 0V160M156 0V160", WHT, 3)
    pat = CENTRE[kind][1]
    xs = [100] if len(pat) == 1 else [104, 96]
    for x, p in zip(xs, pat):
        if p == "S":
            g += path("M%d 0V160" % x, Y, 3)
        else:
            g += "<path d='M%d 0V160' stroke='%s' stroke-width='3' stroke-dasharray='12 18'/>" % (x, Y)
    g += rect(116, 112, 24, 36, "#2b6cb0", r=5) + rect(119, 118, 18, 9, "#cfe3ff", r=2)
    g += rect(114, 30, 28, 46, "#a0522d", r=3)
    return ("<div class='qfig'><svg viewBox='30 0 140 160' width='150' role='img' aria-label='pista vista de cima com a marca no centro'>%s</svg></div>" % g)


def may_cross(kind):
    return CENTRE[kind][2]
