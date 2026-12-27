# -*- coding: utf-8 -*-
"""Pictures for maths in Brazil (units without a number figure): the square with the bandstand, a neighbourhood plan, hydraulic tiles, the kitchen table as solids,
an open pyramid, a compass construction, the right triangle with its projections, a triangle to solve, a histogram, a box plot, a flowchart, the periods of a day."""
from pics_sci import P, E, R, T, K
from pics_mth_sg import L
BLU, GR, OR, RD, YE, PU = "#2f7fc4", "#2f8f57", "#d98a1f", "#c8452f", "#f4c95d", "#7c5cc4"
PIC = {}
W0 = R(0, 0, 360, 240, "#fff", 0)
def kid(x, y, c, s="#8a5a3c"): return E(x, y, 9, 9, s, 2) + P("M%d %dh16l4 24h-24Z" % (x - 8, y + 9), c, 2) + L(x - 4, y + 33, x - 4, y + 44, K, 3) + L(x + 4, y + 33, x + 4, y + 44, K, 3)
_ipe = R(300, 120, 12, 62, "#8a5a32", 2) + "".join(E(x, y, 22, 18, YE, 1.6) for x, y in ((286, 104), (326, 104), (306, 86), (306, 112)))
PIC["br_praca"] = ("Na praça do coreto", R(0, 0, 360, 160, "#d6ecf8", 0) + R(0, 160, 360, 80, "#cfe3b4", 0) + P("M120 92L180 58L240 92Z", RD, 2.4) + "".join(R(x, 92, 7, 66, "#fff", 2) for x in (130, 158, 196, 224)) + R(120, 156, 120, 22, "#e8ddc8", 2.4) + _ipe + R(18, 178, 78, 8, "#8a5a32", 2) + L(28, 186, 28, 208, K, 4) + L(86, 186, 86, 208, K, 4), [
    ("dentro", "a menina dentro do coreto", "tem o telhado em cima da cabeça dela", kid(182, 112, BLU), 212, 128),
    ("embaixo", "o cachorro embaixo do banco", "o banco fica em cima dele", E(56, 202, 15, 8, "#b98a5a", 2) + E(73, 196, 7, 7, "#b98a5a", 2) + P("M41 200q-9-4-8-12", "none", 3), 56, 222),
    ("encima", "a mochila em cima do banco", "está apoiada no banco, do lado de cima", R(34, 152, 26, 26, "#5bb0a5", 2.4, 5) + P("M40 152q7-12 14 0", "none", 2) + R(39, 164, 16, 9, "#8fd0c7", 1.6, 2), 47, 138),
    ("direita", "a pipa à direita do coreto", "está no ar, entre o coreto e a árvore amarela", P("M262 22L282 42L262 72L242 42Z", PU, 2.4) + P("M262 72q-10 14 2 26", "none", 2), 262, 44),
    ("frente", "a bola na frente do coreto", "está na grama, mais perto de você que o coreto", E(180, 212, 13, 13, "#fff", 2.4) + P("M168 208Q180 200 192 208M180 199V225", "none", 1.8), 208, 212)])
_st = "#d5d0c6"
PIC["br_bairro"] = ("A planta de um bairro", R(0, 0, 360, 240, "#eaf2df", 0) + R(0, 56, 360, 26, _st, 0) + R(0, 154, 360, 26, _st, 0) + R(112, 0, 26, 240, _st, 0) + P("M250 0H278L356 240H328Z", _st, 0) + T(56, 69, "Rua das Mangueiras", 10) + T(56, 167, "Rua do Porto", 10), [
    ("escola", "a escola", "fica entre as duas ruas horizontais, encostada na rua vertical, do lado direito", R(150, 92, 76, 50, "#f6c9a8", 2.4) + P("M144 94L188 80L232 94Z", RD, 2.4) + R(182, 118, 13, 24, "#7a5230", 1.8), 188, 106),
    ("feira", "a feira", "fica no canto de cima, à esquerda", "".join(R(16 + i * 28, 20, 26, 24, "#fff", 2) + P("M%d 20h26l-3-10h-20Z" % (16 + i * 28), c, 2) for i, c in enumerate((RD, GR, BLU))), 56, 32),
    ("ubs", "o posto de saúde", "fica embaixo da Rua do Porto, do lado esquerdo da rua vertical", R(26, 190, 66, 40, "#fff", 2.4) + P("M54 200h10v8h8v9h-8v8h-10v-8h-8v-9h8Z", RD, 1.6), 59, 212),
    ("campo", "o campinho de futebol", "fica embaixo da Rua do Porto, entre a rua vertical e a rua inclinada", R(152, 188, 150, 42, "#8ccb7f", 2.4) + L(227, 188, 227, 230, "#fff", 2) + E(227, 209, 11, 11, "none", 2, "#fff"), 190, 209),
    ("perp", "um cruzamento em ângulo reto", "ali duas ruas perpendiculares se encontram", E(125, 69, 12, 12, "#fff", 3), 125, 69),
    ("obl", "um cruzamento que não é em ângulo reto", "ali a rua inclinada corta a Rua do Porto", E(318, 167, 12, 12, YE, 3), 318, 167)])
PIC["br_ladrilho"] = ("Um painel de ladrilhos", R(0, 0, 360, 240, "#efe4cf", 0) + R(12, 10, 336, 220, "#fffaf0", 2.4), [
    ("triangulo", "o triângulo", "tem 3 lados e 3 vértices, mesmo de ponta-cabeça", P("M26 24H112L69 100Z", YE, 3), 69, 48),
    ("circulo", "o círculo", "não tem lado reto nem vértice", E(176, 62, 40, 40, "#f3a08c", 3), 176, 62),
    ("quadrado", "o quadrado", "tem 4 lados iguais e 4 cantos retos, mesmo inclinado", P("M286 16L334 64L286 112L238 64Z", BLU, 3), 286, 64),
    ("retangulo", "o retângulo", "tem 4 cantos retos e dois lados mais compridos", R(28, 130, 92, 46, "#8fce9f", 3), 74, 153),
    ("paralelogramo", "o paralelogramo", "tem os lados opostos paralelos, mas nenhum canto reto", P("M160 130H242L218 178H136Z", "#c6b2ea", 3), 190, 154),
    ("trapezio", "o trapézio", "tem 4 lados, mas só um par de lados paralelos", P("M262 178H338L318 130H282Z", "#f0b46a", 3), 300, 156),
    ("hexagono", "o hexágono", "tem 6 lados e 6 vértices", P("M96 206L108 188H140L152 206L140 224H108Z", "#9cc9e8", 3), 124, 206)])
PIC["br_mesa"] = ("As formas na mesa da cozinha", R(0, 0, 360, 240, "#f7efe1", 0) + R(0, 178, 360, 62, "#c99b6b", 2.4), [
    ("esfera", "a laranja", "tem forma de esfera: é redonda por todos os lados", E(48, 158, 27, 27, OR, 2.6) + P("M46 131q4-8 12-9", "none", 2.4, GR), 48, 160),
    ("cilindro", "a lata", "tem forma de cilindro: em cima e embaixo há um círculo", P("M96 98V180A27 9 0 0 0 150 180V98", "#a9cdec", 2.6) + E(123, 98, 27, 9, "#e6f1fa", 2.6), 123, 140),
    ("cubo", "o dado", "tem forma de cubo: 6 faces quadradas iguais", R(172, 144, 40, 40, "#fff", 2.6) + P("M172 144L186 130H226L212 144ZM212 144L226 130V170L212 184Z", "#eee", 2.6) + "".join(E(x, y, 3.4, 3.4, K, 0) for x, y in ((182, 154), (202, 154), (192, 164), (182, 174), (202, 174))), 198, 122),
    ("cone", "a casquinha", "tem forma de cone: um círculo e uma ponta", P("M236 118L254 184L272 118Z", "#e3b06d", 2.6) + E(254, 118, 18, 6, "#f6d7a8", 2.6), 254, 106),
    ("bloco", "a caixa de leite", "tem forma de bloco retangular: faces retangulares", R(290, 84, 38, 102, "#f4f7fa", 2.6) + P("M290 84L302 72H340L328 84ZM328 84L340 72V174L328 186Z", "#cfdbe6", 2.6) + R(296, 112, 26, 26, "#8fc3e8", 1.6), 309, 158),
    ("piramide", "a pirâmide de lembrança", "tem uma base e faces triangulares que se juntam em uma ponta", P("M20 104L60 22L82 108Z", "#e6c25a", 2.6) + P("M60 22L82 108L104 92Z", "#cfa640", 2.6), 58, 80)])
PIC["br_prisma"] = ("Um prisma de base triangular", W0, [
    ("base", "uma base", "é um triângulo; há outra igual e paralela a ela", P("M60 190L130 60L170 170Z", "#cfe3f5", 3), 116, 146),
    ("lateral", "uma face lateral", "é um retângulo que liga as duas bases (no desenho em perspectiva ele fica inclinado)", P("M130 60L300 60L340 170L170 170Z", "#f7dcb4", 3), 240, 118),
    ("aresta", "uma aresta", "é o segmento em que duas faces se encontram", L(130, 60, 300, 60, OR, 6), 214, 42),
    ("vertice", "um vértice", "é um ponto em que três arestas se encontram", E(170, 170, 8, 8, RD, 2), 170, 194)])
PIC["br_compasso"] = ("A construção com régua e compasso", W0 + P("M156 36A100 100 0 0 1 156 196M204 36A100 100 0 0 0 204 196", "none", 2, "#9aa5ae") + T(82, 134, "A", 16) + T(278, 134, "B", 16), [
    ("seg", "o segmento AB", "é o segmento que queremos dividir ao meio", L(96, 116, 264, 116, BLU, 5), 128, 100),
    ("med", "a mediatriz", "é perpendicular a AB e passa pelo ponto médio dele", L(180, 14, 180, 222, RD, 4), 216, 210),
    ("cruz", "o cruzamento dos arcos", "está à mesma distância de A e de B, porque a abertura do compasso foi a mesma", E(180, 62, 7, 7, OR, 2), 150, 52),
    ("medio", "o ponto médio", "divide AB em duas partes iguais", E(180, 116, 7, 7, GR, 2), 200, 134)])
PIC["br_triret"] = ("O triângulo retângulo e a altura", W0 + T(116, 32, "A", 16) + T(24, 190, "B", 16) + T(342, 190, "C", 16) + T(118, 206, "H", 16) + P("M118 52L38 188H328Z", "#eef6ff", 2.6) + P("M108.6 67.9L122.3 76.5L131.7 60.8", "none", 2) + R(118, 174, 14, 14, "none", 2), [
    ("c", "o cateto c", "é um dos lados do ângulo reto, o que tem m embaixo dele", L(118, 52, 38, 188, GR, 5), 58, 114),
    ("b", "o cateto b", "é o lado do ângulo reto que tem n embaixo dele", L(118, 52, 328, 188, PU, 5), 240, 100),
    ("h", "a altura h", "sai do ângulo reto e chega à hipotenusa formando 90°", L(118, 52, 118, 188, OR, 4, "8 6"), 134, 124),
    ("m", "a projeção m", "é a parte da hipotenusa que fica embaixo do cateto c", L(38, 188, 118, 188, RD, 6), 78, 212),
    ("n", "a projeção n", "é a parte da hipotenusa que fica embaixo do cateto b", L(118, 188, 328, 188, BLU, 6), 226, 212)])
PIC["br_triangulo"] = ("Um triângulo qualquer", W0 + P("M52 196H318L226 48Z", "#eef6ff", 2.6) + T(36, 206, "A", 16) + T(334, 206, "B", 16) + T(228, 32, "C", 16), [
    ("a", "o lado a", "fica na frente do ângulo de vértice A", L(318, 196, 226, 48, RD, 5), 290, 118),
    ("b", "o lado b", "fica na frente do ângulo de vértice B", L(52, 196, 226, 48, GR, 5), 122, 112),
    ("c", "o lado c", "fica na frente do ângulo de vértice C", L(52, 196, 318, 196, BLU, 5), 186, 218),
    ("ang", "o ângulo Â", "é formado pelos lados b e c", P("M52 196L96 196A44 44 0 0 0 85.5 167.5Z", YE, 2.4), 108, 176)])
PIC["br_histo"] = ("Altura de 24 alunos, em cm", W0 + P("M44 206V24M44 206H346", "none", 2.6) + "".join(L(40, 206 - v * 18, 48, 206 - v * 18, K, 2) + T(28, 206 - v * 18, str(v), 13) for v in (2, 4, 6, 8)) + "".join(T(64 + i * 54, 222, str(145 + 5 * i), 13) for i in range(6)), [
    ("c1", "a classe 145 ⊢ 150", "tem 3 alunos", R(64, 152, 54, 54, "#cfe3f5", 2.4), 91, 180),
    ("c2", "a classe 150 ⊢ 155", "é onde entra quem mede exatamente 150 cm", R(118, 98, 54, 108, "#a9cdec", 2.4), 145, 152),
    ("moda", "a classe de maior frequência", "é a coluna mais alta: 9 alunos", R(172, 44, 54, 162, "#7db2de", 2.4), 199, 124),
    ("c4", "a classe 160 ⊢ 165", "tem 4 alunos", R(226, 134, 54, 72, "#a9cdec", 2.4), 253, 170),
    ("c5", "a classe 165 ⊢ 170", "é a classe com menos alunos: só 2", R(280, 170, 54, 36, "#cfe3f5", 2.4), 307, 188)])
PIC["br_box"] = ("Um box-plot", W0 + P("M20 196H344", "none", 2.6) + "".join(L(20 + i * 54, 190, 20 + i * 54, 202, K, 2) + T(20 + i * 54, 216, str(i * 10), 13) for i in range(7)) + L(74, 104, 128, 104, K, 3) + L(236, 104, 317, 104, K, 3), [
    ("min", "o mínimo", "é o menor valor: 10", L(74, 82, 74, 126, OR, 5), 74, 66),
    ("caixa", "a caixa", "contém a metade central dos dados: vai de 20 até 40", R(128, 66, 108, 76, "#cfe6d6", 3), 208, 104),
    ("q1", "o primeiro quartil, Q1", "tem um quarto dos dados até ele: 20", L(128, 66, 128, 142, BLU, 5), 128, 48),
    ("med", "a mediana", "tem metade dos dados de cada lado: 28", L(171.2, 66, 171.2, 142, RD, 5), 171, 160),
    ("q3", "o terceiro quartil, Q3", "tem três quartos dos dados até ele: 40", L(236, 66, 236, 142, PU, 5), 236, 48),
    ("max", "o máximo", "é o maior valor: 55", L(317, 82, 317, 126, GR, 5), 317, 66)])
def arrow(x1, y1, x2, y2):
    if x1 == x2: return L(x1, y1, x2, y2 - 4) + P("M%d %dl-5 -9h10Z" % (x2, y2), K, 1)
    return L(x1, y1, x2 - 4, y2) + P("M%d %dl-9 -5v10Z" % (x2, y2), K, 1)
PIC["br_fluxo"] = ("Fluxograma: qual é o frete?", W0 + arrow(110, 38, 110, 54) + arrow(110, 86, 110, 102) + arrow(110, 166, 110, 184) + arrow(170, 134, 232, 134) + P("M285 150V218H172", "none", 3) + P("M168 218l10 -5v10Z", K, 1) + T(92, 175, "sim", 12) + T(200, 122, "não", 12), [
    ("inicio", "o início", "é a figura oval: marca onde o algoritmo começa ou termina", E(110, 22, 44, 16, "#cfe6d6", 2.4) + T(110, 22, "início", 13), 170, 22),
    ("entrada", "a entrada de dados", "é o paralelogramo: lê um valor", P("M62 56H172L158 86H48Z", "#cfe3f5", 2.4) + T(110, 71, "ler compra", 13), 200, 72),
    ("decisao", "a decisão", "é o losango: faz uma pergunta e abre dois caminhos", P("M110 102L172 134L110 166L48 134Z", "#f8e2a8", 2.4) + T(110, 134, "compra ≥ 100?", 12), 28, 114),
    ("sim", "o processo do caminho «sim»", "é o retângulo por onde passa uma compra de R$ 150", R(54, 186, 112, 38, "#fbe3d6", 2.4) + T(110, 205, "frete = 0", 13), 30, 206),
    ("nao", "o processo do caminho «não»", "é o retângulo por onde passa uma compra de R$ 80", R(234, 118, 104, 32, "#fbe3d6", 2.4) + T(286, 134, "frete = 15", 13), 286, 102)])
PIC["br_dia"] = ("Um dia inteiro", "".join(R(x, 0, w, 240, c, 0) for x, w, c in ((0, 120, "#fde9b8"), (120, 120, "#bfe3f7"), (240, 120, "#2c3b63"))) + T(60, 222, "manhã", 16) + T(180, 222, "tarde", 16) + T(300, 222, "noite", 16, "#fff"), [
    ("sol", "o sol nascendo", "aparece bem no começo do dia", P("M20 92A34 34 0 0 1 88 92Z", OR, 2.4) + P("M8 92H100", "none", 3), 54, 80),
    ("cafe", "o café da manhã", "é a refeição de quem acabou de acordar", R(36, 136, 34, 32, "#fff", 2.4, 5) + P("M70 142q16 0 14 11t-14 9", "none", 2.4) + P("M46 128q-5-6 0-12M58 128q-5-6 0-12", "none", 2), 53, 184),
    ("sol2", "o sol já alto", "é de tarde, depois do almoço", E(180, 44, 22, 22, YE, 2.4) + "".join(L(180 + 28 * c, 44 + 28 * s, 180 + 37 * c, 44 + 37 * s, OR, 3) for c, s in ((1, 0), (-1, 0), (0, 1), (.7, .7), (-.7, .7), (.7, -.7), (-.7, -.7))), 180, 44),
    ("bola", "a brincadeira depois do almoço", "acontece com o dia ainda claro, na parte do meio", kid(164, 116, GR) + E(202, 156, 9, 9, "#fff", 2.4), 182, 184),
    ("lua", "a lua e as estrelas", "aparecem quando já escureceu", P("M306 26a24 24 0 1 0 18 38a30 30 0 0 1 -18 -38Z", "#f7ecc0", 2) + "".join(E(x, y, 2.4, 2.4, "#fff", 0) for x, y in ((264, 30), (340, 26), (276, 88), (336, 92))), 300, 50),
    ("cama", "a hora de dormir", "é a última coisa do dia", R(262, 150, 78, 20, "#8a5a32", 2.4) + R(278, 136, 62, 18, "#9cc9e8", 2.4, 5) + E(272, 138, 9, 9, "#8a5a3c", 2), 304, 186)])
def cu(x, y): return R(x, y, 34, 34, "#8fc3e8", 2.4) + P("M%d %dl12 -12h34l-12 12Z" % (x, y), "#cfe6f6", 2.4) + P("M%d %dl12 -12v34l-12 12Z" % (x + 34, y), "#5f9fce", 2.4)
def sq(x, y, l): return "".join(R(x + a * 18, y - b * 18, 18, 18, "#f6d58f", 2) for a, b in l)
PIC["br_vistas"] = ("Uma pilha de 5 cubos e suas vistas", W0 + cu(56, 112) + cu(90, 112) + cu(56, 78) + cu(124, 112) + cu(56, 44) + T(108, 170, "frente", 13) + P("M108 206V184", "none", 3, RD) + P("M108 178l-6 10h12Z", RD, 1, RD), [
    ("frente", "a vista de frente", "mostra as alturas 3, 1 e 1, da esquerda para a direita", sq(262, 60, ((0, 0), (0, 1), (0, 2), (1, 0), (2, 0))), 289, 90),
    ("cima", "a vista de cima", "mostra só uma fileira de 3 quadrados", sq(262, 120, ((0, 0), (1, 0), (2, 0))), 289, 150),
    ("lado", "a vista lateral", "mostra uma coluna de 3 quadrados: os cubos baixos ficam escondidos na altura 1", sq(280, 218, ((0, 0), (0, 1), (0, 2))), 318, 208)])
SHORT = {"br_praca": {"dentro": "dentro", "embaixo": "embaixo", "encima": "em cima", "direita": "à direita", "frente": "na frente"},
         "br_bairro": {"escola": "escola", "feira": "feira", "ubs": "posto de saúde", "campo": "campinho", "perp": "perpendiculares", "obl": "não é ângulo reto"},
         "br_ladrilho": {"triangulo": "triângulo", "circulo": "círculo", "quadrado": "quadrado", "retangulo": "retângulo", "paralelogramo": "paralelogramo", "trapezio": "trapézio", "hexagono": "hexágono"},
         "br_mesa": {"esfera": "esfera", "cilindro": "cilindro", "cubo": "cubo", "cone": "cone", "bloco": "bloco retangular", "piramide": "pirâmide"},
         "br_prisma": {"base": "base", "lateral": "face lateral", "aresta": "aresta", "vertice": "vértice"},
         "br_compasso": {"seg": "segmento AB", "med": "mediatriz", "cruz": "mesma distância", "medio": "ponto médio"},
         "br_triret": {"c": "c", "b": "b", "h": "h", "m": "m", "n": "n"}, "br_triangulo": {"a": "a", "b": "b", "c": "c", "ang": "Â"},
         "br_histo": {"c1": "3", "c2": "6", "moda": "9", "c4": "4", "c5": "2"},
         "br_box": {"min": "mínimo", "caixa": "caixa", "q1": "Q1", "med": "mediana", "q3": "Q3", "max": "máximo"},
         "br_fluxo": {"inicio": "início/fim", "entrada": "entrada", "decisao": "decisão", "sim": "sim", "nao": "não"},
         "br_dia": {"sol": "", "cafe": "café", "sol2": "", "bola": "brincar", "lua": "", "cama": "dormir"},
         "br_vistas": {"frente": "de frente", "cima": "de cima", "lado": "de lado"}}
