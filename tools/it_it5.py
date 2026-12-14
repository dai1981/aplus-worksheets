# -*- coding: utf-8 -*-
"""Italiano classe quinta（scuola primaria）。"""
from it_ita import I, std5
from it_sci import it, gq
import it_ita_gen as G
import it_ita_lex as L
import it_ita_bank as B

g = gq
AGENTI = [("il papà", "dal papà", "s"), ("la maestra", "dalla maestra", "s"), ("Marco", "da Marco", "s"), ("i bambini", "dai bambini", "p"),
          ("lo zio", "dallo zio", "s"), ("le ragazze", "dalle ragazze", "p"), ("la nonna", "dalla nonna", "s"), ("gli studenti", "dagli studenti", "p")]
OGGETTI = [("mangiare", "la torta", "f", "s"), ("mangiare", "i biscotti", "m", "p"), ("leggere", "il libro", "m", "s"), ("leggere", "le lettere", "f", "p"),
           ("scrivere", "la poesia", "f", "s"), ("lavare", "i piatti", "m", "p"), ("pulire", "la stanza", "f", "s"), ("costruire", "la capanna", "f", "s"),
           ("preparare", "il pranzo", "m", "s"), ("aprire", "la finestra", "f", "s"), ("chiudere", "le porte", "f", "p"), ("disegnare", "il castello", "m", "s"),
           ("comprare", "le mele", "f", "p"), ("vendere", "i giornali", "m", "p"), ("prendere", "il treno", "m", "s"), ("vedere", "il film", "m", "s")]
OGGETTI = [o for o in OGGETTI if not (o[0] == "prendere")]


def passiva(R):
    v, ob, og, on = R.choice(OGGETTI)
    ag, dag, an = R.choice(AGENTI)
    t = R.choice(["pres", "pp", "fut"])
    pa = 2 if an == "s" else 5
    po = 2 if on == "s" else 5
    act = "%s %s %s." % (ag[0].upper() + ag[1:], L.form(v, t, pa), ob)
    pp = L.agree(L.part(v), og, on)
    ess = {"pres": L.forms("essere", "pres")[po], "fut": L.forms("essere", "fut")[po], "pp": L.form("essere", "pp", po, og)}[t]
    good = "%s %s %s %s." % (ob[0].upper() + ob[1:], ess, pp, dag)
    wrong_pp = L.agree(L.part(v), "m" if og == "f" else "f", on)
    ess_bad = {"pres": L.forms("essere", "fut")[po], "fut": L.forms("essere", "pres")[po], "pp": L.forms("essere", "pres")[po]}[t]
    bad = ["%s %s %s %s." % (ob[0].upper() + ob[1:], ess, wrong_pp, dag),
           "%s %s %s %s." % (ob[0].upper() + ob[1:], ess_bad, pp, dag),
           "%s %s %s %s." % (ag[0].upper() + ag[1:], L.forms("essere", {"pres": "pres", "fut": "fut", "pp": "pres"}[t])[pa], L.agree(L.part(v), "m", an), "da " + ob)]
    return it("Trasforma in forma passiva: %s" % g(act), good, bad,
              "Il complemento oggetto (%s) diventa soggetto, il verbo va al passivo nello stesso tempo (%s) e chi compie l’azione diventa complemento d’agente (%s)." % (ob, ess + " " + pp, dag))


TRANS = {"i verbi transitivi": ["mangiare", "leggere", "scrivere", "comprare", "guardare", "lavare", "costruire", "aprire"],
         "i verbi intransitivi": ["dormire", "arrivare", "partire", "nascere", "cadere", "andare", "tornare", "sorridere"]}
FORME = {"le frasi in forma attiva": ["Il cane morde l’osso.", "La mamma prepara la cena.", "Luca legge un fumetto.", "Il vento piega gli alberi.",
                                      "Gli alunni salutano la maestra.", "Il pittore dipinge un quadro."],
         "le frasi in forma passiva": ["L’osso è morso dal cane.", "La cena è preparata dalla mamma.", "Il fumetto è letto da Luca.",
                                       "Gli alberi sono piegati dal vento.", "La maestra è salutata dagli alunni.", "Il quadro è dipinto dal pittore."],
         "le frasi in forma riflessiva": ["Luca si lava.", "Anna si pettina.", "Il gatto si lecca.", "Mi vesto da solo.", "Ci prepariamo per la gita.", "Ti guardi allo specchio."]}
MODI = [("indicativo", "esprime un fatto reale e certo"), ("congiuntivo", "esprime un dubbio, un desiderio o una possibilità"),
        ("condizionale", "esprime un’azione che dipende da una condizione o una richiesta gentile"), ("imperativo", "esprime un ordine o un consiglio"),
        ("infinito", "modo indefinito che dà il nome al verbo (cantare)"), ("participio", "modo indefinito che si usa nei tempi composti (cantato)"),
        ("gerundio", "modo indefinito che indica un’azione in svolgimento (cantando)")]
DISC = [
    ("Luca dice: «Ho fame.»", "Luca dice che ha fame.", ["Luca dice che ho fame.", "Luca dice: che ha fame.", "Luca dice che aveva fame domani."]),
    ("Anna dice: «Sono stanca.»", "Anna dice che è stanca.", ["Anna dice che sono stanca.", "Anna dice: che è stanca.", "Anna dice che eri stanca."]),
    ("Marco dice: «Io vado al parco.»", "Marco dice che va al parco.", ["Marco dice che io vado al parco.", "Marco dice che vado al parco.", "Marco dice: va al parco."]),
    ("La maestra dice: «Aprite il libro.»", "La maestra dice di aprire il libro.", ["La maestra dice che aprite il libro.", "La maestra dice di aprite il libro.", "La maestra dice: aprire il libro."]),
    ("Il nonno dice: «Domani piove.»", "Il nonno dice che domani piove.", ["Il nonno dice che domani pioveva.", "Il nonno dice: che domani piove.", "Il nonno dice domani piove che."]),
    ("Sara chiede: «Dove sei?»", "Sara chiede dove sono.", ["Sara chiede dove sei?", "Sara chiede: dove sono.", "Sara chiede che dove sei."]),
    ("Papà chiede: «Hai fatto i compiti?»", "Papà chiede se ho fatto i compiti.", ["Papà chiede che ho fatto i compiti?", "Papà chiede se hai fatto i compiti?", "Papà chiede: se ho fatto i compiti."]),
    ("Giulia dice: «Mi piace il gelato.»", "Giulia dice che le piace il gelato.", ["Giulia dice che mi piace il gelato.", "Giulia dice che gli piace il gelato.", "Giulia dice: le piace il gelato."]),
    ("Matteo dice: «Il mio cane è nero.»", "Matteo dice che il suo cane è nero.", ["Matteo dice che il mio cane è nero.", "Matteo dice che il tuo cane è nero.", "Matteo dice: il suo cane è nero."]),
    ("I bambini dicono: «Vogliamo giocare.»", "I bambini dicono che vogliono giocare.", ["I bambini dicono che vogliamo giocare.", "I bambini dicono che volete giocare.", "I bambini dicono: vogliono giocare."]),
    ("La mamma dice: «Chiudi la porta.»", "La mamma dice di chiudere la porta.", ["La mamma dice che chiudi la porta.", "La mamma dice di chiudi la porta.", "La mamma dice: chiudere la porta."]),
    ("Emma chiede: «Che ore sono?»", "Emma chiede che ore sono.", ["Emma chiede che ore sono?", "Emma chiede: che ore sono.", "Emma chiede se che ore sono."]),
    ("Pietro dice: «Noi partiamo domani.»", "Pietro dice che loro partono domani.", ["Pietro dice che noi partiamo domani.", "Pietro dice che partite domani.", "Pietro dice: loro partono domani."]),
    ("Chiara dice: «Ho perso il mio quaderno.»", "Chiara dice che ha perso il suo quaderno.", ["Chiara dice che ho perso il mio quaderno.", "Chiara dice che ha perso il mio quaderno.", "Chiara dice: ha perso il suo quaderno."]),
    ("Il dottore dice: «Riposati.»", "Il dottore dice di riposarsi.", ["Il dottore dice che riposati.", "Il dottore dice di riposati.", "Il dottore dice: riposarsi."]),
    ("Davide chiede: «Vieni con me?»", "Davide chiede se vengo con lui.", ["Davide chiede se vengo con me?", "Davide chiede che vieni con lui.", "Davide chiede: se vengo con lui."]),
    ("Aurora dice: «Io abito a Bari.»", "Aurora dice che abita a Bari.", ["Aurora dice che io abito a Bari.", "Aurora dice che abito a Bari.", "Aurora dice: abita a Bari."]),
    ("Il nonno chiede: «Chi ha mangiato la torta?»", "Il nonno chiede chi ha mangiato la torta.", ["Il nonno chiede chi ha mangiato la torta?", "Il nonno chiede: chi ha mangiato la torta.", "Il nonno chiede se chi ha mangiato la torta."]),
    ("Sofia dice: «Oggi sono felice.»", "Sofia dice che oggi è felice.", ["Sofia dice che oggi sono felice.", "Sofia dice: oggi è felice.", "Sofia dice che oggi eri felice."]),
    ("La guida dice: «Seguitemi.»", "La guida dice di seguirla.", ["La guida dice che seguitemi.", "La guida dice di seguitemi.", "La guida dice: seguirla."]),
    ("Andrea chiede: «Posso uscire?»", "Andrea chiede se può uscire.", ["Andrea chiede se posso uscire?", "Andrea chiede: se può uscire.", "Andrea chiede che può uscire?"]),
    ("Leo dice: «Ho visto un aereo.»", "Leo dice che ha visto un aereo.", ["Leo dice che ho visto un aereo.", "Leo dice: ha visto un aereo.", "Leo dice che vedrò un aereo."]),
]
VERBI_D = [("«Che ore sono?» ____ Marco.", "chiese", ["esclamò", "rispose", "ordinò"], "La frase è una domanda: chiese."),
           ("«Sono le otto» ____ la mamma.", "rispose", ["chiese", "domandò", "esclamò"], "È la risposta a una domanda: rispose."),
           ("«Che bella sorpresa!» ____ Anna.", "esclamò", ["chiese", "domandò", "sussurrò"], "C’è un punto esclamativo: esclamò."),
           ("«Zitti, il bambino dorme» ____ il papà a bassa voce.", "sussurrò", ["gridò", "esclamò", "chiese"], "A bassa voce: sussurrò."),
           ("«Aiuto!» ____ il ragazzo dal fiume.", "gridò", ["sussurrò", "chiese", "rispose"], "Chi chiede aiuto da lontano grida."),
           ("«Dove hai messo le chiavi?» ____ il nonno.", "domandò", ["rispose", "esclamò", "sussurrò"], "È una domanda: domandò."),
           ("«Mettete in ordine la classe» ____ la maestra.", "ordinò", ["chiese", "domandò", "sussurrò"], "È un ordine: ordinò."),
           ("«Sì, vengo anch’io» ____ Luca.", "rispose", ["chiese", "domandò", "ordinò"], "Risponde a una proposta: rispose."),
           ("«Chi ha rotto il vaso?» ____ la zia.", "chiese", ["rispose", "esclamò", "sussurrò"], "È una domanda: chiese."),
           ("«Evviva, abbiamo vinto!» ____ i tifosi.", "esclamarono", ["chiesero", "domandarono", "sussurrarono"], "C’è un punto esclamativo: esclamarono.")]
PUNT = [("il punto", "chiude una frase"), ("la virgola", "indica una breve pausa e separa gli elementi di un elenco"),
        ("il punto e virgola", "indica una pausa più lunga della virgola, meno lunga del punto"), ("i due punti", "introducono un elenco, una spiegazione o un discorso diretto"),
        ("il punto interrogativo", "chiude una domanda diretta"), ("il punto esclamativo", "chiude una frase che esprime un’emozione forte"),
        ("le virgolette", "racchiudono il discorso diretto o una citazione"), ("i puntini di sospensione", "indicano un discorso interrotto o lasciato in sospeso"),
        ("il trattino", "unisce due parole o introduce il discorso diretto"), ("le parentesi", "racchiudono un’informazione aggiuntiva")]
PUNT_B = [("Nello zaino ho: libri, quaderni, penne e matite.", ["Nello zaino ho libri: quaderni, penne e matite.", "Nello zaino, ho libri quaderni, penne e matite.", "Nello zaino ho libri quaderni penne e matite."]),
          ("Marco, vieni qui!", ["Marco vieni, qui!", "Marco vieni qui,!", "Marco; vieni qui!"]),
          ("Anna disse: «Ho fame.»", ["Anna disse «Ho fame.»", "Anna, disse: Ho fame.", "Anna disse; «Ho fame.»"]),
          ("Ho comprato mele, pere, arance e banane.", ["Ho comprato mele pere, arance, e banane.", "Ho comprato, mele, pere arance e banane.", "Ho comprato mele; pere arance e banane."]),
          ("Quando arrivi, chiamami.", ["Quando, arrivi chiamami.", "Quando arrivi chiamami,.", "Quando arrivi; chiamami."]),
          ("Roma, la capitale d’Italia, è molto antica.", ["Roma la capitale d’Italia, è molto antica.", "Roma, la capitale d’Italia è molto antica.", "Roma la capitale, d’Italia è molto antica."]),
          ("Piove; resteremo a casa.", ["Piove resteremo; a casa.", "Piove, resteremo, a casa.", "Piove resteremo a casa;"]),
          ("Ti ho detto una cosa sola: stai attento.", ["Ti ho detto: una cosa sola stai attento.", "Ti ho detto una cosa, sola stai attento.", "Ti ho detto una cosa sola stai: attento."]),
          ("Sì, vengo anch’io.", ["Sì vengo, anch’io.", "Sì vengo anch’io,.", "Sì; vengo anch’io."]),
          ("Luca, Marta e Sara giocano a calcio.", ["Luca Marta, e Sara giocano a calcio.", "Luca, Marta, e Sara, giocano a calcio.", "Luca Marta e Sara, giocano a calcio."]),
          ("Mentre studiavo, il telefono squillò.", ["Mentre, studiavo il telefono squillò.", "Mentre studiavo il, telefono squillò.", "Mentre studiavo il telefono, squillò."]),
          ("Domani, se non piove, andiamo al mare.", ["Domani se, non piove andiamo al mare.", "Domani, se non piove andiamo, al mare.", "Domani se non piove, andiamo, al mare."]),
          ("«Che bello!» esclamò Sara.", ["«Che bello» esclamò Sara!", "Che bello! «esclamò Sara.»", "«Che bello!» esclamò, Sara."]),
          ("Il gatto, che era affamato, miagolava.", ["Il gatto che era affamato, miagolava.", "Il gatto, che era affamato miagolava.", "Il gatto che, era affamato miagolava."]),
          ("Abbiamo visitato tre città: Roma, Napoli e Bari.", ["Abbiamo visitato tre città, Roma: Napoli e Bari.", "Abbiamo visitato: tre città Roma, Napoli e Bari.", "Abbiamo visitato tre città Roma Napoli: e Bari."]),
          ("Ciao, Giulia, come stai?", ["Ciao Giulia come, stai?", "Ciao, Giulia come stai?", "Ciao Giulia, come stai,?"]),
          ("Ero stanco; tuttavia, finii il lavoro.", ["Ero stanco tuttavia; finii il lavoro.", "Ero, stanco tuttavia finii il lavoro.", "Ero stanco tuttavia finii; il lavoro."]),
          ("Il mare era calmo, il cielo sereno.", ["Il mare, era calmo il cielo sereno.", "Il mare era calmo il cielo, sereno.", "Il mare era, calmo il cielo sereno."]),
          ("Mio fratello (che ha dieci anni) gioca a basket.", ["Mio fratello che (ha dieci anni) gioca a basket.", "Mio fratello (che ha dieci anni gioca) a basket.", "(Mio fratello) che ha dieci anni gioca a basket."]),
          ("Aspetta… forse ho capito.", ["Aspetta forse… ho capito.", "Aspetta forse ho… capito.", "…Aspetta forse ho capito."]),
          ("Per la torta servono: uova, farina, zucchero e burro.", ["Per la torta: servono uova, farina, zucchero e burro.", "Per la torta servono uova: farina, zucchero e burro.", "Per la torta servono uova farina zucchero e burro."]),
          ("Paolo, il mio vicino, è medico.", ["Paolo il mio vicino, è medico.", "Paolo, il mio vicino è medico.", "Paolo il mio, vicino è medico."])]
TIPI_T = [("il testo narrativo", "racconta fatti reali o inventati"), ("il testo descrittivo", "descrive persone, animali, luoghi o oggetti"),
          ("il testo regolativo", "dà istruzioni o regole da seguire"), ("il testo informativo", "dà informazioni chiare su un argomento"),
          ("il testo argomentativo", "sostiene un’opinione con argomenti"), ("il testo poetico", "esprime emozioni con versi, rime e immagini"),
          ("il testo espressivo", "racconta emozioni ed esperienze personali, come un diario")]
GENERI = [("la fiaba", "racconto con elementi magici, principi e fate, che finisce bene"), ("la favola", "racconto breve con animali che parlano e una morale"),
          ("la leggenda", "racconto in parte vero che spiega l’origine di un luogo o di un fatto"), ("il mito", "racconto antico con dèi ed eroi che spiega l’origine del mondo"),
          ("il racconto giallo", "racconto con un mistero da risolvere e un investigatore"), ("il racconto di fantascienza", "racconto ambientato nel futuro, con scienza e tecnologia"),
          ("il racconto d’avventura", "racconto pieno di viaggi, pericoli e imprese"), ("il racconto horror", "racconto che vuole suscitare paura"),
          ("il diario", "testo in prima persona con la data, dove si annotano fatti ed emozioni"), ("la biografia", "racconto della vita di una persona scritto da un altro"),
          ("l’autobiografia", "racconto della propria vita scritto da chi l’ha vissuta"), ("la lettera", "testo scritto a un destinatario, con data, saluti e firma")]
ESEMPI_T = {"i testi regolativi": ["Mescola la farina con le uova.", "Prima di attraversare, guarda a destra e a sinistra.", "È vietato correre nei corridoi.",
                                   "Accendi il forno a 180 gradi.", "Gira a destra dopo la chiesa.", "Lavati le mani prima di mangiare."],
            "i testi informativi": ["Il gufo è un uccello notturno.", "Roma è la capitale d’Italia.", "L’acqua bolle a cento gradi.",
                                    "Il Po è il fiume più lungo d’Italia.", "Le api producono il miele.", "La Luna gira intorno alla Terra."],
            "i testi argomentativi": ["Secondo me la scuola dovrebbe iniziare più tardi, perché i ragazzi dormirebbero di più.", "Penso che i compiti nel fine settimana siano troppi.",
                                      "Sono convinto che le biciclette siano il mezzo migliore in città.", "A mio parere bisognerebbe piantare più alberi nei parchi.",
                                      "Credo che leggere sia più utile che guardare la televisione.", "Ritengo che gli animali non debbano vivere in gabbia."]}
POESIA = [("il verso", "ogni riga di una poesia"), ("la strofa", "un gruppo di versi separato dagli altri da uno spazio"), ("la rima", "l’uguaglianza di suoni alla fine di due versi, dalla vocale accentata in poi"),
          ("la rima baciata", "schema AABB"), ("la rima alternata", "schema ABAB"), ("la rima incrociata", "schema ABBA"), ("il poeta", "l’autore di una poesia"),
          ("il titolo", "il nome della poesia, che spesso ne anticipa il tema"), ("il verso libero", "verso senza un numero fisso di sillabe e senza rima"),
          ("la similitudine", "paragone con «come»"), ("la metafora", "paragone senza «come»"), ("la personificazione", "dare caratteristiche umane a cose o animali")]
FIG5 = [r for r in B.FIGURE if r[1] in ("similitudine", "metafora", "personificazione", "onomatopea", "iperbole")]


def UNITS(grade):
    return [
        I("G", "congiuntivo-e-condizionale", "Il congiuntivo e il condizionale", "Congiuntivo e condizionale",
          "Conoscere i modi finiti e indefiniti del verbo; coniugare e usare il congiuntivo e il condizionale presente.",
          "i modi del verbo, congiuntivo presente e imperfetto, condizionale presente",
          "Penso che tu sia bravo. Vorrei un gelato.", "Il congiuntivo esprime dubbio o desiderio; il condizionale una condizione o una richiesta gentile.",
          ["I modi finiti sono indicativo, congiuntivo, condizionale e imperativo. I modi indefiniti sono infinito, participio e gerundio.",
           "Il congiuntivo si usa dopo verbi come penso, credo, spero, voglio che: Penso che Luca sia a casa.",
           "Il condizionale esprime un’azione che dipende da una condizione o una richiesta gentile: Verrei, se potessi. Vorrei un bicchiere d’acqua."],
          [("Penso che tu ____ ragione. (avere)", ["Dopo «penso che» → congiuntivo."], "abbia"), ("Io ____ volentieri al mare. (andare, condizionale)", ["Condizionale presente, io."], "andrei")],
          [("Dire «penso che tu hai ragione».", "Dopo penso che si usa il congiuntivo: tu abbia."), ("Dire «se potrei, verrei».", "Dopo se si usa il congiuntivo: se potessi, verrei.")],
          [("Quando si usa il congiuntivo?", "Per esprimere dubbi, opinioni, desideri e speranze, soprattutto dopo verbi come pensare, credere, sperare, volere che."),
           ("Come si chiede in modo gentile?", "Con il condizionale: vorrei, potresti, mi daresti…")],
          lambda K: std5(K, [("Coniuga il verbo", [(K.F(G.coniuga, ["cong", "congimp", "cond"]), 20)]),
                             ("Quale modo e tempo?", [(K.F(G.tempo_di, ["pres", "imp", "fut", "cong", "congimp", "cond"]), 20)]),
                             ("I modi del verbo", MODI, "Che cosa esprime il modo {k}?", "Quale modo {v}?")],
                         ["Il congiuntivo esprime dubbio o desiderio.", "«Vorrei» è condizionale presente.", "Dopo «penso che» si usa il congiuntivo.",
                          "L’infinito è un modo indefinito.", "«Che io sia» è congiuntivo presente.", "Il condizionale si usa per chiedere in modo gentile.",
                          "L’imperativo esprime un ordine."],
                         [("Si dice «penso che tu hai ragione».", "Si dice penso che tu abbia ragione."), ("«Vorrei» è congiuntivo.", "È condizionale."),
                          ("Si dice «se potrei, verrei».", "Si dice se potessi, verrei."), ("Il gerundio è un modo finito.", "È un modo indefinito."),
                          ("L’indicativo esprime dubbi.", "Esprime fatti reali."), ("«Andrei» è futuro.", "È condizionale presente.")],
                         "il congiuntivo e il condizionale", mix=[(K.F(G.coniuga, ["cong", "cond"]), 10), (K.F(G.persona_di, ["cond", "congimp"]), 10)])),
        I("G", "forma-attiva-passiva-e-riflessiva", "Forma attiva, passiva e riflessiva", "Attiva e passiva",
          "Distinguere verbi transitivi e intransitivi e trasformare le frasi dalla forma attiva alla forma passiva; riconoscere la forma riflessiva.",
          "verbi transitivi e intransitivi, forma attiva, passiva e riflessiva",
          "Il gatto mangia il topo → Il topo è mangiato dal gatto.", "Solo i verbi transitivi hanno la forma passiva: essere + participio + da chi compie l’azione.",
          ["Il verbo transitivo ha un complemento oggetto (mangio la mela); quello intransitivo no (dormo).",
           "Nella forma passiva il complemento oggetto diventa soggetto: La mela è mangiata da Luca. Il verbo essere va nello stesso tempo della frase attiva.",
           "Nella forma riflessiva il soggetto compie e riceve l’azione: Luca si lava."],
          [("Passiva di «La nonna prepara la torta»?", ["Torta → soggetto, nonna → complemento d’agente."], "La torta è preparata dalla nonna."),
           ("«dormire» è transitivo?", ["Non ha complemento oggetto."], "no, è intransitivo")],
          [("Cambiare il tempo nel passaggio al passivo.", "Se l’attiva è al presente, anche la passiva: è mangiata."),
           ("Dimenticare l’accordo del participio.", "La torta è preparata, i biscotti sono preparati.")],
          [("Tutti i verbi hanno la forma passiva?", "No, solo i verbi transitivi."),
           ("Che cos’è il complemento d’agente?", "Indica chi compie l’azione nella frase passiva: è introdotto da «da».")],
          lambda K: std5(K, [("Trasforma in passiva", [(K.F(passiva), 20)]), ("Transitivi e intransitivi", TRANS, "Quale verbo è tra {g}?", "Quale verbo non è tra {g}?"),
                             ("Attiva, passiva o riflessiva?", FORME, "Quale frase è tra {g}?", "Quale frase non è tra {g}?")],
                         ["Solo i verbi transitivi hanno la forma passiva.", "«Dormire» è un verbo intransitivo.", "«Il topo è mangiato dal gatto» è una frase passiva.",
                          "«Luca si lava» è in forma riflessiva.", "Il complemento d’agente è introdotto da «da».", "Nella passiva si usa il verbo essere.",
                          "«Mangiare» è un verbo transitivo."],
                         [("Tutti i verbi hanno la forma passiva.", "Solo i transitivi."), ("«Partire» è un verbo transitivo.", "È intransitivo."),
                          ("Nella forma passiva si usa il verbo avere.", "Si usa il verbo essere."), ("«Anna si pettina» è una frase passiva.", "È riflessiva."),
                          ("Il complemento d’agente è introdotto da «con».", "È introdotto da «da»."), ("«La cena è preparata dalla mamma» è in forma attiva.", "È in forma passiva.")],
                         "la forma del verbo", mix=[(K.F(passiva), 20)])),
        I("G", "l-analisi-logica", "L’analisi logica", "L’analisi logica",
          "Fare l’analisi logica di una frase: soggetto, predicato verbale e nominale, complemento oggetto e complementi indiretti (specificazione, termine, luogo, tempo, mezzo, compagnia, modo, causa, agente).",
          "soggetto, predicato e i principali complementi",
          "Ogni complemento risponde a una domanda.", "Di chi? specificazione. A chi? termine. Dove? luogo. Come? modo. Perché? causa. Da chi? agente.",
          ["Si trova prima il predicato (il verbo), poi il soggetto (chi compie l’azione).",
           "Poi si cercano i complementi facendo le domande: che cosa? di chi? a chi? dove? quando? con che cosa? con chi? come? perché?",
           "Nella frase passiva chi compie l’azione è il complemento d’agente: La lettera è scritta da Marta."],
          [("«con calma» in «Luca parla con calma»?", ["Come parla? Con calma."], "complemento di modo"), ("«per il freddo» in «Tremavano per il freddo»?", ["Perché tremavano?"], "complemento di causa")],
          [("Confondere complemento di mezzo e di compagnia.", "Con che cosa? è mezzo; con chi? è compagnia."), ("Confondere complemento d’agente e di luogo.", "Da Marta (persona che agisce) è agente; da Roma (luogo) è luogo.")],
          [("Da dove parto per l’analisi logica?", "Dal predicato: poi trovi il soggetto e infine i complementi."),
           ("Il soggetto può mancare?", "Sì, può essere sottinteso: (Noi) andiamo al mare.")],
          lambda K: std5(K, [("Che funzione ha?", [(K.F(G.logica, B.LOG_BASE + ["complemento di modo", "complemento di causa", "complemento d’agente"], False), 20)]),
                             ("Trova il complemento", [(K.F(G.logica, B.LOG_BASE + ["complemento di modo", "complemento di causa", "complemento d’agente"], True), 20)]),
                             ("A quale domanda risponde?", [(K.P([("il complemento di modo", "come? in che modo?"), ("il complemento di causa", "perché? per quale motivo?"),
                                                                  ("il complemento d’agente", "da chi è compiuta l’azione?"), ("il complemento di specificazione", "di chi? di che cosa?"),
                                                                  ("il complemento di termine", "a chi? a che cosa?"), ("il complemento di luogo", "dove?"), ("il complemento di tempo", "quando?"),
                                                                  ("il complemento di mezzo", "con che cosa?"), ("il complemento di compagnia", "con chi?"), ("il complemento oggetto", "chi? che cosa?")],
                                                                 "A quale domanda risponde {k}?", "Quale complemento risponde alla domanda «{v}»?"), 20)])],
                         ["Il complemento di modo risponde a «come?».", "Il complemento di causa risponde a «perché?».", "Il complemento d’agente si trova nelle frasi passive.",
                          "Il predicato nominale contiene il verbo essere.", "Il soggetto può essere sottinteso.", "Il complemento di compagnia risponde a «con chi?».",
                          "Il complemento oggetto non ha preposizione."],
                         [("Il complemento di causa risponde a «come?».", "Risponde a «perché?»."), ("Il complemento d’agente si trova nelle frasi attive.", "Si trova nelle frasi passive."),
                          ("«Con la penna» è complemento di compagnia.", "È complemento di mezzo."), ("Il soggetto non può mai mancare.", "Può essere sottinteso."),
                          ("«Da Marta» in «La lettera è scritta da Marta» è complemento di luogo.", "È complemento d’agente."),
                          ("Il complemento oggetto è introdotto da «di».", "Non ha preposizione.")],
                         "l’analisi logica")),
        I("S", "discorso-diretto-e-indiretto", "Discorso diretto e indiretto", "Discorso diretto e indiretto",
          "Riconoscere e usare il discorso diretto e indiretto, con la punteggiatura e i verbi che introducono le parole dei personaggi.",
          "trasformare il discorso diretto in indiretto e usare i verbi dichiarativi",
          "Diretto tra virgolette, indiretto con «che».", "Nell’indiretto cambiano persone, pronomi e possessivi; spariscono virgolette e due punti.",
          ["Il discorso diretto riporta le parole esatte, tra virgolette e dopo i due punti: Anna disse: «Sono stanca».",
           "Il discorso indiretto riferisce le parole con «che», «se» o «di»: Anna disse che era stanca.",
           "Cambiano le persone (io → lui/lei), i pronomi (mi → gli/le) e i possessivi (mio → suo). Le domande diventano «se…» senza punto interrogativo."],
          [("Indiretto di «Marco dice: «Vado al parco.»»?", ["io → lui"], "Marco dice che va al parco."), ("Indiretto di «Sara chiede: «Dove sei?»»?", ["Domanda → senza punto interrogativo."], "Sara chiede dove sono.")],
          [("Lasciare il punto interrogativo nel discorso indiretto.", "Nell’indiretto la domanda non ha il punto interrogativo."),
           ("Non cambiare il possessivo: «Matteo dice che il mio cane…».", "Il possessivo cambia: il suo cane.")],
          [("Come si trasforma un ordine?", "Con «di» + infinito: La maestra dice: «Aprite il libro» → La maestra dice di aprire il libro."),
           ("Che cosa sono i verbi dichiarativi?", "Sono i verbi che introducono le parole: dire, chiedere, rispondere, esclamare, sussurrare, gridare.")],
          lambda K: std5(K, [("Dal diretto all’indiretto", [(K.B([("Trasforma in discorso indiretto: %s" % g(a), b, c, "Nel discorso indiretto cambiano persone, pronomi e possessivi e non ci sono virgolette.") for a, b, c in DISC]), 20)]),
                             ("Il verbo giusto", [(K.B([("Completa: %s" % q, a, w, e) for q, a, w, e in VERBI_D]), 10),
                                                   (K.B([("Quale frase riporta in modo indiretto %s?" % g(a), b, c, "Il discorso indiretto si introduce con «che», «se» o «di», senza virgolette.") for a, b, c in DISC[10:]]), 10)]),
                             ("La punteggiatura", [(K.B([("Quale frase è punteggiata correttamente?", a, b, "La punteggiatura corretta è: %s" % a) for a, b in PUNT_B]), 20)])],
                         ["Il discorso diretto riporta le parole esatte.", "Il discorso diretto si scrive tra virgolette.", "Nel discorso indiretto non ci sono virgolette.",
                          "«Luca dice che ha fame» è un discorso indiretto.", "Nel discorso indiretto il possessivo «mio» può diventare «suo».", "«Chiese» introduce una domanda.",
                          "I due punti possono introdurre il discorso diretto."],
                         [("Il discorso indiretto si scrive tra virgolette.", "Si scrive senza virgolette."), ("Nel discorso indiretto la domanda ha il punto interrogativo.", "Non ce l’ha."),
                          ("«Anna disse: «Sono stanca»» è un discorso indiretto.", "È diretto."), ("Nel discorso indiretto le persone non cambiano mai.", "Le persone cambiano."),
                          ("«Esclamò» si usa per le domande.", "Si usa per le esclamazioni."), ("Un ordine diventa «che» + imperativo.", "Diventa «di» + infinito.")],
                         "il discorso diretto e indiretto", mix=[(K.B([("Trasforma in discorso indiretto: %s" % g(a), b, c, "Cambiano persone e possessivi, spariscono le virgolette.") for a, b, c in DISC]), 2),
                                                                 (K.P(PUNT, "A che cosa serve {k}?", "Quale segno {v}?"), 18)])),
        I("L", "i-tipi-di-testo", "I tipi di testo e i generi narrativi", "Tipi di testo",
          "Riconoscere i diversi tipi di testo (narrativo, descrittivo, regolativo, informativo, argomentativo, poetico) e i generi narrativi.",
          "tipi di testo, scopo del testo e generi narrativi",
          "Ogni testo ha uno scopo.", "Il regolativo dà istruzioni, l’informativo informa, l’argomentativo sostiene un’opinione.",
          ["Per capire il tipo di testo chiediti: a che cosa serve? Raccontare, descrivere, dare istruzioni, informare, convincere, emozionare.",
           "Il testo regolativo usa l’imperativo o l’infinito (Mescola, Mescolare). L’argomentativo usa espressioni come «secondo me», «penso che».",
           "I generi narrativi sono fiaba, favola, leggenda, mito, giallo, fantascienza, avventura, horror."],
          [("«Accendi il forno a 180 gradi» è un testo…", ["Dà un’istruzione."], "regolativo"), ("Racconto breve con animali e morale?", ["Esopo e Fedro."], "la favola")],
          [("Confondere fiaba e favola.", "La favola ha animali e una morale, la fiaba ha magia e un lieto fine."),
           ("Pensare che ogni testo con informazioni sia argomentativo.", "L’argomentativo sostiene un’opinione, l’informativo dà solo informazioni.")],
          [("Che differenza c’è tra leggenda e mito?", "Il mito parla di dèi e spiega l’origine del mondo; la leggenda parte da un fatto o luogo reale."),
           ("Che cos’è la morale?", "È l’insegnamento che si ricava da una favola.")],
          lambda K: std5(K, [("Lo scopo del testo", TIPI_T, "Che cosa fa {k}?", "Quale testo {v}?"), ("I generi narrativi", GENERI, "Che cos’è {k}?", "Come si chiama {v}?"),
                             ("Che testo è?", ESEMPI_T, "Quale frase è tra {g}?", "Quale frase non è tra {g}?")],
                         ["Il testo regolativo dà istruzioni.", "La favola ha una morale.", "Il testo argomentativo sostiene un’opinione.", "Il giallo ha un mistero da risolvere.",
                          "La fiaba ha elementi magici.", "Il diario è scritto in prima persona.", "Il mito racconta di dèi ed eroi."],
                         [("Il testo regolativo racconta fatti inventati.", "Dà istruzioni."), ("La favola non ha morale.", "Ha una morale."),
                          ("L’autobiografia è scritta da un’altra persona.", "La scrive chi ha vissuto i fatti."), ("Il testo informativo esprime opinioni personali.", "Dà informazioni."),
                          ("Il mito è ambientato nel futuro.", "La fantascienza è ambientata nel futuro."), ("La lettera non ha destinatario.", "Ha sempre un destinatario.")],
                         "i tipi di testo")),
        I("L", "la-poesia", "La poesia: versi, strofe, rime e figure", "La poesia",
          "Riconoscere versi, strofe e rime (baciata, alternata, incrociata) e le principali figure: similitudine, metafora, personificazione, onomatopea, iperbole.",
          "verso, strofa, rima e figure retoriche semplici",
          "La poesia è scritta in versi.", "Rima baciata AABB, alternata ABAB, incrociata ABBA.",
          ["Ogni riga di una poesia è un verso; un gruppo di versi è una strofa.",
           "Due versi fanno rima quando finiscono con gli stessi suoni dalla vocale accentata: cuore – amore.",
           "Le figure retoriche rendono il testo più vivo: similitudine (forte come un leone), metafora (sei un leone), personificazione (la luna sorride)."],
          [("Rima di: mare, cuore, stare, fiore?", ["A B A B"], "alternata"), ("«Sei forte come un leone»", ["C’è «come»."], "similitudine")],
          [("Pensare che «mare» e «mamma» facciano rima.", "La rima vuole suoni uguali dalla vocale accentata: mare – andare."),
           ("Confondere similitudine e metafora.", "La similitudine ha «come», la metafora no.")],
          [("Tutte le poesie hanno la rima?", "No: molte poesie moderne sono in versi liberi, senza rima."),
           ("Che cos’è una strofa?", "Un gruppo di versi separato dagli altri da una riga vuota.")],
          lambda K: std5(K, [("Che rima è?", [(K.F(G.rima), 20)]), ("Fa rima con…", [(K.F(G.rima_con), 20)]),
                             ("Le figure retoriche", FIG5, "Quale figura retorica c’è in «{k}»?", "Quale esempio contiene una {v}?")],
                         ["Ogni riga di una poesia è un verso.", "Un gruppo di versi è una strofa.", "La rima baciata ha lo schema AABB.", "«Cuore» e «amore» fanno rima.",
                          "La similitudine usa «come».", "Nella personificazione una cosa si comporta come una persona.", "Molte poesie moderne non hanno rima."],
                         [("La rima alternata ha lo schema ABBA.", "Ha lo schema ABAB."), ("La metafora usa sempre «come».", "La metafora non usa «come»."),
                          ("Ogni riga di una poesia è una strofa.", "È un verso."), ("Tutte le poesie hanno la rima.", "Esistono poesie in versi liberi."),
                          ("«Mare» e «fiore» fanno rima.", "Non hanno gli stessi suoni finali."), ("L’onomatopea è un paragone.", "Imita un suono.")],
                         "la poesia", mix=[(K.P(POESIA, "Che cos’è {k}?", "Come si chiama {v}?"), 20)])),
        I("V", "lessico-e-dizionario", "Il lessico e il dizionario", "Lessico e dizionario",
          "Usare il dizionario, capire il significato delle parole nel contesto (parole polisemiche e omonime) e i prefissi e suffissi più comuni.",
          "ordine alfabetico, significati delle parole, prefissi e suffissi",
          "Nel dizionario le parole sono in ordine alfabetico.", "Una parola può avere più significati: il contesto ci dice quale.",
          ["Nel dizionario i nomi e gli aggettivi si cercano al singolare maschile, i verbi all’infinito.",
           "Molte parole hanno più significati (polisemia): la «penna» per scrivere e la «penna» dell’uccello.",
           "I prefissi stanno davanti alla parola (ri-, pre-, s-), i suffissi dopo (-aio, -ista, -mente)."],
          [("Come cerco «andavamo» nel dizionario?", ["Si cerca l’infinito."], "andare"), ("Che cosa significa il prefisso «ri-» in «rileggere»?", ["di nuovo"], "di nuovo")],
          [("Cercare un verbo coniugato nel dizionario.", "Si cerca all’infinito: «corsero» → correre."), ("Pensare che una parola abbia sempre un solo significato.", "Molte parole hanno più significati.")],
          [("Come si cercano i nomi plurali?", "Al singolare: «alberi» → albero."),
           ("Che cosa significa il suffisso «-ista»?", "Indica chi fa un mestiere o un’attività: dentista, pianista.")],
          lambda K: std5(K, [("Il dizionario", [(K.F(G.infinito_di, ["imp", "rem", "fut"]), 10), (K.F(lemma), 10)]),
                             ("Prefissi e suffissi", AFFISSI, "Che cosa significa {k}?", "Quale prefisso o suffisso significa «{v}»?"),
                             ("Un significato o tanti?", POLI, "Che cosa significa {k}?", None, dict(match=False))],
                         ["Nel dizionario le parole sono in ordine alfabetico.", "I verbi si cercano all’infinito.", "«Ri-» significa «di nuovo».", "Una parola può avere più significati.",
                          "«-oso» significa «pieno di».", "I nomi si cercano al singolare.", "«Pre-» significa «prima»."],
                         [("I verbi si cercano coniugati alla prima persona.", "Si cercano all’infinito."), ("«Ri-» significa «contro».", "Significa «di nuovo»."),
                          ("I nomi si cercano al plurale.", "Si cercano al singolare."), ("Ogni parola ha un solo significato.", "Molte parole hanno più significati."),
                          ("«Pre-» significa «dopo».", "Significa «prima»."), ("Nel dizionario le parole sono in ordine di lunghezza.", "Sono in ordine alfabetico.")],
                         "il lessico")),
    ]


LEMMI = [("alberi", "albero"), ("bella", "bello"), ("corsero", "correre"), ("lupi", "lupo"), ("mangiò", "mangiare"), ("verdi", "verde"),
         ("bambine", "bambino"), ("ebbero", "avere"), ("fummo", "essere"), ("dissero", "dire"), ("amiche", "amico"), ("felici", "felice"),
         ("uova", "uovo"), ("uomini", "uomo"), ("rosse", "rosso"), ("fecero", "fare"), ("vennero", "venire"), ("parlavano", "parlare")]


def lemma(R):
    w, a = R.choice(LEMMI)
    pool = [x for _, x in LEMMI if x != a]
    st = a[:-1]
    bad = [w] + R.sample(pool, 2)
    return it("Quale parola devi cercare nel dizionario per trovare %s?" % g(w), a, bad,
              "Nel dizionario i nomi e gli aggettivi sono al singolare maschile, i verbi all’infinito: %s → %s." % (w, a))


AFFISSI = [("il prefisso «ri-» (rileggere)", "di nuovo"), ("il prefisso «pre-» (preistoria)", "prima"), ("il prefisso «s-» (scontento)", "il contrario"),
           ("il prefisso «sotto-» (sottomarino)", "sotto"), ("il prefisso «super-» (supermercato)", "sopra, molto grande"), ("il prefisso «extra-» (extraterrestre)", "fuori"),
           ("il prefisso «inter-» (internazionale)", "tra"), ("il prefisso «anti-» (antipasto)", "prima di, davanti"), ("il suffisso «-aio» (fornaio)", "chi fa un mestiere o vende qualcosa"),
           ("il suffisso «-oso» (coraggioso)", "pieno di, che ha"), ("il suffisso «-mente» (lentamente)", "in modo"), ("il suffisso «-eria» (pizzeria)", "il negozio, il luogo"),
           ("il suffisso «-abile» (lavabile)", "che si può"), ("il suffisso «-ezza» (bellezza)", "la qualità astratta"), ("il prefisso «dis-» (disordine)", "il contrario"),
           ("il prefisso «semi-» (semicerchio)", "metà")]
POLI = [("penna", "Ho scritto con la penna blu. → oggetto per scrivere"), ("penna", "Il pavone ha una penna colorata. → piuma degli uccelli"),
        ("riso", "Mangio il riso con le verdure. → cereale"), ("riso", "Il suo riso era contagioso. → il ridere"),
        ("pesca", "Mangio una pesca matura. → frutto"), ("pesca", "Il nonno va a pesca sul lago. → attività di pescare"),
        ("lira", "Il poeta suonava la lira. → antico strumento musicale"), ("lira", "Prima dell’euro si usava la lira. → antica moneta italiana"),
        ("riccio", "Il riccio ha gli aculei. → animale"), ("riccio", "Ha i capelli ricci. → arricciato"),
        ("vite", "La vite dà l’uva. → pianta"), ("vite", "Avvita bene la vite. → piccolo pezzo di metallo"),
        ("collo", "La giraffa ha il collo lungo. → parte del corpo"), ("collo", "Il postino porta un collo pesante. → pacco"),
        ("mira", "Ha una buona mira con l’arco. → capacità di colpire il bersaglio"), ("mira", "Lei mira il bersaglio. → punta l’arma verso"),
        ("calcio", "Giochiamo a calcio. → sport con il pallone"), ("calcio", "Il latte contiene calcio. → sostanza che rinforza le ossa"),
        ("porta", "Chiudi la porta della cucina. → apertura per entrare in una stanza"), ("porta", "Luca porta lo zaino sulle spalle. → tiene con sé mentre cammina"),
        ("lama", "La lama del coltello è affilata. → parte che taglia"), ("lama", "Il lama vive sulle Ande. → animale"),
        ("boa", "Il boa è un grosso serpente. → animale"), ("boa", "Nuoto fino alla boa. → galleggiante nel mare")]
POLI = [("«%s» nella frase «%s»" % (a, b.split(" → ")[0]), b.split(" → ")[1]) for a, b in POLI]
