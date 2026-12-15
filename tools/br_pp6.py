# -*- coding: utf-8 -*-
"""Língua Portuguesa 6º e 7º ano（anos finais）。"""
from br_por import I, std5
import re
from br_sci import it, gq
import br_por_gen as G
import br_pp3 as P3

g = gq
ALL_T = ["pres", "pps", "pim", "fpr", "fpt", "sp", "si", "sf"]

# ------------------------------------------------------------ 6º ano
GEN_TIPO = {"um substantivo comum de dois gêneros": ["estudante", "artista", "jornalista", "dentista", "colega", "cliente", "jovem", "gerente", "atleta", "intérprete"],
            "um substantivo sobrecomum": ["criança", "pessoa", "indivíduo", "vítima", "cônjuge", "testemunha", "ídolo", "criatura"],
            "um substantivo epiceno": ["cobra", "jacaré", "onça", "tatu", "borboleta", "águia", "girafa", "tubarão", "baleia", "sabiá"]}
SUPERL = [("fácil", "facílimo"), ("difícil", "dificílimo"), ("feliz", "felicíssimo"), ("amigo", "amicíssimo"), ("pobre", "paupérrimo"), ("magro", "macérrimo"),
          ("sábio", "sapientíssimo"), ("cruel", "crudelíssimo"), ("doce", "dulcíssimo"), ("antigo", "antiquíssimo"), ("fiel", "fidelíssimo"), ("bom", "ótimo"),
          ("mau", "péssimo"), ("grande", "máximo"), ("pequeno", "mínimo"), ("célebre", "celebérrimo"), ("livre", "libérrimo"), ("nobre", "nobilíssimo"),
          ("agradável", "agradabilíssimo"), ("amável", "amabilíssimo"), ("capaz", "capacíssimo")]
LOCADJ = [("de criança", "infantil"), ("de pai", "paterno"), ("de mãe", "materno"), ("de chuva", "pluvial"), ("de rio", "fluvial"), ("de lua", "lunar"),
          ("de sol", "solar"), ("de estrela", "estelar"), ("de cabelo", "capilar"), ("de boca", "bucal"), ("de olho", "ocular"), ("sem cor", "incolor"),
          ("de ouro", "áureo"), ("de prata", "argênteo"), ("de fogo", "ígneo"), ("de neve", "níveo"), ("de gato", "felino"), ("de cão", "canino"),
          ("de cavalo", "equino"), ("de boi", "bovino"), ("de porco", "suíno"), ("de aluno", "discente"), ("de professor", "docente"), ("de cidade", "urbano"),
          ("de guerra", "bélico"), ("de verão", "estival"), ("de inverno", "hibernal"), ("de coração", "cardíaco"), ("de fígado", "hepático"), ("de rim", "renal"),
          ("de pulmão", "pulmonar"), ("de nariz", "nasal"), ("de dedo", "digital"), ("de chumbo", "plúmbeo"), ("de vidro", "vítreo"), ("de leite", "lácteo")]
ORDIN = [("1", "primeiro"), ("2", "segundo"), ("3", "terceiro"), ("4", "quarto"), ("5", "quinto"), ("6", "sexto"), ("7", "sétimo"), ("8", "oitavo"), ("9", "nono"),
         ("10", "décimo"), ("11", "décimo primeiro"), ("20", "vigésimo"), ("30", "trigésimo"), ("40", "quadragésimo"), ("50", "quinquagésimo"),
         ("60", "sexagésimo"), ("70", "septuagésimo"), ("80", "octogésimo"), ("90", "nonagésimo"), ("100", "centésimo"), ("1.000", "milésimo")]
MULTFRAC = [("o que é duas vezes maior", "dobro (duplo)"), ("o que é três vezes maior", "triplo"), ("o que é quatro vezes maior", "quádruplo"), ("o que é cinco vezes maior", "quíntuplo"),
            ("o que é seis vezes maior", "sêxtuplo"), ("o que é dez vezes maior", "décuplo"), ("o que é cem vezes maior", "cêntuplo"), ("1/2", "meio (metade)"), ("1/3", "um terço"),
            ("1/4", "um quarto"), ("1/10", "um décimo"), ("1/100", "um centésimo"), ("2/3", "dois terços"), ("3/4", "três quartos"), ("1/1000", "um milésimo")]
NUMT = {"um numeral cardinal": ["três", "dez", "cem", "mil", "vinte", "quinze", "duzentos", "oito"],
        "um numeral ordinal": ["primeiro", "terceiro", "sétimo", "vigésimo", "centésimo", "nono", "trigésimo", "segundo"],
        "um numeral multiplicativo": ["dobro", "triplo", "quádruplo", "quíntuplo", "décuplo", "cêntuplo", "duplo", "sêxtuplo"],
        "um numeral fracionário": ["metade", "um terço", "dois terços", "três quartos", "um décimo", "um centésimo", "dois quintos", "um milésimo"]}

ORC = [("Ana estudou.", 1), ("Ana estudou e passou de ano.", 2), ("Quando a chuva parou, saímos para brincar.", 2), ("Eu vou viajar amanhã.", 1),
       ("O menino chegou, tomou banho e jantou.", 3), ("Os pássaros cantam.", 1), ("Espero que você venha.", 2), ("Ela está estudando para a prova.", 1),
       ("Comprei pão, mas esqueci o leite.", 2), ("Fui ao mercado, comprei frutas e voltei para casa.", 3), ("Choveu.", 1), ("Se você quiser, eu ajudo.", 2),
       ("Pedro disse que viria, mas não veio.", 3), ("A professora pediu que os alunos lessem o texto.", 2), ("Nós temos de sair cedo.", 1),
       ("O cachorro latiu a noite toda.", 1), ("Corri, pulei, gritei e cansei.", 4), ("Ela sorriu quando viu o presente.", 2), ("Vamos começar a aula agora.", 1),
       ("Eles não sabiam onde estava a chave.", 2), ("Liguei para você porque estava preocupado.", 2), ("O sol nasceu, os galos cantaram e a cidade acordou.", 3),
       ("Nós devemos estudar mais.", 1), ("A cidade inteira comemorou a vitória.", 1)]
FRASE_T = {"uma frase nominal (sem verbo)": ["Socorro!", "Que dia lindo!", "Silêncio, por favor.", "Fogo!", "Bom dia!", "Atenção!", "Obrigado pela ajuda.", "Que susto!"],
           "uma oração (com verbo)": ["Choveu muito.", "Ana chegou cedo.", "Feche a porta!", "Venha aqui.", "Eu estudo.", "O sol brilha.", "Eles saíram.", "Está frio."]}
ORC_DEF = [("a frase", "enunciado com sentido completo, com ou sem verbo"), ("a oração", "enunciado que se organiza em torno de um verbo ou de uma locução verbal"),
           ("o período simples", "período formado por uma única oração"), ("o período composto", "período formado por duas ou mais orações"),
           ("a frase nominal", "frase sem verbo"), ("a locução verbal", "verbo auxiliar e verbo principal que funcionam como um só verbo"),
           ("o período", "frase formada por uma ou mais orações e terminada por pontuação final")]

TRAT = [("Vossa Excelência", "altas autoridades, como presidentes, governadores, ministros e juízes"), ("Vossa Santidade", "o papa"),
        ("Vossa Majestade", "reis e rainhas"), ("Vossa Alteza", "príncipes e princesas"), ("Vossa Senhoria", "pessoas tratadas com cerimônia, como diretores, em correspondência formal"),
        ("Vossa Magnificência", "reitores de universidades"), ("Vossa Eminência", "cardeais"), ("Vossa Reverendíssima", "sacerdotes"),
        ("você", "pessoas próximas, em situações informais")]
PRON6 = {"um pronome pessoal reto": ["eu", "tu", "ele", "ela", "nós", "vós", "eles", "elas"],
         "um pronome oblíquo": ["me", "te", "lhe", "nos", "vos", "lhes", "mim", "ti", "comigo", "contigo", "conosco"],
         "um pronome possessivo": ["meu", "teu", "seu", "nosso", "vosso", "minha", "nossa", "suas"],
         "um pronome demonstrativo": ["este", "esse", "aquele", "isto", "isso", "aquilo", "esta", "aquela"],
         "um pronome indefinido": ["alguém", "ninguém", "tudo", "nada", "algum", "nenhum", "cada", "qualquer", "outro", "vários"]}
PRONUSO = [("Este livro é para ____ ler.", "eu", ["mim", "me", "comigo"], "Antes de verbo no infinitivo, o pronome é sujeito: para eu ler."),
           ("Isso fica entre ____ e você.", "mim", ["eu", "me", "comigo"], "Depois de preposição usamos mim: entre mim e você."),
           ("Ela trouxe um presente para ____.", "mim", ["eu", "me", "comigo"], "Depois de preposição: para mim."),
           ("Você quer sair ____ hoje?", "comigo", ["com eu", "com mim", "me"], "Com + mim = comigo."),
           ("Ele foi ao cinema ____.", "conosco", ["com nós", "nos", "nosso"], "Com + nós = conosco."),
           ("Esta mesa é para ____ estudar.", "eu", ["mim", "me", "comigo"], "Para eu estudar: o pronome é sujeito do infinitivo."),
           ("A decisão cabe a ____.", "mim", ["eu", "me", "comigo"], "Depois de preposição: a mim."),
           ("Eles não terminariam o trabalho sem ____.", "mim", ["eu", "me", "comigo"], "Depois de preposição: sem mim."),
           ("Vossa Excelência ____ cansado?", "está", ["estais", "estás", "estou"], "Pronomes de tratamento levam o verbo para a 3ª pessoa: Vossa Excelência está."),
           ("Vossa Majestade e ____ comitiva chegaram.", "sua", ["vossa", "tua", "nossa"], "Com pronome de tratamento, o possessivo é de 3ª pessoa: sua."),
           ("Este segredo fica entre ____ e ti.", "mim", ["eu", "me", "tu"], "Depois de preposição: entre mim e ti."),
           ("O diretor pediu para ____ ajudar na festa.", "eu", ["mim", "me", "comigo"], "Pediu para eu ajudar: eu é sujeito de ajudar."),
           ("Ele pediu que ____ saíssemos mais cedo.", "nós", ["nos", "conosco", "nosso"], "Sujeito de saíssemos: nós."),
           ("Vossa Senhoria ____ assinar aqui?", "pode", ["podeis", "podes", "posso"], "Pronome de tratamento: verbo na 3ª pessoa."),
           ("Este assunto é só entre ____ e ela.", "mim", ["eu", "me", "comigo"], "Depois de preposição: entre mim e ela."),
           ("Para ____, o filme foi ótimo.", "mim", ["eu", "me", "comigo"], "Para mim = na minha opinião.")]

FIG6 = [("Seus olhos brilham como estrelas.", "uma comparação"), ("Ela é ágil feito um gato.", "uma comparação"),
        ("A vida é uma viagem.", "uma metáfora"), ("Aquele aluno é uma enciclopédia.", "uma metáfora"), ("Meu pai é uma rocha.", "uma metáfora"),
        ("Li Machado de Assis nas férias.", "uma metonímia"), ("Bebi dois copos de suco.", "uma metonímia"), ("O país inteiro torceu pela seleção.", "uma metonímia"),
        ("Ele faltou com a verdade.", "um eufemismo"), ("O avô partiu desta para melhor.", "um eufemismo"), ("Ela passou desta vida em paz.", "um eufemismo"),
        ("Que beleza! Você quebrou o vaso de novo.", "uma ironia"), ("Parabéns, chegou só duas horas atrasado!", "uma ironia"), ("Que aluno aplicado: não fez nenhuma lição.", "uma ironia"),
        ("Uns choram, outros riem.", "uma antítese"), ("O amor e o ódio andam juntos.", "uma antítese"), ("Era rico de afeto e pobre de dinheiro.", "uma antítese"),
        ("É um contentamento descontente.", "um paradoxo"), ("O silêncio ensurdecedor tomou conta da sala.", "um paradoxo"),
        ("O rato roeu a roupa do rei de Roma.", "uma aliteração"), ("Vozes veladas, veludosas vozes.", "uma aliteração"),
        ("O vento cantava na janela.", "uma personificação"), ("As estrelas piscavam para nós.", "uma personificação"),
        ("Estou morrendo de fome.", "uma hipérbole"), ("Chorei rios de lágrimas.", "uma hipérbole"),
        ("O relógio fazia tique-taque.", "uma onomatopeia"), ("Atchim! — espirrou o menino.", "uma onomatopeia"),
        ("Senti um cheiro doce no ar.", "uma sinestesia"), ("Ela tem uma voz quente e macia.", "uma sinestesia")]
FIGDEF = [("a comparação", "aproxima dois elementos com como, feito, que nem"), ("a metáfora", "compara sem usar palavra comparativa"),
          ("a metonímia", "troca uma palavra por outra com a qual tem relação próxima (autor pela obra, recipiente pelo conteúdo)"),
          ("o eufemismo", "suaviza uma ideia desagradável"), ("a ironia", "diz o contrário do que pensa, com intenção crítica ou humorística"),
          ("a antítese", "aproxima palavras de sentidos opostos"), ("o paradoxo", "une ideias opostas que parecem impossíveis juntas"),
          ("a aliteração", "repete sons consonantais"), ("a personificação", "atribui características humanas a seres não humanos"),
          ("a hipérbole", "exagera para dar força à ideia"), ("a onomatopeia", "imita sons"), ("a sinestesia", "mistura sensações de sentidos diferentes")]

NEWS = [("a manchete", "título principal da notícia, em destaque"), ("a linha fina", "frase logo abaixo da manchete que complementa a informação"),
        ("o lide", "primeiro parágrafo, que responde o quê, quem, quando, onde, como e por quê"), ("o corpo da notícia", "parte que desenvolve os detalhes do fato"),
        ("a legenda", "texto curto que explica uma foto"), ("o intertítulo", "pequeno título que divide o texto em partes"),
        ("a fonte", "pessoa ou documento de onde vem a informação")]
LIDES = [{"t": "Bombeiros resgataram três pescadores na manhã de ontem, no litoral de Ilhéus, depois que o barco virou durante uma tempestade.",
          "Quem?": "Bombeiros", "O quê?": "resgataram três pescadores", "Quando?": "na manhã de ontem", "Onde?": "no litoral de Ilhéus",
          "Por quê?": "depois que o barco virou durante uma tempestade"},
         {"t": "A prefeitura de Campinas inaugurou na segunda-feira uma biblioteca no bairro Taquaral para ampliar o acesso à leitura.",
          "Quem?": "A prefeitura de Campinas", "O quê?": "inaugurou uma biblioteca", "Quando?": "na segunda-feira", "Onde?": "no bairro Taquaral",
          "Por quê?": "para ampliar o acesso à leitura"},
         {"t": "Estudantes de uma escola de Belém plantaram 500 mudas de árvores no sábado, na margem do rio Guamá, para recuperar a mata ciliar.",
          "Quem?": "Estudantes de uma escola de Belém", "O quê?": "plantaram 500 mudas de árvores", "Quando?": "no sábado", "Onde?": "na margem do rio Guamá",
          "Por quê?": "para recuperar a mata ciliar"},
         {"t": "Um temporal derrubou dezenas de árvores em Porto Alegre na noite de terça-feira e deixou bairros sem energia.",
          "Quem?": "Um temporal", "O quê?": "derrubou dezenas de árvores", "Quando?": "na noite de terça-feira", "Onde?": "em Porto Alegre",
          "Por quê?": "deixou bairros sem energia"},
         {"t": "A seleção feminina de vôlei venceu o Japão ontem, em Tóquio, com um ponto decisivo no último set.",
          "Quem?": "A seleção feminina de vôlei", "O quê?": "venceu o Japão", "Quando?": "ontem", "Onde?": "em Tóquio", "Como?": "com um ponto decisivo no último set"},
         {"t": "Pesquisadores da universidade federal descobriram em março, no Parque Nacional da Serra da Capivara, novas pinturas rupestres usando drones.",
          "Quem?": "Pesquisadores da universidade federal", "O quê?": "descobriram novas pinturas rupestres", "Quando?": "em março",
          "Onde?": "no Parque Nacional da Serra da Capivara", "Como?": "usando drones"}]
GENJOR = [("a notícia", "relata um fato recente de forma objetiva"), ("a reportagem", "aprofunda um tema com pesquisa, entrevistas e dados"),
          ("a entrevista", "apresenta perguntas e respostas com alguém"), ("o artigo de opinião", "defende o ponto de vista do autor, que assina o texto"),
          ("o editorial", "apresenta a opinião do próprio jornal"), ("a charge", "desenho humorístico que critica um fato atual"),
          ("a tirinha", "sequência curta de quadrinhos, geralmente com humor"), ("a crônica", "texto curto que comenta um fato do cotidiano de modo leve ou reflexivo"),
          ("os classificados", "anúncios curtos de compra, venda e serviços"), ("a carta do leitor", "texto em que o leitor opina sobre uma matéria publicada")]


def lide(R):
    L = R.choice(LIDES)
    keys = [k for k in L if k != "t"]
    k = R.choice(keys)
    w = [L[x] for x in keys if x != k]
    if R.random() < 0.5:
        return it("No lide %s, que trecho responde à pergunta %s?" % (g(L["t"]), g(k)), L[k], R.sample(w, 3),
                  "%s responde a %s." % (g(L[k]), g(k)))
    others = [x for x in ("Quem?", "O quê?", "Quando?", "Onde?", "Por quê?", "Como?") if x != k]
    return it("No lide %s, o trecho %s responde a qual pergunta?" % (g(L["t"]), g(L[k])), k, R.sample(others, 3),
              "%s responde a %s." % (g(L[k]), g(k)))


def orac(R):
    s, n = R.choice(ORC)
    r = R.random()
    if r < 0.6:
        return it("Quantas orações tem o período %s?" % g(s), str(n), G.nums(n), "Cada verbo ou locução verbal forma uma oração: %s." % ("uma oração" if n == 1 else "%d orações" % n))
    kind = "simples" if r < 0.8 else "composto"
    good = [x for x, k in ORC if (k == 1) == (kind == "simples")]
    bad = [x for x, k in ORC if (k == 1) != (kind == "simples")]
    a = R.choice(good)
    return it("Qual destes é um período %s?" % kind, a, R.sample(bad, 3),
              "Período simples tem uma só oração; composto tem duas ou mais. %s é %s." % (g(a), kind))


# ------------------------------------------------------------ 7º ano
SUJ = [("Os alunos chegaram cedo.", "sujeito simples"), ("A chuva molhou a roupa.", "sujeito simples"), ("Meu irmão mais velho viajou.", "sujeito simples"),
       ("O vento derrubou a árvore.", "sujeito simples"), ("Ela comprou pão.", "sujeito simples"),
       ("Pedro e Ana estudam juntos.", "sujeito composto"), ("O cão e o gato dormiram.", "sujeito composto"), ("Pais e filhos participaram da festa.", "sujeito composto"),
       ("A professora e os alunos visitaram o museu.", "sujeito composto"), ("Arroz, feijão e salada estavam na mesa.", "sujeito composto"),
       ("Chegamos cedo à escola.", "sujeito oculto (desinencial)"), ("Comprei um livro novo.", "sujeito oculto (desinencial)"), ("Fizeste a lição?", "sujeito oculto (desinencial)"),
       ("Saímos depois do almoço.", "sujeito oculto (desinencial)"), ("Estudarei para a prova.", "sujeito oculto (desinencial)"),
       ("Roubaram minha bicicleta.", "sujeito indeterminado"), ("Falaram mal de você.", "sujeito indeterminado"), ("Precisa-se de vendedores.", "sujeito indeterminado"),
       ("Bateram à porta.", "sujeito indeterminado"), ("Vive-se bem nesta cidade.", "sujeito indeterminado"),
       ("Choveu muito ontem.", "oração sem sujeito"), ("Há muitos livros na estante.", "oração sem sujeito"), ("Faz muito calor no verão.", "oração sem sujeito"),
       ("Nevou no sul.", "oração sem sujeito"), ("Trovejou durante a noite.", "oração sem sujeito"), ("Está frio hoje.", "oração sem sujeito")]
SUJ_EX = {"sujeito simples": "Um só núcleo.", "sujeito composto": "Dois ou mais núcleos.", "sujeito oculto (desinencial)": "Não aparece, mas a terminação do verbo o indica.",
          "sujeito indeterminado": "Não se sabe ou não se quer dizer quem pratica a ação (verbo na 3ª pessoa do plural ou com -se).",
          "oração sem sujeito": "Verbos impessoais: fenômenos da natureza, haver no sentido de existir, fazer e estar indicando tempo ou clima."}
NUCLEO = [("Os meus dois primos", "primos", "chegaram de viagem."), ("A casa amarela da esquina", "casa", "foi vendida."),
          ("O vento forte de ontem", "vento", "derrubou a placa."), ("Aquela menina simpática", "menina", "ganhou o concurso."),
          ("Os alunos do sexto ano", "alunos", "visitaram o museu."), ("A professora de música", "professora", "trouxe um violão."),
          ("Um cachorro muito brincalhão", "cachorro", "apareceu no quintal."), ("As antigas fotos da família", "fotos", "estão na gaveta."),
          ("O time de vôlei da escola", "time", "venceu o torneio."), ("A bicicleta nova de Pedro", "bicicleta", "sumiu."),
          ("Muitas pessoas da cidade", "pessoas", "assistiram ao desfile."), ("O cheiro do bolo de cenoura", "cheiro", "invadiu a casa."),
          ("Minhas duas irmãs mais novas", "irmãs", "dormem cedo."), ("O velho barco de pesca", "barco", "afundou."),
          ("A luz forte do farol", "luz", "ilumina o mar."), ("O canto alegre dos pássaros", "canto", "acordou a vila."),
          ("As ondas enormes do mar", "ondas", "assustaram os banhistas."), ("Um grupo de turistas japoneses", "grupo", "visitou o Pelourinho."),
          ("A nova diretora da escola", "diretora", "chegou cedo."), ("Os primeiros raios de sol", "raios", "entraram pela janela."),
          ("O irmão caçula de Ana", "irmão", "aprendeu a ler."), ("Muitos moradores do bairro", "moradores", "plantaram árvores."),
          ("A velha ponte de madeira", "ponte", "desabou com a chuva."), ("O pequeno gato cinzento", "gato", "subiu no telhado."),
          ("As cores vivas do quadro", "cores", "chamaram atenção."), ("O barulho dos fogos", "barulho", "assustou o cachorro."),
          ("Uma chuva forte de granizo", "chuva", "caiu à tarde."), ("Os dois times finalistas", "times", "entraram em campo."),
          ("Os livros de aventura", "livros", "são os meus favoritos."),
          ("A turma inteira do terceiro ano", "turma", "cantou no festival."), ("O sorriso daquela criança", "sorriso", "alegrou todos.")]
STOPN = {"o", "a", "os", "as", "um", "uma", "de", "do", "da", "dos", "das", "meu", "meus", "minhas", "minha", "muito", "mais", "daquela"}


def nucleo(R):
    s, n, rest = R.choice(NUCLEO)
    cand = sorted({w for w in s.split() if w.lower() not in STOPN and w != n} | {rest.split()[0].strip(".")})
    if len(cand) < 3:
        return None
    return it("Qual é o núcleo do sujeito em %s?" % g(s + " " + rest), n, R.sample(cand, 3),
              "O sujeito é %s; a palavra principal (núcleo) é %s." % (g(s), g(n)))


PRED = [("Os meninos jogaram bola.", "predicado verbal"), ("Ana comprou flores.", "predicado verbal"), ("O avião decolou.", "predicado verbal"),
        ("Choveu forte.", "predicado verbal"), ("Todos aplaudiram o espetáculo.", "predicado verbal"), ("O pedreiro construiu o muro.", "predicado verbal"),
        ("A noite estava fria.", "predicado nominal"), ("Pedro é muito alto.", "predicado nominal"), ("As crianças ficaram tristes.", "predicado nominal"),
        ("O céu continua nublado.", "predicado nominal"), ("Ela parece cansada.", "predicado nominal"), ("A prova foi difícil.", "predicado nominal"),
        ("Os alunos saíram felizes.", "predicado verbo-nominal"), ("O time voltou vitorioso.", "predicado verbo-nominal"), ("Ana chegou atrasada.", "predicado verbo-nominal"),
        ("O juiz considerou o réu culpado.", "predicado verbo-nominal"), ("A menina acordou assustada.", "predicado verbo-nominal"),
        ("Elegemos Ana representante.", "predicado verbo-nominal"), ("O professor entrou sorridente.", "predicado verbo-nominal"),
        ("Os turistas chegaram exaustos.", "predicado verbo-nominal"), ("A plateia aplaudiu emocionada.", "predicado verbo-nominal"),
        ("O menino dormiu tranquilo.", "predicado verbo-nominal"), ("Os jogadores deixaram o campo cansados.", "predicado verbo-nominal"),
        ("O dia amanheceu chuvoso.", "predicado verbo-nominal"),
        ("O bolo está delicioso.", "predicado nominal"), ("Meu primo tornou-se cozinheiro.", "predicado nominal"), ("A biblioteca continua fechada.", "predicado nominal"),
        ("As ruas ficaram alagadas.", "predicado nominal"), ("Minha avó é professora.", "predicado nominal"), ("O mar permanecia calmo.", "predicado nominal"),
        ("A turma plantou vinte árvores.", "predicado verbal"), ("O cachorro latiu a noite toda.", "predicado verbal"), ("Nós vimos o eclipse.", "predicado verbal"),
        ("O carteiro entregou a carta.", "predicado verbal"), ("Ventou muito à tarde.", "predicado verbal"), ("Lucas encontrou a chave.", "predicado verbal")]
PRED_EX = {"predicado verbal": "O núcleo é um verbo de ação (ou fenômeno), sem predicativo.",
           "predicado nominal": "Verbo de ligação + predicativo do sujeito: o núcleo é o predicativo.",
           "predicado verbo-nominal": "Tem dois núcleos: um verbo de ação e um predicativo."}
VL = {"um verbo de ligação": ["ser", "estar", "parecer", "permanecer", "continuar", "tornar-se", "virar", "ficar"],
      "um verbo de ação": ["correr", "comprar", "escrever", "construir", "pular", "entregar", "cozinhar", "pintar"]}
TRANS = [("O bebê <b>dormiu</b>.", "verbo intransitivo"), ("Os pássaros <b>voaram</b>.", "verbo intransitivo"), ("A flor <b>murchou</b>.", "verbo intransitivo"),
         ("Todos <b>riram</b>.", "verbo intransitivo"), ("O trem <b>partiu</b> cedo.", "verbo intransitivo"),
         ("Ana <b>comprou</b> um vestido.", "verbo transitivo direto"), ("Eu <b>li</b> o livro.", "verbo transitivo direto"), ("O cachorro <b>mordeu</b> o osso.", "verbo transitivo direto"),
         ("Nós <b>vimos</b> o eclipse.", "verbo transitivo direto"), ("Ele <b>escreveu</b> um poema.", "verbo transitivo direto"),
         ("Eu <b>gosto</b> de música.", "verbo transitivo indireto"), ("Todos <b>obedecem</b> às regras.", "verbo transitivo indireto"), ("Ela <b>precisa</b> de ajuda.", "verbo transitivo indireto"),
         ("Nós <b>confiamos</b> em você.", "verbo transitivo indireto"), ("O aluno <b>assistiu</b> ao filme.", "verbo transitivo indireto"),
         ("Pedro <b>deu</b> um presente à mãe.", "verbo transitivo direto e indireto"), ("Ela <b>emprestou</b> o livro ao colega.", "verbo transitivo direto e indireto"),
         ("O professor <b>entregou</b> as provas aos alunos.", "verbo transitivo direto e indireto"), ("Eu <b>contei</b> a novidade para minha avó.", "verbo transitivo direto e indireto"),
         ("Ana <b>pediu</b> ajuda ao vizinho.", "verbo transitivo direto e indireto"),
         ("O dia <b>está</b> lindo.", "verbo de ligação"), ("Ele <b>parece</b> cansado.", "verbo de ligação"), ("A sala <b>ficou</b> vazia.", "verbo de ligação"),
         ("Ela <b>é</b> médica.", "verbo de ligação")]
TRANS_EX = {"verbo intransitivo": "Tem sentido completo, não precisa de complemento.", "verbo transitivo direto": "Pede complemento sem preposição (objeto direto).",
            "verbo transitivo indireto": "Pede complemento com preposição (objeto indireto).", "verbo transitivo direto e indireto": "Pede os dois complementos.",
            "verbo de ligação": "Liga o sujeito a uma característica ou estado (predicativo)."}
ADVT = {"tempo": ["ontem", "hoje", "amanhã", "sempre", "nunca", "cedo", "tarde", "já"], "lugar": ["aqui", "ali", "lá", "longe", "perto", "dentro", "fora", "atrás"],
        "modo": ["bem", "mal", "depressa", "devagar", "assim", "calmamente", "rapidamente"], "intensidade": ["muito", "pouco", "bastante", "tão", "demais", "quase"],
        "negação": ["não", "nem", "tampouco"], "afirmação": ["sim", "certamente", "realmente", "decerto"], "dúvida": ["talvez", "provavelmente", "possivelmente", "acaso"]}
LOCADV = [("às pressas", "modo"), ("de repente", "modo"), ("à toa", "modo"), ("de cor", "modo"), ("à noite", "tempo"), ("de vez em quando", "tempo"),
          ("às vezes", "tempo"), ("em breve", "tempo"), ("à esquerda", "lugar"), ("de perto", "lugar"), ("por aqui", "lugar"), ("sem dúvida", "afirmação"),
          ("com certeza", "afirmação"), ("de modo algum", "negação"), ("de jeito nenhum", "negação"), ("por acaso", "dúvida"), ("pouco a pouco", "modo")]
ADJC = [("Chegamos <b>ontem</b>.", "tempo"), ("Ele mora <b>em Manaus</b>.", "lugar"), ("Ela falou <b>com calma</b>.", "modo"), ("Faltou à aula <b>por causa da febre</b>.", "causa"),
        ("Viajei <b>com meus avós</b>.", "companhia"), ("Cortou o pão <b>com a faca</b>.", "instrumento"), ("Estudou <b>para a prova</b>.", "finalidade"),
        ("O filme é <b>muito</b> longo.", "intensidade"), ("Voltaremos <b>no domingo</b>.", "tempo"), ("Os livros estão <b>na estante</b>.", "lugar"),
        ("Respondeu <b>educadamente</b>.", "modo"), ("Tremia <b>de frio</b>.", "causa"), ("Saiu <b>com os amigos</b>.", "companhia"), ("Escreveu <b>a lápis</b>.", "instrumento"),
        ("Trabalha <b>para o sustento da família</b>.", "finalidade"), ("Correu <b>demais</b>.", "intensidade"), ("<b>À noite</b>, o céu ficou estrelado.", "tempo"),
        ("Nadamos <b>no rio</b>.", "lugar"), ("Entrou <b>em silêncio</b>.", "modo"), ("Abriu a porta <b>com a chave</b>.", "instrumento")]
CONTR = [("de + o", "do"), ("de + a", "da"), ("em + o", "no"), ("em + a", "na"), ("a + o", "ao"), ("a + a", "à"), ("por + o", "pelo"), ("por + a", "pela"),
         ("de + este", "deste"), ("em + esse", "nesse"), ("de + aquele", "daquele"), ("a + aquele", "àquele"), ("em + um", "num"), ("de + ele", "dele"),
         ("de + aqui", "daqui"), ("em + isto", "nisto"), ("a + onde", "aonde"), ("de + ela", "dela")]
PREPL = [("Gosto ____ chocolate.", "de", ["em", "com", "para"], "Gostar pede a preposição de."), ("Moro ____ uma casa azul.", "em", ["de", "com", "por"], "Morar em."),
         ("Saí ____ guarda-chuva e me molhei.", "sem", ["com", "para", "de"], "“Sem” indica ausência."), ("Viajei ____ meus pais.", "com", ["sem", "de", "sobre"], "Com indica companhia."),
         ("Este presente é ____ você.", "para", ["de", "em", "sob"], "Para indica destino."), ("Fiquei em casa ____ causa da chuva.", "por", ["para", "de", "com"], "Por causa de: causa."),
         ("Estudei ____ as três da tarde.", "até", ["entre", "sob", "desde"], "Até indica limite."), ("Os livros estão ____ as duas cadeiras.", "entre", ["até", "sem", "após"], "Entre: no meio de duas coisas."),
         ("Ele lutou ____ a injustiça.", "contra", ["para", "sem", "até"], "Contra indica oposição."), ("Ele trabalha ____ segunda a sexta.", "de", ["em", "por", "com"], "De… a…: intervalo."),
         ("O gato dormia ____ a cama, escondido embaixo dela.", "sob", ["sobre", "entre", "com"], "Sob = embaixo de."),
         ("O livro está ____ a mesa, em cima dela.", "sobre", ["sob", "entre", "sem"], "Sobre = em cima de."),
         ("Moramos aqui ____ 2015.", "desde", ["até", "entre", "sob"], "Desde indica ponto de partida no tempo."),
         ("Depois de tudo, ficou ____ o pai a decisão.", "com", ["sem", "sob", "após"], "Com o pai = em poder do pai."),
         ("O réu ficou calado ____ o juiz.", "perante", ["após", "sob", "desde"], "Perante = diante de."),
         ("Saímos ____ o almoço.", "após", ["perante", "sob", "contra"], "Após = depois de.")]
PREPG = {"uma preposição": ["a", "ante", "até", "após", "com", "contra", "de", "desde", "em", "entre", "para", "perante", "por", "sem", "sob", "sobre"],
         "uma conjunção": ["e", "mas", "ou", "porque", "embora", "quando", "nem", "porém", "contudo", "portanto"]}
HIPER = [("o cão", "o animal"), ("a rosa", "a flor"), ("a maçã", "a fruta"), ("o carro", "o veículo"), ("o violão", "o instrumento"), ("o futebol", "o esporte"),
         ("o martelo", "a ferramenta"), ("o português", "a língua"), ("a cadeira", "o móvel"), ("o tubarão", "o peixe"), ("o abacateiro", "a árvore"),
         ("a camisa", "a roupa"), ("o ônibus", "o transporte"), ("o médico", "o profissional"), ("a geladeira", "o eletrodoméstico"), ("o ipê", "a árvore"),
         ("o sabiá", "a ave"), ("o romance", "o livro"), ("o arroz", "o alimento"), ("Recife", "a capital pernambucana")]
CONECT = [("além disso", "adição"), ("ademais", "adição"), ("também", "adição"), ("contudo", "oposição"), ("entretanto", "oposição"), ("no entanto", "oposição"),
          ("portanto", "conclusão"), ("logo", "conclusão"), ("por conseguinte", "conclusão"), ("porque", "causa"), ("visto que", "causa"), ("já que", "causa"),
          ("embora", "concessão"), ("ainda que", "concessão"), ("caso", "condição"), ("desde que (= se)", "condição"), ("para que", "finalidade"),
          ("a fim de que", "finalidade"), ("à medida que", "proporção"), ("conforme", "conformidade"), ("assim como", "comparação"),
          ("em primeiro lugar", "sequência"), ("em seguida", "sequência"), ("por fim", "sequência")]
FATO = ["O Brasil tem 26 estados e o Distrito Federal.", "A água ferve a 100 °C ao nível do mar.", "O rio Amazonas deságua no oceano Atlântico.",
        "Brasília foi inaugurada em 1960.", "O jogo terminou empatado em 2 a 2.", "A biblioteca abre às oito horas.", "O livro tem 200 páginas.",
        "Ontem choveu 40 milímetros na cidade.", "A Terra gira em torno do Sol.", "O ingresso custa 20 reais.", "A escola tem 300 alunos matriculados.",
        "O censo registrou aumento da população idosa."]
OPINIAO = ["Esse é o melhor filme do ano.", "O inverno é a estação mais agradável.", "Ler é mais divertido do que ver televisão.",
           "A cidade ficou mais bonita com a nova praça.", "Matemática é a matéria mais difícil.", "Esse livro é chato.", "O time jogou muito mal.",
           "Acredito que a reforma foi um erro.", "Na minha opinião, o uniforme deveria mudar.", "Pizza é a comida mais gostosa do mundo.",
           "O novo prédio é feio.", "Todos deveriam praticar esportes."]
GENARG = [("o artigo de opinião", "texto assinado em que o autor defende um ponto de vista sobre um tema atual"),
          ("o editorial", "texto que expressa a opinião do próprio jornal, geralmente sem assinatura"),
          ("a carta do leitor", "texto em que o leitor comenta uma matéria publicada"), ("a resenha crítica", "texto que apresenta e avalia uma obra, como um livro ou um filme"),
          ("o debate regrado", "discussão oral com regras, mediador e tempo de fala"), ("o anúncio publicitário", "texto que busca convencer o público a consumir um produto"),
          ("o abaixo-assinado", "documento coletivo que faz uma reivindicação"), ("a notícia", "relato objetivo de um fato recente")]
MARC = {"uma expressão que introduz opinião": ["Na minha opinião", "Acredito que", "Penso que", "Para mim", "Considero que", "A meu ver", "Sinceramente, acho que"],
        "uma expressão que introduz um dado ou fato": ["Segundo o IBGE", "De acordo com a pesquisa", "Os dados mostram que", "Conforme o relatório",
                                                      "O censo registrou que", "O documento informa que", "Em 1960"]}


def _cls(rows, ex, q, back=None):
    def mk(R):
        s, a = R.choice(rows)
        vals = sorted({v for _, v in rows})
        if back and R.random() < 0.4:
            good = s
            bad = [x for x, v in rows if v != a]
            return it(back.format(v=a), good, R.sample(bad, 3), "%s %s" % (cap1(a), ex[a]) if ex else "Na frase “%s”, o termo destacado indica <b>%s</b>." % (good, a))
        return it(q.format(k=s), a, R.sample([v for v in vals if v != a], 3), ex[a] if ex else "Na frase “%s”, o termo destacado indica <b>%s</b>." % (s, a))
    return mk


# frases marcadas: [trecho|função]
TB = ["[A noite|s] [estava|v] [fria|ps].", "[Pedro|s] [é|v] [muito alto|ps].", "[As crianças|s] [ficaram|v] [tristes|ps] [depois do jogo|aa].",
      "[O céu|s] [continua|v] [nublado|ps] [hoje|aa].", "[Ela|s] [parece|v] [cansada|ps] [nesta manhã|aa].", "[A prova de ontem|s] [foi|v] [difícil|ps].",
      "[Os alunos|s] [saíram|v] [felizes|ps] [da escola|aa].", "[O time|s] [voltou|v] [vitorioso|ps] [para casa|aa].", "[Minha avó|s] [é|v] [professora|ps].",
      "[O mar|s] [estava|v] [agitado|ps] [naquela tarde|aa].", "[A sala|s] [permaneceu|v] [vazia|ps] [durante as férias|aa].", "[Meu irmão|s] [virou|v] [jogador de futebol|ps].",
      "[Ana|s] [chegou|v] [atrasada|ps] [à reunião|aa].", "[A menina|s] [acordou|v] [assustada|ps] [com o trovão|aa].", "[Esta rua|s] [é|v] [muito tranquila|ps].",
      "[Os jogadores|s] [ficaram|v] [cansados|ps] [no fim da partida|aa].",
      "[Ana|s] [comprou|v] [um vestido novo|od] [na feira|aa].", "[Eu|s] [li|v] [o livro inteiro|od] [ontem|aa].", "[O cachorro|s] [enterrou|v] [o osso|od] [no quintal|aa].",
      "[Nós|s] [vimos|v] [o eclipse|od] [da janela|aa].", "[Meu pai|s] [consertou|v] [a bicicleta|od] [no sábado|aa].", "[A turma|s] [plantou|v] [vinte árvores|od] [na praça|aa].",
      "[Eu|s] [gosto|v] [de música brasileira|oi].", "[Os alunos|s] [obedecem|v] [às regras da escola|oi].", "[Ela|s] [precisa|v] [de ajuda|oi] [agora|aa].",
      "[Nós|s] [confiamos|v] [em você|oi].", "[O menino|s] [assistiu|v] [ao jogo|oi] [com o avô|aa].", "[Todos|s] [concordaram|v] [com a proposta|oi].",
      "[Pedro|s] [deu|v] [um presente|od] [à mãe|oi].", "[A professora|s] [entregou|v] [as provas|od] [aos alunos|oi].", "[Ela|s] [emprestou|v] [o caderno|od] [ao colega|oi].",
      "[Eu|s] [contei|v] [a novidade|od] [para minha avó|oi] [à noite|aa].", "[O carteiro|s] [entregou|v] [a carta|od] [ao vizinho|oi] [de manhã|aa].",
      "[Os vizinhos|s] [ofereceram|v] [ajuda|od] [à família|oi].",
      "[O dia|s] [amanheceu|v] [chuvoso|ps] [em Curitiba|aa].", "[Meu primo|s] [tornou-se|v] [um ótimo cozinheiro|ps] [com o tempo|aa].",
      "[As ruas|s] [ficaram|v] [alagadas|ps] [depois da tempestade|aa].", "[O bolo|s] [está|v] [delicioso|ps] [hoje|aa].",
      "[A biblioteca|s] [continua|v] [fechada|ps] [aos domingos|aa].", "[Nosso time|s] [parecia|v] [confiante|ps] [antes da final|aa].",
      "[O professor|s] [entrou|v] [sorridente|ps] [na sala|aa].", "[A plateia|s] [ficou|v] [emocionada|ps] [com o discurso|aa].",
      "[Os turistas|s] [chegaram|v] [exaustos|ps] [ao hotel|aa].", "[A água do rio|s] [estava|v] [gelada|ps] [de manhã|aa].",
      "[O filme|s] [foi|v] [um sucesso|ps] [no Brasil|aa].", "[Minhas mãos|s] [ficaram|v] [frias|ps] [na neve|aa].",
      "[O jardineiro|s] [podou|v] [as roseiras|od] [no outono|aa].", "[Lucas|s] [encontrou|v] [a chave perdida|od] [debaixo do sofá|aa].",
      "[A cozinheira|s] [preparou|v] [uma sopa|od] [para os hóspedes|oi].", "[Os bombeiros|s] [salvaram|v] [o gatinho|od] [com uma escada|aa].",
      "[Minha tia|s] [mandou|v] [uma carta|od] [para mim|oi] [do Japão|aa].", "[Nós|s] [respondemos|v] [às perguntas|oi] [com calma|aa].",
      "[O técnico|s] [explicou|v] [a jogada|od] [aos atletas|oi] [no vestiário|aa].", "[A diretora|s] [informou|v] [a data da festa|od] [aos pais|oi].",
      "[Os estudantes|s] [precisam|v] [de silêncio|oi] [na biblioteca|aa].", "[O pintor|s] [terminou|v] [o quadro|od] [na semana passada|aa]."]
TL = {"s": "o sujeito", "v": "o verbo", "ps": "o predicativo do sujeito", "od": "o objeto direto", "oi": "o objeto indireto", "aa": "o adjunto adverbial"}


def qual(R, kinds):
    s = R.choice(TB)
    sp = re.findall(r"\[([^|\]]+)\|([^\]]+)\]", s)
    plain = re.sub(r"\[([^|\]]+)\|[^\]]+\]", r"\1", s)
    have = [k for _, k in sp if k in kinds]
    if not have:
        return None
    k = R.choice(have)
    good = [t for t, kk in sp if kk == k][0]
    w = [t for t, kk in sp if kk != k]
    if len(w) < 3:
        return None
    return it("Na oração %s, qual é %s?" % (g(plain), TL[k]), good, R.sample(w, 3), "%s é %s." % (g(good), TL[k]))


def _back(rows, ex, q):
    def mk(R):
        s_, a = R.choice(rows)
        bad = [x for x, v in rows if v != a]
        return it(q.format(v=a), s_, R.sample(bad, 3), "%s %s" % (cap1(a), ex[a]))
    return mk


def cap1(s):
    return s[0].upper() + s[1:] + ":"


def UNITS(grade):
    if grade == "6-ano":
        return [
            I("A", "substantivos-e-adjetivos", "Substantivos e adjetivos: flexões", "Substantivos e adjetivos",
              "Reconhecer as flexões de gênero dos substantivos (comuns de dois gêneros, sobrecomuns e epicenos), o grau dos adjetivos e as locuções adjetivas.",
              "substantivos comuns de dois gêneros, sobrecomuns e epicenos, superlativos e locuções adjetivas",
              "Nem todo substantivo muda a forma no feminino.", "O/a estudante (comum de dois), a criança (sobrecomum), a onça macho (epiceno).",
              ["Comum de dois gêneros: a forma é a mesma e o artigo muda (o artista, a artista).",
               "Sobrecomum: uma só forma e um só artigo para os dois sexos (a criança, o indivíduo).",
               "Epiceno: nomes de animais com uma só forma; usamos macho e fêmea (a onça macho).",
               "Superlativo absoluto sintético: uma palavra só (facílimo); analítico: com muito (muito fácil).",
               "Locução adjetiva (de criança) pode ser trocada por um adjetivo (infantil)."],
              [("Qual é o superlativo de «fácil»?", ["Forma erudita: facílimo."], "facílimo"), ("Troque «de chuva» por um adjetivo.", ["Água de chuva → água pluvial."], "pluvial")],
              [("Dizer «a criança macho».", "“Criança” é sobrecomum: serve para os dois sexos sem mudar."), ("Dizer «o cobra».", "Cobra é epiceno: a cobra macho, a cobra fêmea.")],
              [("Muito fácil e facílimo são iguais?", "Os dois são superlativos absolutos: o primeiro analítico, o segundo sintético."),
               ("“Ótimo” é superlativo de quê?", "De bom. Péssimo é de mau, máximo de grande e mínimo de pequeno.")],
              lambda K: std5(K, [("Gênero dos substantivos", [(K.G2(GEN_TIPO, "Qual destes é {g}?", "Qual destes NÃO é {g}?", "{x} é {g}."), 20)]),
                                 ("Superlativos", SUPERL, "Qual é o superlativo absoluto sintético de {k}?", "{v} é o superlativo de qual adjetivo?", dict(fe="{k} → {v}")),
                                 ("Locuções adjetivas", LOCADJ, "Qual adjetivo corresponde à locução {k}?", "A qual locução adjetiva corresponde {v}?", dict(fe="{k} → {v}"))],
                             ["“Estudante” é um substantivo comum de dois gêneros.", "“Criança” é um substantivo sobrecomum.", "“Onça” é um substantivo epiceno.",
                              "“Ótimo” é o superlativo de bom.", "“Pluvial” corresponde a de chuva.", "“Facílimo” é o superlativo sintético de fácil."],
                             [("“Criança” é um substantivo epiceno.", "É sobrecomum."), ("O superlativo de bom é boníssimo.", "É ótimo."),
                              ("“Fluvial” corresponde a de chuva.", "“Fluvial” é de rio; de chuva é pluvial."), ("“Jacaré” é comum de dois gêneros.", "É epiceno."),
                              ("“Felino” corresponde a de cão.", "“Felino” é de gato; de cão é canino.")], "substantivos e adjetivos")),
            I("A", "numerais", "Numerais", "Numerais",
              "Reconhecer numerais cardinais, ordinais, multiplicativos e fracionários e escrevê-los corretamente.",
              "numerais cardinais, ordinais, multiplicativos e fracionários e a escrita dos ordinais",
              "Cardinal conta; ordinal ordena.", "Multiplicativo multiplica (dobro); fracionário divide (metade).",
              ["Cardinal: quantidade (dez). Ordinal: ordem (décimo).", "Multiplicativo: dobro, triplo, quádruplo. Fracionário: metade, terço, quarto.",
               "Ordinais grandes: vigésimo (20º), trigésimo (30º), quadragésimo (40º), quinquagésimo (50º), centésimo (100º)."],
              [("Escreva o ordinal de 40.", ["40º."], "quadragésimo")],
              [("Escrever «trigézimo».", "Escreve-se trigésimo, com s."), ("Confundir quarto (ordinal) e um quarto (fração).", "O contexto diz: o quarto lugar / um quarto da pizza.")],
              [("Como se lê o século XXI?", "Século vinte e um: até o décimo usamos ordinal (século X: décimo); depois, cardinal."),
               ("Um é artigo ou numeral?", "Depende: um livro (artigo, qualquer livro) / um livro, não dois (numeral).")],
              lambda K: std5(K, [("Ordinais", ORDIN, "Qual é o numeral ordinal de {k}?", "Que número corresponde ao ordinal {v}?", dict(fe="{k} → {v}")),
                                 ("Multiplicativos e fracionários", MULTFRAC, "Que numeral indica {k}?", "O que indica o numeral {v}?", dict(fe="{k} → {v}")),
                                 ("Tipo de numeral", [(K.G2(NUMT, "Qual destes é {g}?", "Qual destes NÃO é {g}?", "{x} é {g}."), 20)])],
                             ["“Vigésimo” corresponde a 20º.", "“Triplo” é um numeral multiplicativo.", "“Metade” é um numeral fracionário.", "“Dez” é um numeral cardinal.",
                              "“Quinquagésimo” corresponde a 50º.", "“Dobro” indica duas vezes."],
                             [("“Trigésimo” corresponde a 13º.", "“Trigésimo” é 30º; 13º é décimo terceiro."), ("“Dobro” é um numeral fracionário.", "É multiplicativo."),
                              ("“Primeiro” é um numeral cardinal.", "É ordinal."), ("“Centésimo” corresponde a 1000º.", "“Centésimo” é 100º; milésimo é 1000º."),
                              ("“Metade” é um numeral ordinal.", "É fracionário.")], "os numerais")),
            I("A", "verbos-regulares", "Verbos regulares: tempos e modos", "Verbos regulares",
              "Conjugar verbos regulares nos tempos simples do indicativo e do subjuntivo e identificar tempo, modo e pessoa.",
              "conjugação dos verbos regulares em todos os tempos simples, com tempo, modo e pessoa",
              "Verbo regular segue o modelo da conjugação.", "Radical + terminação: cant-ava, vend-ia, part-iria.",
              ["Separe o radical (cant-, vend-, part-) da terminação, que indica tempo, modo, número e pessoa.",
               "Indicativo: presente, pretérito perfeito, imperfeito e mais-que-perfeito, futuro do presente e do pretérito.",
               "Subjuntivo: presente (que eu cante), pretérito imperfeito (se eu cantasse), futuro (quando eu cantar).",
               "Atenção às mudanças só de escrita: ficar → fiquei, chegar → chegue, conhecer → conheço."],
              [("«Com mais tempo, nós ____ mais.» (estudar)", ["Futuro do pretérito: hipótese.", "Nós: -aríamos."], "estudaríamos")],
              [("Trocar pretérito perfeito e imperfeito.", "Perfeito: ação concluída (estudei). Imperfeito: ação habitual ou em curso no passado (estudava)."),
               ("Esquecer o acento em estudávamos e estudaríamos.", "As formas de nós nesses tempos são proparoxítonas: levam acento.")],
              [("Por que fiquei tem qu?", "Para manter o som de k antes de e; não é irregularidade, é só ortografia."),
               ("Futuro do pretérito é o «condicional»?", "Sim: indica um fato que dependeria de uma condição (eu viajaria).")],
              lambda K: std5(K, [("Complete com o verbo", [(K.F(G.coniuga, ALL_T, G.REG), 20)]), ("Qual é o tempo?", [(K.F(G.tempo_de, ALL_T, G.REG), 20)]),
                                 ("Qual é a pessoa?", [(K.F(G.pessoa_de, ALL_T, G.REG), 20)])],
                             ["“Cantávamos” está no pretérito imperfeito do indicativo.", "“Cantaria” está no futuro do pretérito.", "“Que eu cante” está no presente do subjuntivo.",
                              "“Fiquei” é a forma correta do pretérito perfeito de ficar.", "O radical de vender é vend-.", "“Se eu cantasse” está no imperfeito do subjuntivo."],
                             [("“Cantarei” está no futuro do pretérito.", "Está no futuro do presente."), ("“Vendíamos” está no pretérito perfeito.", "Está no imperfeito."),
                              ("“Chegei” é a forma correta.", "O certo é cheguei."), ("“Que eu cante” está no indicativo.", "Está no subjuntivo."),
                              ("“Partirmos” é pretérito perfeito.", "“Partirmos” é futuro do subjuntivo (ou infinitivo pessoal).")], "os verbos regulares")),
            I("A", "verbos-irregulares", "Verbos irregulares", "Verbos irregulares",
              "Conjugar verbos irregulares de uso frequente (ser, estar, ter, ir, fazer, dizer, poder, querer, saber, ver, vir, dar, trazer, pôr) e reconhecer particípios e gerúndios.",
              "conjugação de ser, ir, ter, fazer, dizer, vir, ver, pôr e outros irregulares, com particípios e gerúndios",
              "Irregular muda o radical ou a terminação.", "Fazer → fiz; ir → fui; vir → vim; pôr → pus.",
              ["Memorize as formas-chave: presente (eu faço), pretérito perfeito (eu fiz) e o tema do pretérito (eles fizeram → fize-).",
               "Do tema do pretérito saem o imperfeito do subjuntivo (fizesse) e o futuro do subjuntivo (fizer).",
               "Ser e ir têm o mesmo pretérito perfeito (fui) e o mesmo subjuntivo (fosse, for).",
               "Particípios irregulares: feito, dito, visto, vindo, posto, aberto, escrito."],
              [("«Quando você ____ tempo, venha.» (ter)", ["Futuro do subjuntivo: tema de tiveram → tive-.", "Você: tiver."], "tiver")],
              [("Escrever «se eu fazer».", "Futuro do subjuntivo de fazer: se eu fizer."), ("Escrever «eles vêm» e «eles veem» trocados.", "Vêm é de vir; veem é de ver.")],
              [("Vir e ver se confundem?", "Sim, no futuro do subjuntivo: quando eu vier (vir) / quando eu vir (ver)."),
               ("Pôr ainda tem acento?", "Sim. É o acento diferencial que o separa da preposição por.")],
              lambda K: std5(K, [("Complete com o verbo", [(K.F(G.coniuga, ALL_T, G.IRRV), 20)]), ("Qual é o infinitivo?", [(K.F(G.infinitivo_de, ALL_T, G.IRRV), 20)]),
                                 ("Particípio e gerúndio", [(K.F(G.participio), 10), (K.F(G.gerundio), 10)])],
                             ["“Fiz” é o pretérito perfeito de fazer.", "“Fui” pode ser forma de ser ou de ir.", "O particípio de escrever é escrito.", "“Quando eu vier” é futuro do subjuntivo de vir.",
                              "“Eles têm” é presente de ter.", "“Pôr” tem acento diferencial."],
                             [("“Se eu fazer” está correto.", "O certo é se eu fizer."), ("O particípio de dizer é dizido.", "É dito."), ("“Eles veem” é do verbo vir.", "Veem é de ver; vêm é de vir."),
                              ("“Trazi” é o pretérito perfeito de trazer.", "É trouxe."), ("“Pude” é o presente de poder.", "“Pude” é pretérito perfeito; presente é posso.")], "os verbos irregulares")),
            I("A", "pronomes", "Pronomes", "Pronomes",
              "Classificar e empregar pronomes pessoais retos e oblíquos, possessivos, demonstrativos, indefinidos e de tratamento, de acordo com a norma-padrão.",
              "tipos de pronomes, pronomes de tratamento e o uso de eu e mim, comigo e conosco",
              "Depois de preposição: mim, ti. Antes de infinitivo: eu.", "Para mim (opinião) / para eu fazer (sujeito). Tratamento pede verbo na 3ª pessoa.",
              ["Retos funcionam como sujeito (eu, tu, ele…); oblíquos, como complemento (me, te, o, lhe, mim…).",
               "Depois de preposição usamos mim e ti: para mim, entre mim e você.",
               "Se o pronome for sujeito de um infinitivo, use eu: o livro é para eu ler.",
               "Pronomes de tratamento (Vossa Excelência, você) levam o verbo e os possessivos para a 3ª pessoa."],
              [("«Esta tarefa é para ____ fazer.»", ["Quem vai fazer? Eu (sujeito de fazer)."], "eu")],
              [("Dizer «entre eu e você».", "Depois de preposição: entre mim e você."), ("Dizer «Vossa Excelência estais».", "Tratamento leva o verbo à 3ª pessoa: está.")],
              [("Quando usar Vossa ou Sua Excelência?", "Vossa quando falamos com a pessoa; Sua quando falamos dela."), ("Com nós é sempre errado?", "Usa-se com nós quando vem reforçado: com nós todos, com nós mesmos.")],
              lambda K: std5(K, [("Tipos de pronome", [(K.G2(PRON6, "Qual destas palavras é {g}?", "Qual destas palavras NÃO é {g}?", "{x} é {g}."), 20)]),
                                 ("Pronomes de tratamento", TRAT, "Para quem se usa {k}?", "Qual pronome de tratamento se usa para {v}?", dict(fe="{k}: {v}")),
                                 ("Uso dos pronomes", [(K.F(G.lacuna(PRONUSO)), 20)])],
                             ["Depois de preposição usamos mim.", "Para eu ler: o pronome é sujeito de ler.", "“Vossa Santidade” é usado para o papa.",
                              "Pronomes de tratamento levam o verbo para a 3ª pessoa.", "“Ninguém” é um pronome indefinido.", "“Comigo” é um pronome oblíquo."],
                             [("“Entre eu e você” está correto.", "Entre mim e você."), ("“Vossa Majestade” é usado para cardeais.", "Majestade é para reis; Eminência, para cardeais."),
                              ("“Para mim fazer” está correto.", "Para eu fazer."), ("“Aquilo” é um pronome possessivo.", "É demonstrativo."),
                              ("“Vossa Excelência estais” está correto.", "Vossa Excelência está.")], "os pronomes")),
            I("A", "frase-oracao-e-periodo", "Frase, oração e período", "Frase, oração e período",
              "Diferenciar frase, oração e período, identificar o número de orações e distinguir período simples e composto.",
              "frase nominal, oração, período simples e composto e como contar as orações",
              "Cada verbo (ou locução) forma uma oração.", "Uma oração: período simples. Duas ou mais: período composto.",
              ["Frase é todo enunciado com sentido completo, com ou sem verbo (Socorro!).", "Oração tem verbo ou locução verbal.",
               "Conte os verbos: uma locução verbal (vou estudar) conta como um só.", "Período simples tem uma oração; composto, duas ou mais."],
              [("Quantas orações há em «Cheguei, tomei banho e dormi»?", ["Verbos: cheguei, tomei, dormi."], "3")],
              [("Contar a locução verbal como duas orações.", "“Estou estudando” é uma oração só."), ("Achar que toda frase tem verbo.", "“Bom dia!” é uma frase nominal.")],
              [("O que é locução verbal?", "É verbo auxiliar + verbo principal funcionando como um só: vou viajar, tinha feito, estou lendo."),
               ("Frase e oração são sinônimos?", "Não. Toda oração tem verbo; uma frase pode não ter.")],
              lambda K: std5(K, [("Quantas orações?", [(K.F(orac), 20)]), ("Frase nominal ou oração?", [(K.G2(FRASE_T, "Qual destas é {g}?", "Qual destas NÃO é {g}?", "{x} é {g}."), 20)]),
                                 ("Conceitos", ORC_DEF, "O que é {k}?", "A que corresponde esta definição: {v}?", dict(fe="{k}: {v}"))],
                             ["“Socorro!” é uma frase nominal.", "Período simples tem uma só oração.", "“Estou estudando” é uma locução verbal.", "“Choveu.” é um período simples.",
                              "Cada verbo forma uma oração.", "Período composto tem duas ou mais orações."],
                             [("Toda frase tem verbo.", "Frases nominais não têm verbo."), ("“Vou viajar amanhã” tem duas orações.", "É uma locução verbal: uma oração."),
                              ("Período composto tem uma oração.", "Tem duas ou mais."), ("“Bom dia!” é uma oração.", "É uma frase nominal."),
                              ("“Ana estudou e passou de ano” é período simples.", "Tem duas orações: é composto.")], "frase, oração e período")),
            I("L", "figuras-de-linguagem", "Figuras de linguagem", "Figuras de linguagem",
              "Reconhecer e interpretar figuras de linguagem: comparação, metáfora, metonímia, eufemismo, ironia, antítese, paradoxo, aliteração, personificação, hipérbole, onomatopeia e sinestesia.",
              "metáfora, metonímia, eufemismo, ironia, antítese, paradoxo, aliteração, sinestesia e outras figuras",
              "Figura de linguagem cria efeitos de sentido.", "Metonímia troca por relação; antítese opõe; paradoxo une opostos.",
              ["Pergunte que efeito a frase produz: exagero (hipérbole), suavização (eufemismo), crítica pelo contrário (ironia).",
               "Metonímia: Li Machado de Assis = li uma obra dele (autor pela obra).",
               "Antítese aproxima opostos (uns choram, outros riem); paradoxo os funde numa ideia aparentemente impossível (silêncio ensurdecedor).",
               "Sinestesia mistura sentidos: cheiro (olfato) doce (paladar)."],
              [("«Bebi dois copos de suco.» Que figura é?", ["Bebemos o suco, não o copo.", "Recipiente pelo conteúdo."], "metonímia")],
              [("Confundir antítese com paradoxo.", "Antítese: opostos lado a lado. Paradoxo: opostos fundidos numa contradição."),
               ("Confundir ironia com mentira.", "A ironia é percebida pelo contexto e tem intenção crítica ou de humor.")],
              [("Para que servem as figuras?", "Para dar expressividade, emoção, humor ou força ao texto."), ("Só aparecem em poemas?", "Não: estão em músicas, propagandas, crônicas e conversas.")],
              lambda K: std5(K, [("Qual é a figura?", FIG6, "Qual figura de linguagem aparece nesta frase? {k}", "Qual frase traz {v}?", dict(match=False, fe="{k} → {v}")),
                                 ("O que faz cada figura", FIGDEF, "O que faz {k}?", "Que figura {v}?", dict(fe="{k} {v}")),
                                 ("Identifique a figura", FIG6, "Identifique a figura de linguagem da frase: {k}", "Em qual destas frases há {v}?", dict(match=False, fe="{k} → {v}"))],
                             ["“Li Machado de Assis” é uma metonímia.", "“Uns choram, outros riem” é uma antítese.", "“Silêncio ensurdecedor” é um paradoxo.",
                              "O eufemismo suaviza uma ideia desagradável.", "A sinestesia mistura sensações.", "A aliteração repete sons consonantais."],
                             [("“Bebi dois copos de suco” é uma hipérbole.", "É metonímia."), ("A ironia diz exatamente o que se pensa.", "A ironia diz o contrário do que se pensa."),
                              ("O eufemismo exagera.", "Quem exagera é a hipérbole."), ("Antítese e paradoxo são a mesma coisa.", "Antítese aproxima opostos; paradoxo os funde numa contradição."),
                              ("“O rato roeu a roupa do rei de Roma” é uma sinestesia.", "É aliteração (repetição do som r).")], "as figuras de linguagem")),
            I("L", "noticia-e-reportagem", "Notícia e reportagem", "Notícia e reportagem",
              "Reconhecer a estrutura da notícia (manchete, linha fina, lide, corpo) e diferenciar gêneros jornalísticos.",
              "partes da notícia, o lide (quem, o quê, quando, onde, como, por quê) e gêneros jornalísticos",
              "O lide resume o fato no primeiro parágrafo.", "Responde: o quê, quem, quando, onde, como e por quê.",
              ["Manchete: título principal. Linha fina: complemento logo abaixo.", "O lide responde às perguntas essenciais sobre o fato.",
               "Notícia relata; reportagem aprofunda; artigo de opinião e editorial opinam."],
              [("Em «A prefeitura inaugurou ontem uma biblioteca no centro», o que responde «quando»?", ["Procure a expressão de tempo."], "ontem")],
              [("Achar que a notícia traz a opinião do jornalista.", "A notícia busca objetividade; a opinião aparece em artigos e editoriais."),
               ("Confundir manchete com lide.", "A manchete é o título; o lide é o primeiro parágrafo.")],
              [("Qual a diferença entre notícia e reportagem?", "A reportagem é mais longa e aprofundada, com pesquisa, dados e várias fontes."),
               ("O que é fake news?", "É informação falsa apresentada como notícia; por isso é preciso checar a fonte.")],
              lambda K: std5(K, [("O lide", [(K.F(lide), 20)]), ("Partes da notícia", NEWS, "O que é {k}?", "A que corresponde esta definição: {v}?", dict(fe="{k}: {v}")),
                                 ("Gêneros jornalísticos", GENJOR, "O que caracteriza {k}?", "Qual gênero corresponde a esta descrição: {v}?", dict(fe="{k}: {v}"))],
                             ["O lide é o primeiro parágrafo da notícia.", "A manchete é o título principal.", "A reportagem aprofunda um tema.",
                              "O editorial expressa a opinião do jornal.", "A legenda explica uma foto.", "A notícia relata um fato recente."],
                             [("A manchete é o último parágrafo.", "É o título principal."), ("A notícia é um texto de opinião.", "A notícia busca relatar com objetividade."),
                              ("O editorial é assinado por um leitor.", "Expressa a opinião do jornal; quem escreve ao jornal é o leitor, na carta do leitor."),
                              ("O lide não responde onde o fato aconteceu.", "O lide responde onde, quando, quem, o quê…"), ("A charge é um texto sem humor.", "A charge é humorística e crítica.")],
                             "a notícia e a reportagem")),
        ]
    return [
        I("A", "sujeito-e-predicado", "Sujeito e predicado", "Sujeito e predicado",
          "Identificar sujeito e predicado e classificar o sujeito: simples, composto, oculto, indeterminado e oração sem sujeito.",
          "como achar o sujeito, o seu núcleo e os tipos de sujeito",
          "Sujeito: de quem se fala. Predicado: o que se diz.", "Pergunte ao verbo «quem?» ou «o quê?» para achar o sujeito.",
          ["Ache o verbo e pergunte quem ou o que pratica a ação: a resposta é o sujeito.", "O núcleo é a palavra principal do sujeito.",
           "Simples: um núcleo. Composto: dois ou mais. Oculto: indicado pela terminação do verbo.",
           "Indeterminado: verbo na 3ª pessoa do plural sem referência (roubaram) ou com -se (precisa-se de).",
           "Oração sem sujeito: fenômenos naturais (choveu), haver = existir, fazer indicando tempo."],
          [("Classifique o sujeito: «Roubaram minha bicicleta.»", ["Não se sabe quem roubou.", "Verbo na 3ª pessoa do plural."], "sujeito indeterminado")],
          [("Achar que o sujeito sempre vem antes do verbo.", "Pode vir depois: Chegaram os convidados."), ("Confundir oculto e indeterminado.", "Oculto: sabemos quem é pela terminação. Indeterminado: não se sabe.")],
          [("Toda oração tem sujeito?", "Não: as orações sem sujeito têm verbos impessoais, como chover e haver (existir)."),
           ("O sujeito pode ser composto e oculto?", "Não: o oculto não aparece; o composto mostra dois núcleos.")],
          lambda K: std5(K, [("Tipo de sujeito", [(K.F(_cls(SUJ, SUJ_EX, "Classifique o sujeito: {k}", "Qual destas orações é um exemplo de {v}?")), 20)]),
                             ("Qual é o sujeito?", [(K.F(qual, ["s"]), 20)]),
                             ("Núcleo do sujeito", [(K.F(nucleo), 20)])],
                         ["“Choveu muito” é uma oração sem sujeito.", "“Pedro e Ana estudam” tem sujeito composto.", "“Roubaram minha bicicleta” tem sujeito indeterminado.",
                          "“Chegamos cedo” tem sujeito oculto.", "O núcleo é a palavra principal do sujeito.", "“Há muitos livros” é uma oração sem sujeito."],
                         [("“Chegamos cedo” tem sujeito indeterminado.", "O sujeito é nós, oculto."), ("“Há muitos livros” tem sujeito simples.", "Haver = existir: oração sem sujeito."),
                          ("O sujeito sempre vem antes do verbo.", "Pode vir depois."), ("“O cão e o gato dormiram” tem sujeito simples.", "Tem dois núcleos: composto."),
                          ("“Precisa-se de vendedores” tem sujeito oculto.", "Tem sujeito indeterminado.")], "o sujeito e o predicado")),
        I("A", "tipos-de-predicado", "Predicado verbal, nominal e verbo-nominal", "Tipos de predicado",
          "Diferenciar verbos de ligação e verbos significativos e classificar o predicado em verbal, nominal e verbo-nominal.",
          "verbo de ligação, predicativo do sujeito e predicado verbal, nominal e verbo-nominal",
          "Verbo de ligação + predicativo: predicado nominal.", "Verbo de ação: verbal. Ação + predicativo: verbo-nominal.",
          ["Verbos de ligação (ser, estar, parecer, ficar, continuar, permanecer) ligam o sujeito a um estado ou característica.",
           "Predicado nominal: o núcleo é o predicativo (A noite estava fria).", "Predicado verbal: o núcleo é um verbo de ação (Os meninos jogaram bola).",
           "Predicado verbo-nominal: ação + estado do sujeito ou do objeto (Os alunos saíram felizes)."],
          [("Classifique: «Ana chegou atrasada.»", ["Chegar: ação.", "Atrasada: estado de Ana."], "predicado verbo-nominal")],
          [("Achar que ficar é sempre verbo de ligação.", "Fiquei em casa: ficar é intransitivo (permanecer em um lugar)."),
           ("Esquecer o predicativo no verbo-nominal.", "Saíram felizes: além da ação, há um estado (felizes).")],
          [("O que é predicativo?", "É a característica ou o estado atribuído ao sujeito ou ao objeto."), ("Como saber se é verbo de ligação?", "Se o verbo pode ser trocado por ser ou estar sem mudar muito o sentido.")],
          lambda K: std5(K, [("Tipo de predicado", [(K.F(_back(PRED, PRED_EX, "Qual destas orações tem {v}?")), 20)]),
                             ("Verbo de ligação?", [(K.G2(VL, "Qual destes costuma funcionar como {g}?", "Qual destes NÃO costuma funcionar como {g}?", "{x} costuma funcionar como {g}."), 20)]),
                             ("Predicativo do sujeito", [(K.F(qual, ["ps"]), 20)])],
                         ["“A noite estava fria” tem predicado nominal.", "“Os meninos jogaram bola” tem predicado verbal.", "“Os alunos saíram felizes” tem predicado verbo-nominal.",
                          "“Parecer” pode ser verbo de ligação.", "O predicativo atribui característica ao sujeito.", "“Ser e estar” são verbos de ligação."],
                         [("“Pedro é alto” tem predicado verbal.", "Tem predicado nominal."), ("“Correr” é verbo de ligação.", "“Correr” é verbo de ação."),
                          ("“Ana chegou atrasada” tem predicado nominal.", "Tem predicado verbo-nominal."), ("Predicado nominal não tem verbo.", "Tem verbo de ligação."),
                          ("O predicativo é sempre um verbo.", "O predicativo é um nome (adjetivo ou substantivo).")], "os tipos de predicado",
                         mix=[(K.F(_back(PRED, PRED_EX, "Qual destas orações tem {v}?")), 7), (K.F(qual, ["s", "v"]), 7), (K.F(qual, ["ps"]), 6)])),
        I("A", "transitividade-verbal", "Transitividade verbal", "Transitividade verbal",
          "Classificar verbos quanto à transitividade e identificar objeto direto e objeto indireto.",
          "verbos intransitivos, transitivos diretos, indiretos e diretos e indiretos, com objeto direto e indireto",
          "VTD pede objeto sem preposição; VTI, com.", "VI não pede complemento; VTDI pede os dois.",
          ["Pergunte ao verbo: quem faz algo, faz o quê? (objeto direto) ou faz a quem, de quê, em quê? (objeto indireto).",
           "Se a preposição é exigida pelo verbo, temos objeto indireto: gostar de, confiar em, obedecer a.",
           "Intransitivo tem sentido completo: o bebê dormiu.", "A transitividade depende da frase: ele vive (VI) / ele vive a vida (VTD)."],
          [("Classifique «emprestou» em «Ela emprestou o livro ao colega.»", ["Emprestou o quê? o livro.", "A quem? ao colega."], "verbo transitivo direto e indireto")],
          [("Confundir adjunto adverbial com objeto.", "Em «O trem partiu cedo», cedo é adjunto: partir é intransitivo."),
           ("Achar que todo complemento com preposição é objeto indireto.", "Só quando a preposição é exigida pelo verbo.")],
          [("Assistir é VTD ou VTI?", "No sentido de ver, é VTI na norma-padrão: assistir ao filme."), ("Um verbo pode mudar de transitividade?", "Sim, conforme o sentido na frase.")],
          lambda K: std5(K, [("Classifique o verbo", [(K.F(_cls(TRANS, TRANS_EX, "Classifique o verbo destacado: {k}", "Em qual frase o verbo destacado é {v}?")), 20)]),
                             ("Objeto direto ou indireto?", [(K.F(qual, ["od", "oi"]), 20)]),
                             ("Mais verbos", [(K.F(_cls(TRANS, TRANS_EX, "Que tipo de verbo é o destacado? {k}", "Qual frase traz {v}?")), 20)])],
                         ["“Dormir” costuma ser intransitivo.", "“Gostar de” é transitivo indireto.", "Dar algo a alguém é transitivo direto e indireto.",
                          "O objeto direto não tem preposição obrigatória.", "Em O dia está lindo, estar é verbo de ligação.", "“Obedecer às regras” tem objeto indireto."],
                         [("“Comprei um vestido” tem objeto indireto.", "Um vestido é objeto direto."), ("“Precisar de ajuda” é transitivo direto.", "É transitivo indireto."),
                          ("Intransitivo pede objeto.", "Intransitivo tem sentido completo."), ("Em O trem partiu cedo, cedo é objeto direto.", "Cedo é adjunto adverbial."),
                          ("Entregar as provas aos alunos é intransitivo.", "É transitivo direto e indireto.")], "a transitividade verbal")),
        I("A", "adverbios-e-adjuntos-adverbiais", "Advérbios e adjuntos adverbiais", "Advérbios",
          "Classificar advérbios e locuções adverbiais e reconhecer as circunstâncias expressas pelos adjuntos adverbiais.",
          "tipos de advérbio, locuções adverbiais e circunstâncias de tempo, lugar, modo, causa, companhia, instrumento e finalidade",
          "Advérbio indica circunstância.", "Tempo, lugar, modo, intensidade, negação, afirmação, dúvida…",
          ["Pergunte ao verbo: quando? onde? como? por quê? com quem? com quê? para quê?", "A resposta indica a circunstância do adjunto adverbial.",
           "Locução adverbial: duas ou mais palavras com valor de advérbio (às pressas, de repente)."],
          [("Em «Cortou o pão com a faca», que circunstância indica «com a faca»?", ["Com quê? Com a faca."], "instrumento")],
          [("Confundir companhia e instrumento.", "Com os amigos (companhia) / com a faca (instrumento)."), ("Achar que advérbio só modifica verbo.", "Também modifica adjetivo (muito bonito) e advérbio (muito bem).")],
          [("Advérbio varia?", "Não: é palavra invariável (muito bonitas, e não muitas bonitas, quando significa intensidade)."),
           ("Bastante é advérbio ou adjetivo?", "Depende: bastantes livros (adjetivo, varia) / estudou bastante (advérbio).")],
          lambda K: std5(K, [("Tipos de advérbio", [(K.G2(ADVT, "Qual destes é um advérbio de {g}?", "Qual destes NÃO é um advérbio de {g}?", "{x} é advérbio de {g}."), 20)]),
                             ("Locuções adverbiais", LOCADV, "Que circunstância a locução {k} indica?", "Qual locução adverbial indica {v}?", dict(fe="{k}: {v}")),
                             ("Circunstâncias", [(K.F(_cls(ADJC, None, "Que circunstância o termo destacado indica? {k}", "Em qual frase o termo destacado indica {v}?")), 20)])],
                         ["“Ontem” é advérbio de tempo.", "“Talvez” é advérbio de dúvida.", "“Às pressas” indica modo.", "“Com a faca” indica instrumento.",
                          "O advérbio pode modificar um adjetivo.", "“Com os amigos” indica companhia."],
                         [("“Aqui” é advérbio de tempo.", "É de lugar."), ("“Talvez” é advérbio de afirmação.", "É de dúvida."), ("O advérbio varia em gênero.", "É invariável."),
                          ("“De repente” indica lugar.", "Indica modo."), ("“Com a faca” indica companhia.", "Indica instrumento.")], "os advérbios")),
        I("A", "preposicoes-e-contracoes", "Preposições e contrações", "Preposições",
          "Empregar preposições de acordo com o sentido e reconhecer combinações e contrações (do, na, pelo, àquele).",
          "o sentido das preposições e as contrações com artigos e pronomes",
          "Preposição liga e cria relação de sentido.", "De + o = do; em + a = na; por + o = pelo; a + a = à.",
          ["Preposições essenciais: a, ante, após, até, com, contra, de, desde, em, entre, para, perante, por, sem, sob, sobre.",
           "Cada preposição indica uma relação: sem (falta), com (companhia), sob (embaixo), sobre (em cima).",
           "Preposições se unem a artigos e pronomes: do, na, pelo, deste, naquele."],
          [("De que palavras vem «pelo»?", ["por + o."], "por + o")],
          [("Confundir sob e sobre.", "Sob = embaixo; sobre = em cima."), ("Confundir aonde e onde.", "Aonde (a + onde) indica movimento: aonde você vai?")],
          [("Toda preposição tem sentido próprio?", "Muitas têm, mas algumas são exigidas pelo verbo (gostar de) e quase não acrescentam sentido."),
           ("Crase é uma contração?", "Sim: a crase (à) é a fusão da preposição a com o artigo a.")],
          lambda K: std5(K, [("Qual preposição?", [(K.F(G.lacuna(PREPL)), 20)]),
                             ("Contrações", CONTR, "Que palavra se forma com {k}?", "A forma {v} vem da união de quais palavras?", dict(fe="{k} = {v}")),
                             ("Preposição ou conjunção?", [(K.G2(PREPG, "Qual destas palavras é {g}?", "Qual destas palavras NÃO é {g}?", "{x} é {g}."), 20)])],
                         ["“De + o” forma do.", "“Sob” significa embaixo de.", "“Por + a” forma pela.", "“Aonde” indica movimento.", "“Sem” é uma preposição.", "“A + a” forma à, com acento grave."],
                         [("“Sobre” significa embaixo de.", "Sobre = em cima de; sob = embaixo de."), ("“Em + o” forma do.", "“Em + o” forma no."),
                          ("“Mas” é uma preposição.", "“Mas” é conjunção."), ("“Por + o” forma polo.", "Forma pelo."), ("“Onde” indica movimento.", "“Aonde” indica movimento.")], "as preposições")),
        I("P", "coesao-textual", "Coesão textual", "Coesão textual",
          "Usar mecanismos de coesão: retomada por pronomes, sinônimos e hiperônimos, e conectivos que expressam relações de sentido.",
          "retomar termos sem repetir (pronomes, sinônimos, hiperônimos) e escolher conectivos",
          "Coesão liga as partes do texto.", "Retome com pronomes e hiperônimos; ligue ideias com conectivos.",
          ["Para não repetir, retome com pronome (ele, o, esse), sinônimo ou palavra mais geral (hiperônimo): o cão → o animal.",
           "Conectivos mostram a relação entre as ideias: além disso (adição), contudo (oposição), portanto (conclusão).",
           "Use conectivos de sequência para organizar o texto: em primeiro lugar, em seguida, por fim."],
          [("Retome «o tubarão» sem repetir.", ["Palavra mais geral: peixe."], "o peixe")],
          [("Repetir a mesma palavra várias vezes.", "Varie: pronomes, sinônimos e hiperônimos."), ("Usar conectivo com sentido errado.", "Portanto conclui; contudo opõe.")],
          [("O que é hiperônimo?", "É a palavra de sentido mais geral: flor é hiperônimo de rosa."), ("Coesão e coerência são iguais?", "Coesão é a ligação entre as partes; coerência é o sentido lógico do todo.")],
          lambda K: std5(K, [("Hiperônimos", HIPER, "Para retomar {k} sem repetir, que palavra mais geral podemos usar?", "{v} pode retomar qual destas palavras?", dict(fe="{k} → {v}")),
                             ("Conectivos", CONECT, "Que relação o conectivo {k} expressa?", "Qual conectivo expressa {v}?", dict(fe="{k}: {v}")),
                             ("A que se refere?", [(K.F(P3._ref), 20)])],
                         ["“Flor” é hiperônimo de rosa.", "“Contudo” expressa oposição.", "“Portanto” expressa conclusão.", "Pronomes ajudam a retomar termos.",
                          "“Em seguida” indica sequência.", "“Embora” expressa concessão."],
                         [("“Rosa” é hiperônimo de flor.", "“Flor” é hiperônimo de rosa."), ("“Portanto” expressa causa.", "Expressa conclusão."),
                          ("Coesão é repetir palavras.", "Coesão evita repetições e liga ideias."), ("“Embora” expressa adição.", "Expressa concessão."),
                          ("“Além disso” expressa oposição.", "Expressa adição.")], "a coesão")),
        I("L", "fato-e-opiniao", "Fato e opinião", "Fato e opinião",
          "Diferenciar fato e opinião em textos jornalísticos e argumentativos e reconhecer gêneros argumentativos.",
          "como separar fato de opinião, expressões que marcam opinião e gêneros argumentativos",
          "Fato pode ser comprovado; opinião é um julgamento.", "Brasília foi inaugurada em 1960 (fato). Brasília é linda (opinião).",
          ["Fato: pode ser verificado em fontes, documentos ou medições.", "Opinião: expressa avaliação, gosto ou ponto de vista (melhor, bonito, deveria).",
           "Expressões como acredito que, na minha opinião e a meu ver indicam opinião."],
          [("«O livro tem 200 páginas e é emocionante.» O que é fato?", ["Contar as páginas é verificável.", "Emocionante é avaliação."], "o livro tem 200 páginas")],
          [("Achar que tudo que está no jornal é fato.", "Artigos de opinião e editoriais trazem opiniões."), ("Achar que opinião com números vira fato.", "Dados apoiam a opinião, mas a conclusão continua sendo um ponto de vista.")],
          [("Opinião pode ser bem fundamentada?", "Sim: com argumentos, dados e exemplos; isso é argumentar."), ("Fato pode estar errado?", "Uma informação pode ser falsa; por isso verificamos a fonte.")],
          lambda K: std5(K, [("Fato ou opinião?", [(K.G2({"um fato": FATO, "uma opinião": OPINIAO}, "Qual destas frases expressa {g}?", "Qual destas frases NÃO expressa {g}?", "{x} expressa {g}."), 20)]),
                             ("Gêneros argumentativos", GENARG, "O que é {k}?", "A que corresponde esta definição: {v}?", dict(fe="{k}: {v}")),
                             ("Marcas no texto", [(K.G2(MARC, "Qual destas é {g}?", "Qual destas NÃO é {g}?", "{x}: {g}."), 20)])],
                         ["Fato pode ser comprovado.", "Opinião expressa um ponto de vista.", "“Na minha opinião” introduz uma opinião.", "O editorial expressa a opinião do jornal.",
                          "“Brasília foi inaugurada em 1960” é um fato.", "“Esse é o melhor filme do ano” é uma opinião."],
                         [("Opinião pode ser comprovada como verdadeira para todos.", "Opinião é um julgamento pessoal."), ("“O livro é chato” é um fato.", "É uma opinião."),
                          ("A notícia é o gênero da opinião do jornal.", "A opinião do jornal está no editorial."), ("“Segundo o IBGE” introduz uma opinião.", "Introduz um dado."),
                          ("“A Terra gira em torno do Sol” é uma opinião.", "É um fato.")], "fato e opinião")),
    ]
