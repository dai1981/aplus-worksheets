# -*- coding: utf-8 -*-
"""Língua Portuguesa 1º e 2º ano（anos iniciais, alfabetização）。"""
from br_por import I, std5
from br_sci import it, gq
from ela_common import item_cs
import br_por_gen as G

g = gq

# ------------------------------------------------------------ maiúsculas
FR_M = [("Ana mora em Recife.", ["Recife"]), ("O cachorro de Pedro se chama Bob.", ["Pedro", "Bob"]), ("Hoje Lucas vai à praia.", ["Lucas"]),
        ("Minha tia mora em Manaus.", ["Manaus"]), ("A capital do Brasil é Brasília.", ["Brasil", "Brasília"]),
        ("Júlia e Rafael são primos.", ["Rafael"]), ("O rio Amazonas é muito grande.", ["Amazonas"]), ("Vovó Rosa faz bolo de milho.", ["Rosa"]),
        ("A gata Mimi dorme no sofá.", ["Mimi"]), ("Nós viajamos para Salvador.", ["Salvador"]), ("Clara ganhou uma bicicleta.", []),
        ("O professor Paulo leu uma história.", ["Paulo"]), ("Meu amigo Davi mora em Belém.", ["Davi", "Belém"]),
        ("Na escola, Bia desenhou um sol.", ["Bia"]), ("Hoje é dia de festa.", []), ("O papagaio Louro fala muito.", ["Louro"]),
        ("Em Curitiba faz frio no inverno.", ["Curitiba"]), ("O time de Gabriel ganhou o jogo.", ["Gabriel"]),
        ("Laura visitou Fortaleza nas férias.", ["Fortaleza"]), ("O cavalo Trovão corre muito.", ["Trovão"]), ("Meu primo Caio mora em Goiânia.", ["Caio", "Goiânia"]),
        ("A tartaruga Lili come alface.", ["Lili"]), ("O rio São Francisco passa pela Bahia.", ["São Francisco", "Bahia"]), ("Helena gosta de ler gibis.", []),
        ("Dona Lúcia vende flores na feira.", ["Lúcia"]), ("O peixe Nemo vive no aquário.", ["Nemo"]), ("Nós moramos em Porto Alegre.", ["Porto Alegre"]),
        ("Miguel e Sofia foram ao circo.", ["Sofia"]), ("O cachorro Pipoca late para o carteiro.", ["Pipoca"]), ("Vovô Antônio planta milho.", ["Antônio"]),
        ("A família de Marina viajou para Natal.", ["Marina", "Natal"]), ("O Brasil tem muitas praias.", []), ("Hoje Tiago fez um desenho.", ["Tiago"]),
        ("O papagaio de Rita se chama Zeca.", ["Rita", "Zeca"])]


def _low1(s):
    return s[0].lower() + s[1:]


def maiusc(R):
    s, props = R.choice(FR_M)
    words = s[:-1].split()
    bad = set()
    bad.add(_low1(s))
    for p in props:
        bad.add(s.replace(p, _low1(p), 1))
    commons = [w for w in words[1:] if w.islower() and len(w) > 3]
    for w in commons:
        bad.add(s.replace(" " + w, " " + w.capitalize(), 1))
    bad.discard(s)
    bad = sorted(bad)
    if len(bad) < 3:
        return None
    return item_cs("Qual frase está escrita corretamente?", s, R.sample(bad, 3),
              "Toda frase começa com letra maiúscula, e os nomes próprios (de pessoas, animais de estimação, cidades, países e rios) também.")


def qual_maiusc(R):
    s, props = R.choice([x for x in FR_M if any(" " not in y for y in x[1])])
    p = R.choice([y for y in props if " " not in y])
    wrong = s.replace(p, _low1(p), 1)
    cands = [w.strip(".,") for w in wrong[:-1].split()[1:] if w.islower() and w.strip(".,") != _low1(p)]
    if len(cands) < 3:
        return None
    return it("Na frase %s, que palavra deveria começar com letra maiúscula?" % g(wrong), _low1(p), R.sample(cands, 3),
              "%s é um nome próprio: escreve-se %s." % (g(_low1(p)), g(p)))


PROPRIOS = ["Ana", "Brasil", "Recife", "Pedro", "Amazonas", "Bahia", "Lucas", "Maria", "Salvador", "Portugal", "Rex", "Mimi", "Paraná", "Davi", "Natal", "Júlia"]
COMUNS = ["cachorro", "cidade", "menina", "rio", "país", "escola", "gato", "praia", "mesa", "livro", "estado", "árvore", "bola", "menino", "festa", "flor"]

# ------------------------------------------------------------ palavras e frases
FR1 = ["O gato bebe leite.", "A menina pula corda.", "Eu gosto de banana.", "O sol está quente.", "Meu pai faz pão.", "A bola é azul.",
       "O pato nada no lago.", "Nós vamos ao parque.", "A vaca dá leite.", "O sapo pula alto.", "A lua brilha no céu.", "Eu leio um livro.",
       "O bebê dorme no berço.", "A chuva molhou o chão.", "Vovó faz bolo de fubá.", "O peixe vive na água.", "Hoje tem aula de música.",
       "O macaco come banana.", "A flor é amarela.", "Meu irmão joga bola.", "A abelha faz mel.", "O trem passou rápido.", "A coruja olha a lua.",
       "O menino lava as mãos.", "Minha mãe canta no carro.", "O cavalo corre no campo.", "A professora conta uma história.",
       "O vento balança as folhas.", "Eu escovo os dentes.", "A tartaruga anda devagar.", "O palhaço faz a turma rir.", "A formiga carrega uma folha."]


def conta_palavras(R):
    s = R.choice(FR1)
    n = len(s[:-1].split())
    return it("Quantas palavras tem a frase %s?" % g(s), str(n), G.nums(n), "%s: %d palavras (%s)." % (g(s), n, " / ".join(s[:-1].split())))


def ordenar(R):
    s = R.choice(FR1)
    R = __import__("random").Random(sum(map(ord, s)))
    ws = s[:-1].split()
    if len(ws) < 4:
        return None
    low = [ws[0].lower() if ws[0] not in ("Eu",) else ws[0]] + ws[1:]
    shown = list(low)
    for _ in range(20):
        R.shuffle(shown)
        if shown != low:
            break
    bad = set()
    for _ in range(40):
        x = list(low)
        R.shuffle(x)
        if x == low:
            continue
        t = " ".join(x)
        bad.add(t[0].upper() + t[1:] + ".")
        if len(bad) >= 3:
            break
    if len(bad) < 3:
        return None
    return it("Organize as palavras para formar uma frase: %s" % " / ".join(shown), s, sorted(bad), "A frase com sentido é %s." % g(s))


def espacos(R):
    s = R.choice(FR1)
    ws = s[:-1].split()
    bad = set()
    for i in range(len(ws) - 1):
        bad.add(" ".join(ws[:i] + [ws[i] + ws[i + 1]] + ws[i + 2:]) + ".")
    for i in range(len(ws)):
        w = ws[i]
        if len(w) >= 4:
            k = len(w) // 2
            bad.add(" ".join(ws[:i] + [w[:k], w[k:]] + ws[i + 1:]) + ".")
    bad.discard(s)
    if len(bad) < 3:
        return None
    return it("Qual frase está escrita com os espaços certos entre as palavras?", s, R.sample(sorted(bad), 3),
              "Entre uma palavra e outra deixamos um espaço: %s." % g(s))


# ------------------------------------------------------------ rimas em versos
VERSOS = [("Eu tenho um gato / que mora no ____.", "mato", ["rio", "bolo", "dente"]),
          ("A menina bela / olhou pela ____.", "janela", ["porta", "casa", "rua"]),
          ("Que dia de calor! / Vou regar a ____.", "flor", ["grama", "horta", "planta"]),
          ("O sapo foi à escola / levando uma ____.", "sacola", ["mala", "pasta", "caixa"]),
          ("No meio do caminho / encontrei um ____.", "ninho", ["ovo", "galho", "pássaro"]),
          ("Que coisa engraçada: / a vaca está ____!", "sentada", ["deitada no chão", "comendo", "dormindo"]),
          ("O rato roeu / o queijo do ____.", "Romeu", ["vizinho", "gato", "tio"]),
          ("Pula, pula, pipoca, / sai da ____.", "panela", ["mesa", "cozinha", "caixa"]),
          ("Meu cachorrinho / tem um ____.", "focinho", ["rabo", "nariz", "osso"]),
          ("A chuva caiu / e encheu o ____.", "rio", ["lago", "copo", "balde"]),
          ("Quem come feijão / fica forte como um ____.", "leão", ["touro", "tigre", "cavalo"]),
          ("Eu vi uma estrela / e fiquei a ____.", "olhar para ela", ["dormir", "cantar", "correr"]),
          ("O galo cantou / e o dia ____.", "começou", ["chegou cedo", "nasceu", "acordou"]),
          ("Minha boneca / brinca de ____.", "peteca", ["bola", "roda", "pular"]),
          ("O macaco pulou / e no galho ____.", "ficou", ["dormiu", "comeu", "sentou"]),
          ("Vou ao mar / para ____.", "nadar", ["correr", "brincar na areia", "pescar peixe"]),
          ("Comi um limão / e fiz careta de ____!", "montão", ["susto", "medo", "raiva"]),
          ("A abelha zumbiu / e logo ____.", "sumiu", ["voltou", "voou longe", "pousou"]),
          ("Tenho um balão / de cor ____.", "marrom", ["azul", "verde", "rosa"]),
          ("Lá no meu quintal / tem um ____.", "varal", ["jardim", "cachorro", "pomar"]),
          ("A dona aranha / subiu pela ____.", "parede", ["janela", "porta", "escada"]),
          ("O sol brilhou, / a neblina ____.", "passou", ["fugiu", "sumiu de vez", "desceu"])]


def verso(R):
    s, a, bad = R.choice(VERSOS)
    return it("Complete a rima: %s" % s, a, bad, "%s rima com o fim do primeiro verso." % g(a))


# ------------------------------------------------------------ dígrafos e m/n
DIGR = {"chave": "ch", "chuva": "ch", "chinelo": "ch", "bolacha": "ch", "filho": "lh", "palha": "lh", "abelha": "lh", "olho": "lh", "galho": "lh",
        "ninho": "nh", "galinha": "nh", "sonho": "nh", "manhã": "nh", "carro": "rr", "terra": "rr", "burro": "rr", "cachorro": "ch",
        "pássaro": "ss", "osso": "ss", "massa": "ss", "queijo": "qu", "quilo": "qu", "máquina": "qu", "guerra": "gu", "foguete": "gu",
        "guitarra": "gu", "esquilo": "qu", "piscina": "sc", "nascer": "sc", "descer": "sc"}
SEM_DIG = ["bola", "casa", "mesa", "pato", "gato", "flor", "livro", "prato", "sapo", "uva", "lua", "fogo", "dado", "vaca", "pipa", "boca", "tatu", "mala"]
DIG_LH = [("fi__o", "lh", "filho"), ("pa__a", "lh", "palha"), ("abe__a", "lh", "abelha"), ("o__o", "lh", "olho"), ("mo__ado", "lh", "molhado"),
          ("ove__a", "lh", "ovelha"), ("to__a", "lh", "toalha"), ("gali__a", "nh", "galinha"),
          ("so__o", "nh", "sonho"), ("ma__ã", "nh", "manhã"), ("ara__a", "nh", "aranha"), ("caderni__o", "nh", "caderninho"),
          ("mo__ila", "ch", "mochila"), ("__uva", "ch", "chuva"), ("bola__a", "ch", "bolacha"), ("__ave", "ch", "chave"), ("ca__orro", "ch", "cachorro"),
          ("pei__e", "x", "peixe"), ("cai__a", "x", "caixa"), ("abaca__i", "x", "abacaxi"), ("pu__ar", "x", "puxar"),
          ("baru__o", "lh", "barulho"), ("joe__o", "lh", "joelho"), ("coe__o", "lh", "coelho"), ("ba__o", "nh", "banho"), ("cozi__a", "nh", "cozinha"),
          ("ma__ado", "ch", "machado"), ("bru__a", "x", "bruxa"), ("en__ada", "x", "enxada"), ("fe__adura", "ch", "fechadura")]


def dig_lacuna(R):
    s, a, w = R.choice(DIG_LH)
    opts = [x for x in ("lh", "nh", "ch", "x", "li") if x != a]
    return it("Complete a palavra: %s" % s, a, R.sample(opts, 3), "A palavra é %s." % g(w))


def qual_dig(R):
    w = R.choice(sorted(DIGR))
    a = DIGR[w]
    opts = [x for x in ("ch", "lh", "nh", "rr", "ss", "qu", "gu", "sc") if x != a]
    return it("Qual é o dígrafo da palavra %s?" % g(w), a, R.sample(opts, 3), "Em %s, as letras %s formam um só som: é um dígrafo." % (g(w), g(a)))


M_B = ["campo", "tempo", "bombom", "samba", "lâmpada", "tambor", "pomba", "sombra", "empada", "computador", "limpo", "umbigo", "embalagem", "comprar", "trombone", "ambulância"]
N_X = ["canto", "ponte", "mundo", "banda", "dente", "manga", "cinto", "bonde", "anjo", "lenço", "pintura", "conto", "renda", "ganso", "sinto", "mente"]


def _mn_bad(w):
    if w in M_B:
        i = max(i for i in range(len(w) - 1) if w[i] == "m" and w[i + 1] in "pb")
        return w[:i] + "n" + w[i + 1:]
    i = max(i for i in range(len(w) - 1) if w[i] == "n" and w[i + 1] not in "aeiouáéíóúâêôãõh")
    return w[:i] + "m" + w[i + 1:]


def mn(R):
    if R.random() < 0.5:
        a = R.choice(M_B + N_X)
        others = R.sample([x for x in M_B + N_X if x != a], 3)
        return it("Qual palavra está escrita corretamente?", a, [_mn_bad(x) for x in others],
                  "Antes de p e b usamos m (campo, samba); antes das outras consoantes usamos n (canto, ponte). Certo: %s." % g(a))
    good = R.sample(M_B + N_X, 3)
    b = R.choice([x for x in M_B + N_X if x not in good])
    return it("Qual palavra está escrita de forma errada?", _mn_bad(b), good,
              "O certo é %s: antes de p e b usamos m; antes das outras consoantes, n." % g(b))


def antes_pb(R):
    a = R.choice(M_B)
    w = R.sample(N_X, 3)
    return it("Em qual palavra a letra m vem antes de p ou b?", a, w, "Em %s o m vem antes de %s." % (g(a), g("p" if "mp" in a else "b")))


# ------------------------------------------------------------ pontuação
PONT = [("Que dia lindo", "!"), ("Você quer brincar comigo", "?"), ("O gato dormiu no tapete", "."), ("Onde está a minha mochila", "?"),
        ("Cuidado com o degrau", "!"), ("A escola fica perto de casa", "."), ("Quantos anos você tem", "?"), ("Que susto", "!"),
        ("Hoje choveu muito", "."), ("Quem comeu o bolo", "?"), ("Viva, ganhamos o jogo", "!"), ("Meu irmão tem seis anos", "."),
        ("Que horas são", "?"), ("Que sorvete gostoso", "!"), ("A girafa tem o pescoço comprido", "."), ("Por que o céu é azul", "?"),
        ("Socorro", "!"), ("O ônibus chegou atrasado", "."), ("Qual é o seu nome", "?"), ("Nossa, que bolo enorme", "!"),
        ("O sapo vive perto da lagoa", "."), ("Você viu o meu caderno", "?"), ("Parabéns pelo seu aniversário", "!"), ("A lua apareceu no céu", "."),
        ("Você gosta de pipoca", "?"), ("Que frio", "!"), ("O carteiro trouxe uma carta", "."), ("Quem quer brincar de pega-pega", "?"),
        ("Que desenho bonito", "!"), ("Minha avó mora no sítio", "."), ("Onde mora o tatu", "?"), ("Que delícia de bolo", "!")]
PNAME = {".": "o ponto final", "?": "o ponto de interrogação", "!": "o ponto de exclamação"}
PWHY = {".": "A frase conta ou informa algo: usamos o ponto final.", "?": "A frase faz uma pergunta: usamos o ponto de interrogação.",
        "!": "A frase mostra surpresa, alegria, medo ou um pedido forte: usamos o ponto de exclamação."}


def pont(R):
    s, a = R.choice(PONT)
    return it("Que sinal completa a frase? %s ____" % s, a, [x for x in (".", "?", "!", ",") if x != a], PWHY[a])


def tipo_frase(R):
    kind = R.choice([".", "?", "!"])
    a = R.choice([s for s, k in PONT if k == kind]) + kind
    w = R.sample([s + k for s, k in PONT if k != kind], 3)
    name = {".": "conta ou informa algo", "?": "é uma pergunta", "!": "mostra emoção (surpresa, alegria, susto)"}[kind]
    return it("Qual destas frases %s?" % name, a, w, PWHY[kind])


# ------------------------------------------------------------ tabelas
GENEROS1 = [("a lista de compras", "anotar o que precisamos comprar"), ("o bilhete", "dar um recado curto a alguém"),
            ("o convite", "chamar alguém para uma festa ou evento"), ("a receita", "ensinar a preparar uma comida"),
            ("a cantiga de roda", "cantar e brincar em roda"), ("a parlenda", "brincar com rimas e ritmo, muitas vezes para escolher quem começa"),
            ("o trava-língua", "brincar de falar depressa palavras com sons parecidos"), ("a adivinha", "desafiar alguém a descobrir uma resposta"),
            ("o calendário", "mostrar os dias, as semanas e os meses do ano"), ("o rótulo", "informar o nome, os ingredientes e a validade de um produto"),
            ("a placa de aviso", "avisar sobre um perigo ou uma regra"), ("a agenda", "anotar compromissos e tarefas")]
EXEMPLOS1 = [("O que é, o que é? Cai em pé e corre deitado.", "uma adivinha"), ("Três pratos de trigo para três tigres tristes.", "um trava-língua"),
             ("Um, dois, feijão com arroz; três, quatro, feijão no prato.", "uma parlenda"), ("Ciranda, cirandinha, vamos todos cirandar.", "uma cantiga de roda"),
             ("Arroz, feijão, leite, ovos, banana.", "uma lista de compras"), ("Mãe, fui à casa da vovó. Volto às seis. Beijos, Lia.", "um bilhete"),
             ("Venha à festa de aniversário da Bia! Sábado, às três da tarde.", "um convite"),
             ("Misture a farinha com os ovos e leve ao forno por trinta minutos.", "uma receita"), ("Perigo: piso molhado.", "uma placa de aviso"),
             ("Suco de uva – 1 litro – consumir até 10 de maio.", "um rótulo"), ("Segunda: dentista às 9 horas. Terça: aula de natação.", "uma agenda"),
             ("Janeiro tem 31 dias; fevereiro tem 28 ou 29.", "um calendário"), ("O que é, o que é? Tem dentes, mas não morde.", "uma adivinha"),
             ("O rato roeu a roupa do rei de Roma.", "um trava-língua"), ("Batatinha quando nasce espalha a rama pelo chão.", "uma parlenda"),
             ("Escova de dente, pasta, sabonete, toalha.", "uma lista de compras"), ("Atenção: proibido jogar lixo no rio.", "uma placa de aviso")]

GENEROS2 = [("o bilhete", "recado curto, com destinatário, mensagem e quem escreveu"), ("a carta", "texto com local e data, saudação, mensagem, despedida e assinatura"),
            ("o convite", "diz o evento, o dia, a hora e o local"), ("a receita", "tem lista de ingredientes e modo de preparo"),
            ("a notícia", "informa um fato real e recente, com manchete"), ("a fábula", "história curta com animais que falam e uma moral no final"),
            ("o conto de fadas", "começa com «Era uma vez» e tem seres mágicos, como fadas e bruxas"), ("o poema", "texto escrito em versos e estrofes, muitas vezes com rimas"),
            ("a história em quadrinhos", "conta uma história em quadros, com desenhos e balões de fala"), ("o anúncio", "quer convencer o leitor a comprar ou usar algo"),
            ("o diário", "a pessoa conta o seu dia, com a data no início"), ("a instrução de jogo", "explica as regras e como jogar")]
PISTA2 = [("Era uma vez uma princesa que morava num castelo…", "um conto de fadas"), ("Moral: devagar se vai ao longe.", "uma fábula"),
          ("Ingredientes: 2 ovos, 1 xícara de leite.", "uma receita"), ("Querida vovó, estou com saudades…", "uma carta"),
          ("Chuva forte alaga ruas do centro da cidade", "uma notícia"), ("Compre já! O melhor tênis da loja!", "um anúncio"),
          ("Querido diário, hoje fui à praia pela primeira vez.", "um diário"), ("Cada jogador começa com cinco cartas.", "uma instrução de jogo"),
          ("O balão mostra o que o personagem fala.", "uma história em quadrinhos"), ("Festa junina da escola: dia 20, às 15h, no pátio!", "um convite"),
          ("Pedro, o almoço está na geladeira. Mamãe.", "um bilhete"), ("A lua é um queijo / que a noite guardou.", "um poema"),
          ("Modo de preparo: bata tudo no liquidificador.", "uma receita"), ("A fada tocou a abóbora com a varinha mágica.", "um conto de fadas"),
          ("Prefeitura inaugura nova biblioteca no bairro", "uma notícia"), ("A cigarra cantou o verão inteiro, e a formiga trabalhou.", "uma fábula")]

SINON = [("bonito", "lindo"), ("alegre", "feliz"), ("rápido", "veloz"), ("começar", "iniciar"), ("casa", "lar"), ("menino", "garoto"),
         ("acabar", "terminar"), ("medo", "pavor"), ("enorme", "gigante"), ("falar", "conversar"), ("olhar", "observar"), ("cheiroso", "perfumado"),
         ("bravo", "zangado"), ("caminho", "trajeto"), ("cansado", "exausto"), ("esperto", "inteligente")]
ANTON = [("alto", "baixo"), ("quente", "frio"), ("grande", "pequeno"), ("feliz", "triste"), ("cheio", "vazio"), ("claro", "escuro"),
         ("rápido", "lento"), ("abrir", "fechar"), ("subir", "descer"), ("entrar", "sair"), ("dia", "noite"), ("novo", "velho"),
         ("limpo", "sujo"), ("forte", "fraco"), ("comprido", "curto"), ("ganhar", "perder"), ("perto", "longe"), ("acordado", "dormindo")]

FEM = [("menino", "menina"), ("gato", "gata"), ("pai", "mãe"), ("homem", "mulher"), ("boi", "vaca"), ("galo", "galinha"), ("cavalo", "égua"),
       ("rei", "rainha"), ("ator", "atriz"), ("leão", "leoa"), ("avô", "avó"), ("irmão", "irmã"), ("príncipe", "princesa"), ("cão", "cadela"),
       ("padrinho", "madrinha"), ("bode", "cabra"), ("carneiro", "ovelha"), ("professor", "professora"), ("aluno", "aluna"), ("tio", "tia")]
PLU1 = [("casa", "casas"), ("bola", "bolas"), ("flor", "flores"), ("mar", "mares"), ("pão", "pães"), ("mão", "mãos"), ("limão", "limões"),
        ("anel", "anéis"), ("animal", "animais"), ("lápis", "lápis"), ("homem", "homens"), ("trem", "trens"), ("nariz", "narizes"),
        ("luz", "luzes"), ("jornal", "jornais"), ("papel", "papéis"), ("balão", "balões"), ("colher", "colheres"), ("cão", "cães"), ("rei", "reis")]
MASC = ["menino", "gato", "livro", "sol", "carro", "lápis", "sapato", "leão", "dia", "mapa", "sofá", "pé", "coração", "trem", "jacaré", "ônibus"]
FEMI = ["menina", "casa", "bola", "flor", "lua", "mão", "árvore", "maçã", "girafa", "ponte", "noite", "cor", "nuvem", "boneca", "mesa", "tartaruga"]


def UNITS(grade):
    if grade == "1-ano":
        return [
            I("A", "alfabeto", "O alfabeto", "Alfabeto",
              "Conhecer o alfabeto, o nome e a ordem das letras, e reconhecer a letra inicial e final das palavras.",
              "ordem das letras, letra que vem antes e depois, letra inicial e ordem alfabética",
              "O alfabeto tem 26 letras, de a a z.", "Saber a ordem das letras ajuda a ler, escrever e procurar palavras.",
              ["Diga o alfabeto devagar: a, b, c, d… Cada letra tem o seu lugar.", "Para saber a letra inicial, fale a palavra e escute o primeiro som; depois procure a letra.",
               "Na ordem alfabética, olhamos a primeira letra de cada palavra."],
              [("Que letra vem depois de m?", ["Recite: … l, m, n …"], "n"), ("Com que letra começa «bola»?", ["Escute o primeiro som: b…ola."], "b")],
              [("Trocar a ordem de letras vizinhas, como m e n.", "Recite o alfabeto inteiro até a letra que você procura."),
               ("Achar que k, w e y não fazem parte do alfabeto.", "Elas fazem parte do alfabeto: aparecem em nomes como Kátia e Wilson e em palavras como kiwi.")],
              [("Quantas letras tem o alfabeto?", "O alfabeto da língua portuguesa tem 26 letras."),
               ("Como saber a primeira letra de uma palavra?", "Fale a palavra devagar e preste atenção no primeiro som.")],
              lambda K: std5(K, [("Antes e depois", [(K.F(G.letra), 20)]), ("Letra inicial", [(K.F(G.inicial), 20)]),
                                 ("Ordem alfabética", [(K.F(G.ordem), 20)])],
                             ["O alfabeto da língua portuguesa tem 26 letras.", "A letra a é a primeira do alfabeto.", "A letra z é a última do alfabeto.",
                              "As letras k, w e y fazem parte do alfabeto.", "Depois da letra p vem a letra q.", "A palavra bola começa com a letra b."],
                             [("O alfabeto tem 20 letras.", "O alfabeto tem 26 letras."), ("A letra m vem depois da letra n.", "A ordem é l, m, n: o m vem antes do n."),
                              ("A última letra do alfabeto é o x.", "A última letra é o z."), ("A palavra gato começa com a letra a.", "Gato começa com g."),
                              ("Na ordem alfabética, uva vem antes de abelha.", "Abelha começa com a, que vem antes do u.")], "o alfabeto",
                             mix=[(K.F(G.entre), 10), (K.F(G.final), 10)])),
            I("A", "vogais-e-consoantes", "Vogais e consoantes", "Vogais e consoantes",
              "Reconhecer vogais e consoantes e contar as letras das palavras.",
              "quais letras são vogais, quais são consoantes e quantas letras e vogais tem cada palavra",
              "Vogais: a, e, i, o, u.", "As outras letras do alfabeto são consoantes.",
              ["As vogais são cinco: a, e, i, o, u. Elas aparecem em todas as sílabas.", "As consoantes são as outras 21 letras: b, c, d, f, g…",
               "Para contar, aponte cada letra da palavra com o dedo."],
              [("Quantas vogais tem «sapo»?", ["s-a-p-o: as vogais são a e o."], "2"), ("Quantas letras tem «casa»?", ["c-a-s-a."], "4")],
              [("Esquecer que as vogais com acento (á, ê, ã) continuam sendo vogais.", "Em «maçã», o ã é uma vogal com til."),
               ("Contar a mesma letra duas vezes ao apontar.", "Aponte uma letra por vez, da esquerda para a direita.")],
              [("Quantas vogais existem?", "Cinco: a, e, i, o, u."), ("Toda sílaba tem vogal?", "Sim, em português toda sílaba tem pelo menos uma vogal.")],
              lambda K: std5(K, [("Vogal ou consoante?", [(K.G2({"uma vogal": list("aeiou"), "uma consoante": list("bcdfghjklmnpqrstvwxz")},
                                                                     "Qual destas letras é {g}?", "Qual destas letras NÃO é {g}?", "{x} é {g}."), 20)]),
                                 ("Conte vogais e consoantes", [(K.F(G.vogais), 20)]), ("Conte as letras", [(K.F(G.letras), 20)])],
                             ["As vogais são a, e, i, o, u.", "A letra b é uma consoante.", "A palavra uva tem duas vogais.", "Toda sílaba tem uma vogal.",
                              "A palavra pato tem duas consoantes.", "O ã de maçã é uma vogal."],
                             [("A letra m é uma vogal.", "M é consoante."), ("Existem sete vogais.", "São cinco vogais: a, e, i, o, u."),
                              ("A palavra sol tem duas vogais.", "Sol tem uma vogal: o."), ("A letra e é uma consoante.", "E é vogal."),
                              ("A palavra mala tem três letras.", "Mala tem quatro letras.")], "vogais e consoantes")),
            I("A", "silabas", "Sílabas", "Sílabas",
              "Separar palavras em sílabas, contar as sílabas e identificar a primeira e a última sílaba.",
              "separar as sílabas, contar quantas são e achar a primeira e a última",
              "Sílaba é cada pedacinho da palavra.", "Fale a palavra batendo palmas: cada palma é uma sílaba.",
              ["Fale a palavra devagar e bata uma palma a cada pedaço: ca-sa (2 palmas).", "Cada sílaba tem pelo menos uma vogal.",
               "A primeira sílaba é o primeiro pedaço; a última é o último."],
              [("Separe «janela».", ["Bata palmas: ja-ne-la."], "ja-ne-la (3 sílabas)"), ("Qual é a primeira sílaba de «macaco»?", ["ma-ca-co."], "ma")],
              [("Separar letra por letra.", "Sílaba é um pedaço que se fala de uma vez, não cada letra."),
               ("Deixar uma sílaba sem vogal.", "Toda sílaba tem vogal: pa-to, e não p-ato.")],
              [("Como contar sílabas?", "Fale a palavra batendo uma palma para cada pedaço."), ("Uma sílaba pode ter uma letra só?", "Pode: a-mi-go tem a primeira sílaba «a».")],
              lambda K: std5(K, [("Separe as sílabas", [(K.F(G.silabas, "div", S1), 20)]), ("Conte as sílabas", [(K.F(G.silabas, "num", S1), 20)]),
                                 ("Primeira e última sílaba", [(K.F(G.silabas, "first", S1), 10), (K.F(G.silabas, "last", S1), 10)])],
                             ["A palavra bola tem duas sílabas.", "Toda sílaba tem uma vogal.", "Na palavra macaco, a primeira sílaba é ma.",
                              "A palavra janela tem três sílabas.", "Podemos contar as sílabas batendo palmas.", "A última sílaba de sapato é to."],
                             [("A palavra gato tem quatro sílabas.", "Gato tem duas: ga-to."), ("Sílaba é o mesmo que letra.", "Sílaba é um pedaço da palavra, com uma ou mais letras."),
                              ("A primeira sílaba de casa é sa.", "A primeira é ca: ca-sa."), ("A palavra tomate tem duas sílabas.", "Tem três: to-ma-te."),
                              ("Existe sílaba sem vogal.", "Em português toda sílaba tem vogal.")], "as sílabas",
                             mix=[(K.F(G.silabas, "div", S1), 7), (K.F(G.silabas, "num", S1), 7), (K.F(G.silabas, "last", S1), 6)])),
            I("O", "rimas", "Rimas", "Rimas",
              "Perceber palavras que terminam com o mesmo som (rimas) em cantigas, parlendas e poemas.",
              "palavras que rimam, a que não rima e versos para completar",
              "Rimas: o mesmo som no final.", "Gato e pato rimam; gato e bola não rimam.",
              ["Fale as duas palavras e escute o final de cada uma.", "Se o final soa igual, as palavras rimam: janela, panela, canela.",
               "Nos versos, a rima costuma aparecer no fim da linha."],
              [("Que palavra rima com «limão»?", ["Escute o final: li-mão… ão."], "balão")],
              [("Achar que palavras com a mesma primeira letra rimam.", "A rima está no final: bola e boca começam igual, mas não rimam."),
               ("Olhar só a última letra.", "Gato e bolo terminam em o, mas não rimam: escute o final inteiro (-ato, -olo).")],
              [("O que é rima?", "É a repetição do mesmo som no final das palavras."), ("Onde encontramos rimas?", "Em cantigas, parlendas, poemas e trava-línguas.")],
              lambda K: std5(K, [("Qual palavra rima?", [(K.F(G.rima_com), 20)]), ("Qual não rima?", [(K.F(G.nao_rima), 20)]),
                                 ("Complete a rima", [(K.F(verso), 20)])],
                             ["Gato e pato rimam.", "Janela e panela rimam.", "Rima é o som igual no final das palavras.", "Bola e escola rimam.",
                              "Muitas cantigas de roda têm rimas.", "Coração e balão rimam."],
                             [("Bola e boca rimam.", "Começam igual, mas o final é diferente: não rimam."), ("Mar e flor rimam.", "Mar termina em -ar e flor em -or."),
                              ("Rima é o som igual no começo das palavras.", "A rima está no final."), ("Dente e gato rimam.", "Não rimam: -ente e -ato."),
                              ("Só poemas têm rimas.", "Cantigas, parlendas e trava-línguas também têm.")], "as rimas",
                             mix=[(K.F(G.rima_com), 10), (K.F(G.nao_rima), 10)])),
            I("A", "letra-maiuscula", "Letra maiúscula", "Letra maiúscula",
              "Usar letra maiúscula no início de frases e de nomes próprios.",
              "quando usar letra maiúscula: começo da frase e nomes de pessoas, animais de estimação e lugares",
              "Frase e nome próprio: maiúscula.", "Ana, Recife e Brasil: nomes próprios. Gato, cidade e país: nomes comuns.",
              ["Toda frase começa com letra maiúscula.", "Nomes próprios (de pessoas, de animais de estimação, de cidades, estados, países e rios) começam com maiúscula.",
               "Nomes comuns, como gato, menina e cidade, ficam com letra minúscula no meio da frase."],
              [("Corrija: «ana mora em recife.»", ["Começo da frase: Ana.", "Recife é nome de cidade."], "Ana mora em Recife.")],
              [("Escrever o nome da cidade com minúscula.", "Nome de lugar é nome próprio: Belém, Bahia, Brasil."),
               ("Colocar maiúscula no meio da palavra ou em palavras comuns.", "Só a primeira letra da frase e dos nomes próprios é maiúscula.")],
              [("O nome do meu cachorro leva maiúscula?", "Sim. O nome de um animal de estimação é nome próprio: Rex, Mimi."),
               ("E os dias da semana?", "Em português, os dias da semana e os meses são escritos com letra minúscula: segunda-feira, maio.")],
              lambda K: std5(K, [("Frase correta", [(K.F(maiusc), 20)]), ("Onde vai a maiúscula?", [(K.F(qual_maiusc), 20)]),
                                 ("Nome próprio ou comum?", [(K.G2({"um nome próprio": PROPRIOS, "um nome comum": COMUNS},
                                                                    "Qual destas palavras é {g}?", "Qual destas palavras NÃO é {g}?", "{x} é {g}."), 20)])],
                             ["Toda frase começa com letra maiúscula.", "Nomes de pessoas começam com letra maiúscula.", "Recife começa com letra maiúscula.",
                              "Cachorro é um nome comum.", "O nome do país, Brasil, começa com maiúscula.", "Os meses do ano são escritos com letra minúscula."],
                             [("Nome de cidade se escreve com letra minúscula.", "Nome de cidade é nome próprio: maiúscula."),
                              ("Toda palavra da frase começa com maiúscula.", "Só a primeira palavra e os nomes próprios."),
                              ("Gato é um nome próprio.", "Gato é nome comum; Mimi, o nome da gata, é próprio."),
                              ("O nome Ana se escreve ana.", "Escreve-se Ana, com maiúscula."), ("A frase pode começar com letra minúscula.", "A frase começa com maiúscula.")],
                             "a letra maiúscula")),
            I("A", "palavras-e-frases", "Palavras e frases", "Palavras e frases",
              "Reconhecer a palavra como unidade, deixar espaço entre as palavras e organizar palavras em frases com sentido.",
              "contar as palavras de uma frase, deixar espaços e colocar as palavras em ordem",
              "Frase: palavras que fazem sentido.", "Entre uma palavra e outra deixamos um espaço; no fim, um ponto.",
              ["A frase começa com letra maiúscula e termina com um sinal, como o ponto.", "Entre as palavras deixamos um espaço.",
               "As palavras precisam estar numa ordem que faça sentido."],
              [("Organize: gato / o / leite / bebe", ["Quem? O gato.", "O que faz? Bebe leite."], "O gato bebe leite.")],
              [("Juntar duas palavras: «Omenino».", "Deixe um espaço: O menino."), ("Separar uma palavra no meio: «bo la».", "A palavra fica inteira: bola.")],
              [("O que é uma frase?", "É uma palavra ou um conjunto de palavras que comunica uma ideia."), ("Como contar as palavras?", "Conte os pedaços separados por espaços.")],
              lambda K: std5(K, [("Conte as palavras", [(K.F(conta_palavras), 20)]), ("Espaços entre as palavras", [(K.F(espacos), 20)]),
                                 ("Organize a frase", [(K.F(ordenar), 20)])],
                             ["Entre uma palavra e outra deixamos um espaço.", "A frase começa com letra maiúscula.", "A frase precisa ter sentido.",
                              "A frase O gato bebe leite tem quatro palavras.", "No fim da frase usamos um sinal, como o ponto.", "Bola é uma palavra só."],
                             [("Podemos juntar todas as palavras sem espaço.", "Entre as palavras deixamos espaço."), ("A frase termina com letra maiúscula.", "Ela começa com maiúscula."),
                              ("A ordem das palavras não importa.", "A ordem muda o sentido e precisa fazer sentido."),
                              ("A frase O sol está quente tem três palavras.", "Tem quatro: O / sol / está / quente."),
                              ("Toda frase tem só uma palavra.", "A frase pode ter uma ou muitas palavras.")], "as frases")),
            I("L", "textos-do-dia-a-dia", "Textos do dia a dia", "Textos do dia a dia",
              "Reconhecer a finalidade de textos do cotidiano: listas, bilhetes, convites, receitas, cantigas, parlendas, trava-línguas e adivinhas.",
              "para que servem listas, bilhetes, convites, receitas, cantigas, parlendas, trava-línguas e adivinhas",
              "Cada texto tem uma função.", "A receita ensina, o convite chama, o bilhete dá um recado, a adivinha desafia.",
              ["Pergunte: para que este texto foi escrito?", "Olhe a forma: lista tem itens um embaixo do outro; receita tem ingredientes e modo de fazer.",
               "Parlendas, cantigas e trava-línguas são textos para brincar com as palavras."],
              [("«O que é, o que é? Tem dentes, mas não morde.» Que texto é?", ["Começa com «O que é, o que é?» e pede uma resposta."], "Uma adivinha.")],
              [("Confundir bilhete com convite.", "O convite chama para um evento (dia, hora, lugar); o bilhete dá um recado rápido."),
               ("Confundir parlenda com trava-língua.", "O trava-língua é difícil de falar depressa; a parlenda tem ritmo e rima para brincar.")],
              [("O que é uma parlenda?", "Um texto curto com ritmo e rima, usado em brincadeiras, como «Um, dois, feijão com arroz»."),
               ("O que um convite precisa ter?", "O que vai acontecer, o dia, a hora e o local.")],
              lambda K: std5(K, [("Para que serve?", GENEROS1, "Para que serve {k}?", "Que texto serve para {v}?", dict(fe="{k} serve para {v}")),
                                 ("Que texto é este?", EXEMPLOS1, "Que tipo de texto é este? {k}", "Qual destes trechos é {v}?", dict(match=False, fe="{k} → {v}")),
                                 ("Texto e função", GENEROS1, "Qual é a função de {k}?", "Qual texto usamos para {v}?", dict(fe="{k} serve para {v}"))],
                             ["A receita ensina a preparar uma comida.", "O convite diz o dia, a hora e o local do evento.", "A lista de compras ajuda a lembrar o que comprar.",
                              "O bilhete é um recado curto.", "A adivinha desafia alguém a descobrir uma resposta.", "O trava-língua é difícil de falar depressa."],
                             [("A receita serve para avisar sobre um perigo.", "Quem avisa sobre perigo é a placa de aviso."),
                              ("O convite não precisa dizer o local.", "O convite diz o local, o dia e a hora."),
                              ("A parlenda é uma notícia de jornal.", "A parlenda é um texto para brincar, com ritmo e rima."),
                              ("O rótulo ensina uma brincadeira.", "O rótulo informa o nome, os ingredientes e a validade do produto."),
                              ("O calendário serve para dar recados.", "O calendário mostra os dias e os meses.")], "os textos do dia a dia")),
        ]
    return [
        I("A", "ordem-alfabetica", "Ordem alfabética", "Ordem alfabética",
          "Usar a ordem alfabética para organizar palavras e procurá-las no dicionário, observando a primeira e a segunda letra.",
          "ordenar palavras pela primeira e pela segunda letra e achar a palavra que vem primeiro ou por último",
          "Compare letra por letra.", "Se a primeira letra é igual, olhe a segunda: bala vem antes de bico.",
          ["Compare a primeira letra de cada palavra.", "Se a primeira letra for igual, compare a segunda; se ainda for igual, a terceira.",
           "O dicionário e as listas de chamada usam a ordem alfabética."],
          [("Coloque em ordem: pipa, pato, pote.", ["Todas começam com p.", "Segunda letra: a, i, o."], "pato, pipa, pote")],
          [("Olhar só a primeira letra quando ela se repete.", "Quando a primeira letra é igual, compare a segunda."),
           ("Considerar o acento ao ordenar.", "O acento não muda a ordem: ônibus fica entre os nomes com o.")],
          [("Para que serve a ordem alfabética?", "Para organizar listas e encontrar palavras rapidamente, como no dicionário."),
           ("E se as palavras forem iguais no começo?", "Compare letra por letra até achar uma diferente.")],
          lambda K: std5(K, [("Primeira letra", [(K.F(G.ordem), 20)]), ("Segunda letra", [(K.F(G.ordem2), 20)]),
                             ("Letras vizinhas", [(K.F(G.letra), 10), (K.F(G.entre), 10)])],
                         ["Na ordem alfabética, abacaxi vem antes de banana.", "Quando a primeira letra é igual, olhamos a segunda.", "O dicionário segue a ordem alfabética.",
                          "Bala vem antes de bico.", "A lista de chamada costuma estar em ordem alfabética.", "Gato vem antes de girafa."],
                         [("Sapo vem antes de macaco.", "M vem antes de s: macaco vem primeiro."), ("Se a primeira letra é igual, a ordem não importa.", "Comparamos a segunda letra."),
                          ("Pote vem antes de pato.", "Pato vem antes: a vem antes de o."), ("O dicionário não segue a ordem alfabética.", "O dicionário segue a ordem alfabética."),
                          ("Zebra vem antes de uva.", "U vem antes de z.")], "a ordem alfabética")),
        I("A", "silabas", "Sílabas", "Sílabas",
          "Separar palavras em sílabas, inclusive com dígrafos e encontros de letras, e classificá-las pelo número de sílabas.",
          "separação de sílabas, número de sílabas, monossílabas, dissílabas, trissílabas e polissílabas",
          "Toda sílaba tem uma vogal.", "Rr e ss se separam (car-ro, pás-sa-ro); ch, lh e nh ficam juntos (cha-ve, fi-lho).",
          ["Fale a palavra devagar, batendo palmas.", "As letras rr e ss ficam em sílabas diferentes: car-ro, mas-sa.",
           "Ch, lh, nh, qu e gu ficam juntos na mesma sílaba: cha-ve, ni-nho.", "Pelo número de sílabas: monossílaba (1), dissílaba (2), trissílaba (3), polissílaba (4 ou mais)."],
          [("Separe «cachorro».", ["ca-chor-ro: o ch fica junto e o rr se separa."], "ca-chor-ro"), ("Quantas sílabas tem «borboleta»?", ["bor-bo-le-ta."], "4: polissílaba")],
          [("Juntar o rr na mesma sílaba.", "Car-ro: um r em cada sílaba."), ("Separar o ch, o lh ou o nh.", "Eles formam um só som: fi-lho, ga-li-nha.")],
          [("O que é uma palavra trissílaba?", "Uma palavra com três sílabas, como ja-ne-la."), ("O ditongo se separa?", "Não: cai-xa, pei-xe — as vogais ficam juntas.")],
          lambda K: std5(K, [("Separe as sílabas", [(K.F(G.silabas, "div"), 20)]), ("Conte as sílabas", [(K.F(G.silabas, "num"), 20)]),
                             ("Monossílaba, dissílaba…", [(K.F(G.silabas, "nome"), 20)])],
                         ["Carro se separa car-ro.", "Chave se separa cha-ve.", "Borboleta é polissílaba.", "Pão é monossílaba.", "Janela é trissílaba.", "Filho se separa fi-lho."],
                         [("Carro se separa ca-rro.", "O rr se separa: car-ro."), ("Ninho se separa nin-ho.", "O nh fica junto: ni-nho."),
                          ("Bola é trissílaba.", "Bola tem duas sílabas: é dissílaba."), ("Pássaro tem duas sílabas.", "Tem três: pás-sa-ro."),
                          ("Polissílaba tem duas sílabas.", "Polissílaba tem quatro ou mais.")], "as sílabas")),
        I("A", "digrafos", "Dígrafos", "Dígrafos",
          "Reconhecer e escrever palavras com dígrafos (ch, lh, nh, rr, ss, qu, gu, sc) e diferenciar ch e x.",
          "o que é dígrafo, como completar palavras com lh, nh, ch e x e como achá-lo nas palavras",
          "Dígrafo: duas letras, um só som.", "Ch, lh, nh, rr, ss, qu, gu e sc são dígrafos.",
          ["Quando duas letras juntas fazem um único som, temos um dígrafo: ch de chuva.", "Lh soa como em filho; nh, como em ninho.",
           "O som de ch às vezes é escrito com x (peixe, caixa): é preciso memorizar ou consultar o dicionário."],
          [("Complete: abe__a", ["Fale: abelha.", "Som de lh."], "lh"), ("Qual é o dígrafo de «queijo»?", ["Qu: o u não soa."], "qu")],
          [("Escrever «filio» em vez de filho.", "O som lh se escreve com l e h."), ("Trocar ch por x sem conferir.", "Chuva, mas peixe: consulte o dicionário.")],
          [("Todo encontro de duas letras é dígrafo?", "Não. Só quando as duas letras fazem um único som. Em «prato», o p e o r soam os dois."),
           ("Qu é sempre dígrafo?", "Quando o u não é pronunciado, como em queijo e quilo.")],
          lambda K: std5(K, [("Complete a palavra", [(K.F(dig_lacuna), 20)]), ("Qual é o dígrafo?", [(K.F(qual_dig), 20)]),
                             ("Tem dígrafo?", [(K.G2({"uma palavra com dígrafo": sorted(DIGR), "uma palavra sem dígrafo": SEM_DIG},
                                                     "Qual destas é {g}?", "Qual destas NÃO é {g}?", "{x} é {g}."), 20)])],
                         ["Em chuva, ch é um dígrafo.", "Filho tem o dígrafo lh.", "Em carro, rr é um dígrafo.", "Ninho se escreve com nh.",
                          "Peixe se escreve com x.", "Em queijo, o u não é pronunciado."],
                         [("Bola tem dígrafo.", "Bola não tem dígrafo."), ("Filho se escreve com li: filio.", "Escreve-se filho, com lh."),
                          ("Chuva se escreve com x.", "Chuva se escreve com ch."), ("Dígrafo são duas letras com dois sons.", "Dígrafo são duas letras com um só som."),
                          ("Galinha tem o dígrafo lh.", "Galinha tem nh.")], "os dígrafos")),
        I("A", "m-antes-de-p-e-b", "M antes de p e b", "M antes de p e b",
          "Escrever corretamente palavras com m antes de p e b e com n antes das demais consoantes.",
          "quando usar m e quando usar n no meio das palavras",
          "Antes de p e b, use m.", "Campo, samba, tempo. Antes das outras consoantes, use n: canto, ponte.",
          ["Olhe a letra que vem depois do som nasal.", "Se for p ou b, escreva m: lâmpada, bombom.", "Se for outra consoante, escreva n: dente, manga, cinto."],
          [("Complete: ca__po", ["Depois vem p.", "Antes de p, m."], "campo")],
          [("Escrever «canpo».", "Antes de p, sempre m: campo."), ("Escrever «demte».", "Antes de t usa-se n: dente.")],
          [("Existe exceção?", "Na língua portuguesa, antes de p e b sempre se escreve m."), ("E no fim da palavra?", "No fim, o som nasal costuma ser m: bombom, jardim, nuvem.")],
          lambda K: std5(K, [("Certo ou errado?", [(K.F(mn), 20)]), ("M antes de p e b", [(K.F(antes_pb), 12)] + [(K.F(mn), 8)]),
                             ("Palavras com m ou n", [(K.G2({"escrita com m": M_B, "escrita com n": N_X}, "Qual destas palavras é {g} antes da consoante?",
                                                            "Qual destas palavras NÃO é {g} antes da consoante?", "{x} é {g}."), 20)])],
                         ["Campo se escreve com m.", "Antes de p e b usamos m.", "Ponte se escreve com n.", "Lâmpada tem m antes de p.", "Bombom se escreve com m.", "Dente se escreve com n."],
                         [("Tempo se escreve tenpo.", "Escreve-se tempo."), ("Antes de t usamos m.", "Antes de t usamos n: canto."),
                          ("Samba se escreve sanba.", "Antes de b, m: samba."), ("Mundo se escreve mumdo.", "Antes de d, n: mundo."),
                          ("Antes de b usamos n.", "Antes de b usamos m.")], "o uso de m e n",
                         mix=[(K.F(mn), 20)])),
        I("A", "pontuacao", "Pontuação", "Pontuação",
          "Usar ponto final, ponto de interrogação e ponto de exclamação de acordo com a intenção da frase e conhecer outros sinais de pontuação.",
          "qual sinal usar no fim da frase e para que servem vírgula, dois-pontos e travessão",
          "O sinal final mostra a intenção.", "Ponto final informa, interrogação pergunta, exclamação mostra emoção.",
          ["Se a frase conta algo, termine com ponto final.", "Se faz uma pergunta, use ponto de interrogação.", "Se mostra surpresa, alegria ou susto, use ponto de exclamação."],
          [("Que sinal completa: «Onde você mora»?", ["É uma pergunta."], "o ponto de interrogação (?)")],
          [("Esquecer o ponto de interrogação nas perguntas.", "Pergunta termina com ponto de interrogação."), ("Usar exclamação em toda frase.", "Use o ponto de exclamação só para mostrar emoção.")],
          [("Para que serve a vírgula?", "Para separar palavras de uma lista e fazer pequenas pausas."), ("E o travessão?", "Indica a fala de um personagem nos diálogos.")],
          lambda K: std5(K, [("Que sinal completa?", [(K.F(pont), 20)]), ("Tipo de frase", [(K.F(tipo_frase), 20)]),
                             ("Para que serve o sinal?", [("ponto final", "terminar uma frase que informa"), ("ponto de interrogação", "fazer uma pergunta"),
                                                          ("ponto de exclamação", "mostrar emoção, como surpresa ou alegria"), ("vírgula", "separar itens de uma lista"),
                                                          ("dois-pontos", "anunciar uma fala ou uma lista"), ("travessão", "indicar a fala de um personagem"),
                                                          ("reticências", "mostrar que a fala foi interrompida ou ficou em suspenso"),
                                                          ("aspas", "destacar uma palavra ou reproduzir uma fala")],
                              "Para que serve {k}?", "Que sinal usamos para {v}?", dict(fe="{k}: serve para {v}"))],
                         ["Uma pergunta termina com ponto de interrogação.", "O ponto final termina frases que informam.", "O travessão indica a fala de um personagem.",
                          "Que dia lindo! termina com ponto de exclamação.", "A vírgula separa itens de uma lista.", "Os dois-pontos podem anunciar uma fala."],
                         [("Perguntas terminam com ponto final.", "Perguntas terminam com ponto de interrogação."), ("O ponto de exclamação serve para perguntar.", "Ele mostra emoção."),
                          ("O travessão separa itens de uma lista.", "Quem separa itens é a vírgula."), ("Toda frase termina com vírgula.", "A vírgula não termina frases."),
                          ("Que susto! termina com ponto final.", "Termina com ponto de exclamação.")], "a pontuação")),
        I("A", "masculino-feminino-singular-e-plural", "Masculino, feminino, plural", "Gênero e número",
          "Reconhecer masculino e feminino, singular e plural dos substantivos e usar o artigo adequado.",
          "feminino e masculino das palavras, singular e plural e o artigo o ou a",
          "O, os: masculino. A, as: feminino.", "Singular é um só; plural é mais de um: a casa, as casas.",
          ["Use o artigo para descobrir o gênero: o livro (masculino), a mesa (feminino).", "Muitas palavras mudam o final: menino → menina.",
           "Outras mudam por inteiro: pai → mãe, boi → vaca.", "No plural, geralmente acrescentamos s ou es: casa → casas, flor → flores."],
          [("Qual é o feminino de «galo»?", ["Muda a palavra: galinha."], "galinha"), ("Plural de «pão»?", ["Pão → pães."], "pães")],
          [("Dizer «a cavala» como feminino de cavalo.", "O feminino de cavalo é égua."), ("Escrever «flors».", "Palavras terminadas em r ganham es: flores.")],
          [("Toda palavra terminada em a é feminina?", "Não: o mapa, o dia, o sofá são masculinos."), ("Lápis tem plural?", "Tem, mas não muda: o lápis, os lápis.")],
          lambda K: std5(K, [("Masculino e feminino", FEM, "Qual é o feminino de {k}?", "Qual é o masculino de {v}?", dict(fe="{k} → {v}")),
                             ("Singular e plural", PLU1, "Qual é o plural de {k}?", "Qual é o singular de {v}?", dict(fe="{k} → {v}")),
                             ("O ou a?", [(K.G2({"masculina (usamos o)": MASC, "feminina (usamos a)": FEMI}, "Qual destas palavras é {g}?",
                                                 "Qual destas palavras NÃO é {g}?", "{x} é {g}."), 20)])],
                         ["O feminino de rei é rainha.", "O plural de flor é flores.", "Lápis não muda no plural.", "Mapa é uma palavra masculina: o mapa.",
                          "O feminino de boi é vaca.", "O plural de pão é pães."],
                         [("O feminino de cavalo é cavala.", "É égua."), ("O plural de casa é casaes.", "É casas."), ("Dia é uma palavra feminina.", "Dizemos o dia: é masculina."),
                          ("O plural de limão é limãos.", "É limões."), ("O feminino de pai é paia.", "É mãe.")], "o gênero e o número das palavras")),
        I("A", "sinonimos-e-antonimos", "Sinônimos e antônimos", "Sinônimos e antônimos",
          "Reconhecer palavras de sentido parecido (sinônimos) e de sentido oposto (antônimos).",
          "palavras de sentido parecido e de sentido contrário",
          "Sinônimo: parecido. Antônimo: oposto.", "Bonito e lindo são sinônimos; alto e baixo são antônimos.",
          ["Pergunte: posso trocar uma palavra pela outra sem mudar a ideia? Então são sinônimos.", "Se a palavra diz o contrário, é antônimo: quente e frio.",
           "Leia a frase inteira para escolher a palavra que combina."],
          [("Antônimo de «cheio»?", ["O contrário de cheio."], "vazio")],
          [("Confundir sinônimo com antônimo.", "Sinônimo = parecido; antônimo = oposto."), ("Escolher uma palavra só porque é parecida na escrita.", "Pense no sentido, não nas letras.")],
          [("Para que servem os sinônimos?", "Para não repetir a mesma palavra muitas vezes no texto."), ("Toda palavra tem antônimo?", "Não. Mesa, por exemplo, não tem antônimo.")],
          lambda K: std5(K, [("Sinônimos", SINON, "Qual é o sinônimo de {k}?", "Qual palavra tem sentido parecido com {v}?", dict(fe="{k} e {v} são sinônimos")),
                             ("Antônimos", ANTON, "Qual é o antônimo de {k}?", "Qual é o contrário de {v}?", dict(fe="{k} e {v} são antônimos")),
                             ("Sinônimo ou antônimo?", [(K.F(sin_ou_ant), 20)])],
                         ["Bonito e lindo são sinônimos.", "Alto e baixo são antônimos.", "O antônimo de abrir é fechar.", "Feliz e alegre são sinônimos.",
                          "Sinônimos ajudam a não repetir palavras.", "O contrário de perto é longe."],
                         [("Quente e frio são sinônimos.", "São antônimos."), ("O antônimo de grande é enorme.", "Enorme é sinônimo; o antônimo é pequeno."),
                          ("Sinônimos têm sentidos opostos.", "Sinônimos têm sentidos parecidos."), ("Começar e iniciar são antônimos.", "São sinônimos."),
                          ("O antônimo de dia é tarde.", "O antônimo de dia é noite.")], "sinônimos e antônimos")),
        I("L", "generos-textuais", "Gêneros textuais", "Gêneros textuais",
          "Reconhecer a estrutura e a finalidade de bilhetes, cartas, convites, receitas, notícias, fábulas, contos de fadas, poemas e histórias em quadrinhos.",
          "como é e para que serve cada tipo de texto: bilhete, carta, receita, fábula, notícia, poema e outros",
          "Cada gênero tem forma e função próprias.", "A receita tem ingredientes; a fábula tem moral; o poema tem versos.",
          ["Observe a forma do texto: versos, balões, lista de ingredientes, data e assinatura…", "Pergunte para que o texto serve: ensinar, informar, divertir, convencer.",
           "Algumas expressões são pistas: «Era uma vez» (conto de fadas), «Moral» (fábula)."],
          [("«Querida vovó, estou com saudades…» Que texto é?", ["Saudação a alguém.", "Mensagem pessoal."], "Uma carta.")],
          [("Confundir fábula com conto de fadas.", "A fábula tem animais e uma moral; o conto de fadas tem magia, fadas e bruxas."),
           ("Achar que notícia é inventada.", "A notícia conta um fato real.")],
          [("O que tem uma carta?", "Local e data, saudação, mensagem, despedida e assinatura."), ("O que é a moral da fábula?", "É o ensinamento que a história deixa.")],
          lambda K: std5(K, [("Como é o texto?", GENEROS2, "Como é {k}?", "Que texto é assim: {v}?", dict(fe="{k}: {v}")),
                             ("Pistas no texto", PISTA2, "Este trecho é de que tipo de texto? {k}", "Qual destes trechos é de {v}?", dict(match=False, fe="{k} → {v}")),
                             ("Qual é o gênero?", GENEROS2, "Que características tem {k}?", "Qual gênero tem estas características: {v}?", dict(fe="{k}: {v}"))],
                         ["A fábula termina com uma moral.", "A receita tem ingredientes e modo de preparo.", "O poema é escrito em versos.",
                          "A notícia conta um fato real.", "A história em quadrinhos tem balões de fala.", "A carta termina com despedida e assinatura."],
                         [("O conto de fadas sempre termina com uma moral.", "Quem tem moral é a fábula."), ("A notícia conta fatos inventados.", "A notícia conta fatos reais."),
                          ("O poema não tem versos.", "O poema é escrito em versos."), ("O convite não diz a hora.", "O convite diz o dia, a hora e o local."),
                          ("A receita começa com «Era uma vez».", "Era uma vez é típico do conto de fadas.")], "os gêneros textuais")),
    ]


S1 = ["casa", "bola", "mesa", "gato", "caderno", "boneca", "janela", "escola", "menino", "amigo", "café", "jacaré", "sofá", "tatu", "urubu",
      "sapo", "boca", "pato", "mala", "dado", "vaca", "faca", "pipa", "bolo", "suco", "tomate", "macaco", "cavalo", "lua", "peteca", "abacate",
      "banana", "pipoca", "girafa", "formiga", "galinha", "abelha", "picolé", "vovó", "sacola"]
S1 = [w for w in S1 if w in G.L.SILAB]


def sin_ou_ant(R):
    if R.random() < 0.5:
        a, b = R.choice(SINON)
        ans = "sinônimos"
    else:
        a, b = R.choice(ANTON)
        ans = "antônimos"
    return it("As palavras %s e %s são:" % (g(a), g(b)), ans, [x for x in ("sinônimos", "antônimos", "rimas", "nomes próprios") if x != ans],
              "%s e %s têm sentido %s: são %s." % (g(a), g(b), "parecido" if ans == "sinônimos" else "oposto", ans))
