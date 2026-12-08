# -*- coding: utf-8 -*-
"""Brasil / Computação, 1º ao 5º ano (BNCC Computação, EF01CO01–EF05CO11).
Sem programação em texto: algoritmos com setas, repetições e condições escritas em português, códigos, matrizes, registros, listas e grafos."""
from br_inf import I
import br_inf_gen as D

VQ = "O que significa “{k}”?"
VB = "Qual termo corresponde a esta descrição: {v}?"
COL = "ABCDE"


def std(K, T, G, TF, a, b, T2=None, F=None):
    """conceitos, classificação, verdadeiro ou falso, prática e variados"""
    T2 = T2 or T
    pr = [(K.F(F), 20)] if F else [(K.G(G), 10), (K.P(T2, VQ, VB), 10)]
    mix = [(K.F(F), 8), (K.P(T, VQ, VB), 6), (K.G(G), 6)] if F else [(K.P(T, VQ, VB), 10), (K.TF(*TF, topic=b), 10)]
    return [("Conceitos", [(K.P(T, VQ, VB), 20)]), ("Classifique", [(K.G(G), 20)]),
            ("Verdadeiro ou falso?", [(K.TF(*TF, topic=a), 10), (K.TF(*TF, topic=b), 10)]),
            ("Na prática", pr), ("Exercícios variados", mix)]


# ------------------------------------------------------------------ geradores
TAREFAS = [("escovar os dentes", ["pegar a escova", "colocar a pasta", "escovar os dentes", "enxaguar a boca"]),
           ("plantar uma semente", ["colocar terra no vaso", "fazer um buraquinho", "colocar a semente", "regar a terra"]),
           ("fazer um sanduíche", ["pegar duas fatias de pão", "passar manteiga", "colocar o queijo", "fechar o sanduíche"]),
           ("lavar as mãos", ["molhar as mãos", "passar sabonete", "esfregar as mãos", "enxaguar e secar"]),
           ("vestir-se para a escola", ["vestir a camiseta", "vestir a bermuda", "calçar as meias", "calçar o tênis"]),
           ("ligar o computador", ["apertar o botão de ligar", "esperar a tela acender", "digitar a senha", "abrir o programa"]),
           ("tirar uma foto com o celular", ["desbloquear o celular", "abrir a câmera", "apontar para a paisagem", "tocar no botão de foto"]),
           ("guardar um desenho no computador", ["terminar o desenho", "clicar em Salvar", "escrever o nome do arquivo", "confirmar"]),
           ("atravessar a rua", ["ir até a faixa de pedestres", "esperar o sinal verde", "olhar para os dois lados", "atravessar andando"]),
           ("fazer suco de laranja", ["lavar as laranjas", "cortar as laranjas", "espremer as laranjas", "servir o suco no copo"]),
           ("mandar uma mensagem", ["abrir o aplicativo", "escolher o contato", "escrever a mensagem", "tocar em Enviar"]),
           ("arrumar a mochila", ["ver o horário das aulas", "separar os cadernos", "guardar o estojo", "fechar a mochila"])]
POS = ["primeiro", "segundo", "terceiro", "último"]


def f_seq(R):
    t, st = R.choice(TAREFAS)
    k = R.randrange(4)
    return D.sq("Algoritmo para <b>%s</b>. Qual é o <b>%s</b> passo?" % (t, POS[k]), st[k], [s for s in st if s != st[k]], "A ordem é: %s." % " → ".join(st))


SETA = {"→": (1, 0), "←": (-1, 0), "↑": (0, 1), "↓": (0, -1)}


def f_seta(R):
    x, y = R.randint(0, 2), R.randint(1, 3)
    start = "%s%d" % (COL[x], y)
    cmds = []
    for _ in range(R.randint(3, 5)):
        opts = [s for s, (dx, dy) in SETA.items() if 0 <= x + dx < 5 and 1 <= y + dy <= 5]
        s = R.choice(opts)
        cmds.append(s)
        x, y = x + SETA[s][0], y + SETA[s][1]
    a = "%s%d" % (COL[x], y)
    wr = []
    for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1)]:
        if 0 <= x + dx < 5 and 1 <= y + dy <= 5:
            wr.append("%s%d" % (COL[x + dx], y + dy))
    if start != a:
        wr.insert(0, start)
    return D.sq("Numa malha, as colunas são A, B, C, D, E (da esquerda para a direita) e as linhas são 1 a 5 (de baixo para cima). "
                "Um robô está na casa <b>%s</b> e segue as setas: <b>%s</b>. Em que casa ele para?" % (start, " ".join(cmds)), a, wr,
                "Cada seta move uma casa: → e ← mudam a letra, ↑ e ↓ mudam o número. O robô termina em %s." % a)


AL = {i + 1: c for i, c in enumerate("ABCDEFGHIJKLMNOPQRSTUVWXYZ")}
PAL = ["CASA", "BOLA", "GATO", "SAPO", "PATO", "MALA", "DADO", "FOCA", "LUA", "SOL", "MAR", "RIO", "UVA", "PIPA", "BOCA", "MESA", "VACA", "FADA", "LOBO", "SUCO", "BEBE", "NAVE", "TATU", "JACA"]


def f_codigo(R):
    w = R.choice(PAL)
    nums = "-".join(str(ord(c) - 64) for c in w)
    if R.random() < 0.5:
        wr = [x for x in PAL if len(x) == len(w) and x != w]
        return D.sq("No código secreto, cada letra vira o seu número no alfabeto: A = 1, B = 2, C = 3 … Z = 26. Que palavra é <b>%s</b>?" % nums, w, R.sample(wr, min(4, len(wr))),
                    "%s = %s." % (nums, " ".join("%s → %s" % (n, AL[int(n)]) for n in nums.split("-"))))
    other = [x for x in PAL if x != w]
    wr = ["-".join(str(ord(c) - 64) for c in x) for x in R.sample(other, 2)]
    wr.append("-".join(str(ord(c) - 64 + 1) for c in w))
    wr.append("-".join(str(ord(c) - 64) for c in w[::-1]))
    return D.sq("No código secreto, A = 1, B = 2, C = 3 … Z = 26. Como se escreve <b>%s</b> nesse código?" % w, nums, wr,
                "Troca-se cada letra pelo seu número: %s." % ", ".join("%s = %d" % (c, ord(c) - 64) for c in w))


ACOES = [("bater palmas", "palmas"), ("pular", "pulos"), ("girar", "giros"), ("bater os pés", "batidas de pé"), ("estalar os dedos", "estalos")]
FEM = {"palmas", "batidas de pé"}


def quant(x):
    return ("Quantas " if x in FEM else "Quantos ") + x


def f_rep(R):
    (a1, n1), (a2, n2) = R.sample(ACOES, 2)
    v, p, q = R.randint(2, 5), R.randint(1, 3), R.randint(1, 3)
    k = R.random() < 0.5
    ans = v * (p if k else q)
    alvo = n1 if k else n2
    return D.sq("Repita <b>%d vezes</b>: %s %d %s e %s %d %s. %s você faz no total?" % (v, a1, p, "vez" if p == 1 else "vezes", a2, q, "vez" if q == 1 else "vezes", quant(alvo)), str(ans),
                [str(v + (p if k else q)), str(v), str(ans + v), str(v * (p + q))],
                "O bloco é repetido %d vezes, e cada vez tem %d %s: %d × %d = %d." % (v, p if k else q, alvo, v, p if k else q, ans))


def f_enquanto(R):
    a, s, lim = R.choice([0, 1, 2, 5, 10]), R.choice([2, 3, 4, 5, 10]), R.choice([12, 15, 20, 25, 30, 40, 50])
    x, n = a, 0
    while x < lim:
        x += s
        n += 1
    if n < 2 or n > 12:
        return None
    if R.random() < 0.5:
        return D.sq("Comece no número <b>%d</b>. Enquanto o número for menor que %d, some %d. Quantas vezes você soma?" % (a, lim, s), str(n),
                    [str(n + 1), str(n - 1), str(lim // s), str(x)], "Os números são: %s. São %d somas." % (", ".join(str(a + s * i) for i in range(n + 1)), n))
    return D.sq("Comece no número <b>%d</b>. Enquanto o número for menor que %d, some %d. Com que número você termina?" % (a, lim, s), str(x),
                [str(x - s), str(lim), str(x + s), str(n)], "Os números são: %s. A repetição para em %d, que já não é menor que %d." % (", ".join(str(a + s * i) for i in range(n + 1)), x, lim))


def _frase(R, val):
    """uma frase verdadeira (val=True) ou falsa sobre números"""
    while True:
        k = R.randrange(4)
        a, b = R.randint(2, 30), R.randint(2, 30)
        if k == 0 and a != b:
            t, v = "%d é maior que %d" % (a, b), a > b
        elif k == 1 and a != b:
            t, v = "%d não é maior que %d" % (a, b), not a > b
        elif k == 2:
            t, v = "%d é par" % a, a % 2 == 0
        elif k == 3:
            t, v = "%d não é par" % a, a % 2 == 1
        else:
            continue
        if v == val:
            return t


def f_vf(R):
    if R.random() < 0.5:
        a = _frase(R, True)
        ws = []
        while len(ws) < 3:
            f = _frase(R, False)
            if f not in ws:
                ws.append(f)
        return D.sq("Qual destas frases é <b>verdadeira</b>?", a, ws, "“%s” é verdadeira; as outras são falsas." % a)
    a = _frase(R, False)
    ws = []
    while len(ws) < 3:
        f = _frase(R, True)
        if f not in ws:
            ws.append(f)
    return D.sq("Qual destas frases é <b>falsa</b>?", a, ws, "“%s” é falsa. A palavra “não” troca verdadeiro por falso." % a)


OBJ = ["gato", "bola", "flor", "carro", "pipa", "peixe", "livro", "estrela", "maçã", "lápis", "sapo", "chave"]


def _malha(R):
    cells = R.sample([(x, y) for x in range(4) for y in range(1, 5)], 5)
    objs = R.sample(OBJ, 5)
    grid = {c: o for c, o in zip(cells, objs)}
    rows = ["<tr><th></th>%s</tr>" % "".join("<th>%s</th>" % COL[x] for x in range(4))]
    for y in range(4, 0, -1):
        rows.append("<tr><th>%d</th>%s</tr>" % (y, "".join("<td>%s</td>" % grid.get((x, y), "") for x in range(4))))
    return grid, "<table class='sn-table'>%s</table>" % "".join(rows)


def f_matriz(R):
    grid, tab = _malha(R)
    (x, y), o = R.choice(sorted(grid.items()))
    pos = "%s%d" % (COL[x], y)
    if R.random() < 0.5:
        wr = ["%s%d" % (COL[y - 1], x + 1), "%s%d" % (COL[x], 5 - y)] + ["%s%d" % (COL[a], b) for (a, b) in grid if (a, b) != (x, y)]
        return D.sq("Na tabela, a letra indica a coluna e o número indica a linha." + tab + "Em que casa está o <b>%s</b>?" % o, pos, wr,
                    "O %s está na coluna %s e na linha %d: %s." % (o, COL[x], y, pos))
    return D.sq("Na tabela, a letra indica a coluna e o número indica a linha." + tab + "O que está na casa <b>%s</b>?" % pos, o, [v for v in grid.values() if v != o],
                "Coluna %s, linha %d: %s." % (COL[x], y, o))


NOMES = ["Ana", "Bruno", "Clara", "Davi", "Elisa", "Felipe", "Giovana", "Heitor", "Isabela", "João", "Lívia", "Miguel"]
CIDADES = ["Recife", "Manaus", "Curitiba", "Salvador", "Belém", "Natal", "Goiânia", "Fortaleza"]
CORES = ["azul", "verde", "amarelo", "vermelho", "roxo", "laranja"]
BICHOS = ["cachorro", "gato", "papagaio", "tartaruga", "coelho", "peixe"]


def f_registro(R):
    nome, idade, cid, cor, bicho = R.choice(NOMES), R.randint(8, 11), R.choice(CIDADES), R.choice(CORES), R.choice(BICHOS)
    campos = [("nome", nome), ("idade", "%d anos" % idade), ("cidade", cid), ("cor favorita", cor), ("animal de estimação", bicho)]
    ficha = "<table class='sn-table'>%s</table>" % "".join("<tr><th>%s</th><td>%s</td></tr>" % c for c in campos)
    c, v = R.choice(campos)
    if R.random() < 0.5:
        return D.sq("Veja o registro de uma criança:" + ficha + "Qual é o valor do campo <b>%s</b>?" % c, v, [w for k, w in campos if k != c],
                    "No registro, cada campo tem um nome e um valor. O campo %s vale %s." % (c, v))
    return D.sq("Veja o registro de uma criança:" + ficha + "Em qual campo está o valor <b>%s</b>?" % v, c, [k for k, w in campos if k != c],
                "O valor %s está no campo %s." % (v, c))


def f_aninhada(R):
    (a1, n1), (a2, n2) = R.sample(ACOES, 2)
    e, i = R.randint(2, 4), R.randint(2, 4)
    k = R.random() < 0.5
    ans = e * i if k else e
    alvo = n1 if k else n2
    return D.sq("Repita <b>%d vezes</b>: [repita <b>%d vezes</b>: %s] e depois %s uma vez. %s você faz no total?" % (e, i, a1, a2, quant(alvo)), str(ans),
                [str(e + i), str(e * i + 1) if k else str(e * i), str(i), str(e * (i + 1))],
                "A repetição de dentro acontece inteira a cada volta da repetição de fora. %s" % ("%d × %d = %d %s." % (e, i, ans, alvo) if k else "A ação de fora acontece só %d vezes." % e))


def f_bin(R):
    w = R.choice([3, 4, 5])
    n = R.randint(1, 2 ** w - 1)
    s = format(n, "0%db" % w)
    pesos = [2 ** (w - 1 - i) for i in range(w)]
    if R.random() < 0.5:
        return D.sq("Cartões com pontos: %s. O 1 mostra o cartão e o 0 esconde. Quantos pontos aparecem em <b>%s</b>?" % (", ".join(str(p) for p in pesos), s), str(n),
                    [str(s.count("1")), str(n + 1), str(int(s[::-1], 2)), str(n - 1)], "Somam-se os cartões com 1: %s = %d." % (" + ".join(str(p) for p, c in zip(pesos, s) if c == "1"), n))
    wr = [format(n + 1, "0%db" % w) if n + 1 < 2 ** w else format(n - 2, "0%db" % w), s[::-1] if s[::-1] != s else format(n ^ 1, "0%db" % w), format(n - 1, "0%db" % w), format(n ^ (2 ** (w - 1)), "0%db" % w)]
    return D.sq("Cartões com pontos: %s. Como se mostra o número <b>%d</b> com 1 (cartão aparece) e 0 (cartão escondido)?" % (", ".join(str(p) for p in pesos), n), s, wr,
                "%d = %s, então o código é %s." % (n, " + ".join(str(p) for p, c in zip(pesos, s) if c == "1"), s))


RGB = [("vermelho", (255, 0, 0)), ("verde", (0, 255, 0)), ("azul", (0, 0, 255)), ("amarelo", (255, 255, 0)), ("ciano", (0, 255, 255)),
       ("magenta", (255, 0, 255)), ("preto", (0, 0, 0)), ("branco", (255, 255, 255)), ("cinza", (128, 128, 128))]


def f_rgb(R):
    k = R.randrange(3)
    if k == 0:
        c, v = R.choice(RGB)
        return D.sq("Na tela, cada pixel mistura luz vermelha, verde e azul (R, G, B), de 0 a 255. Que cor é <b>(%d, %d, %d)</b>?" % v, c, [x for x, _ in RGB if x != c],
                    "(%d, %d, %d) é %s." % (v + (c,)))
    if k == 1:
        c, v = R.choice(RGB)
        return D.sq("Qual código RGB (R, G, B) representa a cor <b>%s</b>?" % c, "(%d, %d, %d)" % v, ["(%d, %d, %d)" % w for x, w in RGB if x != c],
                    "Na cor %s, R = %d, G = %d e B = %d." % (c, v[0], v[1], v[2]))
    w, h = R.randint(3, 12), R.randint(3, 12)
    return D.sq("Uma imagem pequena tem <b>%d pixels de largura</b> e <b>%d pixels de altura</b>. Quantos pixels ela tem?" % (w, h), str(w * h),
                [str(w + h), str(2 * (w + h)), str(w * h + w), str(w * h - h)], "Pixels = largura × altura = %d × %d = %d." % (w, h, w * h))


FRUTAS = ["banana", "uva", "maçã", "manga", "caju", "goiaba", "pera", "kiwi", "melão", "laranja", "açaí", "acerola"]


def f_lista(R):
    L = R.sample(FRUTAS, R.randint(3, 5))
    k = R.randrange(4)
    show = "[%s]" % ", ".join(L)
    if k == 0:
        x = R.choice([f for f in FRUTAS if f not in L])
        L2 = L + [x]
        return D.sq("A lista de compras é %s. Acrescentamos <b>%s</b> no fim. Quantos itens tem a lista agora?" % (show, x), str(len(L2)),
                    [str(len(L)), str(len(L2) + 1), str(len(L2) * 2), str(len(L2) - 2)], "Havia %d itens; com mais um, ficam %d." % (len(L), len(L2)))
    if k == 1:
        i = R.randrange(len(L))
        return D.sq("A lista é %s. Qual é o item na posição <b>%d</b> (contando do 1)?" % (show, i + 1), L[i], [f for f in L if f != L[i]] + [R.choice([f for f in FRUTAS if f not in L])],
                    "Contando da esquerda, a posição %d é %s." % (i + 1, L[i]))
    if k == 2:
        x = R.choice(L)
        L2 = [f for f in L if f != x]
        a = "[%s]" % ", ".join(L2)
        return D.sq("A lista é %s. Tiramos o item <b>%s</b>. Como fica a lista?" % (show, x), a,
                    ["[%s]" % ", ".join(L[:-1]), "[%s]" % ", ".join(L[1:]), "[%s]" % ", ".join(L + [x]), "[%s]" % ", ".join(L)],
                    "Tira-se só %s; os outros ficam na mesma ordem." % x)
    x = R.choice([f for f in FRUTAS if f not in L])
    i = R.randrange(1, len(L))
    L2 = L[:i] + [x] + L[i:]
    return D.sq("A lista é %s. Colocamos <b>%s</b> na posição %d. Qual item fica na posição %d depois disso?" % (show, x, i + 1, i + 2), L2[i + 1],
                [x, L2[i - 1], L2[-1] if L2[-1] != L2[i + 1] else L2[0], R.choice([f for f in FRUTAS if f not in L2])],
                "A lista nova é [%s]; os itens depois da posição %d andam uma casa." % (", ".join(L2), i + 1))


LUGARES = ["Escola", "Praça", "Mercado", "Biblioteca", "Parque", "Hospital", "Estação"]


def f_grafo(R):
    s = R.sample(LUGARES, R.randint(5, 6))
    e = set()
    for i in range(1, len(s)):
        e.add(tuple(sorted((s[i], R.choice(s[:i])))))
    for _ in range(R.randint(1, 2)):
        e.add(tuple(sorted(R.sample(s, 2))))
    e = sorted(e)
    adj = {x: sorted([b for a, b in e if a == x] + [a for a, b in e if b == x]) for x in s}
    txt = "; ".join("%s–%s" % p for p in e)
    k = R.randrange(3)
    if k == 0:
        x = R.choice(s)
        d = len(adj[x])
        return D.sq("Um mapa tem caminhos entre lugares (vértices): %s. Quantos caminhos saem de <b>%s</b>?" % (txt, x), str(d),
                    [str(d + 1), str(d - 1) if d > 1 else str(d + 2), str(len(e)), str(len(s))], "%s se liga a: %s." % (x, ", ".join(adj[x])))
    if k == 1:
        return D.sq("Um mapa tem caminhos entre lugares (vértices): %s. Quantos caminhos (arestas) há no mapa?" % txt, str(len(e)),
                    [str(len(s)), str(len(e) + 1), str(len(e) - 1), str(len(e) * 2)], "Contam-se os caminhos da lista: %d." % len(e))
    x = R.choice(s)
    viz = adj[x]
    nao = [y for y in s if y != x and y not in viz]
    if len(nao) < 3:
        return None
    a = R.choice(viz)
    return D.sq("Um mapa tem caminhos entre lugares (vértices): %s. Qual lugar tem caminho direto com <b>%s</b>?" % (txt, x), a, R.sample(nao, 3),
                "Os vizinhos de %s são: %s." % (x, ", ".join(viz)))


def f_logica(R):
    t1, t2 = _frase(R, R.random() < 0.5), _frase(R, R.random() < 0.5)
    v1 = _val(t1)
    v2 = _val(t2)
    op = R.choice(["E", "OU", "NÃO"])
    if op == "NÃO":
        q = "A = “%s”. Qual é o valor de <b>NÃO A</b>?" % t1
        v = not v1
        e = "A é %s; NÃO troca o valor: %s." % (_vf(v1), _vf(v))
    else:
        q = "A = “%s” e B = “%s”. Qual é o valor de <b>A %s B</b>?" % (t1, t2, op)
        v = (v1 and v2) if op == "E" else (v1 or v2)
        e = "A é %s e B é %s. %s Resultado: %s." % (_vf(v1), _vf(v2), "E só é verdadeiro quando os dois são verdadeiros." if op == "E" else "OU é verdadeiro quando pelo menos um é verdadeiro.", _vf(v))
    return D.sq(q, _vf(v), [_vf(not v), "depende", "nenhum dos dois"], e)


def _vf(v):
    return "verdadeiro" if v else "falso"


def _val(t):
    p = t.split()
    a = int(p[0])
    if "par" in p:
        return (a % 2 == 0) != ("não" in p)
    b = int(p[-1])
    return (a > b) != ("não" in p)


def f_selecao(R):
    k = R.randrange(3)
    if k == 0:
        ns = [R.randint(1, 20) for _ in range(5)]
        a = "".join("A" if n % 2 == 0 else "V" for n in ns)
        wr = ["".join("V" if c == "A" else "A" for c in a), a[::-1] if a[::-1] != a else a[1:] + a[0], "".join("A" if n > 10 else "V" for n in ns)]
        wr.append(a[:-1] + ("A" if a[-1] == "V" else "V"))
        return D.sq("Para cada número, <b>se for par, escreva A (azul); senão, escreva V (vermelho)</b>. Números: %s. O que você escreve?" % ", ".join(map(str, ns)), a, wr,
                    "Pares: %s." % (", ".join(str(n) for n in ns if n % 2 == 0) or "nenhum"))
    if k == 1:
        n = R.randint(30, 99) / 10
        lim = R.choice([5, 6, 7])
        ok = n >= lim
        nota = ("%.1f" % n).replace(".", ",")
        return D.sq("Algoritmo: <b>se a nota for maior ou igual a %d, escreva “aprovado”; senão, escreva “recuperação”</b>. A nota é %s. O que o algoritmo escreve?" % (lim, nota),
                    "aprovado" if ok else "recuperação", ["recuperação" if ok else "aprovado", "nada", "aprovado e recuperação"],
                    "%s %s %d, então vale a parte do %s." % (nota, "≥" if ok else "&lt;", lim, "se" if ok else "senão"))
    t = R.randint(10, 38)
    a = "levar casaco" if t < 18 else ("levar guarda-sol" if t > 30 else "sair normalmente")
    return D.sq("Algoritmo: <b>se a temperatura for menor que 18 °C, levar casaco; senão, se for maior que 30 °C, levar guarda-sol; senão, sair normalmente</b>. Faz %d °C. O que fazer?" % t,
                a, [x for x in ["levar casaco", "levar guarda-sol", "sair normalmente", "ficar em casa"] if x != a], "Testam-se as condições na ordem: %d °C → %s." % (t, a))


# ------------------------------------------------------------------ tabelas
ORG = [("padrão", "algo que se repete ou que vários objetos têm em comum"), ("semelhança", "uma característica igual em dois objetos"),
       ("diferença", "uma característica que muda de um objeto para outro"), ("classificar", "separar objetos em grupos pela característica"),
       ("característica", "algo que descreve um objeto, como cor, forma ou tamanho"), ("grupo", "um conjunto de objetos parecidos"),
       ("ordenar", "colocar objetos em ordem, por exemplo do menor para o maior"), ("pasta", "um lugar do computador para guardar arquivos parecidos juntos"),
       ("arquivo", "um desenho, texto ou foto guardado no computador"), ("etiqueta", "um nome escrito para mostrar o que há num grupo")]
ORG_G = {"as frutas": ["banana", "uva", "manga", "caju", "goiaba"], "os animais": ["gato", "cachorro", "tartaruga", "arara", "capivara"],
         "os meios de transporte": ["ônibus", "bicicleta", "barco", "avião", "metrô"], "os materiais escolares": ["lápis", "borracha", "caderno", "régua", "apontador"]}
ORG_TF = (["Classificar é separar objetos em grupos.", "Um padrão é algo que se repete.", "Podemos separar brinquedos pela cor ou pelo tamanho.",
           "No computador, fotos parecidas podem ficar na mesma pasta.", "Uma bola e uma laranja têm em comum a forma redonda.", "Ordenar do menor para o maior também é organizar."],
          [("Só existe um jeito de classificar objetos.", "Podemos classificar por cor, forma, tamanho e outras características."), ("Um padrão nunca se repete.", "Um padrão é justamente o que se repete."),
           ("Uma banana e um gato estão no mesmo grupo das frutas.", "O gato é um animal."), ("No computador, os arquivos não podem ser organizados.", "Podemos organizá-los em pastas.")])

SEQ = [("algoritmo", "uma sequência de passos para resolver um problema"), ("passo", "uma ação de um algoritmo"), ("ordem", "a posição de cada passo: primeiro, segundo, terceiro"),
       ("sequência", "passos feitos um depois do outro"), ("instrução", "uma ordem clara, como “pule” ou “ande para a frente”"),
       ("seta", "um símbolo que mostra a direção do movimento"), ("início", "o ponto de partida de um algoritmo"), ("fim", "o ponto em que o algoritmo termina"),
       ("erro", "um passo trocado ou que falta e atrapalha o resultado"), ("receita", "um algoritmo para preparar um alimento")]
SEQ_TF = (["Uma receita de bolo é um algoritmo.", "A ordem dos passos é importante.", "Um algoritmo precisa ter um fim.", "Cada passo deve ser claro.",
           "Se trocarmos a ordem dos passos, o resultado pode dar errado.", "Podemos desenhar um algoritmo com setas."],
          [("A ordem dos passos não importa.", "Calçar o tênis antes da meia dá errado."), ("Um algoritmo nunca termina.", "Ele tem fim."),
           ("Só computadores usam algoritmos.", "Pessoas também usam, por exemplo ao seguir uma receita."), ("Passos confusos ajudam a entender.", "Os passos devem ser claros.")])

INFO = [("informação", "algo que conta ou mostra uma ideia, como uma notícia ou um aviso"), ("código", "um jeito combinado de escrever uma mensagem com símbolos"),
        ("símbolo", "um sinal que representa uma ideia, como ♥ para amor"), ("mensagem", "a informação que uma pessoa envia para outra"),
        ("semáforo", "um código de cores: vermelho para, verde segue"), ("placa", "um aviso com símbolos na rua ou na escola"),
        ("emoji", "um pequeno desenho usado em mensagens no celular"), ("alfabeto", "o conjunto de letras para escrever palavras"),
        ("número", "um símbolo para representar quantidades"), ("Braille", "um código de pontos em relevo lido com os dedos")]
INFO_G = {"as formas de enviar uma mensagem": ["carta", "bilhete", "telefonema", "e-mail", "mensagem de celular"],
          "os códigos com cores e sinais": ["semáforo", "placa de trânsito", "bandeira", "apito do juiz", "sinal de libras"],
          "os lugares onde a informação fica guardada": ["livro", "caderno", "computador", "pen drive", "agenda"]}
INFO_TF = (["Uma informação pode ser guardada num caderno ou num computador.", "No semáforo, a cor vermelha manda parar.", "O Braille é lido com os dedos.",
            "Uma mesma mensagem pode ser escrita com letras ou com números.", "Um desenho também pode passar uma informação."],
           [("Informação só pode ser escrita com letras.", "Podemos usar números, cores, desenhos e sons."), ("No semáforo, o verde manda parar.", "O verde manda seguir."),
            ("Um código secreto não pode ser decifrado.", "Quem conhece a regra consegue decifrar."), ("Uma carta não guarda informação.", "Uma carta guarda e leva uma mensagem.")])

ART = [("computador", "uma máquina que guarda informações e segue instruções"), ("celular", "um aparelho para ligar, mandar mensagens e usar aplicativos"),
       ("tablet", "um aparelho com tela grande que se toca com os dedos"), ("impressora", "uma máquina que coloca no papel o que está no computador"),
       ("câmera", "um aparelho para tirar fotos e fazer vídeos"), ("televisão", "um aparelho para assistir a programas e filmes"),
       ("caixa eletrônico", "uma máquina do banco para pegar dinheiro"), ("relógio digital", "um aparelho que mostra as horas com números"),
       ("aplicativo", "um programa que usamos no celular ou no tablet"), ("internet", "uma rede que liga computadores do mundo inteiro")]
ART_G = {"os aparelhos que mostram imagens": ["televisão", "tablet", "monitor", "projetor", "celular com vídeo"],
         "os aparelhos que tocam sons": ["caixa de som", "fone de ouvido", "rádio", "alto-falante", "campainha eletrônica"],
         "as tecnologias usadas no trânsito": ["semáforo", "radar de velocidade", "GPS", "catraca do ônibus", "cancela do estacionamento"]}
ART_TF = (["O celular é uma tecnologia que usamos todos os dias.", "A impressora coloca no papel o que está no computador.", "Um aplicativo é um programa.",
           "O GPS ajuda a encontrar caminhos.", "A tecnologia pode ajudar pessoas com deficiência."],
          [("O computador funciona sem energia.", "Ele precisa de energia elétrica ou de bateria."), ("A internet liga só dois computadores.", "Ela liga computadores do mundo inteiro."),
           ("Uma tesoura é um aparelho digital.", "Ela não usa programas nem energia."), ("O celular só serve para ligar.", "Ele também manda mensagens, tira fotos e usa aplicativos.")])

SEG1 = [("senha", "um segredo que protege um aparelho ou uma conta"), ("postura", "o jeito de sentar: costas retas e pés no chão"),
        ("pausa", "um descanso dos olhos e do corpo depois de usar a tela"), ("adulto de confiança", "a pessoa a quem você pede ajuda, como pais ou professores"),
        ("dado pessoal", "uma informação sobre você, como nome, endereço e telefone"), ("tomada", "o lugar da parede onde se liga o carregador"),
        ("estranho", "uma pessoa que você não conhece"), ("tempo de tela", "quanto tempo você passa olhando para telas")]
SEG_G = {"as atitudes seguras": ["pedir ajuda a um adulto", "fazer pausas", "sentar com as costas retas", "guardar a senha em segredo", "secar as mãos antes de usar o aparelho"],
         "as atitudes perigosas": ["contar o endereço a um estranho", "mexer em tomada com mãos molhadas", "usar o celular no escuro por horas",
                                   "comer em cima do teclado", "aceitar convite de estranho na internet"]}
SEG_TF = (["Senha é um segredo.", "É bom fazer pausas quando usamos telas.", "Se algo nos assusta na internet, contamos a um adulto.", "Não devemos mexer em tomadas com as mãos molhadas.",
           "Sentar com as costas retas protege a coluna.", "Não contamos o endereço de casa para estranhos."],
          [("Posso contar minha senha para qualquer amigo.", "A senha é só sua e dos seus responsáveis."), ("Ficar horas na tela sem parar faz bem.", "É preciso fazer pausas."),
           ("Posso aceitar presentes de estranhos na internet.", "Isso é perigoso; conte a um adulto."), ("Comer em cima do teclado não tem problema.", "Migalhas e líquidos estragam o aparelho.")])

MOD = [("modelo", "uma representação simples de um objeto real"), ("atributo", "uma característica do objeto, como cor ou tamanho"),
       ("valor", "o que um atributo vale num objeto, como “azul” para a cor"), ("mapa", "um modelo de um lugar visto de cima"),
       ("maquete", "um modelo pequeno de uma construção"), ("desenho", "um modelo feito no papel"), ("comparar", "procurar o que é igual e o que é diferente"),
       ("legenda", "a explicação dos símbolos de um mapa"), ("brinquedo", "um modelo de carrinho, avião ou casa para brincar"), ("globo", "um modelo da Terra")]
MOD_G = {"os atributos": ["cor", "tamanho", "forma", "número de rodas", "material"], "os valores de cor": ["azul", "vermelho", "verde", "amarelo", "preto"],
         "os valores de forma": ["redondo", "quadrado", "triangular", "comprido", "oval"]}
MOD_TF = (["Um globo é um modelo da Terra.", "A cor é um atributo.", "Uma maquete é menor que a construção real.", "Num modelo deixamos de lado detalhes que não importam.",
           "Dois carros podem ter o mesmo modelo e cores diferentes."],
          [("Um modelo precisa ter todos os detalhes do objeto real.", "Um modelo mostra só o que importa."), ("“Azul” é um atributo.", "Azul é um valor do atributo cor."),
           ("Um mapa mostra o lugar de lado.", "O mapa mostra o lugar visto de cima."), ("Uma maquete é sempre maior que o prédio.", "A maquete é menor.")])

REP = [("repetição", "fazer o mesmo passo várias vezes"), ("repita", "a instrução que manda fazer algo mais de uma vez"),
       ("número de vezes", "quantas vezes um passo é repetido"), ("pictograma", "um desenho simples que representa uma ação"),
       ("padrão de dança", "passos que se repetem na mesma ordem"), ("bloco", "o conjunto de passos que fica dentro de uma repetição"),
       ("contar", "descobrir quantas vezes algo aconteceu"), ("economizar passos", "escrever menos usando a repetição"),
       ("ciclo", "uma volta completa de uma repetição"), ("simular", "fazer de conta que somos o computador e seguir os passos")]
REP_TF = (["“Repita 3 vezes: pule” manda pular 3 vezes.", "A repetição deixa o algoritmo mais curto.", "Podemos escrever um algoritmo com desenhos.",
           "Uma música com refrão tem repetição.", "Para contar as palmas, multiplicamos as voltas pelas palmas de cada volta."],
          [("“Repita 4 vezes: pule” manda pular 1 vez.", "Manda pular 4 vezes."), ("A repetição deixa o algoritmo mais comprido.", "Ela deixa mais curto."),
           ("Só se pode escrever algoritmos com letras.", "Também com desenhos, setas e fala."), ("Na repetição, os passos mudam de ordem a cada volta.", "A ordem continua a mesma.")])

MAQ = [("instrução", "uma ordem que a máquina sabe executar"), ("conjunto de instruções", "a lista de ordens que uma máquina entende"),
       ("controle remoto", "um aparelho que envia instruções para a televisão"), ("botão", "uma peça que, ao ser apertada, envia uma instrução"),
       ("micro-ondas", "uma máquina que entende instruções como tempo e potência"), ("robô", "uma máquina que se move seguindo instruções"),
       ("máquina de lavar", "uma máquina que segue programas como enxaguar e centrifugar"), ("elevador", "uma máquina que recebe a instrução do andar"),
       ("calculadora", "uma máquina que faz contas com as teclas apertadas"), ("semáforo", "uma máquina que troca as cores numa ordem programada")]
MAQ_G = {"as instruções de um robô de chão": ["ande para a frente", "vire à direita", "vire à esquerda", "pare", "ande para trás"],
         "as instruções de um micro-ondas": ["escolher o tempo", "escolher a potência", "iniciar", "pausar", "abrir a porta"],
         "as instruções de um controle remoto": ["mudar de canal", "aumentar o volume", "diminuir o volume", "ligar a TV", "desligar a TV"]}
MAQ_TF = (["Cada máquina entende o seu próprio conjunto de instruções.", "O controle remoto envia instruções à televisão.", "O micro-ondas precisa da instrução do tempo.",
           "Um robô pode seguir uma sequência de setas.", "A calculadora faz contas seguindo as teclas apertadas."],
          [("Todas as máquinas entendem as mesmas instruções.", "Cada máquina tem as suas."), ("O micro-ondas entende “mudar de canal”.", "Essa é instrução da televisão."),
           ("Um robô decide sozinho o que fazer, sem instruções.", "Ele segue as instruções programadas."), ("O elevador não precisa saber o andar.", "Ele recebe o andar pelo botão.")])

HS = [("hardware", "as partes físicas do computador, que podemos tocar"), ("software", "os programas que dizem ao computador o que fazer"),
      ("teclado", "a peça para digitar letras e números"), ("mouse", "a peça para mover a setinha na tela e clicar"), ("tela", "a peça que mostra imagens"),
      ("jogo", "um software para brincar"), ("aplicativo", "um software do celular ou do tablet"), ("editor de desenho", "um software para desenhar"),
      ("fone de ouvido", "um hardware para escutar sons"), ("navegador", "um software para abrir páginas da internet")]
HS_G = {"o hardware": ["teclado", "mouse", "tela", "impressora", "caixa de som", "fone de ouvido"],
        "o software": ["jogo", "editor de texto", "navegador", "editor de desenho", "aplicativo de mensagens", "calculadora do celular"]}
HS_TF = (["O mouse é hardware.", "Um jogo é software.", "O hardware pode ser tocado.", "Sem software o computador não sabe o que fazer.", "O navegador é um software."],
         [("O teclado é software.", "O teclado é hardware."), ("Podemos pegar o software com as mãos.", "Software são programas; não se tocam."),
          ("A impressora é um programa.", "A impressora é hardware."), ("Um aplicativo é uma peça do celular.", "Um aplicativo é software.")])

USO = [("escola", "lugar onde usamos o computador para pesquisar e fazer trabalhos"), ("hospital", "lugar onde máquinas ajudam os médicos a examinar"),
       ("supermercado", "lugar onde o leitor de código de barras mostra o preço"), ("banco", "lugar onde o caixa eletrônico entrega dinheiro"),
       ("biblioteca", "lugar onde o computador mostra quais livros estão disponíveis"), ("ônibus", "lugar onde o cartão passa na catraca"),
       ("casa", "lugar onde usamos o celular para conversar com a família"), ("fazenda", "lugar onde drones ajudam a cuidar da plantação")]
USO_TF = (["No supermercado, o código de barras mostra o preço.", "A tecnologia ajuda os médicos.", "Podemos usar o computador para pesquisar na escola.",
           "O cartão do ônibus é lido por uma máquina.", "Devemos desligar e guardar os aparelhos com cuidado."],
          [("A tecnologia só existe nas cidades grandes.", "Ela está no campo, na escola e em casa."), ("O código de barras serve para enfeitar o produto.", "Ele guarda a informação do produto."),
           ("Podemos puxar o carregador pelo fio.", "Deve-se puxar pela tomada, segurando o plugue."), ("O celular pode ficar perto da água sem perigo.", "A água estraga o aparelho.")])

LOG = [("verdadeiro", "o valor de uma frase que está certa"), ("falso", "o valor de uma frase que está errada"), ("não", "a palavra que troca verdadeiro por falso e falso por verdadeiro"),
       ("frase lógica", "uma frase que pode ser verdadeira ou falsa"), ("negação", "dizer o contrário de uma frase usando “não”"),
       ("condição", "uma pergunta cuja resposta é sim ou não"), ("par", "um número que dá para dividir em 2 grupos iguais"),
       ("ímpar", "um número que não dá para dividir em 2 grupos iguais"), ("maior que", "a comparação que diz qual número vale mais"), ("igual a", "a comparação que diz que dois valores são o mesmo")]
LOG_TF = (["“O Sol é uma estrela” é verdadeiro.", "“O peixe não vive na água” é falso.", "A negação de verdadeiro é falso.", "“10 é maior que 3” é verdadeiro.",
           "Uma pergunta como “que horas são?” não é uma frase lógica."],
          [("A negação de falso é falso.", "A negação de falso é verdadeiro."), ("“7 é par” é verdadeiro.", "7 é ímpar."),
           ("Uma frase lógica pode ser verdadeira e falsa ao mesmo tempo.", "Ela é só uma das duas."), ("“O gato não é um animal” é verdadeiro.", "O gato é um animal.")])

DEC = [("decomposição", "dividir um problema grande em partes menores"), ("parte", "um pedaço menor de um problema"), ("juntar", "unir as soluções das partes para resolver o todo"),
       ("problema", "uma situação que precisamos resolver"), ("planejar", "pensar nas partes antes de começar"), ("tarefa", "uma parte do trabalho para alguém fazer"),
       ("lista de tarefas", "as partes do problema escritas em ordem"), ("divisão do trabalho", "cada pessoa do grupo faz uma parte")]
DEC_G = {"as partes de organizar uma festa": ["fazer os convites", "comprar os doces", "enfeitar a sala", "escolher as músicas", "preparar os jogos"],
         "as partes de fazer um trabalho de pesquisa": ["escolher o tema", "pesquisar em livros", "anotar as informações", "fazer os desenhos", "apresentar para a turma"],
         "as partes de montar uma horta": ["escolher o lugar", "preparar a terra", "plantar as mudas", "regar todos os dias", "colher as verduras"]}
DEC_TF = (["Dividir um problema em partes o deixa mais fácil.", "Cada pessoa do grupo pode fazer uma parte.", "Depois de resolver as partes, juntamos as soluções.",
           "Organizar uma festa pode ser dividido em convites, comida e música.", "Planejar as partes ajuda a não esquecer nada."],
          [("Decompor é resolver tudo de uma vez.", "Decompor é dividir em partes."), ("Depois de resolver as partes, não é preciso juntar.", "Juntamos para resolver o problema todo."),
           ("Só problemas pequenos podem ser divididos.", "Problemas grandes ficam mais fáceis divididos."), ("Dividir o trabalho atrasa o grupo.", "Cada um faz uma parte e o grupo avança.")])

DADO = [("dado", "um valor anotado, como um número, uma palavra ou uma data"), ("informação", "o significado que tiramos dos dados"),
        ("tabela", "dados organizados em linhas e colunas"), ("gráfico", "um desenho que mostra dados, como barras"), ("lista", "dados escritos um embaixo do outro"),
        ("formato", "o jeito como o dado está guardado: texto, número, imagem ou som"), ("data", "um dado com dia, mês e ano"), ("foto", "um dado do tipo imagem"),
        ("áudio", "um dado do tipo som"), ("planilha", "um programa com tabelas para organizar dados")]
DADO_G = {"os dados de texto": ["nome de um aluno", "nome de uma cidade", "título de um livro", "cor favorita", "nome de uma rua"],
          "os dados numéricos": ["idade", "altura em centímetros", "número de alunos", "temperatura", "preço"],
          "os dados de imagem ou som": ["foto da turma", "desenho digital", "música", "gravação de voz", "vídeo da festa"]}
DADO_TF = (["“25 °C” é um dado e “hoje está calor” é uma informação.", "Uma tabela organiza dados em linhas e colunas.", "Uma foto é um dado do tipo imagem.",
            "Um gráfico de barras ajuda a comparar quantidades.", "O nome de uma cidade é um dado de texto."],
           [("Uma música não é um dado.", "É um dado do tipo som."), ("Dados e informação são sempre a mesma coisa.", "A informação é o significado tirado dos dados."),
            ("Uma tabela não tem colunas.", "Uma tabela tem linhas e colunas."), ("A idade é um dado de imagem.", "A idade é um número.")])

ES = [("dispositivo de entrada", "uma peça que manda informação para o computador"), ("dispositivo de saída", "uma peça que mostra informação do computador para nós"),
      ("teclado", "entrada: digitamos letras e números"), ("microfone", "entrada: capta a nossa voz"), ("câmera", "entrada: capta imagens"), ("monitor", "saída: mostra imagens"),
      ("impressora", "saída: coloca o texto no papel"), ("caixa de som", "saída: toca os sons"), ("mouse", "entrada: move a seta e clica"), ("tela sensível ao toque", "entrada e saída ao mesmo tempo")]
ES_G = {"os dispositivos de entrada": ["teclado", "mouse", "microfone", "câmera", "leitor de código de barras", "scanner"],
        "os dispositivos de saída": ["monitor", "impressora", "caixa de som", "fone de ouvido", "projetor", "lâmpada de aviso"]}
ES_TF = (["O teclado é um dispositivo de entrada.", "A impressora é um dispositivo de saída.", "O microfone leva a voz para o computador.", "A tela de toque é entrada e saída.",
          "O fone de ouvido é saída."],
         [("O monitor é um dispositivo de entrada.", "O monitor mostra imagens: é saída."), ("A caixa de som capta a nossa voz.", "Ela toca sons; quem capta é o microfone."),
          ("O mouse é um dispositivo de saída.", "O mouse envia movimentos: é entrada."), ("O scanner é um dispositivo de saída.", "O scanner envia imagens ao computador: é entrada.")])

BUS = [("navegador", "o programa que abre páginas da internet"), ("buscador", "o site que procura páginas pelas palavras digitadas"),
       ("palavra-chave", "a palavra importante que digitamos para buscar"), ("endereço do site", "o caminho de uma página, como www.ibge.gov.br"),
       ("link", "um texto ou botão que leva a outra página"), ("favoritos", "a lista de páginas guardadas no navegador"), ("aba", "uma página aberta no navegador ao lado de outras"),
       ("pesquisa", "procurar informações sobre um assunto"), ("fonte", "o lugar de onde veio a informação"), ("barra de endereço", "o espaço do navegador onde se escreve o endereço")]
BUS_TF = (["O navegador abre páginas da internet.", "Palavras-chave curtas ajudam a buscar.", "Um link leva a outra página.", "É bom ver a informação em mais de um site.",
           "Podemos guardar páginas nos favoritos."],
          [("Tudo o que está na internet é verdade.", "É preciso conferir em outras fontes."), ("O navegador e o buscador são a mesma coisa.", "O navegador abre páginas; o buscador procura."),
           ("Para buscar, é melhor escrever uma frase bem comprida.", "Palavras-chave curtas funcionam melhor."), ("Um link apaga a página.", "Um link leva a outra página.")])

PES = [("dado pessoal", "uma informação que identifica uma pessoa"), ("endereço", "a rua e o número da casa onde alguém mora"), ("foto", "uma imagem que mostra o rosto e o lugar onde estamos"),
       ("privacidade", "o direito de guardar as próprias informações"), ("perfil", "a página de uma pessoa num jogo ou numa rede"), ("apelido", "um nome inventado para usar na internet"),
       ("permissão", "a autorização antes de publicar algo sobre alguém"), ("print", "uma cópia da tela que pode espalhar uma imagem")]
PES_G = {"as informações que não devem ser publicadas": ["endereço de casa", "telefone", "senha", "nome da escola com a foto do uniforme", "horário em que a casa fica vazia"],
         "as informações que podem ser compartilhadas com cuidado": ["cor favorita", "nome do desenho preferido", "desenho que você fez", "time do coração", "comida preferida"]}
PES_TF = (["Antes de postar a foto de um colega, pedimos permissão.", "Usar um apelido no jogo protege o nome verdadeiro.", "O que se publica na internet pode ficar lá para sempre.",
           "Endereço e telefone são dados pessoais.", "Se alguém pede nossos dados, contamos a um adulto."],
          [("Posso publicar a foto de um amigo sem perguntar.", "É preciso pedir permissão."), ("Apagar uma foto garante que ninguém a guardou.", "Alguém pode ter feito um print."),
           ("Senha pode ser compartilhada em grupo de amigos.", "Senha é só sua e dos responsáveis."), ("Postar o endereço de casa é seguro.", "Isso pode colocar a família em perigo.")])

MAT = [("matriz", "uma organização em linhas e colunas"), ("linha", "a fileira deitada de uma tabela"), ("coluna", "a fileira em pé de uma tabela"),
       ("coordenada", "o par letra e número que localiza uma casa, como B3"), ("casa", "um quadradinho da tabela"), ("tabuleiro", "um jogo com casas em linhas e colunas, como o xadrez"),
       ("planilha", "uma tabela do computador em que cada célula tem coordenada, como C2"), ("célula", "uma casa de uma planilha"), ("pixel", "um ponto de uma imagem organizada em linhas e colunas"),
       ("calendário", "uma matriz com os dias da semana nas colunas")]
MAT_TF = (["Um tabuleiro de xadrez é uma matriz.", "Na coordenada B3, B indica a coluna.", "Uma planilha tem linhas e colunas.", "Cada pixel de uma imagem tem uma posição.",
           "O calendário organiza os dias em linhas e colunas."],
          [("Na coordenada B3, 3 indica a coluna.", "3 indica a linha."), ("Uma matriz só tem linhas.", "Ela tem linhas e colunas."),
           ("Duas casas podem ter a mesma coordenada.", "Cada casa tem a sua coordenada."), ("Coluna é a fileira deitada.", "Coluna é a fileira em pé.")])

REG = [("registro", "um conjunto de informações sobre uma mesma coisa"), ("campo", "o nome de uma informação do registro, como “idade”"),
       ("valor", "o que está escrito num campo, como “9 anos”"), ("ficha", "um registro em papel, como a ficha da biblioteca"),
       ("cadastro", "um registro guardado num sistema"), ("formulário", "uma página com campos para preencher"), ("contato", "um registro do celular com nome e telefone"),
       ("ficha técnica", "o registro de um filme com título, ano e diretor")]
REG_G = {"os campos de um contato do celular": ["nome", "telefone", "e-mail", "aniversário", "apelido"],
         "os campos da ficha de um livro": ["título", "autor", "editora", "número de páginas", "ano de publicação"],
         "os campos da ficha de um animal do zoológico": ["espécie", "peso", "alimentação", "idade do animal", "recinto"]}
REG_TF = (["Um registro reúne informações sobre uma mesma coisa.", "“Idade” é o nome de um campo.", "A agenda do celular guarda registros de contatos.",
           "Cada campo tem um nome e um valor.", "Um formulário tem campos para preencher."],
          [("“Idade” é um valor.", "É o nome do campo; o valor é, por exemplo, 9 anos."), ("Um registro só pode ter um campo.", "Ele pode ter muitos campos."),
           ("Todos os registros têm os mesmos valores.", "Os campos se repetem, os valores mudam."), ("Um contato do celular não é um registro.", "É um registro com nome e telefone.")])

COD = [("bit", "o menor dado do computador: 0 ou 1"), ("binário", "o sistema de numeração que usa só 0 e 1"), ("código", "uma regra para transformar informação em símbolos"),
       ("codificar", "transformar uma informação em código"), ("decodificar", "transformar o código de volta em informação"),
       ("ASCII", "um código em que cada letra vira um número, como A = 65"), ("pixel", "um ponto de cor de uma imagem"), ("RGB", "o código de cores com vermelho, verde e azul"),
       ("byte", "um grupo de 8 bits"), ("cartões binários", "cartões de 1, 2, 4, 8 e 16 pontos usados para formar números")]
COD_TF = (["O computador guarda tudo como 0 e 1.", "Um byte tem 8 bits.", "No ASCII, cada letra tem um número.", "Os cartões binários valem 1, 2, 4, 8 e 16.",
           "Cada pixel tem um código de cor."],
          [("O binário usa os algarismos de 0 a 9.", "Usa só 0 e 1."), ("Um bit pode valer 2.", "Um bit vale 0 ou 1."),
           ("Decodificar é esconder a mensagem.", "Decodificar é voltar do código para a informação."), ("No RGB, R significa roxo.", "R é vermelho (red).")])

CRI = [("editor de texto", "um programa para escrever e formatar textos"), ("apresentação", "um arquivo com slides para mostrar à turma"),
       ("slide", "uma página de uma apresentação"), ("editor de vídeo", "um programa para cortar e juntar vídeos"), ("editor de imagem", "um programa para desenhar e editar fotos"),
       ("título", "o nome do trabalho, escrito em destaque"), ("legenda", "um texto curto que explica uma imagem"), ("salvar", "guardar o trabalho num arquivo"),
       ("fonte", "o tipo de letra usado no texto"), ("gravação de áudio", "um arquivo com voz ou música")]
CRI_G = {"as ferramentas do editor de texto": ["negrito", "itálico", "tamanho da letra", "cor da letra", "alinhar ao centro"],
         "as ferramentas do editor de vídeo": ["cortar uma cena", "juntar cenas", "colocar música", "colocar legenda", "mudar a velocidade"],
         "as ferramentas do editor de imagem": ["lápis", "balde de tinta", "borracha", "recortar", "girar a imagem"]}
CRI_TF = (["Podemos fazer uma apresentação com slides.", "É bom salvar o trabalho várias vezes.", "Uma legenda explica uma imagem.", "Num slide, frases curtas são mais fáceis de ler.",
           "No editor de vídeo podemos cortar cenas."],
          [("Num slide, quanto mais texto, melhor.", "Frases curtas e imagens funcionam melhor."), ("Não é preciso salvar o trabalho.", "Sem salvar, o trabalho pode ser perdido."),
           ("O balde de tinta é ferramenta do editor de vídeo.", "É do editor de imagem."), ("O editor de texto serve para cortar vídeos.", "Serve para escrever textos.")])

ETI = [("fonte confiável", "um site ou livro conhecido, com autor e data"), ("notícia falsa", "uma informação mentirosa espalhada como se fosse verdade"),
       ("checar", "conferir se uma informação é verdadeira em outros lugares"), ("autor", "quem escreveu o texto"), ("data de publicação", "o dia em que o texto foi publicado"),
       ("dado pessoal", "uma informação que identifica alguém"), ("autorização", "a permissão para usar os dados ou a imagem de alguém"),
       ("ética", "agir com respeito e honestidade"), ("boato", "uma história sem prova que passa de pessoa para pessoa"), ("manchete exagerada", "um título que tenta assustar para chamar a atenção")]
ETI_TF = (["Antes de compartilhar uma notícia, é bom checar.", "Um site com autor e data costuma ser mais confiável.", "Usar dados de colegas exige autorização.",
           "Manchetes muito exageradas podem ser falsas.", "Copiar o trabalho do colega e dizer que é seu não é ético."],
          [("Se muita gente compartilhou, a notícia é verdadeira.", "É preciso checar em fontes confiáveis."), ("Posso publicar a lista de telefones da turma.", "Dados pessoais precisam de autorização."),
           ("Uma notícia sem data é sempre nova.", "Sem data não sabemos quando foi escrita."), ("Fonte confiável é qualquer vídeo da internet.", "Ela tem autor, data e é conhecida.")])

LIS = [("lista", "uma coleção de itens numa ordem"), ("item", "cada elemento de uma lista"), ("posição", "o lugar de um item na lista: 1º, 2º, 3º"),
       ("tamanho", "quantos itens a lista tem"), ("acrescentar", "colocar um item novo na lista"), ("remover", "tirar um item da lista"),
       ("fila", "uma lista em que quem chega primeiro sai primeiro"), ("lista de chamada", "a lista com os nomes dos alunos"), ("playlist", "uma lista de músicas"),
       ("ordenar", "colocar os itens em ordem, como a alfabética")]
GRA = [("grafo", "um desenho com pontos ligados por linhas"), ("vértice", "um ponto do grafo, como um lugar do mapa"), ("aresta", "uma linha que liga dois vértices"),
       ("caminho", "uma sequência de arestas que leva de um vértice a outro"), ("vizinho", "um vértice ligado diretamente a outro"), ("rede de amigos", "um grafo em que as pessoas são vértices"),
       ("mapa do metrô", "um grafo em que as estações são vértices"), ("grau", "o número de arestas que saem de um vértice")]
GRA_TF = (["Num grafo, os pontos se chamam vértices.", "Uma aresta liga dois vértices.", "O mapa do metrô pode ser desenhado como um grafo.", "O grau de um vértice é o número de arestas que saem dele.",
           "Uma rede de amigos pode ser um grafo."],
          [("Uma aresta liga três vértices.", "Uma aresta liga dois vértices."), ("Num grafo, os vértices são as linhas.", "Os vértices são os pontos."),
           ("Dois lugares só são vizinhos se estiverem longe.", "São vizinhos se houver aresta entre eles."), ("Um grafo não pode representar um mapa.", "Mapas de caminhos são grafos.")])
LIS_TF = (["Numa lista, cada item tem uma posição.", "Acrescentar um item aumenta o tamanho da lista.", "Uma playlist é uma lista de músicas.", "Uma lista pode crescer e diminuir.",
           "A lista de chamada pode ficar em ordem alfabética."],
          [("Uma lista sempre tem o mesmo tamanho.", "O tamanho muda quando acrescentamos ou removemos itens."), ("Remover um item aumenta a lista.", "Remover diminui a lista."),
           ("Numa fila, quem chega por último sai primeiro.", "Na fila, quem chega primeiro sai primeiro."), ("A posição de um item nunca muda.", "Pode mudar quando colocamos ou tiramos itens antes dele.")])

LOG5 = [("E", "verdadeiro só quando as duas frases são verdadeiras"), ("OU", "verdadeiro quando pelo menos uma frase é verdadeira"), ("NÃO", "troca verdadeiro por falso e falso por verdadeiro"),
        ("valor lógico", "verdadeiro ou falso"), ("condição composta", "duas condições ligadas pelo E ou pelo OU"), ("tabela-verdade", "a tabela com todos os resultados possíveis"),
        ("frase lógica", "uma frase que pode ser verdadeira ou falsa"), ("negação", "o resultado de usar NÃO numa frase")]
LOG5_TF = (["Verdadeiro E falso dá falso.", "Verdadeiro OU falso dá verdadeiro.", "NÃO verdadeiro dá falso.", "Falso OU falso dá falso.", "Verdadeiro E verdadeiro dá verdadeiro."],
           [("Verdadeiro E falso dá verdadeiro.", "Com E, basta um falso para dar falso."), ("Falso OU falso dá verdadeiro.", "Com OU, é preciso ao menos um verdadeiro."),
            ("NÃO falso dá falso.", "NÃO falso dá verdadeiro."), ("O OU só é verdadeiro quando as duas frases são verdadeiras.", "Basta uma ser verdadeira.")])

SEL = [("seleção", "escolher um caminho de acordo com uma condição"), ("se … então", "a estrutura que faz algo só quando a condição é verdadeira"),
       ("senão", "o caminho seguido quando a condição é falsa"), ("condição", "uma pergunta com resposta verdadeiro ou falso"), ("sequência", "passos feitos um depois do outro"),
       ("repetição", "passos feitos várias vezes"), ("fluxograma", "um desenho do algoritmo com caixas e setas"), ("losango", "a forma do fluxograma onde fica a pergunta")]
SEL_TF = (["No “se … senão”, só um dos caminhos é seguido.", "Uma condição tem resposta verdadeiro ou falso.", "No fluxograma, a pergunta fica num losango.",
           "Um algoritmo pode juntar sequência, repetição e seleção.", "Se a condição for falsa, segue-se o caminho do senão."],
          [("No “se … senão”, os dois caminhos são seguidos.", "Só um é seguido."), ("A condição pode ter resposta “talvez”.", "Só verdadeiro ou falso."),
           ("No fluxograma, a pergunta fica num círculo.", "Fica num losango."), ("Quando a condição é verdadeira, segue-se o senão.", "Segue-se o então.")])

COMP = [("processador", "a peça que faz as contas e segue as instruções"), ("memória", "a peça que guarda os dados enquanto o computador trabalha"),
        ("armazenamento", "o lugar onde os arquivos ficam guardados mesmo com o computador desligado"), ("placa-mãe", "a placa que liga todas as peças"),
        ("fonte de energia", "a peça que leva eletricidade às outras"), ("teclado", "um dispositivo de entrada"), ("monitor", "um dispositivo de saída"),
        ("pen drive", "um pequeno aparelho de armazenamento que se leva no bolso"), ("bateria", "a fonte de energia do celular e do notebook"), ("ventoinha", "a peça que esfria o computador")]
COMP_G = {"os dispositivos de entrada": ["teclado", "mouse", "microfone", "câmera", "scanner"], "os dispositivos de saída": ["monitor", "impressora", "caixa de som", "fone de ouvido", "projetor"],
          "as peças de processamento e armazenamento": ["processador", "memória", "disco rígido", "pen drive", "cartão de memória"]}
COMP_TF = (["O processador segue as instruções dos programas.", "O pen drive guarda arquivos.", "O monitor é um dispositivo de saída.", "A memória guarda dados enquanto o computador trabalha.",
            "A placa-mãe liga as peças do computador."],
           [("O processador mostra as imagens.", "Quem mostra é o monitor."), ("O teclado é um dispositivo de saída.", "É de entrada."),
            ("Arquivos salvos somem quando desligamos o computador.", "Eles ficam no armazenamento."), ("A impressora guarda os arquivos.", "Ela imprime; quem guarda é o armazenamento.")])

ARM = [("armazenamento local", "os arquivos guardados no próprio aparelho"), ("nuvem", "os arquivos guardados em computadores na internet"),
       ("sistema operacional", "o programa principal que faz o computador funcionar, como Windows, Android ou Linux"), ("cópia de segurança", "uma cópia dos arquivos em outro lugar, para não perder"),
       ("pasta", "um lugar para organizar arquivos"), ("arquivo", "um conjunto de dados guardado com um nome"), ("instalar", "colocar um programa no aparelho"),
       ("atualização", "uma nova versão de um programa que corrige problemas"), ("ícone", "o pequeno desenho que representa um programa ou um arquivo"), ("área de trabalho", "a tela principal do computador")]
ARM_G = {"os sistemas operacionais": ["Windows", "Android", "Linux", "iOS", "macOS"], "os lugares de armazenamento": ["pen drive", "disco rígido", "cartão de memória", "nuvem", "SSD"],
         "os aplicativos": ["editor de texto", "navegador", "jogo", "calculadora", "editor de fotos"]}
ARM_TF = (["Sem sistema operacional, os programas não funcionam.", "Arquivos na nuvem podem ser abertos de outros aparelhos com internet.", "Uma cópia de segurança evita perder arquivos.",
           "O Android é um sistema operacional de celulares.", "O pen drive é um armazenamento local."],
          [("A nuvem é uma peça dentro do computador.", "A nuvem são computadores na internet."), ("O navegador é um sistema operacional.", "O navegador é um aplicativo."),
           ("Para usar a nuvem não precisa de internet.", "Precisa de internet."), ("O sistema operacional é uma peça do computador.", "É um programa.")])

DIR = [("direito autoral", "o direito do autor sobre o que criou"), ("autor", "a pessoa que criou um texto, uma música ou uma imagem"), ("plágio", "copiar o trabalho de outra pessoa e dizer que é seu"),
       ("citar a fonte", "dizer de onde veio a informação ou a imagem"), ("domínio público", "obras que todos podem usar livremente"), ("licença", "a regra que diz como uma obra pode ser usada"),
       ("checar a informação", "conferir em outras fontes se é verdade"), ("fonte confiável", "um site ou livro conhecido, com autor e data")]
DIR_TF = (["Ao usar uma imagem da internet, citamos a fonte.", "Copiar e dizer que é seu é plágio.", "Músicas e desenhos têm autor.", "Obras em domínio público podem ser usadas livremente.",
           "É bom conferir uma informação em mais de um lugar."],
          [("Tudo o que está na internet pode ser usado sem citar.", "As obras têm autor e direitos."), ("Trocar algumas palavras torna o texto seu.", "Continua sendo plágio."),
           ("Uma notícia muito compartilhada é sempre verdadeira.", "É preciso checar."), ("Só livros têm direito autoral.", "Músicas, fotos e vídeos também têm.")])

TRA = [("automação", "quando máquinas fazem tarefas que antes eram feitas por pessoas"), ("trabalho remoto", "trabalhar de casa usando computador e internet"),
       ("profissão nova", "um trabalho que surgiu com a tecnologia, como criador de aplicativos"), ("robô industrial", "uma máquina que monta produtos nas fábricas"),
       ("inteligência artificial", "programas que aprendem com exemplos e ajudam a tomar decisões"), ("compras pela internet", "comprar produtos sem sair de casa"),
       ("telemedicina", "consulta com médico pela internet"), ("lixo eletrônico", "aparelhos velhos que precisam de descarte correto")]
TRA_G = {"os problemas que um robô ou um drone resolve bem": ["levar peças pesadas na fábrica", "fotografar uma plantação de cima", "limpar o chão da casa", "pintar carros na fábrica", "entrar em lugares perigosos"],
         "os problemas que um aplicativo resolve bem": ["avisar a hora do remédio", "mostrar o caminho até a escola", "fazer contas", "traduzir uma palavra", "marcar uma consulta"],
         "os problemas que uma planilha resolve bem": ["somar os gastos do mês", "anotar as notas da turma", "fazer um gráfico de chuvas", "contar os livros da biblioteca", "organizar uma lista de compras"]}
TRA_TF = (["A tecnologia criou profissões novas.", "Algumas tarefas perigosas podem ser feitas por robôs.", "A telemedicina permite consultas pela internet.",
           "Aparelhos velhos devem ir para o descarte correto.", "Para cada problema há uma tecnologia mais adequada."],
          [("A tecnologia não muda o trabalho das pessoas.", "Ela muda e cria trabalhos."), ("Lixo eletrônico pode ir para o lixo comum.", "Precisa de descarte correto."),
           ("Um único aplicativo resolve todos os problemas.", "Cada problema pede uma ferramenta."), ("Inteligência artificial é uma pessoa dentro do computador.", "É um programa que aprende com exemplos.")])


def UNITS(grade):
    n = int(grade[0])
    if n == 1:
        return [
            I("PC", "organizar-objetos-e-padroes", ["EF01CO01"], "Organizar objetos e encontrar padrões", "Organizar objetos",
              "Organizar objetos físicos ou digitais considerando suas características, identificando padrões e diferenças.",
              "classificar objetos, padrões, semelhanças e diferenças",
              "Separe pelo que é igual", "Classificar é juntar objetos que têm algo em comum, como a cor, a forma ou o tipo.",
              ["Para <b>classificar</b>, escolha uma característica: cor, forma, tamanho ou tipo.", "Um <b>padrão</b> é o que se repete ou o que vários objetos têm em comum.",
               "No computador também organizamos: fotos parecidas ficam na mesma pasta."],
              [("Banana, gato, uva e manga. Qual não é fruta?", ["Banana, uva e manga são frutas.", "Gato é um animal."], "gato")],
              [("Misturar duas características ao mesmo tempo.", "Escolha uma: só a cor ou só a forma."), ("Achar que só existe um jeito de separar.", "Há vários jeitos, cada um com uma regra.")],
              [("O que é um padrão?", "É algo que se repete ou que vários objetos têm em comum."), ("Por que organizar?", "Para achar as coisas mais rápido.")],
              lambda K: std(K, ORG, ORG_G, ORG_TF, "classificar objetos", "padrões", T2=INFO)),
            I("PC", "sequencias-do-dia-a-dia", ["EF01CO02", "EF01CO03"], "Sequências do dia a dia", "Sequências",
              "Identificar e seguir sequências de passos usadas no dia a dia e reorganizar e criar sequências, relacionando-as à ideia de algoritmo.",
              "passos em ordem, algoritmos do dia a dia e setas",
              "Cada passo tem a sua vez", "Um algoritmo é uma sequência de passos em ordem. Trocar a ordem pode dar errado.",
              ["Um <b>algoritmo</b> é uma sequência de passos para resolver um problema, como escovar os dentes.", "A <b>ordem</b> importa: primeiro a meia, depois o tênis.",
               "Também usamos setas: → anda para a direita, ↑ anda para cima."],
              [("Para lavar as mãos: molhar, passar sabonete, esfregar, enxaguar. Qual é o primeiro passo?", ["Sem água o sabonete não espuma."], "molhar as mãos")],
              [("Pular um passo.", "Sem um passo, o resultado fica incompleto."), ("Trocar a ordem dos passos.", "Leia o algoritmo do começo ao fim.")],
              [("Só o computador usa algoritmos?", "Não. Uma receita também é um algoritmo."), ("Um algoritmo pode ser desenhado?", "Sim, com setas ou desenhos.")],
              lambda K: [("Qual é o passo?", [(K.F(f_seq), 20)]), ("Setas na malha", [(K.F(f_seta), 20)]), ("Conceitos", [(K.P(SEQ, VQ, VB), 20)]),
                         ("Verdadeiro ou falso?", [(K.TF(*SEQ_TF, topic="algoritmos"), 10), (K.TF(*SEQ_TF, topic="a ordem dos passos"), 10)]),
                         ("Exercícios variados", [(K.F(f_seq), 7), (K.F(f_seta), 7), (K.P(SEQ, VQ, VB), 6)])]),
            I("MD", "informacao-e-codigos", ["EF01CO04", "EF01CO05"], "Informação e códigos", "Informação e códigos",
              "Reconhecer que informação pode ser armazenada e transmitida como mensagem por diferentes meios e representada em diferentes códigos.",
              "mensagens, códigos secretos com números, cores e símbolos",
              "A mesma mensagem, vários códigos", "Podemos escrever uma informação com letras, números, cores ou desenhos.",
              ["<b>Informação</b> pode ser guardada (num caderno, no computador) e enviada (carta, mensagem).", "Um <b>código</b> é uma regra: no semáforo, vermelho quer dizer pare.",
               "No código secreto A = 1, B = 2, C = 3, a palavra SOL vira 19-15-12."],
              [("Com A = 1, B = 2, C = 3 …, que palavra é 12-21-1?", ["12 → L, 21 → U, 1 → A."], "LUA")],
              [("Contar o alfabeto a partir de 0.", "Aqui A = 1."), ("Esquecer a regra do código.", "Sem a regra, não se decifra a mensagem.")],
              [("O que é o Braille?", "Um código de pontos lido com os dedos."), ("Um desenho é informação?", "Sim, também passa uma ideia.")],
              lambda K: [("Código secreto", [(K.F(f_codigo), 20)]), ("Conceitos", [(K.P(INFO, VQ, VB), 20)]), ("Classifique", [(K.G(INFO_G), 20)]),
                         ("Verdadeiro ou falso?", [(K.TF(*INFO_TF, topic="informação"), 10), (K.TF(*INFO_TF, topic="códigos"), 10)]),
                         ("Exercícios variados", [(K.F(f_codigo), 10), (K.P(INFO, VQ, VB), 10)])]),
            I("CD", "tecnologias-ao-nosso-redor", ["EF01CO06"], "Tecnologias ao nosso redor", "Tecnologias",
              "Reconhecer e explorar artefatos computacionais voltados a atender necessidades pessoais ou coletivas.",
              "computador, celular, tablet, impressora e outras tecnologias do dia a dia",
              "Tecnologia ajuda no dia a dia", "Computador, celular e tablet são máquinas que ajudam as pessoas.",
              ["Usamos <b>tecnologias</b> em casa, na escola e na rua: celular, computador, semáforo, GPS.", "Cada aparelho serve para algo: a impressora coloca no papel, a câmera tira fotos.",
               "Um <b>aplicativo</b> é um programa do celular ou do tablet."],
              [("Que aparelho coloca no papel o desenho feito no computador?", ["A tela mostra; o papel precisa de outro aparelho."], "a impressora")],
              [("Achar que o computador funciona sem energia.", "Ele precisa de energia ou bateria."), ("Confundir aparelho com aplicativo.", "O aplicativo é o programa dentro do aparelho.")],
              [("O semáforo é tecnologia?", "Sim, ele troca as cores sozinho, numa ordem programada."), ("O que é a internet?", "Uma rede que liga computadores do mundo inteiro.")],
              lambda K: std(K, ART, ART_G, ART_TF, "tecnologias", "aparelhos digitais")),
            I("CD", "seguranca-e-cuidados-com-a-tecnologia", ["EF01CO07"], "Segurança e cuidados com a tecnologia", "Segurança",
              "Conhecer as possibilidades de uso seguro das tecnologias computacionais para proteção dos dados pessoais e para garantir a própria segurança.",
              "senha, dados pessoais, postura, pausas e pedir ajuda a um adulto",
              "Senha é segredo", "Não conte senha, endereço nem telefone a estranhos. Faça pausas e peça ajuda a um adulto.",
              ["A <b>senha</b> é um segredo seu e dos seus responsáveis.", "<b>Dados pessoais</b> como endereço e telefone não se contam a estranhos.",
               "Sente com as costas retas e faça <b>pausas</b> para descansar os olhos."],
              [("Um jogo pede o seu endereço. O que fazer?", ["Endereço é dado pessoal.", "Conte a um adulto."], "não escrever e chamar um adulto")],
              [("Contar a senha a um amigo.", "A senha é só sua e dos responsáveis."), ("Ficar muito tempo na tela.", "Faça pausas.")],
              [("Quem pode saber a minha senha?", "Só você e os seus responsáveis."), ("O que fazer se algo me assustar na internet?", "Fechar e contar a um adulto.")],
              lambda K: std(K, SEG1, SEG_G, SEG_TF, "segurança", "cuidados com a tela")),
        ]
    if n == 2:
        return [
            I("PC", "modelos-e-atributos", ["EF02CO01"], "Modelos e atributos", "Modelos",
              "Criar e comparar modelos de objetos identificando padrões e atributos essenciais.",
              "modelos, atributos e valores, comparar objetos",
              "Atributo e valor", "Cor é um atributo; azul é um valor. Um modelo mostra só o que importa.",
              ["Um <b>modelo</b> representa um objeto real de forma simples: globo, maquete, mapa.", "Um <b>atributo</b> é uma característica (cor, tamanho) e o <b>valor</b> é o que ela vale (azul, grande).",
               "Para comparar dois objetos, olhe atributo por atributo."],
              [("Na frase “a bola é vermelha”, qual é o atributo?", ["“Vermelha” é o valor.", "O atributo é a cor."], "a cor")],
              [("Trocar atributo por valor.", "Atributo é o nome (cor); valor é o que ele vale (azul)."), ("Achar que um modelo precisa de todos os detalhes.", "Ele mostra só o essencial.")],
              [("Um mapa é um modelo?", "Sim, é um modelo de um lugar visto de cima."), ("Dois objetos podem ter o mesmo atributo com valores diferentes?", "Sim: duas bolas com cores diferentes.")],
              lambda K: std(K, MOD, MOD_G, MOD_TF, "modelos", "atributos e valores", T2=ORG)),
            I("PC", "algoritmos-com-repeticao", ["EF02CO02"], "Algoritmos com repetição", "Repetição",
              "Criar e simular algoritmos representados em linguagem oral, escrita ou pictográfica, com sequências e repetições simples.",
              "repita N vezes, contar ações e simular algoritmos",
              "Repita e conte", "“Repita 3 vezes: pule 2 vezes” dá 3 × 2 = 6 pulos.",
              ["A <b>repetição</b> manda fazer os mesmos passos várias vezes.", "Para contar, multiplique: número de vezes × ações em cada vez.",
               "Podemos escrever um algoritmo com palavras ou com desenhos (pictogramas)."],
              [("Repita 4 vezes: bata palmas 2 vezes. Quantas palmas?", ["4 voltas com 2 palmas.", "4 × 2 = 8."], "8")],
              [("Somar em vez de multiplicar.", "Cada volta tem as mesmas ações; multiplique."), ("Contar uma volta a menos.", "Conte todas as voltas.")],
              [("Por que usar repetição?", "O algoritmo fica mais curto."), ("Uma dança pode ser um algoritmo?", "Sim, com passos que se repetem.")],
              lambda K: [("Contando a repetição", [(K.F(f_rep), 20)]), ("Setas na malha", [(K.F(f_seta), 20)]), ("Conceitos", [(K.P(REP, VQ, VB), 20)]),
                         ("Verdadeiro ou falso?", [(K.TF(*REP_TF, topic="repetições"), 10), (K.TF(*REP_TF, topic="algoritmos"), 10)]),
                         ("Exercícios variados", [(K.F(f_rep), 8), (K.F(f_seq), 6), (K.P(REP, VQ, VB), 6)])]),
            I("MD", "instrucoes-de-maquina", ["EF02CO03"], "Instruções de máquina", "Instruções",
              "Compreender que máquinas diferentes executam conjuntos próprios de instruções e que podem ser usadas para definir algoritmos.",
              "instruções de robôs, micro-ondas, controle remoto e outras máquinas",
              "Cada máquina, suas instruções", "O micro-ondas entende “tempo”; a TV entende “mudar de canal”.",
              ["Uma máquina só faz o que sabe: ela tem um <b>conjunto de instruções</b>.", "O robô de chão entende “ande”, “vire à direita” e “pare”.",
               "Com essas instruções escrevemos <b>algoritmos</b> para a máquina."],
              [("Que instrução um micro-ondas entende?", ["Ele aquece alimentos."], "escolher o tempo")],
              [("Dar a uma máquina uma instrução de outra.", "O micro-ondas não muda de canal."), ("Achar que o robô adivinha o caminho.", "Ele segue as instruções.")],
              [("O que é uma instrução?", "Uma ordem que a máquina sabe executar."), ("O botão do elevador envia instrução?", "Sim, envia o andar.")],
              lambda K: [("Conceitos", [(K.P(MAQ, VQ, VB), 20)]), ("Classifique", [(K.G(MAQ_G), 20)]), ("O robô e as setas", [(K.F(f_seta), 20)]),
                         ("Verdadeiro ou falso?", [(K.TF(*MAQ_TF, topic="instruções de máquina"), 10), (K.TF(*MAQ_TF, topic="robôs e máquinas"), 10)]),
                         ("Exercícios variados", [(K.P(MAQ, VQ, VB), 7), (K.G(MAQ_G), 7), (K.F(f_seta), 6)])]),
            I("MD", "hardware-e-software", ["EF02CO04"], "Hardware e software", "Hardware e software",
              "Diferenciar componentes físicos (hardware) e programas que fornecem as instruções (software) para o hardware.",
              "hardware, software, peças do computador e programas",
              "Hardware se toca, software não", "Teclado e tela são hardware. Jogos e aplicativos são software.",
              ["<b>Hardware</b> são as peças físicas: teclado, mouse, tela, impressora.", "<b>Software</b> são os programas: jogos, navegador, editor de desenho.",
               "O hardware precisa do software para saber o que fazer."],
              [("O jogo do tablet é hardware ou software?", ["Não dá para pegar o jogo com a mão."], "software")],
              [("Chamar o celular inteiro de software.", "O aparelho é hardware; os aplicativos são software."), ("Achar que a impressora é um programa.", "Ela é uma peça.")],
              [("Um tablet tem hardware e software?", "Sim: a tela e as peças são hardware; os aplicativos, software."), ("O que acontece sem software?", "O computador não sabe o que fazer.")],
              lambda K: std(K, HS, HS_G, HS_TF, "hardware", "software", T2=ART)),
            I("CD", "tecnologia-no-cotidiano-e-seguranca", ["EF02CO05", "EF02CO06"], "Tecnologia no cotidiano e segurança", "Tecnologia e segurança",
              "Reconhecer as características e usos das tecnologias computacionais no cotidiano dentro e fora da escola e os cuidados de segurança ao usá-las.",
              "onde usamos tecnologia, cuidados com aparelhos e segurança",
              "Use a tecnologia com cuidado", "A tecnologia está na escola, no mercado e no hospital. Cuide dos aparelhos e de você.",
              ["Usamos tecnologia na <b>escola</b>, no <b>mercado</b> (código de barras) e no <b>hospital</b>.", "Cuide dos aparelhos: nada de água ou comida perto.",
               "Cuide de você: senha em segredo, pausas e ajuda de um adulto."],
              [("No supermercado, o que mostra o preço do produto?", ["Uma máquina lê as barrinhas."], "o leitor de código de barras")],
              [("Puxar o carregador pelo fio.", "Segure o plugue."), ("Usar o celular perto da água.", "A água estraga o aparelho.")],
              [("Onde há tecnologia fora da escola?", "No mercado, no ônibus, no banco e no hospital."), ("Por que fazer pausas?", "Para descansar os olhos e o corpo.")],
              lambda K: [("Onde usamos tecnologia?", [(K.P(USO, "O que acontece no lugar “{k}”?", "Em que lugar: {v}?"), 20)]), ("Seguro ou perigoso?", [(K.G(SEG_G), 20)]),
                         ("Verdadeiro ou falso?", [(K.TF(*USO_TF, topic="tecnologia no dia a dia"), 10), (K.TF(*SEG_TF, topic="segurança"), 10)]),
                         ("Cuidados", [(K.P(SEG1, VQ, VB), 20)]), ("Exercícios variados", [(K.P(ART, VQ, VB), 10), (K.TF(*ART_TF, topic="aparelhos"), 10)])]),
        ]
    if n == 3:
        return [
            I("PC", "verdadeiro-ou-falso", ["EF03CO01"], "Verdadeiro ou falso: lógica com “não”", "Verdadeiro ou falso",
              "Associar os valores verdadeiro e falso a sentenças lógicas do cotidiano, utilizando termos de negação.",
              "frases verdadeiras e falsas, a palavra não, pares e ímpares, maior e menor",
              "“Não” troca o valor", "Se “7 é ímpar” é verdadeiro, então “7 não é ímpar” é falso.",
              ["Uma <b>frase lógica</b> é verdadeira ou falsa: “10 é maior que 3” é verdadeira.", "A palavra <b>não</b> troca o valor: verdadeiro vira falso, falso vira verdadeiro.",
               "Perguntas e ordens não são frases lógicas."],
              [("“8 não é par” é verdadeiro ou falso?", ["8 é par: verdadeiro.", "O “não” troca: falso."], "falso")],
              [("Esquecer o “não”.", "Leia a frase inteira."), ("Achar que uma frase pode ser as duas coisas.", "Ela é só uma: verdadeira ou falsa.")],
              [("“Feche a porta” é frase lógica?", "Não, é uma ordem."), ("Para que serve isso no computador?", "Os programas testam condições verdadeiras ou falsas.")],
              lambda K: [("Qual frase?", [(K.F(f_vf), 20)]), ("Conceitos", [(K.P(LOG, VQ, VB), 20)]),
                         ("Verdadeiro ou falso?", [(K.TF(*LOG_TF, topic="frases lógicas"), 10), (K.TF(*LOG_TF, topic="a negação"), 10)]),
                         ("Mais frases", [(K.F(f_vf), 20)]), ("Exercícios variados", [(K.F(f_vf), 10), (K.P(LOG, VQ, VB), 10)])]),
            I("PC", "repeticoes-com-condicao", ["EF03CO02"], "Repetições com condição", "Repetição com condição",
              "Criar e simular algoritmos com sequências e repetições simples com condição de parada.",
              "repita até, enquanto, contagem e condição de parada",
              "Repita enquanto for verdade", "“Enquanto o número for menor que 10, some 2” para quando chegar a 10 ou mais.",
              ["Às vezes não sabemos quantas vezes repetir: repetimos <b>enquanto</b> a condição for verdadeira.", "Quando a condição fica falsa, a repetição <b>para</b>.",
               "Escreva os números um a um para não errar."],
              [("Comece em 0. Enquanto for menor que 7, some 3. Com que número termina?", ["0, 3, 6, 9.", "9 já não é menor que 7."], "9")],
              [("Parar um passo antes.", "Confira a condição depois de cada soma."), ("Contar o número inicial como uma soma.", "Conte só as vezes que somou.")],
              [("O que é condição de parada?", "A regra que diz quando a repetição termina."), ("Um jogo usa isso?", "Sim: repita a fase enquanto houver vidas.")],
              lambda K: [("Enquanto…", [(K.F(f_enquanto), 20)]), ("Repita e conte", [(K.F(f_rep), 20)]), ("Robô na malha", [(K.F(D.robo), 20)]),
                         ("Conceitos", [(K.P(REP, VQ, VB), 20)]), ("Exercícios variados", [(K.F(f_enquanto), 10), (K.F(f_rep), 10)])]),
            I("PC", "decomposicao", ["EF03CO03"], "Decomposição: dividir para resolver", "Decomposição",
              "Aplicar a estratégia de decomposição para resolver problemas complexos, dividindo-os em partes menores e juntando as soluções.",
              "dividir problemas em partes, planejar e juntar soluções",
              "Divida o problema em partes", "Um problema grande fica fácil quando o dividimos em partes menores.",
              ["<b>Decompor</b> é dividir um problema grande em partes menores.", "Cada parte pode ser feita por uma pessoa ou num momento diferente.",
               "No fim, <b>juntamos</b> as soluções."],
              [("Quais partes tem organizar uma festa?", ["Convites, comida, enfeites e música."], "convites, comida, enfeites e música")],
              [("Tentar fazer tudo de uma vez.", "Faça uma parte por vez."), ("Esquecer de juntar as partes.", "O problema só fica resolvido no fim.")],
              [("Isso serve fora da computação?", "Sim, para estudar, arrumar a casa ou fazer um trabalho."), ("Quantas partes devo fazer?", "Até cada parte ficar fácil.")],
              lambda K: std(K, DEC, DEC_G, DEC_TF, "decomposição", "dividir problemas", T2=SEQ)),
            I("MD", "dados-e-informacao", ["EF03CO04", "EF03CO05"], "Dados e informação", "Dados e informação",
              "Relacionar o conceito de informação com o de dado e compreender que dados são organizados em formatos diferentes, conforme o que guardam.",
              "dado e informação, texto, número, imagem e som, tabelas e gráficos",
              "Dado vira informação", "“25 °C” é um dado; “hoje está quente” é a informação.",
              ["Um <b>dado</b> é um valor anotado: número, palavra, data, foto.", "A <b>informação</b> é o que entendemos a partir dos dados.",
               "Os dados têm <b>formatos</b>: texto, número, imagem e som."],
              [("A idade “9” é dado de que formato?", ["É um número."], "número")],
              [("Achar que só números são dados.", "Fotos e sons também são dados."), ("Confundir dado com informação.", "A informação é o significado.")],
              [("Uma tabela guarda dados?", "Sim, em linhas e colunas."), ("Para que serve um gráfico?", "Para comparar quantidades com um desenho.")],
              lambda K: std(K, DADO, DADO_G, DADO_TF, "dados", "informação", F=f_registro)),
            I("MD", "dispositivos-de-entrada-e-saida", ["EF03CO06"], "Dispositivos de entrada e saída", "Entrada e saída",
              "Reconhecer que, para um computador realizar tarefas, ele se comunica com o mundo exterior com o uso de interfaces físicas (dispositivos de entrada e saída).",
              "teclado, mouse, microfone, monitor, impressora e caixa de som",
              "Entrada leva, saída mostra", "O teclado manda dados ao computador; o monitor mostra o resultado.",
              ["<b>Entrada</b>: o dispositivo leva informação para o computador (teclado, mouse, microfone).",
               "<b>Saída</b>: o dispositivo mostra a informação (monitor, impressora, caixa de som).", "A tela de toque é entrada e saída ao mesmo tempo."],
              [("O microfone é entrada ou saída?", ["Ele capta a voz e manda para o computador."], "entrada")],
              [("Chamar o monitor de entrada.", "Ele mostra: é saída."), ("Esquecer que a tela de toque faz as duas coisas.", "Ela recebe o toque e mostra imagens.")],
              [("O scanner é entrada?", "Sim, leva a imagem do papel ao computador."), ("O fone de ouvido é saída?", "Sim, ele toca o som.")],
              lambda K: std(K, ES, ES_G, ES_TF, "dispositivos de entrada", "dispositivos de saída", T2=HS)),
            I("CD", "navegadores-e-busca", ["EF03CO07", "EF03CO08"], "Navegadores e busca na internet", "Busca na internet",
              "Utilizar diferentes navegadores e ferramentas de busca para pesquisar e acessar informações e usar ferramentas computacionais em atividades da sala de aula.",
              "navegador, buscador, palavras-chave, links e fontes",
              "Busque com palavras-chave", "Escreva poucas palavras importantes no buscador e confira em mais de um site.",
              ["O <b>navegador</b> abre páginas; o <b>buscador</b> procura páginas.", "Use <b>palavras-chave</b> curtas: “maior rio do Brasil”.",
               "Confira a informação em mais de uma <b>fonte</b>."],
              [("Você quer saber a altura do Pico da Neblina. O que digitar?", ["Escolha as palavras importantes."], "Pico da Neblina altura")],
              [("Digitar uma frase enorme.", "Use palavras-chave."), ("Acreditar no primeiro site.", "Confira em outros.")],
              [("O que é um link?", "Um texto ou botão que leva a outra página."), ("Para que servem os favoritos?", "Para guardar páginas e voltar depois.")],
              lambda K: [("Conceitos", [(K.P(BUS, VQ, VB), 20)]), ("Verdadeiro ou falso?", [(K.TF(*BUS_TF, topic="busca na internet"), 10), (K.TF(*BUS_TF, topic="navegadores"), 10)]),
                         ("Ferramentas da sala de aula", [(K.G(CRI_G), 20)]), ("Seguro ou perigoso?", [(K.G(SEG_G), 20)]),
                         ("Exercícios variados", [(K.P(BUS, VQ, VB), 10), (K.P(CRI, VQ, VB), 10)])]),
            I("CD", "dados-pessoais-na-internet", ["EF03CO09"], "Dados pessoais na internet", "Dados pessoais",
              "Reconhecer o potencial impacto do compartilhamento de informações pessoais ou de seus pares em meio digital.",
              "dados pessoais, fotos, permissão, apelidos e privacidade",
              "Pense antes de postar", "O que vai para a internet pode ficar lá para sempre. Peça permissão antes de postar.",
              ["<b>Dados pessoais</b> identificam alguém: endereço, telefone, escola.", "Antes de postar uma foto de alguém, peça <b>permissão</b>.",
               "Na internet, um <b>apelido</b> protege o seu nome verdadeiro."],
              [("Um colega quer postar uma foto da turma. O que fazer antes?", ["A foto mostra outras pessoas."], "pedir permissão")],
              [("Achar que apagar resolve tudo.", "Alguém pode ter feito um print."), ("Publicar o endereço da casa.", "Isso coloca a família em perigo.")],
              [("A cor favorita é dado sensível?", "Não; pode ser contada com cuidado."), ("Se alguém pedir a minha senha?", "Não dê e conte a um adulto.")],
              lambda K: std(K, PES, PES_G, PES_TF, "dados pessoais", "privacidade", T2=SEG1)),
        ]
    if n == 4:
        return [
            I("PC", "matrizes-e-coordenadas", ["EF04CO01"], "Matrizes e coordenadas", "Matrizes",
              "Reconhecer objetos do mundo real e digital que podem ser representados por matrizes, localizando seus componentes por coordenadas.",
              "linhas, colunas, coordenadas como B3, tabuleiros e planilhas",
              "Letra da coluna, número da linha", "Na casa B3, B é a coluna e 3 é a linha.",
              ["Uma <b>matriz</b> organiza os elementos em linhas e colunas.", "A <b>coordenada</b> dá a coluna (letra) e a linha (número), como C2.",
               "Tabuleiros, planilhas e imagens digitais são matrizes."],
              [("Numa planilha, onde fica a célula D4?", ["D é a coluna.", "4 é a linha."], "coluna D, linha 4")],
              [("Trocar coluna e linha.", "Primeiro a letra (coluna), depois o número (linha)."), ("Contar a linha de cima para baixo quando a tabela conta de baixo para cima.", "Veja como a tabela está numerada.")],
              [("Para que servem coordenadas?", "Para achar uma casa sem confusão."), ("Uma imagem é uma matriz?", "Sim, de pixels.")],
              lambda K: [("Onde está?", [(K.F(f_matriz), 20)]), ("Robô na malha", [(K.F(f_seta), 20)]), ("Conceitos", [(K.P(MAT, VQ, VB), 20)]),
                         ("Verdadeiro ou falso?", [(K.TF(*MAT_TF, topic="matrizes"), 10), (K.TF(*MAT_TF, topic="coordenadas"), 10)]),
                         ("Exercícios variados", [(K.F(f_matriz), 10), (K.F(f_seta), 10)])]),
            I("PC", "registros", ["EF04CO02"], "Registros: campos e valores", "Registros",
              "Reconhecer objetos do mundo real e digital que podem ser representados por registros, em que cada componente é identificado por um nome.",
              "registros, campos, valores, fichas, cadastros e contatos",
              "Campo tem nome, valor muda", "No registro, “idade” é o campo e “9 anos” é o valor.",
              ["Um <b>registro</b> junta informações sobre uma mesma coisa: uma pessoa, um livro, um animal.", "Cada informação tem um <b>campo</b> (nome) e um <b>valor</b>.",
               "A agenda do celular guarda registros de contatos."],
              [("Na ficha do livro, “autor: Monteiro Lobato”. Qual é o campo?", ["“Monteiro Lobato” é o valor."], "autor")],
              [("Trocar campo e valor.", "O campo é o nome; o valor é o conteúdo."), ("Pôr o mesmo valor em campos errados.", "Cada valor vai no seu campo.")],
              [("Matriz e registro são iguais?", "Não: na matriz a posição é por coordenada; no registro, por nome."), ("Um formulário é registro?", "Ele cria um registro quando é preenchido.")],
              lambda K: [("Leia o registro", [(K.F(f_registro), 20)]), ("Conceitos", [(K.P(REG, VQ, VB), 20)]), ("Classifique", [(K.G(REG_G), 20)]),
                         ("Verdadeiro ou falso?", [(K.TF(*REG_TF, topic="registros"), 10), (K.TF(*REG_TF, topic="campos e valores"), 10)]),
                         ("Exercícios variados", [(K.F(f_registro), 10), (K.G(REG_G), 10)])]),
            I("PC", "repeticoes-aninhadas", ["EF04CO03"], "Repetições aninhadas", "Repetições aninhadas",
              "Criar e simular algoritmos com repetições simples e aninhadas para resolver problemas.",
              "repetição dentro de repetição, contar ações e simular algoritmos",
              "Repetição dentro de repetição", "Repita 3 vezes: [repita 2 vezes: pule] dá 3 × 2 = 6 pulos.",
              ["Uma repetição pode ficar <b>dentro</b> de outra: é uma repetição <b>aninhada</b>.", "A de dentro acontece inteira a cada volta da de fora.",
               "Para contar, multiplique as voltas de fora pelas voltas de dentro."],
              [("Repita 4 vezes: [repita 3 vezes: bata palmas]. Quantas palmas?", ["4 × 3."], "12")],
              [("Somar as voltas em vez de multiplicar.", "Use a multiplicação."), ("Contar a ação de fora como se estivesse dentro.", "Veja em que repetição a ação está.")],
              [("Onde vemos isso?", "Num desenho de grade: linhas e, em cada linha, colunas."), ("É difícil?", "Simule com o corpo: faça os passos de verdade.")],
              lambda K: [("Repetição aninhada", [(K.F(f_aninhada), 20)]), ("Repetição simples", [(K.F(f_rep), 20)]), ("Enquanto…", [(K.F(f_enquanto), 20)]),
                         ("Conceitos", [(K.P(REP, VQ, VB), 20)]), ("Exercícios variados", [(K.F(f_aninhada), 10), (K.F(D.robo), 10)])]),
            I("MD", "codigo-binario", ["EF04CO04", "EF04CO05"], "Código binário", "Binário",
              "Entender que, para guardar, manipular e transmitir dados, é preciso codificá-los de forma que a máquina possa processar, como no código binário.",
              "bits, cartões binários, 0 e 1 e códigos para letras",
              "Tudo vira 0 e 1", "Com cartões de 1, 2, 4, 8 e 16 pontos, formamos qualquer número até 31.",
              ["O computador guarda tudo com <b>bits</b>: 0 ou 1.", "Nos <b>cartões binários</b> (16, 8, 4, 2, 1), o 1 mostra o cartão e o 0 esconde.",
               "Letras também viram números: no código ASCII, A = 65."],
              [("Cartões 8, 4, 2, 1. Quanto vale 1010?", ["Aparecem o 8 e o 2.", "8 + 2 = 10."], "10")],
              [("Ler o código de trás para a frente.", "O cartão maior fica à esquerda."), ("Somar todos os cartões.", "Some só os que têm 1.")],
              [("Por que 0 e 1?", "A máquina só precisa distinguir ligado e desligado."), ("Quantos bits tem um byte?", "8 bits.")],
              lambda K: [("Cartões binários", [(K.F(f_bin), 20)]), ("Código secreto", [(K.F(f_codigo), 20)]), ("Conceitos", [(K.P(COD, VQ, VB), 20)]),
                         ("Verdadeiro ou falso?", [(K.TF(*COD_TF, topic="código binário"), 10), (K.TF(*COD_TF, topic="codificação"), 10)]),
                         ("Exercícios variados", [(K.F(f_bin), 10), (K.P(COD, VQ, VB), 10)])]),
            I("MD", "pixels-e-cores", ["EF04CO05"], "Pixels e cores RGB", "Pixels e cores",
              "Codificar diferentes informações para representação em computador, como atributos de pixels (RGB).",
              "pixels, largura e altura, cores RGB",
              "Cada pixel tem uma cor", "Uma imagem é uma matriz de pixels; cada pixel mistura vermelho, verde e azul.",
              ["Uma imagem digital é feita de <b>pixels</b> em linhas e colunas.", "Número de pixels = <b>largura × altura</b>.",
               "A cor de cada pixel é dada pelo código <b>RGB</b>: (255, 0, 0) é vermelho; (255, 255, 0) é amarelo."],
              [("Uma imagem tem 8 × 6 pixels. Quantos pixels?", ["8 × 6."], "48")],
              [("Somar largura e altura.", "Multiplique."), ("Achar que RGB é tinta.", "Na tela, as luzes se somam: vermelho + verde = amarelo.")],
              [("Por que a foto fica quadriculada ao ampliar?", "Aparecem os pixels."), ("Quanto vai de 0 a 255?", "A força de cada luz: 0 desligado, 255 no máximo.")],
              lambda K: [("Cores e pixels", [(K.F(f_rgb), 20)]), ("Matriz de pixels", [(K.F(f_matriz), 20)]), ("Conceitos", [(K.P(COD, VQ, VB), 20)]),
                         ("Verdadeiro ou falso?", [(K.TF(*COD_TF, topic="pixels e cores"), 10), (K.TF(*MAT_TF, topic="imagens em matriz"), 10)]),
                         ("Exercícios variados", [(K.F(f_rgb), 10), (K.F(f_bin), 10)])]),
            I("CD", "criando-conteudo-digital", ["EF04CO06"], "Criando conteúdo digital", "Conteúdo digital",
              "Usar diferentes ferramentas computacionais para criação de conteúdo (textos, apresentações, vídeos etc.).",
              "editor de texto, apresentações, editor de imagem e de vídeo",
              "A ferramenta certa para cada criação", "Texto no editor de texto, slides na apresentação, cortes no editor de vídeo.",
              ["O <b>editor de texto</b> serve para escrever e formatar.", "Na <b>apresentação</b>, use frases curtas e imagens.",
               "Salve o trabalho várias vezes e cite as fontes das imagens."],
              [("Para mostrar uma pesquisa à turma em slides, qual ferramenta?", ["Slides são páginas para mostrar."], "programa de apresentação")],
              [("Encher o slide de texto.", "Use frases curtas."), ("Esquecer de salvar.", "Salve sempre.")],
              [("Posso usar qualquer imagem?", "Prefira imagens livres e cite a fonte."), ("Como escolher a ferramenta?", "Pense no que você quer criar.")],
              lambda K: std(K, CRI, CRI_G, CRI_TF, "criação de conteúdo", "ferramentas digitais")),
            I("CD", "etica-e-informacao-confiavel", ["EF04CO07", "EF04CO08"], "Ética e informação confiável", "Ética e informação",
              "Demonstrar postura ética nas atividades de coleta, transferência, guarda e uso de dados e reconhecer a importância de verificar a confiabilidade das informações da internet.",
              "fontes confiáveis, notícias falsas, checar informações e uso ético de dados",
              "Cheque antes de compartilhar", "Veja quem escreveu, quando e se outras fontes dizem o mesmo.",
              ["Uma <b>fonte confiável</b> tem autor, data e é conhecida.", "<b>Notícias falsas</b> costumam ter títulos exagerados.",
               "Dados de outras pessoas só se usam com <b>autorização</b>."],
              [("Uma mensagem diz “Amanhã não haverá aula!” sem fonte. O que fazer?", ["Procure o aviso oficial da escola."], "conferir no site ou no aviso da escola")],
              [("Compartilhar sem ler.", "Leia e confira antes."), ("Achar que muitos compartilhamentos provam a verdade.", "Boatos também se espalham muito.")],
              [("O que é boato?", "Uma história sem prova que passa de pessoa para pessoa."), ("Posso usar a lista de e-mails da turma?", "Só com autorização.")],
              lambda K: std(K, ETI, PES_G, ETI_TF, "informação na internet", "ética no uso de dados", T2=BUS)),
        ]
    return [
        I("PC", "listas", ["EF05CO01"], "Listas", "Listas",
          "Reconhecer objetos do mundo real e digital que podem ser representados por listas de tamanho variável e manipulá-las.",
          "itens, posições, tamanho, acrescentar e remover",
          "A lista cresce e diminui", "Acrescentar aumenta o tamanho; remover diminui. Cada item tem uma posição.",
          ["Uma <b>lista</b> guarda itens numa ordem: [banana, uva, manga].", "Cada item tem uma <b>posição</b>: 1º, 2º, 3º.",
           "Podemos <b>acrescentar</b> e <b>remover</b> itens; o <b>tamanho</b> muda."],
          [("[uva, caju, pera]. Acrescente kiwi no fim. Qual é o tamanho?", ["Eram 3 itens.", "Mais 1."], "4")],
          [("Achar que a lista tem tamanho fixo.", "Ela cresce e diminui."), ("Esquecer que os itens andam quando tiramos um.", "Os de trás avançam uma posição.")],
          [("Playlist é lista?", "Sim, de músicas."), ("Fila é lista?", "Sim: quem chega primeiro sai primeiro.")],
          lambda K: [("Manipulando listas", [(K.F(f_lista), 20)]), ("Conceitos", [(K.P(LIS, VQ, VB), 20)]),
                     ("Verdadeiro ou falso?", [(K.TF(*LIS_TF, topic="listas"), 10), (K.TF(*LIS_TF, topic="itens e posições"), 10)]),
                     ("Mais listas", [(K.F(f_lista), 20)]), ("Exercícios variados", [(K.F(f_lista), 10), (K.P(LIS, VQ, VB), 10)])]),
        I("PC", "grafos", ["EF05CO02"], "Grafos: vértices e arestas", "Grafos",
          "Reconhecer objetos do mundo real e digital que podem ser representados por grafos (vértices e arestas) e manipulá-los.",
          "vértices, arestas, vizinhos, grau e caminhos",
          "Pontos ligados por linhas", "Num mapa de caminhos, os lugares são vértices e os caminhos são arestas.",
          ["Um <b>grafo</b> tem <b>vértices</b> (pontos) e <b>arestas</b> (linhas que ligam dois pontos).", "Dois vértices ligados são <b>vizinhos</b>.",
           "O <b>grau</b> de um vértice é quantas arestas saem dele."],
          [("Caminhos: Escola–Praça, Escola–Parque, Praça–Mercado. Qual é o grau da Escola?", ["Saem dois caminhos."], "2")],
          [("Contar o mesmo caminho duas vezes.", "Cada aresta aparece uma vez na lista."), ("Achar que lugares distantes no desenho não são vizinhos.", "O que importa é ter aresta.")],
          [("Uma rede social é um grafo?", "Sim: pessoas são vértices; amizades, arestas."), ("O GPS usa grafos?", "Sim, para achar caminhos.")],
          lambda K: [("Grafos de caminhos", [(K.F(f_grafo), 20)]), ("Conceitos", [(K.P(GRA, VQ, VB), 20)]),
                     ("Verdadeiro ou falso?", [(K.TF(*GRA_TF, topic="grafos"), 10), (K.TF(*GRA_TF, topic="vértices e arestas"), 10)]),
                     ("Mais grafos", [(K.F(f_grafo), 20)]), ("Exercícios variados", [(K.F(f_grafo), 10), (K.P(GRA, VQ, VB), 10)])]),
        I("PC", "logica-nao-e-ou", ["EF05CO03"], "Lógica: NÃO, E, OU", "NÃO, E, OU",
          "Realizar operações de negação, conjunção e disjunção sobre sentenças lógicas e valores verdadeiro e falso.",
          "operações NÃO, E e OU com frases verdadeiras e falsas",
          "E pede os dois, OU pede um", "A E B só é verdadeiro se os dois forem verdadeiros; A OU B, se pelo menos um for.",
          ["<b>NÃO</b> troca o valor.", "<b>E</b> é verdadeiro só quando as duas frases são verdadeiras.", "<b>OU</b> é verdadeiro quando pelo menos uma é verdadeira."],
          [("A = “5 é ímpar” (V), B = “2 é maior que 9” (F). A E B?", ["E precisa dos dois verdadeiros."], "falso")],
          [("Usar o OU como se fosse E.", "No OU basta um verdadeiro."), ("Esquecer de avaliar cada frase antes.", "Descubra o valor de A e de B primeiro.")],
          [("Onde se usa E e OU?", "Em buscas e em condições de programas."), ("E se usarmos NÃO duas vezes seguidas?", "Voltamos ao valor de A.")],
          lambda K: [("Calcule NÃO, E, OU", [(K.F(f_logica), 20)]), ("Frases verdadeiras e falsas", [(K.F(f_vf), 20)]), ("Conceitos", [(K.P(LOG5, VQ, VB), 20)]),
                     ("Verdadeiro ou falso?", [(K.TF(*LOG5_TF, topic="E, OU e NÃO"), 10), (K.TF(*LOG_TF, topic="frases lógicas"), 10)]),
                     ("Exercícios variados", [(K.F(f_logica), 10), (K.F(f_vf), 10)])]),
        I("PC", "algoritmos-com-selecao", ["EF05CO04"], "Algoritmos com seleção", "Seleção",
          "Criar e simular algoritmos com sequências, repetições e seleções condicionais para resolver problemas.",
          "se … então … senão, condições, fluxogramas e simulação",
          "Se for verdade, faça isto; senão, aquilo", "Na seleção, a condição escolhe um caminho, e só um.",
          ["A <b>seleção</b> escolhe o caminho: <b>se</b> a condição for verdadeira, faça isto; <b>senão</b>, aquilo.",
           "No <b>fluxograma</b>, a pergunta fica num losango com as saídas sim e não.", "Algoritmos juntam sequência, repetição e seleção."],
          [("Se a nota for 6 ou mais, aprovado; senão, recuperação. Nota 5,5?", ["5,5 é menor que 6."], "recuperação")],
          [("Seguir os dois caminhos.", "Só um caminho é seguido."), ("Errar na comparação ≥.", "“Maior ou igual” inclui o próprio número.")],
          [("O que é um fluxograma?", "Um desenho do algoritmo com caixas e setas."), ("Pode haver mais de duas opções?", "Sim, com vários “senão, se”.")],
          lambda K: [("Simule a seleção", [(K.F(f_selecao), 20)]), ("Robô com comandos", [(K.F(D.robo), 20)]), ("Conceitos", [(K.P(SEL, VQ, VB), 20)]),
                     ("Verdadeiro ou falso?", [(K.TF(*SEL_TF, topic="seleção"), 10), (K.TF(*SEL_TF, topic="fluxogramas"), 10)]),
                     ("Exercícios variados", [(K.F(f_selecao), 10), (K.F(f_enquanto), 10)])]),
        I("MD", "componentes-do-computador", ["EF05CO05"], "Componentes do computador", "Componentes",
          "Identificar os componentes principais de um computador: dispositivos de entrada e saída, processadores e armazenamento.",
          "entrada, saída, processador, memória e armazenamento",
          "Entrada, processamento, saída", "O teclado envia, o processador calcula, o monitor mostra e o armazenamento guarda.",
          ["<b>Entrada</b>: teclado, mouse, microfone.", "<b>Processador</b>: faz as contas e segue as instruções; a <b>memória</b> guarda os dados durante o trabalho.",
           "<b>Saída</b>: monitor, impressora. <b>Armazenamento</b>: disco, pen drive."],
          [("Que peça faz as contas do computador?", ["Não é a tela nem o teclado."], "o processador")],
          [("Chamar o monitor de computador.", "O monitor é só a saída."), ("Achar que a memória guarda tudo para sempre.", "Os arquivos ficam no armazenamento.")],
          [("O celular tem processador?", "Sim, e também memória e armazenamento."), ("Para que serve a ventoinha?", "Para esfriar as peças.")],
          lambda K: std(K, COMP, COMP_G, COMP_TF, "componentes do computador", "processador e memória", T2=ES)),
        I("MD", "armazenamento-e-sistema-operacional", ["EF05CO06", "EF05CO07"], "Armazenamento e sistema operacional", "Armazenamento",
          "Reconhecer que os dados podem ser armazenados em um dispositivo local ou remoto e que um sistema operacional é necessário para executar programas e gerenciar o hardware.",
          "armazenamento local e na nuvem, cópia de segurança e sistema operacional",
          "Local ou na nuvem", "O pen drive guarda aqui; a nuvem guarda em computadores na internet.",
          ["O <b>armazenamento local</b> fica no aparelho (disco, pen drive).", "A <b>nuvem</b> guarda em computadores na internet.",
           "O <b>sistema operacional</b> (Windows, Android, Linux) faz o aparelho funcionar e roda os programas."],
          [("O Android é aplicativo ou sistema operacional?", ["Ele faz o celular funcionar."], "sistema operacional")],
          [("Achar que a nuvem fica no céu.", "São computadores na internet."), ("Confundir sistema operacional com aplicativo.", "O sistema roda os aplicativos.")],
          [("Por que fazer cópia de segurança?", "Para não perder arquivos."), ("Preciso de internet para a nuvem?", "Sim.")],
          lambda K: std(K, ARM, ARM_G, ARM_TF, "armazenamento", "sistemas operacionais", T2=COMP)),
        I("CD", "informacao-confiavel-e-direitos-autorais", ["EF05CO08", "EF05CO09"], "Informação confiável e direitos autorais", "Direitos autorais",
          "Avaliar criticamente a informação na internet e usar informações considerando as aplicações e os limites dos direitos autorais.",
          "fontes, checagem, plágio, citar a fonte e domínio público",
          "Cite a fonte e confira", "Diga de onde tirou a informação e confira em mais de um lugar.",
          ["Músicas, textos e imagens têm <b>autor</b> e <b>direitos autorais</b>.", "Copiar e dizer que é seu é <b>plágio</b>; ao usar, <b>cite a fonte</b>.",
           "Obras em <b>domínio público</b> podem ser usadas livremente."],
          [("Você usou uma imagem da internet no trabalho. O que escrever embaixo?", ["De onde veio a imagem?"], "a fonte da imagem")],
          [("Trocar palavras e dizer que é seu.", "Ainda é plágio."), ("Acreditar no que é muito compartilhado.", "Confira.")],
          [("O que é domínio público?", "Obras que todos podem usar livremente."), ("O que é licença?", "A regra que diz como usar uma obra.")],
          lambda K: std(K, DIR, PES_G, DIR_TF, "direitos autorais", "informação confiável", T2=ETI)),
        I("CD", "tecnologia-trabalho-e-sociedade", ["EF05CO10", "EF05CO11"], "Tecnologia, trabalho e sociedade", "Tecnologia e sociedade",
          "Expressar compreensão crítica sobre as mudanças tecnológicas no mundo do trabalho e na sociedade e identificar a adequação de tecnologias computacionais na resolução de problemas.",
          "automação, novas profissões, telemedicina, lixo eletrônico e escolher a tecnologia",
          "A tecnologia muda o trabalho", "Ela cria profissões, muda tarefas e precisa ser usada com responsabilidade.",
          ["Robôs e programas fazem tarefas repetitivas ou perigosas: é a <b>automação</b>.", "Surgem <b>profissões novas</b>, como criador de aplicativos.",
           "Para cada problema, escolha a tecnologia mais adequada."],
          [("Que tecnologia combina com “somar os gastos do mês”?", ["Fazer contas e organizar dados."], "uma planilha")],
          [("Achar que a tecnologia só tira empregos.", "Ela também cria trabalhos."), ("Jogar aparelhos velhos no lixo comum.", "Leve ao descarte correto.")],
          [("O que é telemedicina?", "Consulta com médico pela internet."), ("O que é lixo eletrônico?", "Aparelhos velhos que precisam de descarte correto.")],
          lambda K: std(K, TRA, TRA_G, TRA_TF, "tecnologia e trabalho", "escolha de tecnologias", T2=ART)),
    ]
