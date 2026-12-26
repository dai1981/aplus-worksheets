# -*- coding: utf-8 -*-
"""France (sciences, cycles 2 to 4 and lycée): drawings that other countries use too, with French names, own drawings (the Roberval scales of the cycle 2 programme, the hourglass, the cliff of Étretat, the tidal power station on the Rance) and French curves.
new name = drawing | title / part = name ~ what it does"""
import copy, importlib
from pics_sci import P, E, R, T as TX, HIT, K
BASE = {}
for m in "pics_sci pics_sci_ca pics_sci_nz pics_sci_ie pics_sci_sg pics_sci_in pics_sci_za pics_sci_de".split(): BASE.update(importlib.import_module(m).PIC)
BG = {"CO₂ in the air": "CO₂ de l’air", "solar eclipse": "éclipse de Soleil", "lunar eclipse": "éclipse de Lune", "right side": "côté droit", "left side": "côté gauche", "rechte Seite": "côté droit", "linke Seite": "côté gauche"}
T = """fr-corps = body | Ton corps
 head = tête ~ porte les yeux, les oreilles, le nez et la bouche
 neck = cou ~ relie la tête au reste du corps
 arm = bras ~ va de l’épaule jusqu’au coude
 shoulder = épaule ~ peut tourner dans tous les sens
 chest = poitrine ~ se soulève quand tu inspires
 tummy = ventre ~ gargouille quand tu as faim
 elbow = coude ~ plie le bras au milieu
 hand = main ~ attrape et touche
 leg = jambe ~ te porte quand tu marches
 knee = genou ~ plie la jambe au milieu
 foot = pied ~ est posé sur le sol
fr-plante = plant | Une plante à fleurs
 root = racines ~ fixent la plante et absorbent l’eau
 stem = tige ~ porte les feuilles et la fleur
 leaf = feuille ~ capte la lumière
 flower = fleur ~ donnera les graines
fr-mare = de-teich | La mare et ses habitants
 ufer = berge ~ est le bord humide, avec un saule
 rohr = roseaux ~ cachent le nid de la poule d’eau
 seero = nénuphars ~ ont des feuilles posées sur l’eau
 tauch = plantes sous l’eau ~ abritent les œufs de grenouille
 frei = eau libre ~ est l’endroit où nagent les poissons
 schl = vase ~ est la boue du fond, avec des vers
fr-foret = de-wald | Les étages de la forêt
 bod = sol ~ abrite les vers de terre et les racines
 moos = mousses ~ forment un tapis très bas et humide
 kraut = herbes et fougères ~ poussent à hauteur de genou
 strauch = arbustes ~ sont le noisetier et le sureau
 baum = grands arbres ~ sont le chêne et le sapin, tout en haut
fr-oiseau = bird | Un oiseau
 tail = queue ~ aide à se diriger et à freiner
 leg = patte ~ a des griffes pour s’accrocher
 bod = plumes ~ couvrent le corps et tiennent chaud
 wing = aile ~ pousse sur l’air pour voler
 head = tête ~ porte les yeux
 beak = bec ~ montre ce que l’oiseau mange
fr-poisson = fish | Un poisson
 tail = queue ~ pousse le poisson vers l’avant
 dor = nageoire du dos ~ l’empêche de basculer
 bod = écailles ~ couvrent tout le corps
 gill = branchies ~ prennent le dioxygène dissous dans l’eau
 eye = œil ~ n’a pas de paupière
 mo = bouche ~ laisse entrer l’eau et la nourriture
fr-insecte = insect | Un insecte
 ant = antennes ~ servent à sentir et à toucher
 leg = six pattes ~ sont toujours trois paires
 abd = abdomen ~ contient le tube digestif
 tho = thorax ~ porte les pattes et les ailes
 head = tête ~ porte les yeux et les antennes
 wing = ailes ~ servent à voler
fr-dent = tooth | L’intérieur d’une dent
 en = émail ~ est la couche dure et blanche qui protège la dent
 den = ivoire ~ se trouve sous l’émail, il est moins dur
 pulp = pulpe ~ contient les nerfs : c’est là que ça fait mal
 gum = gencive ~ entoure la racine de la dent
fr-graine = seed | L’intérieur d’une graine de haricot
 coat = enveloppe ~ protège la graine
 food = réserves ~ nourrissent la jeune plante au début
 shoot = future tige ~ poussera vers la lumière
 root = future racine ~ sort la première et pousse vers le bas
fr-fleur = flower | Une fleur coupée en deux
 sepal = sépale ~ protégeait le bouton
 petal = pétale ~ attire les insectes
 fil = filet ~ porte l’anthère
 anther = anthère ~ produit le pollen
 ovary = ovaire ~ se transforme en fruit
 ovule = ovules ~ se transforment en graines
 style = style ~ relie le stigmate à l’ovaire
 stigma = stigmate ~ reçoit le pollen
fr-circuit = sg-circuit | Un circuit à une boucle
 wire = fil ~ conduit le courant
 bulb = ampoule ~ brille quand le courant passe
 sw = interrupteur ~ ouvre ou ferme la boucle
 bat = pile ~ fournit l’énergie
fr-symboles = symbols | Les symboles normalisés
 cell = pile ~ a un trait long et un trait court
 batt = piles associées ~ sont plusieurs piles à la suite
 lamp = lampe ~ est un cercle avec une croix
 so = interrupteur ouvert ~ coupe la boucle
 motor = moteur ~ convertit l’énergie électrique en mouvement
 buz = vibreur ~ fait du bruit
fr-symboles2 = symbols2 | Symboles et appareils de mesure
 res = résistance ~ limite l’intensité
 am = ampèremètre ~ se branche en série
 vm = voltmètre ~ se branche en dérivation
 vr = résistance variable ~ se règle à la main
 ldr = photorésistance ~ change de valeur avec la lumière
 di = diode ~ laisse passer le courant dans un seul sens
fr-meteo = de-wetter | La station météo de l’école
 fahne = girouette ~ indique d’où vient le vent
 wsack = manche à air ~ se tend quand le vent est fort
 therm = thermomètre ~ mesure la température à l’ombre
 regen = pluviomètre ~ recueille la pluie en millimètres
fr-squelette = skeleton | Le squelette
 skull = crâne ~ protège le cerveau
 spine = colonne vertébrale ~ tient le corps droit
 ribs = côtes ~ protègent le cœur et les poumons
 arm = os du bras ~ sont tirés par le biceps et le triceps
 pel = bassin ~ relie la colonne aux jambes
 fem = fémur ~ est l’os le plus long
 shin = tibia ~ est à l’avant de la jambe
fr-digestion = digest | Le trajet des aliments
 mouth = bouche ~ broie les aliments et les mélange à la salive
 oes = œsophage ~ pousse la bouchée vers l’estomac
 liver = foie ~ produit la bile, les aliments n’y passent pas
 stom = estomac ~ brasse les aliments avec un liquide acide
 large = gros intestin ~ récupère l’eau
 small = intestin grêle ~ laisse passer les nutriments dans le sang
 rect = rectum ~ garde les déchets avant les toilettes
fr-coeur = heart | Le cœur
 vc = veine cave ~ ramène au cœur le sang venu du corps
 ao = aorte ~ envoie le sang riche en dioxygène vers le corps
 pa = artère pulmonaire ~ envoie le sang vers les poumons
 ra = oreillette droite ~ reçoit le sang venu du corps
 la = oreillette gauche ~ reçoit le sang venu des poumons
 rv = ventricule droit ~ pousse le sang vers les poumons
 lv = ventricule gauche ~ a la paroi la plus épaisse et pousse le sang vers tout le corps
fr-poumons = lungs | L’appareil respiratoire
 nose = nez ~ filtre, réchauffe et humidifie l’air
 dia = diaphragme ~ s’abaisse quand on inspire
 lung = poumon ~ se remplit d’air
 trach = trachée ~ conduit l’air de la gorge aux bronches
 bron = bronches ~ se ramifient dans les poumons
 alv = alvéoles ~ laissent passer le dioxygène dans le sang
fr-cellule-animale = animalcell-lo | Une cellule animale
 cyto = cytoplasme ~ remplit la cellule
 mem = membrane ~ limite la cellule
 nuc = noyau ~ contient l’information génétique
fr-cellule-vegetale = plantcell-lo | Une cellule végétale
 wall = paroi ~ donne une forme rigide à la cellule
 cyto = cytoplasme ~ occupe l’espace autour de la vacuole
 mem = membrane ~ est plaquée contre la paroi
 vac = vacuole ~ est une grande poche remplie d’eau
 nuc = noyau ~ contient l’information génétique
 chl = chloroplastes ~ réalisent la photosynthèse
fr-cellule = animalcell | Une cellule animale au microscope électronique
 cyto = cytoplasme ~ est le milieu où baignent les organites
 mem = membrane plasmique ~ contrôle les échanges avec le milieu
 nuc = noyau ~ contient l’ADN
 mit = mitochondries ~ réalisent la respiration cellulaire
 rib = ribosomes ~ assemblent les protéines
fr-microscope = ca-scope | Le microscope
 arm = potence ~ sert à porter le microscope
 eye = oculaire ~ est la lentille près de l’œil
 obj = objectifs ~ sont les lentilles près de la préparation
 foc = vis de mise au point ~ rend l’image nette
 sta = platine ~ porte la lame
 lig = lampe ~ éclaire la préparation par-dessous
fr-bacterie = bacteria | Une bactérie
 flag = flagelle ~ la fait avancer
 wall = paroi ~ lui donne sa forme
 mem = membrane ~ contrôle les échanges
 dna = ADN circulaire ~ baigne dans le cytoplasme, sans noyau
 plas = plasmide ~ est un petit anneau d’ADN en plus
 rib = ribosomes ~ assemblent les protéines
fr-oeil = eye | L’œil en coupe
 vit = humeur vitrée ~ remplit l’œil et lui garde sa forme
 ret = rétine ~ porte les cellules sensibles à la lumière
 nerve = nerf optique ~ conduit le message vers le cerveau
 cor = cornée ~ est la couche transparente à l’avant
 iris = iris ~ règle l’ouverture de la pupille
 pup = pupille ~ est l’ouverture par où entre la lumière
 lens = cristallin ~ met l’image au point
fr-oreille = ear | L’oreille
 outer = pavillon ~ capte le son
 canal = conduit auditif ~ mène le son vers l’intérieur
 drum = tympan ~ est une membrane qui vibre
 bones = osselets ~ transmettent et amplifient la vibration
 coch = cochlée ~ transforme la vibration en message nerveux
 nerve = nerf auditif ~ conduit le message vers le cerveau
fr-neurone = neuron | Un neurone
 den = dendrites ~ reçoivent les messages d’autres neurones
 ax = axone ~ conduit le message nerveux
 my = gaine de myéline ~ isole l’axone et accélère le message
 body = corps cellulaire ~ contient le noyau
 end = terminaisons ~ transmettent le message à la cellule suivante
fr-feuille = leaf | Une feuille en coupe
 cut = cuticule ~ est une couche cireuse contre le dessèchement
 up = épiderme supérieur ~ laisse passer la lumière
 pal = parenchyme palissadique ~ contient le plus de chloroplastes
 sp = parenchyme lacuneux ~ laisse circuler les gaz
 vein = nervure ~ apporte la sève brute et emporte la sève élaborée
 gu = cellules de garde ~ ouvrent et ferment l’orifice
 st = stomate ~ laisse entrer le dioxyde de carbone
fr-volcan = volcano | Un volcan en coupe
 ash = nuage de cendres ~ monte avec les gaz
 cone = cône ~ est fait de couches de cendres et de laves refroidies
 lava = coulée de lave ~ descend sur la pente
 vent = cheminée ~ conduit le magma vers la surface
 cham = chambre magmatique ~ est le réservoir de magma en profondeur
 crat = cratère ~ est l’ouverture au sommet
fr-terre = earth | L’intérieur de la Terre
 crust = croûte ~ est la couche rocheuse la plus mince
 man = manteau ~ est la couche la plus épaisse
 out = noyau externe ~ est liquide et riche en fer
 in = noyau interne ~ est solide et le plus chaud
fr-eau = water | Le cycle de l’eau
 sea = océan ~ contient presque toute l’eau de la Terre
 gw = nappe d’eau souterraine ~ se remplit par infiltration
 run = ruissellement ~ ramène l’eau vers la mer
 eva = évaporation ~ emporte de l’eau invisible dans l’air
 con = condensation ~ forme les gouttelettes du nuage
 pre = précipitations ~ tombent en pluie, neige ou grêle
fr-carbone = carbon | Le cycle du carbone
 tree = photosynthèse ~ prélève le dioxyde de carbone de l’air
 cow = respiration ~ rejette du dioxyde de carbone
 fac = combustion ~ libère vite le carbone stocké
 sea = océan ~ absorbe et rejette du dioxyde de carbone
 dec = décomposeurs ~ transforment la matière organique morte
 coal = combustibles fossiles ~ stockent du carbone depuis des millions d’années
fr-atome = atom | Le modèle de l’atome
 shell = nuage électronique ~ est surtout fait de vide
 nuc = noyau ~ concentre presque toute la masse
 pro = protons ~ portent une charge positive
 neu = neutrons ~ n’ont pas de charge
 ele = électrons ~ portent une charge négative
fr-onde = wave | Une onde périodique
 cr = crête ~ est le point le plus haut
 tr = creux ~ est le point le plus bas
 am = amplitude ~ est l’écart maximal au repos
 wl = longueur d’onde ~ sépare deux crêtes voisines
fr-sol = ca-soil | Une coupe du sol
 lit = litière ~ est faite de feuilles mortes récentes
 top = humus et terre sombre ~ sont riches en matière organique
 worm = ver de terre ~ aère et mélange le sol
 sub = couche claire ~ est plus tassée et contient peu d’humus
 par = roche altérée ~ se découpe en blocs
 bed = roche mère ~ n’est pas encore altérée
fr-velo = ca-bike | Le vélo, objet technique
 whe = roue ~ roule sur le sol
 bra = levier de frein ~ se serre avec la main
 sea = selle ~ se règle à ta taille
 cha = chaîne ~ transmet le mouvement vers l’arrière
 rea = pignon ~ est la roue dentée de la roue arrière
 fro = plateau ~ est la grande roue dentée des pédales
fr-pont = ca-bridge | Un pont suspendu
 cab = câble porteur ~ soutient tout le tablier
 han = suspentes ~ relient le tablier au câble
 tow = pylône ~ est la haute tour où passe le câble
 dec = tablier ~ porte les voitures et les piétons
 fou = fondations ~ s’appuient sur le sol solide
 anc = ancrage ~ retient le bout du câble sur la rive
fr-bougie = de-kerze | Une bougie allumée
 wachs = cire solide ~ n’a pas encore fondu
 fluess = cire liquide ~ monte dans la mèche
 huell = bord de la flamme ~ reçoit le plus de dioxygène, c’est la partie la plus chaude
 leucht = partie jaune ~ brille car des particules de carbone y sont incandescentes
 dunk = zone sombre ~ contient de la cire à l’état gazeux
 docht = mèche ~ aspire la cire liquide
fr-uterus = sg-plac | Le fœtus dans l’utérus
 ute = utérus ~ est un muscle qui s’agrandit
 sac = poche des eaux ~ entoure le fœtus
 flu = liquide amniotique ~ amortit les chocs
 pla = placenta ~ permet les échanges entre la mère et le fœtus
 cord = cordon ombilical ~ relie le fœtus au placenta
 bab = fœtus ~ grandit pendant environ neuf mois
fr-feminin = sg-female | L’appareil reproducteur féminin, de face
 duct = trompe ~ est le lieu de la fécondation
 ov = ovaire ~ libère en général un ovule par cycle
 ut = utérus ~ accueille l’embryon
 cer = col de l’utérus ~ est la partie étroite, en bas
 vag = vagin ~ relie l’utérus à l’extérieur
fr-vaisseaux = sg-vessel | Le sang près des cellules
 art = artère ~ amène le sang venu du cœur
 cap = capillaires ~ ont une paroi si fine que les échanges se font
 vein = veine ~ ramène le sang vers le cœur
 cell = cellules de l’organe ~ consomment du dioxygène
 dif = échanges ~ dioxygène vers la cellule, dioxyde de carbone vers le sang
fr-villosite = sg-villus | Une villosité de l’intestin grêle
 epi = paroi mince ~ n’a qu’une couche de cellules
 mic = microvillosités ~ augmentent encore la surface
 cap = capillaires sanguins ~ emportent le glucose et les acides aminés
 lac = vaisseau lymphatique ~ emporte une grande partie des graisses
fr-ombre = sg-torch | Fabriquer une ombre
 ray = lumière ~ se propage en ligne droite
 scr = écran ~ reçoit l’ombre portée
 torch = lampe ~ est la source de lumière
 obj = objet opaque ~ arrête la lumière
 sh = ombre portée ~ est la zone de l’écran sans lumière
fr-eclipses = in-eclipse | Deux sortes d’éclipses
 sun = Soleil ~ est la source de lumière
 m1 = Lune, nouvelle lune ~ passe entre le Soleil et la Terre
 um = ombre de la Lune ~ ne touche qu’une petite partie de la Terre
 e = Terre ~ fait une longue ombre dans l’espace
 m2 = Lune, pleine lune ~ traverse l’ombre de la Terre
fr-lentille = sg-lens | L’image donnée par une lentille convergente
 ax = axe optique ~ passe par le centre de la lentille
 obj = objet ~ est placé avant le foyer objet
 lens = lentille convergente ~ rapproche les rayons de l’axe
 ray = rayon parallèle à l’axe ~ ressort en passant par F′
 f = foyer image F′ ~ est le point où se croisent les rayons parallèles
 img = image ~ est réelle et renversée
fr-eolienne = ie-turbine | L’intérieur d’une éolienne
 blade = pales ~ captent l’énergie cinétique du vent
 hub = moyeu ~ relie les pales
 gear = multiplicateur ~ transforme une rotation lente en rotation rapide
 shaft = arbre ~ transmet la rotation
 gen = alternateur ~ convertit l’énergie mécanique en énergie électrique
 tow = mât ~ porte le rotor en hauteur
 cab = câble ~ conduit l’énergie électrique vers le réseau
fr-pompage = ie-hydro | Une centrale de pompage-turbinage
 up = bassin supérieur ~ stocke de l’énergie de position
 tun = conduite forcée ~ amène l’eau vers le bas
 tur = pompe-turbine ~ tourne grâce à l’eau ou remonte l’eau
 gen = alternateur ~ convertit l’énergie mécanique en énergie électrique
 low = bassin inférieur ~ recueille l’eau en bas
 line = ligne haute tension ~ transporte l’énergie avec peu de pertes
fr-distillation = sg-distil | Distillation d’eau salée
 flask = ballon ~ contient le mélange qui bout
 ther = thermomètre ~ mesure la température de la vapeur
 cond = réfrigérant ~ liquéfie la vapeur
 rec = récipient ~ recueille le distillat
 heat = bec Bunsen ~ chauffe le mélange
fr-chromato = sg-chroma | Chromatographie de trois encres
 paper = papier ~ laisse monter le liquide
 solv = éluant ~ entraîne les colorants
 start = ligne de dépôt ~ est tracée au crayon à papier
 front = front de l’éluant ~ montre jusqu’où le liquide est monté
 one = corps pur ~ ne donne qu’une tache
 mix = mélange ~ donne plusieurs taches
fr-petrole = sg-frac | La tour de distillation du pétrole
 gas = gaz ~ montent tout en haut, comme le butane
 pet = essence ~ bout à température assez basse
 ker = kérosène ~ fait voler les avions
 die = gazole et fioul ~ se liquéfient au milieu
 lub = huiles ~ sont faites de longues molécules
 bit = bitume ~ reste en bas et sert pour les routes
 cru = pétrole brut chaud ~ entre par le bas de la tour
fr-moteur = sg-motor | Un moteur à courant continu
 n = pôle Nord ~ appartient à l’aimant fixe, en rouge
 s = pôle Sud ~ appartient à l’aimant fixe, en bleu
 coil = cadre conducteur ~ tourne dans le champ magnétique
 com = collecteur ~ inverse le courant à chaque demi-tour
 br = balais ~ amènent le courant au collecteur
 bat = pile ~ fournit la tension
fr-transfo = sg-trans | Le transformateur d’un chargeur
 core = noyau de fer ~ conduit le champ magnétique
 pri = bobine primaire ~ est reliée au secteur, 230 V
 sec = bobine secondaire ~ a ici moins de spires
 in = entrée ~ vient de la prise
 load = appareil ~ a besoin d’une petite tension
fr-electroaimant = in-emag | Un électroaimant
 nail = clou en fer ~ est le noyau et renforce le champ
 coil = bobine ~ est un fil isolé enroulé
 clip = trombones ~ sont attirés tant que le courant passe
 bat = pile ~ fournit l’énergie
 sw = interrupteur ~ met l’aimant en marche ou l’arrête
fr-dynamometre = sg-spring | Un dynamomètre
 spr = ressort ~ s’allonge sous l’effet de la force
 ptr = repère ~ indique la mesure
 sca = graduation ~ est en newtons
 hook = crochet ~ sert à suspendre l’objet
 load = objet suspendu ~ tire avec son poids
fr-pile-zn = ca-galv | Une pile zinc-cuivre
 zns = solution de sulfate de zinc ~ s’enrichit en ions Zn²⁺
 cus = solution de sulfate de cuivre ~ s’appauvrit en ions Cu²⁺
 an = électrode de zinc ~ est l’anode : le zinc est oxydé
 cat = électrode de cuivre ~ est la cathode : les ions Cu²⁺ sont réduits
 sb = pont salin ~ ferme le circuit grâce à des ions
 wir = fil ~ est parcouru par les électrons
fr-cuivrage = sg-cellz | Cuivrer une cuillère par électrolyse
 sol = solution de sulfate de cuivre ~ est l’électrolyte
 an = anode en cuivre ~ se consomme peu à peu
 cat = cuillère, cathode ~ se couvre de cuivre
 bat = générateur ~ force la réaction
 ion = ions Cu²⁺ ~ migrent vers la borne −
fr-rutherford = nz-foil | L’expérience de Rutherford
 src = source radioactive ~ émet des particules alpha
 foil = feuille d’or ~ est épaisse de quelques milliers d’atomes au plus
 st = trajectoires droites ~ montrent que l’atome est surtout vide
 small = trajectoires un peu déviées ~ passent près d’un noyau
 back = particules renvoyées ~ arrivent presque en face d’un noyau
 scr = écran fluorescent ~ s’illumine là où une particule frappe
fr-serre = ca-green | L’effet de serre
 gas = gaz à effet de serre ~ sont surtout la vapeur d’eau et le dioxyde de carbone
 land = surface de la Terre ~ s’échauffe au Soleil
 ice = glace et neige ~ renvoient beaucoup de lumière
 sun = lumière du Soleil ~ traverse en grande partie l’air
 ir = rayonnement infrarouge ~ est émis par le sol chaud
 back = rayonnement renvoyé ~ réchauffe encore le sol
 out = rayonnement vers l’espace ~ évacue de l’énergie
fr-mitose = ca-mitosis | Quatre étapes de la mitose
 pro = prophase ~ les chromosomes se condensent
 met = métaphase ~ les chromosomes s’alignent à l’équateur
 ana = anaphase ~ les chromatides se séparent vers les pôles
 tel = télophase ~ deux noyaux se reforment
fr-mito-chloro = ca-energy | Mitochondrie et chloroplaste
 mout = membrane externe ~ enveloppe la mitochondrie
 min = membrane interne ~ est plissée en crêtes et porte la chaîne respiratoire
 mat = matrice ~ abrite le cycle de Krebs
 cout = enveloppe ~ entoure le chloroplaste
 str = stroma ~ abrite le cycle de Calvin
 gra = thylakoïdes ~ captent la lumière grâce à la chlorophylle
fr-anticorps = in-antib | Un anticorps
 hvy = chaîne lourde ~ est la longue chaîne, présente en deux exemplaires
 lgt = chaîne légère ~ est la chaîne courte
 bind = site de reconnaissance ~ ne correspond qu’à un antigène
 ss = pont disulfure ~ maintient les chaînes ensemble
 ag = antigène ~ est porté par l’agent infectieux
fr-fentes = in-ydse | Les fentes d’Young
 src = source ~ éclaire les deux fentes de façon cohérente
 two = deux fentes ~ se comportent comme deux sources
 wav = ondes superposées ~ se renforcent ou s’annulent
 scr = écran ~ montre les franges
 br = frange brillante ~ δ = k × λ, interférences constructives
 dk = frange sombre ~ δ = (k + ½) × λ, interférences destructives
fr-subduction = nz-slab | Une zone de subduction
 sea = océan ~ recouvre la fosse
 pac = plaque plongeante ~ est froide et dense
 aus = plaque chevauchante ~ reste en surface
 melt = fusion partielle ~ est déclenchée par l’eau libérée
 mag = magma ~ remonte car il est moins dense
 vol = volcan ~ est explosif au-dessus de la subduction
 lock = zone bloquée ~ accumule l’énergie des grands séismes
fr-tension = nz-hydro | Un barrage hydroélectrique
 lake = lac de retenue ~ stocke de l’énergie de position
 dam = barrage ~ retient l’eau
 pen = conduite forcée ~ amène l’eau à la turbine
 tur = turbine ~ est entraînée par l’eau
 gen = alternateur ~ convertit l’énergie mécanique en énergie électrique
 riv = rivière ~ récupère l’eau en aval
fr-riviere = in-river | De la montagne à la mer
 gla = glacier ~ rabote la roche et transporte des blocs
 src = torrent ~ creuse et emporte les galets
 tri = affluent ~ rejoint le fleuve
 pla = fleuve en plaine ~ ralentit et dépose des sables
 del = delta ~ est construit par les sédiments, comme en Camargue
 sea = mer ~ reçoit les grains les plus fins, au large
fr-tige = in-dicot | Coupe d’une jeune tige
 epi = épiderme ~ protège la tige
 cor = parenchyme cortical ~ remplit le tour de la tige
 pith = moelle ~ occupe le centre
 phl = phloème ~ conduit la sève élaborée
 cam = cambium ~ se divise pour épaissir la tige
 xyl = xylème ~ conduit la sève brute
"""
PIC = {}
for ln in T.strip("\n").split("\n"):
    if not ln.startswith(" "):
        a, t = ln.split(" | "); new, old = a.split(" = "); o = BASE[old]; w = {}; bg = o[1]
        for x, y in BG.items(): bg = bg.replace(">" + x + "<", ">" + y + "<")
        PIC[new] = [t, bg.replace("x='34'", "x='44'").replace("x='326'", "x='312'") if old == "heart" else bg, None, o[2], w]
    else:
        k, v = ln.strip().split(" = ", 1); n, d = v.split(" ~ "); w[k] = (n, d)
for n, p in PIC.items():
    parts = [a for a in p[3] if a[0] in p[4] or a[1]]; miss = [a[0] for a in parts if a[0] not in p[4]] + [k for k in p[4] if k not in [a[0] for a in p[3]]]
    if miss: raise SystemExit("%s: %s" % (n, miss))
    PIC[n] = (p[0], p[1], [((a[0],) + p[4][a[0]] + tuple(a[3:])) if a[0] in p[4] else a for a in p[3]])
SKY, SEA, BR, STEEL = "#eaf4fb", "#7fb8e6", "#8b6a45", "#a8b4bd"
PIC["fr-roberval"] = ("La balance de Roberval", R(0, 0, 360, 240, "#f6f1e6", 0) + R(0, 212, 360, 28, "#cfa673", 0), [
 ("plat1", "plateau de l’objet", "porte ce que l’on veut mesurer", P("M44,92H150L138,106H56Z", STEEL) + P("M97,106V140", "none", 7, STEEL), 40, 122),
 ("obj", "pomme", "est l’objet dont on cherche la masse", E(97, 70, 22, 21, "#d9534a") + P("M97,50q2,-10 10,-12", "none", 3.4, BR), 150, 60),
 ("plat2", "plateau des masses", "porte les masses marquées", P("M210,92H316L304,106H222Z", STEEL) + P("M263,106V140", "none", 7, STEEL), 322, 122),
 ("mas", "masses marquées", "ont une valeur connue : 100 g, 50 g ou 20 g", R(232, 62, 22, 30, "#d8a53a", 2, 4) + R(259, 70, 18, 22, "#d8a53a", 2, 4) + R(282, 77, 14, 15, "#d8a53a", 2, 3) + E(243, 58, 5, 5, "#d8a53a", 2) + E(268, 66, 4, 4, "#d8a53a", 2) + E(289, 74, 3, 3, "#d8a53a", 2), 300, 44),
 ("fle", "fléau", "bascule du côté le plus lourd", R(84, 138, 192, 12, "#5f6f7a", 2, 5), 314, 154),
 ("aig", "aiguille", "est au milieu quand les masses sont égales", P("M175,138L180,112L185,138Z", "#c0392b") + P("M160,110Q180,100 200,110", "none", 2.4) + HIT(180, 122, 14, 18), 180, 92),
 ("soc", "socle", "est posé bien à plat sur la table", P("M118,212Q124,164 156,150H204Q236,164 242,212Z", "#3f6f8f"), 180, 190)])
PIC["fr-sablier"] = ("Un sablier fabriqué en classe", R(0, 0, 360, 240, "#f6f1e6", 0) + R(0, 218, 360, 22, "#cfa673", 0) + P("M132,22H228L190,112V126L228,216H132L170,126V112Z", "#fff"), [
 ("haut", "réservoir du haut", "se vide peu à peu", P("M147,58H213L190,111H170Z", "#e7c873", 2) + HIT(180, 74, 34, 28), 82, 70),
 ("col", "goulot", "est le passage étroit qui règle la vitesse", R(166, 110, 28, 18, "#d9534a", 2, 3), 260, 122),
 ("filet", "filet de sable", "coule régulièrement", P("M180,128V186", "none", 4, "#c79a3a") + HIT(180, 154, 9, 24), 262, 160),
 ("bas", "réservoir du bas", "se remplit pendant ce temps", P("M140,216Q152,186 180,182Q208,186 220,216Z", "#e7c873", 2), 80, 200)])
PIC["fr-etretat"] = ("La falaise de craie d’Étretat", R(0, 0, 360, 150, SKY, 0) + R(0, 150, 360, 90, SEA, 0), [
 ("craie", "craie", "est une roche blanche née au fond d’une mer ancienne", P("M0,44Q70,34 150,42L186,46L232,60Q250,74 256,110L262,176H226Q230,120 206,104Q180,100 176,140L174,178L150,204H0Z", "#f7f3e6"), 78, 92),
 ("silex", "lits de silex", "sont des lignes de rognons sombres et durs", P("M4,72H150M4,120H164M4,160H166", "none", 5, "#5a5148") + HIT(80, 120, 74, 8), 82, 138),
 ("arche", "arche", "a été creusée par les vagues", P("M176,176L177,140Q180,102 206,105Q229,120 226,176Z", "#cfe6f5", 2.4), 202, 150),
 ("aig", "aiguille", "reste debout après l’effondrement d’une arche", P("M296,182L306,92L318,58L330,96L338,182Z", "#f7f3e6"), 318, 40),
 ("herbe", "prairie", "pousse sur un sol mince, au sommet", P("M0,44Q70,34 150,42L186,46L232,60L228,50Q190,36 150,32Q70,24 0,34Z", "#7dbb62"), 110, 20),
 ("galets", "galets", "sont des silex roulés et arrondis par la mer", P("M0,204H150L176,240H0Z", "#b9b1a4") + "".join(E(x, y, 8, 5, "#8d8579", 1.6) for x, y in ((20, 218), (44, 228), (66, 216), (92, 230), (116, 217), (140, 230))), 72, 226),
 ("mer", "vagues", "frappent le pied de la falaise et la font reculer", P("M190,206q12,-8 24,0t24,0t24,0t24,0t24,0M206,224q12,-8 24,0t24,0t24,0t24,0", "none", 4, "#fff") + HIT(262, 214, 70, 20), 270, 232)])
PIC["fr-rance"] = ("L’usine marémotrice de la Rance", R(0, 0, 360, 240, SKY, 0) + P("M0,86H142V206H0Z", SEA, 0) + P("M232,130H360V206H232Z", SEA, 0) + R(0, 206, 360, 34, BR, 0), [
 ("mer", "mer à marée haute", "est plus haute que l’estuaire", HIT(66, 140, 60, 40) + P("M10,90q12,-7 24,0t24,0t24,0t24,0t24,0", "none", 3, "#fff"), 66, 74),
 ("digue", "digue", "sépare la mer de l’estuaire et porte une route", P("M142,60H232V206H142Z", "#b9bec2") + R(134, 50, 106, 12, "#5f6f7a", 2), 92, 48),
 ("cond", "passage de l’eau", "traverse la digue", P("M142,148H232V188H142Z", "#5aa0d6"), 188, 202),
 ("turb", "turbine", "tourne quand l’eau passe", E(200, 168, 7, 18, "#f0894a") + P("M200,150V186", "none", 3), 252, 152),
 ("alt", "alternateur", "convertit l’énergie mécanique en énergie électrique", R(154, 159, 38, 18, "#f2c14b", 2, 9), 116, 224),
 ("est", "estuaire", "se remplit puis se vide avec la marée", HIT(306, 168, 46, 30) + P("M244,134q12,-7 24,0t24,0t24,0t24,0", "none", 3, "#fff"), 304, 118),
 ("ligne", "ligne électrique", "part vers le réseau", P("M210,50V22M202,28H218M218,28Q290,46 356,24", "none", 4, "#5f6f7a") + HIT(286, 36, 50, 12), 300, 62)])
PIC["fr-sens"] = ("Les organes des sens", R(0, 0, 360, 240, SKY, 0) + P("M150,196V230H214V196", "#f3c9a5"), [
 ("peau", "peau", "sent le chaud, le froid, le doux et le rugueux", E(182, 116, 72, 88, "#f3c9a5"), 236, 214),
 ("yeux", "yeux", "servent à voir", E(154, 100, 15, 10, "#fff") + E(210, 100, 15, 10, "#fff") + E(154, 100, 6, 6, "#3f6f8f", 1.5) + E(210, 100, 6, 6, "#3f6f8f", 1.5), 182, 76),
 ("nez", "nez", "sert à sentir les odeurs", P("M182,104Q172,128 170,134Q182,144 194,134Q192,128 182,104Z", "#eab58c"), 214, 136),
 ("langue", "langue", "reconnaît le sucré, le salé, l’acide et l’amer", P("M150,154Q182,166 214,154Q208,178 182,180Q156,178 150,154Z", "#8a3a34") + P("M164,166Q182,160 200,166Q200,190 182,192Q164,190 164,166Z", "#ef8f8f"), 128, 186),
 ("oreilles", "oreilles", "servent à entendre", P("M112,100Q88,88 90,116Q92,140 114,136Z", "#f3c9a5") + P("M252,100Q276,88 274,116Q272,140 250,136Z", "#f3c9a5") + P("M106,108q-8,2 -6,14M258,108q8,2 6,14", "none", 2), 66, 108),
 ("chev", "cheveux", "ne sentent rien, on peut les couper sans douleur", P("M110,104Q104,20 182,18Q260,20 254,104Q240,60 182,58Q124,60 110,104Z", "#6b4a2f"), 280, 50)])
WEB = {
 "fr-haie": (["Aubépine@tree; Ronce@plant; Herbe@grass", "Chenille@caterpillar; Campagnol@mouse; Lapin@rabbit", "Mésange@bird; Belette", "Épervier@hawk; Renard@fox"], "Aubépine>Chenille Ronce>Chenille Herbe>Campagnol Herbe>Lapin Ronce>Lapin Chenille>Mésange Campagnol>Belette Campagnol>Renard Lapin>Renard Mésange>Épervier"),
 "fr-ocean": (["Phytoplancton@plankton; Algues@kelp", "Zooplancton@shrimp; Patelle@snail", "Sardine@fish; Crabe@crab", "Goéland@bird; Dauphin@hector"], "Phytoplancton>Zooplancton Algues>Patelle Zooplancton>Sardine Patelle>Crabe Crabe>Goéland Sardine>Goéland Sardine>Dauphin"),
 "fr-foret": (["Chêne@tree; Feuilles mortes@leaf", "Écureuil@squirrel; Cerf@deer; Ver de terre@worm", "Merle@bird; Martre@cat", "Autour@hawk; Loup@dog"], "Chêne>Écureuil Chêne>Cerf Feuilles_mortes>Ver_de_terre Ver_de_terre>Merle Écureuil>Martre Écureuil>Autour Merle>Autour Cerf>Loup"),
}
import pics_sci
C = """heating | temps → | température | On chauffe régulièrement de la glace. Place la boule là où la glace <b>fond</b>. ~ Pendant la fusion, la température reste à 0 °C : c’est le premier palier. | On chauffe régulièrement de la glace. Place la boule là où l’eau <b>bout</b>. ~ Pendant l’ébullition, la température reste à 100 °C : c’est le second palier. | On chauffe régulièrement de la glace. Place la boule là où il n’y a que de l’<b>eau liquide</b>. ~ Entre les deux paliers, tout est liquide et la température monte.
cooling | temps → | température | De la cire liquide refroidit. Place la boule là où elle <b>se solidifie</b>. ~ Pendant la solidification, la température ne change pas : c’est un palier. | De la cire liquide refroidit. Place la boule là où <b>tout est solide</b>. ~ Après le palier, la cire est entièrement solide et continue de refroidir.
logistic | temps → | effectif | Place la boule là où la population <b>augmente le plus vite</b>. ~ Au milieu, la courbe est la plus raide : beaucoup d’individus se reproduisent et la nourriture suffit encore. | Place la boule là où la population atteint la <b>limite du milieu</b>. ~ La courbe devient plate : il y a presque autant de morts que de naissances.
exo | avancement → | énergie | Place la boule sur les <b>réactifs</b>. ~ Les réactifs sont à gauche, au départ. | Place la boule au sommet, là où l’<b>énergie d’activation</b> est franchie. ~ La montée depuis les réactifs jusqu’au sommet est l’énergie d’activation. | Place la boule sur les <b>produits</b>. ~ Les produits sont plus bas que les réactifs : de l’énergie est cédée, la transformation est exothermique.
endo | avancement → | énergie | Place la boule sur les <b>produits</b>. ~ Les produits sont plus hauts que les réactifs : la transformation est endothermique. | Place la boule au <b>sommet</b> de la barrière d’énergie. ~ La montée jusqu’au sommet est l’énergie d’activation.
enzyme | température (°C) | activité de l’enzyme | Place la boule à la <b>température optimale</b> de cette enzyme humaine. ~ L’enzyme est la plus active près de la température du corps. | Place la boule là où l’enzyme est <b>dénaturée</b>. ~ À température élevée, le site actif perd sa forme. Le substrat ne s’y fixe plus. | Place la boule là où l’enzyme est lente à cause du <b>froid</b>. ~ Au froid, enzymes et substrats se rencontrent moins souvent. L’enzyme n’est pas détruite.
lightrate | éclairement → | photosynthèse | Place la boule là où la <b>lumière</b> est le facteur limitant. ~ Ici, plus de lumière donne plus de photosynthèse. | Place la boule là où <b>un autre facteur</b> limite la photosynthèse. ~ Plus de lumière ne change plus rien. Il manque du CO₂ ou de la chaleur.
predprey | temps → | effectif | En bleu : les proies. En rouge : les prédateurs. Sur la courbe bleue, place la boule là où les <b>proies sont les plus nombreuses</b>. ~ Peu après, la courbe rouge atteint elle aussi son maximum. | En bleu : les proies. En rouge : les prédateurs. Sur la courbe bleue, place la boule là où les <b>proies sont les moins nombreuses</b>. ~ Peu après, les prédateurs manquent de nourriture.
equil | temps → | concentration | En bleu : un réactif. En rouge : un produit. Place la boule là où l’<b>équilibre</b> est atteint. ~ Les deux courbes sont horizontales : les deux réactions opposées ont la même vitesse. | En bleu : un réactif. En rouge : un produit. Place la boule là où la réaction directe est <b>la plus rapide</b>. ~ Au début, il y a le plus de réactif : la courbe est la plus raide.
rate | temps → | volume de gaz | Place la boule là où la réaction est <b>la plus rapide</b>. ~ Au début, la courbe est la plus raide : il reste beaucoup de réactif. | Place la boule là où la réaction est <b>terminée</b>. ~ La courbe est horizontale : le réactif limitant est épuisé.
terminal | temps → | vitesse | Une parachutiste saute. Place la boule là où elle tombe pour la première fois à <b>vitesse constante</b>. ~ Le frottement de l’air compense alors le poids. | Une parachutiste saute. Place la boule là où le <b>parachute s’ouvre</b>. ~ La vitesse chute brusquement, car le frottement de l’air augmente beaucoup.
action | temps (ms) | tension (mV) | Place la boule sur le <b>potentiel de repos</b>. ~ La membrane est à environ −70 mV. | Place la boule là où les ions sodium <b>entrent</b> (dépolarisation). ~ Les canaux à sodium s’ouvrent, la tension monte très vite. | Place la boule là où les ions potassium <b>sortent</b> (repolarisation). ~ Les canaux à potassium s’ouvrent, la tension redescend.
glucose | temps → | glycémie | Une personne prend un repas. Place la boule là où il faut <b>le plus d’insuline</b>. ~ Après le repas, la glycémie est au plus haut. L’insuline la fait baisser. | Une personne prend un repas. Place la boule là où la <b>valeur normale est retrouvée</b>. ~ La régulation ramène la glycémie à sa valeur de départ.
keeling | année | CO₂ dans l’air (ppm) | Place la boule là où le CO₂ atteint pour la première fois environ <b>400 ppm</b>. ~ À Mauna Loa, on a mesuré environ 400 ppm vers 2014-2015. | Place la boule là où il y avait environ <b>350 ppm</b>. ~ C’était à la fin des années 1980. En 1960, il y en avait environ 317.
bind | nombre de nucléons → | énergie de liaison par nucléon | Place la boule sur les noyaux <b>les plus stables</b>. ~ Le maximum se trouve près du fer. | Place la boule sur les noyaux qui libèrent de l’énergie par <b>fusion</b>. ~ Les noyaux très légers montent la partie raide de la courbe en fusionnant. | Place la boule sur les noyaux qui libèrent de l’énergie par <b>fission</b>. ~ Les noyaux très lourds donnent des noyaux moyens, mieux liés.
titr | volume de soude versé → | pH | On titre de l’acide chlorhydrique par de la soude. Place la boule à l’<b>équivalence</b>. ~ Au milieu du saut de pH, les réactifs sont dans les proportions stœchiométriques. Ici, le pH vaut 7. | On titre de l’acide chlorhydrique par de la soude. Place la boule là où il <b>reste beaucoup d’acide</b>. ~ Avant le saut de pH, l’acide est en excès."""
CV = {}
for ln in C.split("\n"):
    n, x, y, *q = [z.strip() for z in ln.split(" | ")]; c = copy.deepcopy(pics_sci.CV[n]); c["x"], c["y"] = x, y
    if len(q) != len(c["c"]): raise SystemExit("cv " + n)
    for z, r in zip(q, c["c"]): r[0], r[3] = z.split(" ~ ")
    CV["fr-" + n] = c
