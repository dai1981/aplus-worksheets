# -*- coding: utf-8 -*-
"""Simulado Detran, parte 3: habilitação e penalidades, álcool, celular e direção defensiva, primeiros socorros, meio ambiente e mecânica (drv.py br direcao-defensiva-e-cidadania)."""
import drv
from sci_common import item
from br_drv_d1 import ctx, pick3, GEN, WX, brl, multa, NAT

U = lambda *a, **k: drv.U("br", *a, **k)
GENP = GEN + ["Você vai visitar seus pais no interior.", "Você leva a família para a praia."]

# ================================================================ habilitação, infrações e penalidades
HAB_QA = [
    ("Qual é a idade mínima para tirar a primeira habilitação?", "18 anos", ["16 anos", "17 anos", "21 anos"],
     "Art. 140: é preciso ser penalmente imputável (18 anos), saber ler e escrever e ter documento de identidade e CPF."),
    ("Por quanto tempo vale a Permissão para Dirigir?", "Um ano", ["Seis meses", "Dois anos", "Cinco anos"],
     "Art. 148: a Permissão para Dirigir vale um ano. Depois, se não houver infrações que impeçam, o condutor recebe a CNH definitiva."),
    ("O que impede o condutor com Permissão para Dirigir de receber a CNH definitiva?", "Uma infração grave ou gravíssima, ou ser reincidente em infração média",
     ["Qualquer infração leve", "Não ter feito um curso de direção defensiva", "Ter mudado de cidade"],
     "Art. 148, § 3º: não pode ter cometido infração grave ou gravíssima nem ser reincidente em infração média."),
    ("Qual categoria permite dirigir um carro de passeio?", "Categoria B", ["Categoria A", "Categoria C", "Categoria D"],
     "B: veículos até 3.500 kg e até 8 lugares além do motorista. A: motos. C: carga. D: passageiros. E: combinações."),
    ("Qual categoria permite dirigir uma motocicleta?", "Categoria A", ["Categoria B", "Categoria C", "ACC"],
     "A: veículos de duas ou três rodas, como motos. A ACC é só para ciclomotores."),
    ("Até quantos lugares, além do motorista, um veículo da categoria B pode ter?", "8 lugares", ["6 lugares", "12 lugares", "20 lugares"],
     "Categoria B: até 3.500 kg de peso bruto e até 8 lugares, excluído o do motorista."),
    ("Por quanto tempo vale a CNH de um condutor com menos de 50 anos?", "10 anos", ["5 anos", "3 anos", "15 anos"],
     "Lei 14.071/2020: 10 anos até 49 anos, 5 anos de 50 a 69 anos e 3 anos a partir de 70 anos."),
    ("Dirigir com a CNH vencida há mais de 30 dias é qual infração?", "Gravíssima", ["Leve", "Média", "Não é infração"],
     "Art. 162, V: dirigir com a validade da CNH vencida há mais de 30 dias é infração gravíssima."),
    ("Quantos pontos tem uma infração gravíssima?", "7 pontos", ["5 pontos", "4 pontos", "10 pontos"], "Leve 3, média 4, grave 5 e gravíssima 7 pontos."),
    ("Qual é o valor da multa de uma infração gravíssima, sem multiplicador?", "R$ 293,47", ["R$ 195,23", "R$ 130,16", "R$ 88,38"],
     "Art. 258: leve R$ 88,38, média R$ 130,16, grave R$ 195,23 e gravíssima R$ 293,47."),
    ("Dirigir sem habilitação é qual infração?", "Gravíssima, com multa multiplicada por três", ["Grave", "Média", "Leve"],
     "Art. 162, I: dirigir sem possuir CNH ou Permissão é gravíssima, com multa vezes três e retenção do veículo."),
    ("Qual documento do veículo deve estar disponível na fiscalização?", "O CRLV, impresso ou digital", ["A nota fiscal do carro",
     "O manual do proprietário", "O comprovante de residência"], "O Certificado de Registro e Licenciamento do Veículo (CRLV) pode ser apresentado no celular."),
    ("O que acontece com quem dirige com a habilitação suspensa?", "Comete infração gravíssima e pode ter a CNH cassada", ["Paga só uma multa leve",
     "Não acontece nada se estiver acompanhado", "Recebe só uma advertência"], "Dirigir com o direito suspenso leva à cassação da CNH."),
]
HAB_TF = [
    "a idade mínima para tirar a primeira habilitação é [18 anos|16 anos|17 anos|21 anos]",
    "a Permissão para Dirigir vale [um ano|seis meses|dois anos|cinco anos]",
    "a categoria B permite dirigir veículos de até [3.500 kg|6.000 kg|1.500 kg|10.000 kg] de peso bruto",
    "a categoria A é para [motocicletas|carros de passeio|caminhões|ônibus]",
    "a infração leve vale [3 pontos|4 pontos|5 pontos|7 pontos]",
    "a infração média vale [4 pontos|3 pontos|5 pontos|7 pontos]",
    "a infração grave vale [5 pontos|3 pontos|4 pontos|7 pontos]",
    "a infração gravíssima vale [7 pontos|5 pontos|4 pontos|10 pontos]",
    "quem não tem infração gravíssima nos últimos 12 meses tem o direito de dirigir suspenso ao chegar a [40 pontos|20 pontos|30 pontos|50 pontos]",
    "com duas ou mais infrações gravíssimas, a suspensão vem ao chegar a [20 pontos|30 pontos|40 pontos|10 pontos]",
    "com uma infração gravíssima, a suspensão vem ao chegar a [30 pontos|20 pontos|40 pontos|50 pontos]",
    "a CNH de quem tem menos de 50 anos vale [10 anos|5 anos|3 anos|15 anos]",
    "a partir dos 70 anos a CNH vale [3 anos|5 anos|10 anos|1 ano]",
    ("os pontos são contados num período de 12 meses", "os pontos são contados durante toda a vida do condutor"),
    ("dirigir sem habilitação é gravíssima com multa vezes três", "dirigir sem habilitação é infração leve"),
]


def limit_of(g):
    return 20 if g >= 2 else (30 if g == 1 else 40)


def suspension(R, lv):
    g = R.choice([0, 0, 1, 1, 2, 3])
    others = R.choice([(0, 1, 2), (1, 1, 3), (2, 2, 1), (0, 3, 3), (1, 4, 2), (3, 2, 2), (0, 0, 5), (2, 3, 4), (4, 1, 0), (0, 2, 6)])
    lv_, md, gr = others
    tot = 3 * lv_ + 4 * md + 5 * gr + 7 * g
    lim = limit_of(g)
    susp = tot >= lim
    parts = []
    if lv_:
        parts.append("%d leve%s" % (lv_, "s" if lv_ > 1 else ""))
    if md:
        parts.append("%d média%s" % (md, "s" if md > 1 else ""))
    if gr:
        parts.append("%d grave%s" % (gr, "s" if gr > 1 else ""))
    if g:
        parts.append("%d gravíssima%s" % (g, "s" if g > 1 else ""))
    if not parts:
        return None
    lista = ", ".join(parts[:-1]) + (" e " if len(parts) > 1 else "") + parts[-1]
    k = R.randrange(2)
    if k == 0:
        a = "%d pontos" % tot
        w = ["%d pontos" % x for x in sorted({tot - 1, tot + 1, tot + 2, max(3, tot - 3), tot + 4} - {tot})]
        R.shuffle(w)
        return item("Nos últimos 12 meses você cometeu %s. Quantos pontos tem na CNH?" % lista, a, w[:3],
                    "Leve 3, média 4, grave 5, gravíssima 7: %d + %d + %d + %d = %d pontos." % (3 * lv_, 4 * md, 5 * gr, 7 * g, tot))
    a = "Sim, porque o limite no seu caso é %d pontos" % lim if susp else "Não, porque o limite no seu caso é %d pontos" % lim
    w = pick3(R, ["Sim, porque o limite no seu caso é %d pontos" % x for x in (20, 30, 40)] + ["Não, porque o limite no seu caso é %d pontos" % x for x in (20, 30, 40)], a)
    return item("Nos últimos 12 meses você cometeu %s, somando %d pontos. O seu direito de dirigir será suspenso?" % (lista, tot), a, w,
                "Lei 14.071/2020: 20 pontos com duas ou mais gravíssimas, 30 com uma gravíssima e 40 sem gravíssima. Você tem %d gravíssima%s."
                % (g, "s" if g != 1 else ""))


FINES = [("leve", 1), ("média", 1), ("grave", 1), ("gravíssima", 1), ("gravíssima", 3), ("gravíssima", 5), ("gravíssima", 10)]


def fine_calc(R, lv):
    n_, f = R.choice(FINES)
    a = multa(n_, f)
    w = pick3(R, [multa(x, y) for x, y in FINES], a)
    why = "Gravíssima: R$ 293,47%s." % ("" if f == 1 else " × %d = %s" % (f, a)) if n_ == "gravíssima" else "Art. 258: infração %s, %s." % (n_, a)
    return item("Qual é o valor de uma multa de infração %s%s?" % (n_, "" if f == 1 else " com multiplicador %d" % f), a, w, why)


VEIC = [("um carro de passeio com 5 lugares", "B"), ("uma motocicleta de 150 cc", "A"), ("um caminhão de 8 toneladas", "C"),
        ("um ônibus com 40 lugares", "D"), ("uma carreta (caminhão com reboque de mais de 6 toneladas)", "E"), ("uma van com 8 lugares além do motorista", "B"),
        ("uma caminhonete de 3 toneladas", "B"), ("um micro-ônibus com 20 lugares", "D"), ("um ciclomotor de 50 cc", "ACC ou A")]


def category(R, lv):
    v, c = R.choice(VEIC)
    a = "Categoria %s" % c if c != "ACC ou A" else "ACC ou categoria A"
    w = pick3(R, ["Categoria A", "Categoria B", "Categoria C", "Categoria D", "Categoria E", "ACC ou categoria A"], a)
    return item("Qual habilitação é necessária para dirigir %s?" % v, a, w,
                "A: duas ou três rodas. B: até 3.500 kg e 8 lugares além do motorista. C: carga acima de 3.500 kg. D: mais de 8 lugares. E: combinações com reboque pesado.")


def validity(R, lv):
    age = R.choice([19, 25, 34, 42, 49, 50, 55, 63, 69, 70, 74, 81])
    y = 10 if age < 50 else (5 if age < 70 else 3)
    a = "%d anos" % y
    w = [x for x in ["10 anos", "5 anos", "3 anos", "1 ano", "15 anos"] if x != a]
    R.shuffle(w)
    return item("Um condutor de %d anos renova a CNH. Por quanto tempo ela vai valer?" % age, a, w[:3],
                "Até 49 anos: 10 anos. De 50 a 69: 5 anos. A partir de 70: 3 anos.")


# ================================================================ álcool, celular e direção defensiva
DEF_QA = [
    ("Quanto de álcool o condutor pode ter no organismo para dirigir?", "Nenhum: qualquer quantidade é infração", ["Até um copo de cerveja",
     "Até 0,3 mg por litro de ar", "Até duas taças de vinho"], "Art. 165: dirigir sob a influência de álcool é gravíssima com multa vezes dez e suspensão por 12 meses."),
    ("Qual é a multa por dirigir sob a influência de álcool?", "R$ 2.934,70 (gravíssima vezes dez) e suspensão por 12 meses",
     ["R$ 293,47", "R$ 880,41 e suspensão por 1 mês", "Só a retenção do veículo"], "Art. 165: multa vezes dez, suspensão do direito de dirigir por 12 meses e recolhimento da CNH."),
    ("Recusar o teste do bafômetro tem qual consequência?", "As mesmas penalidades de dirigir sob a influência de álcool", ["Nenhuma",
     "Só uma advertência", "Uma multa leve"], "Art. 165-A: recusar o teste é infração gravíssima, multa vezes dez e suspensão por 12 meses."),
    ("A partir de que concentração dirigir alcoolizado é crime?", "0,3 mg de álcool por litro de ar expelido (ou 6 dg por litro de sangue)",
     ["0,05 mg por litro de ar", "1 g por litro de sangue", "Só se houver acidente"], "Art. 306: acima desses valores, além da infração, é crime de trânsito."),
    ("Dirigir segurando ou manuseando o celular é qual infração?", "Gravíssima (7 pontos)", ["Leve (3 pontos)", "Média (4 pontos)", "Não é infração"],
     "Art. 252, parágrafo único: segurar ou manusear o telefone celular dirigindo é gravíssima."),
    ("Deixar de usar o cinto de segurança é qual infração?", "Grave, com retenção do veículo até colocar o cinto", ["Leve", "Média", "Gravíssima com suspensão"],
     "Art. 167: o cinto é obrigatório para o condutor e todos os passageiros, em todas as vias."),
    ("Como devem viajar as crianças menores de 10 anos que não atingiram 1,45 m?", "No banco traseiro, na cadeirinha ou no assento adequado",
     ["No colo de um adulto no banco da frente", "No banco da frente, com o cinto", "Em qualquer lugar, se a viagem for curta"],
     "Resolução CONTRAN 819/2021: banco traseiro, com dispositivo de retenção adequado ao peso e à altura."),
    ("O que é direção defensiva?", "Dirigir de forma a evitar acidentes, apesar das ações erradas dos outros e das condições adversas",
     ["Dirigir sempre devagar na faixa da esquerda", "Reagir com força às provocações", "Usar a buzina para se defender"],
     "Direção defensiva é prever e evitar riscos."),
    ("Quais são as condições adversas estudadas na direção defensiva?", "Luz, tempo, via, trânsito, veículo e condutor", ["Só chuva e neblina",
     "Só a noite", "Só o estado do veículo"], "São seis condições adversas: de luz, de tempo, de via, de trânsito, de veículo e de condutor."),
    ("Em caso de aquaplanagem, o que fazer?", "Tirar o pé do acelerador, segurar o volante firme e não frear bruscamente",
     ["Frear com força", "Acelerar para sair rápido da água", "Virar o volante de um lado para o outro"],
     "Na aquaplanagem os pneus perdem contato com o asfalto; espere recuperar a aderência."),
    ("Com neblina, qual farol usar?", "O farol baixo (e o de neblina, se houver)", ["O farol alto", "Só a lanterna", "O pisca-alerta com o carro em movimento"],
     "O farol alto reflete na neblina e ofusca você."),
    ("Um carro vem de frente com o farol alto e ofusca você. O que fazer?", "Reduzir e olhar para o bordo direito da pista", ["Ligar o farol alto também",
     "Fechar os olhos por um instante", "Olhar direto para o farol"], "Olhar para a linha da direita ajuda a manter a direção sem ser ofuscado."),
    ("Numa viagem longa, de quanto em quanto tempo é bom parar para descansar?", "A cada duas horas, mais ou menos", ["A cada oito horas", "Só quando sentir sono forte",
     "Só para abastecer"], "O cansaço reduz a atenção e aumenta o tempo de reação."),
]
DEF_TF = [
    "para dirigir, a quantidade de álcool permitida no organismo é [zero|um copo de cerveja|0,3 mg por litro de ar|duas taças de vinho]",
    "dirigir sob a influência de álcool tem multa [vezes dez|vezes três|simples|vezes cinco] e suspensão por 12 meses",
    "recusar o bafômetro tem [as mesmas penalidades da embriaguez|nenhuma consequência|só uma advertência|uma multa leve]",
    "dirigir segurando o celular é infração [gravíssima|leve|média|grave]",
    "deixar de usar o cinto de segurança é infração [grave|leve|média|gravíssima]",
    "crianças menores de 10 anos que não atingiram 1,45 m viajam no banco [traseiro|da frente|que quiserem|do motorista]",
    "na aquaplanagem não se deve [frear bruscamente|segurar o volante firme|tirar o pé do acelerador|esperar recuperar a aderência]",
    "com neblina deve-se usar o farol [baixo|alto|desligado|de ré]",
    "ofuscado pelo farol de outro veículo, olhe para o bordo [direito|esquerdo|central|de cima]",
    "na direção defensiva há [seis|duas|três|dez] condições adversas: luz, tempo, via, trânsito, veículo e condutor",
    "o pisca-alerta deve ser usado [com o veículo imobilizado ou em emergência|sempre que chover|para estacionar em fila dupla|para ultrapassar]",
    ("crianças menores de 10 anos não podem ser levadas na garupa de moto", "crianças a partir de 5 anos podem viajar na garupa de moto"),
    ("o motociclista e o passageiro devem usar capacete", "na moto, só o condutor precisa usar capacete"),
]

DRINK = [("uma lata de cerveja", "Não, qualquer quantidade de álcool é infração"), ("uma taça de vinho no almoço", "Não, qualquer quantidade de álcool é infração"),
         ("um copo de chope", "Não, qualquer quantidade de álcool é infração"), ("uma dose de cachaça", "Não, qualquer quantidade de álcool é infração"),
         ("só refrigerante", "Sim, se estiver bem e descansado"), ("suco e água", "Sim, se estiver bem e descansado")]


def drink(R, lv):
    d, a = R.choice(DRINK)
    w = pick3(R, ["Não, qualquer quantidade de álcool é infração", "Sim, se estiver bem e descansado", "Sim, se esperar 15 minutos",
                  "Sim, se tomar um café antes", "Sim, se for um trajeto curto"], a)
    who = R.choice(["Você", "Seu amigo", "Sua irmã", "Seu vizinho"])
    return item("%s tomou %s e quer voltar dirigindo. Pode dirigir?" % (who, d), a, w,
                "Lei Seca: qualquer quantidade de álcool no sangue é infração gravíssima (multa vezes dez e suspensão por 12 meses). Café ou banho não eliminam o álcool.")


def breath(R, lv):
    x = R.choice([0.08, 0.12, 0.18, 0.25, 0.29, 0.31, 0.35, 0.42, 0.5, 0.6])
    crime = x >= 0.3
    a = "Infração gravíssima e também crime de trânsito" if crime else "Infração gravíssima, mas não crime"
    w = pick3(R, ["Infração gravíssima e também crime de trânsito", "Infração gravíssima, mas não crime", "Nenhuma infração",
                  "Só uma advertência por escrito", "Infração leve"], a)
    xs = ("%.2f" % x).replace(".", ",")
    return item("O bafômetro mostra %s mg de álcool por litro de ar expelido (valor já considerado). Qual é a situação do condutor?" % xs, a, w,
                "Qualquer valor é infração (art. 165). A partir de 0,3 mg/L também é crime (art. 306).")


SEATS = [("um bebê de 8 meses", "No banco traseiro, no bebê conforto voltado para trás"),
         ("uma criança de 3 anos", "No banco traseiro, na cadeirinha"),
         ("uma criança de 6 anos com 1,15 m", "No banco traseiro, no assento de elevação"),
         ("uma criança de 9 anos com 1,30 m", "No banco traseiro, com assento de elevação e cinto"),
         ("um adolescente de 12 anos com 1,55 m", "Em qualquer banco, com o cinto de segurança")]


def seat(R, lv):
    c, a = R.choice(SEATS)
    w = pick3(R, [x[1] for x in SEATS] + ["No colo de um adulto, no banco da frente", "No banco da frente, só com o cinto"], a)
    return item("Como deve viajar %s num carro?" % c, a, w,
                "Resolução CONTRAN 819/2021: menores de 10 anos que não atingiram 1,45 m vão no banco traseiro, com o dispositivo adequado ao peso e à altura.")


INF = [("dirigir sob a influência de álcool", "gravíssima", 10), ("recusar o teste do bafômetro", "gravíssima", 10),
       ("dirigir segurando o celular", "gravíssima", 1), ("dirigir usando fone de ouvido", "média", 1), ("deixar de usar o cinto de segurança", "grave", 1),
       ("levar uma criança de 4 anos sem cadeirinha", "gravíssima", 1), ("pilotar moto sem capacete", "gravíssima", 1),
       ("levar na garupa da moto uma criança de 8 anos", "gravíssima", 1), ("levar passageiro na moto sem capacete", "gravíssima", 1),
       ("dirigir com o braço para fora do veículo", "média", 1), ("dirigir calçando chinelo que não se firma nos pés", "média", 1)]


def infr(R, lv):
    w_, n_, f = R.choice(INF)
    k = R.randrange(3)
    if k == 0:
        a = "Infração %s" % n_
        w = [x for x in ["Infração leve", "Infração média", "Infração grave", "Infração gravíssima"] if x != a]
        return item("O que é %s?" % w_, a, w, "É infração %s (%d pontos)." % (n_, NAT[n_][0]))
    if k == 1:
        a = "%d pontos" % NAT[n_][0]
        w = [x for x in ["3 pontos", "4 pontos", "5 pontos", "7 pontos"] if x != a]
        return item("Quantos pontos recebe quem é flagrado ao %s?" % w_, a, w, "É infração %s: %d pontos." % (n_, NAT[n_][0]))
    a = multa(n_, f)
    w = pick3(R, [multa(x, y) for x, y in (("leve", 1), ("média", 1), ("grave", 1), ("gravíssima", 1), ("gravíssima", 3), ("gravíssima", 10))], a)
    return item("Qual é a multa para quem é flagrado ao %s?" % w_, a, w, "Infração %s%s: %s." % (n_, "" if f == 1 else " com multa vezes %d" % f, a))


PHONE = [("segura o celular para ver o mapa enquanto dirige", "Sim, infração gravíssima"),
         ("digita uma mensagem parado no sinal vermelho, com o carro ligado", "Sim, infração gravíssima"),
         ("usa o GPS do celular preso no suporte, sem mexer nele", "Não, desde que não segure nem manuseie o aparelho"),
         ("dirige com fone de ouvido ligado ao celular", "Sim, infração média"),
         ("atende o celular segurando-o junto ao ouvido", "Sim, infração gravíssima"),
         ("estaciona num local permitido, desliga o carro e liga para um amigo", "Não, porque não está dirigindo")]


def phone(R, lv):
    s, a = R.choice(PHONE)
    w = pick3(R, ["Sim, infração gravíssima", "Sim, infração média", "Não, desde que não segure nem manuseie o aparelho",
                  "Não, porque não está dirigindo", "Sim, infração leve"], a)
    who = R.choice(["Um condutor", "Uma condutora", "Seu colega de trabalho", "Uma motorista de aplicativo"])
    return item("%s %s. É infração?" % (who, s), a, w,
                "Art. 252: segurar ou manusear o celular dirigindo é gravíssima; usar fone de ouvido é média. Com o carro estacionado e desligado não se está dirigindo.")


ADV = [("chuva forte", "condição adversa de tempo"), ("neblina", "condição adversa de tempo"), ("vento lateral forte", "condição adversa de tempo"),
       ("sol baixo ofuscando", "condição adversa de luz"), ("a noite sem iluminação", "condição adversa de luz"),
       ("buracos e pista sem acostamento", "condição adversa de via"), ("obras e desvios", "condição adversa de via"),
       ("congestionamento", "condição adversa de trânsito"), ("horário de saída das escolas", "condição adversa de trânsito"),
       ("pneus carecas", "condição adversa de veículo"), ("freios gastos", "condição adversa de veículo"),
       ("sono e cansaço", "condição adversa de condutor"), ("uso de remédio que dá sonolência", "condição adversa de condutor"),
       ("nervosismo depois de uma discussão", "condição adversa de condutor")]


def adverse(R, lv):
    c, a = R.choice(ADV)
    w = [x for x in ["Condição adversa de tempo", "Condição adversa de luz", "Condição adversa de via", "Condição adversa de trânsito",
                     "Condição adversa de veículo", "Condição adversa de condutor"] if x.lower() != a]
    R.shuffle(w)
    return item("Na direção defensiva, %s é que tipo de condição adversa?" % c, a[0].upper() + a[1:], w[:3],
                "As seis condições adversas são de luz, tempo, via, trânsito, veículo e condutor. %s: %s." % (c[0].upper() + c[1:], a))


SITU = [("A pista está molhada e o carro começa a aquaplanar.", "Tiro o pé do acelerador e seguro o volante firme, sem frear bruscamente"),
        ("Há neblina densa na rodovia.", "Reduzo a velocidade, ligo o farol baixo e aumento a distância"),
        ("Um carro vem de frente com o farol alto.", "Reduzo e olho para o bordo direito da pista"),
        ("Você sente sono dirigindo à noite.", "Paro num local seguro para descansar"),
        ("O pneu dianteiro fura numa reta.", "Seguro o volante firme e reduzo aos poucos, sem frear bruscamente"),
        ("Um motorista buzina e faz gestos agressivos para você.", "Mantenho a calma e não reajo à provocação"),
        ("Começa a chover depois de dias de seca.", "Reduzo a velocidade, porque a pista fica muito escorregadia no início")]


def situ(R, lv):
    s, a = R.choice(SITU)
    w = pick3(R, ["Freio com força para parar logo", "Ligo o farol alto para enxergar melhor", "Acelero para sair da situação",
                  "Ligo o pisca-alerta e continuo na mesma velocidade", "Respondo com a buzina"], a)
    return item(s + " O que é mais seguro?", a, w, "Direção defensiva: reduzir o risco, manter o controle e não criar um perigo novo.")


# ================================================================ primeiros socorros
PS_QA = [
    ("Qual é o número do SAMU?", "192", ["193", "190", "191"], "192: SAMU. 193: Corpo de Bombeiros. 190: Polícia Militar. 191: Polícia Rodoviária Federal."),
    ("Qual é o número do Corpo de Bombeiros?", "193", ["192", "190", "191"], "193: Corpo de Bombeiros."),
    ("Qual é o número da Polícia Rodoviária Federal?", "191", ["190", "192", "193"], "191: PRF, nas rodovias federais."),
    ("Qual é a primeira coisa a fazer ao chegar num acidente?", "Sinalizar o local para evitar novos acidentes", ["Retirar as vítimas dos carros",
     "Dar água às vítimas", "Tirar fotos"], "Primeiro proteja o local, depois chame o socorro e só então ajude as vítimas."),
    ("Uma vítima de moto está caída e consciente, com capacete. O que fazer com o capacete?", "Não retirar o capacete", ["Retirar logo para ela respirar",
     "Retirar e colocar embaixo da cabeça", "Girar o capacete para ver o rosto"], "Retirar o capacete pode agravar uma lesão na coluna."),
    ("Pode dar água a uma vítima de acidente?", "Não, porque ela pode precisar de cirurgia ou engasgar", ["Sim, sempre", "Sim, se ela pedir",
     "Sim, com açúcar"], "Não dê nada para a vítima comer ou beber."),
    ("Quando se pode remover uma vítima do local?", "Só se houver risco maior, como fogo ou explosão", ["Sempre, para levá-la ao hospital",
     "Sempre que ela pedir", "Quando ela estiver inconsciente"], "Movimentar a vítima pode agravar lesões; espere o socorro, salvo perigo imediato."),
    ("Como estancar um sangramento forte?", "Comprimir o ferimento com um pano limpo", ["Lavar com álcool", "Deixar sangrar para limpar",
     "Colocar terra ou pó de café"], "A compressão direta é a forma mais segura de controlar a hemorragia."),
    ("Qual é o ritmo das compressões no peito na reanimação de um adulto?", "100 a 120 por minuto", ["20 a 30 por minuto", "60 por minuto", "200 por minuto"],
     "Compressões fortes (5 a 6 cm) e rápidas, de 100 a 120 por minuto, no centro do peito."),
    ("O que fazer numa queimadura?", "Resfriar com água corrente limpa", ["Passar pasta de dente", "Furar as bolhas", "Passar manteiga"],
     "Não aplique produtos caseiros nem fure bolhas."),
    ("Deixar de prestar socorro a uma vítima, estando envolvido no acidente, é o quê?", "Infração gravíssima e crime de trânsito",
     ["Infração leve", "Nada, se o seguro pagar", "Só falta de educação"], "Art. 176 e art. 304: chamar o socorro também é uma forma de prestar socorro."),
]
PS_TF = [
    "o número do SAMU é [192|193|190|191]",
    "o número do Corpo de Bombeiros é [193|192|190|191]",
    "o número da Polícia Rodoviária Federal é [191|190|192|193]",
    "o número da Polícia Militar é [190|191|192|193]",
    "o triângulo deve ficar a pelo menos [30 metros|5 metros|10 metros|1 metro] atrás do veículo",
    "não se deve retirar o capacete de um [motociclista acidentado|ciclista que caiu de leve|motociclista que só parou|passageiro sem ferimentos]",
    "as compressões no peito de um adulto devem ser de [100 a 120 por minuto|20 por minuto|60 por minuto|200 por minuto]",
    "para conter um sangramento, comprima o ferimento com [um pano limpo|algodão molhado em álcool|terra|pó de café]",
    "numa queimadura, use [água corrente limpa|manteiga|pasta de dente|óleo]",
    "a vítima só deve ser removida se houver [risco maior, como fogo|dor nas costas|frio|chuva fraca]",
    ("chamar o socorro também é uma forma de prestar socorro", "só quem é médico pode prestar socorro"),
    ("primeiro se sinaliza o local, depois se ajuda a vítima", "primeiro se tira a vítima do carro, depois se sinaliza o local"),
]

CALLS = [("um incêndio no veículo", "193 (Bombeiros)"), ("uma vítima ferida que precisa de atendimento médico", "192 (SAMU)"),
         ("um acidente numa rodovia federal", "191 (PRF)"), ("uma briga e ameaças depois de uma batida na cidade", "190 (Polícia Militar)"),
         ("uma vítima presa nas ferragens", "193 (Bombeiros)"), ("uma pessoa desmaiada na calçada", "192 (SAMU)")]


def call(R, lv):
    s, a = R.choice(CALLS)
    w = [x for x in ["192 (SAMU)", "193 (Bombeiros)", "190 (Polícia Militar)", "191 (PRF)"] if x != a]
    return item("Você presencia %s. Para que número é mais adequado ligar?" % s, a, w,
                "192: SAMU. 193: Bombeiros (incêndio, resgate). 190: Polícia Militar. 191: PRF nas rodovias federais.")


COND = [("", False), (", com chuva", True), (", à noite", True), (", com neblina", True), (", de dia e com tempo bom", False)]


def steps(R, lv):
    v = R.choice([30, 40, 50, 60, 70, 80, 90, 100, 110])
    cond, wet = R.choice(COND)
    n_ = v * 2 if wet else v
    a = "Cerca de %d passos longos" % n_
    w = ["Cerca de %d passos longos" % x for x in sorted({v // 2, v * 2, v, v + 30, v * 3} - {n_})]
    R.shuffle(w)
    return item("Houve um acidente numa via de %d km/h%s. Pela regra prática, a que distância antes do acidente começa a sinalização?"
                % (v, cond), a, w[:3],
                "Regra prática: um passo longo para cada km/h da velocidade da via%s. %d km/h: cerca de %d passos."
                % (" e o dobro com chuva, neblina ou à noite" if wet else "", v, n_))


VIT = [("está desacordada, mas respira", "Mantê-la como está, observar a respiração e esperar o socorro"),
       ("não respira e não responde", "Chamar o 192 e começar as compressões no peito"),
       ("tem um sangramento forte na perna", "Comprimir o ferimento com um pano limpo"),
       ("está pálida, suada e com a pele fria", "Mantê-la deitada e aquecida, sem dar nada para beber"),
       ("tem um pedaço de metal cravado no braço", "Não retirar o objeto e esperar o socorro"),
       ("tem uma fratura exposta na perna", "Cobrir o ferimento com um pano limpo, sem tentar pôr o osso no lugar"),
       ("tem queimaduras no braço", "Resfriar com água corrente limpa"),
       ("reclama de dor no pescoço", "Não mexer na cabeça nem no pescoço e esperar o socorro")]
WHO = ["O motorista do outro carro", "Um motociclista", "Um ciclista", "Um pedestre atropelado", "A passageira do seu carro", "Um caminhoneiro"]


def victim(R, lv):
    v, a = R.choice(VIT)
    who = R.choice(WHO)
    if "metal" in v and who == "Um ciclista":
        who = "O ciclista"
    w = pick3(R, [x[1] for x in VIT] + ["Dar água com açúcar", "Levantá-la e levá-la no seu carro ao hospital", "Retirar o objeto e lavar com álcool"], a)
    return item("Depois de sinalizar o local e chamar o socorro, você vê que a vítima (%s) %s. O que fazer?" % (who.lower(), v), a, w,
                "Até o socorro chegar: não mover a vítima, controlar o que for possível e mantê-la calma.")


ORDER_PS = ["Sinalizar o local", "Chamar o socorro", "Verificar se a vítima está consciente e respirando", "Esperar o socorro, mantendo a vítima calma"]


def ps_order(R, lv):
    i = R.randrange(3)
    a = ORDER_PS[i + 1]
    w = [x for x in ORDER_PS + ["Retirar a vítima do carro"] if x != a]
    R.shuffle(w)
    return item("Num acidente, depois de «%s», qual é o próximo passo?" % ORDER_PS[i].lower(), a, w[:3],
                "Sequência: sinalizar o local, chamar o socorro, verificar a vítima e esperar o socorro.")


# ================================================================ meio ambiente, convívio e mecânica
MA_QA = [
    ("Jogar lixo pela janela do carro é infração?", "Sim, infração média", ["Não, se for papel", "Só em rodovias", "Não é infração"],
     "Art. 172: atirar objetos ou substâncias do veículo é infração média."),
    ("Usar som alto no carro, audível do lado de fora, é infração?", "Sim, infração grave", ["Não, se for de dia", "Só em hospitais", "Não é infração"],
     "Art. 228: usar som em volume ou frequência não autorizados é infração grave."),
    ("Em que horário é proibido usar a buzina?", "Entre 22h e 6h", ["Entre 12h e 14h", "Entre 18h e 20h", "Nunca é proibido"],
     "Art. 227, IV: usar a buzina entre 22h e 6h é infração leve."),
    ("Para que serve o catalisador?", "Para reduzir os gases poluentes do escapamento", ["Para economizar combustível", "Para aumentar a potência",
     "Para resfriar o motor"], "O catalisador transforma parte dos gases tóxicos em gases menos nocivos."),
    ("O que fazer com o óleo usado do motor?", "Entregar num posto ou oficina para descarte correto", ["Jogar no ralo", "Jogar na terra",
     "Misturar com a gasolina"], "Um litro de óleo pode contaminar milhares de litros de água."),
    ("Qual é a profundidade mínima dos sulcos do pneu?", "1,6 mm", ["0,5 mm", "3 mm", "5 mm"], "Abaixo de 1,6 mm (indicador TWI) o pneu está careca."),
    ("A luz do óleo acende no painel com o carro andando. O que fazer?", "Parar com segurança e desligar o motor", ["Continuar até o destino",
     "Acelerar para aumentar a pressão", "Ignorar se o carro estiver normal"], "Sem pressão de óleo o motor pode fundir."),
    ("O ponteiro de temperatura sobe muito. O que fazer?", "Parar e esperar esfriar antes de abrir o reservatório", ["Abrir logo a tampa do radiador",
     "Jogar água fria no motor quente", "Acelerar para ventilar"], "Abrir o sistema quente pode causar queimaduras graves."),
    ("O carro puxa para um lado com o volante solto. Qual é a causa provável?", "Desalinhamento ou pneus com pressão diferente", ["Óleo velho",
     "Bateria fraca", "Filtro de ar sujo"], "Faça o alinhamento e confira a calibragem."),
    ("O volante treme em certa velocidade. Qual é a causa provável?", "Rodas desbalanceadas", ["Falta de combustível", "Lâmpada queimada",
     "Óleo de câmbio baixo"], "O balanceamento corrige a vibração."),
    ("Quando calibrar os pneus?", "Com os pneus frios, na pressão do manual", ["Logo depois de uma viagem longa", "Só quando parecerem murchos",
     "Uma vez por ano"], "Com o pneu quente a medida fica maior do que a real."),
    ("Para que serve o fluido de freio?", "Para transmitir a força do pedal até as rodas", ["Para lubrificar o motor", "Para resfriar o radiador",
     "Para limpar o para-brisa"], "Com fluido baixo ou velho o freio perde eficiência."),
]
MA_TF = [
    "atirar objetos do veículo é infração [média|leve|grave|que não tem multa]",
    "usar som alto no veículo é infração [grave|leve|média|gravíssima]",
    "é proibido usar a buzina entre [22h e 6h|12h e 14h|18h e 20h|6h e 8h]",
    "o catalisador serve para reduzir [os gases poluentes|o consumo de óleo|o barulho da buzina|o desgaste dos pneus]",
    "a profundidade mínima dos sulcos do pneu é [1,6 mm|0,5 mm|3 mm|5 mm]",
    "os pneus devem ser calibrados [frios|logo depois de uma viagem|quentes|com o carro carregado]",
    "vibração no volante em certa velocidade costuma indicar falta de [balanceamento|óleo|combustível|água no limpador]",
    "o carro puxando para um lado costuma indicar falta de [alinhamento|balanceamento|óleo|bateria]",
    "a luz do óleo acesa com o carro andando exige [parar e desligar o motor|acelerar mais|completar com água|seguir viagem]",
    "o óleo usado do motor deve ser [entregue num posto ou oficina|jogado no ralo|enterrado|queimado]",
    ("o motor regulado polui menos e gasta menos combustível", "o motor desregulado polui menos"),
    ("o ciclista e o pedestre merecem respeito e espaço na via", "o carro tem sempre a preferência sobre o ciclista"),
]

PANEL = [("a luz do óleo", "Parar com segurança e desligar o motor"), ("a luz da bateria", "Verificar o alternador e a correia o quanto antes"),
         ("a luz do freio de mão, com ele solto", "Verificar o nível do fluido de freio"), ("o ponteiro de temperatura no máximo", "Parar e esperar o motor esfriar"),
         ("a luz da injeção eletrônica", "Levar o carro a uma oficina para verificar"), ("a luz do cinto de segurança", "Colocar o cinto de segurança")]


def panel_light(R, lv):
    s, a = R.choice(PANEL)
    w = pick3(R, [x[1] for x in PANEL] + ["Ignorar, porque é só um aviso", "Acelerar para a luz apagar"], a)
    return item("Com o carro andando, acende no painel %s. O que fazer?" % s, a, w, "%s: %s." % (s[0].upper() + s[1:], a.lower()))


def fuel(R, lv):
    km = R.choice([120, 180, 240, 300, 360, 420, 480, 540])
    kml = R.choice([8, 10, 12, 15])
    pr = R.choice([5.5, 5.8, 6.0, 6.2, 4.2, 4.5])
    lit = km / float(kml)
    if lit != int(lit):
        return None
    cost = lit * pr
    k = R.randrange(2)
    if k == 0:
        a = "%d litros" % lit
        w = ["%d litros" % x for x in sorted({int(lit) * 2, max(1, int(lit) // 2), int(lit) + 5, int(lit) + 10, max(1, int(lit) - 5)} - {int(lit)})]
        R.shuffle(w)
        return item("Seu carro faz %d km por litro. Quantos litros ele gasta numa viagem de %d km?" % (kml, km), a, w[:3],
                    "%d ÷ %d = %d litros." % (km, kml, lit))
    a = brl(cost)
    w = pick3(R, [brl(cost * f) for f in (0.5, 1.5, 2, 1.25, 0.8)], a)
    return item("Seu carro faz %d km por litro e o combustível custa %s o litro. Quanto custa uma viagem de %d km?" % (kml, brl(pr), km), a, w,
                "%d ÷ %d = %d litros. %d × %s = %s." % (km, kml, lit, lit, brl(pr), a))


def flex(R, lv):
    g = R.choice([5.49, 5.79, 5.99, 6.19, 6.39, 6.59])
    ratio = R.choice([0.6, 0.64, 0.67, 0.69, 0.72, 0.75, 0.8])
    e = round(g * ratio, 2)
    r = e / g
    ok = r <= 0.7
    a = "Etanol, porque custa até 70% do preço da gasolina" if ok else "Gasolina, porque o etanol custa mais de 70% do preço dela"
    w = pick3(R, ["Etanol, porque custa até 70% do preço da gasolina", "Gasolina, porque o etanol custa mais de 70% do preço dela",
                  "Etanol, porque é sempre mais barato", "Gasolina, porque é sempre mais econômica", "Tanto faz, o consumo é igual"], a)
    return item("Seu carro é flex. A gasolina custa %s e o etanol %s o litro. Qual compensa mais, pela regra dos 70%%?" % (brl(g), brl(e)), a, w,
                "%s ÷ %s ≈ %d%%. O etanol rende cerca de 70%% da gasolina, então compensa quando custa até 70%% dela."
                % (brl(e), brl(g), round(r * 100)))


HORN = [(23, False), (5, False), (22, False), (0, False), (2, False), (6, True), (7, True), (13, True), (21, True), (18, True)]


def horn(R, lv):
    h, ok = R.choice(HORN)
    a = "Sim, com um toque breve para evitar um acidente" if ok else "Não, entre 22h e 6h o uso da buzina é proibido"
    w = pick3(R, ["Sim, com um toque breve para evitar um acidente", "Não, entre 22h e 6h o uso da buzina é proibido",
                  "Sim, com toques longos e repetidos", "Sim, para chamar alguém em casa", "Não, a buzina é sempre proibida"], a)
    return item("São %dh e você precisa avisar um ciclista distraído de um perigo. Pode usar a buzina?" % h, a, w,
                "Art. 41 e 227: a buzina só pode ser usada com toque breve, para advertências necessárias, e é proibida entre 22h e 6h.")


PARTS = [("o radiador", "resfriar o motor"), ("o alternador", "gerar energia e recarregar a bateria"), ("a bateria", "dar a partida e alimentar o sistema elétrico"),
         ("o amortecedor", "manter os pneus em contato com o solo e controlar as oscilações"), ("a embreagem", "ligar e desligar o motor do câmbio para trocar a marcha"),
         ("o catalisador", "reduzir os gases poluentes"), ("o filtro de ar", "impedir que a poeira entre no motor"), ("as velas de ignição", "produzir a faísca que queima o combustível"),
         ("o óleo do motor", "lubrificar as peças do motor"), ("o fluido de freio", "transmitir a força do pedal às rodas")]


def part(R, lv):
    p_, f = R.choice(PARTS)
    if R.random() < 0.5:
        w = pick3(R, [x[1] for x in PARTS], f)
        return item("Para que serve %s?" % p_, f[0].upper() + f[1:], [x[0].upper() + x[1:] for x in w], "%s serve para %s." % (p_[0].upper() + p_[1:], f))
    w = pick3(R, [x[0] for x in PARTS], p_)
    return item("Qual peça ou item serve para %s?" % f, p_[0].upper() + p_[1:], [x[0].upper() + x[1:] for x in w], "%s serve para %s." % (p_[0].upper() + p_[1:], f))


ENV = [("jogar uma lata de refrigerante pela janela do carro", "média"), ("dirigir com o som alto, ouvido do lado de fora", "grave"),
       ("usar a buzina às 23h numa rua residencial", "leve"), ("tocar a buzina de forma prolongada e sucessiva", "leve"),
       ("circular com o escapamento furado, fazendo barulho excessivo", "grave"), ("circular soltando fumaça acima do permitido", "grave"),
       ("transportar areia sem cobertura, derramando na pista", "gravíssima"), ("jogar uma bituca de cigarro acesa na rodovia", "média")]


def env(R, lv):
    w_, n_ = R.choice(ENV)
    k = R.randrange(3)
    if k == 0:
        a = "Infração %s" % n_
        w = [x for x in ["Infração leve", "Infração média", "Infração grave", "Infração gravíssima"] if x != a]
        return item("Qual é a natureza da infração de %s?" % w_, a, w, "É infração %s (%d pontos)." % (n_, NAT[n_][0]))
    if k == 1:
        a = "%d pontos" % NAT[n_][0]
        w = [x for x in ["3 pontos", "4 pontos", "5 pontos", "7 pontos"] if x != a]
        return item("Quantos pontos recebe quem é flagrado ao %s?" % w_, a, w, "É infração %s: %d pontos." % (n_, NAT[n_][0]))
    a = multa(n_)
    w = [multa(x) for x in NAT if x != n_]
    return item("Qual é a multa para quem é flagrado ao %s?" % w_, a, w, "É infração %s: %s." % (n_, a))


def kml(R, lv):
    lit = R.choice([20, 25, 30, 35, 40, 45, 50])
    k = R.choice([8, 9, 10, 11, 12, 13, 14, 15])
    km = lit * k
    a = "%d km por litro" % k
    w = ["%d km por litro" % x for x in sorted({k - 2, k - 1, k + 1, k + 2, k + 3} - {k}) if x > 3]
    R.shuffle(w)
    return item("Você encheu o tanque, rodou %d km e precisou de %d litros para encher de novo. Qual é o consumo médio do carro?" % (km, lit), a, w[:3],
                "%d km ÷ %d litros = %d km por litro." % (km, lit, k))


def pressure(R, lv):
    rec = R.choice([28, 30, 32, 34, 35])
    hot = R.random() < 0.5
    m = rec + R.choice([-4, -2, 0, 2, 3]) if not hot else rec + R.choice([2, 3, 4])
    if hot:
        a = "Esperar os pneus esfriarem e medir de novo"
        why = "Com o pneu quente a pressão sobe; calibre sempre a frio, pela pressão do manual."
    elif m < rec:
        a = "Completar até %d libras" % rec
        why = "A pressão está abaixo do recomendado: pneu murcho gasta mais e esquenta."
    elif m > rec:
        a = "Tirar ar até %d libras" % rec
        why = "A pressão está acima do recomendado: o pneu perde aderência."
    else:
        a = "Nada, a pressão está correta"
        why = "A pressão medida é a do manual."
    w = pick3(R, ["Completar até %d libras" % rec, "Tirar ar até %d libras" % rec, "Nada, a pressão está correta",
                  "Esperar os pneus esfriarem e medir de novo", "Completar até %d libras" % (rec + 10)], a)
    return item("O manual pede %d libras. Você mede %d libras %s. O que fazer?" % (rec, m, "logo depois de uma viagem de 300 km" if hot else "com os pneus frios"),
                a, w, why)


def tyre(R, lv):
    mm = R.choice([0.8, 1.0, 1.2, 1.5, 1.6, 2.0, 2.5, 3.0, 4.0])
    ok = mm >= 1.6
    a = "Pode rodar, mas deve ser acompanhado" if ok else "Deve ser trocado, porque está abaixo de 1,6 mm"
    w = pick3(R, ["Pode rodar, mas deve ser acompanhado", "Deve ser trocado, porque está abaixo de 1,6 mm", "Pode rodar até 0,5 mm",
                  "Só precisa trocar se furar", "Basta calibrar com mais ar"], a)
    mms = ("%g" % mm).replace(".", ",")
    return item("O sulco do pneu do seu carro mede %s mm. O que isso indica?" % mms, a, w, "O mínimo legal é 1,6 mm (indicador TWI).")


UNITS = [
    U("habilitacao-infracoes-e-penalidades", 1, "Habilitação, categorias, pontos, multas e suspensão", "Habilitação e penalidades",
      "Simulado Detran: idade mínima, Permissão para Dirigir, categorias A a E, validade da CNH, pontos (3, 4, 5, 7), valores das multas e suspensão por 20, 30 ou 40 pontos. 1000 questões.",
      "Leve 3, média 4, grave 5, gravíssima 7", "Permissão para Dirigir, categorias, validade da CNH, pontos e valores das multas, suspensão e cassação.",
      "Habilitação (arts. 140 a 160 do CTB), penalidades (arts. 256 a 263) e mudanças da Lei 14.071/2020",
      ["A <b>Permissão para Dirigir</b> vale <b>um ano</b>. Uma infração grave ou gravíssima, ou repetir uma média, impede a CNH definitiva.",
       "Pontos: <b>leve 3</b>, <b>média 4</b>, <b>grave 5</b>, <b>gravíssima 7</b>. Multas: R$ 88,38, R$ 130,16, R$ 195,23 e R$ 293,47.",
       "Suspensão em 12 meses: <b>20 pontos</b> com duas ou mais gravíssimas, <b>30</b> com uma e <b>40</b> sem nenhuma."],
      [("Em 12 meses: 2 médias, 1 grave e 1 gravíssima. Quantos pontos e há suspensão?", ["4 + 4 + 5 + 7 = 20 pontos", "Com uma gravíssima o limite é 30"],
        "20 pontos, sem suspensão")],
      ["Achar que o limite de suspensão é sempre 20 pontos.", "Confundir a categoria B (até 8 lugares) com a D.", "Esquecer que a CNH vencida há mais de 30 dias é gravíssima."],
      [("Com quantos pontos a CNH é suspensa?", "20 pontos com duas ou mais gravíssimas, 30 com uma gravíssima e 40 sem gravíssima, nos últimos 12 meses."),
       ("Quanto tempo vale a CNH?", "10 anos até 49 anos, 5 anos de 50 a 69 e 3 anos a partir de 70.")],
      dict(qa=HAB_QA, tf=HAB_TF, topic="a habilitação e as penalidades"),
      [(30, ctx(suspension, GEN)), (10, fine_calc), (12, ctx(category, GEN)), (8, validity)]),
    U("alcool-celular-e-direcao-defensiva", 2, "Lei Seca, celular, cinto, cadeirinha e direção defensiva", "Álcool, celular e direção defensiva",
      "Simulado Detran: Lei Seca, bafômetro, crime de trânsito, celular, cinto, cadeirinha, condições adversas, aquaplanagem, neblina e cansaço. 1000 questões com respostas.",
      "Álcool: tolerância zero", "Álcool e bafômetro, celular, cinto e transporte de crianças, as seis condições adversas e como agir na chuva, na neblina e com sono.",
      "Lei Seca (arts. 165, 165-A e 306), uso do celular (art. 252), cinto (art. 167), Resolução CONTRAN 819/2021 e direção defensiva",
      ["<b>Álcool</b>: qualquer quantidade é infração gravíssima, multa vezes dez e suspensão por 12 meses. A partir de <b>0,3 mg/L</b> também é crime.",
       "<b>Segurar o celular</b> dirigindo é gravíssima. Sem <b>cinto</b>: grave. Menores de 10 anos com menos de 1,45 m vão atrás, na cadeirinha.",
       "<b>Condições adversas</b>: luz, tempo, via, trânsito, veículo e condutor. Na aquaplanagem, tire o pé e não freie bruscamente."],
      [("O bafômetro mostra 0,35 mg/L. Qual é a situação?", ["Qualquer valor é infração", "0,35 é maior que 0,3"], "Infração gravíssima e crime de trânsito")],
      ["Achar que um copo de cerveja é permitido.", "Pensar que café ou banho tiram o álcool do organismo.", "Usar o farol alto na neblina."],
      [("Posso dirigir depois de um copo de cerveja?", "Não. Qualquer quantidade de álcool é infração."),
       ("E se eu recusar o bafômetro?", "Recebe as mesmas penalidades: multa vezes dez e suspensão por 12 meses.")],
      dict(qa=DEF_QA, tf=DEF_TF, topic="o álcool e a direção defensiva", w_roman=4, w_count=3),
      [(14, ctx(drink, GEN)), (12, ctx(breath, GEN)), (12, ctx(seat, GENP)), (14, adverse), (14, ctx(situ, GEN)), (16, ctx(infr, GEN)), (14, ctx(phone, GEN))]),
    U("primeiros-socorros", 3, "Primeiros socorros: sinalizar, chamar o socorro e cuidar da vítima", "Primeiros socorros",
      "Simulado Detran: números de emergência (192, 193, 190, 191), sinalização do local, capacete, hemorragia, reanimação, queimaduras e omissão de socorro. 1000 questões.",
      "Sinalize, chame o socorro, cuide sem mover", "Como sinalizar o local, quem chamar, o que fazer e o que não fazer com a vítima, e as penalidades por omissão de socorro.",
      "Noções de primeiros socorros (Resolução CONTRAN 789/2020) e arts. 176 e 304 do CTB",
      ["Primeiro <b>sinalize</b> o local (pisca-alerta e triângulo). Depois <b>chame o socorro</b>: <b>192</b> SAMU, <b>193</b> Bombeiros, <b>190</b> PM, <b>191</b> PRF.",
       "<b>Não mova</b> a vítima, salvo risco de fogo ou explosão. <b>Não tire o capacete</b> do motociclista. Não dê água.",
       "Regra prática da sinalização: <b>um passo longo para cada km/h</b> da velocidade da via (o dobro com chuva, neblina ou à noite)."],
      [("Acidente numa via de 80 km/h, com chuva. Onde começa a sinalização?", ["80 passos longos", "Com chuva, o dobro"], "Cerca de 160 passos longos")],
      ["Tirar a vítima do carro logo.", "Retirar o capacete do motociclista.", "Ir embora achando que não precisa ajudar."],
      [("Quem não é médico pode prestar socorro?", "Sim. Sinalizar o local e chamar o SAMU (192) já é prestar socorro."),
       ("Posso mover a vítima?", "Só se houver um risco maior, como fogo, explosão ou atropelamento.")],
      dict(qa=PS_QA, tf=PS_TF, topic="os primeiros socorros", w_roman=4, w_count=3),
      [(18, ctx(call, GEN)), (16, ctx(steps, GEN)), (10, ps_order), (24, ctx(victim, GEN))]),
    U("meio-ambiente-convivio-e-mecanica", 4, "Meio ambiente, convívio social e noções de mecânica", "Meio ambiente e mecânica",
      "Simulado Detran: poluição, lixo, som alto e buzina, respeito no trânsito, luzes do painel, pneus (1,6 mm), alinhamento, balanceamento, freios e consumo. 1000 questões.",
      "Carro cuidado polui menos e é mais seguro", "Poluição e ruído, lixo e óleo, convívio social, luzes do painel, pneus, alinhamento, balanceamento, freios e cálculo de consumo.",
      "Meio ambiente e convívio social e noções de funcionamento do veículo (Resolução CONTRAN 789/2020) e infrações dos arts. 172, 227 e 228",
      ["<b>Meio ambiente</b>: motor regulado, catalisador, óleo usado entregue para descarte. Jogar lixo pela janela é infração <b>média</b>; som alto, <b>grave</b>.",
       "<b>Buzina</b>: proibida entre <b>22h e 6h</b>. Respeite pedestres e ciclistas: o maior cuida do menor.",
       "<b>Pneus</b>: sulco mínimo de <b>1,6 mm</b> e calibragem com o pneu frio. Volante tremendo: balanceamento. Carro puxando: alinhamento."],
      [("O carro faz 12 km/L. Quanto gasta em 360 km a R$ 6,00 o litro?", ["360 ÷ 12 = 30 litros", "30 × 6 = 180"], "R$ 180,00")],
      ["Continuar andando com a luz do óleo acesa.", "Abrir o radiador com o motor quente.", "Calibrar os pneus logo depois de uma viagem."],
      [("O que fazer com o óleo trocado do carro?", "Entregar num posto ou oficina para descarte correto. Nunca jogar no ralo ou na terra."),
       ("Qual é o mínimo de sulco do pneu?", "1,6 mm, marcado pelo indicador TWI.")],
      dict(qa=MA_QA, tf=MA_TF, topic="o meio ambiente e a mecânica", w_roman=4, w_count=3),
      [(14, ctx(panel_light, GEN)), (8, fuel), (12, ctx(tyre, GEN)), (14, flex), (10, ctx(horn, GEN)), (16, part), (18, ctx(env, GEN)), (10, kml), (12, ctx(pressure, GEN))]),
]
