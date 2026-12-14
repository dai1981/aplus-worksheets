# -*- coding: utf-8 -*-
"""Língua Portuguesa 8º e 9º ano。"""
import re
from br_por import I, std5
from br_sci import it, gq
import br_por_gen as G
from br_pp6 import _cls, _back, cap1

g = gq


def marca(bank, labs):
    """bank: frases com [trecho|k]; pergunta a função do trecho destacado ou qual trecho tem a função."""
    def mk(R):
        s = R.choice(bank)
        sp = re.findall(r"\[([^|\]]+)\|([^\]]+)\]", s)
        ks = [kk for _, kk in sp if kk in labs]
        if not ks:
            return None
        k = R.choice(ks)
        t = [x for x, kk in sp if kk == k][0]
        sp = [(x.rstrip(","), kk) for x, kk in sp]
        t0, t = t, t.rstrip(",")
        if R.random() < 0.5:
            plain = re.sub(r"\[([^|\]]+)\|[^\]]+\]", r"\1", s)
            w = [x for x, kk in sp if kk != k]
            if len(w) < 3:
                return None
            return it("Na frase %s, qual é %s?" % (g(plain), labs[k]), t, R.sample(w, 3), "%s é %s." % (g(t), labs[k]))
        shown = re.sub(r"\[([^|\]]+)\|([^\]]+)\]", lambda m: ("<b>%s</b>," % t if m.group(1).endswith(",") else "<b>%s</b>" % t) if m.group(1) == t0 else m.group(1), s)
        w = [v for kk, v in labs.items() if kk != k]
        return it("Qual é a função do termo destacado? %s" % shown, labs[k], R.sample(w, 3), "%s é %s." % (g(t), labs[k]))
    return mk


# ------------------------------------------------------------ 8º ano
LAB_T = {"cn": "um complemento nominal", "an": "um adjunto adnominal", "oi": "um objeto indireto", "od": "um objeto direto", "aa": "um adjunto adverbial"}
TERM = ["[A leitura|x] [do livro|cn] [foi|x] [proveitosa|x].", "[Tenho|x] [medo|x] [de escuro|cn] [desde criança|aa].", "[O amor|x] [de mãe|an] [é|x] [infinito|x].",
        "[Ela|x] [tem|x] [orgulho|x] [dos filhos|cn].", "[A casa|x] [de madeira|an] [resistiu|x] [à tempestade|oi].", "[Gosto|x] [de chocolate|oi] [à noite|aa].",
        "[A construção|x] [da ponte|cn] [demorou|x] [dois anos|aa].", "[O livro|x] [de Ana|an] [sumiu|x] [ontem|aa].", "[Somos|x] [favoráveis|x] [à proposta|cn].",
        "[Ana|x] [comprou|x] [um vestido|od] [de seda|an].", "[A defesa|x] [da floresta|cn] [é|x] [urgente|x].", "[Meu vizinho|x] [precisa|x] [de ajuda|oi] [hoje|aa].",
        "[A resposta|x] [do aluno|an] [surpreendeu|x] [a professora|od].", "[Os alunos|x] [estavam|x] [aptos|x] [ao exame|cn].", "[Ele|x] [respondeu|x] [à carta|oi] [com atraso|aa].",
        "[A invenção|x] [do telefone|cn] [mudou|x] [o mundo|od].", "[O relógio|x] [de ouro|an] [ficou|x] [na gaveta|aa].", "[Confio|x] [em você|oi] [plenamente|aa].",
        "[A venda|x] [de ingressos|cn] [começou|x] [cedo|aa].", "[A janela|x] [do quarto|an] [estava|x] [aberta|x].", "[Fiquei|x] [contente|x] [com o resultado|cn].",
        "[O pai|x] [entregou|x] [o presente|od] [ao filho|oi].", "[A preocupação|x] [com o meio ambiente|cn] [aumentou|x].", "[A bolsa|x] [de couro|an] [custou|x] [caro|aa].",
        "[Ela|x] [obedeceu|x] [aos pais|oi] [sem reclamar|aa].", "[A descoberta|x] [da vacina|cn] [salvou|x] [vidas|od].", "[A camisa|x] [do time|an] [é|x] [verde|x].",
        "[Todos|x] [assistiram|x] [ao desfile|oi] [na avenida|aa].", "[A destruição|x] [da mata|cn] [preocupa|x] [os cientistas|od].", "[O barco|x] [a vela|an] [chegou|x] [ao porto|aa]."]
LAB_A = {"an": "um adjunto adnominal", "aa": "um adjunto adverbial", "ap": "um aposto", "vo": "um vocativo", "s": "o sujeito"}
ACESS = ["[Pedro,|vo] [venha|x] [aqui|aa] [agora|x].", "[Machado de Assis,|s] [o autor de Dom Casmurro,|ap] [nasceu|x] [no Rio de Janeiro|aa].",
         "[Meninos,|vo] [guardem|x] [o material|x] [na mochila|aa].", "[Brasília,|s] [a capital do país,|ap] [fica|x] [no Planalto Central|aa].",
         "[O velho|an] [pescador|x] [voltou|x] [ontem|aa].", "[Senhora diretora,|vo] [a reunião|x] [começou|x] [cedo|aa].",
         "[Ana,|s] [minha melhor amiga,|ap] [mudou-se|x] [para Recife|aa].", "[Aquela|an] [menina|x] [canta|x] [muito bem|aa].",
         "[Amigos,|vo] [obrigado|x] [pela|x] [ajuda|x].", "[O Amazonas,|s] [o maior rio do Brasil,|ap] [corta|x] [a floresta|x].",
         "[Professor,|vo] [posso|x] [sair|x] [mais cedo|aa]?", "[Dois|an] [gatos|x] [dormiam|x] [no sofá|aa].", "[Carlos,|s] [o meu irmão,|ap] [joga|x] [vôlei|x] [aos sábados|aa].",
         "[Maria,|vo] [você|x] [viu|x] [minha chave|x]?", "[O Sol,|s] [uma estrela,|ap] [ilumina|x] [a Terra|x].", "[Nossos|an] [vizinhos|x] [viajaram|x] [na sexta|aa].",
         "[Gente,|vo] [vamos|x] [começar|x] [a aula|x] [já|aa].", "[A Lua,|s] [o satélite da Terra,|ap] [brilhava|x] [à noite|aa].",
         "[Meus|an] [avós|x] [moram|x] [em Belém|aa].", "[Doutor,|vo] [o paciente|x] [melhorou|x] [muito|aa].", "[Recife,|s] [a Veneza brasileira,|ap] [tem|x] [muitas pontes|x].",
         "[Este|an] [caderno|x] [ficou|x] [na escola|aa].", "[Crianças,|vo] [silêncio|x] [na biblioteca|aa]!", "[Cecília Meireles,|s] [poeta carioca,|ap] [escreveu|x] [Ou isto ou aquilo|x]."]
VOZ = [("O menino quebrou o vaso.", "voz ativa"), ("Os alunos fizeram a pesquisa.", "voz ativa"), ("A empresa contratou cem pessoas.", "voz ativa"),
       ("O cachorro mordeu o carteiro.", "voz ativa"), ("Ana escreveu um poema.", "voz ativa"), ("A chuva destruiu a ponte.", "voz ativa"),
       ("O vaso foi quebrado pelo menino.", "voz passiva analítica"), ("A pesquisa foi feita pelos alunos.", "voz passiva analítica"),
       ("O carteiro foi mordido pelo cachorro.", "voz passiva analítica"), ("A ponte foi destruída pela chuva.", "voz passiva analítica"),
       ("O poema foi escrito por Ana.", "voz passiva analítica"), ("O ladrão foi preso pela polícia.", "voz passiva analítica"),
       ("Vendem-se casas.", "voz passiva sintética"), ("Alugam-se apartamentos.", "voz passiva sintética"), ("Consertam-se bicicletas.", "voz passiva sintética"),
       ("Fizeram-se muitos acordos.", "voz passiva sintética"), ("Compram-se livros usados.", "voz passiva sintética"), ("Abriu-se a porta.", "voz passiva sintética"),
       ("Ela se penteou.", "voz reflexiva"), ("O menino se machucou.", "voz reflexiva"), ("Eu me olhei no espelho.", "voz reflexiva"),
       ("Os jogadores se cumprimentaram.", "voz reflexiva"), ("Ana se vestiu depressa.", "voz reflexiva"), ("Nós nos preparamos para a prova.", "voz reflexiva")]
VOZ_EX = {"voz ativa": "O sujeito pratica a ação.", "voz passiva analítica": "O sujeito sofre a ação: ser + particípio, com agente da passiva.",
          "voz passiva sintética": "Verbo transitivo direto + se (pronome apassivador).", "voz reflexiva": "O sujeito pratica e sofre a ação ao mesmo tempo."}
ATPAS = [("O menino quebrou o vaso.", "O vaso foi quebrado pelo menino."), ("Os alunos fizeram a pesquisa.", "A pesquisa foi feita pelos alunos."),
         ("A chuva destruiu a ponte.", "A ponte foi destruída pela chuva."), ("Ana escreveu um poema.", "Um poema foi escrito por Ana."),
         ("A polícia prendeu o ladrão.", "O ladrão foi preso pela polícia."), ("O técnico escolheu os jogadores.", "Os jogadores foram escolhidos pelo técnico."),
         ("O prefeito inaugurou a escola.", "A escola foi inaugurada pelo prefeito."), ("Os bombeiros apagaram o incêndio.", "O incêndio foi apagado pelos bombeiros."),
         ("A professora corrigirá as provas.", "As provas serão corrigidas pela professora."), ("O vento derrubou as árvores.", "As árvores foram derrubadas pelo vento."),
         ("Meu avô plantou o pé de manga.", "O pé de manga foi plantado por meu avô."), ("A turma organizou a festa.", "A festa foi organizada pela turma."),
         ("O júri premiou o filme.", "O filme foi premiado pelo júri."), ("Os pedreiros construíram o muro.", "O muro foi construído pelos pedreiros."),
         ("A cozinheira preparava o almoço.", "O almoço era preparado pela cozinheira."), ("O cientista descobriu a cura.", "A cura foi descoberta pelo cientista."),
         ("O público aplaudiu os atores.", "Os atores foram aplaudidos pelo público."), ("A diretora assinou os documentos.", "Os documentos foram assinados pela diretora.")]


def para_passiva(R):
    a, p = R.choice(ATPAS)
    bad = set()
    m = re.match(r"(.+?) (foi|foram|será|serão|era|eram) (\w+) (pel[oa]s?|por) (.+)\.", p)
    obj, aux, part, prep, ag = m.groups()
    obj_l = obj[0].lower() + obj[1:]
    other_aux = {"foi": "foram", "foram": "foi", "será": "serão", "serão": "será", "era": "eram", "eram": "era"}[aux]
    bad.add("%s %s %s %s %s." % (obj, other_aux, part, prep, ag))
    bad.add("%s %s %s %s." % (obj, aux, prep, ag))
    bad.add("%s %s %s %s %s." % (obj, "é", part, prep, ag) if aux != "é" else "")
    bad = sorted(x for x in bad if x and x != p)
    if len(bad) < 3:
        return None
    if R.random() < 0.5:
        return it("Qual é a voz passiva de %s?" % g(a), p, R.sample(bad, 3),
                  "O objeto direto vira sujeito, o verbo vai para ser + particípio (no mesmo tempo) e o sujeito vira agente da passiva: %s" % g(p))
    w = [x for x, _ in ATPAS if x != a]
    return it("Qual é a voz ativa de %s?" % g(p), a, R.sample(w, 3), "O agente da passiva volta a ser sujeito: %s" % g(a))


COORD = [("Estudei muito <b>e</b> passei na prova.", "aditiva"), ("Não fala <b>nem</b> escuta.", "aditiva"), ("Ana canta <b>e</b> dança.", "aditiva"),
         ("Corri muito, <b>mas</b> perdi o ônibus.", "adversativa"), ("Estudou, <b>porém</b> não passou.", "adversativa"), ("Choveu; <b>contudo</b>, o jogo continuou.", "adversativa"),
         ("Queria ir, <b>no entanto</b> fiquei em casa.", "adversativa"), ("<b>Ou</b> você estuda, <b>ou</b> vai brincar.", "alternativa"),
         ("<b>Ora</b> ri, <b>ora</b> chora.", "alternativa"), ("Venha cedo <b>ou</b> perderá o início.", "alternativa"), ("<b>Quer</b> chova, <b>quer</b> faça sol, iremos.", "alternativa"),
         ("Estudou bastante; <b>logo</b>, passou.", "conclusiva"), ("Choveu muito, <b>portanto</b> as ruas alagaram.", "conclusiva"),
         ("Treinou todos os dias; foi, <b>pois</b>, campeão.", "conclusiva"), ("Penso, <b>logo</b> existo.", "conclusiva"),
         ("Leve o guarda-chuva, <b>pois</b> vai chover.", "explicativa"), ("Fale baixo, <b>que</b> o bebê está dormindo.", "explicativa"),
         ("Deve ter chovido, <b>porque</b> a rua está molhada.", "explicativa"), ("Durma cedo, <b>pois</b> amanhã há prova.", "explicativa"),
         ("Saí cedo <b>e</b> cheguei atrasado.", "adversativa")]
COORD_EX = {"aditiva": "Soma ideias (e, nem, mas também).", "adversativa": "Opõe ideias (mas, porém, contudo, entretanto, no entanto; às vezes até o e).",
            "alternativa": "Apresenta alternativas (ou… ou, ora… ora, quer… quer).", "conclusiva": "Conclui (logo, portanto, por isso, pois depois do verbo).",
            "explicativa": "Explica o motivo de uma ordem ou suposição (pois antes do verbo, porque, que)."}
CONJ8 = [("e", "aditiva"), ("nem", "aditiva"), ("não só… mas também", "aditiva"), ("mas", "adversativa"), ("porém", "adversativa"), ("contudo", "adversativa"),
         ("todavia", "adversativa"), ("entretanto", "adversativa"), ("ou… ou", "alternativa"), ("ora… ora", "alternativa"), ("quer… quer", "alternativa"),
         ("logo", "conclusiva"), ("portanto", "conclusiva"), ("por isso", "conclusiva"), ("por conseguinte", "conclusiva"), ("porque", "explicativa"),
         ("que (= porque, depois de ordem)", "explicativa")]
SINDE = [("Cheguei, vi, venci.", "assindética"), ("O sol nasceu, os pássaros cantaram.", "assindética"), ("Entrou, sentou, abriu o livro.", "assindética"),
         ("Ri, chorei, me emocionei.", "assindética"), ("A chuva parou, o céu clareou.", "assindética"), ("Comeu, bebeu, dormiu.", "assindética"),
         ("Cheguei e vi tudo.", "sindética"), ("Estudou, mas não passou.", "sindética"), ("Ou fica, ou vai.", "sindética"), ("Choveu, portanto alagou.", "sindética"),
         ("Corri e alcancei o ônibus.", "sindética"), ("Fale baixo, pois ele dorme.", "sindética")]

CRASE = [("Fui ____ escola.", "à", ["a", "há", "as"], "Ir a + a escola = à."), ("Entreguei o livro ____ professora.", "à", ["a", "há", "da"], "Entregar a + a professora."),
         ("Vou ____ Bahia nas férias.", "à", ["a", "há", "na"], "Volto da Bahia: crase em vou à Bahia."), ("Vou ____ Curitiba amanhã.", "a", ["à", "há", "na"], "Volto de Curitiba: sem crase."),
         ("Chegamos ____ uma conclusão.", "a", ["à", "há", "na"], "Não há crase antes de artigo indefinido (uma)."),
         ("Ele começou ____ estudar.", "a", ["à", "há", "na"], "Não há crase antes de verbo."), ("Saí ____ duas horas.", "às", ["as", "há", "a"], "Horas determinadas: às duas horas."),
         ("Moro aqui ____ dez anos.", "há", ["a", "à", "as"], "Tempo passado: há (= faz)."), ("Daqui ____ dez dias, viajarei.", "a", ["há", "à", "as"], "Tempo futuro ou distância: a."),
         ("Fiz o trabalho ____ mão.", "à", ["a", "há", "da"], "Locuções femininas: à mão, à noite, às pressas."), ("Andou ____ cavalo.", "a", ["à", "há", "as"], "Não há crase antes de palavra masculina."),
         ("Refiro-me ____ você.", "a", ["à", "há", "da"], "Não há crase antes de pronome pessoal."), ("Assisti ____ peça de teatro.", "à", ["a", "há", "da"], "Assistir a + a peça."),
         ("Obedeça ____ regras.", "às", ["as", "a", "há"], "Obedecer a + as regras."), ("Fique ____ vontade.", "à", ["a", "há", "da"], "Locução feminina: à vontade."),
         ("Ficamos frente ____ frente.", "a", ["à", "há", "da"], "Não há crase entre palavras repetidas."), ("Ela estudou ____ noite.", "à", ["a", "há", "da"], "Locução: à noite."),
         ("Fiz um bolo ____ moda mineira.", "à", ["a", "há", "da"], "À moda de: à moda mineira."), ("Pediu ajuda ____ Vossa Senhoria.", "a", ["à", "há", "da"], "Não há crase antes de pronome de tratamento."),
         ("Dei atenção ____ aquela menina.", "àquela", ["aquela", "há aquela", "à aquela"], "A + aquela = àquela."),
         ("Vou ____ praia no domingo.", "à", ["a", "há", "da"], "Ir a + a praia."), ("Isso aconteceu ____ muito tempo.", "há", ["a", "à", "as"], "Tempo passado: há."),
         ("O prêmio foi entregue ____ vencedora.", "à", ["a", "há", "da"], "Entregue a + a vencedora."), ("Fomos ____ pé até o parque.", "a", ["à", "há", "da"], "A pé: palavra masculina."),
         ("Ele chegou ____ meia-noite.", "à", ["a", "há", "na"], "Hora determinada: à meia-noite."), ("Estou disposto ____ ajudar.", "a", ["à", "há", "da"], "Antes de verbo: sem crase."),
         ("Entreguei o convite ____ ela.", "a", ["à", "há", "da"], "Antes de pronome pessoal: sem crase."), ("Fizemos a viagem ____ Europa.", "à", ["a", "há", "na"], "Ir a + a Europa (volto da Europa)."),
         ("Ela pintou o quadro ____ óleo.", "a", ["à", "há", "da"], "Palavra masculina: a óleo."), ("Dirigiu-se ____ diretoria.", "à", ["a", "há", "da"], "Dirigir-se a + a diretoria."),
         ("O curso vai de segunda ____ sexta.", "a", ["à", "há", "da"], "De… a… sem artigo: sem crase."), ("O curso vai da segunda ____ sexta.", "à", ["a", "há", "na"], "Da… à…: com artigo, há crase."),
         ("Não falo ____ ninguém.", "a", ["à", "há", "da"], "Antes de pronome indefinido: sem crase."), ("Saímos ____ uma hora.", "à", ["a", "há", "na"], "Hora determinada: à uma hora.")]
CRASE_R = {"um caso em que há crase": ["vou à escola", "às três horas", "à noite", "às pressas", "àquela menina", "à moda mineira", "à vontade", "assisti à peça", "obedeça às regras"],
           "um caso em que não há crase": ["a pé", "a cavalo", "começou a chover", "a uma conclusão", "a você", "a Vossa Senhoria", "frente a frente", "a partir de hoje", "a ela"]}

COLOC = [("Não me diga isso.", "Não diga-me isso."), ("Ninguém nos avisou.", "Ninguém avisou-nos."), ("Quem te contou?", "Quem contou-te?"),
         ("Sempre o vejo por aqui.", "Sempre vejo-o por aqui."), ("Espero que me ligue.", "Espero que ligue-me."), ("Tudo se resolveu.", "Tudo resolveu-se."),
         ("Já lhe disse a verdade.", "Já disse-lhe a verdade."), ("Dar-te-ei um presente.", "Darei-te um presente."), ("Far-se-á justiça.", "Fará-se justiça."),
         ("Quando o vi, sorri.", "Quando vi-o, sorri."), ("Deus o abençoe!", "Deus abençoe-o!"), ("Como te chamas?", "Como chamas-te?"),
         ("Não se esqueça da reunião.", "Não esqueça-se da reunião."), ("Talvez nos encontremos amanhã.", "Talvez encontremo-nos amanhã."),
         ("Nunca me esqueço disso.", "Nunca esqueço-me disso."), ("Contar-lhe-ia tudo.", "Contaria-lhe tudo."), ("Nada me assusta.", "Nada assusta-me."),
         ("Aqui se vive bem.", "Aqui vive-se bem, disse ele, mas a norma pede próclise."), ("Avisar-te-emos amanhã.", "Avisaremos-te amanhã.")]
COLOC = [r for r in COLOC if "norma" not in r[1]]
COL_T = [("Não me diga isso.", "próclise"), ("Ninguém nos viu.", "próclise"), ("Quem te contou?", "próclise"), ("Espero que me ligue.", "próclise"),
         ("Sempre o encontro aqui.", "próclise"), ("Já lhe disse.", "próclise"), ("Diga-me a verdade.", "ênclise"), ("Entregaram-lhe o prêmio.", "ênclise"),
         ("Levante-se cedo.", "ênclise"), ("Encontrei-o na praça.", "ênclise"), ("Vendem-se casas.", "ênclise"), ("Chamou-nos para a festa.", "ênclise"),
         ("Dar-te-ei um presente.", "mesóclise"), ("Far-se-á justiça.", "mesóclise"), ("Contar-lhe-ia tudo.", "mesóclise"), ("Encontrar-nos-emos lá.", "mesóclise"),
         ("Dir-se-ia que ele mentiu.", "mesóclise"), ("Avisar-te-emos amanhã.", "mesóclise")]
COL_EX = {"próclise": "Pronome antes do verbo; atraído por palavras negativas, pronomes relativos e indefinidos, advérbios e conjunções subordinativas.",
          "ênclise": "Pronome depois do verbo, com hífen; é a colocação padrão em início de frase e com imperativo afirmativo.",
          "mesóclise": "Pronome no meio do verbo, no futuro do presente e do pretérito, quando não há palavra atrativa."}
ATRAT = {"uma palavra que atrai o pronome (próclise)": ["não", "nunca", "ninguém", "nada", "quem", "que", "sempre", "já", "talvez", "quando", "tudo", "aqui"],
         "uma palavra que não atrai o pronome": ["menino", "a escola", "Ana", "a casa", "o vizinho", "eles", "o jogo", "a turma"]}

VIRG = [("Ana, venha cá!", "Ana venha, cá!", "Separa o vocativo."), ("Pedro, meu irmão, chegou.", "Pedro meu irmão, chegou.", "Isola o aposto."),
        ("Comprei arroz, feijão e batata.", "Comprei, arroz feijão e batata.", "Separa itens de uma enumeração."),
        ("Ontem à noite, saímos para jantar.", "Ontem à noite saímos, para jantar.", "Separa o adjunto adverbial deslocado (opcional quando curto)."),
        ("Estudei muito, mas não passei.", "Estudei, muito mas não passei.", "Antes de mas, porém, contudo."), ("Recife, 10 de março de 2026.", "Recife 10, de março de 2026.", "Separa o lugar da data."),
        ("Os alunos estudaram para a prova.", "Os alunos, estudaram para a prova.", "Não se separa o sujeito do verbo."),
        ("Ela comprou um livro de receitas.", "Ela comprou, um livro de receitas.", "Não se separa o verbo do complemento."),
        ("O menino, que estava com fome, comeu tudo.", "O menino que estava, com fome comeu tudo.", "Isola a oração adjetiva explicativa."),
        ("Quando chegou, todos aplaudiram.", "Quando, chegou todos aplaudiram.", "Separa a oração adverbial anteposta."),
        ("Sim, eu vou.", "Sim eu, vou.", "Separa palavras de confirmação."), ("Eu prefiro chá; ela, café.", "Eu prefiro chá ela café.", "Indica a omissão de um verbo (zeugma)."),
        ("Por favor, feche a porta.", "Por favor feche, a porta.", "Separa expressões explicativas e de cortesia."), ("Choveu muito, portanto ficamos em casa.", "Choveu muito portanto, ficamos em casa.", "Antes de conjunção conclusiva."),
        ("O diretor da escola anunciou a festa.", "O diretor, da escola anunciou a festa.", "Não se separa o sujeito do verbo."),
        ("Maria, você trouxe o livro?", "Maria você, trouxe o livro?", "Separa o vocativo."), ("Brasília, a capital, foi planejada.", "Brasília a capital, foi planejada.", "Isola o aposto."),
        ("Comprei pão, leite, ovos e frutas.", "Comprei pão leite, ovos, e frutas.", "Separa itens; não se usa vírgula antes do e final da enumeração.")]


def virgula(R):
    good, bad, why = R.choice(VIRG)
    if R.random() < 0.5:
        w = [b for _, b, _ in VIRG if b != bad]
        return it("Qual frase está pontuada corretamente?", good, [bad] + R.sample(w, 2), "%s %s" % (g(good), why))
    w = [x for x, _, _ in VIRG if x != good]
    return it("Qual frase tem erro no uso da vírgula?", bad, R.sample(w, 3), "O correto é %s %s" % (g(good), why))


def colocacao(R):
    good, bad = R.choice(COLOC)
    if R.random() < 0.5:
        w = [b for _, b in COLOC if b != bad]
        return it("Qual frase segue a colocação pronominal da norma-padrão?", good, [bad] + R.sample(w, 2), "Correto: %s" % g(good))
    w = [a for a, _ in COLOC if a != good]
    return it("Qual frase NÃO segue a colocação pronominal da norma-padrão?", bad, R.sample(w, 3), "O correto é %s" % g(good))


def certa(rows, good_q="Qual frase está correta?", bad_q="Qual frase tem um erro?"):
    def mk(R):
        a, b = R.choice(rows)
        if R.random() < 0.5:
            w = [y for _, y in rows if y != b]
            return it(good_q, a, [b] + R.sample(w, 2), "Correto: %s" % g(a))
        w = [x for x, _ in rows if x != a]
        return it(bad_q, b, R.sample(w, 3), "O correto é %s" % g(a))
    return mk


def vfun(R):
    rows = [(a, w) for a, _, w in VIRG if not w.startswith("Não se") and "não se usa" not in w]
    a, w = R.choice(rows)
    if R.random() < 0.5:
        ws = sorted({ww for _, ww in rows if ww != w})
        return it("Na frase %s, para que serve a vírgula?" % g(a), w, R.sample(ws, 3), "%s %s" % (g(a), w))
    bad = [x for x, ww in rows if ww != w]
    return it("Em qual frase a vírgula tem esta função: %s" % w[0].lower() + w[1:-1] + "?", a, R.sample(bad, 3), "%s %s" % (g(a), w))


# ------------------------------------------------------------ 9º ano
SUBST = [("É importante <b>que todos votem</b>.", "subjetiva"), ("Convém <b>que você chegue cedo</b>.", "subjetiva"), ("Parece <b>que vai chover</b>.", "subjetiva"),
         ("É necessário <b>que estudemos</b>.", "subjetiva"), ("Espero <b>que você venha</b>.", "objetiva direta"), ("Ele disse <b>que estava cansado</b>.", "objetiva direta"),
         ("Não sei <b>se ela virá</b>.", "objetiva direta"), ("Quero <b>que todos participem</b>.", "objetiva direta"), ("Gosto <b>de que me avisem</b>.", "objetiva indireta"),
         ("Lembre-se <b>de que a prova é amanhã</b>.", "objetiva indireta"), ("Necessito <b>de que me ajudem</b>.", "objetiva indireta"),
         ("Insisto <b>em que você fique</b>.", "objetiva indireta"), ("Tenho medo <b>de que chova</b>.", "completiva nominal"),
         ("Tinha certeza <b>de que ganharia</b>.", "completiva nominal"), ("Estou convencido <b>de que ele mente</b>.", "completiva nominal"),
         ("Ela tem esperança <b>de que tudo melhore</b>.", "completiva nominal"), ("Meu desejo é <b>que você seja feliz</b>.", "predicativa"),
         ("A verdade é <b>que ninguém sabia</b>.", "predicativa"), ("O problema é <b>que falta tempo</b>.", "predicativa"), ("A notícia era <b>que o time venceu</b>.", "predicativa"),
         ("Só peço uma coisa: <b>que você seja sincero</b>.", "apositiva"), ("Tenho um sonho: <b>que todos estudem</b>.", "apositiva"),
         ("Ele fez um pedido: <b>que o deixassem em paz</b>.", "apositiva"), ("Uma coisa é certa: <b>que ninguém desistirá</b>.", "apositiva")]
SUBST_EX = {"subjetiva": "Funciona como sujeito do verbo da principal (geralmente é + adjetivo, convém, parece).",
            "objetiva direta": "É objeto direto do verbo da principal.", "objetiva indireta": "É objeto indireto (começa com preposição exigida pelo verbo).",
            "completiva nominal": "Completa um nome (substantivo ou adjetivo) da principal, com preposição.", "predicativa": "É predicativo do sujeito, depois de verbo de ligação.",
            "apositiva": "É aposto de um termo da principal, geralmente depois de dois-pontos."}
SUBST_K = [(k, "oração subordinada substantiva " + v) for k, v in SUBST]
SUBST_EX2 = {"oração subordinada substantiva " + k: v for k, v in SUBST_EX.items()}

ADJ_T = [("Os alunos <b>que estudaram</b> foram aprovados.", "restritiva"), ("O livro <b>que comprei</b> é ótimo.", "restritiva"),
         ("A casa <b>onde moro</b> é antiga.", "restritiva"), ("As pessoas <b>que leem</b> escrevem melhor.", "restritiva"),
         ("O filme <b>a que assisti</b> era longo.", "restritiva"), ("O menino <b>cujo pai é médico</b> mora ali.", "restritiva"),
         ("Os frutos <b>que caíram</b> estavam maduros.", "restritiva"), ("A cidade <b>em que nasci</b> é pequena.", "restritiva"),
         ("O Sol, <b>que é uma estrela</b>, ilumina a Terra.", "explicativa"), ("O homem, <b>que é mortal</b>, deve cuidar da saúde.", "explicativa"),
         ("Brasília, <b>que foi inaugurada em 1960</b>, é a capital.", "explicativa"), ("Minha mãe, <b>que é professora</b>, adora ler.", "explicativa"),
         ("A baleia, <b>que é um mamífero</b>, vive no mar.", "explicativa"), ("Pedro, <b>que chegou atrasado</b>, perdeu a prova.", "explicativa"),
         ("O Amazonas, <b>que corta a floresta</b>, é enorme.", "explicativa"), ("Os cães, <b>que são leais</b>, protegem a casa.", "explicativa"),
         ("A professora <b>que chegou ontem</b> é simpática.", "restritiva"), ("Os carros <b>que poluem</b> serão multados.", "restritiva"),
         ("A música <b>de que gosto</b> tocou no rádio.", "restritiva"), ("O aluno <b>que tirou dez</b> ganhou um prêmio.", "restritiva"),
         ("A Terra, <b>que gira em torno do Sol</b>, é um planeta.", "explicativa"), ("Machado de Assis, <b>que fundou a Academia Brasileira de Letras</b>, era carioca.", "explicativa"),
         ("O Rio de Janeiro, <b>que já foi capital</b>, atrai turistas.", "explicativa"), ("A água, <b>que é essencial à vida</b>, deve ser preservada.", "explicativa")]
RELAT = [("O livro ____ capa é azul é meu.", "cuja", ["que", "onde", "a qual"], "Cujo/cuja indica posse e concorda com o possuído (capa)."),
         ("A cidade ____ nasci fica no Sul.", "em que", ["que", "cuja", "a que"], "Nascer em: a cidade em que (onde) nasci."),
         ("O filme ____ assisti era longo.", "a que", ["que", "cujo", "onde"], "Assistir a: o filme a que assisti."),
         ("A pessoa ____ confio é minha irmã.", "em quem", ["que", "cuja", "a quem"], "Confiar em: em quem confio."),
         ("O amigo ____ casa visitei mudou-se.", "cuja", ["que", "cujo", "onde"], "Cuja concorda com casa."),
         ("O autor ____ livros li é baiano.", "cujos", ["que", "cuja", "os quais"], "Cujos concorda com livros."),
         ("A escola ____ estudo é grande.", "onde", ["cuja", "que", "a qual"], "Onde indica lugar: estudo na escola."),
         ("Os documentos ____ precisamos sumiram.", "de que", ["que", "cujos", "onde"], "Precisar de: de que precisamos."),
         ("A menina ____ você falou chegou.", "de quem", ["que", "cuja", "onde"], "Falar de alguém: de quem você falou."),
         ("O cargo ____ aspiro é difícil.", "a que", ["que", "cujo", "onde"], "Aspirar a (desejar): a que aspiro."),
         ("O professor ____ aula gosto é simpático.", "de cuja", ["cuja", "que", "de que"], "Gostar de + cuja aula: de cuja aula gosto."),
         ("A rua ____ moro é tranquila.", "em que", ["que", "cuja", "a qual"], "Morar em: a rua em que moro."),
         ("O time ____ torço venceu.", "para o qual", ["que", "cujo", "onde"], "Torcer para: o time para o qual torço."),
         ("A amiga ____ emprestei o livro viajou.", "a quem", ["que", "cuja", "onde"], "Emprestar a alguém: a quem emprestei."),
         ("Esta é a árvore ____ frutos são doces.", "cujos", ["que", "cuja", "onde"], "Cujos concorda com frutos."),
         ("O assunto ____ conversamos era sério.", "sobre o qual", ["que", "cujo", "onde"], "Conversar sobre: sobre o qual conversamos."),
         ("A garota ____ irmão é meu amigo chegou.", "cujo", ["que", "cuja", "onde"], "Cujo concorda com irmão."), ("O bairro ____ cresci mudou muito.", "em que", ["que", "cujo", "a que"], "Crescer em: em que cresci."),
         ("A notícia ____ me referi saiu hoje.", "a que", ["que", "cuja", "onde"], "Referir-se a: a que me referi."), ("O colega ____ ajuda precisei foi gentil.", "de cuja", ["cuja", "que", "de que"], "Precisar de + cuja ajuda."),
         ("Os amigos ____ viajei voltaram.", "com quem", ["que", "cujos", "onde"], "Viajar com alguém: com quem viajei."), ("A praia ____ fomos estava cheia.", "a que", ["que", "cuja", "em que"], "Ir a: a que fomos."),
         ("O lápis ____ escrevo é novo.", "com que", ["que", "cujo", "onde"], "Escrever com: com que escrevo."), ("As plantas ____ folhas caíram secaram.", "cujas", ["que", "cuja", "onde"], "Cujas concorda com folhas.")]
ADV = [("Fiquei em casa <b>porque estava chovendo</b>.", "causal"), ("<b>Como estava cansado</b>, dormiu cedo.", "causal"), ("Saiu <b>já que ninguém o ouvia</b>.", "causal"),
       ("Falou tão alto <b>que todos ouviram</b>.", "consecutiva"), ("Choveu tanto <b>que a rua alagou</b>.", "consecutiva"), ("Era tão forte <b>que ergueu o carro</b>.", "consecutiva"),
       ("<b>Se você estudar</b>, passará.", "condicional"), ("<b>Caso chova</b>, o jogo será adiado.", "condicional"), ("Irei <b>desde que você vá comigo</b>.", "condicional"),
       ("<b>Embora estivesse doente</b>, foi à aula.", "concessiva"), ("<b>Ainda que chova</b>, sairemos.", "concessiva"), ("<b>Mesmo que perca</b>, continuará tentando.", "concessiva"),
       ("Ele é mais alto <b>do que o irmão</b>.", "comparativa"), ("Corre <b>como um atleta</b>.", "comparativa"), ("Estudou menos <b>que a irmã</b>.", "comparativa"),
       ("Fiz o bolo <b>conforme a receita mandava</b>.", "conformativa"), ("<b>Segundo o jornal informou</b>, choverá.", "conformativa"), ("Agi <b>como me ensinaram</b>.", "conformativa"),
       ("Estudou <b>para que passasse</b>.", "final"), ("Falei baixo <b>a fim de que não acordasse</b>.", "final"), ("Treina <b>para que vença</b>.", "final"),
       ("<b>À medida que estudava</b>, aprendia mais.", "proporcional"), ("<b>Quanto mais lia</b>, mais gostava.", "proporcional"), ("<b>À proporção que subíamos</b>, fazia mais frio.", "proporcional"),
       ("<b>Quando cheguei</b>, todos dormiam.", "temporal"), ("<b>Assim que tocou o sinal</b>, saímos.", "temporal"), ("<b>Enquanto chovia</b>, líamos.", "temporal")]
ADV_EX = {"causal": "Indica a causa (porque, como, já que, visto que).", "consecutiva": "Indica a consequência (tão… que, tanto… que).",
          "condicional": "Indica a condição (se, caso, desde que).", "concessiva": "Indica uma concessão, um fato contrário que não impede o outro (embora, ainda que, mesmo que).",
          "comparativa": "Compara (como, mais… do que, menos… que).", "conformativa": "Indica conformidade (conforme, segundo, como = conforme).",
          "final": "Indica a finalidade (para que, a fim de que).", "proporcional": "Indica proporção (à medida que, quanto mais… mais).",
          "temporal": "Indica tempo (quando, assim que, enquanto)."}
CONJ9 = [("porque", "causa"), ("visto que", "causa"), ("já que", "causa"), ("embora", "concessão"), ("ainda que", "concessão"), ("mesmo que", "concessão"),
         ("se", "condição"), ("caso", "condição"), ("desde que (= se)", "condição"), ("para que", "finalidade"), ("a fim de que", "finalidade"),
         ("conforme", "conformidade"), ("segundo", "conformidade"), ("à medida que", "proporção"), ("à proporção que", "proporção"), ("quando", "tempo"),
         ("assim que", "tempo"), ("tão… que", "consequência"), ("tanto… que", "consequência"), ("mais… do que", "comparação")]

REG = [("Assisti ____ filme.", "ao", ["o", "no", "do"], "Assistir (ver) pede a preposição a: assistir ao filme."),
       ("Prefiro suco ____ refrigerante.", "a", ["do que", "que", "em"], "Preferir algo a algo (não «do que»)."),
       ("Obedeça ____ sinais de trânsito.", "aos", ["os", "nos", "dos"], "Obedecer a."), ("Chegamos ____ escola cedo.", "à", ["na", "da", "pela"], "Chegar a (lugar): chegamos à escola."),
       ("Ele aspira ____ cargo de diretor.", "ao", ["o", "no", "pelo"], "Aspirar (desejar) pede a."), ("Esqueci-me ____ compromisso.", "do", ["o", "no", "ao"], "Esquecer-se de."),
       ("Esqueci ____ compromisso.", "o", ["do", "no", "ao"], "Esquecer (sem pronome) é transitivo direto."), ("Simpatizo ____ ela.", "com", ["de", "por", "a"], "Simpatizar com (sem pronome se)."),
       ("O médico visa ____ bem-estar dos pacientes.", "ao", ["o", "no", "pelo"], "Visar (objetivar) pede a."), ("Pagamos ____ funcionário.", "ao", ["o", "no", "do"], "Pagar a alguém."),
       ("Perdoei ____ amigo.", "ao", ["o", "do", "no"], "Perdoar a alguém."), ("Ele namora ____ Ana.", "", ["com", "a", "de"], "Namorar é transitivo direto: namora Ana."),
       ("Moro ____ Rua das Flores.", "na", ["à", "a", "da"], "Morar em: na Rua das Flores."), ("Implicou ____ mudanças.", "", ["em", "de", "com"], "Implicar (acarretar) é transitivo direto: implicou mudanças."),
       ("Sou favorável ____ proposta.", "à", ["na", "da", "pela"], "Favorável a."), ("Tenho aversão ____ mentiras.", "a", ["de", "com", "em"], "Aversão a."),
       ("Ela está apta ____ função.", "à", ["na", "da", "com"], "Apto a."), ("Ele é fiel ____ amigos.", "aos", ["dos", "nos", "pelos"], "Fiel a."),
       ("O documento é necessário ____ matrícula.", "à", ["na", "da", "com"], "Necessário a (ou para)."), ("Tenho dúvida ____ resposta.", "sobre a", ["à", "com a", "na"], "Dúvida sobre (ou em, de)."),
       ("Ele é responsável ____ projeto.", "pelo", ["ao", "no", "com o"], "Responsável por."), ("Estou ansioso ____ resultado.", "pelo", ["ao", "no", "com o"], "Ansioso por."),
       ("Ela é capaz ____ resolver o problema.", "de", ["a", "em", "com"], "Capaz de."), ("O remédio é prejudicial ____ saúde.", "à", ["na", "da", "com a"], "Prejudicial a."),
       ("Tenho confiança ____ você.", "em", ["de", "a", "por"], "Confiança em."), ("Ele é parecido ____ o pai.", "com", ["a", "de", "em"], "Parecido com."),
       ("Estou acostumado ____ acordar cedo.", "a", ["de", "em", "com"], "Acostumado a."), ("Ela tem orgulho ____ filhos.", "dos", ["aos", "nos", "pelos"], "Orgulho de."),
       ("O curso é acessível ____ todos.", "a", ["de", "em", "com"], "Acessível a."), ("Fiquei satisfeito ____ resultado.", "com o", ["ao", "no", "do"], "Satisfeito com.")]
REG = [r for r in REG if r[1]]
CONC = [("____ muitas pessoas na festa.", "Havia", ["Haviam", "Houveram", "Existia"], "Haver no sentido de existir é impessoal: fica no singular."),
        ("____ dois anos que não o vejo.", "Faz", ["Fazem", "Faziam", "Fizeram"], "Fazer indicando tempo é impessoal: faz dois anos."),
        ("____ casas na praia.", "Vendem-se", ["Vende-se", "Vendeu-se", "Vende"], "Voz passiva sintética: o verbo concorda com casas."),
        ("____ de bons professores.", "Precisa-se", ["Precisam-se", "Precisavam-se", "Precisam"], "Com preposição, o se indetermina o sujeito: verbo no singular."),
        ("A maioria dos alunos ____ a prova.", "fez", ["fizemos", "fizeste", "farão-se"], "Com a maioria de, o verbo pode ficar no singular (concordando com maioria) ou ir para o plural."),
        ("Mais de um aluno ____ a lição.", "esqueceu", ["esqueceram-se", "esquecemos", "esqueceste"], "Com mais de um, o verbo fica no singular."),
        ("Ela mesma ____ o bolo.", "fez", ["fizeram", "fizemos", "fazem"], "Sujeito singular: verbo no singular."),
        ("Elas ____ cansadas.", "estavam", ["estava", "estávamos", "estivesse"], "Sujeito plural: verbo no plural."),
        ("Ela está ____ cansada.", "meio", ["meia", "meios", "meias"], "Meio = um pouco (advérbio): invariável."),
        ("Comi ____ pizza.", "meia", ["meio", "meios", "meias"], "Meia = metade (numeral): concorda com pizza."),
        ("Seguem ____ as fotos.", "anexas", ["anexo", "anexa", "anexos"], "Anexo é adjetivo: concorda com fotos."),
        ("— Muito ____, disse a menina.", "obrigada", ["obrigado", "obrigados", "obrigadas"], "Obrigado concorda com quem fala: a menina diz obrigada."),
        ("Havia ____ pessoas na sala.", "menos", ["menas", "menores", "menos de as"], "Menos é invariável: nunca menas."),
        ("Eles mesmos ____ a casa.", "pintaram", ["pintou", "pintamos", "pintaste"], "Sujeito plural."), ("Comprei ____ livros.", "bastantes", ["bastante", "bastanta", "bastantas"], "Bastante como adjetivo (muitos) concorda: bastantes livros."),
        ("Eles estudaram ____.", "bastante", ["bastantes", "bastanta", "bastantas"], "Bastante como advérbio (muito) é invariável."),
        ("É ____ água para todos.", "necessário", ["necessária", "necessários", "necessárias"], "Sem artigo, a expressão é necessário fica invariável."),
        ("É ____ a sua presença.", "necessária", ["necessário", "necessários", "necessárias"], "Com artigo (a presença), o adjetivo concorda: é necessária."),
        ("Ana e Pedro ____ ao cinema.", "foram", ["foi", "fomos", "fui"], "Sujeito composto antes do verbo: plural."),
        ("____ as três horas.", "Bateram", ["Bateu", "Batia", "Bata"], "Bater (horas) concorda com o número de horas."),
        ("Já ____ meio-dia e meia.", "é", ["são", "eram", "foram"], "Meio-dia: verbo no singular."),
        ("A porta estava ____ aberta.", "meio", ["meia", "meios", "meias"], "Meio = um pouco: invariável."), ("Comprei ____ dúzia de ovos.", "meia", ["meio", "meios", "meias"], "Meia dúzia: concorda com dúzia."),
        ("Seguem ____ os documentos.", "anexos", ["anexo", "anexa", "anexas"], "Concorda com documentos."), ("— Muito ____, disseram os rapazes.", "obrigados", ["obrigado", "obrigada", "obrigadas"], "Concorda com os rapazes."),
        ("Quero ____ comida no prato.", "menos", ["menas", "menor", "menores"], "Menos é invariável."), ("Li ____ páginas ontem.", "bastantes", ["bastante", "bastanta", "bastantas"], "Bastantes = muitas: concorda."),
        ("É ____ a entrada de animais.", "proibida", ["proibido", "proibidos", "proibidas"], "Com artigo (a entrada): concorda."),
        ("É ____ entrada de animais.", "proibido", ["proibida", "proibidos", "proibidas"], "Sem artigo: invariável."),
        ("Elas ficaram ____ na sala.", "sós", ["só", "sozinho", "sozinhos"], "Só = sozinho concorda: elas ficaram sós.")]
CONC_V = [c for c in CONC if c[1] in ("Havia", "Faz", "Vendem-se", "Precisa-se", "fez", "esqueceu", "estavam", "pintaram", "foram", "Bateram", "é")]
CONC_N = [c for c in CONC if c not in CONC_V]

DISS = [("a introdução", "apresenta o tema e a tese"), ("o desenvolvimento", "parágrafos que apresentam e fundamentam os argumentos"),
        ("a conclusão", "retoma a tese e fecha o texto (no ENEM, com proposta de intervenção)"), ("a tese", "opinião central que o texto defende"),
        ("o argumento", "razão que sustenta a tese"), ("a contra-argumentação", "apresentação de uma ideia contrária para refutá-la"),
        ("o tópico frasal", "frase que abre o parágrafo e anuncia sua ideia principal"), ("o repertório sociocultural", "conhecimentos de outras áreas usados para fundamentar")]
ARGT = [("A Organização Mundial da Saúde recomenda 150 minutos de atividade física por semana.", "argumento de autoridade"),
        ("Segundo o filósofo Aristóteles, o ser humano é um animal político.", "argumento de autoridade"),
        ("Como afirmou o educador Paulo Freire, a educação transforma pessoas.", "argumento de autoridade"),
        ("Segundo especialistas em nutrição, o açúcar em excesso prejudica a saúde.", "argumento de autoridade"),
        ("Dados do IBGE mostram que a população idosa cresceu na última década.", "argumento por dados estatísticos"),
        ("Uma pesquisa indicou que 70% dos jovens usam o celular antes de dormir.", "argumento por dados estatísticos"),
        ("Cerca de metade dos municípios não tem coleta seletiva, segundo levantamento recente.", "argumento por dados estatísticos"),
        ("Os números do censo revelam a desigualdade entre as regiões.", "argumento por dados estatísticos"),
        ("Em uma escola de Sobral, no Ceará, a leitura diária elevou as notas dos alunos.", "argumento por exemplificação"),
        ("Cidades como Curitiba mostram que o transporte planejado reduz o trânsito.", "argumento por exemplificação"),
        ("Um exemplo disso é o projeto de hortas comunitárias que alimenta famílias.", "argumento por exemplificação"),
        ("O caso da cidade que reduziu os acidentes com faixas de pedestres ilustra a ideia.", "argumento por exemplificação"),
        ("Assim como uma planta precisa de água, a democracia precisa de participação.", "argumento por comparação"),
        ("Da mesma forma que o corpo adoece sem cuidados, a cidade sofre sem planejamento.", "argumento por comparação"),
        ("Como um motor sem combustível, a escola não funciona sem professores valorizados.", "argumento por comparação"),
        ("Tal como uma ponte liga margens, a leitura liga pessoas e ideias.", "argumento por comparação"),
        ("Se todos os cidadãos votam, então todos são responsáveis pelo resultado.", "argumento por raciocínio lógico (causa e consequência)"),
        ("A falta de saneamento causa doenças, o que sobrecarrega os hospitais.", "argumento por raciocínio lógico (causa e consequência)"),
        ("Sem investimento em pesquisa, o país depende de tecnologia estrangeira.", "argumento por raciocínio lógico (causa e consequência)"),
        ("O desmatamento reduz as chuvas e, consequentemente, prejudica a agricultura.", "argumento por raciocínio lógico (causa e consequência)")]
ARGT_EX = {"argumento de autoridade": "Usa a palavra de um especialista ou instituição reconhecida.", "argumento por dados estatísticos": "Usa números e pesquisas.",
           "argumento por exemplificação": "Mostra um caso concreto.", "argumento por comparação": "Aproxima duas situações semelhantes.",
           "argumento por raciocínio lógico (causa e consequência)": "Encadeia causas e efeitos."}
CONEC9 = [("Em primeiro lugar", "introduzir o primeiro argumento"), ("Além disso", "acrescentar um argumento"), ("Ademais", "acrescentar um argumento"),
          ("Entretanto", "opor uma ideia"), ("Por outro lado", "apresentar outro ponto de vista"), ("Dessa forma", "concluir"), ("Portanto", "concluir"),
          ("Em suma", "resumir e concluir"), ("Por exemplo", "exemplificar"), ("Isto é", "explicar ou reformular"), ("Visto que", "indicar causa"),
          ("Nesse sentido", "continuar a mesma linha de raciocínio"), ("Em contrapartida", "opor uma ideia"), ("Diante disso", "concluir a partir do que foi dito")]

FNOM = [("Estudar é importante.", "estudar", "infinitivo"), ("Ela saiu correndo.", "correndo", "gerúndio"), ("Terminada a aula, saímos.", "terminada", "particípio"),
        ("Gosto de nadar.", "nadar", "infinitivo"), ("Chegando em casa, liguei.", "chegando", "gerúndio"), ("Feito o bolo, servimos.", "feito", "particípio"),
        ("Viver é aprender.", "viver", "infinitivo"), ("Saiu cantando pela rua.", "cantando", "gerúndio"), ("Resolvido o problema, descansamos.", "resolvido", "particípio"),
        ("É proibido fumar aqui.", "fumar", "infinitivo"), ("Andando devagar, chegaremos.", "andando", "gerúndio"), ("Acabada a festa, voltamos.", "acabada", "particípio"),
        ("Preciso descansar.", "descansar", "infinitivo"), ("Vi a menina sorrindo.", "sorrindo", "gerúndio"), ("Fechada a porta, ninguém entrou.", "fechada", "particípio"),
        ("Ler abre a mente.", "ler", "infinitivo"), ("Estudando, você aprende.", "estudando", "gerúndio"), ("Escrita a carta, enviei-a.", "escrita", "particípio")]
LOCV = [("Vou estudar amanhã.", "vou", "estudar"), ("Estou lendo um livro.", "estou", "lendo"), ("Tinha saído cedo.", "tinha", "saído"), ("Devemos respeitar as regras.", "devemos", "respeitar"),
        ("Ela começou a chorar.", "começou", "chorar"), ("Temos de sair agora.", "temos", "sair"), ("Eles estavam dormindo.", "estavam", "dormindo"),
        ("Haviam terminado o trabalho.", "haviam", "terminado"), ("Pode entrar.", "pode", "entrar"), ("Continuo achando isso.", "continuo", "achando"),
        ("Acabei de chegar.", "acabei", "chegar"), ("Quero aprender violão.", "quero", "aprender"), ("Tenho estudado muito.", "tenho", "estudado"),
        ("Vamos viajar em julho.", "vamos", "viajar"), ("Ficou esperando a mãe.", "ficou", "esperando"), ("Precisamos conversar com você.", "precisamos", "conversar"),
        ("Ela pode entrar na sala.", "pode", "entrar"), ("O ônibus deve chegar logo.", "deve", "chegar"), ("Os meninos estão jogando bola.", "estão", "jogando"),
        ("A chuva tinha parado de manhã.", "tinha", "parado"), ("Ana vai cantar no coral.", "vai", "cantar"), ("Nós havíamos chegado cedo.", "havíamos", "chegado"),
        ("O bebê começou a andar ontem.", "começou", "andar"), ("Eu estava lendo o jornal.", "estava", "lendo")]


def fnom(R):
    s, w, k = R.choice(FNOM)
    if R.random() < 0.6:
        return it("Na frase %s, a palavra %s está em qual forma nominal?" % (g(s), g(w)), k,
                  [x for x in ("infinitivo", "gerúndio", "particípio", "presente do indicativo") if x != k],
                  "%s é %s (%s)." % (g(w), k, {"infinitivo": "termina em -r", "gerúndio": "termina em -ndo", "particípio": "termina em -ado, -ido ou é irregular"}[k]))
    words = [x for x in re.findall(r"[\wáéíóúâêôãõç]+", s.lower()) if x != w]
    if len(words) < 3:
        return None
    return it("Na frase %s, qual palavra está no %s?" % (g(s), k), w, R.sample(words, 3), "%s está no %s." % (g(w), k))


def prel(R):
    s_, _ = R.choice(ADJ_T)
    m = re.search(r"<b>(.+?)</b>", s_)
    words = m.group(1).split()
    rel = None
    for i, w in enumerate(words):
        if w in ("que", "onde", "cujo", "cuja", "cujos", "cujas", "quem"):
            rel = " ".join(words[:i + 1]) if i <= 1 else None
            break
    if not rel:
        return None
    plain = re.sub("</?b>", "", s_)
    other = [x.strip(",.") for x in plain.split() if x.strip(",.") and x.strip(",.") not in rel.split()]
    if len(set(other)) < 3:
        return None
    return it("Na frase %s, qual é o pronome relativo (com a preposição, se houver)?" % g(plain), rel, R.sample(sorted(set(other)), 3),
              "%s retoma o termo anterior e introduz a oração adjetiva." % g(rel))


def locv(R):
    s_, aux, pr = R.choice(LOCV)
    words = re.findall(r"[\wáéíóúâêôãõç]+", s_.lower())
    a, other, kind = (aux, pr, "auxiliar") if R.random() < 0.5 else (pr, aux, "principal")
    w = [x for x in words if x != a]
    if len(w) < 3:
        return None
    return it("Na locução verbal de %s, qual é o verbo %s?" % (g(s_), kind), a, R.sample(w, 3),
              "%s é o auxiliar (flexionado); %s é o principal (em forma nominal)." % (g(aux), g(pr)))

def UNITS(grade):
    if grade == "8-ano":
        return [
            I("A", "termos-integrantes", "Complemento nominal e adjunto adnominal", "Complemento nominal",
              "Diferenciar objetos, complemento nominal e adjunto adnominal e reconhecer os termos integrantes da oração.",
              "complemento nominal, adjunto adnominal, objeto direto e indireto",
              "O complemento nominal completa um nome.", "Medo de escuro (complemento nominal); casa de madeira (adjunto adnominal).",
              ["Termos integrantes completam o sentido: objeto direto, objeto indireto, complemento nominal e agente da passiva.",
               "Complemento nominal completa um substantivo abstrato, adjetivo ou advérbio, sempre com preposição (medo de, favorável a).",
               "Adjunto adnominal caracteriza um substantivo (casa de madeira, o amor de mãe).",
               "Dica: se o termo sofre a ação (a construção da ponte → a ponte é construída), é complemento nominal; se pratica ou possui, é adjunto."],
              [("«A leitura do livro foi proveitosa.» Qual é a função de «do livro»?", ["O livro é lido: sofre a ação.", "Completa o substantivo leitura."], "complemento nominal")],
              [("Confundir objeto indireto e complemento nominal.", "O objeto completa um verbo; o complemento nominal completa um nome."),
               ("Achar que todo termo com preposição ligado a nome é complemento.", "Casa de madeira é adjunto adnominal: indica característica.")],
              [("Por que o complemento nominal é «integrante»?", "Porque o nome precisa dele para ter sentido completo: medo de quê?"),
               ("O amor de mãe tem complemento nominal?", "Não: de mãe caracteriza o amor (a mãe ama), é adjunto adnominal.")],
              lambda K: std5(K, [("Qual é a função?", [(K.F(marca(TERM, LAB_T)), 20)]), ("Identifique o termo", [(K.F(marca(TERM, LAB_T)), 20)]),
                                 ("Mais frases", [(K.F(marca(TERM, LAB_T)), 20)])],
                             ["O complemento nominal completa um nome.", "Em medo de escuro, de escuro é complemento nominal.", "Em casa de madeira, de madeira é adjunto adnominal.",
                              "O objeto indireto completa um verbo.", "O complemento nominal sempre vem com preposição.", "Agente da passiva é um termo integrante."],
                             [("O complemento nominal completa um verbo.", "Completa um nome."), ("Em casa de madeira, de madeira é complemento nominal.", "É adjunto adnominal."),
                              ("O objeto direto tem preposição obrigatória.", "Não tem preposição obrigatória."), ("Em gosto de chocolate, de chocolate é complemento nominal.", "É objeto indireto (completa o verbo gostar)."),
                              ("Adjunto adnominal é um termo integrante.", "É acessório.")], "os termos integrantes",
                             mix=[(K.F(marca(TERM, LAB_T)), 20)])),
            I("A", "termos-acessorios-e-vocativo", "Termos acessórios e vocativo", "Termos acessórios",
              "Reconhecer adjunto adnominal, adjunto adverbial e aposto e diferenciar aposto e vocativo.",
              "adjunto adnominal, adjunto adverbial, aposto e vocativo, com a vírgula",
              "Vocativo chama; aposto explica.", "Pedro, venha (vocativo). Pedro, meu irmão, chegou (aposto).",
              ["Adjunto adnominal acompanha o substantivo (artigos, adjetivos, pronomes, numerais, locuções).",
               "Adjunto adverbial indica circunstância (tempo, lugar, modo…).", "Aposto explica ou resume um termo e vem entre vírgulas, travessões ou depois de dois-pontos.",
               "Vocativo chama o interlocutor e não pertence ao sujeito nem ao predicado."],
              [("«Brasília, a capital do país, fica no Planalto.» Qual é o aposto?", ["Explica quem é Brasília."], "a capital do país")],
              [("Confundir aposto e vocativo.", "O vocativo é um chamado; o aposto explica um termo da oração."), ("Achar que o vocativo é o sujeito.", "Pedro, venha aqui: o sujeito é você (oculto).")],
              [("O vocativo sempre tem vírgula?", "Sim, ele é isolado por vírgula; pode vir com ó ou ô."), ("O aposto pode vir depois de dois-pontos?", "Sim: Comprei tudo: arroz, feijão e óleo.")],
              lambda K: std5(K, [("Função do termo", [(K.F(marca(ACESS, LAB_A)), 20)]), ("Aposto e vocativo", [(K.F(marca(ACESS, LAB_A)), 20)]),
                                 ("Adjuntos", [(K.F(marca(ACESS, LAB_A)), 20)])],
                             ["O vocativo chama o interlocutor.", "O aposto explica um termo da oração.", "O adjunto adverbial indica circunstância.",
                              "O vocativo não faz parte do sujeito nem do predicado.", "O aposto vem entre vírgulas ou travessões.", "Artigos funcionam como adjuntos adnominais."],
                             [("O vocativo é o sujeito da oração.", "O vocativo não pertence ao sujeito."), ("O aposto indica circunstância de tempo.", "Quem indica circunstância é o adjunto adverbial."),
                              ("O vocativo dispensa vírgula.", "O vocativo é isolado por vírgula."), ("O adjunto adnominal acompanha o verbo.", "Acompanha o substantivo."),
                              ("Aposto e vocativo são a mesma coisa.", "O aposto explica; o vocativo chama.")], "os termos acessórios",
                             mix=[(K.F(marca(ACESS, LAB_A)), 20)])),
            I("A", "vozes-verbais", "Vozes verbais", "Vozes verbais",
              "Reconhecer as vozes ativa, passiva (analítica e sintética) e reflexiva e transformar a voz ativa em passiva.",
              "voz ativa, passiva analítica e sintética, reflexiva e agente da passiva",
              "Na passiva, o sujeito sofre a ação.", "O vaso foi quebrado pelo menino (passiva analítica); vendem-se casas (sintética).",
              ["Ativa: o sujeito pratica a ação.", "Passiva analítica: ser + particípio + agente da passiva (pelo menino).",
               "Passiva sintética: verbo transitivo direto + se; o verbo concorda com o sujeito (vendem-se casas).",
               "Para transformar: o objeto direto vira sujeito, o verbo vai para ser + particípio no mesmo tempo, o sujeito vira agente da passiva."],
              [("Passe para a passiva: «A polícia prendeu o ladrão.»", ["Objeto o ladrão vira sujeito.", "Prendeu → foi preso."], "O ladrão foi preso pela polícia.")],
              [("Escrever «Vende-se casas».", "Na passiva sintética o verbo concorda: vendem-se casas."), ("Mudar o tempo verbal na transformação.", "Prendeu (pretérito) → foi preso (pretérito).")],
              [("O que é o agente da passiva?", "É quem pratica a ação na voz passiva: pelo menino."), ("Ela se penteou é passiva?", "Não: é reflexiva, porque ela pratica e sofre a ação.")],
              lambda K: std5(K, [("Qual é a voz?", [(K.F(_cls(VOZ, VOZ_EX, "Em que voz está esta oração? {k}", "Qual destas orações está na {v}?")), 20)]),
                                 ("Ativa e passiva", [(K.F(para_passiva), 20)]),
                                 ("Concordância na passiva", [(K.F(G.lacuna([("____ casas na praia.", "Vendem-se", ["Vende-se", "Vendesse", "Venderá-se"], "Vendem-se casas: o verbo concorda com casas."),
                                                                            ("____ apartamentos no centro.", "Alugam-se", ["Aluga-se", "Alugasse", "Alugou-se"], "Concorda com apartamentos."),
                                                                            ("____ bicicletas.", "Consertam-se", ["Conserta-se", "Consertasse", "Consertou-se"], "Concorda com bicicletas."),
                                                                            ("____ uma casa na praia.", "Vende-se", ["Vendem-se", "Vendesse-se", "Venderam-se"], "Sujeito singular: vende-se uma casa."),
                                                                            ("____ livros usados.", "Compram-se", ["Compra-se", "Comprasse", "Comprou-se"], "Concorda com livros."),
                                                                            ("____ de professores.", "Precisa-se", ["Precisam-se", "Precisasse", "Precisaram-se"], "Com preposição, o se indetermina o sujeito: singular."),
                                                                            ("____ de bons livros.", "Gosta-se", ["Gostam-se", "Gostasse", "Gostaram-se"], "Com preposição: singular."),
                                                                            ("O vaso foi ____ pelo menino.", "quebrado", ["quebrou", "quebrava", "quebrando"], "Passiva analítica: ser + particípio."),
                                                                            ("As provas serão ____ pela professora.", "corrigidas", ["corrigido", "corrigindo", "corrigiram"], "O particípio concorda com provas."),
                                                                            ("A ponte foi ____ pela chuva.", "destruída", ["destruído", "destruindo", "destruiu"], "O particípio concorda com ponte."),
                                                                            ("Os muros foram ____ pelos pedreiros.", "construídos", ["construído", "construindo", "construíram"], "Concorda com muros."),
                                                                            ("____ muitos erros nesse texto.", "Cometeram-se", ["Cometeu-se", "Cometesse", "Comete-se"], "Concorda com erros."),
                                                                            ("____ o resultado ontem.", "Anunciou-se", ["Anunciaram-se", "Anunciasse", "Anunciam-se"], "Sujeito singular: o resultado."),
                                                                            ("____ novas regras.", "Criaram-se", ["Criou-se", "Criasse", "Cria-se"], "Concorda com regras.")])), 20)])],
                             ["Na voz ativa, o sujeito pratica a ação.", "Vendem-se casas está na voz passiva sintética.", "Ela se penteou está na voz reflexiva.",
                              "O agente da passiva indica quem pratica a ação.", "A passiva analítica usa ser + particípio.", "Na passiva sintética o verbo concorda com o sujeito."],
                             [("Vende-se casas está correto.", "Vendem-se casas."), ("O menino se machucou está na voz passiva.", "Está na voz reflexiva."),
                              ("Na voz passiva o sujeito pratica a ação.", "Na passiva o sujeito sofre a ação."), ("A passiva analítica usa estar + gerúndio.", "Usa ser + particípio."),
                              ("Na transformação, o tempo verbal muda.", "O tempo verbal se mantém.")], "as vozes verbais")),
            I("A", "periodo-composto-por-coordenacao", "Período composto por coordenação", "Orações coordenadas",
              "Reconhecer orações coordenadas assindéticas e sindéticas e classificar as sindéticas (aditivas, adversativas, alternativas, conclusivas e explicativas).",
              "orações coordenadas assindéticas e sindéticas e as conjunções coordenativas",
              "Coordenadas são independentes.", "A conjunção dá o sentido: mas opõe, logo conclui, pois (antes do verbo) explica.",
              ["Orações coordenadas têm sentido completo e não dependem uma da outra.", "Assindéticas: sem conjunção (Cheguei, vi, venci).",
               "Sindéticas: com conjunção: aditiva (e, nem), adversativa (mas, porém), alternativa (ou… ou), conclusiva (logo, portanto), explicativa (pois, porque).",
               "Pois antes do verbo é explicativo; depois do verbo, entre vírgulas, é conclusivo."],
              [("«Estudou bastante; logo, passou.» Classifique a segunda oração.", ["Logo indica conclusão."], "coordenada sindética conclusiva")],
              [("Classificar pela conjunção sem olhar o sentido.", "Saí cedo e cheguei atrasado: o e tem valor adversativo."), ("Confundir pois explicativo e conclusivo.", "Veja a posição: antes do verbo explica; depois conclui.")],
              [("Coordenada e subordinada: qual a diferença?", "A subordinada depende da principal e exerce função nela; a coordenada é independente."),
               ("Toda vírgula separa orações coordenadas?", "Não, mas as assindéticas são separadas por vírgula.")],
              lambda K: std5(K, [("Classifique a coordenada", [(K.F(_cls(COORD, COORD_EX, "Classifique a oração introduzida pela conjunção destacada: {k}", "Em qual frase a conjunção destacada é {v}?")), 20)]),
                                 ("Conjunções coordenativas", CONJ8, "A conjunção {k} é…", "Qual conjunção é {v}?", dict(fe="{k}: {v}")),
                                 ("Sindética ou assindética?", [(K.F(_back([(a, "coordenação " + b) for a, b in SINDE] + [(a, "coordenação sindética") for a, _ in COORD],
                                                                          {"coordenação sindética": "Há conjunção ligando as orações.", "coordenação assindética": "As orações não são ligadas por conjunção."},
                                                                          "Qual destes períodos tem {v}?")), 20)])],
                             ["Mas é uma conjunção adversativa.", "Logo é uma conjunção conclusiva.", "Cheguei, vi, venci tem orações assindéticas.", "Ou… ou é alternativa.",
                              "Pois antes do verbo é explicativo.", "Orações coordenadas são independentes."],
                             [("Portanto é adversativa.", "É conclusiva."), ("Cheguei, vi, venci tem orações sindéticas.", "Não há conjunção: são assindéticas."),
                              ("Nem é alternativa.", "Nem é aditiva."), ("Orações coordenadas dependem da principal.", "São independentes."), ("Porém é conclusiva.", "Porém é adversativa.")],
                             "as orações coordenadas")),
            I("A", "crase", "Crase", "Crase",
              "Empregar o acento grave indicativo de crase e diferenciar a, à e há.",
              "quando usar à, às, àquele e há, com os casos em que não há crase",
              "Crase = preposição a + artigo a.", "Troque por masculino: vou à escola → vou ao colégio.",
              ["Há crase quando o termo regente pede a e o termo seguinte aceita o artigo a.", "Teste: troque a palavra feminina por uma masculina; se aparecer ao, use à.",
               "Não há crase antes de masculino, verbo, artigo indefinido, pronomes pessoais e de tratamento.", "Há (verbo haver) indica tempo passado: há dez anos."],
              [("«Vou ____ praia.»", ["Vou ao clube → vou à praia."], "à")],
              [("Usar crase antes de verbo.", "Começou a chover: sem crase."), ("Confundir há e a.", "Há dez anos (passado); daqui a dez anos (futuro).")],
              [("Crase com nomes de cidades?", "Use o teste volto de/volto da: volto da Bahia → vou à Bahia; volto de Curitiba → vou a Curitiba."),
               ("Às vezes tem crase?", "Sim, é locução adverbial feminina.")],
              lambda K: std5(K, [("A, à, às ou há?", [(K.F(G.lacuna(CRASE[:17])), 20)]), ("Mais casos", [(K.F(G.lacuna(CRASE[17:])), 20)]),
                                 ("Com ou sem crase?", [(K.G2(CRASE_R, "Qual destas expressões é {g}?", "Qual destas expressões NÃO é {g}?", "{x}: {g}."), 20)])],
                             ["Crase é a fusão da preposição a com o artigo a.", "Não há crase antes de verbo.", "Às vezes tem crase.", "Há indica tempo passado.",
                              "Não há crase antes de palavra masculina.", "A + aquela = àquela."],
                             [("Há crase antes de verbo.", "Não há crase antes de verbo."), ("Daqui há dez dias está correto.", "Daqui a dez dias (futuro)."),
                              ("Andou à cavalo está correto.", "A cavalo: palavra masculina."), ("Há crase antes de artigo indefinido.", "Não há crase antes de uma."),
                              ("Refiro-me à você está correto.", "Refiro-me a você.")], "a crase")),
            I("A", "colocacao-pronominal", "Colocação pronominal", "Colocação pronominal",
              "Empregar próclise, ênclise e mesóclise de acordo com a norma-padrão.",
              "próclise, ênclise e mesóclise e as palavras que atraem o pronome",
              "Palavra negativa atrai o pronome.", "Não me diga (próclise); diga-me (ênclise); dar-te-ei (mesóclise).",
              ["Próclise: pronome antes do verbo, com palavras atrativas (não, nunca, quem, que, já, sempre, talvez).",
               "Ênclise: pronome depois do verbo, com hífen; usada em início de frase na norma-padrão e no imperativo afirmativo.",
               "Mesóclise: no futuro do presente e do pretérito, sem palavra atrativa (dar-te-ei).", "No português falado no Brasil, a próclise é comum; em textos formais, siga a norma."],
              [("«Não ____.» (diga + me)", ["Não atrai o pronome: próclise."], "Não me diga.")],
              [("Escrever «Não diga-me».", "Não é palavra atrativa: não me diga."), ("Usar mesóclise com palavra atrativa.", "Não te darei (e não «não dar-te-ei»).")],
              [("Começar frase com pronome oblíquo é erro?", "Na norma-padrão escrita, sim (Diga-me). Na fala do Brasil é comum."),
               ("A mesóclise ainda é usada?", "Pouco, mais em textos formais e literários.")],
              lambda K: std5(K, [("Próclise, ênclise ou mesóclise?", [(K.F(_cls(COL_T + [("Isto é tudo.", "sem pronome oblíquo")], dict(COL_EX, **{"sem pronome oblíquo": "Não há pronome oblíquo."}),
                                                                                 "Que colocação pronominal aparece nesta frase? {k}", "Qual frase apresenta {v}?")), 20)]),
                                 ("Frase correta", [(K.F(colocacao), 20)]),
                                 ("Palavras atrativas", [(K.G2(ATRAT, "Qual destas é {g}?", "Qual destas NÃO é {g}?", "{x}: {g}."), 20)])],
                             ["Não atrai o pronome para antes do verbo.", "Dar-te-ei é mesóclise.", "Diga-me é ênclise.", "A mesóclise ocorre no futuro.",
                              "Quem atrai o pronome.", "Na ênclise o pronome vem depois do verbo, com hífen."],
                             [("Não diga-me está de acordo com a norma-padrão.", "Não me diga."), ("Dar-te-ei é próclise.", "É mesóclise."),
                              ("A mesóclise ocorre no pretérito perfeito.", "Ocorre no futuro do presente e do pretérito."), ("Nunca não atrai o pronome.", "Nunca atrai o pronome."),
                              ("Na próclise o pronome vem depois do verbo.", "Vem antes.")], "a colocação pronominal")),
            I("P", "emprego-da-virgula", "Emprego da vírgula", "Vírgula",
              "Empregar a vírgula de acordo com a norma-padrão: vocativo, aposto, enumeração, adjunto deslocado, conjunções e orações.",
              "quando usar a vírgula e quando ela é proibida (entre sujeito e verbo)",
              "Nunca separe o sujeito do verbo.", "Use vírgula no vocativo, no aposto, na enumeração e antes de mas.",
              ["Use vírgula para isolar vocativo, aposto e expressões explicativas.", "Separe itens de uma enumeração (antes do e final, não).",
               "Separe adjuntos adverbiais deslocados e orações adverbiais antepostas.", "Não separe sujeito e verbo, nem verbo e complemento."],
              [("Qual está correta: «Os alunos, estudaram» ou «Os alunos estudaram»?", ["Não se separa sujeito e verbo."], "Os alunos estudaram.")],
              [("Separar o sujeito longo do verbo.", "O diretor da escola anunciou a festa: sem vírgula."), ("Esquecer a vírgula do vocativo.", "Ana, venha cá.")],
              [("Vírgula antes do e é proibida?", "Não sempre: usa-se quando os sujeitos são diferentes ou em polissíndeto."), ("Vírgula marca a pausa da fala?", "Nem sempre: ela segue regras de sintaxe.")],
              lambda K: std5(K, [("Pontuação correta", [(K.F(virgula), 20)]),
                                 ("Por que a vírgula?", [(K.F(vfun), 20)]),
                                 ("Vírgula proibida", [(K.F(certa([(a, b) for a, b, _ in VIRG], "Qual frase está pontuada corretamente?", "Qual frase tem erro de pontuação?")), 20)])],
                             ["Não se separa o sujeito do verbo com vírgula.", "O vocativo é isolado por vírgula.", "Usa-se vírgula antes de mas.", "O aposto fica entre vírgulas.",
                              "Itens de uma enumeração são separados por vírgula.", "A oração adverbial anteposta é separada por vírgula."],
                             [("Deve-se separar o sujeito do verbo.", "Nunca se separa o sujeito do verbo."), ("O vocativo dispensa vírgula.", "O vocativo é isolado por vírgula."),
                              ("Usa-se vírgula entre o verbo e o objeto.", "Não se separa o verbo do complemento."), ("A vírgula indica sempre uma pausa longa.", "A vírgula segue regras de sintaxe."),
                              ("O aposto nunca leva vírgula.", "O aposto fica entre vírgulas.")], "a vírgula")),
        ]
    return [
        I("A", "oracoes-subordinadas-substantivas", "Orações subordinadas substantivas", "Subordinadas substantivas",
          "Reconhecer e classificar as orações subordinadas substantivas: subjetiva, objetiva direta, objetiva indireta, completiva nominal, predicativa e apositiva.",
          "os seis tipos de oração subordinada substantiva e como identificá-los",
          "Substantiva = pode ser trocada por isso.", "Espero que você venha → espero isso (objetiva direta).",
          ["Troque a oração por isso: se der certo, é substantiva.", "Veja a função de isso na principal: sujeito, objeto direto, objeto indireto, complemento nominal, predicativo ou aposto.",
           "Começa geralmente com que ou se (conjunções integrantes)."],
          [("«É importante que todos votem.» Classifique.", ["Isso é importante: isso é sujeito."], "subjetiva")],
          [("Confundir objetiva indireta e completiva nominal.", "A objetiva indireta completa um verbo; a completiva, um nome (medo de que…)."),
           ("Confundir predicativa e subjetiva.", "Predicativa vem depois de verbo de ligação com sujeito expresso: O problema é que…")],
          [("O que é conjunção integrante?", "É o que ou o se que introduz a oração substantiva."), ("Por que se chamam substantivas?", "Porque têm as funções de um substantivo.")],
          lambda K: std5(K, [("Classifique a oração", [(K.F(_cls(SUBST, SUBST_EX, "Classifique a oração destacada (subordinada substantiva): {k}", "Em qual frase a oração destacada é {v}?")), 20)]),
                             ("Qual é o tipo?", [(K.F(_cls(SUBST_K, SUBST_EX2, "Qual é a classificação da oração destacada? {k}", "Qual frase traz uma {v}?")), 20)]),
                             ("Conceitos", [("subjetiva", "funciona como sujeito"), ("objetiva direta", "funciona como objeto direto"), ("objetiva indireta", "funciona como objeto indireto"),
                                            ("completiva nominal", "completa um nome"), ("predicativa", "funciona como predicativo do sujeito"), ("apositiva", "funciona como aposto")],
                              "A oração substantiva {k}…", "Que oração substantiva {v}?", dict(fe="{k}: {v}"))],
                         ["A oração substantiva pode ser trocada por isso.", "Em É importante que todos votem, a oração é subjetiva.", "Que e se são conjunções integrantes.",
                          "A completiva nominal completa um nome.", "A apositiva costuma vir depois de dois-pontos.", "A predicativa vem depois de verbo de ligação."],
                         [("A completiva nominal completa um verbo.", "Completa um nome."), ("Espero que você venha tem oração subjetiva.", "É objetiva direta."),
                          ("A objetiva indireta não tem preposição.", "Tem preposição exigida pelo verbo."), ("Que integrante substitui um nome anterior.", "Isso é o pronome relativo."),
                          ("A predicativa funciona como objeto.", "Funciona como predicativo do sujeito.")], "as orações substantivas")),
        I("A", "oracoes-subordinadas-adjetivas", "Orações subordinadas adjetivas", "Subordinadas adjetivas",
          "Diferenciar orações adjetivas restritivas e explicativas e empregar pronomes relativos (que, quem, onde, cujo, o qual) com a preposição adequada.",
          "restritivas e explicativas, a vírgula e os pronomes relativos com preposição",
          "Explicativa vem entre vírgulas.", "Restritiva limita; explicativa acrescenta uma informação geral.",
          ["A oração adjetiva caracteriza um substantivo e começa com pronome relativo.", "Restritiva: limita o sentido, sem vírgulas (Os alunos que estudaram passaram).",
           "Explicativa: informação geral, entre vírgulas (O Sol, que é uma estrela, …).", "Se o verbo pede preposição, ela vem antes do relativo: o filme a que assisti."],
          [("«O livro ____ capa é azul.»", ["Indica posse: capa do livro."], "cuja")],
          [("Usar «cujo o».", "Cujo não aceita artigo depois: cujo pai, não cujo o pai."), ("Tirar a preposição do relativo.", "O filme que assisti → o filme a que assisti.")],
          [("A vírgula muda o sentido?", "Sim: Os alunos, que estudaram, passaram (todos estudaram) × Os alunos que estudaram passaram (só alguns)."),
           ("Onde pode ser usado para tempo?", "Não na norma-padrão: onde indica lugar.")],
          lambda K: std5(K, [("Restritiva ou explicativa?", [(K.F(_back(ADJ_T, {"restritiva": "Limita o sentido do termo, sem vírgulas.", "explicativa": "Acrescenta informação geral, entre vírgulas."},
                                                                     "Em qual frase a oração destacada é adjetiva {v}?")), 20)]),
                             ("Pronomes relativos", [(K.F(G.lacuna(RELAT[:12])), 20)]), ("Relativo com preposição", [(K.F(G.lacuna(RELAT[12:])), 20)])],
                         ["A oração explicativa vem entre vírgulas.", "Cujo indica posse.", "Onde indica lugar.", "A restritiva limita o sentido do termo.",
                          "Se o verbo pede preposição, ela vem antes do relativo.", "O pronome relativo retoma um termo anterior."],
                         [("Cujo o pai está correto.", "Cujo pai."), ("A explicativa não tem vírgulas.", "A explicativa vem entre vírgulas."), ("Onde pode indicar tempo na norma-padrão.", "Onde indica lugar."),
                          ("O filme que assisti segue a norma-padrão.", "O filme a que assisti."), ("A restritiva vem entre vírgulas.", "A restritiva não tem vírgulas.")],
                         "as orações adjetivas", mix=[(K.F(prel), 14), (K.F(G.lacuna(RELAT)), 6)])),
        I("A", "oracoes-subordinadas-adverbiais", "Orações subordinadas adverbiais", "Subordinadas adverbiais",
          "Classificar as orações subordinadas adverbiais (causal, consecutiva, condicional, concessiva, comparativa, conformativa, final, proporcional e temporal) pelas conjunções.",
          "os nove tipos de oração adverbial e as conjunções subordinativas",
          "A conjunção indica a circunstância.", "Embora (concessão), caso (condição), para que (finalidade), à medida que (proporção).",
          ["A oração adverbial funciona como adjunto adverbial da principal.", "Identifique a conjunção e a relação de sentido: causa, condição, concessão, tempo…",
           "Cuidado com como: causal (Como chovia, fiquei), comparativa (corre como um atleta) ou conformativa (agi como me ensinaram)."],
          [("«Embora estivesse doente, foi à aula.»", ["Embora: fato contrário que não impede o outro."], "concessiva")],
          [("Confundir causal e consecutiva.", "Causa: porque choveu. Consequência: choveu tanto que alagou."), ("Confundir concessiva e adversativa.", "Embora (subordinada concessiva); mas (coordenada adversativa).")],
          [("Toda oração com como é comparativa?", "Não: veja o sentido (causa, comparação ou conformidade)."), ("A adverbial pode vir antes da principal?", "Sim, e então é separada por vírgula.")],
          lambda K: std5(K, [("Classifique a oração", [(K.F(_cls(ADV, ADV_EX, "Classifique a oração destacada (subordinada adverbial): {k}", "Em qual frase a oração destacada é {v}?")), 20)]),
                             ("Conjunções subordinativas", CONJ9, "Que relação a conjunção {k} expressa?", "Qual conjunção expressa {v}?", dict(fe="{k}: {v}")),
                             ("Qual frase?", [(K.F(_back(ADV, ADV_EX, "Qual destas frases tem uma oração adverbial {v}?")), 20)])],
                         ["Embora introduz oração concessiva.", "Caso introduz oração condicional.", "Para que indica finalidade.", "À medida que indica proporção.",
                          "Tão… que indica consequência.", "Conforme introduz oração conformativa."],
                         [("Embora introduz oração causal.", "Introduz oração concessiva."), ("Para que indica causa.", "Indica finalidade."), ("Se introduz oração temporal.", "Introduz oração condicional."),
                          ("Quando introduz oração conformativa.", "Introduz oração temporal."), ("Tão… que indica comparação.", "Indica consequência.")], "as orações adverbiais")),
        I("A", "regencia-verbal-e-nominal", "Regência verbal e nominal", "Regência",
          "Empregar a regência de verbos (assistir, preferir, obedecer, chegar, aspirar, visar, esquecer, namorar, implicar) e de nomes de acordo com a norma-padrão.",
          "as preposições pedidas por verbos e nomes na norma-padrão",
          "O verbo ou o nome escolhe a preposição.", "Assistir ao filme; preferir X a Y; chegar a um lugar.",
          ["Regência é a relação entre um termo (verbo ou nome) e seu complemento.", "Assistir (ver) pede a; preferir pede a (e não do que); chegar e ir pedem a.",
           "Namorar e implicar (acarretar) são transitivos diretos.", "Nomes também pedem preposição: favorável a, apto a, responsável por."],
          [("«Prefiro praia ____ montanha.»", ["Preferir algo a algo."], "a")],
          [("Dizer «prefiro mais isso do que aquilo».", "Na norma-padrão: prefiro isso a aquilo."), ("Dizer «cheguei em casa».", "Na norma-padrão: cheguei a casa (ou cheguei em casa na fala).")],
          [("Por que estudar regência?", "Porque a escolha da preposição muda o sentido: aspirar o ar (respirar) × aspirar ao cargo (desejar)."),
           ("Regência e crase têm relação?", "Sim: a crase aparece quando o termo pede a e a palavra seguinte aceita o artigo a.")],
          lambda K: std5(K, [("Regência verbal", [(K.F(G.lacuna(REG[:12])), 20)]), ("Regência nominal", [(K.F(G.lacuna(REG[12:])), 20)]),
                             ("Sentidos diferentes", [("aspirar o ar", "respirar"), ("aspirar ao cargo", "desejar"), ("assistir ao jogo", "ver"), ("assistir o doente", "ajudar, dar assistência"),
                                                      ("visar o cheque", "pôr visto"), ("visar ao lucro", "ter como objetivo"), ("querer o livro", "desejar"), ("querer aos amigos", "estimar"),
                                                      ("proceder ao exame", "realizar"), ("proceder de Minas", "vir de, originar-se")], "Na norma-padrão, o que significa {k}?", "Qual expressão significa {v}?", dict(fe="{k}: {v}"))],
                         ["Assistir (ver) pede a preposição a.", "Preferir pede a preposição a.", "Namorar é transitivo direto.", "Obedecer pede a preposição a.",
                          "Aspirar ao cargo significa desejar o cargo.", "Favorável pede a preposição a."],
                         [("Prefiro isso do que aquilo segue a norma-padrão.", "Prefiro isso a aquilo."), ("Assisti o filme segue a norma-padrão.", "Assisti ao filme."),
                          ("Namorar com alguém segue a norma-padrão.", "Namorar alguém."), ("Aspirar o cargo significa desejar o cargo.", "Aspirar ao cargo."),
                          ("Responsável pede a preposição de.", "Responsável por.")], "a regência", mix=[(K.F(certa([("Assisti ao jogo.", "Assisti o jogo."), ("Prefiro chá a café.", "Prefiro mais chá do que café."),
                                                                  ("Obedeça aos pais.", "Obedeça os pais."), ("Chegamos ao estádio.", "Chegamos no estádio."),
                                                                  ("Ele namora Ana.", "Ele namora com Ana."), ("A mudança implicou gastos.", "A mudança implicou em gastos."),
                                                                  ("Esqueci-me da data.", "Esqueci-me a data."), ("Simpatizo com ele.", "Simpatizo-me com ele."),
                                                                  ("Ela aspira ao cargo.", "Ela aspira o cargo de diretora."), ("Perdoei ao amigo.", "Perdoei com o amigo."),
                                                                  ("Sou favorável à ideia.", "Sou favorável com a ideia."),
                                                                  ("Vou ao cinema.", "Vou no cinema.")],
                                                                 "Qual frase segue a regência da norma-padrão?", "Qual frase NÃO segue a regência da norma-padrão?")), 20)])),
        I("A", "concordancia-verbal-e-nominal", "Concordância verbal e nominal", "Concordância",
          "Aplicar casos especiais de concordância verbal (haver, fazer, passiva sintética, a maioria de, mais de um) e nominal (meio, bastante, anexo, obrigado, menos, é necessário).",
          "haver e fazer impessoais, vende-se ou vendem-se, meio, bastante, anexo, obrigado e menos",
          "Haver (existir) e fazer (tempo) ficam no singular.", "Havia muitas pessoas; faz dois anos.",
          ["O verbo concorda com o sujeito em número e pessoa.", "Haver no sentido de existir e fazer indicando tempo são impessoais: singular.",
           "Passiva sintética: vendem-se casas (o verbo concorda).", "Meio (um pouco) e menos são invariáveis; anexo e obrigado concordam."],
          [("«____ muitos problemas.» (haver)", ["Haver = existir: impessoal."], "Havia")],
          [("Dizer «haviam muitas pessoas».", "Havia muitas pessoas."), ("Dizer «menas».", "Menos é invariável.")],
          [("A maioria dos alunos fez ou fizeram?", "As duas formas são aceitas: o verbo concorda com maioria ou com alunos."),
           ("É proibido entrada ou é proibida a entrada?", "Sem artigo: é proibido entrada. Com artigo: é proibida a entrada.")],
          lambda K: std5(K, [("Concordância verbal", [(K.F(G.lacuna(CONC_V)), 20)]),
                             ("Concordância nominal", [(K.F(G.lacuna(CONC_N)), 20)]),
                             ("Qual está correta?", [(K.F(certa([("Havia muitas pessoas.", "Haviam muitas pessoas."), ("Faz dois anos.", "Fazem dois anos."),
                                                                     ("Vendem-se casas.", "Vende-se casas."), ("Ela está meio cansada.", "Ela está meia cansada."),
                                                                     ("Havia menos pessoas.", "Havia menas pessoas."), ("Seguem anexas as fotos.", "Seguem anexo as fotos."),
                                                                     ("Precisa-se de vendedores.", "Precisam-se de vendedores."), ("Mais de um aluno faltou.", "Mais de um aluno faltaram."),
                                                                     ("Deve haver soluções.", "Devem haver soluções."), ("Comprei bastantes livros.", "Comprei bastante livros."),
                                                                     ("Elas mesmas fizeram.", "Elas mesmo fizeram."), ("Muito obrigada, disse ela.", "Muito obrigado, disse ela."),
                                                                     ("Bateram três horas.", "Bateu três horas."), ("É meio-dia e meia.", "É meio-dia e meio.")], "Qual frase segue a norma-padrão?", "Qual frase tem erro de concordância?")), 20)])],
                         ["Haver no sentido de existir é impessoal.", "Faz dois anos está correto.", "Menos é invariável.", "Anexo concorda com o substantivo.",
                          "Meio, no sentido de um pouco, é invariável.", "Na passiva sintética, o verbo concorda com o sujeito."],
                         [("Haviam muitas pessoas está correto.", "Havia muitas pessoas."), ("Menas é aceito na norma-padrão.", "Menos é invariável."),
                          ("Fazem dois anos está correto.", "Faz dois anos."), ("Ela está meia cansada está correto.", "Ela está meio cansada."),
                          ("Vende-se casas está correto.", "Vendem-se casas.")], "a concordância")),
        I("P", "texto-dissertativo-argumentativo", "Texto dissertativo-argumentativo", "Texto argumentativo",
          "Planejar e produzir textos dissertativo-argumentativos: tese, argumentos, tipos de argumento, contra-argumentação, conectivos e conclusão.",
          "estrutura do texto dissertativo, tese, tipos de argumento e conectivos",
          "Tese + argumentos + conclusão.", "Argumentos de autoridade, dados, exemplos, comparação e causa e consequência.",
          ["A introdução apresenta o tema e a tese (o ponto de vista).", "Cada parágrafo de desenvolvimento traz um argumento com fundamentação.",
           "Os conectivos ligam as ideias (além disso, entretanto, portanto).", "A conclusão retoma a tese e pode propor soluções."],
          [("«Dados do IBGE mostram…» Que tipo de argumento?", ["Usa números de uma pesquisa."], "argumento por dados estatísticos")],
          [("Escrever só opinião, sem fundamentar.", "Use dados, exemplos e autoridades."), ("Usar a primeira pessoa em excesso.", "Prefira a impessoalidade em textos formais.")],
          [("Quantos parágrafos deve ter?", "Comumente quatro ou cinco: introdução, dois ou três de desenvolvimento e conclusão."),
           ("Posso usar exemplos pessoais?", "Em textos formais, prefira exemplos de conhecimento público.")],
          lambda K: std5(K, [("Partes do texto", DISS, "O que é {k}?", "A que corresponde esta definição: {v}?", dict(fe="{k}: {v}")),
                             ("Tipos de argumento", [(K.F(_cls(ARGT, ARGT_EX, "Que tipo de argumento aparece neste trecho? {k}", "Qual trecho é um {v}?")), 20)]),
                             ("Conectivos", CONEC9, "Para que serve o conectivo {k}?", "Qual conectivo serve para {v}?", dict(fe="{k}: {v}"))],
                         ["A tese é a opinião central do texto.", "O argumento de autoridade cita um especialista.", "Além disso acrescenta um argumento.", "A conclusão retoma a tese.",
                          "Dados estatísticos fortalecem o argumento.", "Entretanto introduz uma ideia contrária."],
                         [("A tese aparece só na conclusão.", "A tese aparece na introdução."), ("Portanto acrescenta um argumento.", "Portanto conclui."),
                          ("O argumento por exemplificação usa números.", "Quem usa números é o argumento por dados."), ("O texto dissertativo não precisa de argumentos.", "Os argumentos sustentam a tese."),
                          ("Em suma introduz o primeiro argumento.", "Em suma resume e conclui.")], "o texto argumentativo")),
        I("A", "formas-nominais-e-locucoes-verbais", "Formas nominais e locuções verbais", "Formas nominais",
          "Reconhecer infinitivo, gerúndio e particípio, identificar locuções verbais (auxiliar + principal) e tempos compostos.",
          "infinitivo, gerúndio, particípio, verbos auxiliares e tempos compostos",
          "Infinitivo -r, gerúndio -ndo, particípio -ado/-ido.", "Na locução verbal, o principal fica na forma nominal.",
          ["Infinitivo: estudar. Gerúndio: estudando. Particípio: estudado (ou irregular: feito, dito).",
           "Na locução verbal, o auxiliar é flexionado (vou, estou, tinha) e o principal fica no infinitivo, gerúndio ou particípio.",
           "Tempos compostos usam ter ou haver + particípio: tinha saído, tenho estudado."],
          [("Em «Estou lendo um livro», qual é o verbo principal?", ["Estou é auxiliar (flexionado).", "Lendo é o principal, no gerúndio."], "lendo")],
          [("Achar que o auxiliar é o verbo principal.", "O principal indica a ação: estou lendo → a ação é ler."), ("Usar «tinha pego» na escrita formal.", "Prefira tinha pegado (com ter e haver).")],
          [("Gerundismo é erro?", "O uso exagerado (vou estar enviando) é evitado em textos formais."), ("Particípio sempre termina em -do?", "Não: feito, dito, escrito, visto, posto são irregulares.")],
          lambda K: std5(K, [("Forma nominal", [(K.F(fnom), 20)]), ("Locuções verbais", [(K.F(locv), 20)]),
                             ("Particípio e gerúndio", [(K.F(G.participio), 10), (K.F(G.gerundio), 10)])],
                         ["Estudando está no gerúndio.", "Feito é particípio de fazer.", "Em vou estudar, vou é auxiliar.", "Tinha saído é tempo composto.",
                          "O infinitivo termina em -r.", "Na locução verbal, o auxiliar é flexionado."],
                         [("Estudado está no gerúndio.", "Está no particípio."), ("Em estou lendo, estou é o verbo principal.", "Estou é auxiliar."), ("O particípio de dizer é dizido.", "É dito."),
                          ("O gerúndio termina em -r.", "Termina em -ndo."), ("Tempos compostos usam ser + gerúndio.", "Usam ter ou haver + particípio.")], "as formas nominais")),
    ]
