# -*- coding: utf-8 -*-
"""Língua Portuguesa 3º, 4º e 5º ano（anos iniciais）。"""
from br_por import I, std5
from br_sci import it, gq
import br_por_gen as G
import br_por_lex as L
import br_pp1 as P1

g = gq

# ------------------------------------------------------------ ortografia (3º)
RRW = [("cachorro", ["cachoro", "caxorro", "cachorru"], "Som forte de r entre vogais: rr."), ("terra", ["tera", "tierra", "terrá"], "Ter-ra: som forte entre vogais, rr."),
       ("barriga", ["bariga", "barigga", "barrigua"], "Bar-ri-ga: rr."), ("garrafa", ["garafa", "garrafá", "garraffa"], "Gar-ra-fa: rr."),
       ("burro", ["buro", "burru", "bhurro"], "Bur-ro: rr."), ("corrida", ["corida", "corrrida", "coridda"], "Cor-ri-da: rr."),
       ("cigarra", ["cigara", "sigarra", "cigarrra"], "Ci-gar-ra: rr."), ("serrote", ["serote", "cerrote", "serrotte"], "Ser-ro-te: rr."),
       ("rato", ["rrato", "ratto", "hrato"], "No começo da palavra, o r já tem som forte: um r só."),
       ("rua", ["rrua", "hrua", "ruá"], "No começo da palavra, um r só."), ("honra", ["honrra", "onra", "honrá"], "Depois de n, o r tem som forte com uma letra só."),
       ("genro", ["genrro", "jenro", "genru"], "Depois de n, um r só."), ("arara", ["arrara", "ararra", "harara"], "Som fraco entre vogais: um r."),
       ("girafa", ["girrafa", "jirafa", "gyrafa"], "Gi-ra-fa: som fraco, um r."), ("parede", ["parrede", "paredi", "parêde"], "Pa-re-de: som fraco, um r."),
       ("coruja", ["corruja", "korruja", "corujja"], "Co-ru-ja: som fraco, um r."), ("Israel", ["Isrrael", "Izrael", "Israél"], "Depois de s, o r forte se escreve com uma letra só.")]
SSW = [("pássaro", ["páçaro", "pásaro", "pássáro"], "Som de s entre vogais: ss."), ("osso", ["oço", "oso", "ósso"], "Os-so: ss."),
       ("massa", ["maçça", "massá", "masa"], "Mas-sa: ss."), ("assado", ["açado", "asado", "asssado"], "As-sa-do: ss."),
       ("pêssego", ["pêcego", "pêsego", "pésego"], "Pês-se-go: ss."), ("maçã", ["massã", "maçam", "masã"], "Ma-çã: ç antes de a."),
       ("cabeça", ["cabessa", "cabesa", "cabeca"], "Ca-be-ça: ç."), ("palhaço", ["palhasso", "palhaso", "paliaço"], "Pa-lha-ço: ç."),
       ("açúcar", ["assúcar", "açucar", "asúcar"], "A-çú-car: ç e acento no u."), ("cenoura", ["senoura", "çenoura", "cenora"], "Ce-nou-ra: c antes de e, sem cedilha."),
       ("cidade", ["sidade", "çidade", "cidadi"], "Ci-da-de: c antes de i, sem cedilha."), ("cebola", ["sebola", "çebola", "cebôla"], "Ce-bo-la: c antes de e."),
       ("casa", ["caza", "kasa", "casá"], "Entre vogais, o s tem som de z: ca-sa."), ("mesa", ["meza", "messa", "mêsa"], "Me-sa: s com som de z."),
       ("camisa", ["camiza", "camissa", "kamisa"], "Ca-mi-sa: s com som de z."), ("doce", ["dosse", "doçe", "dossi"], "Do-ce: c antes de e."),
       ("moça", ["mossa", "mosa", "moçá"], "Mo-ça: ç antes de a."), ("vassoura", ["vasoura", "vaçoura", "vassora"], "Vas-sou-ra: ss."),
       ("passeio", ["paceio", "paseio", "passeiu"], "Pas-sei-o: ss.")]
SOM = {"o dígrafo rr": ["carro", "terra", "burro", "cachorro", "ferro", "barriga", "garrafa", "serra", "jarra", "corrida"],
       "um r com som fraco entre vogais": ["caro", "pera", "arara", "careta", "hora", "coruja", "girafa", "parede", "barata", "cadeira"],
       "o dígrafo ss": ["pássaro", "osso", "massa", "assado", "pêssego", "passeio", "missa", "tosse", "vassoura", "assobio"],
       "a letra ç": ["maçã", "laço", "cabeça", "poço", "açúcar", "caçula", "palhaço", "moça", "abraço", "almoço"]}

COLET = [("lobos", "alcateia"), ("peixes", "cardume"), ("abelhas", "enxame"), ("ovelhas", "rebanho"), ("cães", "matilha"), ("elefantes", "manada"),
         ("pássaros", "revoada"), ("estrelas", "constelação"), ("ilhas", "arquipélago"), ("livros", "biblioteca"), ("palavras", "vocabulário"),
         ("pessoas", "multidão"), ("navios", "frota"), ("músicos", "orquestra"), ("uvas", "cacho"), ("atores de uma peça ou filme", "elenco"),
         ("montanhas", "cordilheira"), ("árvores frutíferas", "pomar"), ("flores", "buquê"), ("fotografias", "álbum"), ("soldados", "exército"),
         ("alunos", "turma"), ("aviões", "esquadrilha"), ("chaves", "molho"), ("quadros", "pinacoteca")]
CLS3 = {"um substantivo": ["menino", "escola", "alegria", "cidade", "cachorro", "mesa", "amizade", "rio", "Brasil", "lápis", "sol", "flor"],
        "um adjetivo": ["bonito", "alto", "alegre", "azul", "pequeno", "feliz", "gostoso", "corajoso", "frio", "rápido", "novo", "macio"],
        "um verbo": ["correr", "pular", "cantar", "comer", "dormir", "estudar", "brincar", "escrever", "abrir", "ler", "nadar", "sorrir"]}
PROPRIO3 = ["Ana", "Brasil", "Recife", "Pedro", "Amazonas", "Bahia", "Lucas", "Portugal", "Rex", "Paraná", "Natal", "Júlia", "Belo Horizonte", "Saturno"]
COMUM3 = ["cachorro", "cidade", "menina", "rio", "país", "escola", "gato", "praia", "planeta", "estado", "árvore", "montanha", "planta", "vizinho"]

PATRIOS = [("na Bahia", "baiano"), ("em Pernambuco", "pernambucano"), ("em Minas Gerais", "mineiro"), ("no Paraná", "paranaense"), ("no Ceará", "cearense"),
           ("no Amazonas", "amazonense"), ("no Pará", "paraense"), ("em Goiás", "goiano"), ("no Maranhão", "maranhense"), ("no Piauí", "piauiense"),
           ("em Santa Catarina", "catarinense"), ("em Sergipe", "sergipano"), ("em Alagoas", "alagoano"), ("na Paraíba", "paraibano"),
           ("no Espírito Santo", "capixaba"), ("no Rio Grande do Sul", "gaúcho"), ("no Tocantins", "tocantinense"), ("em Roraima", "roraimense"),
           ("no Amapá", "amapaense"), ("em Rondônia", "rondoniense"), ("em Mato Grosso", "mato-grossense")]
NP = [("O menino", "m", "s"), ("A menina", "f", "s"), ("Os meninos", "m", "p"), ("As meninas", "f", "p"), ("O cachorro", "m", "s"),
      ("A gata", "f", "s"), ("Os pássaros", "m", "p"), ("As flores", "f", "p"), ("O quarto", "m", "s"), ("A sala", "f", "s"),
      ("Os sapatos", "m", "p"), ("As janelas", "f", "p")]
ADJ4 = ["cansado", "molhado", "quieto", "sujo", "limpo", "pronto", "escondido", "aberto", "fechado", "assustado"]
ADJ_OK = {"cansado": "mfp", "molhado": "x", "quieto": "x", "sujo": "x", "limpo": "x", "pronto": "x", "escondido": "x", "aberto": "x",
          "fechado": "x", "assustado": "x"}


def adj_forms(a):
    return {("m", "s"): a, ("f", "s"): a[:-1] + "a", ("m", "p"): a + "s", ("f", "p"): a[:-1] + "as"}


def conc_adj(R):
    np_, gg, nn = R.choice(NP)
    a = R.choice(ADJ4)
    if a in ("aberto", "fechado") and np_.split()[1] not in ("janelas", "sala", "quarto"):
        return None
    if a in ("cansado", "assustado", "quieto", "escondido") and np_.split()[1] in ("quarto", "sala", "sapatos", "janelas", "flores"):
        return None
    if a == "pronto" and np_.split()[1] not in ("quarto", "sala"):
        return None
    f = adj_forms(a)
    ans = f[(gg, nn)]
    v = "está" if nn == "s" else "estão"
    w = [x for k, x in f.items() if x != ans]
    return it("Complete com a forma certa do adjetivo %s: %s %s ____." % (g(a), np_, v), ans, w,
              "%s é %s e está no %s: %s %s %s." % (g(np_.split()[1]), "masculino" if gg == "m" else "feminino", "singular" if nn == "s" else "plural", np_, v, ans))


PRON = [("Pedro", "ele"), ("Ana", "ela"), ("Pedro e Lucas", "eles"), ("Ana e Júlia", "elas"), ("Ana e Pedro", "eles"), ("eu e meu irmão", "nós"),
        ("a professora", "ela"), ("o cachorro", "ele"), ("as meninas", "elas"), ("os meninos", "eles"), ("minha mãe e eu", "nós"),
        ("o pai de Bia", "ele"), ("a vovó", "ela"), ("as tartarugas", "elas"), ("os bombeiros", "eles"), ("eu e você", "nós"), ("o carteiro", "ele"),
        ("a turma toda e eu", "nós")]
PSUB = ["eu", "ele", "nós", "eles"]


def pron_sujeito(R):
    v = R.choice([x for x in G.COMPL if x not in ("poder",)])
    t = R.choice(["pres", "pps", "fpr"])
    p = R.choice([0, 2, 3, 5])
    f = L.form(v, t, p)
    if [L.form(v, t, q) for q in (0, 2, 3, 5)].count(f) > 1:
        return None
    ans = {0: "Eu", 2: "Ele", 3: "Nós", 5: "Eles"}[p]
    w = [x for x in ("Eu", "Ele", "Nós", "Eles") if x != ans]
    cue = {"pres": "todos os dias", "pps": "ontem", "fpr": "amanhã"}[t]
    return it("Complete com o pronome: ____ %s %s %s." % (f, G.COMPL[v], cue), ans, w,
              "A forma %s combina com %s." % (g(f), g(ans.lower())))


TNAME3 = {"pres": "presente", "pps": "passado", "fpr": "futuro"}


def tempo3(R):
    v = R.choice(list(G.COMPL))
    t = R.choice(["pres", "pps", "fpr"])
    p = R.choice([0, 2, 3, 5])
    f = L.form(v, t, p)
    if any(f in L.forms(v, tt) for tt in ("pres", "pps", "fpr") if tt != t):
        return None
    cue = {"pres": "Hoje", "pps": "Ontem", "fpr": "Amanhã"}[t]
    sj = {0: "eu", 2: G.subject(2, v), 3: "nós", 5: G.mid(G.subject(5, v))}[p]
    frase = "%s, %s %s %s." % (cue, sj, f, G.COMPL[v])
    ans = TNAME3[t]
    w = [x for x in ("presente", "passado", "futuro", "infinitivo") if x != ans]
    return it("Na frase %s, o verbo %s está em que tempo?" % (g(frase), g(f)), ans, w,
              "%s indica %s: o verbo está no %s." % (g(f), {"pres": "algo que acontece agora ou sempre", "pps": "algo que já aconteceu", "fpr": "algo que ainda vai acontecer"}[t], ans))


DIZER = [("perguntou", "fez uma pergunta"), ("respondeu", "deu uma resposta"), ("gritou", "falou muito alto"), ("sussurrou", "falou bem baixinho"),
         ("exclamou", "falou com emoção ou surpresa"), ("explicou", "esclareceu algo para que fosse entendido"), ("pediu", "fez um pedido"),
         ("contou", "narrou um fato"), ("reclamou", "mostrou que não gostou de algo"), ("concordou", "disse que estava de acordo"),
         ("avisou", "deu um aviso"), ("prometeu", "garantiu que faria algo")]
DIAL = [("Ana perguntou", "Você vem à festa?"), ("O menino respondeu", "Eu vou, sim."), ("A professora avisou", "A prova é amanhã."),
        ("Vovó disse", "O bolo está pronto!"), ("Pedro gritou", "Cuidado com o degrau!"), ("Júlia sussurrou", "O bebê está dormindo."),
        ("O guarda explicou", "A rua está fechada."), ("Lucas perguntou", "Onde está a minha bola?"), ("Mamãe pediu", "Arrume o seu quarto."),
        ("O pai respondeu", "Vamos sair às oito."), ("Clara exclamou", "Que surpresa boa!"), ("Rafael contou", "Hoje eu vi um tucano."),
        ("A menina reclamou", "Está muito quente aqui."), ("O vendedor disse", "Temos laranjas fresquinhas."), ("Bia prometeu", "Vou ajudar você.")]


def dialogo(R):
    n, f = R.choice(DIAL)
    good = "%s: — %s" % (n, f)
    bad = ["%s — %s" % (n, f), "%s: %s" % (n, f), "%s, — %s" % (n, f), "— %s: %s" % (n, f)]
    if R.random() < 0.5:
        b = R.choice(bad)
        ok = ["%s: — %s" % x for x in R.sample([x for x in DIAL if x[0] != n], 3)]
        return it("Qual fala está pontuada de forma errada?", b, ok,
                  "O certo é %s: dois-pontos depois do verbo que anuncia a fala e travessão antes da fala." % g(good))
    return it("Qual é o jeito certo de escrever a fala no diálogo?", good, R.sample(bad, 3),
              "Depois do verbo que anuncia a fala usamos dois-pontos; a fala do personagem começa com travessão.")


SINAIS_DIAL = [("o travessão", "indica o início da fala de um personagem"), ("os dois-pontos", "anunciam que alguém vai falar"),
               ("as aspas", "podem marcar uma fala ou uma citação dentro do texto"), ("o ponto de interrogação", "mostra que a fala é uma pergunta"),
               ("o ponto de exclamação", "mostra emoção na fala"), ("as reticências", "mostram que a fala foi interrompida ou ficou no ar"),
               ("a vírgula", "separa o nome da pessoa com quem se fala, como em «Pedro, venha cá»")]

FAB = [("A cigarra e a formiga", "É preciso trabalhar e se preparar para o futuro."), ("A lebre e a tartaruga", "Devagar e sempre se chega ao objetivo."),
       ("A raposa e as uvas", "É fácil desprezar o que não se consegue alcançar."), ("O leão e o rato", "Os pequenos também podem ajudar os grandes."),
       ("A galinha dos ovos de ouro", "Quem tudo quer tudo perde."), ("O pastor e o lobo", "Quem mente perde a confiança dos outros."),
       ("A raposa e a cegonha", "Não faça aos outros o que não quer que façam com você."), ("O corvo e a raposa", "Não confie em quem elogia só para ganhar algo."),
       ("A assembleia dos ratos", "Falar é fácil; difícil é fazer."), ("O cão e a sombra", "Não troque o certo pelo duvidoso."),
       ("A formiga e a pomba", "Uma boa ação é recompensada."), ("O lobo e o cordeiro", "Para quem quer fazer o mal, qualquer desculpa serve.")]
ELEM = [("os personagens", "quem participa da história"), ("o narrador", "quem conta a história"), ("o tempo", "quando a história acontece"),
        ("o espaço", "onde a história acontece"), ("o conflito", "o problema que movimenta a história"), ("o clímax", "o momento de maior tensão"),
        ("o desfecho", "como a história termina"), ("a moral", "o ensinamento da fábula")]
PERS_FC = {"um personagem de fábula": ["a cigarra", "a tartaruga", "o leão", "a cegonha", "o corvo", "a lebre", "a raposa", "a formiga", "o cordeiro"],
           "um personagem de conto de fadas": ["Cinderela", "Branca de Neve", "Rapunzel", "Chapeuzinho Vermelho", "a fada madrinha", "os sete anões",
                                               "João e Maria", "a Bela Adormecida", "o Pequeno Polegar"]}

# ------------------------------------------------------------ 4º ano
ACENTO = [(w, "proparoxítona (todas são acentuadas)") for w in ("lâmpada", "pássaro", "médico", "música", "árvore", "sábado", "fósforo", "máquina", "xícara", "matemática", "ônibus", "relâmpago")] + \
         [(w, "oxítona terminada em a, e, o ou em") for w in ("sofá", "café", "jacaré", "vovó", "avô", "maracujá", "você", "também", "armazém", "parabéns", "picolé", "paletó")] + \
         [(w, "monossílabo tônico terminado em a, e ou o") for w in ("pá", "pé", "pó", "chá", "mês", "três", "nó", "já", "só")] + \
         [(w, "paroxítona terminada em l, r, x, n, ps, i, us, um, ã ou ão") for w in ("fácil", "amável", "açúcar", "tórax", "hífen", "bíceps", "lápis", "táxi", "vírus", "ímã", "órfão", "álbum", "caráter")] + \
         [(w, "hiato com i ou u tônico") for w in ("saúde", "baú", "país", "saída", "juízo", "viúva", "egoísta", "proíbe")] + \
         [(w, "ditongo aberto éi, éu ou ói no fim da palavra") for w in ("papéis", "anéis", "chapéu", "céu", "herói", "troféu", "dói", "lençóis")]
RULES4 = ["proparoxítona (todas são acentuadas)", "oxítona terminada em a, e, o ou em", "monossílabo tônico terminado em a, e ou o",
          "paroxítona terminada em l, r, x, n, ps, i, us, um, ã ou ão"]
ACC4 = [w for w, r in ACENTO if r in RULES4]
NOACC = ["ideia", "heroico", "voo", "enjoo", "juiz", "raiz", "item", "jovem", "rainha", "tatu", "caju", "ruim", "gratuito", "bambu", "papel",
         "feliz", "nuvem", "hifens", "casa", "escola", "comer", "jabuti", "tamanho", "bonito", "parede", "abacaxi"]
WHY = {w: r for w, r in ACENTO}

ORT4A = [("peixe", ["peiche", "peixi", "pexe"], "Depois de ditongo (ei), usa-se x: peixe, caixa."), ("chuva", ["xuva", "chúva", "chuvá"], "Chu-va: com ch."),
         ("enxada", ["enchada", "inxada", "enxáda"], "Depois de en-, usa-se x: enxada, enxame."), ("chinelo", ["xinelo", "chinélo", "chinello"], "Chi-ne-lo: com ch."),
         ("caixa", ["caicha", "caxa", "caixá"], "Depois de ditongo, x: cai-xa."), ("bruxa", ["brucha", "bruxá", "brusha"], "Bru-xa: com x."),
         ("mochila", ["moxila", "muchila", "mochíla"], "Mo-chi-la: com ch."), ("lixo", ["licho", "lixu", "lixó"], "Li-xo: com x."),
         ("chave", ["xave", "chavi", "chavé"], "Cha-ve: com ch."), ("enxame", ["enchame", "inxame", "enxâme"], "Depois de en-, x: enxame."),
         ("xícara", ["chícara", "xicara", "xícra"], "Xí-ca-ra: com x e acento."), ("abacaxi", ["abacachi", "abacaxí", "abacaxe"], "A-ba-ca-xi: com x.")]
ORT4B = [("jeito", ["geito", "jeitu", "jêito"], "Jei-to: com j."), ("gente", ["jente", "genti", "gênte"], "Gen-te: com g."),
         ("laranja", ["laranga", "laranjá", "larânja"], "La-ran-ja: com j."), ("tigela", ["tijela", "tigéla", "tigella"], "Ti-ge-la: com g."),
         ("berinjela", ["beringela", "berinjéla", "berinjella"], "Be-rin-je-la: com j."), ("canjica", ["cangica", "canjíca", "canjicca"], "Can-ji-ca: com j."),
         ("gesso", ["jesso", "geso", "gêsso"], "Ges-so: com g."), ("ferrugem", ["ferrujem", "ferugem", "ferrugen"], "Fer-ru-gem: com g (-gem)."),
         ("rosa", ["roza", "rossa", "rôsa"], "Ro-sa: s com som de z."), ("azul", ["asul", "azúl", "assul"], "A-zul: com z."),
         ("vizinho", ["visinho", "vizínho", "vizinhu"], "Vi-zi-nho: com z."), ("princesa", ["princeza", "prinsesa", "princêsa"], "Prin-ce-sa: -esa (título de nobreza)."),
         ("beleza", ["belesa", "beleça", "belêza"], "Be-le-za: -eza (substantivo vindo de adjetivo: belo → beleza)."), ("pesquisa", ["pesquiza", "pesquisá", "pesquissa"], "Pes-qui-sa: com s.")]
ORT4C = [("nascer", ["naser", "nasser", "nacer"], "Nas-cer: com sc."), ("piscina", ["pissina", "picina", "piscinna"], "Pis-ci-na: com sc."),
         ("descer", ["desser", "decer", "dessêr"], "Des-cer: com sc."), ("crescer", ["creser", "cresser", "crecer"], "Cres-cer: com sc."),
         ("passear", ["passiar", "pasear", "passeiar"], "Pas-se-ar: com e."), ("cadeado", ["cadiado", "cadeadu", "cadeádo"], "Ca-de-a-do: com e."),
         ("bueiro", ["boeiro", "bueiru", "buero"], "Bu-ei-ro: com u."), ("tábua", ["tauba", "tábuá", "tábwa"], "Tá-bu-a: com u depois do b."),
         ("menino", ["minino", "menínu", "meninu"], "Me-ni-no: com e e o."), ("bonito", ["bunito", "bonitu", "bonítu"], "Bo-ni-to: com o."),
         ("privilégio", ["previlégio", "privilégiu", "privilegio"], "Pri-vi-lé-gio: com i."), ("cabeleireiro", ["cabelereiro", "cabeleiro", "cabelerero"], "Vem de cabeleira: ca-be-lei-rei-ro.")]

DIM = [("casa", "casinha"), ("pé", "pezinho"), ("flor", "florzinha"), ("livro", "livrinho"), ("pão", "pãozinho"), ("mão", "mãozinha"),
       ("café", "cafezinho"), ("chapéu", "chapeuzinho"), ("rua", "ruazinha"), ("animal", "animalzinho"), ("copo", "copinho"), ("barco", "barquinho"),
       ("lago", "laguinho"), ("boca", "boquinha"), ("amigo", "amiguinho"), ("caixa", "caixinha")]
AUM = [("casa", "casarão"), ("cão", "canzarrão"), ("boca", "bocarra"), ("nariz", "narigão"), ("pé", "pezão"), ("homem", "homenzarrão"),
       ("muro", "muralha"), ("fogo", "fogaréu"), ("corpo", "corpanzil"), ("voz", "vozeirão"), ("rapaz", "rapagão"), ("sala", "salão"),
       ("cabeça", "cabeçorra"), ("caixa", "caixote"), ("forno", "fornalha"), ("chapéu", "chapelão")]
TIPOS_PRON = {"um pronome pessoal": ["eu", "tu", "ele", "ela", "nós", "eles", "elas"], "um pronome possessivo": ["meu", "minha", "teu", "seu", "sua", "nosso", "nossa", "seus"],
              "um pronome demonstrativo": ["este", "esta", "esse", "essa", "aquele", "aquela", "isto", "isso", "aquilo"]}
PRONL = [("____ caderno aqui na minha mão é de matemática.", "Este", ["Esse", "Aquele", "Aquilo"], "Perto de quem fala: este."),
         ("Me empresta ____ lápis que está com você?", "esse", ["este", "aquele", "isto"], "Perto de quem ouve: esse."),
         ("Olhe ____ montanha lá longe!", "aquela", ["esta", "essa", "isto"], "Longe de quem fala e de quem ouve: aquela."),
         ("Gostei ____ blusa que você está usando.", "dessa", ["desta", "daquela", "disto"], "A blusa está com a pessoa com quem falo: dessa."),
         ("Lembra ____ viagem que fizemos há dez anos?", "daquela", ["desta", "dessa", "disto"], "Tempo distante: daquela."),
         ("____ ano estou aprendendo muito.", "Neste", ["Nesse", "Naquele", "Nisto"], "O tempo presente: neste."),
         ("O que é ____ que você tem na mão?", "isso", ["isto", "aquilo", "este"], "Perto de quem ouve: isso."),
         ("Eu trouxe o ____ caderno.", "meu", ["nosso", "seu", "teu"], "Quem fala é eu: meu."),
         ("Nós vendemos a ____ casa.", "nossa", ["minha", "sua", "meu"], "Quem possui somos nós: nossa."),
         ("Ana perdeu a ____ boneca.", "sua", ["minha", "nossa", "seu"], "A boneca é de Ana: sua (dela)."),
         ("Vocês trouxeram os ____ livros?", "seus", ["meus", "nossos", "sua"], "Os livros são de vocês: seus."),
         ("Eu e meus primos visitamos os ____ avós.", "nossos", ["seus", "meus", "nossa"], "Eu e meus primos = nós: nossos."),
         ("Ana e eu fomos à feira. ____ compramos frutas.", "Nós", ["Eles", "Elas", "Vocês"], "Ana e eu = nós."),
         ("Pedro e Lucas jogam bola. ____ treinam todo dia.", "Eles", ["Nós", "Elas", "Ele"], "Pedro e Lucas = eles."),
         ("Minha avó faz bolo. ____ cozinha muito bem.", "Ela", ["Ele", "Elas", "Nós"], "Minha avó = ela."),
         ("As meninas chegaram. ____ estão no pátio.", "Elas", ["Eles", "Ela", "Nós"], "As meninas = elas."),
         ("Veja ____ pássaro ali no alto do poste!", "aquele", ["este", "esse", "isso"], "Longe de quem fala e de quem ouve: aquele."),
         ("____ mochila nas minhas costas está pesada.", "Esta", ["Essa", "Aquela", "Isto"], "Perto de quem fala: esta."),
         ("Você conhece o ____ irmão, o Paulo?", "meu", ["nosso", "teu", "seus"], "Eu tenho um irmão: o meu irmão."),
         ("O cachorro balançou o ____ rabo.", "seu", ["meu", "nosso", "sua"], "O rabo é do cachorro: seu.")]
PREF = [("infeliz", "in- (negação)"), ("incapaz", "in- (negação)"), ("impossível", "in- (negação)"), ("desfazer", "des- (ação contrária)"),
        ("desligar", "des- (ação contrária)"), ("refazer", "re- (repetição)"), ("reler", "re- (repetição)"), ("pré-história", "pré- (antes)"),
        ("subsolo", "sub- (embaixo)"), ("submarino", "sub- (embaixo)"), ("supermercado", "super- (acima, muito grande)"), ("bisavô", "bis- (duas vezes)"),
        ("ex-aluno", "ex- (que deixou de ser)"), ("multicolorido", "multi- (muitos)"), ("contradizer", "contra- (oposição)"), ("anormal", "a- (negação, ausência)")]
SUF = [("padeiro", "-eiro (profissão)"), ("sapateiro", "-eiro (profissão)"), ("dentista", "-ista (profissão ou ocupação)"), ("artista", "-ista (profissão ou ocupação)"),
       ("felizmente", "-mente (modo)"), ("rapidamente", "-mente (modo)"), ("gostoso", "-oso (cheio de)"), ("corajoso", "-oso (cheio de)"),
       ("laranjal", "-al (plantação)"), ("cafezal", "-al (plantação)"), ("goiabeira", "-eira (árvore que dá a fruta)"), ("livraria", "-aria (loja)"),
       ("padaria", "-aria (loja)"), ("gatinho", "-inho (diminutivo)"), ("plantação", "-ção (ação ou resultado)"), ("lavagem", "-agem (ação)")]
FORM = {"uma palavra formada com prefixo": ["infeliz", "desfazer", "refazer", "subsolo", "supermercado", "bisavô", "incapaz", "reler", "descolar", "anormal"],
        "uma palavra formada com sufixo": ["padeiro", "felizmente", "gostoso", "laranjal", "livraria", "gatinho", "plantação", "dentista", "corajoso", "goiabeira"]}
DD = [("Ana disse: — Estou com fome.", "Ana disse que estava com fome.", ["Ana disse que estou com fome.", "Ana disse: que estava com fome.", "Ana disse que estará com fome."]),
      ("Pedro perguntou: — Você vem à festa?", "Pedro perguntou se eu iria à festa.", ["Pedro perguntou se você vem à festa?", "Pedro perguntou que eu iria à festa.", "Pedro perguntou: se eu iria à festa."]),
      ("A professora avisou: — A prova será amanhã.", "A professora avisou que a prova seria no dia seguinte.",
       ["A professora avisou que a prova será amanhã.", "A professora avisou que a prova foi no dia seguinte.", "A professora avisou: a prova seria no dia seguinte."]),
      ("Lucas disse: — Eu gosto de futebol.", "Lucas disse que gostava de futebol.", ["Lucas disse que eu gosto de futebol.", "Lucas disse que gostará de futebol.", "Lucas disse: que gostava de futebol."]),
      ("Mamãe pediu: — Arrume o quarto!", "Mamãe pediu que eu arrumasse o quarto.", ["Mamãe pediu que arrume o quarto!", "Mamãe pediu que eu arrumei o quarto.", "Mamãe pediu se eu arrumasse o quarto."]),
      ("O menino gritou: — Encontrei o gato!", "O menino gritou que tinha encontrado o gato.", ["O menino gritou que encontrei o gato!", "O menino gritou se tinha encontrado o gato.", "O menino gritou que encontrará o gato."]),
      ("Júlia contou: — Fui ao zoológico ontem.", "Júlia contou que tinha ido ao zoológico no dia anterior.",
       ["Júlia contou que fui ao zoológico ontem.", "Júlia contou que iria ao zoológico no dia anterior.", "Júlia contou: tinha ido ao zoológico no dia anterior."]),
      ("Vovó perguntou: — Quem quer bolo?", "Vovó perguntou quem queria bolo.", ["Vovó perguntou quem quer bolo?", "Vovó perguntou que queria bolo.", "Vovó perguntou se quem queria bolo."]),
      ("O guarda explicou: — A rua está fechada.", "O guarda explicou que a rua estava fechada.", ["O guarda explicou que a rua está fechada.", "O guarda explicou se a rua estava fechada.", "O guarda explicou que a rua estará fechada."]),
      ("Rafael respondeu: — Não sei a resposta.", "Rafael respondeu que não sabia a resposta.", ["Rafael respondeu que não sei a resposta.", "Rafael respondeu se não sabia a resposta.", "Rafael respondeu que não saberá a resposta."]),
      ("A médica disse: — Você precisa descansar.", "A médica disse que eu precisava descansar.", ["A médica disse que você precisa descansar.", "A médica disse se eu precisava descansar.", "A médica disse que eu precisarei descansar."]),
      ("Clara perguntou: — Onde está meu caderno?", "Clara perguntou onde estava o caderno dela.", ["Clara perguntou onde está meu caderno?", "Clara perguntou que estava o caderno dela.", "Clara perguntou se onde estava o caderno dela."]),
      ("O treinador avisou: — Vamos treinar às oito.", "O treinador avisou que eles iriam treinar às oito.", ["O treinador avisou que vamos treinar às oito.", "O treinador avisou se eles iriam treinar às oito.", "O treinador avisou que eles treinaram às oito."]),
      ("Bia afirmou: — Eu vou estudar mais.", "Bia afirmou que iria estudar mais.", ["Bia afirmou que eu vou estudar mais.", "Bia afirmou se iria estudar mais.", "Bia afirmou que estudou mais."])]


def _dd(R):
    d, i, bad = R.choice(DD)
    if R.random() < 0.5:
        return it("Qual é a forma correta em discurso indireto? %s" % d, i, bad,
                  "No indireto, a fala vem introduzida por que ou se, sem travessão, e os tempos e pronomes se ajustam: %s" % i)
    n, f = d.split(": — ")
    wd = ["%s — %s" % (n, f), "%s que: — %s" % (n, f), "%s: %s" % (n, f)]
    return it("Qual é a forma correta em discurso direto? %s" % i, d, wd, "No direto: verbo de dizer, dois-pontos, travessão e a fala como foi dita: %s" % d)


# ------------------------------------------------------------ 5º ano
ACC5 = [w for w, r in ACENTO]
MMR = [("O lobo ____ assustou os porquinhos.", "mau", "Mau é o contrário de bom: lobo mau (lobo bom)."),
       ("Dormi ____ esta noite.", "mal", "Mal é o contrário de bem: dormi mal (dormi bem)."),
       ("Não fale ____ dos colegas.", "mal", "Contrário de bem: falar mal (falar bem)."),
       ("Ele estava de ____ humor.", "mau", "Contrário de bom: mau humor (bom humor)."),
       ("Comer muito doce faz ____ à saúde.", "mal", "Faz mal (faz bem)."),
       ("Foi um ____ exemplo para a turma.", "mau", "Um mau exemplo (um bom exemplo)."),
       ("A sopa ficou ____ temperada.", "mal", "Mal temperada (bem temperada)."),
       ("O tempo está ____: vai chover.", "mau", "Mau tempo (bom tempo)."),
       ("Eu queria ir, ____ estava chovendo.", "mas", "Mas indica oposição (porém)."),
       ("Quero ____ suco, por favor.", "mais", "Mais indica quantidade (o contrário de menos)."),
       ("Ela é a ____ alta da turma.", "mais", "Mais indica intensidade (a mais alta)."),
       ("Estudei bastante, ____ ainda tenho dúvidas.", "mas", "Mas = porém: ideia contrária."),
       ("Ele correu, ____ não alcançou o ônibus.", "mas", "Mas = porém."),
       ("Hoje fez ____ calor do que ontem.", "mais", "Mais calor (menos calor)."),
       ("A sala é pequena, ____ é confortável.", "mas", "Mas = porém."),
       ("Precisamos de ____ cadeiras.", "mais", "Mais cadeiras (menos cadeiras)."),
       ("O time jogou ____ e perdeu.", "mal", "Jogou mal (jogou bem)."),
       ("Ele não é um ____ aluno, só está distraído.", "mau", "Um mau aluno (um bom aluno).")]
PQR = [("____ você chegou tarde?", "Por que", "Pergunta direta no início da frase: por que (separado, sem acento)."),
       ("Cheguei tarde ____ o ônibus atrasou.", "porque", "Resposta ou explicação: porque (junto, sem acento)."),
       ("Você não veio à festa ____?", "por quê", "No fim da frase, antes do ponto: por quê (separado, com acento)."),
       ("Ninguém sabe o ____ da briga.", "porquê", "Com artigo antes (o porquê), é substantivo: junto e com acento."),
       ("Não sei ____ ela está triste.", "por que", "Pergunta indireta (= por qual motivo): por que."),
       ("Estudo ____ quero aprender.", "porque", "Explicação: porque."),
       ("Ela saiu cedo e não disse ____.", "por quê", "Fim de frase: por quê."),
       ("Quero entender o ____ dessa regra.", "porquê", "O porquê = o motivo."),
       ("____ o céu é azul?", "Por que", "Pergunta: por que."),
       ("Fiquei em casa ____ estava doente.", "porque", "Explicação: porque."),
       ("Você está rindo ____?", "por quê", "Fim de frase: por quê."),
       ("Explique o ____ da sua resposta.", "porquê", "O porquê = a razão."),
       ("Pergunte a ela ____ não veio.", "por que", "Pergunta indireta: por que."),
       ("Levei guarda-chuva ____ ia chover.", "porque", "Explicação: porque.")]
HAR = [("Moro aqui ____ cinco anos.", "há", "Tempo passado: há (= faz)."), ("Daqui ____ duas horas o filme começa.", "a", "Tempo futuro ou distância: a."),
       ("Fomos ____ praia no domingo.", "à", "Ir a + a praia = à praia (crase)."), ("Ele chegou ____ pouco.", "há", "Tempo passado: há pouco (= faz pouco)."),
       ("A escola fica ____ dois quarteirões daqui.", "a", "Distância: a."), ("Entreguei o bilhete ____ diretora.", "à", "Entregar a + a diretora = à diretora."),
       ("____ muito tempo não chove.", "Há", "Tempo passado: há (= faz)."), ("O show começa daqui ____ uma semana.", "a", "Tempo futuro: a."),
       ("Saí de casa ____ meia hora.", "há", "Tempo passado: há."), ("Vou ____ feira comprar frutas.", "à", "Ir a + a feira = à feira."),
       ("Ele foi ____ pé até a escola.", "a", "Antes de palavra masculina não há crase: a pé."), ("Não o vejo ____ meses.", "há", "Tempo passado: há meses."),
       ("Obedeça ____ regras do jogo.", "às", "Obedecer a + as regras = às regras.")]
MODOS = [("Ana <b>estuda</b> todos os dias.", "indicativo"), ("Talvez Ana <b>estude</b> amanhã.", "subjuntivo"), ("<b>Estude</b> para a prova!", "imperativo"),
         ("Eu <b>fui</b> à praia.", "indicativo"), ("Se eu <b>fosse</b> rico, viajaria.", "subjuntivo"), ("<b>Feche</b> a porta, por favor.", "imperativo"),
         ("Espero que você <b>venha</b>.", "subjuntivo"), ("Não <b>corra</b> no corredor!", "imperativo"), ("Nós <b>sairemos</b> cedo.", "indicativo"),
         ("Duvido que ele <b>saiba</b> a resposta.", "subjuntivo"), ("<b>Leia</b> o texto com atenção.", "imperativo"), ("A chuva <b>parou</b>.", "indicativo"),
         ("Quando você <b>chegar</b>, vamos jantar.", "subjuntivo"), ("<b>Traga</b> o seu caderno amanhã.", "imperativo"), ("Os pássaros <b>cantavam</b> cedo.", "indicativo"),
         ("É importante que todos <b>participem</b>.", "subjuntivo"), ("<b>Desligue</b> a luz ao sair.", "imperativo"), ("Ele <b>comprará</b> pão.", "indicativo"),
         ("Se você <b>quiser</b>, pode vir junto.", "subjuntivo"), ("<b>Escovem</b> os dentes antes de dormir.", "imperativo"),
         ("Nós <b>morávamos</b> perto do rio.", "indicativo"), ("Tomara que <b>faça</b> sol amanhã.", "subjuntivo"),
         ("<b>Respeite</b> a fila.", "imperativo"), ("Eu <b>sei</b> a resposta.", "indicativo"), ("Caso <b>chova</b>, o jogo será adiado.", "subjuntivo"),
         ("<b>Sejam</b> bem-vindos!", "imperativo")]
MODO_EX = {"indicativo": "O indicativo apresenta um fato como certo.", "subjuntivo": "O subjuntivo apresenta algo como possível, desejado ou duvidoso.",
           "imperativo": "O imperativo expressa ordem, pedido ou conselho."}
CONCV = [("Os meninos ____ futebol todos os dias.", "jogam", ["joga", "jogamos", "jogo"], "Sujeito no plural (os meninos): jogam."),
         ("A turma ____ da excursão.", "gostou", ["gostaram", "gostamos", "gostei"], "Turma é um coletivo no singular: gostou."),
         ("Eu e minha irmã ____ ao cinema.", "fomos", ["foram", "foi", "fui"], "Eu e minha irmã = nós: fomos."),
         ("Pedro e Ana ____ juntos.", "estudam", ["estuda", "estudamos", "estudo"], "Sujeito composto (Pedro e Ana): verbo no plural."),
         ("As crianças ____ cansadas.", "estavam", ["estava", "estávamos", "estive"], "As crianças: plural."),
         ("Meus pais ____ em Belém.", "moram", ["mora", "moramos", "moro"], "Meus pais: plural."),
         ("Você e eu ____ amigos.", "somos", ["são", "sou", "é"], "Você e eu = nós: somos."),
         ("Nós ____ a lição.", "terminamos", ["terminaram", "terminou", "terminei"], "Nós terminamos."),
         ("____ muitas pessoas na festa.", "Havia", ["Haviam", "Houveram", "Hão"], "Haver com sentido de existir não vai para o plural: havia muitas pessoas."),
         ("O cachorro e o gato ____ no quintal.", "dormem", ["dorme", "dormimos", "durmo"], "Sujeito composto: plural."),
         ("A professora ____ uma história.", "contou", ["contaram", "contamos", "contei"], "A professora: singular."),
         ("Os passarinhos ____ na árvore.", "cantam", ["canta", "cantamos", "canto"], "Os passarinhos: plural."),
         ("Ela e as amigas ____ ao parque.", "foram", ["foi", "fomos", "fui"], "Ela e as amigas = elas: foram."),
         ("O povo ____ nas ruas.", "comemorou", ["comemoraram", "comemoramos", "comemorei"], "Povo é coletivo no singular: comemorou."),
         ("Tu ____ muito bem.", "cantas", ["canta", "cantam", "canto"], "Tu cantas (2ª pessoa do singular).")]
CONCN = [("Comprei duas camisas ____.", "brancas", ["branca", "branco", "brancos"], "Camisas: feminino plural."),
         ("As portas estão ____.", "abertas", ["aberta", "abertos", "aberto"], "As portas: feminino plural."),
         ("A blusa e a saia estão ____.", "limpas", ["limpa", "limpos", "limpo"], "Duas palavras femininas: feminino plural."),
         ("O menino e a menina estão ____.", "cansados", ["cansadas", "cansado", "cansada"], "Masculino e feminino juntos: masculino plural."),
         ("Os cachorros estão ____.", "molhados", ["molhadas", "molhado", "molhada"], "Os cachorros: masculino plural."),
         ("Estas são as ____ amigas.", "minhas", ["meus", "minha", "meu"], "As amigas: feminino plural."),
         ("Ganhei um livro e uma revista ____.", "novos", ["novas", "novo", "nova"], "Adjetivo depois de masculino e feminino: masculino plural (ou concorda com o mais próximo)."),
         ("A sala ficou ____ depois da festa.", "suja", ["sujo", "sujas", "sujos"], "A sala: feminino singular."),
         ("Os pratos estão ____.", "limpos", ["limpas", "limpo", "limpa"], "Os pratos: masculino plural."),
         ("As maçãs estão ____.", "maduras", ["madura", "maduros", "maduro"], "As maçãs: feminino plural."),
         ("O céu está ____.", "nublado", ["nublada", "nublados", "nubladas"], "O céu: masculino singular."),
         ("As janelas ficaram ____.", "fechadas", ["fechada", "fechados", "fechado"], "As janelas: feminino plural."),
         ("Ela ficou ____ com o presente.", "contente", ["contentes", "contenta", "contentos"], "Ela: singular (contente serve para os dois gêneros).")]
CONJL = [("Estava frio, ____ saí de casaco.", "por isso", ["mas", "porque", "ou"], "Por isso indica conclusão."),
         ("Fui à escola, ____ estava um pouco gripado.", "mas", ["porque", "por isso", "ou"], "Mas indica oposição."),
         ("Fiquei em casa ____ estava chovendo.", "porque", ["mas", "ou", "embora"], "Porque indica a causa."),
         ("Você prefere suco ____ refrigerante?", "ou", ["mas", "porque", "quando"], "Ou indica alternativa."),
         ("Comprei arroz ____ feijão.", "e", ["mas", "porque", "quando"], "E indica adição."),
         ("Tomei banho ____ cheguei em casa.", "quando", ["mas", "ou", "embora"], "Quando indica tempo."),
         ("Ela treinou muito, ____ venceu a corrida.", "por isso", ["embora", "ou", "porém"], "Treinou muito: por isso venceu (conclusão)."),
         ("Ele queria brincar, ____ precisava estudar.", "mas", ["porque", "por isso", "e"], "Ideia contrária: mas."),
         ("Saímos cedo ____ não perdermos o ônibus.", "para", ["mas", "porque", "ou"], "Para indica finalidade."),
         ("____ estivesse cansada, ela terminou a tarefa.", "Embora", ["Porque", "Por isso", "Quando"], "Embora indica uma ideia contrária que não impede o fato (concessão)."),
         ("Não comi o doce ____ o bolo.", "nem", ["mas", "porque", "quando"], "Nem = e não (adição negativa)."),
         ("Leia o texto ____ depois responda.", "e", ["mas", "embora", "porque"], "E indica adição, uma ação depois da outra."),
         ("Choveu muito, ____ o jogo foi adiado.", "portanto", ["mas", "embora", "ou"], "Portanto indica conclusão."),
         ("Ele é rápido, ____ o irmão é mais rápido.", "porém", ["portanto", "porque", "ou"], "Porém indica oposição."),
         ("Ele chegou atrasado ____ o trânsito estava ruim.", "porque", ["mas", "ou", "embora"], "Porque indica a causa do atraso.")]
CONJG = {"adição": ["e", "nem", "também", "além disso"], "oposição": ["mas", "porém", "contudo", "entretanto", "todavia", "no entanto"],
         "conclusão": ["portanto", "por isso", "logo", "então"], "causa": ["porque", "já que", "visto que", "uma vez que"],
         "alternância": ["ou", "ora… ora", "quer… quer"], "tempo": ["quando", "enquanto", "assim que", "logo que"]}
REF = [("Ana comprou um livro e o leu no mesmo dia.", "o", "um livro", ["Ana", "o dia", "a loja"]),
       ("Os meninos chegaram. Eles estavam com fome.", "Eles", "os meninos", ["a fome", "os pais", "os professores"]),
       ("Pedro ligou para a avó e lhe contou a novidade.", "lhe", "a avó", ["Pedro", "a novidade", "o telefone"]),
       ("A cidade cresceu. Hoje ela tem dois hospitais.", "ela", "a cidade", ["a escola", "a prefeita", "a rua"]),
       ("Bia adotou uma gata. O animal é muito brincalhão.", "O animal", "uma gata", ["Bia", "o cachorro", "a vizinha"]),
       ("Plantamos árvores. Elas vão dar sombra no verão.", "Elas", "árvores", ["as flores", "as casas", "as crianças"]),
       ("Lucas e eu estudamos juntos. Nós passamos de ano.", "Nós", "Lucas e eu", ["os professores", "os pais", "a turma"]),
       ("O rio transbordou. As águas dele invadiram as ruas.", "dele", "o rio", ["o mar", "o vento", "o prefeito"]),
       ("Clara perdeu a chave e procurou-a o dia inteiro.", "a", "a chave", ["Clara", "a casa", "a mãe"]),
       ("O cientista estudou o vulcão. Ele descobriu algo novo.", "Ele", "o cientista", ["o vulcão", "o livro", "o aluno"]),
       ("Recife tem muitas pontes; por isso a capital pernambucana é chamada de Veneza brasileira.", "a capital pernambucana", "Recife",
        ["Salvador", "Veneza", "as pontes"]),
       ("Machado de Assis escreveu Dom Casmurro. O escritor nasceu no Rio de Janeiro.", "O escritor", "Machado de Assis", ["Dom Casmurro", "o leitor", "o Rio de Janeiro"]),
       ("As abelhas fazem mel; esses insetos vivem em colmeias.", "esses insetos", "as abelhas", ["as formigas", "as flores", "as colmeias"]),
       ("Meu avô planta milho. Ele colhe tudo em junho.", "tudo", "o milho", ["o avô", "junho", "a horta"]),
       ("A professora chamou os alunos e os elogiou.", "os", "os alunos", ["a professora", "os pais", "as notas"]),
       ("Os bombeiros chegaram rápido; graças a eles, ninguém se feriu.", "eles", "os bombeiros", ["os moradores", "os vizinhos", "os carros"])]
FIG5 = [("Seus olhos brilham como estrelas.", "uma comparação"), ("O menino é forte como um touro.", "uma comparação"),
        ("Ela é ágil feito um gato.", "uma comparação"), ("A água estava gelada como neve.", "uma comparação"),
        ("A vida é uma viagem.", "uma metáfora"), ("Aquele aluno é uma enciclopédia.", "uma metáfora"), ("Meu pai é uma rocha.", "uma metáfora"),
        ("Seu sorriso é um raio de sol.", "uma metáfora"),
        ("O vento cantava na janela.", "uma personificação"), ("As estrelas piscavam para nós.", "uma personificação"), ("O sol sorriu de manhã.", "uma personificação"),
        ("A árvore abraçou a casa com seus galhos.", "uma personificação"),
        ("O relógio fazia tique-taque.", "uma onomatopeia"), ("Au, au! — latiu o cachorro.", "uma onomatopeia"), ("Atchim! — espirrou o menino.", "uma onomatopeia"),
        ("O sino tocou: blém, blém!", "uma onomatopeia"),
        ("Já falei isso um milhão de vezes.", "uma hipérbole"), ("Estou morrendo de fome.", "uma hipérbole"), ("Chorei rios de lágrimas.", "uma hipérbole"),
        ("Esperei uma eternidade na fila.", "uma hipérbole")]
EXPR = [("pisar na bola", "cometer um erro"), ("estar com a pulga atrás da orelha", "desconfiar de algo"), ("ficar de olho", "vigiar, prestar atenção"),
        ("custar os olhos da cara", "ser muito caro"), ("dar com a língua nos dentes", "contar um segredo"), ("pagar o pato", "levar a culpa sem ter feito nada"),
        ("chover no molhado", "repetir o que todos já sabem"), ("engolir sapo", "aguentar calado algo desagradável"), ("ter os pés no chão", "ser realista"),
        ("enfiar o pé na jaca", "exagerar"), ("quebrar o galho", "ajudar de forma improvisada"), ("fazer vista grossa", "fingir que não viu"),
        ("estar nas nuvens", "estar distraído"), ("dar uma mão", "ajudar"), ("abrir o jogo", "falar a verdade com franqueza"),
        ("cair a ficha", "entender algo finalmente"), ("pôr a mão no fogo por alguém", "garantir que alguém é confiável"), ("ficar de molho", "descansar para se recuperar")]
LIT = {"uma frase em sentido figurado": ["Meu coração é de pedra.", "Ele é um leão no trabalho.", "Estou morto de cansaço.", "A notícia caiu como uma bomba.",
                                         "Ela tem uma memória de elefante.", "O tempo voou nas férias.", "Ele tem um coração de ouro.", "Engoli o choro."],
       "uma frase em sentido literal": ["A pedra rolou do morro.", "O leão dormia na jaula.", "O elefante bebeu água no rio.", "O avião voou sobre a cidade.",
                                        "O anel de ouro brilhava.", "Ele engoliu o comprimido.", "A bomba de água quebrou.", "O coração bate sem parar."]}

CLS_DEF = [("o substantivo", "dá nome a seres, objetos, lugares, sentimentos e ideias"), ("o adjetivo", "dá uma característica ao substantivo"),
           ("o artigo", "vem antes do substantivo e o determina"), ("o numeral", "indica quantidade ou ordem"), ("o pronome", "substitui ou acompanha o substantivo"),
           ("o verbo", "indica ação, estado ou fenômeno da natureza"), ("o advérbio", "modifica o verbo, o adjetivo ou outro advérbio"),
           ("a preposição", "liga duas palavras e cria uma relação entre elas"), ("a conjunção", "liga orações ou termos de mesma função"),
           ("a interjeição", "exprime emoção, apelo ou sensação")]
CLS5 = {"um substantivo": ["mesa", "alegria", "Brasil", "cidade", "amizade", "rio", "viagem", "coragem"],
        "um adjetivo": ["bonito", "veloz", "azul", "gentil", "enorme", "feliz", "antigo", "macio"],
        "um advérbio": ["ontem", "aqui", "depressa", "muito", "nunca", "talvez", "longe", "devagar"],
        "uma preposição": ["de", "em", "para", "com", "sem", "sob", "entre", "até"],
        "uma conjunção": ["mas", "porque", "embora", "ou", "portanto", "quando", "porém", "nem"],
        "uma interjeição": ["ai", "oba", "ufa", "psiu", "viva", "nossa", "ah", "oh"]}


def _modo(R):
    s, a = R.choice(MODOS)
    return it("Em que modo está o verbo destacado? %s" % s, a, [x for x in ("indicativo", "subjuntivo", "imperativo", "infinitivo") if x != a], MODO_EX[a])


def _ref(R):
    s, w, a, bad = R.choice(REF)
    if R.random() < 0.5:
        stop = {"e", "o", "a", "os", "as", "um", "uma", "de", "do", "da", "no", "na", "em", "que", "por", "isso", "com", "para", "mesmo", "dia"}
        toks = [t.strip(".,;") for t in s.split()]
        skip = set(w.lower().split()) | set(a.lower().split())
        cand = sorted({t for t in toks if t.lower() not in stop and t.lower() not in skip and len(t) > 2 and t.islower()})
        if len(cand) < 3:
            return None
        return it("Em %s, qual palavra ou expressão retoma %s?" % (g(s), g(a)), w, R.sample(cand, 3),
                  "%s retoma %s, evitando a repetição." % (g(w), g(a)))
    return it("Em %s, a expressão %s se refere a:" % (g(s), g(w)), a, bad, "%s retoma %s, evitando a repetição." % (g(w), g(a)))


def UNITS(grade):
    if grade == "3-ano":
        return [
            I("A", "r-rr-s-ss-c-e-c-cedilha", "R ou RR, S, SS, C ou Ç", "R, RR, S, SS, C e Ç",
              "Escrever corretamente palavras com r e rr, s e ss, c e ç, observando a posição da letra e o som.",
              "quando usar r ou rr, s ou ss e c ou ç nas palavras",
              "Entre vogais: rr e ss para o som forte.", "Carro e pássaro levam letra dobrada; caro e casa, letra simples.",
              ["Entre duas vogais, o r sozinho tem som fraco (caro); para o som forte, usamos rr (carro).",
               "No começo da palavra e depois de n, l ou s, o r já tem som forte: rato, honra.",
               "Entre vogais, o s sozinho tem som de z (casa); para o som de s, usamos ss (pássaro) ou ç (maçã).",
               "O ç só aparece antes de a, o e u; antes de e e i usamos c: cebola, cidade."],
              [("Complete: ca__o (o animal que late)", ["Som forte entre vogais."], "cachorro"),
               ("Complete: ma__ã", ["Som de s antes de a.", "Ç antes de a."], "maçã")],
              [("Escrever «cachoro».", "Som forte entre vogais: rr."), ("Escrever «çenoura».", "Antes de e e i nunca se usa ç: cenoura."),
               ("Escrever «caza».", "Entre vogais, o s já tem som de z: casa.")],
              [("Rr e ss aparecem no começo da palavra?", "Não. Eles só aparecem entre vogais."), ("Por que «honra» tem um r só?", "Depois de n o r já tem som forte.")],
              lambda K: std5(K, [("R ou RR?", [(K.F(G.escrita(RRW)), 20)]), ("S, SS, C ou Ç?", [(K.F(G.escrita(SSW)), 20)]),
                                 ("Que letra a palavra tem?", [(K.G2(SOM, "Qual destas palavras tem {g}?", "Qual destas palavras NÃO tem {g}?", "{x} tem {g}."), 20)])],
                             ["Carro se escreve com rr.", "No começo da palavra usamos um r só.", "Casa se escreve com s.", "Antes de e e i não se usa ç.",
                              "Pássaro se escreve com ss.", "Honra tem um r só."],
                             [("Rato se escreve com rr.", "No começo da palavra, um r só."), ("Cebola se escreve com ç.", "Antes de e, usamos c."),
                              ("Mesa se escreve com z.", "Mesa se escreve com s."), ("Cachorro se escreve com um r só.", "Escreve-se com rr."),
                              ("Rr pode começar uma palavra.", "Rr só aparece entre vogais.")], "a escrita com r, rr, s, ss, c e ç")),
            I("A", "silaba-tonica", "Sílaba tônica", "Sílaba tônica",
              "Identificar a sílaba tônica das palavras e classificá-las em oxítonas, paroxítonas e proparoxítonas.",
              "a sílaba mais forte das palavras e a classificação em oxítona, paroxítona e proparoxítona",
              "Sílaba tônica: a pronunciada mais forte.", "Última: oxítona. Penúltima: paroxítona. Antepenúltima: proparoxítona.",
              ["Fale a palavra como se estivesse chamando alguém de longe: a sílaba que você estica é a tônica.",
               "Conte de trás para a frente: última, penúltima, antepenúltima.",
               "Oxítona: café. Paroxítona: casa. Proparoxítona: lâmpada."],
              [("Classifique «pássaro».", ["pás-sa-ro: a mais forte é pás.", "É a antepenúltima."], "proparoxítona")],
              [("Achar que a sílaba tônica sempre tem acento.", "Casa tem sílaba tônica (ca), mas não tem acento."),
               ("Contar a partir do começo da palavra.", "A classificação conta a partir do fim: última, penúltima…")],
              [("Toda palavra tem sílaba tônica?", "As palavras com duas ou mais sílabas têm uma sílaba tônica."),
               ("Qual é a mais comum em português?", "A maioria das palavras é paroxítona, como casa e menino.")],
              lambda K: std5(K, [("Sílaba tônica", [(K.F(G.tonica, "sil"), 20)]), ("Oxítona, paroxítona ou proparoxítona?", [(K.F(G.tonica, "classe"), 20)]),
                                 ("Encontre a palavra", [(K.F(G.tonica_qual), 20)])],
                             ["Café é oxítona.", "Casa é paroxítona.", "Lâmpada é proparoxítona.", "Na palavra menino, a sílaba tônica é ni.",
                              "Toda proparoxítona tem acento.", "A sílaba tônica de sofá é fá."],
                             [("Casa é oxítona.", "Casa é paroxítona: CA-sa."), ("Jacaré é paroxítona.", "É oxítona: ja-ca-RÉ."),
                              ("Pássaro é paroxítona.", "É proparoxítona: PÁS-sa-ro."), ("Toda sílaba tônica tem acento.", "Nem sempre: menino não tem acento."),
                              ("A sílaba tônica de janela é ja.", "É ne: ja-NE-la.")], "a sílaba tônica")),
            I("A", "substantivos", "Substantivos", "Substantivos",
              "Reconhecer substantivos próprios, comuns e coletivos e diferenciá-los de adjetivos e verbos.",
              "substantivo próprio e comum, coletivos e a diferença entre substantivo, adjetivo e verbo",
              "Substantivo dá nome às coisas.", "Próprio: com maiúscula (Recife). Comum: gato, cidade. Coletivo: um grupo (cardume).",
              ["Substantivo é a palavra que dá nome a pessoas, animais, lugares, objetos e sentimentos.",
               "Próprio nomeia um ser específico e começa com maiúscula; comum nomeia qualquer ser da espécie.",
               "Coletivo é o substantivo que, no singular, indica um grupo: cardume (de peixes)."],
              [("Qual é o coletivo de abelhas?", ["Grupo de abelhas."], "enxame")],
              [("Achar que só objetos são substantivos.", "Sentimentos também: alegria, amizade, medo."),
               ("Usar o coletivo no plural para indicar um grupo.", "O coletivo já indica grupo no singular: um cardume.")],
              [("Alegria é substantivo?", "Sim. É o nome de um sentimento."), ("Turma é coletivo?", "Sim: turma é o coletivo de alunos.")],
              lambda K: std5(K, [("Próprio ou comum?", [(K.G2({"um substantivo próprio": PROPRIO3, "um substantivo comum": COMUM3},
                                                                "Qual destas palavras é {g}?", "Qual destas palavras NÃO é {g}?", "{x} é {g}."), 20)]),
                                 ("Coletivos", COLET, "Qual é o coletivo de {k}?", "O coletivo {v} indica um grupo de quê?", dict(fe="{v}: coletivo de {k}")),
                                 ("Substantivo, adjetivo ou verbo?", [(K.G2(CLS3, "Qual destas palavras é {g}?", "Qual destas palavras NÃO é {g}?", "{x} é {g}."), 20)])],
                             ["Recife é um substantivo próprio.", "Cardume é o coletivo de peixes.", "Alegria é um substantivo.", "Gato é um substantivo comum.",
                              "Enxame é o coletivo de abelhas.", "Substantivo próprio começa com letra maiúscula."],
                             [("Cidade é um substantivo próprio.", "Cidade é comum; Recife é próprio."), ("Matilha é o coletivo de peixes.", "Matilha é de cães; de peixes é cardume."),
                              ("Correr é um substantivo.", "Correr é verbo."), ("Bonito é um substantivo.", "Bonito é adjetivo."),
                              ("O coletivo de lobos é rebanho.", "É alcateia.")], "os substantivos")),
            I("A", "adjetivos", "Adjetivos", "Adjetivos",
              "Reconhecer adjetivos, concordá-los com o substantivo e conhecer adjetivos pátrios.",
              "adjetivos que dão características, concordância com o substantivo e adjetivos pátrios dos estados",
              "Adjetivo dá característica ao substantivo.", "Concorda com ele: menino cansado, meninas cansadas.",
              ["Pergunte: como é? A resposta costuma ser um adjetivo: a casa é amarela.",
               "O adjetivo acompanha o gênero e o número do substantivo: o gato quieto, as gatas quietas.",
               "Adjetivo pátrio indica a origem: quem nasce na Bahia é baiano."],
              [("Complete: As janelas estão ____ (aberto).", ["As janelas: feminino plural."], "abertas")],
              [("Esquecer o plural do adjetivo: «as casas amarela».", "Se o substantivo está no plural, o adjetivo também: amarelas."),
               ("Confundir adjetivo com substantivo.", "Alegre (adjetivo) dá característica; alegria (substantivo) é o nome do sentimento.")],
              [("Quem nasce no Espírito Santo é…", "Capixaba (também se diz espírito-santense)."),
               ("Adjetivo pátrio leva maiúscula?", "Não: baiano, gaúcho e carioca se escrevem com minúscula.")],
              lambda K: std5(K, [("Concordância", [(K.F(conc_adj), 20)]),
                                 ("Adjetivos pátrios", PATRIOS, "Qual é o adjetivo pátrio de quem nasce {k}?", "O adjetivo pátrio {v} se refere a quem nasce onde?",
                                  dict(fe="Quem nasce {k} é {v}")),
                                 ("Substantivo, adjetivo ou verbo?", [(K.G2(CLS3, "Qual destas palavras é {g}?", "Qual destas palavras NÃO é {g}?", "{x} é {g}."), 20)])],
                             ["Bonito é um adjetivo.", "Quem nasce na Bahia é baiano.", "O adjetivo concorda com o substantivo.", "Quem nasce no Paraná é paranaense.",
                              "Em casa amarela, amarela é adjetivo.", "Gaúcho é quem nasce no Rio Grande do Sul."],
                             [("Quem nasce em Minas Gerais é paulista.", "É mineiro."), ("Adjetivo pátrio se escreve com maiúscula.", "Escreve-se com minúscula: baiano."),
                              ("A expressão as casas amarela está correta.", "O certo é as casas amarelas."), ("Correr é um adjetivo.", "Correr é verbo."),
                              ("Quem nasce no Ceará é cearês.", "É cearense.")], "os adjetivos")),
            I("A", "pronomes-pessoais", "Pronomes pessoais", "Pronomes pessoais",
              "Usar pronomes pessoais para substituir nomes e evitar repetições, concordando o verbo com a pessoa.",
              "trocar nomes por eu, ele, ela, nós, eles e elas e combinar o pronome com o verbo",
              "Pronome pessoal substitui o nome.", "Pedro → ele. Ana e Bia → elas. Eu e meu irmão → nós.",
              ["Pronomes pessoais: eu, tu, ele, ela, nós, vós, eles, elas.", "Use o pronome para não repetir o nome: Ana chegou. Ela trouxe bolo.",
               "Se houver homem e mulher juntos, usamos eles. Se você estiver no grupo, usamos nós."],
              [("Troque «Ana e Pedro» por um pronome.", ["Um homem e uma mulher: masculino plural."], "eles")],
              [("Usar elas para um grupo com meninos e meninas.", "Grupo misto: eles."), ("Esquecer de concordar o verbo: «nós vai».", "Nós vamos.")],
              [("Você é pronome?", "Sim. Você é um pronome de tratamento usado no lugar de tu; o verbo vai para a 3ª pessoa: você vai."),
               ("Para que servem os pronomes?", "Para evitar repetir nomes e deixar o texto mais claro.")],
              lambda K: std5(K, [("Qual pronome?", PRON, "Que pronome pode substituir {k}?", "Qual expressão pode ser trocada por {v}?", dict(fe="{k} → {v}", match=False)),
                                 ("Complete com o pronome", [(K.F(pron_sujeito), 20)]),
                                 ("É pronome pessoal?", [(K.G2({"um pronome pessoal": ["eu", "tu", "ele", "ela", "nós", "vós", "eles", "elas"],
                                                               "uma palavra que não é pronome pessoal": ["casa", "bonito", "correr", "ontem", "mas", "flor", "três", "aqui"]},
                                                              "Qual destas palavras é {g}?", "Qual destas palavras NÃO é {g}?", "{x} é {g}."), 20)])],
                             ["Ele pode substituir Pedro.", "Eu e meu irmão é o mesmo que nós.", "Elas pode substituir as meninas.", "Nós vamos é a forma certa.",
                              "Pronomes evitam repetições.", "Ana e Pedro pode ser trocado por eles."],
                             [("Ana e Pedro pode ser trocado por elas.", "Grupo com homem e mulher: eles."), ("Nós vai à escola está certo.", "O certo é nós vamos."),
                              ("Ela substitui o cachorro.", "O cachorro: ele."), ("Casa é um pronome pessoal.", "Casa é substantivo."),
                              ("Eu e você é o mesmo que eles.", "Eu e você = nós.")], "os pronomes pessoais")),
            I("A", "verbos-presente-passado-e-futuro", "Verbos: presente, passado e futuro", "Tempos do verbo",
              "Reconhecer o verbo na frase e o tempo em que ele está: presente, passado (pretérito) ou futuro.",
              "achar o verbo na frase, dizer se está no presente, no passado ou no futuro e completar frases",
              "O verbo indica ação e muda com o tempo.", "Hoje eu como, ontem eu comi, amanhã eu comerei.",
              ["Verbo é a palavra que indica ação (correr), estado (estar) ou fenômeno da natureza (chover).",
               "Palavras como hoje, ontem e amanhã ajudam a descobrir o tempo.", "Presente: agora. Passado: já aconteceu. Futuro: ainda vai acontecer."],
              [("Em «Ontem nós jogamos bola», em que tempo está o verbo?", ["Ontem: algo que já aconteceu."], "passado")],
              [("Confundir verbo com substantivo: «corrida» e «correr».", "Correr é verbo; corrida é substantivo."),
               ("Esquecer de mudar o verbo quando o tempo muda.", "Amanhã eu viajarei (não «amanhã eu viajei»).")],
              [("O que é o infinitivo?", "É a forma do verbo terminada em -ar, -er ou -ir, como cantar, comer e partir."),
               ("Como achar o verbo?", "Troque o tempo da frase: a palavra que muda (como → comi → comerei) é o verbo.")],
              lambda K: std5(K, [("Presente, passado ou futuro?", [(K.F(tempo3), 20)]), ("Complete com o verbo", [(K.F(G.coniuga, ["pres", "pps", "fpr"]), 20)]),
                                 ("Qual é o verbo?", [(K.F(G.achar, "verbo"), 20)])],
                             ["Comi está no passado.", "Amanhã eu viajarei está no futuro.", "Correr é um verbo.", "Ontem indica passado.",
                              "O verbo muda conforme o tempo.", "Cantar está no infinitivo."],
                             [("Comerei está no passado.", "Comerei está no futuro."), ("Corrida é um verbo.", "Corrida é substantivo; correr é verbo."),
                              ("Amanhã indica passado.", "Amanhã indica futuro."), ("O verbo nunca muda.", "O verbo muda com o tempo e a pessoa."),
                              ("Brinquei está no presente.", "Brinquei está no passado.")], "os verbos")),
            I("A", "discurso-direto-e-dialogo", "Discurso direto e diálogo", "Diálogo",
              "Usar dois-pontos, travessão e verbos de dizer para escrever diálogos em histórias.",
              "como escrever a fala dos personagens com dois-pontos e travessão e o sentido dos verbos de dizer",
              "Dois-pontos e travessão marcam a fala.", "Ana perguntou: — Você vem? O travessão abre a fala do personagem.",
              ["O narrador anuncia a fala com um verbo de dizer: disse, perguntou, respondeu, gritou.",
               "Depois do verbo vêm os dois-pontos; na linha seguinte, o travessão e a fala.",
               "Cada verbo de dizer mostra o jeito de falar: sussurrou (baixinho), gritou (alto)."],
              [("Pontue: Pedro gritou Cuidado", ["Verbo de dizer: gritou.", "Dois-pontos, travessão e exclamação."], "Pedro gritou: — Cuidado!")],
              [("Esquecer os dois-pontos.", "Ana disse: — …"), ("Usar hífen no lugar do travessão.", "O travessão (—) é mais longo que o hífen (-).")],
              [("O que é discurso direto?", "É quando o texto reproduz a fala do personagem, do jeito que ele falou."),
               ("Para que servem os verbos de dizer?", "Para mostrar quem fala e de que jeito: perguntou, respondeu, gritou, sussurrou.")],
              lambda K: std5(K, [("Pontue a fala", [(K.F(dialogo), 20)]),
                                 ("Verbos de dizer", DIZER, "O que significa dizer que alguém {k}?", "Qual verbo de dizer significa que a pessoa {v}?", dict(fe="{k}: {v}")),
                                 ("Os sinais do diálogo", SINAIS_DIAL, "Para que serve {k} no diálogo?", "Qual sinal {v}?", dict(fe="{k} {v}"))],
                             ["O travessão indica a fala do personagem.", "Os dois-pontos anunciam a fala.", "Sussurrou indica que alguém falou baixinho.",
                              "Gritou indica que alguém falou alto.", "Perguntou anuncia uma pergunta.", "No diálogo, o verbo de dizer mostra quem fala."],
                             [("O travessão separa itens de uma lista.", "O travessão marca a fala."), ("Sussurrou indica que alguém falou alto.", "Sussurrar é falar baixinho."),
                              ("A fala do personagem começa com ponto final.", "Começa com travessão."), ("Respondeu anuncia uma pergunta.", "Respondeu anuncia uma resposta."),
                              ("Não usamos dois-pontos antes da fala.", "Usamos dois-pontos antes da fala.")], "o diálogo")),
            I("L", "fabulas-e-contos", "Fábulas e contos", "Fábulas e contos",
              "Reconhecer os elementos da narrativa e a moral das fábulas, diferenciando fábulas e contos de fadas.",
              "personagens, tempo, espaço, conflito e desfecho, a moral das fábulas e a diferença entre fábula e conto de fadas",
              "Toda narrativa tem personagens, tempo e espaço.", "A fábula tem animais que falam e termina com uma moral.",
              ["Para entender uma história, pergunte: quem? quando? onde? qual é o problema? como terminou?",
               "A fábula é curta, tem animais com atitudes humanas e uma moral (um ensinamento).",
               "O conto de fadas tem magia, como fadas, bruxas e encantamentos."],
              [("Qual é a moral de «A lebre e a tartaruga»?", ["A tartaruga vence a corrida devagar, sem parar."], "Devagar e sempre se chega ao objetivo.")],
              [("Confundir o tempo com o espaço.", "Tempo: quando. Espaço: onde."), ("Achar que toda história tem moral.", "A moral é típica da fábula.")],
              [("Quem escreveu fábulas famosas?", "Esopo, na Grécia antiga, e La Fontaine, na França; no Brasil, Monteiro Lobato recontou muitas delas."),
               ("O que é o desfecho?", "É o final da história, quando o conflito se resolve.")],
              lambda K: std5(K, [("A moral da fábula", FAB, "Qual é a moral da fábula {k}?", "Qual fábula ensina isto: {v}", dict(fe="{k}: {v}")),
                                 ("Elementos da narrativa", ELEM, "O que é {k} numa história?", "Como se chama {v}?", dict(fe="{k}: {v}")),
                                 ("Fábula ou conto de fadas?", [(K.G2(PERS_FC, "Qual destes é {g}?", "Qual destes NÃO é {g}?", "{x} é {g}."), 20)])],
                             ["A fábula termina com uma moral.", "Na fábula, os animais falam.", "O espaço indica onde a história acontece.",
                              "O tempo indica quando a história acontece.", "Cinderela é personagem de um conto de fadas.", "O desfecho é o final da história."],
                             [("O espaço indica quando a história acontece.", "Espaço é onde; tempo é quando."), ("O conflito é o final da história.", "O conflito é o problema; o final é o desfecho."),
                              ("A cigarra é personagem de um conto de fadas.", "A cigarra é personagem de fábula."), ("Toda fábula começa com Era uma vez.", "Nem sempre; isso é comum nos contos de fadas."),
                              ("Na fábula A lebre e a tartaruga, a lebre vence.", "A tartaruga vence a corrida.")], "as narrativas")),
        ]
    if grade == "4-ano":
        return [
            I("A", "acentuacao", "Acentuação", "Acentuação",
              "Acentuar corretamente proparoxítonas, oxítonas, monossílabos tônicos e paroxítonas com as terminações mais comuns.",
              "por que as palavras têm acento: proparoxítonas, oxítonas em a, e, o, em, monossílabos e paroxítonas",
              "Toda proparoxítona é acentuada.", "Oxítonas em a, e, o (e em, ens) também: sofá, café, avô, também.",
              ["Descubra a sílaba tônica e classifique a palavra.", "Proparoxítona: sempre tem acento (lâmpada).",
               "Oxítona: tem acento se terminar em a, e, o, em ou ens, com ou sem s (sofá, cafés, avô, armazém).",
               "Paroxítona: tem acento se terminar em l, r, x, n, ps, i, us, um, ã ou ão (fácil, açúcar, lápis, órfão)."],
              [("Por que «sofá» tem acento?", ["so-FÁ: oxítona.", "Termina em a."], "oxítona terminada em a")],
              [("Acentuar todas as oxítonas.", "Oxítonas em i e u não têm acento: saci, tatu."), ("Esquecer o acento das proparoxítonas.", "Lâmpada, música, pássaro: sempre com acento.")],
              [("Por que casa não tem acento?", "É paroxítona terminada em a: esse tipo não se acentua."), ("Acento agudo e circunflexo são iguais?", "Não: o agudo marca som aberto (café), o circunflexo, fechado (avô).")],
              lambda K: std5(K, [("Por que tem acento?", [(K.P([(w, r) for w, r in ACENTO if r in RULES4], "Por que a palavra {k} tem acento?",
                                                               "Qual palavra é acentuada por esta regra: {v}?", fe="{k}: {v}"), 20)]),
                                 ("Acento certo", [(K.F(G.acentos(ACC4)), 20)]),
                                 ("Leva acento?", [(K.F(G.precisa(ACC4, NOACC, WHY)), 20)])],
                             ["Toda proparoxítona tem acento.", "Café tem acento por ser oxítona terminada em e.", "Lápis tem acento por ser paroxítona terminada em is.",
                              "Casa é paroxítona terminada em a e não tem acento.", "Pé é um monossílabo tônico terminado em e.", "Tatu é oxítona e não tem acento."],
                             [("Toda oxítona tem acento.", "Oxítonas em i e u, como tatu, não têm."), ("Lâmpada pode ser escrita sem acento.", "Toda proparoxítona é acentuada."),
                              ("Casa leva acento.", "Paroxítona terminada em a não leva acento."), ("Avô tem acento agudo.", "Avô tem circunflexo."),
                              ("Açúcar não tem acento.", "Paroxítona terminada em r tem acento.")], "a acentuação")),
            I("A", "ortografia-x-ch-g-j-s-z", "Ortografia: x, ch, g, j, s e z", "X ou CH, G ou J, S ou Z",
              "Escrever corretamente palavras com x e ch, g e j, s e z, sc, e e i, o e u.",
              "dúvidas de escrita com x e ch, g e j, s e z, sc, e/i e o/u",
              "Mesmo som, letras diferentes: consulte o dicionário.", "Depois de ditongo e de en-, use x: peixe, caixa, enxada.",
              ["Algumas regras ajudam: depois de ditongo (ei, ai, ou), use x: peixe, caixa, frouxo.",
               "Depois de en-, também x: enxada, enxame (mas encher, que vem de cheio).",
               "Palavras terminadas em -agem, -igem, -ugem se escrevem com g: viagem, vertigem, ferrugem.",
               "Substantivos que vêm de adjetivos levam -eza: belo → beleza, triste → tristeza."],
              [("Complete: pei__e", ["Depois do ditongo ei."], "peixe")],
              [("Escrever «enchada».", "Depois de en-, x: enxada."), ("Escrever «tijela».", "Escreve-se tigela, com g."),
               ("Escrever «princeza».", "Títulos de nobreza levam -esa: princesa, duquesa.")],
              [("Por que «encher» tem ch?", "Porque vem de cheio: a palavra mantém o ch da palavra de origem."), ("Como tirar a dúvida?", "Consulte o dicionário e preste atenção nas palavras da mesma família.")],
              lambda K: std5(K, [("X ou CH?", [(K.F(G.escrita(ORT4A)), 20)]), ("G ou J? S ou Z?", [(K.F(G.escrita(ORT4B)), 20)]),
                                 ("SC, E ou I, O ou U", [(K.F(G.escrita(ORT4C)), 20)])],
                             ["Peixe se escreve com x.", "Enxada se escreve com x.", "Tigela se escreve com g.", "Beleza se escreve com z.",
                              "Nascer se escreve com sc.", "Princesa se escreve com s."],
                             [("Chuva se escreve com x.", "Chuva se escreve com ch."), ("Laranja se escreve com g.", "Laranja se escreve com j."),
                              ("Menino se escreve minino.", "O certo é menino."), ("Azul se escreve com s.", "Azul se escreve com z."),
                              ("Piscina se escreve com ss.", "Piscina se escreve com sc.")], "a ortografia")),
            I("A", "genero-numero-e-grau", "Gênero, número e grau", "Gênero, número e grau",
              "Flexionar substantivos em gênero, número e grau: plurais das terminações -ão, -l, -m, -r, -s, diminutivos e aumentativos.",
              "plural das palavras terminadas em ão, l, m, r e s, diminutivo e aumentativo",
              "Plural tem regras pela terminação.", "Animal → animais; trem → trens; pão → pães; lápis não muda.",
              ["Terminadas em vogal: acrescente s (casa → casas).", "Em r, z e s (oxítonas): acrescente es (flor → flores, país → países).",
               "Em m: troque por ns (homem → homens). Em al, el, ol, ul: troque o l por is (animal → animais).",
               "Em ão há três plurais: -ões, -ães, -ãos (leão → leões, pão → pães, mão → mãos).",
               "Diminutivo indica tamanho pequeno ou carinho (casinha); aumentativo, tamanho grande (casarão)."],
              [("Plural de «papel»?", ["Termina em el.", "Troca l por is: papéis."], "papéis")],
              [("Escrever «animals».", "Em -al, troca o l por is: animais."), ("Escrever «homems».", "Em -m, troca por ns: homens.")],
              [("Por que «lápis» não muda?", "Paroxítonas terminadas em s não mudam no plural: o lápis, os lápis."),
               ("Diminutivo é só tamanho?", "Também pode mostrar carinho (mãezinha) ou desprezo, dependendo da situação.")],
              lambda K: std5(K, [("Plural", [(K.F(G.plural), 20)]),
                                 ("Diminutivo", DIM, "Qual é o diminutivo de {k}?", "De qual palavra {v} é o diminutivo?", dict(fe="{k} → {v}")),
                                 ("Aumentativo", AUM, "Qual é o aumentativo de {k}?", "De qual palavra {v} é o aumentativo?", dict(fe="{k} → {v}"))],
                             ["O plural de animal é animais.", "O plural de pão é pães.", "Lápis não muda no plural.", "Casarão é o aumentativo de casa.",
                              "O plural de homem é homens.", "Pezinho é o diminutivo de pé."],
                             [("O plural de flor é flors.", "É flores."), ("O plural de leão é leãos.", "É leões."), ("Casinha é o aumentativo de casa.", "Casinha é diminutivo."),
                              ("O plural de papel é papels.", "É papéis."), ("O plural de mão é mões.", "É mãos.")], "gênero, número e grau")),
            I("A", "verbos-conjugacoes-e-tempos", "Conjugações e tempos verbais", "Conjugações e tempos",
              "Reconhecer as três conjugações e conjugar verbos regulares e irregulares no presente, no pretérito perfeito, no pretérito imperfeito e no futuro do indicativo.",
              "as três conjugações (-ar, -er, -ir) e os tempos presente, pretérito perfeito, pretérito imperfeito e futuro",
              "Três conjugações: -ar, -er e -ir.", "Perfeito: ação acabada (cantei). Imperfeito: ação que se repetia (cantava).",
              ["Pelo infinitivo descobrimos a conjugação: cantar (1ª), vender (2ª), partir (3ª).",
               "Presente: canto. Pretérito perfeito: cantei. Pretérito imperfeito: cantava. Futuro: cantarei.",
               "Use o perfeito para algo que aconteceu e terminou; o imperfeito, para algo que acontecia com frequência ou durava."],
              [("«Antigamente, nós ____ no rio.» (nadar, pretérito imperfeito)", ["Nós + -ávamos."], "nadávamos")],
              [("Confundir perfeito e imperfeito.", "Ontem eu brinquei (acabou); quando criança eu brincava (repetia)."),
               ("Esquecer as mudanças de letra: «ficei».", "Fiquei: antes de e, o c vira qu.")],
              [("Pôr é de que conjugação?", "Da 2ª: vem do antigo «poer»."), ("O que é verbo irregular?", "É o que muda o radical ou as terminações, como fazer → fiz, ir → fui.")],
              lambda K: std5(K, [("Qual é a conjugação?", [(K.F(G.conjugacao_de), 20)]), ("Complete com o verbo", [(K.F(G.coniuga, ["pres", "pps", "pim", "fpr"]), 20)]),
                                 ("Qual é o tempo?", [(K.F(G.tempo_de, ["pres", "pps", "pim", "fpr"], None, True), 20)])],
                             ["Cantar é da 1ª conjugação.", "Vender é da 2ª conjugação.", "Partir é da 3ª conjugação.", "Cantei está no pretérito perfeito.",
                              "Cantava está no pretérito imperfeito.", "Cantarei está no futuro do presente."],
                             [("Partir é da 2ª conjugação.", "Termina em -ir: 3ª."), ("Cantava está no futuro.", "Está no pretérito imperfeito."),
                              ("Existem quatro conjugações.", "São três: -ar, -er e -ir."), ("Ficei é a forma correta de ficar.", "O certo é fiquei."),
                              ("Comerei está no pretérito perfeito.", "Está no futuro do presente.")], "as conjugações e os tempos verbais")),
            I("A", "pronomes", "Pronomes pessoais, possessivos e demonstrativos", "Pronomes",
              "Usar pronomes pessoais, possessivos e demonstrativos para retomar e situar elementos no texto.",
              "pronomes pessoais, possessivos (meu, seu, nosso) e demonstrativos (este, esse, aquele)",
              "Este: perto de mim. Esse: perto de você.", "Aquele: longe de nós dois. Meu, seu, nosso indicam posse.",
              ["Pessoais indicam as pessoas do discurso: eu, tu, ele, nós, vós, eles.", "Possessivos indicam posse: meu, teu, seu, nosso.",
               "Demonstrativos situam no espaço e no tempo: este (perto de quem fala), esse (perto de quem ouve), aquele (longe dos dois)."],
              [("«Me empresta ____ lápis que está com você?»", ["O lápis está com quem ouve."], "esse")],
              [("Usar este para algo que está com a outra pessoa.", "Perto de quem ouve: esse."), ("Confundir seu (dele) com meu.", "Meu é de quem fala; seu, de você ou dele.")],
              [("Isto e isso são pronomes?", "Sim: são demonstrativos invariáveis (isto, isso, aquilo)."), ("Seu pode ser ambíguo?", "Pode. Nesses casos, use dele ou dela.")],
              lambda K: std5(K, [("Tipos de pronome", [(K.G2(TIPOS_PRON, "Qual destas palavras é {g}?", "Qual destas palavras NÃO é {g}?", "{x} é {g}."), 20)]),
                                 ("Complete com o pronome", [(K.F(G.lacuna(PRONL)), 20)]),
                                 ("Troque pelo pronome", PRON, "Que pronome pode substituir {k}?", "Qual expressão pode ser trocada por {v}?", dict(fe="{k} → {v}", match=False))],
                             ["Este indica algo perto de quem fala.", "Esse indica algo perto de quem ouve.", "Aquele indica algo longe dos dois.",
                              "Meu é um pronome possessivo.", "Isto é um pronome demonstrativo.", "Nós é um pronome pessoal."],
                             [("Esse indica algo perto de quem fala.", "Perto de quem fala é este."), ("Meu é um pronome demonstrativo.", "Meu é possessivo."),
                              ("Aquele indica algo perto de quem ouve.", "Perto de quem ouve é esse."), ("Ela é um pronome possessivo.", "Ela é pessoal."),
                              ("Nosso é um pronome pessoal.", "Nosso é possessivo.")], "os pronomes")),
            I("A", "prefixos-e-sufixos", "Prefixos e sufixos", "Prefixos e sufixos",
              "Reconhecer prefixos e sufixos e o sentido que acrescentam às palavras.",
              "prefixos (in-, des-, re-, sub-…) e sufixos (-eiro, -mente, -oso, -al…) e o sentido que dão às palavras",
              "Prefixo vem antes; sufixo vem depois.", "In + feliz = infeliz. Pad + eiro = padeiro.",
              ["Prefixo é a parte colocada antes da palavra e muda o sentido: fazer → desfazer.", "Sufixo é a parte colocada depois e forma uma palavra nova: pão → padeiro.",
               "Conhecer o sentido do prefixo ou sufixo ajuda a entender palavras novas."],
              [("O que o prefixo re- indica em «reler»?", ["Ler de novo."], "repetição")],
              [("Achar que todo in- no começo é prefixo.", "Em inverno, o in- faz parte da palavra."), ("Confundir -eiro de profissão com -eira de árvore.", "Padeiro (profissão), goiabeira (árvore).")],
              [("Por que «impossível» tem im-?", "O prefixo in- vira im- antes de p e b: impossível, imbatível."), ("O que é derivação?", "É formar palavras novas com prefixos e sufixos.")],
              lambda K: std5(K, [("Prefixos", PREF, "Na palavra {k}, qual prefixo aparece?", "Qual palavra tem o prefixo {v}?", dict(fe="{k}: {v}")),
                                 ("Sufixos", SUF, "Na palavra {k}, qual sufixo aparece?", "Qual palavra tem o sufixo {v}?", dict(fe="{k}: {v}")),
                                 ("Prefixo ou sufixo?", [(K.G2(FORM, "Qual destas é {g}?", "Qual destas NÃO é {g}?", "{x} é {g}."), 20)])],
                             ["Infeliz tem o prefixo in-.", "Padeiro tem o sufixo -eiro.", "Reler significa ler de novo.", "Felizmente tem o sufixo -mente.",
                              "O prefixo des- indica ação contrária.", "Subsolo tem o prefixo sub-."],
                             [("Padeiro tem um prefixo.", "Padeiro tem o sufixo -eiro."), ("O prefixo re- indica negação.", "Re- indica repetição."),
                              ("Infeliz tem o sufixo -feliz.", "In- é prefixo; feliz é a palavra primitiva."), ("O sufixo -oso indica profissão.", "-oso indica cheio de."),
                              ("Prefixo vem no final da palavra.", "Prefixo vem antes; sufixo, depois.")], "prefixos e sufixos")),
            I("A", "discurso-direto-e-indireto", "Discurso direto e indireto", "Discurso direto e indireto",
              "Diferenciar discurso direto e indireto e transformar um no outro, ajustando pontuação, tempos verbais e pronomes.",
              "a diferença entre discurso direto e indireto e como passar de um para o outro",
              "Direto: a fala exata. Indireto: o narrador conta.", "Ana disse: — Estou com fome. → Ana disse que estava com fome.",
              ["No discurso direto, a fala aparece como foi dita, com dois-pontos e travessão (ou aspas).",
               "No indireto, o narrador conta o que foi dito, geralmente com que ou se, sem travessão.",
               "Ao passar para o indireto, ajuste os tempos (estou → estava), os pronomes (eu → ele) e as palavras de tempo (amanhã → no dia seguinte)."],
              [("Passe para o indireto: Lucas disse: — Eu gosto de futebol.", ["Tire o travessão, use que.", "Gosto → gostava."], "Lucas disse que gostava de futebol.")],
              [("Manter o travessão no indireto.", "No indireto não há travessão: Ana disse que…"), ("Esquecer de mudar o tempo do verbo.", "Estou → estava; vou → iria.")],
              [("Pergunta vira o quê no indireto?", "Usa se ou a própria palavra interrogativa: perguntou se eu iria; perguntou onde estava."),
               ("Qual é mais vivo?", "O direto deixa a cena mais viva; o indireto resume e organiza a fala.")],
              lambda K: std5(K, [("Do direto para o indireto", [(K.F(_dd), 20)]),
                                 ("Direto ou indireto?", [(K.G2({"em discurso direto": [a for a, b, c in DD], "em discurso indireto": [b for a, b, c in DD]},
                                                               "Qual destas frases está {g}?", None, "{x} está {g}."), 20)]),
                                 ("Verbos de dizer", DIZER, "O que significa dizer que alguém {k}?", "Qual verbo de dizer significa que a pessoa {v}?", dict(fe="{k}: {v}"))],
                             ["O discurso direto reproduz a fala do personagem.", "O discurso indireto não usa travessão.", "No indireto, estou pode virar estava.",
                              "No discurso direto usamos dois-pontos e travessão.", "Perguntou se é típico do discurso indireto.", "Amanhã pode virar no dia seguinte no indireto."],
                             [("O discurso indireto usa travessão.", "Quem usa travessão é o direto."), ("No indireto, a fala aparece exatamente como foi dita.", "Isso é o direto."),
                              ("Ana disse que estava com fome está em discurso direto.", "Está em discurso indireto."), ("No direto não há verbo de dizer.", "Em geral há: disse, perguntou."),
                              ("Ao passar para o indireto, nada muda.", "Mudam tempos verbais, pronomes e palavras de tempo.")], "o discurso direto e indireto")),
        ]
    return [
        I("A", "acentuacao-grafica", "Acentuação gráfica", "Acentuação gráfica",
          "Aplicar as regras de acentuação, incluindo hiatos, ditongos abertos e acentos diferenciais, conforme o Acordo Ortográfico em vigor.",
          "todas as regras de acento: proparoxítonas, oxítonas, paroxítonas, monossílabos, hiatos e ditongos abertos",
          "Acentue pela sílaba tônica e pela terminação.", "Hiato com i ou u tônico leva acento (saúde, país); ideia e voo não têm mais acento.",
          ["Proparoxítonas: todas têm acento.", "Oxítonas e monossílabos tônicos: acento em a, e, o (e em, ens nas oxítonas).",
           "Paroxítonas: acento em l, r, x, n, ps, i, us, um, ã, ão e ditongo crescente.",
           "Hiato: i e u tônicos sozinhos na sílaba levam acento (sa-ú-de), exceto antes de nh (ra-i-nha).",
           "Ditongos abertos éi, éu, ói só levam acento no fim da palavra: papéis, chapéu, herói; ideia e heroico não têm acento."],
          [("Por que «saúde» tem acento?", ["sa-ú-de: o u forma hiato com o a.", "U tônico sozinho na sílaba."], "hiato com u tônico")],
          [("Escrever «idéia».", "Desde o Acordo Ortográfico (2009), ideia não tem acento."), ("Escrever «raínha».", "Antes de nh o hiato não é acentuado: rainha.")],
          [("Por que «pôr» tem acento?", "É um acento diferencial: pôr (verbo) e por (preposição)."), ("Voo e enjoo têm acento?", "Não, perderam o acento com o Acordo Ortográfico.")],
          lambda K: std5(K, [("Por que tem acento?", [(K.P(ACENTO, "Por que a palavra {k} tem acento?", "Qual palavra é acentuada por esta regra: {v}?", fe="{k}: {v}"), 20)]),
                             ("Acento certo", [(K.F(G.acentos(ACC5)), 20)]),
                             ("Leva acento?", [(K.F(G.precisa(ACC5, NOACC, WHY)), 20)])],
                         ["Saúde tem acento por causa do hiato.", "Ideia não tem acento.", "Papéis tem acento no ditongo aberto final.", "Rainha não tem acento.",
                          "Pôr (verbo) tem acento diferencial.", "Toda proparoxítona é acentuada."],
                         [("Heroico tem acento.", "Depois do Acordo, heroico não tem acento."), ("Voo se escreve vôo.", "Escreve-se voo."),
                          ("País não tem acento.", "Tem: hiato com i tônico (pa-ís)."), ("Juiz tem acento.", "Juiz é oxítona em z: sem acento."),
                          ("Chapéu não tem acento.", "Tem: ditongo aberto éu no fim.")], "a acentuação")),
        I("A", "mal-mau-mas-mais-e-porques", "Mal ou mau, mas ou mais e os porquês", "Mal, mau, mas, mais e porquês",
          "Usar corretamente mal e mau, mas e mais, os quatro porquês e há, a e à.",
          "quando usar mal ou mau, mas ou mais, por que, porque, por quê, porquê e há, a ou à",
          "Mal ↔ bem. Mau ↔ bom.", "Mas = porém; mais = quantidade. Por que pergunta; porque explica.",
          ["Troque por bem ou bom: se couber bem, é mal; se couber bom, é mau.",
           "Troque por porém: se couber, é mas; se indicar quantidade (contrário de menos), é mais.",
           "Por que: pergunta. Porque: resposta. Por quê: no fim da frase. Porquê: substantivo (o porquê).",
           "Há indica tempo passado (= faz); a indica tempo futuro ou distância; à é a + a (crase)."],
          [("«Dormi ____ esta noite.»", ["Dormi bem? Sim: o contrário de bem é mal."], "mal")],
          [("Escrever «mau» no lugar de «mal».", "Teste: lobo bom → lobo mau; dormi bem → dormi mal."),
           ("Escrever «porque» em perguntas.", "Pergunta pede por que, separado.")],
          [("«Há dez anos» ou «a dez anos»?", "Há dez anos (tempo passado, = faz dez anos)."), ("Quando usar por quê?", "No fim da frase, antes de ponto: Você saiu por quê?")],
          lambda K: std5(K, [("Mal, mau, mas ou mais?", [(K.F(G.lac([(s, a, [x for x in ("mal", "mau", "mas", "mais") if x != a], e) for s, a, e in MMR])), 20)]),
                             ("Os porquês", [(K.F(G.lac([(s, a, [x for x in (("Por que", "Porque", "Por quê", "Porquê") if a[0].isupper() else ("por que", "porque", "por quê", "porquê")) if x != a], e)
                                                       for s, a, e in PQR])), 20)]),
                             ("Há, a ou à?", [(K.F(G.lac([(s, a, [x for x in (("Há", "A", "À", "Ah") if a[0].isupper() else ("há", "a", "à", "às") if a != "às" else ("há", "a", "à", "ah")) if x != a], e)
                                                         for s, a, e in HAR])), 20)])],
                         ["Mal é o contrário de bem.", "Mau é o contrário de bom.", "Mas indica oposição.", "Por que, separado, é usado em perguntas.",
                          "Há dez anos indica tempo passado.", "Porquê, junto e com acento, é um substantivo."],
                         [("Mau é o contrário de bem.", "Mau é o contrário de bom."), ("Mais indica oposição.", "Quem indica oposição é mas."),
                          ("Porque é usado em perguntas.", "Em perguntas usamos por que."), ("Daqui há duas horas está correto.", "Tempo futuro: daqui a duas horas."),
                          ("Por quê aparece no começo da frase.", "Por quê aparece no fim da frase.")], "mal, mau, mas, mais e os porquês",
                         mix=[(K.F(G.lac([(s, a, [x for x in ("mal", "mau", "mas", "mais") if x != a], e) for s, a, e in MMR])), 10),
                              (K.F(G.lac([(s, a, [x for x in (("Há", "A", "À", "Ah") if a[0].isupper() else ("há", "a", "à", "às") if a != "às" else ("há", "a", "à", "ah")) if x != a], e)
                                          for s, a, e in HAR])), 10)])),
        I("A", "classes-de-palavras", "Classes de palavras", "Classes de palavras",
          "Reconhecer as dez classes de palavras (substantivo, adjetivo, artigo, numeral, pronome, verbo, advérbio, preposição, conjunção e interjeição) e sua função na frase.",
          "as dez classes de palavras, o que cada uma faz e como reconhecê-las na frase",
          "São dez as classes de palavras.", "A mesma palavra muda de classe conforme a frase: o jantar (substantivo), vamos jantar (verbo).",
          ["Leia a frase inteira e pergunte o que a palavra faz ali.", "Dá nome? Substantivo. Caracteriza? Adjetivo. Indica ação? Verbo.",
           "Liga palavras? Preposição. Liga orações? Conjunção. Modifica o verbo? Advérbio. Expressa emoção? Interjeição."],
          [("Em «O menino correu depressa», qual é a classe de «depressa»?", ["Modifica o verbo correu: diz como."], "advérbio")],
          [("Confundir adjetivo com advérbio.", "Adjetivo acompanha o substantivo; advérbio modifica o verbo, o adjetivo ou outro advérbio."),
           ("Confundir artigo com numeral: um.", "Um livro (artigo) / um livro, não dois (numeral).")],
          [("Quantas classes de palavras existem?", "Dez: substantivo, adjetivo, artigo, numeral, pronome, verbo, advérbio, preposição, conjunção e interjeição."),
           ("Quais classes variam?", "Substantivo, adjetivo, artigo, numeral, pronome e verbo variam; as outras são invariáveis.")],
          lambda K: std5(K, [("Classe na frase", [(K.F(G.classe), 20)]), ("Qual é a classe?", [(K.G2(CLS5, "Qual destas palavras é {g}?", "Qual destas palavras NÃO é {g}?", "{x} é {g}."), 20)]),
                             ("O que cada classe faz", CLS_DEF, "O que faz {k}?", "Qual classe de palavras {v}?", dict(fe="{k} {v}"))],
                         ["Existem dez classes de palavras.", "O advérbio modifica o verbo.", "A preposição liga duas palavras.", "A interjeição expressa emoção.",
                          "O artigo vem antes do substantivo.", "A mesma palavra pode mudar de classe conforme a frase."],
                         [("Existem cinco classes de palavras.", "São dez."), ("A conjunção expressa emoção.", "Quem expressa emoção é a interjeição."),
                          ("O adjetivo modifica o verbo.", "Quem modifica o verbo é o advérbio."), ("Ontem é um substantivo.", "Ontem é advérbio de tempo."),
                          ("A preposição é variável.", "Preposição é invariável.")], "as classes de palavras")),
        I("A", "modos-verbais", "Modos verbais", "Modos verbais",
          "Reconhecer os modos indicativo, subjuntivo e imperativo e conjugar verbos no subjuntivo.",
          "indicativo (certeza), subjuntivo (possibilidade, desejo) e imperativo (ordem, pedido), com formas do subjuntivo",
          "Indicativo: certeza. Subjuntivo: possibilidade.", "Imperativo: ordem ou pedido. Talvez ele venha (subjuntivo); venha cá (imperativo).",
          ["Indicativo apresenta o fato como certo: ele estuda, estudou, estudará.",
           "Subjuntivo apresenta algo possível, desejado ou duvidoso: que eu estude, se eu estudasse, quando eu estudar.",
           "Imperativo dá ordens, faz pedidos ou dá conselhos: estude, não corra."],
          [("«Espero que você ____ à festa.» (vir)", ["Espero que…: subjuntivo.", "Presente do subjuntivo de vir: venha."], "venha")],
          [("Usar o indicativo depois de «talvez» e «espero que».", "Talvez ele venha; espero que você saiba."), ("Escrever «se eu ir».", "Futuro do subjuntivo de ir: se eu for.")],
          [("Quais são os tempos do subjuntivo?", "Presente (que eu cante), pretérito imperfeito (se eu cantasse) e futuro (quando eu cantar)."),
           ("O imperativo tem sujeito?", "Sim, mas ele costuma ficar oculto: (você) Feche a porta.")],
          lambda K: std5(K, [("Qual é o modo?", [(K.F(_modo), 20)]), ("Complete no subjuntivo", [(K.F(G.coniuga, ["sp", "si", "sf"], G.REG + G.IRRV), 20)]),
                             ("Qual é o tempo?", [(K.F(G.tempo_de, ["pres", "pps", "pim", "fpr", "sp", "si", "sf"]), 20)])],
                         ["Talvez ele venha está no subjuntivo.", "Feche a porta está no imperativo.", "O indicativo apresenta um fato como certo.",
                          "Se eu fosse é pretérito imperfeito do subjuntivo.", "Quando eu for é futuro do subjuntivo.", "O imperativo expressa ordem ou pedido."],
                         [("Ela estuda está no subjuntivo.", "Está no indicativo."), ("O subjuntivo dá ordens.", "Quem dá ordens é o imperativo."),
                          ("Se eu ir à festa está correto.", "O certo é se eu for."), ("Talvez ele vem está correto.", "Depois de talvez: talvez ele venha."),
                          ("O imperativo indica certeza.", "Quem indica certeza é o indicativo.")], "os modos verbais")),
        I("A", "concordancia", "Concordância verbal e nominal", "Concordância",
          "Fazer a concordância do verbo com o sujeito e do adjetivo, artigo e pronome com o substantivo.",
          "o verbo de acordo com o sujeito e o adjetivo de acordo com o substantivo",
          "O verbo concorda com o sujeito.", "O adjetivo concorda com o substantivo: as portas abertas.",
          ["Ache o sujeito (quem faz) e veja se está no singular ou no plural: os meninos jogam.", "Sujeito composto (Pedro e Ana) pede verbo no plural.",
           "Se eu faz parte do sujeito, o verbo vai para nós: eu e você somos.", "Adjetivo, artigo e pronome concordam em gênero e número com o substantivo."],
          [("«O menino e a menina estão ____.» (cansado)", ["Masculino e feminino juntos: masculino plural."], "cansados")],
          [("Escrever «haviam muitas pessoas».", "Haver = existir não vai para o plural: havia muitas pessoas."), ("Escrever «as casa».", "O plural vale para todas as palavras: as casas.")],
          [("E com coletivos?", "Com um coletivo no singular, o verbo fica no singular: a turma gostou."), ("Eu e ela: qual pessoa?", "Eu + outra pessoa = nós: eu e ela fomos.")],
          lambda K: std5(K, [("Concordância verbal", [(K.F(G.lac(CONCV)), 20)]), ("Concordância nominal", [(K.F(G.lac(CONCN)), 20)]),
                             ("Adjetivo na forma certa", [(K.F(conc_adj), 20)])],
                         ["O verbo concorda com o sujeito.", "Sujeito composto pede verbo no plural.", "Havia muitas pessoas está correto.", "Eu e você somos amigos está correto.",
                          "O adjetivo concorda com o substantivo.", "A turma gostou está correto."],
                         [("Haviam muitas pessoas está correto.", "Havia muitas pessoas."), ("Os menino chegou está correto.", "Os meninos chegaram."),
                          ("As portas aberto está correto.", "As portas abertas."), ("Eu e você são amigos está correto.", "Eu e você somos amigos."),
                          ("Sujeito composto pede verbo no singular.", "Pede verbo no plural.")], "a concordância",
                         mix=[(K.F(G.lac(CONCV)), 7), (K.F(G.lac(CONCN)), 6), (K.F(conc_adj), 7)])),
        I("A", "conjuncoes-e-coesao", "Conjunções e coesão", "Conjunções e coesão",
          "Usar conjunções e palavras de referência para ligar ideias e evitar repetições no texto.",
          "conjunções que indicam adição, oposição, causa, conclusão e tempo e palavras que retomam termos",
          "Conjunções ligam ideias e mostram a relação.", "Mas: oposição. Porque: causa. Por isso: conclusão. Quando: tempo.",
          ["Pergunte qual é a relação entre as ideias: soma, oposição, causa, conclusão, tempo, condição?",
           "Escolha o conectivo que expressa essa relação: e, mas, porque, por isso, quando, se.",
           "Para não repetir palavras, use pronomes e sinônimos que retomam o que já foi dito: Ana comprou um livro e o leu."],
          [("«Estava frio, ____ saí de casaco.»", ["Frio → casaco: consequência."], "por isso")],
          [("Usar mas para somar ideias.", "Mas indica oposição; para somar, use e."), ("Repetir a mesma palavra várias vezes.", "Retome com pronomes: ele, ela, o, a, esse.")],
          [("O que é coesão?", "É a ligação entre as partes do texto, feita com conectivos e palavras que retomam ideias."),
           ("Embora e mas indicam a mesma coisa?", "Os dois indicam oposição, mas embora pede verbo no subjuntivo: embora estivesse cansado…")],
          lambda K: std5(K, [("Qual conectivo?", [(K.F(G.lac(CONJL)), 20)]),
                             ("O que indica?", [(K.G2(CONJG, "Qual destas palavras ou expressões indica {g}?", "Qual destas NÃO indica {g}?", "{x} indica {g}."), 20)]),
                             ("A que se refere?", [(K.F(_ref), 20)])],
                         ["Mas indica oposição.", "Porque indica causa.", "Por isso indica conclusão.", "Quando indica tempo.", "Ou indica alternância.",
                          "Pronomes ajudam a evitar repetições."],
                         [("Mas indica adição.", "Mas indica oposição."), ("Portanto indica causa.", "Portanto indica conclusão."),
                          ("Quando indica oposição.", "Quando indica tempo."), ("Coesão é repetir a mesma palavra.", "Coesão é ligar bem as ideias, evitando repetições."),
                          ("Embora indica conclusão.", "Embora indica concessão (ideia contrária).")], "as conjunções e a coesão")),
        I("L", "linguagem-figurada", "Linguagem figurada", "Linguagem figurada",
          "Reconhecer comparação, metáfora, personificação, onomatopeia, hipérbole e expressões populares em sentido figurado.",
          "comparação, metáfora, personificação, onomatopeia, hipérbole, expressões populares e sentido literal e figurado",
          "Figurado: sentido diferente do literal.", "Ela é rápida como um raio (comparação). Ela é um raio (metáfora).",
          ["Sentido literal é o sentido comum da palavra; figurado é um sentido criado para expressar algo de outro jeito.",
           "Comparação usa como, feito, que nem; a metáfora compara sem essas palavras.",
           "Personificação dá ações humanas a coisas e animais; onomatopeia imita sons; hipérbole exagera."],
          [("«O vento cantava na janela.» Que figura é?", ["Vento não canta: ação humana dada a algo."], "personificação")],
          [("Confundir comparação com metáfora.", "Com como, feito ou que nem: comparação. Sem: metáfora."),
           ("Entender expressões ao pé da letra.", "Pisar na bola não tem nada a ver com bola: significa errar.")],
          [("Hipérbole é mentira?", "Não. É um exagero proposital para dar força à ideia: estou morrendo de fome."),
           ("Onde aparecem essas figuras?", "Em poemas, músicas, propagandas e na fala do dia a dia.")],
          lambda K: std5(K, [("Qual é a figura?", FIG5, "Que figura de linguagem aparece em: {k}", "Qual frase traz {v}?", dict(match=False, fe="{k} → {v}")),
                             ("Expressões populares", EXPR, "O que significa {k}?", "Qual expressão significa {v}?", dict(fe="{k}: {v}")),
                             ("Literal ou figurado?", [(K.G2(LIT, "Qual destas é {g}?", "Qual destas NÃO é {g}?", "{x} é {g}."), 20)])],
                         ["Seus olhos brilham como estrelas é uma comparação.", "O vento cantava é uma personificação.", "Tique-taque é uma onomatopeia.",
                          "Estou morrendo de fome é uma hipérbole.", "Pisar na bola significa errar.", "A metáfora compara sem usar como."],
                         [("A vida é uma viagem é uma onomatopeia.", "É uma metáfora."), ("Chorei rios de lágrimas é uma personificação.", "É uma hipérbole."),
                          ("Pagar o pato significa comprar um pato.", "Significa levar a culpa sem ter feito nada."), ("Comparação nunca usa como.", "A comparação usa como, feito ou que nem."),
                          ("Au, au é uma metáfora.", "É uma onomatopeia.")], "a linguagem figurada")),
    ]
