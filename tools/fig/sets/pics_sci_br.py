# -*- coding: utf-8 -*-
"""Brasil (BNCC: Ciências do 1.º ao 9.º ano, Ciências da Natureza no Ensino Médio): drawings that other countries use too, with Portuguese names,
own drawings (the layers of the Amazon forest, flying rivers, the mangrove, the pre-salt layer, the Southern Cross, sugar cane to ethanol, the Caatinga) and Portuguese curves.
new name = drawing | title / part = name ~ what it does"""
import copy, importlib, re
from pics_sci import P, E, R, T as TX, HIT, K
BASE = {}
for m in "pics_sci pics_sci_ca pics_sci_nz pics_sci_ie pics_sci_sg pics_sci_in pics_sci_za pics_sci_de pics_sci_ph pics_sci_fr".split(): BASE.update(importlib.import_module(m).PIC)
BG = {"CO₂ in the air": "CO₂ do ar", "solar eclipse": "eclipse solar", "lunar eclipse": "eclipse lunar", "right side": "lado direito", "left side": "lado esquerdo"}
T = """br-corpo = body | O corpo humano
 head = cabeça ~ tem os olhos, as orelhas, o nariz e a boca
 neck = pescoço ~ liga a cabeça ao tronco
 arm = braço ~ vai do ombro ao cotovelo
 shoulder = ombro ~ deixa o braço girar para todos os lados
 chest = peito ~ sobe e desce quando você respira
 tummy = barriga ~ ronca quando você está com fome
 elbow = cotovelo ~ dobra o braço
 hand = mão ~ segura e sente
 leg = perna ~ sustenta você quando anda
 knee = joelho ~ dobra a perna
 foot = pé ~ se apoia no chão
br-planta = plant | Uma planta com flor
 root = raiz ~ prende a planta e tira água do solo
 stem = caule ~ sustenta as folhas e a flor
 leaf = folha ~ recebe a luz
 flower = flor ~ vai formar o fruto e as sementes
br-ave = bird | Uma ave
 tail = cauda ~ ajuda a virar e a frear
 leg = pata ~ tem garras para se agarrar
 bod = penas ~ cobrem o corpo e o mantêm aquecido
 wing = asa ~ empurra o ar no voo
 head = cabeça ~ tem os olhos
 beak = bico ~ dá pistas do que a ave come
br-peixe = fish | Um peixe
 tail = nadadeira da cauda ~ empurra o peixe para a frente
 dor = nadadeira das costas ~ não deixa o peixe tombar
 bod = escamas ~ cobrem o corpo inteiro
 gill = brânquias ~ retiram o oxigênio dissolvido na água
 eye = olho ~ não tem pálpebra
 mo = boca ~ deixa entrar a água e o alimento
br-inseto = insect | Um inseto
 ant = antenas ~ servem para cheirar e tocar
 leg = seis patas ~ são sempre três pares
 abd = abdômen ~ tem dentro o tubo digestivo
 tho = tórax ~ sustenta as patas e as asas
 head = cabeça ~ tem os olhos e as antenas
 wing = asas ~ servem para voar
br-dente = tooth | Um dente por dentro
 en = esmalte ~ é a camada branca e muito dura que protege o dente
 den = dentina ~ fica debaixo do esmalte e é menos dura
 pulp = polpa ~ tem nervos: é ali que dói
 gum = gengiva ~ envolve a raiz do dente
br-semente = seed | Um feijão por dentro
 coat = casca ~ protege a semente
 food = reserva ~ alimenta a planta recém-nascida
 shoot = futuro caule ~ vai crescer em direção à luz
 root = futura raiz ~ sai primeiro e cresce para baixo
br-flor = flower | Uma flor por dentro
 sepal = sépala ~ protegia o botão
 petal = pétala ~ atrai os polinizadores
 fil = filete ~ sustenta a antera
 anther = antera ~ produz o pólen
 ovary = ovário ~ se transforma em fruto
 ovule = óvulos ~ se transformam em sementes
 style = estilete ~ liga o estigma ao ovário
 stigma = estigma ~ recebe o pólen
br-circuito = sg-circuit | Um circuito simples
 wire = fio ~ conduz a corrente
 bulb = lâmpada ~ acende quando a corrente passa
 sw = interruptor ~ abre ou fecha o circuito
 bat = pilha ~ fornece a energia
br-simbolos = symbols | Símbolos dos circuitos
 cell = pilha ~ tem um traço longo e um curto
 batt = bateria ~ são várias pilhas em sequência
 lamp = lâmpada ~ é um círculo com um X
 so = interruptor aberto ~ interrompe o circuito
 motor = motor ~ transforma energia elétrica em movimento
 buz = campainha ~ faz barulho
br-simbolos2 = symbols2 | Símbolos e aparelhos de medida
 res = resistor ~ limita a corrente
 am = amperímetro ~ é ligado em série
 vm = voltímetro ~ é ligado em paralelo
 vr = reostato ~ é um resistor que se regula à mão
 ldr = resistor sensível à luz ~ muda de valor quando é iluminado
 di = diodo ~ deixa a corrente passar em um só sentido
br-estacao = de-wetter | A estação meteorológica da escola
 fahne = biruta de seta ~ indica de onde vem o vento
 wsack = biruta de pano ~ estica quando o vento é forte
 therm = termômetro ~ mede a temperatura na sombra
 regen = pluviômetro ~ recolhe a chuva
br-esqueleto = skeleton | O esqueleto
 skull = crânio ~ protege o cérebro
 spine = coluna vertebral ~ mantém o corpo ereto
 ribs = costelas ~ protegem o coração e os pulmões
 arm = úmero ~ é o osso do braço
 pel = pelve ~ liga a coluna às pernas
 fem = fêmur ~ é o osso mais longo
 shin = tíbia ~ fica na parte da frente da perna
br-digestorio = digest | O sistema digestório
 mouth = boca ~ tritura os alimentos e os mistura com a saliva
 oes = esôfago ~ empurra o bolo alimentar até o estômago
 liver = fígado ~ produz a bile; o alimento não passa por ele
 stom = estômago ~ mistura o alimento com sucos ácidos
 large = intestino grosso ~ recupera água
 small = intestino delgado ~ deixa os nutrientes passarem para o sangue
 rect = reto ~ guarda as fezes até a eliminação
br-coracao = heart | O coração por dentro
 vc = veia cava ~ traz o sangue do corpo
 ao = aorta ~ leva sangue rico em oxigênio para o corpo
 pa = artéria pulmonar ~ leva o sangue aos pulmões
 ra = átrio direito ~ recebe o sangue do corpo
 la = átrio esquerdo ~ recebe o sangue dos pulmões
 rv = ventrículo direito ~ empurra o sangue para os pulmões
 lv = ventrículo esquerdo ~ tem a parede mais grossa e manda o sangue para o corpo todo
br-pulmoes = lungs | O sistema respiratório
 nose = nariz ~ filtra, aquece e umedece o ar
 dia = diafragma ~ desce quando você inspira
 lung = pulmão ~ se enche de ar
 trach = traqueia ~ leva o ar da garganta aos brônquios
 bron = brônquios ~ se ramificam dentro dos pulmões
 alv = alvéolos ~ deixam o oxigênio passar para o sangue
br-urinario = sg-urin | O sistema urinário
 ven = veia renal ~ leva embora o sangue já filtrado
 art = artéria renal ~ traz sangue com ureia
 kid = rim ~ filtra o sangue e forma a urina
 ure = ureter ~ desce a urina até a bexiga
 bla = bexiga ~ armazena a urina
 uret = uretra ~ elimina a urina
br-nefron = ca-nephron | Um néfron do rim
 glo = glomérulo ~ é um novelo de capilares em que o sangue é filtrado
 bow = cápsula de Bowman ~ recolhe o filtrado
 pct = túbulo proximal ~ recupera glicose, sais e quase toda a água
 loh = alça de Henle ~ ajuda a concentrar a urina
 dct = túbulo distal ~ ajusta os sais
 col = ducto coletor ~ leva a urina à pelve renal
br-celula-animal = animalcell-lo | Uma célula animal
 cyto = citoplasma ~ preenche a célula
 mem = membrana ~ delimita a célula e controla o que passa
 nuc = núcleo ~ guarda o material genético
br-celula-vegetal = plantcell-lo | Uma célula vegetal
 wall = parede celular ~ dá forma rígida
 cyto = citoplasma ~ fica em volta do vacúolo
 mem = membrana ~ fica encostada na parede, por dentro
 vac = vacúolo ~ é uma grande bolsa cheia de água
 nuc = núcleo ~ guarda o material genético
 chl = cloroplastos ~ fazem a fotossíntese
br-celula = animalcell | Uma célula animal no microscópio eletrônico
 cyto = citosol ~ é o meio em que ficam as organelas
 mem = membrana plasmática ~ controla a passagem de substâncias
 nuc = núcleo ~ contém o DNA
 mit = mitocôndrias ~ fazem a respiração celular
 rib = ribossomos ~ produzem as proteínas
br-microscopio = ca-scope | O microscópio de luz
 arm = braço ~ serve para segurar o microscópio
 eye = ocular ~ é a lente perto do olho
 obj = objetivas ~ são as lentes perto da amostra
 foc = parafuso de foco ~ deixa a imagem nítida
 sta = platina ~ apoia a lâmina
 lig = lâmpada ~ ilumina a amostra por baixo
br-bacteria = bacteria | Uma bactéria
 flag = flagelo ~ faz a bactéria se mover
 wall = parede ~ dá a forma
 mem = membrana ~ controla a passagem de substâncias
 dna = DNA circular ~ fica no citoplasma, sem núcleo
 plas = plasmídeo ~ é um pequeno anel de DNA extra
 rib = ribossomos ~ produzem as proteínas
br-olho = eye | O olho por dentro
 vit = humor vítreo ~ preenche o olho e mantém sua forma
 ret = retina ~ tem as células sensíveis à luz
 nerve = nervo óptico ~ leva o sinal ao cérebro
 cor = córnea ~ é a camada transparente da frente
 iris = íris ~ regula a abertura da pupila
 pup = pupila ~ é a abertura por onde a luz entra
 lens = cristalino ~ foca a imagem
br-orelha = ear | A orelha por dentro
 outer = pavilhão ~ recolhe o som
 canal = meato acústico ~ leva o som para dentro
 drum = tímpano ~ é uma membrana que vibra
 bones = ossículos ~ transmitem a vibração
 coch = cóclea ~ transforma a vibração em sinal nervoso
 nerve = nervo auditivo ~ leva o sinal ao cérebro
br-neuronio = neuron | Um neurônio
 den = dendritos ~ recebem mensagens de outros neurônios
 ax = axônio ~ conduz o impulso nervoso
 my = bainha de mielina ~ isola o axônio e acelera o impulso
 body = corpo celular ~ contém o núcleo
 end = terminais ~ passam a mensagem para a célula seguinte
br-folha = leaf | Uma folha em corte
 cut = cutícula ~ é uma camada de cera que evita a perda de água
 up = epiderme superior ~ deixa a luz passar
 pal = parênquima paliçádico ~ é a camada com mais cloroplastos
 sp = parênquima lacunoso ~ deixa os gases circularem
 vein = nervura ~ traz seiva bruta e leva seiva elaborada
 gu = células-guarda ~ abrem e fecham o poro
 st = estômato ~ deixa o gás carbônico entrar
br-caule = in-dicot | Corte de um caule jovem
 epi = epiderme ~ protege o caule
 cor = córtex ~ preenche a região externa
 pith = medula ~ ocupa o centro
 phl = floema ~ conduz a seiva elaborada
 cam = câmbio ~ se divide e engrossa o caule
 xyl = xilema ~ conduz a seiva bruta
br-vulcao = volcano | Um vulcão por dentro
 ash = nuvem de cinzas ~ sobe com os gases
 cone = cone ~ é feito de camadas de cinza e lava frias
 lava = derrame de lava ~ desce pela encosta
 vent = chaminé ~ leva o magma à superfície
 cham = câmara magmática ~ é o reservatório profundo de magma
 crat = cratera ~ é a boca do vulcão
br-terra = earth | O interior da Terra
 crust = crosta ~ é a camada de rocha mais fina
 man = manto ~ é a camada mais espessa
 out = núcleo externo ~ é líquido e rico em ferro
 in = núcleo interno ~ é sólido e o mais quente
br-agua = water | O ciclo da água
 sea = mar ~ contém quase toda a água da Terra
 gw = aquífero ~ se enche por infiltração
 run = escoamento ~ devolve a água ao mar pela superfície
 eva = evaporação ~ leva para o ar um vapor que não se vê
 con = condensação ~ forma as gotinhas da nuvem
 pre = precipitação ~ cai como chuva ou granizo
br-carbono = carbon | O ciclo do carbono
 tree = fotossíntese ~ retira gás carbônico do ar
 cow = respiração ~ devolve gás carbônico
 fac = combustão ~ libera depressa o carbono guardado
 sea = oceano ~ absorve e libera gás carbônico
 dec = decompositores ~ transformam a matéria orgânica morta
 coal = combustíveis fósseis ~ guardam carbono há milhões de anos
br-atomo = atom | O modelo do átomo
 shell = eletrosfera ~ é quase toda vazia
 nuc = núcleo ~ concentra quase toda a massa
 pro = prótons ~ têm carga positiva
 neu = nêutrons ~ não têm carga
 ele = elétrons ~ têm carga negativa
br-onda = wave | Uma onda
 cr = crista ~ é o ponto mais alto
 tr = vale ~ é o ponto mais baixo
 am = amplitude ~ é o maior afastamento do equilíbrio
 wl = comprimento de onda ~ separa duas cristas seguidas
br-solo = ca-soil | Um corte do solo
 lit = serrapilheira ~ são folhas e galhos caídos há pouco tempo
 top = terra escura com húmus ~ é a camada mais fértil
 worm = minhoca ~ areja e mistura o solo
 sub = camada clara ~ é mais compacta e tem pouco húmus
 par = rocha alterada ~ se quebra em blocos
 bed = rocha matriz ~ ainda não se alterou
br-bicicleta = ca-bike | As máquinas de uma bicicleta
 whe = roda ~ gira no chão
 bra = manete do freio ~ é uma alavanca apertada com a mão
 sea = selim ~ se ajusta à sua altura
 cha = corrente ~ transmite o movimento à roda de trás
 rea = catraca ~ é a engrenagem da roda traseira
 fro = coroa ~ é a engrenagem grande dos pedais
br-vela = de-kerze | Uma vela acesa
 wachs = parafina sólida ~ ainda não derreteu
 fluess = parafina líquida ~ sobe pelo pavio
 huell = borda da chama ~ recebe mais oxigênio e é a parte mais quente
 leucht = zona amarela ~ brilha por causa das partículas de carbono incandescentes
 dunk = zona escura ~ contém parafina em forma de gás
 docht = pavio ~ absorve a parafina líquida
br-utero = sg-plac | O feto dentro do útero
 ute = útero ~ é um músculo que vai aumentando
 sac = bolsa amniótica ~ envolve o feto
 flu = líquido amniótico ~ amortece os impactos
 pla = placenta ~ permite as trocas entre a mãe e o feto
 cord = cordão umbilical ~ liga o feto à placenta
 bab = feto ~ cresce durante cerca de nove meses
br-feminino = sg-female | O sistema genital feminino, de frente
 duct = tuba uterina ~ é onde ocorre a fecundação
 ov = ovário ~ costuma liberar um ovócito em cada ciclo
 ut = útero ~ acolhe o embrião
 cer = colo do útero ~ é a parte estreita de baixo
 vag = vagina ~ liga o útero ao exterior
br-vasos = sg-vessel | O sangue junto das células
 art = artéria ~ traz o sangue do coração
 cap = capilares ~ têm uma parede finíssima para as trocas
 vein = veia ~ devolve o sangue ao coração
 cell = células do órgão ~ gastam oxigênio
 dif = trocas ~ oxigênio vai para a célula, gás carbônico vai para o sangue
br-sombra = sg-torch | Fazer uma sombra
 ray = luz ~ viaja em linha reta
 scr = tela ~ recebe a sombra
 torch = lanterna ~ é a fonte de luz
 obj = objeto opaco ~ não deixa a luz passar
 sh = sombra ~ é a parte da tela sem luz
br-eclipses = in-eclipse | Dois tipos de eclipse
 sun = Sol ~ é a fonte de luz
 m1 = Lua na fase nova ~ passa entre o Sol e a Terra
 um = sombra da Lua ~ só atinge uma parte pequena da Terra
 e = Terra ~ faz uma sombra longa no espaço
 m2 = Lua na fase cheia ~ atravessa a sombra da Terra
br-lente = sg-lens | A imagem de uma lente convergente
 ax = eixo principal ~ passa pelo centro da lente
 obj = objeto ~ está além do foco objeto
 lens = lente convergente ~ aproxima os raios do eixo
 ray = raio paralelo ~ chega paralelo ao eixo e sai passando pelo foco
 f = foco imagem ~ é onde se cruzam os raios paralelos
 img = imagem ~ é real e invertida
br-eolica = ie-turbine | Um aerogerador por dentro
 blade = pás ~ captam a energia cinética do vento
 hub = cubo ~ une as pás
 gear = multiplicador ~ transforma um giro lento em um giro rápido
 shaft = eixo ~ transmite o giro
 gen = gerador ~ transforma energia mecânica em elétrica
 tow = torre ~ sustenta o rotor no alto
 cab = cabo ~ leva a energia elétrica à rede
br-hidreletrica = nz-hydro | Uma usina hidrelétrica
 lake = reservatório ~ armazena energia potencial
 dam = barragem ~ segura a água
 pen = duto ~ leva a água até a turbina
 tur = turbina ~ gira empurrada pela água
 gen = gerador ~ transforma energia mecânica em elétrica
 riv = rio ~ recebe a água depois da usina
br-destilacao = sg-distil | Destilação de água salgada
 flask = balão ~ contém a mistura que ferve
 ther = termômetro ~ mede a temperatura do vapor
 cond = condensador ~ transforma o vapor em líquido
 rec = recipiente ~ recolhe o destilado
 heat = bico de Bunsen ~ aquece a mistura
br-cromatografia = sg-chroma | Cromatografia de três tintas
 paper = papel ~ deixa o líquido subir
 solv = solvente ~ arrasta os corantes
 start = linha de partida ~ é traçada a lápis
 front = frente do solvente ~ mostra até onde o líquido subiu
 one = substância pura ~ dá uma única mancha
 mix = mistura ~ dá várias manchas
br-petroleo = sg-frac | A torre de destilação do petróleo
 gas = gases ~ saem no alto, como o gás de cozinha
 pet = gasolina ~ ferve em temperatura bem baixa
 ker = querosene ~ move os aviões
 die = óleo diesel ~ condensa na parte do meio
 lub = óleos lubrificantes ~ são feitos de moléculas longas
 bit = asfalto ~ fica embaixo e serve para as estradas
 cru = petróleo quente ~ entra pela parte baixa da torre
br-motor = sg-motor | Um motor de corrente contínua
 n = polo norte ~ é do ímã fixo, em vermelho
 s = polo sul ~ é do ímã fixo, em azul
 coil = espira ~ gira no campo magnético
 com = comutador ~ inverte a corrente a cada meia volta
 br = escovas ~ levam a corrente ao comutador
 bat = pilha ~ fornece a tensão
br-trafo = sg-trans | O transformador de um carregador
 core = núcleo de ferro ~ conduz o campo magnético
 pri = bobina primária ~ é ligada à rede
 sec = bobina secundária ~ aqui tem menos espiras
 in = entrada ~ vem da tomada
 load = aparelho ~ precisa de uma tensão pequena
br-eletroima = in-emag | Um eletroímã
 nail = prego de ferro ~ é o núcleo e reforça o campo
 coil = bobina ~ é um fio isolado enrolado
 clip = clipes ~ são atraídos enquanto a corrente passa
 bat = pilha ~ fornece a energia
 sw = interruptor ~ liga e desliga o ímã
br-dinamometro = sg-spring | Um dinamômetro
 spr = mola ~ estica com a força
 ptr = ponteiro ~ indica a medida
 sca = escala ~ está em newtons
 hook = gancho ~ serve para pendurar o objeto
 load = objeto pendurado ~ puxa com o seu peso
br-daniell = ca-galv | Uma pilha de Daniell
 zns = sulfato de zinco ~ ganha íons Zn²⁺
 cus = sulfato de cobre ~ perde íons Cu²⁺
 an = eletrodo de zinco ~ é o ânodo: o zinco se oxida
 cat = eletrodo de cobre ~ é o cátodo: os íons Cu²⁺ se reduzem
 sb = ponte salina ~ fecha o circuito com íons
 wir = fio ~ é por onde vão os elétrons
br-eletrolise = sg-cellz | Cobrear uma colher por eletrólise
 sol = sulfato de cobre ~ é o eletrólito
 an = ânodo de cobre ~ vai se gastando
 cat = colher, cátodo ~ se cobre de cobre
 bat = gerador ~ obriga a reação a acontecer
 ion = íons Cu²⁺ ~ vão para o polo negativo
br-rutherford = nz-foil | O experimento de Rutherford
 src = fonte radioativa ~ emite partículas alfa
 foil = lâmina de ouro ~ é finíssima
 st = trajetórias retas ~ mostram que o átomo é quase vazio
 small = trajetórias pouco desviadas ~ passam perto de um núcleo
 back = partículas que voltam ~ chegam quase de frente a um núcleo
 scr = tela fluorescente ~ brilha onde uma partícula bate
br-estufa = ca-green | O efeito estufa
 gas = gases de efeito estufa ~ são principalmente vapor de água e gás carbônico
 land = superfície da Terra ~ se aquece com o Sol
 ice = gelo e neve ~ refletem muita luz
 sun = luz do Sol ~ atravessa em grande parte o ar
 ir = radiação infravermelha ~ é emitida pelo solo quente
 back = radiação devolvida ~ aquece de novo o solo
 out = radiação para o espaço ~ leva energia embora
br-mitose = ca-mitosis | Quatro fases da mitose
 pro = prófase ~ os cromossomos se condensam
 met = metáfase ~ os cromossomos se alinham no equador
 ana = anáfase ~ as cromátides se separam para os polos
 tel = telófase ~ formam-se de novo dois núcleos
br-mito-cloro = ca-energy | Mitocôndria e cloroplasto
 mout = membrana externa ~ envolve a mitocôndria
 min = membrana interna ~ forma cristas e abriga a cadeia respiratória
 mat = matriz ~ é onde ocorre o ciclo de Krebs
 cout = envoltório ~ envolve o cloroplasto
 str = estroma ~ é onde ocorre o ciclo de Calvin
 gra = tilacoides ~ captam a luz com a clorofila
br-anticorpo = in-antib | Um anticorpo
 hvy = cadeia pesada ~ é a cadeia longa; há duas iguais
 lgt = cadeia leve ~ é a cadeia curta
 bind = sítio de ligação ~ só se encaixa em um antígeno
 ss = ponte dissulfeto ~ mantém as cadeias unidas
 ag = antígeno ~ está no agente infeccioso
br-fenda = in-ydse | A dupla fenda de Young
 src = fonte ~ ilumina as duas fendas de forma coerente
 two = duas fendas ~ funcionam como duas fontes
 wav = ondas sobrepostas ~ se reforçam ou se anulam
 scr = tela ~ mostra as franjas
 br = franja clara ~ a diferença de caminhos é n · λ
 dk = franja escura ~ a diferença de caminhos é (n + ½) · λ
br-subduccao = nz-slab | Uma zona de subducção
 sea = oceano ~ cobre a fossa
 pac = placa que mergulha ~ é fria e densa
 aus = placa de cima ~ fica por cima
 melt = fusão parcial ~ é provocada pela água liberada
 mag = magma ~ sobe porque é menos denso
 vol = vulcão ~ costuma ser explosivo nessas zonas
 lock = zona travada ~ acumula a energia dos grandes terremotos
br-terremoto = ph-lindol | Um terremoto por dentro
 fault = falha ~ é a fratura em que os blocos se movem
 foc = hipocentro ~ é o ponto em que a ruptura começa
 epi = epicentro ~ fica na superfície, logo acima
 wave = ondas sísmicas ~ levam a energia para todos os lados
 house = edifício ~ sofre o tremor
br-hidraulica = ca-lift | Um elevador hidráulico
 fl = líquido ~ transmite a pressão a todos os pontos
 sp = êmbolo pequeno ~ é empurrado com pouca força
 fo = força pequena ~ é feita pela pessoa
 bp = êmbolo grande ~ recebe uma força maior
 car = carro ~ sobe devagar
br-eta = ca-treat | Da represa à torneira
 int = captação ~ retira água da represa
 coa = coagulação ~ junta a sujeira fina em flocos
 set = decantação ~ deixa os flocos caírem no fundo
 fil = filtração ~ faz a água passar pela areia
 dis = desinfecção ~ mata os microrganismos
 tap = torneira ~ fornece água potável
br-biogas = in-biogas | Um biodigestor
 mix = caixa de mistura ~ recebe esterco e água
 tank = digestor ~ é onde as bactérias trabalham sem ar
 dome = campânula ~ sobe quando se enche de gás
 gas = saída do biogás ~ leva principalmente metano
 out = saída do biofertilizante ~ serve de adubo
br-composteira = in-compost | Uma composteira por dentro
 cov = cobertura de folhas ~ guarda a umidade
 kit = restos de cozinha ~ são úmidos e ricos em nutrientes
 dry = restos secos ~ deixam o ar passar
 wor = minhocas ~ trituram a matéria
 com = composto ~ é o adubo escuro já pronto
br-camara-escura = in-pinhole | Uma câmara escura
 can = objeto ~ emite ou reflete luz
 ray = raios ~ viajam em linha reta
 box = caixa ~ não deixa entrar outra luz
 hole = furo ~ deixa passar um raio de cada ponto
 img = imagem ~ sai invertida
br-termica = za-power | Da usina termelétrica à tomada
 coal = combustível ~ guarda energia química
 boil = caldeira ~ transforma a água em vapor
 turb = turbina ~ gira com o vapor
 gen = gerador ~ transforma energia mecânica em elétrica
 pyl = linha de transmissão ~ transporta a energia
 tow = torre de resfriamento ~ esfria a água
br-ciclone = in-cyclone | Um ciclone tropical visto de cima
 band = faixas de chuva ~ giram em volta do centro
 wall = parede do olho ~ tem os ventos mais fortes
 eye = olho ~ é a região central calma
 coast = costa ~ recebe vento, chuva e ondas
br-brisa = in-breeze | A brisa na praia, de dia
 land = areia ~ se aquece depressa
 sea = mar ~ se aquece devagar
 up = ar quente ~ sobe porque é menos denso
 bre = brisa ~ sopra do mar para a terra
 top = ar que volta ~ esfria e desce sobre o mar
br-sentidos = fr-sens | Os órgãos dos sentidos
 peau = pele ~ sente o calor, o frio, o liso e o áspero
 yeux = olhos ~ servem para ver
 nez = nariz ~ serve para cheirar
 langue = língua ~ reconhece o doce, o salgado, o azedo e o amargo
 oreilles = orelhas ~ servem para ouvir
 chev = cabelo ~ não sente nada; pode ser cortado sem dor
br-balanca = fr-roberval | A balança de dois pratos
 plat1 = prato do objeto ~ sustenta o que queremos medir
 obj = maçã ~ é o objeto cuja massa procuramos
 plat2 = prato dos pesinhos ~ sustenta os pesinhos
 mas = pesinhos ~ têm massa conhecida
 fle = braço ~ se inclina para o lado mais pesado
 aig = ponteiro ~ fica no centro se as massas são iguais
 soc = base ~ se apoia bem reta na mesa
"""
PIC = {}
for ln in T.strip("\n").split("\n"):
    if not ln.startswith(" "):
        a, t = ln.split(" | "); new, old = a.split(" = "); o = BASE[old]; w = {}; bg = o[1]
        for x, y in BG.items(): bg = bg.replace(">" + x + "<", ">" + y + "<")
        PIC[new] = [t, bg.replace("x='34'", "x='50'").replace("x='326'", "x='306'") if old == "heart" else bg, None, o[2], w]
    else:
        k, v = ln.strip().split(" = ", 1); n, d = v.split(" ~ "); w[k] = (n, d)
for n, p in PIC.items():
    miss = [a[0] for a in p[3] if a[1] and a[0] not in p[4]] + [k for k in p[4] if k not in [a[0] for a in p[3]]]
    if miss: raise SystemExit("%s: %s" % (n, miss))
    PIC[n] = (p[0], p[1], [((a[0],) + p[4][a[0]] + tuple(a[3:])) if a[0] in p[4] else a for a in p[3]])
SKY, SEA, BR, STEEL = "#eaf4fb", "#7fb8e6", "#8b6a45", "#a8b4bd"
def tree(x, y, h, w, c="#4f8f4e"): return R(x - 4, y - h, 8, h, BR, 2) + E(x, y - h - w * .3, w, w * .62, c, 2)
PIC["br-amazonia"] = ("Os andares da Floresta Amazônica", R(0, 0, 360, 214, "#dff0fb", 0) + R(0, 214, 360, 26, "#7a5a3a", 0), [
 ("emerg", "árvores emergentes", "passam dos 40 metros, como a sumaúma", tree(66, 214, 156, 42, "#3f7a4a"), 66, 14),
 ("dossel", "dossel", "é um teto de copas que recebe quase toda a luz", tree(150, 214, 96, 36) + tree(214, 214, 100, 38, "#5f9a55") + tree(284, 214, 94, 36) + HIT(216, 104, 100, 26), 286, 68),
 ("sub", "sub-bosque", "tem plantas de folhas largas que vivem na sombra", "".join(P("M%d,214V176M%d,190q-14,-4 -18,-18q16,2 18,18M%d,182q14,-4 18,-18q-16,2 -18,18" % (x, x, x), "#7fb56a", 2.2) for x in (112, 182, 250, 322)) + HIT(216, 188, 126, 20), 318, 146),
 ("chao", "chão da floresta", "é coberto por folhas que se decompõem depressa", R(0, 214, 360, 26, "#7a5a3a", 0) + "".join(E(x, 220, 9, 3.4, "#c98d4a", 1.2) for x in range(20, 350, 34)) + HIT(180, 226, 170, 12), 180, 236),
 ("cipo", "cipós e bromélias", "se apoiam nas árvores para chegar mais perto da luz", P("M232,122Q246,160 236,206M196,122Q184,150 192,176", "none", 3, "#2f6b3a") + P("M144,150q-10,-8 -14,-18q12,2 16,12q2,-12 10,-16q2,12 -6,22Z", "#d9534a", 1.8) + HIT(236, 166, 10, 26), 96, 122)])
PIC["br-rios-voadores"] = ("Os rios voadores", R(0, 0, 360, 176, SKY, 0) + P("M0,176H300L322,80L360,60V240H0Z", "#cfe0b0", 0), [
 ("mar", "Oceano Atlântico", "fornece a umidade que entra no continente", P("M0,176H64Q74,200 60,240H0Z", SEA), 34, 216),
 ("vento", "ventos", "empurram o vapor para o interior", P("M20,60H92M80,52L94,60L80,68M150,46H214M202,38L216,46L202,54", "none", 4, "#5f8fb4") + HIT(56, 60, 40, 14) + HIT(182, 46, 34, 14), 54, 40),
 ("mata", "floresta", "transpira e devolve água ao ar", "".join(tree(x, 178, 24, 17, "#3f7a4a") for x in (92, 120, 148, 176)) + HIT(134, 158, 56, 24), 134, 200),
 ("vapor", "vapor de água", "é invisível e forma um imenso fluxo no ar", P("M100,128q8,-10 0,-20t0,-20M136,128q8,-10 0,-20t0,-20M172,128q8,-10 0,-20t0,-20", "none", 3, "#3f86c0") + HIT(136, 106, 46, 22), 208, 104),
 ("andes", "cordilheira dos Andes", "barra a passagem e desvia o fluxo para o sul", P("M286,178L312,84L326,104L342,62L360,84V178Z", "#a99a8e"), 306, 50),
 ("chuva", "chuva no Centro-Oeste e no Sudeste", "abastece rios, plantações e represas", E(238, 128, 30, 13, "#cfd8df") + P("M222,146l-5,14M238,146l-5,14M254,146l-5,14", "none", 3, "#3f86c0") + HIT(238, 142, 32, 24), 228, 222)])
PIC["br-mangue"] = ("O manguezal", R(0, 0, 360, 150, SKY, 0) + R(0, 150, 360, 90, "#8a7256", 0), [
 ("arv", "árvores do mangue", "aguentam água salgada", E(110, 58, 74, 34, "#4f8f4e") + E(170, 66, 40, 22, "#5f9a55"), 110, 14),
 ("raiz", "raízes-escora", "firmam a árvore na lama mole", P("M104,84V120Q84,130 70,176M110,120V180M116,120Q136,130 150,176M108,108Q60,120 48,176M114,108Q160,120 174,176", "none", 5, "#8b5a35") + HIT(110, 136, 56, 30), 208, 112),
 ("resp", "raízes que saem da lama", "captam o ar, porque a lama tem pouco oxigênio", "".join(P("M%d,190V166" % x, "none", 5, "#6b4a2f") for x in (214, 228, 242, 256)) + HIT(236, 176, 30, 16), 262, 152),
 ("agua", "água salobra", "mistura a água do rio com a do mar", P("M0,192Q90,184 180,194T360,188V240H0Z", "#6fa9b8"), 60, 222),
 ("caran", "caranguejo-uçá", "cava tocas e come as folhas caídas", E(300, 186, 17, 11, "#c96a4a") + P("M286,180L274,170M314,180L326,170M288,194L278,202M312,194L322,202", "none", 3, "#8a3f2a") + E(270, 166, 6, 5, "#c96a4a", 2) + E(330, 166, 6, 5, "#c96a4a", 2), 316, 214),
 ("peixe", "peixes jovens", "crescem protegidos entre as raízes", P("M150,214q12,-9 26,0l9,-7v14l-9,-7q-14,9 -26,0ZM198,222q12,-9 26,0l9,-7v14l-9,-7q-14,9 -26,0Z", "#f0c14d", 1.8) + HIT(190, 218, 48, 14), 256, 218)])
PIC["br-pre-sal"] = ("O petróleo do pré-sal", R(0, 0, 360, 46, SKY, 0) + R(0, 180, 360, 60, "#6b5a50", 0), [
 ("plat", "plataforma", "fica a centenas de quilômetros da costa", P("M150,34H210L202,46H158Z", STEEL) + P("M170,34V12H178L190,34", "#d98a1f", 2.2) + HIT(180, 28, 32, 18), 250, 22),
 ("agua", "água do mar", "pode ter mais de 2 mil metros de profundidade", R(0, 46, 360, 52, SEA, 0), 52, 74),
 ("sed", "rochas do pós-sal", "se depositaram por último", P("M0,96Q120,88 220,100T360,96V138Q180,150 0,138Z", "#d9b98a"), 62, 122),
 ("sal", "camada de sal", "se formou quando um mar raso evaporou", P("M0,138Q180,150 360,138V176Q180,190 0,176Z", "#f4f1ea"), 62, 162),
 ("res", "reservatório", "é rocha porosa com petróleo nos poros", P("M0,176Q180,190 360,176V214Q180,222 0,214Z", "#a07d58") + "".join(E(x, y, 4, 3, "#2b2b2b", 0) for x, y in ((100, 196), (128, 204), (152, 194), (206, 196), (236, 204), (266, 196), (300, 202))), 48, 200),
 ("poco", "poço", "atravessa todas as camadas", P("M180,46V192", "none", 6, "#c0392b"), 214, 120)])
def star(x, y, r): return E(x, y, r, r, "#fff6c9", 0)
PIC["br-cruzeiro"] = ("Achar o sul com o Cruzeiro do Sul", R(0, 0, 360, 208, "#16233f", 0) + R(0, 208, 360, 32, "#2f4a35", 0) + "".join(star(x, y, 1.3) for x, y in ((30, 40), (70, 150), (110, 20), (320, 30), (290, 150), (40, 100), (250, 20), (330, 120), (140, 170))), [
 ("alto", "Gacrux", "fica no alto do braço maior", star(110, 24, 4.4) + HIT(110, 24, 9, 9), 70, 24),
 ("pe", "Acrux", "é a estrela mais brilhante da cruz, no pé do braço maior", star(122, 52, 6) + HIT(122, 52, 9, 9), 84, 66),
 ("menor", "braço menor", "cruza o braço maior", star(98, 44, 4) + star(130, 33, 4) + P("M98,44L130,33", "none", 1.6, "#8fb0d6") + HIT(133, 33, 8, 8) + HIT(96, 44, 8, 8), 180, 32),
 ("linha", "prolongamento", "tem 4 vezes e meia o tamanho do braço maior", P("M110,24L122,52", "none", 1.6, "#8fb0d6") + "<path d='M125,59L173,171' fill='none' stroke='#f0b429' stroke-width='3' stroke-dasharray='6 5'/>" + HIT(149, 115, 14, 40), 220, 112),
 ("polo", "polo sul celeste", "é o ponto em torno do qual o céu parece girar", P("M168,178H184M176,170V186", "none", 3, "#ffffff") + HIT(176, 178, 14, 11), 242, 176),
 ("sul", "ponto cardeal sul", "está no horizonte, bem embaixo desse ponto", P("M176,194V216M169,208L176,218L183,208", "none", 3.4, "#f0894a") + HIT(176, 207, 14, 13), 246, 222)])
PIC["br-cana"] = ("Da cana ao etanol", R(0, 0, 360, 180, SKY, 0) + R(0, 180, 360, 60, "#cfe0b0", 0), [
 ("cana", "canavial", "retira gás carbônico do ar ao crescer", "".join(P("M%d,180V96M%d,120q14,-4 20,-20M%d,136q-14,-4 -18,-20" % (x, x, x), "none", 4, "#4f8f4e") for x in (22, 42, 62)) + HIT(42, 138, 34, 44), 42, 76),
 ("moenda", "moenda", "espreme a cana e separa o caldo do bagaço", E(118, 148, 18, 18, STEEL) + E(148, 148, 18, 18, STEEL) + P("M108,166H158V180H108Z", "#8d9aa3"), 132, 116),
 ("dorna", "dorna de fermentação", "é onde as leveduras transformam açúcar em etanol", R(178, 124, 44, 56, "#f0c14d", 2.4, 8) + "".join(E(x, y, 3.4, 3.4, "#fff", 1) for x, y in ((190, 150), (204, 142), (212, 158), (196, 166))), 200, 106),
 ("coluna", "coluna de destilação", "separa o etanol da água", R(246, 60, 26, 120, "#a8b4bd", 2.4, 8) + P("M246,90H272M246,120H272M246,150H272", "none", 2), 259, 44),
 ("posto", "bomba do posto", "entrega o combustível ao carro", R(302, 126, 34, 54, "#5aa0d6", 2.4, 5) + R(308, 132, 22, 14, "#fff", 1.8) + P("M336,140q14,4 10,26", "none", 3), 318, 112),
 ("bagaco", "bagaço", "é queimado na usina para gerar vapor e eletricidade", P("M100,222Q132,188 166,222Z", "#c9a46a"), 196, 214)])
PIC["br-caatinga"] = ("A Caatinga na seca", R(0, 0, 360, 184, "#f6ead0", 0) + R(0, 184, 360, 56, "#d9a86a", 0), [
 ("sol", "Sol forte", "faz a água evaporar depressa", E(318, 40, 20, 20, "#f7cf4d"), 270, 30),
 ("mand", "mandacaru", "guarda água no caule e tem espinhos no lugar de folhas", P("M60,184V84q0,-10 10,-10t10,10V184ZM80,140H98V104q0,-8 8,-8t8,8V154H80ZM60,150H44V120q0,-8 -8,-8t-8,8V164H60Z", "#4f8f4e"), 72, 58),
 ("galho", "arbusto sem folhas", "perde as folhas para não perder água", P("M190,184V136M190,160L164,122M190,150L214,112M176,140L162,138M204,130L220,132M190,136L184,104", "none", 4, "#8b7355"), 188, 92),
 ("umbu", "raízes do umbuzeiro", "guardam água em batatas debaixo da terra", P("M284,184V150M284,184Q270,200 262,214M284,184Q300,200 306,212", "none", 6, BR) + E(284, 128, 38, 22, "#7fb56a") + E(258, 216, 13, 9, "#e6cfa0") + E(308, 216, 13, 9, "#e6cfa0"), 284, 98),
 ("lag", "calango", "se abriga do calor nas horas mais quentes", P("M118,206q14,-10 34,-4q10,2 24,-4q-10,12 -24,12q-20,4 -34,-4Z", "#8a9a5a") + P("M130,210l-6,8M146,212l4,8", "none", 2.4), 144, 232)])
def _at(pic, **pos):
    t = PIC[pic]
    PIC[pic] = t[:2] + ([q[:4] + pos[q[0]] + tuple(q[6:]) if q[0] in pos else q for q in t[2]],) + tuple(t[3:])
_at("br-eclipses", e=(176, 224), m2=(304, 216))
_at("br-eta", fil=(208, 62), dis=(296, 62))
_at("br-onda", cr=(38, 28), wl=(136, 14))
WEB = {
 "br-cerrado": (["Capim@grass; Lobeira@tree", "Gafanhoto; Rato@mouse; Veado-campeiro@deer", "Seriema@bird; Lobo-guará@fox; Onça-parda@cat"], "Capim>Gafanhoto Capim>Rato Capim>Veado-campeiro Lobeira>Lobo-guará Gafanhoto>Seriema Rato>Seriema Rato>Lobo-guará Veado-campeiro>Onça-parda"),
 "br-pantanal": (["Algas@plankton; Aguapé@plant", "Caramujo@snail; Capivara; Lambari@fish", "Piranha@fish; Tuiuiú@bird", "Jacaré; Onça-pintada@cat"], "Algas>Lambari Algas>Caramujo Aguapé>Capivara Aguapé>Caramujo Lambari>Piranha Lambari>Tuiuiú Caramujo>Tuiuiú Piranha>Jacaré Capivara>Onça-pintada Jacaré>Onça-pintada"),
 "br-costa": (["Fitoplâncton@plankton; Algas@kelp", "Zooplâncton@shrimp; Tartaruga-verde", "Sardinha@fish; Caranguejo@crab", "Boto@whale; Atobá@bird"], "Fitoplâncton>Zooplâncton Algas>Tartaruga-verde Algas>Caranguejo Zooplâncton>Sardinha Sardinha>Boto Sardinha>Atobá"),
}
import pics_sci
C = """heating | tempo → | temperatura | Aquecemos gelo sem parar. Coloque a bolinha onde o gelo <b>derrete</b>. ~ Enquanto derrete, a temperatura fica em 0 °C: é o primeiro patamar. | Aquecemos gelo sem parar. Coloque a bolinha onde a água <b>ferve</b>. ~ Enquanto ferve, a temperatura fica em 100 °C (ao nível do mar): é o segundo patamar. | Aquecemos gelo sem parar. Coloque a bolinha onde só há <b>água líquida</b>. ~ Entre os dois patamares tudo é líquido e a temperatura sobe.
cooling | tempo → | temperatura | Parafina líquida esfria. Coloque a bolinha onde ela <b>se solidifica</b>. ~ Enquanto se solidifica, a temperatura não muda: é um patamar. | Parafina líquida esfria. Coloque a bolinha onde <b>tudo é sólido</b>. ~ Depois do patamar, a parafina já é sólida e continua esfriando.
logistic | tempo → | número de indivíduos | Coloque a bolinha onde a população <b>cresce mais depressa</b>. ~ Perto da metade a curva é mais inclinada: há muitos que se reproduzem e ainda sobra alimento. | Coloque a bolinha onde a população chega ao <b>limite do ambiente</b>. ~ A curva fica plana: há quase tantas mortes quanto nascimentos.
exo | caminho da reação → | energia | Coloque a bolinha nos <b>reagentes</b>. ~ Os reagentes ficam à esquerda, no começo. | Coloque a bolinha no ponto mais alto, onde se vence a <b>energia de ativação</b>. ~ A subida dos reagentes até o topo é a energia de ativação. | Coloque a bolinha nos <b>produtos</b>. ~ Os produtos ficam abaixo dos reagentes: a reação libera energia, é exotérmica.
endo | caminho da reação → | energia | Coloque a bolinha nos <b>produtos</b>. ~ Os produtos ficam acima dos reagentes: a reação é endotérmica. | Coloque a bolinha no <b>topo</b> da barreira de energia. ~ A subida até o topo é a energia de ativação.
enzyme | temperatura (°C) | atividade da enzima | Coloque a bolinha na <b>temperatura ótima</b> desta enzima humana. ~ A enzima funciona melhor perto da temperatura do corpo. | Coloque a bolinha onde a enzima está <b>desnaturada</b>. ~ Com muito calor o sítio ativo perde a forma e o substrato não se encaixa mais. | Coloque a bolinha onde a enzima está lenta por causa do <b>frio</b>. ~ No frio, enzimas e substratos se chocam menos. A enzima não está estragada.
lightrate | intensidade da luz → | fotossíntese | Coloque a bolinha onde a <b>luz</b> é o fator limitante. ~ Aqui, mais luz dá mais fotossíntese. | Coloque a bolinha onde <b>outro fator</b> limita a fotossíntese. ~ Mais luz já não muda nada. Falta gás carbônico ou temperatura.
predprey | tempo → | número de indivíduos | Em azul, as presas. Em vermelho, os predadores. Na curva azul, coloque a bolinha onde há <b>mais presas</b>. ~ Pouco depois, a curva vermelha também chega ao máximo. | Em azul, as presas. Em vermelho, os predadores. Na curva azul, coloque a bolinha onde há <b>menos presas</b>. ~ Pouco depois, falta comida para os predadores.
equil | tempo → | concentração | Em azul, um reagente. Em vermelho, um produto. Coloque a bolinha onde já há <b>equilíbrio</b>. ~ As duas curvas são horizontais: as reações direta e inversa têm a mesma velocidade. | Em azul, um reagente. Em vermelho, um produto. Coloque a bolinha onde a reação direta é <b>mais rápida</b>. ~ No começo há mais reagente: a curva é mais inclinada.
rate | tempo → | volume de gás | Coloque a bolinha onde a reação é <b>mais rápida</b>. ~ No começo a curva é mais inclinada: ainda há muito reagente. | Coloque a bolinha onde a reação <b>terminou</b>. ~ A curva é horizontal: o reagente limitante acabou.
terminal | tempo → | velocidade | Uma paraquedista salta. Coloque a bolinha onde ela cai pela primeira vez com <b>velocidade constante</b>. ~ A resistência do ar equilibra o peso. | Uma paraquedista salta. Coloque a bolinha onde o <b>paraquedas se abre</b>. ~ A velocidade cai de repente porque a resistência do ar aumenta muito.
action | tempo (ms) | potencial (mV) | Coloque a bolinha no <b>potencial de repouso</b>. ~ A membrana está a cerca de −70 mV. | Coloque a bolinha onde <b>entram</b> íons sódio (despolarização). ~ Os canais de sódio se abrem e o potencial sobe muito depressa. | Coloque a bolinha onde <b>saem</b> íons potássio (repolarização). ~ Os canais de potássio se abrem e o potencial desce.
glucose | tempo → | glicose no sangue | Uma pessoa come. Coloque a bolinha onde é preciso <b>mais insulina</b>. ~ Depois de comer, a glicose está no máximo. A insulina a faz baixar. | Uma pessoa come. Coloque a bolinha onde <b>volta o valor normal</b>. ~ A regulação devolve a glicose ao valor inicial.
keeling | ano | CO₂ no ar (ppm) | Coloque a bolinha onde o CO₂ chega pela primeira vez a cerca de <b>400 ppm</b>. ~ Em Mauna Loa mediram-se cerca de 400 ppm por volta de 2014 e 2015. | Coloque a bolinha onde havia cerca de <b>350 ppm</b>. ~ Foi no fim dos anos 1980. Em 1960 havia cerca de 317.
bind | número de núcleons → | energia de ligação por núcleon | Coloque a bolinha nos núcleos <b>mais estáveis</b>. ~ O máximo fica perto do ferro. | Coloque a bolinha nos núcleos que liberam energia por <b>fusão</b>. ~ Os núcleos muito leves sobem pela parte inclinada ao se unir. | Coloque a bolinha nos núcleos que liberam energia por <b>fissão</b>. ~ Os núcleos muito pesados dão outros médios, mais estáveis.
titr | volume de NaOH adicionado → | pH | Titula-se ácido clorídrico com hidróxido de sódio. Coloque a bolinha no <b>ponto de equivalência</b>. ~ No meio do salto de pH, o ácido e a base estão na proporção certa. Aqui o pH é 7. | Titula-se ácido clorídrico com hidróxido de sódio. Coloque a bolinha onde <b>sobra muito ácido</b>. ~ Antes do salto de pH ainda há ácido."""
CV = {}
for ln in C.split("\n"):
    n, x, y, *q = [z.strip() for z in ln.split(" | ")]; c = copy.deepcopy(pics_sci.CV[n]); c["x"], c["y"] = x, y
    if len(q) != len(c["c"]): raise SystemExit("cv " + n)
    for z, r in zip(q, c["c"]): r[0], r[3] = z.split(" ~ ")
    CV["br-" + n] = c
