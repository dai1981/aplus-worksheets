# -*- coding: utf-8 -*-
"""Theorie-examen rijbewijs B (België), deel 3 / examen théorique permis B (Belgique), partie 3:
rijbewijs en overtredingen, alcohol en afleiding, veiligheid en verlichting, pech en ongeval
(drv.py be-vl bestuurder-en-veiligheid / be-fr conducteur-et-securite)."""
import be_drv_signs as S
from be_drv_signs import L
from be_drv_c import U, qa, tf, pairs, ctx, pick3, pick3d, cap, GEN, WX, num, scen
from sci_common import item

# ================================================================ rijbewijs en overtredingen / permis et infractions
R_QA = [
    ("Vanaf welke leeftijd mag je het theorie-examen voor rijbewijs B afleggen?", "À partir de quel âge peux-tu passer l’examen théorique du permis B ?",
     "17 jaar", "17 ans", ["16 jaar", "18 jaar", "21 jaar"], ["16 ans", "18 ans", "21 ans"],
     "Je kunt het theorie-examen afleggen vanaf 17 jaar.", "On peut passer l’examen théorique dès 17 ans."),
    ("Hoe lang blijft een geslaagd theorie-examen geldig?", "Combien de temps reste valable un examen théorique réussi ?",
     "3 jaar", "3 ans", ["1 jaar", "6 maanden", "10 jaar"], ["1 an", "6 mois", "10 ans"],
     "Een geslaagd theorie-examen blijft 3 jaar geldig om een voorlopig rijbewijs aan te vragen.", "Un examen théorique réussi reste valable 3 ans pour demander un permis provisoire."),
    ("Hoeveel vragen telt het theorie-examen en hoeveel punten heb je nodig?", "Combien de questions compte l’examen théorique et combien de points faut-il ?",
     "50 vragen, minstens 41 op 50", "50 questions, au moins 41 sur 50", ["40 vragen, minstens 35", "30 vragen, minstens 27", "50 vragen, minstens 25"],
     ["40 questions, au moins 35", "30 questions, au moins 27", "50 questions, au moins 25"],
     "Het examen telt 50 vragen. Een gewone fout kost 1 punt, een zware fout 5 punten. Je slaagt met 41/50.",
     "L’examen compte 50 questions. Une faute ordinaire coûte 1 point, une faute grave 5 points. On réussit avec 41/50."),
    ("Hoeveel punten kost een zware fout op het theorie-examen?", "Combien de points coûte une faute grave à l’examen théorique ?",
     "5 punten", "5 points", ["1 punt", "3 punten", "10 punten"], ["1 point", "3 points", "10 points"],
     "Een zware fout kost 5 punten, een gewone fout 1 punt.", "Une faute grave coûte 5 points, une faute ordinaire 1 point."),
    ("Hoeveel jaar moet je begeleider al een rijbewijs B hebben?", "Depuis combien d’années ton guide doit-il avoir le permis B ?",
     "Minstens 8 jaar", "Au moins 8 ans", ["Minstens 2 jaar", "Minstens 3 jaar", "Minstens 20 jaar"], ["Au moins 2 ans", "Au moins 3 ans", "Au moins 20 ans"],
     "Een begeleider heeft minstens 8 jaar een rijbewijs B.", "Un guide doit avoir le permis B depuis au moins 8 ans."),
    ("Wat plak je op de auto als je met een voorlopig rijbewijs met begeleider rijdt?", "Que colles-tu sur la voiture quand tu roules avec un permis provisoire et un guide ?",
     "Een L-teken", "Un signe L", ["Een A-teken", "Een P-teken", "Niets"], ["Un signe A", "Un signe P", "Rien"],
     "Met een voorlopig rijbewijs met begeleider kleef je een L-teken op de achterkant van de auto.", "Avec un permis provisoire accompagné, on colle un signe L à l’arrière de la voiture."),
    ("Hoeveel passagiers mag je meenemen met een voorlopig rijbewijs met begeleider?", "Combien de passagers peux-tu emmener avec un permis provisoire avec guide ?",
     "Maximaal 2: de begeleider en één andere persoon", "2 au maximum : le guide et une autre personne",
     ["Zoveel als er gordels zijn", "Alleen de begeleider", "Maximaal 4"], ["Autant que de ceintures", "Seulement le guide", "4 au maximum"],
     "Naast de begeleider mag er hoogstens één andere persoon mee (voor familie gelden uitzonderingen).", "En plus du guide, au plus une autre personne peut monter (exceptions pour la famille)."),
    ("Mag je met een voorlopig rijbewijs ’s nachts in het weekend rijden?", "Peux-tu rouler la nuit le week-end avec un permis provisoire ?",
     "Nee, tussen 22 en 6 uur in het weekend en op feestdagen is dat verboden (behalve met begeleider ouder dan 24)",
     "Non, entre 22 h et 6 h le week-end et les jours fériés, c’est interdit (sauf avec un guide de plus de 24 ans)",
     ["Ja, altijd", "Alleen op de autosnelweg", "Alleen met een passagier"], ["Oui, toujours", "Seulement sur l’autoroute", "Seulement avec un passager"],
     "Met een voorlopig rijbewijs mag je niet rijden in de weekendnachten van 22 tot 6 uur.", "Avec un permis provisoire, on ne roule pas les nuits de week-end de 22 h à 6 h."),
    ("Hoe lang is een Belgisch rijbewijs B als kaart geldig?", "Combien de temps la carte du permis B belge est-elle valable ?",
     "10 jaar", "10 ans", ["5 jaar", "Levenslang", "3 jaar"], ["5 ans", "À vie", "3 ans"],
     "Het rijbewijs als bankkaartmodel moet je om de 10 jaar vernieuwen.", "Le permis au format carte bancaire doit être renouvelé tous les 10 ans."),
    ("In hoeveel graden zijn de verkeersovertredingen verdeeld?", "En combien de degrés les infractions sont-elles réparties ?",
     "Vier graden", "Quatre degrés", ["Twee graden", "Drie graden", "Tien graden"], ["Deux degrés", "Trois degrés", "Dix degrés"],
     "Er zijn vier graden. Hoe hoger de graad, hoe zwaarder de overtreding en de boete.", "Il y a quatre degrés. Plus le degré est élevé, plus l’infraction et l’amende sont lourdes."),
    ("Wat gebeurt er bij een overtreding van de vierde graad?", "Que se passe-t-il pour une infraction du quatrième degré ?",
     "Je moet voor de politierechtbank verschijnen", "Tu dois comparaître devant le tribunal de police",
     ["Je krijgt een onmiddellijke inning van 64 euro", "Er gebeurt niets", "Je krijgt een waarschuwing"], ["Tu reçois une perception immédiate de 64 euros", "Il ne se passe rien", "Tu reçois un avertissement"],
     "Overtredingen van de vierde graad (zoals inhalen vlak voor een zebrapad of door rood rijden bij een overweg) gaan naar de politierechtbank.",
     "Les infractions du quatrième degré (comme dépasser juste avant un passage ou griller le feu d’un passage à niveau) vont au tribunal de police."),
]
R_TF = [
    ("het theorie-examen mag je afleggen vanaf [17|16|18|21] jaar", "l’examen théorique se passe dès [17|16|18|21] ans"),
    ("een geslaagd theorie-examen blijft [3 jaar|1 jaar|6 maanden|10 jaar] geldig", "un examen théorique réussi reste valable [3 ans|1 an|6 mois|10 ans]"),
    ("op het theorie-examen slaag je met minstens [41|35|25|45] op 50", "on réussit l’examen théorique avec au moins [41|35|25|45] sur 50"),
    ("een zware fout op het examen kost [5|1|3|10] punten", "une faute grave à l’examen coûte [5|1|3|10] points"),
    ("een begeleider heeft minstens [8|2|3|20] jaar een rijbewijs B", "un guide a le permis B depuis au moins [8|2|3|20] ans"),
    ("met een voorlopig rijbewijs met begeleider kleef je een [L|A|P|B]-teken op de auto", "avec un permis provisoire accompagné, on colle un signe [L|A|P|B] sur la voiture"),
    ("het rijbewijs als kaart moet je om de [10|5|3|20] jaar vernieuwen", "la carte du permis se renouvelle tous les [10|5|3|20] ans"),
    ("verkeersovertredingen zijn verdeeld in [vier|twee|drie|tien] graden", "les infractions sont réparties en [quatre|deux|trois|dix] degrés"),
    ("een overtreding van de vierde graad gaat naar de [politierechtbank|gemeente|verzekering|rijschool]", "une infraction du quatrième degré va [au tribunal de police|à la commune|chez l’assureur|à l’auto-école]"),
    ("met een voorlopig rijbewijs rijd je niet in de weekendnachten van [22 tot 6 uur|18 tot 8 uur|0 tot 4 uur|20 tot 10 uur]",
     "avec un permis provisoire, on ne roule pas les nuits de week-end de [22 h à 6 h|18 h à 8 h|0 h à 4 h|20 h à 10 h]"),
]

DEG = [(1, 64), (2, 128), (3, 191)]
OFF = [("je rijdt zonder lichten in de tunnel", "tu roules sans feux dans un tunnel", 1), ("je parkeert op een fietspad", "tu stationnes sur une piste cyclable", 2),
       ("je houdt je gsm vast tijdens het rijden", "tu tiens ton téléphone en conduisant", 3), ("je rijdt op de pechstrook zonder noodgeval", "tu roules sur la bande d’arrêt d’urgence sans urgence", 3),
       ("je negeert een stopbord", "tu ignores un signal stop", 3), ("je rijdt door een oranje licht dat je nog had kunnen halen", "tu passes un feu orange alors que tu pouvais t’arrêter", 3),
       ("je parkeert op een plaats voor personen met een handicap zonder kaart", "tu stationnes sur une place pour personnes handicapées sans carte", 3),
       ("je laat je motor onnodig draaien bij stilstand", "tu laisses tourner ton moteur inutilement à l’arrêt", 1), ("je stopt binnen 5 meter van een kruispunt", "tu t’arrêtes à moins de 5 mètres d’un carrefour", 2),
       ("je rijdt op een busstrook", "tu roules sur une bande bus", 2), ("je haalt een fietser in met te weinig zijafstand", "tu dépasses un cycliste sans l’écart suffisant", 3),
       ("je rijdt in een verboden richting", "tu roules en sens interdit", 3)]


def degree(R, lv):
    s1, s2, d = R.choice(OFF)
    k = R.randrange(2)
    if k == 0:
        a = L("Een overtreding van de %s graad", "Une infraction du %s degré") % L(["eerste", "tweede", "derde"], ["premier", "deuxième", "troisième"])[d - 1]
        opts = [L("Een overtreding van de %s graad", "Une infraction du %s degré") % x for x in L(["eerste", "tweede", "derde", "vierde"], ["premier", "deuxième", "troisième", "quatrième"])]
        w = [x for x in opts if x != a]
        return item(L("Wat is het: %s?", "De quoi s’agit-il : %s ?") % L(s1, s2), a, w,
                    L("Dit is een overtreding van graad %d.", "C’est une infraction du degré %d.") % d)
    fine = dict(DEG)[d]
    a = "%d euro" % fine
    w = [x for x in ["%d euro" % f for f in (58, 64, 116, 128, 174, 191, 250)] if x != a]
    R.shuffle(w)
    return item(L("Wat is het bedrag van de onmiddellijke inning als %s (overtreding van graad %d)?", "Quel est le montant de la perception immédiate si %s (infraction du degré %d) ?") % (L(s1, s2), d),
                a, w[:3], L("Graad 1: 64 euro, graad 2: 128 euro, graad 3: 191 euro (bedragen vanaf 1 juli 2026). Graad 4: politierechtbank.",
                            "Degré 1 : 64 euros, degré 2 : 128 euros, degré 3 : 191 euros (montants depuis le 1er juillet 2026). Degré 4 : tribunal de police."))


PERMIT = [
    ("Je bent 17 en je hebt net je theorie-examen gehaald.", "Tu as 17 ans et tu viens de réussir l’examen théorique.",
     "Een voorlopig rijbewijs aanvragen en oefenen met een begeleider of rijschool", "Demander un permis provisoire et t’exercer avec un guide ou une auto-école",
     ["Meteen alleen gaan rijden", "Wachten tot 21 jaar", "Het praktisch examen afleggen zonder te oefenen"], ["Rouler seul tout de suite", "Attendre 21 ans", "Passer l’examen pratique sans t’exercer"]),
    ("Je begeleider heeft zijn rijbewijs pas 5 jaar.", "Ton guide n’a son permis que depuis 5 ans.", "Een andere begeleider zoeken die al 8 jaar een rijbewijs heeft",
     "Chercher un autre guide qui a le permis depuis 8 ans", ["Gewoon met hem rijden", "Alleen ’s nachts met hem rijden", "Met hem rijden zonder L-teken"],
     ["Rouler simplement avec lui", "Rouler avec lui seulement la nuit", "Rouler avec lui sans signe L"]),
    ("Je rijdt met een voorlopig rijbewijs met begeleider.", "Tu roules avec un permis provisoire et un guide.", "Een L-teken achteraan op de auto kleven", "Coller un signe L à l’arrière de la voiture",
     ["Een A-teken vooraan kleven", "Niets kleven", "De gevarenlichten aanlaten"], ["Coller un signe A à l’avant", "Ne rien coller", "Laisser les feux de détresse allumés"]),
    ("Het is zaterdag 23 uur, je hebt een voorlopig rijbewijs en je begeleider is 22 jaar.", "Il est 23 h un samedi, tu as un permis provisoire et ton guide a 22 ans.",
     "Niet rijden tot 6 uur ’s morgens", "Ne pas rouler avant 6 h du matin", ["Rijden, met begeleider mag alles", "Rijden op de autosnelweg", "Rijden met de gevarenlichten aan"],
     ["Rouler, avec un guide tout est permis", "Rouler sur l’autoroute", "Rouler avec les feux de détresse"]),
    ("Je wil met je voorlopig rijbewijs met begeleider drie vrienden naar zee brengen.", "Tu veux conduire trois amis à la mer avec ton permis provisoire et ton guide.",
     "Dat mag niet: naast de begeleider mag er maar één andere passagier mee", "C’est interdit : en plus du guide, un seul autre passager",
     ["Dat mag, als iedereen een gordel heeft", "Dat mag, overdag", "Dat mag, als de begeleider rijdt op de autosnelweg"], ["C’est permis si tout le monde a une ceinture", "C’est permis en journée", "C’est permis si le guide conduit sur l’autoroute"]),
    ("Je theorie-examen is 4 jaar geleden en je hebt nog geen voorlopig rijbewijs.", "Ton examen théorique date de 4 ans et tu n’as pas encore de permis provisoire.",
     "Het theorie-examen opnieuw afleggen", "Repasser l’examen théorique", ["Meteen een voorlopig rijbewijs aanvragen", "Het praktisch examen afleggen", "Niets, het blijft geldig"],
     ["Demander tout de suite un permis provisoire", "Passer l’examen pratique", "Rien, il reste valable"]),
    ("Je rijbewijskaart vervalt over een maand.", "Ta carte de permis expire dans un mois.", "Bij de gemeente een nieuwe kaart aanvragen", "Demander une nouvelle carte à la commune",
     ["Opnieuw het theorie-examen afleggen", "Niets doen, het rijbewijs blijft geldig", "Naar de rijschool gaan"], ["Repasser l’examen théorique", "Ne rien faire, le permis reste valable", "Aller à l’auto-école"]),
]

permit = scen(PERMIT, (' Wat doe je?', ' Que fais-tu ?'), ('Theorie geldig 3 jaar; begeleider 8 jaar rijbewijs; L-teken; max. 1 passagier naast de begeleider; geen weekendnachten tussen 22 en 6 uur; kaart om de 10 jaar vernieuwen.', 'Théorie valable 3 ans ; guide avec 8 ans de permis ; signe L ; max. 1 passager en plus du guide ; pas les nuits de week-end de 22 h à 6 h ; carte à renouveler tous les 10 ans.'))


def score(R, lv):
    big = R.randrange(0, 3)
    small = R.randrange(0, 9)
    pts = 50 - big * 5 - small
    ok = pts >= 41
    a = L("%d op 50: geslaagd", "%d sur 50 : réussi") % pts if ok else L("%d op 50: niet geslaagd", "%d sur 50 : échoué") % pts
    w = [L("%d op 50: geslaagd", "%d sur 50 : réussi") % x if x >= 41 else L("%d op 50: niet geslaagd", "%d sur 50 : échoué") % x
         for x in dict.fromkeys([50 - big - small, 50 - big * 5, 50 - small, pts + 5, pts - 5]) if x != pts and 0 < x <= 50]
    R.shuffle(w)
    if len(w) < 3:
        return None
    return item(L("Je maakt op het theorie-examen %d gewone fouten en %d zware fouten. Wat is je score?", "À l’examen théorique, tu fais %d fautes ordinaires et %d fautes graves. Quel est ton score ?") % (small, big),
                a, w[:3], L("50 − %d × 1 − %d × 5 = %d. Je hebt minstens 41 nodig.", "50 − %d × 1 − %d × 5 = %d. Il faut au moins 41.") % (small, big, pts))


# ================================================================ alcohol, drugs en afleiding / alcool, drogues et distraction
A_QA = [
    ("Wat is het maximale alcoholgehalte voor een gewone bestuurder?", "Quel est le taux d’alcool maximal pour un conducteur ordinaire ?",
     "0,5 promille (0,22 mg per liter uitgeademde lucht)", "0,5 pour mille (0,22 mg par litre d’air expiré)",
     ["0,8 promille (0,35 mg per liter)", "0,2 promille (0,09 mg per liter)", "1,0 promille (0,44 mg per liter)"], ["0,8 pour mille (0,35 mg par litre)", "0,2 pour mille (0,09 mg par litre)", "1,0 pour mille (0,44 mg par litre)"],
     "De grens is 0,5 promille in het bloed of 0,22 mg per liter uitgeademde lucht.", "La limite est de 0,5 pour mille dans le sang ou 0,22 mg par litre d’air expiré."),
    ("Welke grens geldt voor professionele chauffeurs?", "Quelle limite s’applique aux chauffeurs professionnels ?",
     "0,2 promille", "0,2 pour mille", ["0,5 promille", "0,8 promille", "Geen enkele grens"], ["0,5 pour mille", "0,8 pour mille", "Aucune limite"],
     "Voor professionele chauffeurs (bus, taxi, vrachtwagen) is de grens 0,2 promille.", "Pour les chauffeurs professionnels (bus, taxi, camion), la limite est de 0,2 pour mille."),
    ("Hoe lang moet je minstens wachten met rijden bij een alcoholgehalte tussen 0,5 en 0,8 promille?", "Combien de temps ne peux-tu pas conduire avec un taux entre 0,5 et 0,8 pour mille ?",
     "3 uur", "3 heures", ["1 uur", "6 uur", "24 uur"], ["1 heure", "6 heures", "24 heures"],
     "Tussen 0,5 en 0,8 promille krijg je een rijverbod van 3 uur, vanaf 0,8 promille van minstens 6 uur.", "Entre 0,5 et 0,8 pour mille, interdiction de conduire de 3 heures ; dès 0,8, d’au moins 6 heures."),
    ("Wat helpt om sneller te ontnuchteren?", "Qu’est-ce qui aide à dessaouler plus vite ?",
     "Niets, alleen tijd", "Rien, seulement le temps", ["Koffie", "Een koude douche", "Veel water drinken"], ["Le café", "Une douche froide", "Boire beaucoup d’eau"],
     "Je lever breekt ongeveer 0,1 tot 0,15 promille per uur af. Koffie of water versnellen dat niet.", "Le foie élimine environ 0,1 à 0,15 pour mille par heure. Café ou eau n’y changent rien."),
    ("Mag je een gsm in je hand houden tijdens het rijden?", "Peux-tu tenir ton téléphone en main en conduisant ?",
     "Nee, ook niet als je stilstaat voor een rood licht", "Non, même à l’arrêt au feu rouge", ["Ja, om te bellen", "Ja, om de navigatie te bedienen", "Ja, bij file"],
     ["Oui, pour téléphoner", "Oui, pour régler la navigation", "Oui, dans un bouchon"],
     "Een gsm vasthouden tijdens het rijden is een overtreding van de derde graad, ook bij stilstand in het verkeer.", "Tenir son téléphone en conduisant est une infraction du troisième degré, même à l’arrêt dans la circulation."),
    ("Welke drugs worden bij een speekseltest opgespoord?", "Quelles drogues le test salivaire détecte-t-il ?",
     "Onder meer cannabis, cocaïne, amfetamine en XTC", "Entre autres le cannabis, la cocaïne, l’amphétamine et l’ecstasy",
     ["Alleen alcohol", "Alleen geneesmiddelen", "Alleen cafeïne"], ["Seulement l’alcool", "Seulement les médicaments", "Seulement la caféine"],
     "De speekseltest spoort cannabis, cocaïne, amfetamine, XTC en opiaten op. Voor drugs is er geen toegelaten grens.", "Le test salivaire détecte cannabis, cocaïne, amphétamines, ecstasy et opiacés. Pour les drogues, il n’y a pas de limite tolérée."),
    ("Wat doe je bij vermoeidheid tijdens een lange rit?", "Que fais-tu en cas de fatigue lors d’un long trajet ?",
     "Stoppen op een veilige plaats en rusten", "M’arrêter dans un endroit sûr et me reposer", ["Het raam openzetten en doorrijden", "De radio luider zetten", "Sneller rijden om eerder aan te komen"],
     ["Ouvrir la fenêtre et continuer", "Monter le son de la radio", "Rouler plus vite pour arriver plus tôt"],
     "Bij vermoeidheid helpt alleen rusten. Neem om de 2 uur een pauze.", "Contre la fatigue, seul le repos aide. Fais une pause toutes les 2 heures."),
    ("Wat is het risico van een geneesmiddel met een rood waarschuwingsetiket?", "Quel est le risque d’un médicament avec un pictogramme d’avertissement ?",
     "Het kan je rijvaardigheid verminderen", "Il peut diminuer ta capacité de conduire", ["Geen enkel", "Het maakt je alerter", "Alleen voor fietsers"], ["Aucun", "Il te rend plus alerte", "Seulement pour les cyclistes"],
     "Lees de bijsluiter. Sommige geneesmiddelen maken je slaperig of trager.", "Lis la notice. Certains médicaments rendent somnolent ou plus lent."),
    ("Wat is een alcoholslot?", "Qu’est-ce qu’un éthylotest antidémarrage ?",
     "Een toestel dat de motor pas laat starten na een geslaagde ademtest", "Un appareil qui ne laisse démarrer le moteur qu’après un test d’haleine réussi",
     ["Een slot op de drankkast", "Een boete voor alcohol", "Een cursus over alcohol"], ["Un cadenas sur le bar", "Une amende pour l’alcool", "Un cours sur l’alcool"],
     "Vanaf 1,8 promille legt de rechter in principe een alcoholslot op.", "À partir de 1,8 pour mille, le juge impose en principe un éthylotest antidémarrage."),
]
A_TF = [
    ("de algemene alcoholgrens is [0,5|0,2|0,8|1,0] promille", "la limite d’alcool générale est de [0,5|0,2|0,8|1,0] pour mille"),
    ("voor professionele chauffeurs is de grens [0,2|0,5|0,8|0] promille", "pour les chauffeurs professionnels, la limite est de [0,2|0,5|0,8|0] pour mille"),
    ("0,5 promille in het bloed komt overeen met [0,22|0,5|0,05|2,2] mg per liter uitgeademde lucht", "0,5 pour mille dans le sang correspond à [0,22|0,5|0,05|2,2] mg par litre d’air expiré"),
    ("tussen 0,5 en 0,8 promille krijg je een rijverbod van [3 uur|1 uur|24 uur|8 dagen]", "entre 0,5 et 0,8 pour mille, l’interdiction de conduire dure [3 heures|1 heure|24 heures|8 jours]"),
    ("vanaf 0,8 promille krijg je een rijverbod van minstens [6 uur|1 uur|3 uur|30 minuten]", "dès 0,8 pour mille, l’interdiction de conduire dure au moins [6 heures|1 heure|3 heures|30 minutes]"),
    ("alcohol verdwijnt uit je bloed alleen door [tijd|koffie|water|een koude douche]", "l’alcool ne quitte le sang qu’avec [le temps|le café|l’eau|une douche froide]"),
    ("een gsm vasthouden tijdens het rijden is een overtreding van de [derde|eerste|tweede|vierde] graad", "tenir son téléphone en conduisant est une infraction du [troisième|premier|deuxième|quatrième] degré"),
    ("bij vermoeidheid neem je om de [2 uur|6 uur|10 uur|15 minuten] een pauze", "en cas de fatigue, on fait une pause toutes les [2 heures|6 heures|10 heures|15 minutes]"),
    ("voor drugs achter het stuur is er [geen toegelaten grens|een grens van 0,5|een grens van 0,2|geen controle]", "pour les drogues au volant, il n’y a [aucune limite tolérée|qu’une limite de 0,5|qu’une limite de 0,2|aucun contrôle]"),
    ("vanaf [1,8|0,5|0,8|1,0] promille legt de rechter in principe een alcoholslot op", "dès [1,8|0,5|0,8|1,0] pour mille, le juge impose en principe un éthylotest antidémarrage"),
]


def bac(R, lv):
    prom = R.choice([0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.2, 1.5, 1.9, 0.25, 0.15])
    pro = R.random() < 0.25
    if prom == 0.5 or prom == 0.8:
        return None
    who = L("Je bent taxichauffeur", "Tu es chauffeur de taxi") if pro else L("Je bent een gewone bestuurder", "Tu es un conducteur ordinaire")
    if pro:
        a = L("Te veel: de grens is 0,2 promille", "Trop : la limite est de 0,2 pour mille") if prom > 0.2 else L("Toegelaten, maar je reageert al trager", "Permis, mais tu réagis déjà plus lentement")
    elif prom < 0.5:
        a = L("Toegelaten, maar je reageert al trager", "Permis, mais tu réagis déjà plus lentement")
    elif prom < 0.8:
        a = L("Strafbaar, rijverbod van 3 uur", "Punissable, interdiction de conduire de 3 heures")
    elif prom < 1.8:
        a = L("Strafbaar, rijverbod van minstens 6 uur", "Punissable, interdiction de conduire d’au moins 6 heures")
    else:
        a = L("Strafbaar, en in principe een alcoholslot", "Punissable, et en principe un éthylotest antidémarrage")
    opts = [L("Toegelaten, maar je reageert al trager", "Permis, mais tu réagis déjà plus lentement"), L("Strafbaar, rijverbod van 3 uur", "Punissable, interdiction de conduire de 3 heures"),
            L("Strafbaar, rijverbod van minstens 6 uur", "Punissable, interdiction de conduire d’au moins 6 heures"), L("Strafbaar, en in principe een alcoholslot", "Punissable, et en principe un éthylotest antidémarrage"),
            L("Te veel: de grens is 0,2 promille", "Trop : la limite est de 0,2 pour mille")]
    w = pick3(R, opts, a)
    return item(L("%s. De ademtest wijst %s promille aan. Wat geldt?", "%s. L’éthylotest indique %s pour mille. Que se passe-t-il ?") % (who, num(prom)), a, w,
                L("Grens 0,5 promille (beroeps 0,2). 0,5–0,8: rijverbod 3 uur; vanaf 0,8: minstens 6 uur; vanaf 1,8: in principe alcoholslot.",
                  "Limite 0,5 pour mille (professionnels 0,2). 0,5–0,8 : interdiction 3 heures ; dès 0,8 : au moins 6 heures ; dès 1,8 : en principe éthylotest antidémarrage."))


def sober(R, lv):
    p = R.choice([0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.2, 1.4, 1.5])
    r = 0.15
    h = (p - 0.5) / r
    hours = int(h) + (1 if h > int(h) else 0)
    a = L("Ongeveer %d uur", "Environ %d heures") % hours
    w = [x for x in dict.fromkeys(L("Ongeveer %d uur", "Environ %d heures") % z for z in [max(1, hours - 1), hours + 1, hours + 3, max(1, round(p / r)), 1]) if x != a]
    R.shuffle(w)
    if len(w) < 3:
        return None
    return item(L("Je hebt %s promille. Je lichaam breekt ongeveer 0,15 promille per uur af. Na hoeveel uur zit je onder 0,5 promille?",
                  "Tu as %s pour mille. Ton corps élimine environ 0,15 pour mille par heure. Après combien d’heures es-tu sous 0,5 pour mille ?") % num(p),
                a, w[:3], L("(%s − 0,5) ÷ 0,15 = %s uur, dus ongeveer %d uur. Koffie of water versnellen dit niet.", "(%s − 0,5) ÷ 0,15 = %s heures, donc environ %d heures. Café ou eau n’y changent rien.") % (num(p), num(h), hours))


DIST = [
    ("Je navigatie geeft een nieuwe route en je wil het adres veranderen.", "Ton GPS propose un nouvel itinéraire et tu veux changer l’adresse.",
     "Eerst veilig stoppen en dan het adres ingeven", "D’abord m’arrêter en sécurité, puis entrer l’adresse",
     ["Het adres ingeven terwijl ik rijd", "Het adres ingeven bij het volgende rode licht", "Met één hand sturen en typen"], ["Entrer l’adresse en roulant", "Entrer l’adresse au prochain feu rouge", "Conduire d’une main et taper"]),
    ("Je gsm rinkelt en hij ligt in je tas.", "Ton téléphone sonne et il est dans ton sac.", "Laten rinkelen en later terugbellen", "Le laisser sonner et rappeler plus tard",
     ["Al rijdend in de tas zoeken", "Hem aan het rode licht opnemen", "Hem op mijn schoot leggen en opnemen"], ["Fouiller dans le sac en roulant", "Décrocher au feu rouge", "Le poser sur mes genoux et décrocher"]),
    ("Je wordt moe en je ogen vallen dicht na 2 uur rijden.", "Tu es fatigué et tes yeux se ferment après 2 heures de route.", "Op een veilige plaats stoppen en rusten", "M’arrêter dans un endroit sûr et me reposer",
     ["Het raam openzetten en doorrijden", "De radio luider zetten", "Een koffie drinken tijdens het rijden"], ["Ouvrir la fenêtre et continuer", "Monter le son de la radio", "Boire un café en roulant"]),
    ("Je hebt een geneesmiddel genomen dat slaperig kan maken.", "Tu as pris un médicament qui peut rendre somnolent.", "Niet rijden zolang het effect duurt", "Ne pas conduire tant que l’effet dure",
     ["Rijden, geneesmiddelen zijn geen probleem", "Alleen trager rijden", "Rijden met het raam open"], ["Conduire, les médicaments ne posent pas de problème", "Rouler simplement plus lentement", "Conduire avec la fenêtre ouverte"]),
    ("Vrienden bieden je een laatste glas aan voor je naar huis rijdt.", "Des amis t’offrent un dernier verre avant que tu rentres en voiture.",
     "Weigeren of een andere manier zoeken om naar huis te gaan", "Refuser ou trouver un autre moyen de rentrer",
     ["Het glas drinken en een koffie nemen", "Het glas drinken en trager rijden", "Het glas drinken, één glas kan altijd"], ["Boire le verre et prendre un café", "Boire le verre et rouler plus lentement", "Boire le verre, un verre ça va toujours"]),
    ("Je staat voor een rood licht en je wil een bericht lezen.", "Tu es arrêté au feu rouge et tu veux lire un message.", "Wachten tot ik ergens geparkeerd sta", "Attendre d’être garé",
     ["Snel lezen, ik sta toch stil", "Lezen en antwoorden met één hand", "Het bericht laten voorlezen door de gsm in mijn hand"], ["Lire vite, je suis à l’arrêt", "Lire et répondre d’une main", "Faire lire le message par le téléphone en main"]),
    ("Een passagier wil je iets laten zien op zijn gsm.", "Un passager veut te montrer quelque chose sur son téléphone.", "Mijn ogen op de weg houden en het later bekijken", "Garder les yeux sur la route et regarder plus tard",
     ["Even kijken, het duurt maar een seconde", "De gsm vastnemen om beter te zien", "Vertragen tot 50 km/u en kijken op de autosnelweg"], ["Regarder, ça ne dure qu’une seconde", "Prendre le téléphone pour mieux voir", "Ralentir à 50 km/h et regarder sur l’autoroute"]),
]

distraction = scen(DIST, (' Wat doe je?', ' Que fais-tu ?'), ('Een seconde niet kijken bij 90 km/u is 25 meter blind rijden. Gsm, vermoeidheid, alcohol en geneesmiddelen vergroten het risico.', 'Une seconde sans regarder à 90 km/h, c’est 25 mètres à l’aveugle. Téléphone, fatigue, alcool et médicaments augmentent le risque.'))


def blind(R, lv):
    v = R.choice(range(30, 135, 10))
    t = R.choice([1, 2, 3, 4, 5])
    d = v / 3.6 * t
    a = L("Ongeveer %s meter", "Environ %s mètres") % num(d, 0)
    w = [x for x in dict.fromkeys(L("Ongeveer %s meter", "Environ %s mètres") % num(z, 0) for z in [v / 3.6, d * 2, v * t, d / 2]) if x != a]
    R.shuffle(w)
    act = R.choice(L(["een bericht te lezen", "naar de radio te kijken", "iets op te rapen", "naar de navigatie te kijken"],
                     ["lire un message", "regarder la radio", "ramasser quelque chose", "regarder le GPS"]))
    return item(L("Je rijdt %d km/u en kijkt %d seconden weg om %s. Hoeveel meter rijd je blind?", "Tu roules à %d km/h et tu quittes la route des yeux %d secondes pour %s. Combien de mètres parcours-tu à l’aveugle ?") % (v, t, act),
                a, w[:3], "%d ÷ 3,6 × %d = %s m." % (v, t, num(d, 0)))


# ================================================================ veiligheid en verlichting / sécurité et éclairage
VL_QA = [
    ("Wie moet een gordel dragen?", "Qui doit porter la ceinture ?",
     "Iedereen in de auto, vooraan en achteraan", "Tout le monde dans la voiture, à l’avant et à l’arrière", ["Alleen de bestuurder", "Alleen wie vooraan zit", "Alleen op de autosnelweg"],
     ["Seulement le conducteur", "Seulement les passagers avant", "Seulement sur l’autoroute"],
     "Iedereen draagt de gordel, voor- en achteraan.", "Tout le monde porte la ceinture, à l’avant comme à l’arrière."),
    ("Wanneer moet een kind in een kinderzitje?", "Quand un enfant doit-il être dans un siège enfant ?",
     "Zolang het kleiner is dan 1,35 meter", "Tant qu’il mesure moins de 1,35 mètre", ["Tot 6 jaar", "Tot 1 meter", "Tot 18 kg, ongeacht de lengte"], ["Jusqu’à 6 ans", "Jusqu’à 1 mètre", "Jusqu’à 18 kg, quelle que soit la taille"],
     "Kinderen kleiner dan 1,35 m zitten in een aangepast kinderbeveiligingssysteem.", "Les enfants de moins de 1,35 m voyagent dans un dispositif de retenue adapté."),
    ("Mag een kind in een naar achter gericht zitje vooraan als de airbag aan staat?", "Un enfant dans un siège dos à la route peut-il être à l’avant si l’airbag est actif ?",
     "Nee, de airbag moet uitgeschakeld zijn", "Non, l’airbag doit être désactivé", ["Ja, altijd", "Ja, als het kind slaapt", "Ja, voor korte ritten"], ["Oui, toujours", "Oui, si l’enfant dort", "Oui, pour de courts trajets"],
     "Een naar achter gericht zitje vooraan mag alleen als de frontale airbag uitgeschakeld is.", "Un siège dos à la route à l’avant n’est permis que si l’airbag frontal est désactivé."),
    ("Wanneer zet je het mistachterlicht aan?", "Quand allumes-tu le feu brouillard arrière ?",
     "Als het zicht door mist of sneeuw minder dan 100 meter is", "Quand la visibilité est inférieure à 100 mètres à cause du brouillard ou de la neige",
     ["Bij elke regenbui", "’s Nachts", "Als je wil opvallen"], ["À chaque averse", "La nuit", "Pour te faire remarquer"],
     "Het mistachterlicht mag alleen bij zicht onder 100 m door mist of sneeuw (of hevige regen). Daarna weer uit.", "Le feu brouillard arrière ne s’allume qu’avec une visibilité inférieure à 100 m (brouillard, neige ou forte pluie). Ensuite on l’éteint."),
    ("Wanneer schakel je over van grootlicht naar dimlicht?", "Quand passes-tu des feux de route aux feux de croisement ?",
     "Als je een tegenligger kruist of een voorligger volgt", "Quand tu croises un véhicule ou en suis un", ["Nooit", "Alleen in de stad", "Alleen bij mist"], ["Jamais", "Seulement en ville", "Seulement par brouillard"],
     "Grootlicht verblindt. Dim tijdig voor tegenliggers en voorliggers.", "Les feux de route éblouissent. Passe à temps en feux de croisement pour les véhicules en face et devant."),
    ("Wat is de minimale profieldiepte van je banden?", "Quelle est la profondeur minimale des sculptures de tes pneus ?",
     "1,6 millimeter", "1,6 millimètre", ["0,5 millimeter", "3 millimeter", "1 centimeter"], ["0,5 millimètre", "3 millimètres", "1 centimètre"],
     "De wettelijke minimale profieldiepte is 1,6 mm. Voor winterbanden wordt 4 mm aangeraden.", "La profondeur minimale légale est de 1,6 mm. Pour les pneus hiver, 4 mm sont conseillés."),
    ("Wanneer moet een nieuwe auto voor het eerst naar de technische keuring?", "Quand une voiture neuve doit-elle passer pour la première fois au contrôle technique ?",
     "Na 4 jaar", "Après 4 ans", ["Na 1 jaar", "Na 10 jaar", "Nooit"], ["Après 1 an", "Après 10 ans", "Jamais"],
     "Een nieuwe personenauto gaat na 4 jaar voor het eerst naar de keuring en daarna in principe elk jaar.", "Une voiture neuve passe au contrôle technique après 4 ans, puis en principe chaque année."),
    ("Welke lichten gebruik je overdag in een tunnel?", "Quels feux utilises-tu en journée dans un tunnel ?",
     "Dimlichten", "Les feux de croisement", ["Geen lichten", "Mistachterlicht", "Grootlicht"], ["Aucun feu", "Le feu brouillard arrière", "Les feux de route"],
     "In een tunnel rijd je altijd met dimlichten.", "Dans un tunnel, on roule toujours en feux de croisement."),
    ("Wat moet er verplicht in je auto aanwezig zijn?", "Que doit-il obligatoirement y avoir dans ta voiture ?",
     "Een gevarendriehoek, een fluohesje, een verbanddoos en een brandblusser", "Un triangle, un gilet fluorescent, une trousse de secours et un extincteur",
     ["Alleen een reservewiel", "Een kaart van België", "Sneeuwkettingen"], ["Seulement une roue de secours", "Une carte de Belgique", "Des chaînes à neige"],
     "In een Belgische personenauto zijn een gevarendriehoek, fluohesje, verbanddoos en brandblusser verplicht.", "Dans une voiture belge, triangle, gilet fluorescent, trousse de secours et extincteur sont obligatoires."),
    ("Wat doe je met de hoofdsteun?", "Comment règles-tu l’appui-tête ?",
     "De bovenkant ter hoogte van de bovenkant van je hoofd zetten", "Mettre le haut au niveau du sommet de ta tête", ["Zo laag mogelijk zetten", "Wegnemen", "Ter hoogte van je nek zetten"],
     ["Le mettre le plus bas possible", "L’enlever", "Le mettre au niveau de la nuque"],
     "Een goed afgestelde hoofdsteun beschermt tegen een whiplash.", "Un appui-tête bien réglé protège contre le coup du lapin."),
]
VL_TF = [
    ("iedereen in de auto draagt [de gordel|een helm|een fluohesje|niets], vooraan en achteraan", "tout le monde dans la voiture porte [la ceinture|un casque|un gilet|rien], à l’avant et à l’arrière"),
    ("een kind kleiner dan [1,35 m|1 m|1,10 m|1,50 m] zit in een kinderzitje", "un enfant de moins de [1,35 m|1 m|1,10 m|1,50 m] voyage dans un siège enfant"),
    ("een naar achter gericht zitje vooraan mag alleen als de [airbag uitgeschakeld|radio uit|motor warm|zetel achteruit] is",
     "un siège dos à la route à l’avant n’est permis que si [l’airbag est désactivé|la radio est éteinte|le moteur est chaud|le siège est reculé]"),
    ("het mistachterlicht mag bij zicht onder [100 m|300 m|500 m|1 km]", "le feu brouillard arrière s’allume si la visibilité est inférieure à [100 m|300 m|500 m|1 km]"),
    ("de minimale profieldiepte van banden is [1,6 mm|0,5 mm|3 mm|1 cm]", "la profondeur minimale des pneus est de [1,6 mm|0,5 mm|3 mm|1 cm]"),
    ("een nieuwe auto gaat voor het eerst naar de keuring na [4 jaar|1 jaar|10 jaar|6 maanden]", "une voiture neuve passe au contrôle technique pour la première fois après [4 ans|1 an|10 ans|6 mois]"),
    ("in een tunnel rijd je met [dimlichten|grootlicht|parkeerlichten|mistachterlicht]", "dans un tunnel, on roule en [feux de croisement|feux de route|feux de position|feu brouillard arrière]"),
    ("een [brandblusser|reservewiel|sneeuwketting|regenjas] is verplicht in een Belgische auto", "[un extincteur|une roue de secours|une chaîne à neige|un imperméable] est obligatoire dans une voiture belge"),
    ("voor tegenliggers schakel je over op [dimlicht|grootlicht|mistachterlicht|richtingaanwijzers]", "pour les véhicules en face, on passe en [feux de croisement|feux de route|feu brouillard arrière|clignotants]"),
    ("een goede hoofdsteun beschermt tegen een [whiplash|lekke band|boete|brand]", "un bon appui-tête protège contre [le coup du lapin|une crevaison|une amende|un incendie]"),
]

LIGHT = [("Het is donker op een landweg zonder verlichting en er komt niemand.", "Il fait nuit sur une route de campagne non éclairée et personne n’arrive.", "Grootlicht", "Les feux de route"),
         ("Het is donker en er komt een tegenligger aan.", "Il fait nuit et un véhicule arrive en face.", "Dimlichten", "Les feux de croisement"),
         ("Er hangt dichte mist en je ziet nog 60 meter ver.", "Il y a un brouillard épais et tu vois à 60 mètres.", "Dimlichten en mistachterlicht", "Les feux de croisement et le feu brouillard arrière"),
         ("De mist trekt op en je ziet weer 300 meter ver.", "Le brouillard se lève et tu vois de nouveau à 300 mètres.", "Dimlichten, mistachterlicht uit", "Les feux de croisement, feu brouillard arrière éteint"),
         ("Je rijdt overdag een tunnel in.", "Tu entres dans un tunnel en journée.", "Dimlichten", "Les feux de croisement"),
         ("Je staat stil met pech op de rijbaan.", "Tu es en panne immobilisé sur la chaussée.", "Gevarenlichten", "Les feux de détresse"),
         ("Je parkeert ’s nachts op een onverlichte weg buiten de bebouwde kom.", "Tu stationnes la nuit sur une route non éclairée hors agglomération.", "Parkeerlichten", "Les feux de stationnement")]


def lights(R, lv):
    rows = pairs(LIGHT)
    s, a = R.choice(rows)
    w = pick3(R, [x for _, x in rows if a not in x and x not in a], a)
    return item(s + L(" Welke lichten gebruik je?", " Quels feux utilises-tu ?"), a, w,
                L("Grootlicht alleen als je niemand verblindt; dimlichten voor tegen- en voorliggers en in tunnels; mistachterlicht alleen onder 100 m zicht.",
                  "Feux de route seulement sans éblouir ; feux de croisement face aux autres et dans les tunnels ; feu brouillard arrière seulement sous 100 m de visibilité."))


KIDS = [(0.75, 9), (0.9, 13), (1.05, 17), (1.2, 22), (1.3, 27), (1.34, 30), (1.38, 32), (1.45, 36), (1.25, 25), (1.40, 34)]


def child(R, lv):
    h, kg = R.choice(KIDS)
    age = R.choice([2, 4, 6, 8, 10, 11, 12])
    if h < 1.35:
        a = L("Ja, het kind is kleiner dan 1,35 m", "Oui, l’enfant mesure moins de 1,35 m")
    else:
        a = L("Nee, de gordel volstaat", "Non, la ceinture suffit")
    w = [L("Nee, de gordel volstaat", "Non, la ceinture suffit") if h < 1.35 else L("Ja, het kind is kleiner dan 1,35 m", "Oui, l’enfant mesure moins de 1,35 m"),
         L("Alleen voor ritten op de autosnelweg", "Seulement pour les trajets sur autoroute"), L("Alleen als het kind vooraan zit", "Seulement si l’enfant est à l’avant")]
    return item(L("Een kind van %d jaar is %s m groot en weegt %d kg. Moet het in een kinderzitje?", "Un enfant de %d ans mesure %s m et pèse %d kg. Doit-il voyager dans un siège enfant ?") % (age, num(h), kg),
                a, w, L("Wat telt is de lengte: onder 1,35 m een aangepast kinderzitje.", "C’est la taille qui compte : sous 1,35 m, un siège enfant adapté."))


# ================================================================ pech en ongeval / panne et accident
P_QA = [
    ("Op welke afstand plaats je de gevarendriehoek op een gewone weg?", "À quelle distance places-tu le triangle sur une route ordinaire ?",
     "Minstens 30 meter achter de auto", "Au moins 30 mètres derrière la voiture", ["5 meter", "Vlak achter de auto", "1 kilometer"], ["5 mètres", "Juste derrière la voiture", "1 kilomètre"],
     "Op een gewone weg plaats je de driehoek minstens 30 m achter het voertuig, op de autosnelweg minstens 100 m.", "Sur une route ordinaire, le triangle se place à au moins 30 m, sur l’autoroute à au moins 100 m."),
    ("Op welke afstand plaats je de gevarendriehoek op de autosnelweg?", "À quelle distance places-tu le triangle sur l’autoroute ?",
     "Minstens 100 meter", "Au moins 100 mètres", ["Minstens 30 meter", "Minstens 10 meter", "Je plaatst er geen"], ["Au moins 30 mètres", "Au moins 10 mètres", "On n’en place pas"],
     "Op de autosnelweg is dat minstens 100 m, en de driehoek moet zichtbaar zijn op 50 m.", "Sur l’autoroute, au moins 100 m, et le triangle doit être visible à 50 m."),
    ("Welk nummer bel je voor de ziekenwagen of de brandweer?", "Quel numéro appelles-tu pour l’ambulance ou les pompiers ?",
     "112", "112", ["101", "100 101", "911"], ["101", "100 101", "911"],
     "112 is het Europese noodnummer voor ziekenwagen en brandweer. 101 is de politie.", "Le 112 est le numéro d’urgence européen pour l’ambulance et les pompiers. Le 101 est la police."),
    ("Welk nummer bel je voor de politie?", "Quel numéro appelles-tu pour la police ?",
     "101", "101", ["112 alleen", "100", "911"], ["112 seulement", "100", "911"],
     "De politie bereik je op 101 (112 werkt ook).", "La police se joint au 101 (le 112 fonctionne aussi)."),
    ("Wat doe je eerst bij een ongeval?", "Que fais-tu en premier lors d’un accident ?",
     "De plaats beveiligen: gevarenlichten aan, fluohesje aan, driehoek plaatsen", "Sécuriser les lieux : feux de détresse, gilet, triangle",
     ["De gewonden meteen verplaatsen", "Foto’s maken voor de verzekering", "Doorrijden"], ["Déplacer tout de suite les blessés", "Prendre des photos pour l’assurance", "Partir"],
     "Eerst beveiligen, dan de hulpdiensten verwittigen (112) en dan de gewonden helpen.", "D’abord sécuriser, puis prévenir les secours (112), puis aider les blessés."),
    ("Wat vul je in na een ongeval met alleen materiële schade?", "Que remplis-tu après un accident avec seulement des dégâts matériels ?",
     "Een Europees aanrijdingsformulier", "Un constat européen d’accident", ["Een belastingaangifte", "Niets", "Een proces-verbaal zelf"], ["Une déclaration d’impôts", "Rien", "Un procès-verbal soi-même"],
     "Met het Europees aanrijdingsformulier noteren beide bestuurders wat er gebeurd is.", "Avec le constat européen, les deux conducteurs notent ce qui s’est passé."),
    ("Mag je doorrijden na een ongeval waarbij je betrokken bent?", "Peux-tu partir après un accident dans lequel tu es impliqué ?",
     "Nee, dat is vluchtmisdrijf", "Non, c’est un délit de fuite", ["Ja, als het je schuld niet is", "Ja, als er geen getuigen zijn", "Ja, ’s nachts"],
     ["Oui, si ce n’est pas ta faute", "Oui, s’il n’y a pas de témoins", "Oui, la nuit"],
     "Wie doorrijdt na een ongeval, pleegt vluchtmisdrijf. Dat wordt zwaar bestraft.", "Partir après un accident est un délit de fuite, lourdement puni."),
    ("Hoeveel borstcompressies en beademingen geef je bij reanimatie?", "Combien de compressions et d’insufflations donnes-tu lors d’une réanimation ?",
     "30 borstcompressies en 2 beademingen", "30 compressions et 2 insufflations", ["15 compressies en 2 beademingen", "5 compressies en 1 beademing", "100 compressies en 10 beademingen"],
     ["15 compressions et 2 insufflations", "5 compressions et 1 insufflation", "100 compressions et 10 insufflations"],
     "Reanimatie: 30 compressies, 2 beademingen, aan 100 tot 120 compressies per minuut. Gebruik een AED als die er is.", "Réanimation : 30 compressions, 2 insufflations, à 100–120 compressions par minute. Utilise un DEA s’il y en a un."),
    ("Wanneer verplaats je een gewonde?", "Quand déplaces-tu un blessé ?",
     "Alleen als hij in direct gevaar is, zoals bij brand", "Seulement s’il est en danger immédiat, comme en cas d’incendie", ["Altijd zo snel mogelijk", "Nooit, ook niet bij brand", "Als hij het vraagt"],
     ["Toujours le plus vite possible", "Jamais, même en cas d’incendie", "S’il le demande"],
     "Verplaats een gewonde niet, tenzij er direct gevaar is. Je kan zijn letsel verergeren.", "Ne déplace pas un blessé, sauf danger immédiat. Tu pourrais aggraver ses blessures."),
    ("Neem je de helm van een gewonde motorrijder af?", "Enlèves-tu le casque d’un motard blessé ?",
     "Nee, behalve als hij niet ademt en je moet reanimeren", "Non, sauf s’il ne respire pas et qu’il faut le réanimer", ["Ja, altijd", "Ja, als hij het koud heeft", "Ja, om hem te herkennen"],
     ["Oui, toujours", "Oui, s’il a froid", "Oui, pour le reconnaître"],
     "Een helm afnemen kan de nek verwonden. Doe het alleen als het nodig is om te reanimeren.", "Enlever un casque peut blesser la nuque. On ne le fait que pour réanimer."),
]
P_TF = [
    ("op een gewone weg plaats je de driehoek minstens [30 m|5 m|100 m|1 km] achter de auto", "sur une route ordinaire, le triangle se place au moins [30 m|5 m|100 m|1 km] derrière la voiture"),
    ("op de autosnelweg plaats je de driehoek minstens [100 m|30 m|10 m|5 m] achter de auto", "sur l’autoroute, le triangle se place au moins [100 m|30 m|10 m|5 m] derrière la voiture"),
    ("het Europese noodnummer is [112|101|911|100 100]", "le numéro d’urgence européen est le [112|101|911|100 100]"),
    ("de politie bereik je op [101|112 niet|911|100]", "la police se joint au [101|911|100|17]"),
    ("bij een ongeval [beveilig je eerst de plaats|maak je eerst foto’s|verplaats je eerst de gewonden|rij je eerst door]",
     "lors d’un accident, on [sécurise d’abord les lieux|prend d’abord des photos|déplace d’abord les blessés|part d’abord]"),
    ("bij materiële schade vul je een [Europees aanrijdingsformulier|belastingaangifte|rijbewijsaanvraag|keuringsattest] in",
     "en cas de dégâts matériels, on remplit [un constat européen d’accident|une déclaration d’impôts|une demande de permis|un certificat de contrôle]"),
    ("doorrijden na een ongeval is [vluchtmisdrijf|toegelaten|een gewone fout|verplicht]", "partir après un accident est [un délit de fuite|un droit|une faute légère|une obligation]"),
    ("bij reanimatie geef je 30 compressies en [2|5|10|15] beademingen", "lors d’une réanimation, on donne 30 compressions et [2|5|10|15] insufflations"),
    ("een gewonde verplaats je alleen bij [direct gevaar|elke verwonding|regen|drukte]", "on ne déplace un blessé qu’en cas de [danger immédiat|blessure légère|pluie|foule]"),
    ("een AED is een toestel om [het hart te herstarten|de band op te pompen|de motor te starten|alcohol te meten]",
     "un DEA est un appareil pour [relancer le cœur|gonfler un pneu|démarrer le moteur|mesurer l’alcool]"),
]
P_TF[3] = ("de politie bereik je op [101|100|911|17]", "la police se joint au [101|100|911|17]")

ACC = [
    ("Je auto valt stil op een gewone weg buiten de bebouwde kom.", "Ta voiture tombe en panne sur une route ordinaire hors agglomération.",
     "Gevarenlichten aan, fluohesje aan, driehoek op minstens 30 m", "Feux de détresse, gilet, triangle à au moins 30 m",
     ["Driehoek vlak achter de auto zetten", "In de auto blijven zitten zonder lichten", "Driehoek op 5 m en geen fluohesje"], ["Mettre le triangle juste derrière la voiture", "Rester dans la voiture sans feux", "Triangle à 5 m et pas de gilet"]),
    ("Je auto valt stil op de autosnelweg.", "Ta voiture tombe en panne sur l’autoroute.", "Op de pechstrook, fluohesje aan, achter de vangrail, driehoek op minstens 100 m",
     "Sur la bande d’arrêt d’urgence, gilet, derrière la glissière, triangle à au moins 100 m",
     ["In de auto blijven zitten met de gordel aan", "Driehoek op 30 m en naast de auto wachten", "Op de rijstrook blijven staan en het verkeer omleiden"],
     ["Rester dans la voiture ceinture bouclée", "Triangle à 30 m et attendre à côté de la voiture", "Rester sur la bande et dévier la circulation"]),
    ("Je komt als eerste bij een ongeval met een gewonde.", "Tu arrives le premier sur un accident avec un blessé.", "Beveiligen, 112 bellen en dan de gewonde helpen", "Sécuriser, appeler le 112 puis aider le blessé",
     ["De gewonde meteen uit de auto trekken", "Eerst foto’s maken voor de verzekering", "Doorrijden, er komen wel anderen"], ["Sortir tout de suite le blessé de la voiture", "Prendre d’abord des photos pour l’assurance", "Continuer, d’autres viendront"]),
    ("Een gewonde ademt niet meer.", "Un blessé ne respire plus.", "112 bellen en reanimeren: 30 compressies, 2 beademingen", "Appeler le 112 et réanimer : 30 compressions, 2 insufflations",
     ["Hem water geven", "Hem in stabiele zijligging leggen en weggaan", "Wachten tot de ziekenwagen er is zonder iets te doen"], ["Lui donner de l’eau", "Le mettre en position latérale et partir", "Attendre l’ambulance sans rien faire"]),
    ("Na een klein ongeval zonder gewonden staan de auto’s midden op de weg.", "Après un petit accident sans blessés, les voitures sont au milieu de la route.",
     "Foto’s maken, de auto’s aan de kant zetten en een aanrijdingsformulier invullen", "Prendre des photos, dégager les voitures et remplir un constat",
     ["De auto’s laten staan tot de politie komt, ook bij file", "Wegrijden zonder iets te noteren", "Ruzie maken over wie schuld heeft"], ["Laisser les voitures jusqu’à l’arrivée de la police, même en bouchon", "Partir sans rien noter", "Se disputer pour savoir qui est fautif"]),
    ("Na een ongeval brandt een auto en ligt er een gewonde naast.", "Après un accident, une voiture brûle et un blessé est à côté.",
     "De gewonde voorzichtig weg van het gevaar brengen", "Éloigner prudemment le blessé du danger",
     ["De gewonde niet aanraken, zelfs niet bij brand", "Eerst de brand met water blussen", "Eerst het aanrijdingsformulier invullen"], ["Ne pas toucher le blessé, même en cas d’incendie", "Éteindre d’abord le feu avec de l’eau", "Remplir d’abord le constat"]),
    ("Je raakt een geparkeerde auto en de eigenaar is er niet.", "Tu touches une voiture garée et le propriétaire n’est pas là.",
     "Een briefje met je gegevens achterlaten of de politie verwittigen", "Laisser un mot avec tes coordonnées ou prévenir la police",
     ["Doorrijden, niemand heeft het gezien", "Alleen een foto maken en vertrekken", "Wachten tot morgen"], ["Partir, personne n’a vu", "Prendre seulement une photo et partir", "Attendre jusqu’à demain"]),
]

accident = scen(ACC, (' Wat doe je?', ' Que fais-tu ?'), ('Volgorde: beveiligen, verwittigen (112), verzorgen. Driehoek op 30 m, op de autosnelweg 100 m. Doorrijden is vluchtmisdrijf.', 'Ordre : sécuriser, alerter (112), secourir. Triangle à 30 m, sur l’autoroute à 100 m. Partir est un délit de fuite.'))


def triangle(R, lv):
    mw = R.random() < 0.4
    need = 100 if mw else 30
    x = R.choice([10, 20, 25, 40, 50, 60, 80, 120, 150])
    ok = x >= need
    a = L("Ja", "Oui") if ok else L("Nee, te dichtbij", "Non, trop près")
    w = [L("Nee, te dichtbij", "Non, trop près") if ok else L("Ja", "Oui"), L("Een driehoek is niet nodig", "Un triangle n’est pas nécessaire"), L("Alleen ’s nachts", "Seulement la nuit")]
    return item(L("Je hebt pech %s en plaatst de gevarendriehoek %d m achter je auto. Is dat genoeg?", "Tu es en panne %s et tu places le triangle à %d m derrière ta voiture. Est-ce suffisant ?") %
                ((L("op de autosnelweg", "sur l’autoroute") if mw else L("op een gewone weg", "sur une route ordinaire")), x),
                a, w, L("Minstens 30 m op een gewone weg, minstens 100 m op de autosnelweg.", "Au moins 30 m sur une route ordinaire, au moins 100 m sur l’autoroute."))


def deg_pick(R, lv):
    d = R.choice([1, 2, 3])
    good = [x for x in OFF if x[2] == d]
    bad = [x for x in OFF if x[2] != d]
    g = R.choice(good)
    ws = R.sample(bad, 3)
    nm = L(["eerste", "tweede", "derde"], ["premier", "deuxième", "troisième"])[d - 1]
    return item(L("Welke overtreding is van de %s graad?", "Quelle infraction est du %s degré ?") % nm, cap(L(g[0], g[1])), [cap(L(x[0], x[1])) for x in ws],
                L("%s: graad %d. ", "%s : degré %d. ") % (cap(L(g[0], g[1])), d) + "; ".join(L("%s: graad %d", "%s : degré %d") % (L(x[0], x[1]), x[2]) for x in ws) + ".")


def fine_total(R, lv):
    ds = [R.choice([1, 2, 3]) for _ in range(R.choice([2, 3]))]
    if len(set(ds)) == 1 and len(ds) == 2 and R.random() < 0.5:
        return None
    tot = sum(dict(DEG)[d] for d in ds)
    a = "%d euro" % tot
    alts = [tot + 64, tot - 63, sum(64 * d for d in ds) + 10, tot + 127, max(ds) * 64 * len(ds) + 1]
    w = [x for x in dict.fromkeys("%d euro" % z for z in alts if z > 0) if x != a]
    R.shuffle(w)
    if len(w) < 3:
        return None
    lst = L(" en ", " et ").join(L("een overtreding van graad %d", "une infraction du degré %d") % d for d in ds)
    return item(L("Je krijgt een onmiddellijke inning voor %s. Hoeveel betaal je in totaal?", "Tu reçois une perception immédiate pour %s. Combien paies-tu au total ?") % lst, a, w[:3],
                " + ".join("%d" % dict(DEG)[d] for d in ds) + " = %d euro. " % tot + L("Graad 1: 64, graad 2: 128, graad 3: 191 euro.", "Degré 1 : 64, degré 2 : 128, degré 3 : 191 euros."))


def drinks(R, lv):
    n = R.choice([1, 2, 3, 4, 5])
    per = R.choice([0.2, 0.25, 0.3])
    h = R.choice([1, 2, 3])
    p = max(0.0, n * per - h * 0.15)
    p = round(p, 2)
    if abs(p - 0.5) < 0.04:
        return None
    a = L("Ongeveer %s promille", "Environ %s pour mille") % num(p, 2)
    alts = [n * per, max(0, n * per - h * 0.3), n * per + h * 0.15, max(0, p - 0.2) + 0.05, p + 0.3]
    w = [x for x in dict.fromkeys(L("Ongeveer %s promille", "Environ %s pour mille") % num(round(z, 2), 2) for z in alts) if x != a]
    R.shuffle(w)
    if len(w) < 3:
        return None
    return item(L("Elk glas geeft je ongeveer %s promille. Je drinkt %d glazen en wacht daarna %d uur (afbraak 0,15 promille per uur). Hoeveel promille heb je dan ongeveer?",
                  "Chaque verre te donne environ %s pour mille. Tu bois %d verres puis tu attends %s (élimination 0,15 pour mille par heure). Quel taux as-tu alors environ ?") % ((num(per, 2), n, h) if S.LANG[0] == "nl" else (num(per, 2), n, "1 heure" if h == 1 else "%d heures" % h)),
                a, w[:3], "%d × %s − %d × 0,15 = %s. " % (n, num(per, 2), h, num(p, 2)) + (L("Dat is boven de grens van 0,5.", "C’est au-dessus de la limite de 0,5.") if p > 0.5 else L("Dat is onder 0,5, maar je reageert al trager.", "C’est sous 0,5, mais tu réagis déjà plus lentement.")))


def mgl(R, lv):
    p = R.choice([0.2, 0.3, 0.4, 0.5, 0.6, 0.8, 1.0, 1.2, 1.5, 1.8, 2.0])
    k = R.randrange(2)
    mg = round(p * 0.44, 2)
    nm2 = lambda z: num(z, 2)
    if k == 0:
        a = "%s mg/l" % num(mg, 2)
        w = [x for x in dict.fromkeys("%s mg/l" % num(round(z, 2), 2) for z in [p, p * 2.2, p * 0.22, mg * 2, mg + 0.1]) if x != a]
        q = L("Hoeveel mg per liter uitgeademde lucht komt ongeveer overeen met %s promille in het bloed (1 promille ≈ 0,44 mg/l)?",
              "Combien de mg par litre d’air expiré correspondent environ à %s pour mille dans le sang (1 pour mille ≈ 0,44 mg/l) ?") % num(p, 2)
    else:
        a = L("%s promille", "%s pour mille") % num(p, 2)
        w = [x for x in dict.fromkeys(L("%s promille", "%s pour mille") % num(round(z, 2), 2) for z in [mg, p * 2, p / 2, p + 0.3]) if x != a]
        q = L("De ademanalyse geeft %s mg/l. Hoeveel promille in het bloed is dat ongeveer (1 promille ≈ 0,44 mg/l)?", "L’analyse d’haleine indique %s mg/l. Combien de pour mille dans le sang cela fait-il environ (1 pour mille ≈ 0,44 mg/l) ?") % num(mg, 2)
    R.shuffle(w)
    if len(w) < 3:
        return None
    return item(q, a, w[:3], L("%s promille × 0,44 ≈ %s mg/l. De grens is 0,5 promille = 0,22 mg/l.", "%s pour mille × 0,44 ≈ %s mg/l. La limite est 0,5 pour mille = 0,22 mg/l.") % (num(p), num(mg, 2)))


EQ = [("een gevarendriehoek", "un triangle de signalisation", 1), ("een fluohesje", "un gilet fluorescent", 1), ("een verbanddoos", "une trousse de secours", 1), ("een brandblusser", "un extincteur", 1),
      ("sneeuwkettingen", "des chaînes à neige", 0), ("een reservelamp", "une ampoule de rechange", 0), ("een sleepkabel", "un câble de remorquage", 0), ("een wegenkaart", "une carte routière", 0),
      ("een zaklamp", "une lampe de poche", 0), ("een reservejerrycan", "un jerrican de réserve", 0)]


def equip(R, lv):
    yes = R.random() < 0.6
    if yes:
        g = R.choice([x for x in EQ if x[2]])
        ws = R.sample([x for x in EQ if not x[2]], 3)
        q = L("Welk van deze voorwerpen is verplicht in een Belgische personenauto?", "Lequel de ces objets est obligatoire dans une voiture belge ?")
    else:
        g = R.choice([x for x in EQ if not x[2]])
        ws = R.sample([x for x in EQ if x[2]], 3)
        q = L("Welk van deze voorwerpen is NIET verplicht in een Belgische personenauto?", "Lequel de ces objets n’est PAS obligatoire dans une voiture belge ?")
    return item(q, cap(L(g[0], g[1])), [cap(L(x[0], x[1])) for x in ws],
                L("Verplicht: gevarendriehoek, fluohesje, verbanddoos en brandblusser.", "Obligatoires : triangle, gilet fluorescent, trousse de secours et extincteur."))


def tyre(R, lv):
    d = R.choice([0.8, 1.0, 1.2, 1.4, 1.5, 1.7, 1.8, 2.0, 2.5, 3.0, 4.0, 5.0])
    a = L("Nee, minder dan 1,6 mm", "Non, moins de 1,6 mm") if d < 1.6 else L("Ja, minstens 1,6 mm", "Oui, au moins 1,6 mm")
    w = [L("Ja, minstens 1,6 mm", "Oui, au moins 1,6 mm") if d < 1.6 else L("Nee, minder dan 1,6 mm", "Non, moins de 1,6 mm"),
         L("Alleen in de zomer", "Seulement en été"), L("Alleen voor de achterbanden", "Seulement pour les pneus arrière")]
    return item(L("Het profiel van je banden is nog %s mm diep. Is dat wettelijk genoeg?", "Les sculptures de tes pneus ont encore %s mm. Est-ce suffisant légalement ?") % num(d), a, w,
                L("Minimum 1,6 mm. Hoe minder profiel, hoe groter het risico op aquaplaning.", "Minimum 1,6 mm. Moins de sculptures, plus de risque d’aquaplaning."))


def keuring(R, lv):
    y = R.choice(range(2015, 2027))
    now = 2027
    age = now - y
    if age < 4:
        a = L("Nog niet, pas %d", "Pas encore, seulement en %d") % (y + 4)
    else:
        a = L("Ja, elk jaar na de eerste keuring", "Oui, chaque année après le premier contrôle")
    opts = [L("Ja, elk jaar na de eerste keuring", "Oui, chaque année après le premier contrôle"), L("Nog niet, pas %d", "Pas encore, seulement en %d") % (y + 4),
            L("Nog niet, pas %d", "Pas encore, seulement en %d") % (y + 10), L("Nooit, een personenauto wordt niet gekeurd", "Jamais, une voiture n’est pas contrôlée"),
            L("Nog niet, pas %d", "Pas encore, seulement en %d") % (y + 1)]
    w = pick3(R, opts, a)
    return item(L("Je auto werd in %d voor het eerst ingeschreven. Moet hij in %d naar de keuring?", "Ta voiture a été immatriculée pour la première fois en %d. Doit-elle passer au contrôle en %d ?") % (y, now),
                a, w, L("Eerste keuring na 4 jaar, daarna in principe elk jaar.", "Premier contrôle après 4 ans, puis en principe chaque année."))


NUM = [("Er brandt een auto na een ongeval.", "Une voiture brûle après un accident.", "112"), ("Een fietser is gewond en bloedt hevig.", "Un cycliste est blessé et saigne beaucoup.", "112"),
       ("Je ziet een spookrijder op de autosnelweg.", "Tu vois un conducteur à contresens sur l’autoroute.", "101"), ("Na een ongeval zonder gewonden weigert de andere bestuurder zijn gegevens te geven.",
                                                                                                                  "Après un accident sans blessés, l’autre conducteur refuse de donner ses coordonnées.", "101"),
       ("Iemand is bewusteloos na een aanrijding.", "Quelqu’un est inconscient après une collision.", "112"), ("Je auto is gestolen.", "Ta voiture a été volée.", "101"),
       ("Je ziet iemand die dronken achter het stuur gaat zitten.", "Tu vois quelqu’un d’ivre s’installer au volant.", "101")]


def number(R, lv):
    s1, s2, a = R.choice(NUM)
    w = [x for x in ["112", "101", "1733", "911", "100 100"] if x != a]
    R.shuffle(w)
    return item(L(s1, s2) + L(" Welk nummer bel je?", " Quel numéro appelles-tu ?"), a, w[:3],
                L("112: ziekenwagen en brandweer (en algemeen noodnummer). 101: politie.", "112 : ambulance et pompiers (et numéro d’urgence général). 101 : police."))


STEPS = [("de plaats beveiligen", "sécuriser les lieux"), ("de hulpdiensten verwittigen", "alerter les secours"), ("de gewonden verzorgen", "secourir les blessés")]


def steps(R, lv):
    i = R.randrange(3)
    pos = L(["eerst", "als tweede", "als laatste"], ["en premier", "en deuxième", "en dernier"])[i]
    a = cap(L(*STEPS[i]))
    w = [cap(L(*x)) for j, x in enumerate(STEPS) if j != i] + [L("Foto’s maken voor de verzekering", "Prendre des photos pour l’assurance")]
    return item(L("Wat doe je %s bij een ongeval met gewonden?", "Que fais-tu %s lors d’un accident avec blessés ?") % pos, a, w,
                L("Volgorde: beveiligen, verwittigen, verzorgen.", "Ordre : sécuriser, alerter, secourir."))


def cpr(R, lv):
    rate = R.choice([100, 110, 120])
    m = R.choice([1, 2, 3, 4])
    k = R.randrange(2)
    if k == 0:
        n = rate * m
        a = L("Ongeveer %d", "Environ %d") % n
        w = [L("Ongeveer %d", "Environ %d") % z for z in dict.fromkeys([n // 2, n * 2, rate, n + 30]) if z != n]
        q = L("Je geeft borstcompressies aan %d per minuut. Hoeveel compressies geef je in %d minuten (zonder pauzes te tellen)?",
              "Tu fais des compressions à %d par minute. Combien en fais-tu en %d minutes (sans compter les pauses) ?") % (rate, m)
        e = "%d × %d = %d." % (rate, m, n)
    else:
        c = R.choice([2, 3, 4, 5, 6, 8, 10])
        n = c * 30
        a = L("%d compressies en %d beademingen", "%d compressions et %d insufflations") % (n, c * 2)
        w = [L("%d compressies en %d beademingen", "%d compressions et %d insufflations") % z for z in dict.fromkeys([(n, c), (c * 15, c * 2), (n, c * 5), (c * 5, c)])
             if z != (n, c * 2)]
        q = L("Je doet %d cycli reanimatie volgens de regel 30:2. Hoeveel compressies en beademingen zijn dat?", "Tu fais %d cycles de réanimation selon la règle 30:2. Combien de compressions et d’insufflations ?") % c
        e = "%d × 30 = %d; %d × 2 = %d." % (c, n, c, c * 2)
    R.shuffle(w)
    if len(w) < 3:
        return None
    return item(q, a, w[:3], e)


FA = [
    ("Een gewonde is bij bewustzijn maar heeft het koud.", "Un blessé est conscient mais a froid.", "Hem toedekken en geruststellen", "Le couvrir et le rassurer",
     ["Hem laten rondlopen om warm te worden", "Hem alcohol geven om op te warmen", "Hem alleen laten"], ["Le faire marcher pour se réchauffer", "Lui donner de l’alcool pour se réchauffer", "Le laisser seul"]),
    ("Een gewonde is bewusteloos maar ademt normaal.", "Un blessé est inconscient mais respire normalement.", "Hem in stabiele zijligging leggen als er geen nekletsel te vrezen is",
     "Le mettre en position latérale de sécurité s’il n’y a pas de crainte pour la nuque", ["Hem rechtop zetten", "Hem water geven", "Beginnen met borstcompressies"], ["L’asseoir", "Lui donner de l’eau", "Commencer les compressions"]),
    ("Een wonde bloedt hevig.", "Une plaie saigne beaucoup.", "Rechtstreeks druk uitoefenen op de wonde", "Appuyer directement sur la plaie",
     ["De wonde met water uitspoelen en wachten", "Niets doen tot de ziekenwagen er is", "De gewonde laten lopen"], ["Rincer la plaie et attendre", "Ne rien faire jusqu’à l’ambulance", "Faire marcher le blessé"]),
    ("Een gewonde wil iets drinken.", "Un blessé veut boire.", "Niets te drinken geven", "Ne rien lui donner à boire",
     ["Hem een glas water geven", "Hem een koffie geven", "Hem een sterke drank geven"], ["Lui donner un verre d’eau", "Lui donner un café", "Lui donner un alcool fort"]),
    ("Er hangt een AED aan de muur bij iemand die niet ademt.", "Il y a un DEA au mur près de quelqu’un qui ne respire pas.", "De AED aanzetten en de instructies volgen", "Allumer le DEA et suivre les instructions",
     ["De AED laten hangen, alleen een arts mag hem gebruiken", "Eerst wachten tot de persoon weer ademt", "De persoon rechtop zetten"], ["Laisser le DEA, seul un médecin peut l’utiliser", "Attendre d’abord qu’il respire", "L’asseoir"]),
    ("Een motorrijder ligt op de grond en ademt normaal.", "Un motard est au sol et respire normalement.", "De helm laten zitten en 112 bellen", "Laisser le casque et appeler le 112",
     ["De helm afnemen", "Hem rechtop zetten", "Hem naar de kant slepen terwijl er geen gevaar is"], ["Enlever le casque", "L’asseoir", "Le traîner sur le côté alors qu’il n’y a pas de danger"]),
    ("Een gewonde heeft een brandwonde aan de hand.", "Un blessé a une brûlure à la main.", "De brandwonde minstens 10 minuten koelen met lauw water", "Refroidir la brûlure au moins 10 minutes à l’eau tiède",
     ["Er boter op smeren", "Er ijs op leggen", "De blaren openprikken"], ["Mettre du beurre dessus", "Mettre de la glace dessus", "Percer les cloques"]),
    ("Een gewonde is bleek, zweterig en in shock.", "Un blessé est pâle, en sueur et en état de choc.", "Hem laten liggen, warm houden en geruststellen", "Le laisser allongé, le garder au chaud et le rassurer",
     ["Hem laten rondlopen", "Hem iets te eten geven", "Hem alleen laten en hulp gaan halen"], ["Le faire marcher", "Lui donner à manger", "Le laisser seul et aller chercher de l’aide"]),
]

firstaid = scen(FA, (' Wat doe je?', ' Que fais-tu ?'), ('Eerste hulp: niet verplaatsen zonder gevaar, warm houden, druk op bloedingen, niets te drinken, bij geen ademhaling reanimeren met AED. %s.', 'Premiers secours : ne pas déplacer sans danger, garder au chaud, appuyer sur les saignements, rien à boire, réanimer avec un DEA si pas de respiration. %s.'))


CON = [
    ("Wie tekent het aanrijdingsformulier?", "Qui signe le constat ?", "Beide bestuurders", "Les deux conducteurs",
     ["Alleen de bestuurder die schuld heeft", "Alleen de politie", "Alleen de getuigen"], ["Seulement le conducteur fautif", "Seulement la police", "Seulement les témoins"]),
    ("Wat doe je als je het niet eens bent met de schets op het aanrijdingsformulier?", "Que fais-tu si tu n’es pas d’accord avec le croquis du constat ?", "Niet tekenen of je opmerking noteren",
     "Ne pas signer ou noter ta remarque", ["Toch tekenen, het is verplicht", "Het formulier verscheuren", "Wegrijden"], ["Signer quand même, c’est obligatoire", "Déchirer le constat", "Partir"]),
    ("Aan wie bezorg je het ingevulde aanrijdingsformulier?", "À qui envoies-tu le constat rempli ?", "Aan je verzekeraar", "À ton assureur",
     ["Aan de gemeente", "Aan de rijschool", "Aan de garage"], ["À la commune", "À l’auto-école", "Au garage"]),
    ("Wat noteer je over de andere bestuurder?", "Que notes-tu sur l’autre conducteur ?", "Naam, adres, nummerplaat en verzekering", "Nom, adresse, plaque et assurance",
     ["Alleen de kleur van de auto", "Alleen zijn voornaam", "Zijn beroep"], ["Seulement la couleur de la voiture", "Seulement son prénom", "Sa profession"]),
    ("Wanneer bel je de politie na een ongeval zonder gewonden?", "Quand appelles-tu la police après un accident sans blessés ?", "Als er onenigheid is of als de andere zijn gegevens weigert",
     "En cas de désaccord ou si l’autre refuse ses coordonnées", ["Altijd, ook als alles in orde is", "Nooit", "Alleen als het regent"], ["Toujours, même si tout est en ordre", "Jamais", "Seulement s’il pleut"]),
]

constat = scen(CON, ('', ''), ('Het Europees aanrijdingsformulier vul je samen in; elke bestuurder stuurt het naar zijn verzekeraar. %s.', 'Le constat européen se remplit ensemble ; chaque conducteur l’envoie à son assureur. %s.'))


def units(cc):
    S.set_lang(cc)
    U_ = lambda *a, **k: U(cc, *a, **k)
    G, W = GEN, WX
    return [
        U_(L("rijbewijs-en-overtredingen", "permis-et-infractions"), 1, L("Rijbewijs, voorlopig rijbewijs en overtredingen in vier graden", "Permis, permis provisoire et infractions en quatre degrés"),
           L("Rijbewijs en overtredingen", "Permis et infractions"),
           L("Theorie-examen rijbewijs B België: examen 50 vragen en 41/50, voorlopig rijbewijs, begeleider 8 jaar, L-teken, overtredingen van vier graden en boetes. 1000 oefenvragen.",
             "Examen théorique permis B Belgique : 50 questions et 41/50, permis provisoire, guide 8 ans, signe L, infractions en quatre degrés et amendes. 1000 questions."),
           L("Examen: 41 op 50 nodig", "Examen : il faut 41 sur 50"),
           L("Het theorie-examen, het voorlopig rijbewijs met begeleider, de rijbewijskaart en de vier graden van overtredingen.",
             "L’examen théorique, le permis provisoire avec guide, la carte de permis et les quatre degrés d’infraction."),
           L("Rijbewijs (KB 23 maart 1998) en verkeersovertredingen in vier graden", "Permis de conduire (AR 23 mars 1998) et infractions en quatre degrés"),
           [L("Theorie vanaf <b>17 jaar</b>, <b>50 vragen</b>, geslaagd met <b>41/50</b> (zware fout −5). Een geslaagd examen blijft <b>3 jaar</b> geldig.",
              "Théorie dès <b>17 ans</b>, <b>50 questions</b>, réussi avec <b>41/50</b> (faute grave −5). L’examen réussi reste valable <b>3 ans</b>."),
            L("Met begeleider: begeleider <b>8 jaar</b> rijbewijs, <b>L-teken</b>, hoogstens één passagier extra, geen weekendnachten van 22 tot 6 uur.",
              "Avec guide : guide avec <b>8 ans</b> de permis, <b>signe L</b>, au plus un passager en plus, pas les nuits de week-end de 22 h à 6 h."),
            L("Overtredingen: graad 1 = 64 euro, graad 2 = 128 euro, graad 3 = 191 euro, graad 4 = rechtbank.", "Infractions : degré 1 = 64 €, degré 2 = 128 €, degré 3 = 191 €, degré 4 = tribunal.")],
           [(L("Je maakt 3 gewone fouten en 1 zware fout. Slaag je?", "Tu fais 3 fautes ordinaires et 1 faute grave. Réussis-tu ?"),
             ["50 − 3 − 5 = 42", L("42 ≥ 41", "42 ≥ 41")], L("Ja, met 42/50", "Oui, avec 42/50"))],
           [L("Denken dat een zware fout maar 1 punt kost.", "Croire qu’une faute grave ne coûte qu’1 point."), L("Met een voorlopig rijbewijs vrienden meenemen.", "Emmener des amis avec un permis provisoire."),
            L("Denken dat een gsm vasthouden bij een rood licht mag.", "Croire qu’on peut tenir son téléphone au feu rouge.")],
           [(L("Welke bedragen gelden voor de onmiddellijke inning?", "Quels montants pour la perception immédiate ?"),
             L("Vanaf 1 juli 2026: 64 euro (1e graad), 128 euro (2e graad) en 191 euro (3e graad).", "Depuis le 1er juillet 2026 : 64 € (1er degré), 128 € (2e degré) et 191 € (3e degré).")),
            (L("Kan ik ook met een rijschool leren rijden?", "Puis-je aussi apprendre avec une auto-école ?"),
             L("Ja. Met een voorlopig rijbewijs zonder begeleider volg je eerst lessen in een rijschool (20 uur).", "Oui. Avec un permis provisoire sans guide, tu suis d’abord des leçons en auto-école (20 heures)."))],
           dict(qa=qa(R_QA), tf=tf(R_TF), topic=L("het rijbewijs en de overtredingen", "le permis et les infractions")),
           [(30, ctx(degree, G)), (18, ctx(permit, G)), (20, ctx(score, G)), (24, deg_pick), (18, ctx(fine_total, G))]),
        U_(L("alcohol-drugs-en-afleiding", "alcool-drogues-et-distraction"), 2, L("Alcohol, drugs, gsm en vermoeidheid achter het stuur", "Alcool, drogues, téléphone et fatigue au volant"),
           L("Alcohol en afleiding", "Alcool et distraction"),
           L("Theorie-examen rijbewijs B België: alcoholgrens 0,5 promille en 0,2 voor beroepschauffeurs, rijverbod, alcoholslot, drugs, gsm en vermoeidheid. 1000 oefenvragen.",
             "Examen théorique permis B Belgique : alcool 0,5 pour mille et 0,2 pour les professionnels, interdiction de conduire, éthylotest antidémarrage, drogues, téléphone, fatigue. 1000 questions."),
           L("Maximaal 0,5 promille", "Maximum 0,5 pour mille"),
           L("Alcoholgrenzen, rijverbod, ontnuchteren, drugs, geneesmiddelen, gsm en vermoeidheid.", "Limites d’alcool, interdiction de conduire, dessaouler, drogues, médicaments, téléphone et fatigue."),
           L("Alcohol, drugs en gsm in het verkeer (wegverkeerswet en wegcode)", "Alcool, drogues et téléphone dans la circulation (loi relative à la police de la circulation routière et Code de la route)"),
           [L("Grens <b>0,5 promille</b> (0,22 mg/l), beroepschauffeurs <b>0,2</b>. Rijverbod: <b>3 uur</b> (0,5–0,8), <b>6 uur</b> vanaf 0,8. Vanaf 1,8: alcoholslot.",
              "Limite <b>0,5 pour mille</b> (0,22 mg/l), professionnels <b>0,2</b>. Interdiction : <b>3 h</b> (0,5–0,8), <b>6 h</b> dès 0,8. Dès 1,8 : éthylotest antidémarrage."),
            L("Alleen <b>tijd</b> ontnuchtert. Voor drugs is er <b>geen</b> grens.", "Seul le <b>temps</b> fait dessaouler. Pour les drogues, il n’y a <b>aucune</b> limite."),
            L("Gsm vasthouden = <b>derde graad</b>, ook bij rood licht. Bij vermoeidheid <b>stoppen en rusten</b>.", "Tenir son téléphone = <b>troisième degré</b>, même au feu rouge. Fatigue : <b>s’arrêter et se reposer</b>.")],
           [(L("Je hebt 0,95 promille. Na hoeveel uur zit je onder 0,5 (0,15 per uur)?", "Tu as 0,95 pour mille. Après combien d’heures es-tu sous 0,5 (0,15 par heure) ?"),
             ["0,95 − 0,5 = 0,45", "0,45 ÷ 0,15 = 3"], L("3 uur", "3 heures"))],
           [L("Denken dat koffie helpt.", "Croire que le café aide."), L("De grens voor beroepschauffeurs vergeten.", "Oublier la limite des professionnels."),
            L("Denken dat even op je gsm kijken geen kwaad kan.", "Croire qu’un coup d’œil au téléphone ne fait pas de mal.")],
           [(L("Hoeveel glazen mag ik drinken?", "Combien de verres puis-je boire ?"),
             L("Dat verschilt per persoon. Eén standaardglas geeft ongeveer 0,2 tot 0,3 promille. Wie rijdt, drinkt best niet.", "Cela dépend de la personne. Un verre standard donne environ 0,2 à 0,3 pour mille. Qui conduit ne boit pas.")),
            (L("Mag ik handenvrij bellen?", "Puis-je téléphoner en mains libres ?"),
             L("Handenvrij bellen is toegelaten, maar het leidt wel af. Een gsm vasthouden is verboden.", "Le mains libres est permis, mais il distrait. Tenir son téléphone est interdit."))],
           dict(qa=qa(A_QA), tf=tf(A_TF), topic=L("alcohol en afleiding", "l’alcool et la distraction")),
           [(30, ctx(bac, G)), (16, ctx(sober, G)), (18, ctx(distraction, G)), (12, blind), (20, ctx(drinks, G)), (14, ctx(mgl, G))]),
        U_(L("veiligheid-en-verlichting", "securite-et-eclairage"), 3, L("Gordel, kinderzitje, verlichting en een veilige auto", "Ceinture, siège enfant, éclairage et voiture en ordre"),
           L("Veiligheid en verlichting", "Sécurité et éclairage"),
           L("Theorie-examen rijbewijs B België: gordel, kinderzitje onder 1,35 m, airbag, dimlicht en grootlicht, mistachterlicht, banden 1,6 mm, keuring en verplichte uitrusting. 1000 vragen.",
             "Examen théorique permis B Belgique : ceinture, siège enfant sous 1,35 m, airbag, feux de croisement et de route, feu brouillard arrière, pneus 1,6 mm, contrôle technique. 1000 questions."),
           L("Iedereen draagt de gordel", "Tout le monde porte la ceinture"),
           L("Gordels en kinderzitjes, verlichting kiezen, banden, keuring en de verplichte uitrusting in de auto.", "Ceintures et sièges enfant, choix des feux, pneus, contrôle technique et équipement obligatoire."),
           L("Gordel en kinderbeveiliging (artikel 35), verlichting (artikel 30) en uitrusting van het voertuig", "Ceinture et dispositifs pour enfants (article 35), éclairage (article 30) et équipement du véhicule"),
           [L("<b>Iedereen</b> draagt de gordel. Kinderen onder <b>1,35 m</b> in een kinderzitje; naar achter gericht vooraan alleen met <b>airbag uit</b>.",
              "<b>Tout le monde</b> porte la ceinture. Enfants sous <b>1,35 m</b> en siège enfant ; dos à la route à l’avant seulement <b>airbag désactivé</b>."),
            L("Grootlicht alleen zonder anderen te verblinden. Mistachterlicht alleen bij zicht onder <b>100 m</b>.", "Feux de route seulement sans éblouir. Feu brouillard arrière seulement sous <b>100 m</b> de visibilité."),
            L("Banden minstens <b>1,6 mm</b>. Keuring na <b>4 jaar</b>. Verplicht: driehoek, fluohesje, verbanddoos, brandblusser.",
              "Pneus au moins <b>1,6 mm</b>. Contrôle après <b>4 ans</b>. Obligatoire : triangle, gilet, trousse de secours, extincteur.")],
           [(L("Een kind van 9 jaar is 1,32 m. Kinderzitje?", "Un enfant de 9 ans mesure 1,32 m. Siège enfant ?"), [L("Lengte telt, niet leeftijd", "La taille compte, pas l’âge"), "1,32 < 1,35"], L("Ja", "Oui"))],
           [L("Het mistachterlicht aanlaten als de mist weg is.", "Laisser le feu brouillard arrière allumé après le brouillard."),
            L("Een naar achter gericht zitje vooraan met de airbag aan.", "Un siège dos à la route à l’avant avec l’airbag actif."), L("Denken dat de leeftijd bepaalt of een kinderzitje nodig is.", "Croire que l’âge décide du siège enfant.")],
           [(L("Moet ik ook overdag lichten aanzetten?", "Dois-je allumer les feux en journée ?"),
             L("Bij slecht zicht en in tunnels wel. Nieuwe auto’s hebben dagrijlichten, maar die volstaan niet in de schemering.", "Par mauvaise visibilité et dans les tunnels, oui. Les feux de jour des voitures neuves ne suffisent pas au crépuscule.")),
            (L("Moet ik winterbanden gebruiken?", "Les pneus hiver sont-ils obligatoires ?"),
             L("In België zijn ze niet verplicht, maar ze worden aangeraden bij koude. In sommige buurlanden zijn ze wel verplicht.", "En Belgique, ils ne sont pas obligatoires, mais conseillés par temps froid. Ils le sont dans certains pays voisins."))],
           dict(qa=qa(VL_QA), tf=tf(VL_TF), topic=L("veiligheid en verlichting", "la sécurité et l’éclairage")),
           [(30, ctx(lights, W)), (22, ctx(child, G)), (16, equip), (14, ctx(tyre, G)), (16, ctx(keuring, G))]),
        U_(L("pech-en-ongeval", "panne-et-accident"), 4, L("Pech, ongeval, noodnummers en eerste hulp", "Panne, accident, numéros d’urgence et premiers secours"),
           L("Pech en ongeval", "Panne et accident"),
           L("Theorie-examen rijbewijs B België: gevarendriehoek 30 en 100 meter, fluohesje, 112 en 101, aanrijdingsformulier, vluchtmisdrijf en reanimatie. 1000 oefenvragen.",
             "Examen théorique permis B Belgique : triangle à 30 et 100 mètres, gilet, 112 et 101, constat européen, délit de fuite et réanimation. 1000 questions."),
           L("Beveiligen, verwittigen, verzorgen", "Sécuriser, alerter, secourir"),
           L("Wat je doet bij pech en bij een ongeval: beveiligen, de hulpdiensten bellen, eerste hulp en het aanrijdingsformulier.",
             "Que faire en panne et en cas d’accident : sécuriser, appeler les secours, premiers secours et constat européen."),
           L("Gedrag bij pech en ongevallen (artikelen 51 en 52) en eerste hulp", "Comportement en cas de panne et d’accident (articles 51 et 52) et premiers secours"),
           [L("Volgorde: <b>beveiligen</b> (gevarenlichten, fluohesje, driehoek), <b>verwittigen</b> (112 of 101), <b>verzorgen</b>.",
              "Ordre : <b>sécuriser</b> (feux de détresse, gilet, triangle), <b>alerter</b> (112 ou 101), <b>secourir</b>."),
            L("Driehoek minstens <b>30 m</b> achter de auto, op de autosnelweg <b>100 m</b>.", "Triangle au moins à <b>30 m</b>, sur l’autoroute <b>100 m</b>."),
            L("Doorrijden is <b>vluchtmisdrijf</b>. Reanimatie: <b>30 compressies, 2 beademingen</b>.", "Partir est un <b>délit de fuite</b>. Réanimation : <b>30 compressions, 2 insufflations</b>.")],
           [(L("Pech op de autosnelweg: waar zet je de driehoek?", "Panne sur l’autoroute : où mets-tu le triangle ?"), [L("Autosnelweg: minstens 100 m", "Autoroute : au moins 100 m")], L("Op minstens 100 m", "À au moins 100 m"))],
           [L("Eerst foto’s maken in plaats van te beveiligen.", "Prendre d’abord des photos au lieu de sécuriser."), L("Een gewonde verplaatsen zonder gevaar.", "Déplacer un blessé sans danger."),
            L("Op de autosnelweg in de auto blijven zitten.", "Rester dans la voiture sur l’autoroute.")],
           [(L("Wat doe ik op de autosnelweg bij pech?", "Que faire sur l’autoroute en cas de panne ?"),
             L("Ga op de pechstrook staan, zet de gevarenlichten aan, trek een fluohesje aan, stap rechts uit en wacht achter de vangrail.",
               "Mets-toi sur la bande d’arrêt d’urgence, allume les feux de détresse, mets un gilet, sors par la droite et attends derrière la glissière.")),
            (L("Wat staat er op een aanrijdingsformulier?", "Que contient un constat ?"),
             L("De gegevens van beide bestuurders en verzekeringen, een schets en vakjes over de omstandigheden. Beide bestuurders tekenen.", "Les données des deux conducteurs et assurances, un croquis et des cases sur les circonstances. Les deux conducteurs signent."))],
           dict(qa=qa(P_QA), tf=tf(P_TF), topic=L("pech en ongevallen", "les pannes et les accidents")),
           [(30, ctx(accident, G)), (24, ctx(triangle, W)), (16, ctx(number, G)), (10, ctx(steps, G)), (20, ctx(cpr, G)), (24, ctx(firstaid, G)), (12, ctx(constat, G))]),
    ]
