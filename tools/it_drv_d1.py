# -*- coding: utf-8 -*-
"""Quiz patente B, parte 1: segnali di pericolo, precedenza, divieto, obbligo, indicazione, semafori, agenti e segnaletica orizzontale (drv.py it segnaletica)."""
import drv
import it_drv_signs as S
import it_drv_q as Q
from sci_common import item
from us_dmv import near

PERICOLO, PREC = S.keys("pericolo"), S.keys("precedenza")
DIV, OBB, IND = S.keys("divieto"), S.keys("obbligo"), S.keys("indicazione")
ALL = list(S.SIGNS)
GIORNI = ["lunedì", "martedì", "mercoledì", "giovedì", "venerdì", "sabato", "domenica"]


def U(*a, **k):
    return drv.U("it", *a, **k)


def ctx(f, opts):
    def g(R, lv):
        it = f(R, lv)
        if it:
            c = R.choice(opts)
            if c:
                it["q"] = c + " " + it["q"]
        return it
    g.__name__ = f.__name__
    return g


def pick3(R, ws, a):
    w = [x for x in dict.fromkeys(ws) if x != a]
    R.shuffle(w)
    return w[:3] if len(w) >= 3 else None


GEN = ["", "Guidi un’automobile.", "Hai due passeggeri.", "Guidi un’auto presa in prestito.", "Fai una guida con il tuo istruttore.",
       "Fai una guida con la tua istruttrice.", "Stai andando al lavoro.", "Torni dalle vacanze."]
GENP = ["", "Guidi un’automobile.", "Hai due passeggeri.", "Guidi un’auto presa in prestito.", "Stai andando al lavoro.", "Torni dalle vacanze.",
        "Vai a trovare degli amici."]
WX = ["", "È notte.", "Piove.", "C’è nebbia.", "È mattina presto.", "Il sole è basso e abbaglia."]


# ---------- velocità: punti e sospensione (art. 142 del Codice della strada) ----------
def speed_pen(over):
    """(punti, sospensione)"""
    if over <= 10:
        return 0, None
    if over <= 40:
        return 3, None
    if over <= 60:
        return 6, "da 1 a 3 mesi"
    return 10, "da 6 a 12 mesi"


def pts(p):
    return "nessun punto" if p == 0 else ("1 punto" if p == 1 else "%d punti" % p)


# ================================================================ segnali di pericolo
PER_QA = [
    ("Che forma hanno i segnali di pericolo?", "Un triangolo con il vertice in alto e il bordo rosso", ["Un cerchio con il bordo rosso", "Un triangolo con il vertice in basso",
     "Un quadrato con il fondo blu"], "I segnali di pericolo sono triangoli con il vertice in alto, fondo bianco e bordo rosso."),
    ("A che distanza dal pericolo si trova di norma un segnale di pericolo fuori dai centri abitati?", "A circa 150 metri", ["A circa 20 metri", "A circa 500 metri",
     "Proprio nel punto del pericolo"], "Fuori dai centri abitati il segnale è posto di norma a 150 m dal pericolo; nei centri abitati la distanza può essere minore."),
    ("Che cosa ti chiede un segnale di pericolo?", "Di essere più attento e di adattare la velocità", ["Di fermarti subito", "Di suonare il clacson",
     "Di accendere gli abbaglianti"], "Un segnale di pericolo non vieta nulla: chiede attenzione e una velocità adatta."),
    ("Sotto un segnale di pericolo c’è un pannello integrativo «300 m». Che cosa indica?", "Che il pericolo inizia a circa 300 metri",
     ["Che il pericolo dura 300 metri", "Che il limite è 30 km/h", "Che bisogna tenere 300 metri di distanza"],
     "Il pannello integrativo di distanza indica a quanti metri si trova il pericolo."),
    ("Sotto un segnale di pericolo c’è un pannello integrativo «estesa 2 km». Che cosa indica?", "Che il pericolo continua per circa 2 chilometri",
     ["Che il pericolo inizia fra 2 chilometri", "Che il limite è 20 km/h", "Che c’è un’uscita fra 2 chilometri"],
     "Il pannello di estesa indica la lunghezza del tratto pericoloso."),
    ("Che cosa fai al segnale «Bambini» vicino a una scuola?", "Rallento e sono pronto a fermarmi", ["Suono il clacson per far spostare i bambini",
     "Accelero per passare in fretta", "Accendo le luci di emergenza"], "I bambini possono sbucare tra le auto. Andare piano permette di fermarsi in tempo."),
    ("Un capriolo attraversa davanti a te. Che cosa fai?", "Freno con decisione tenendo le ruote diritte", ["Sterzo con forza", "Accelero per passare prima",
     "Chiudo gli occhi e aspetto"], "Una sterzata brusca può portarti contro un albero o nella corsia opposta. Meglio frenare tenendo la traiettoria."),
    ("Quando attraversano più spesso gli animali selvatici?", "All’alba e al tramonto", ["A mezzogiorno", "Solo d’inverno", "Solo quando piove"],
     "Il rischio di urtare un animale selvatico è più alto al sorgere e al tramonto del sole."),
    ("Che cosa significa il segnale «Strada sdrucciolevole»?", "La strada può essere scivolosa, soprattutto con la pioggia", ["C’è un autolavaggio",
     "Le gomme invernali sono obbligatorie", "Il sorpasso è vietato"], "Rallenta ed evita frenate e sterzate brusche."),
    ("Che cosa fai prima di una discesa pericolosa?", "Scalo marcia prima della discesa e uso il freno motore", ["Metto in folle per risparmiare",
     "Freno di continuo fino in fondo", "Inserisco la marcia più alta"],
     "Il freno motore trattiene l’auto. Frenare di continuo surriscalda i freni, che diventano meno efficaci."),
    ("Di che colore è il fondo dei segnali di pericolo temporanei, per esempio per i lavori?", "Giallo", ["Bianco", "Blu", "Verde"],
     "I segnali temporanei hanno il fondo giallo e prevalgono sui segnali permanenti."),
    ("Che cosa indica la croce di Sant’Andrea?", "Un passaggio a livello senza barriere; i treni hanno la precedenza", ["Un incrocio in cui hai la precedenza",
     "Un divieto di svolta", "La fine di tutti i divieti"], "Davanti alla croce di Sant’Andrea ti fermi se arriva un treno e attraversi solo a binari liberi."),
    ("Che cosa fai quando le luci rosse di un passaggio a livello lampeggiano?", "Mi fermo: sta arrivando un treno", ["Passo in fretta prima che scendano le barriere",
     "Rallento ma continuo", "Suono il clacson e passo"], "Le luci rosse lampeggianti annunciano l’arrivo di un treno: è obbligatorio fermarsi."),
]
PER_TF = [
    "i segnali di pericolo sono triangoli con il vertice rivolto verso [l’alto|il basso|sinistra|destra]",
    "fuori dai centri abitati, un segnale di pericolo è posto di norma a [150|20|500|1.000] metri dal pericolo",
    "nei centri abitati, la distanza tra il segnale di pericolo e il pericolo può essere [minore di 150 metri|sempre di 500 metri|sempre di 1 chilometro|maggiore di 300 metri]",
    "il rischio di incontrare animali selvatici è più alto [all’alba e al tramonto|a mezzogiorno|solo d’estate|solo nelle notti di luna piena]",
    "su una strada sdrucciolevole bisogna evitare [frenate e sterzate brusche|di rallentare|di tenere il volante con due mani|di guardare lontano]",
    "prima di una discesa pericolosa si [scala marcia|mette in folle|accelera|spegne il motore]",
    "un pannello integrativo di distanza sotto un segnale di pericolo indica [a quanti metri si trova il pericolo|la velocità massima|dove sostare|la durata dei lavori]",
    "i segnali per i lavori stradali hanno il fondo [giallo|bianco|blu|verde]",
    "a un passaggio a livello, le luci rosse lampeggianti annunciano [l’arrivo di un treno|la fine dei lavori|un parcheggio|una strada con precedenza]",
    "la croce di Sant’Andrea indica un passaggio a livello [senza barriere|con barriere|chiuso per sempre|riservato ai pedoni]",
    "davanti a un animale selvatico sulla strada conviene [frenare forte restando diritti|sterzare bruscamente|accelerare|chiudere gli occhi]",
    "il triangolo con la X nera annuncia un incrocio con [precedenza a destra|il tuo diritto di precedenza|uno stop|un senso vietato]",
    ("un segnale di pericolo chiede più attenzione", "un segnale di pericolo obbliga sempre a fermarsi"),
    ("in una strettoia bisogna aspettarsi di incrociare un altro veicolo", "in una strettoia hai sempre la precedenza"),
]

HAZ = [("altri-pericoli", "Un pericolo senza segnale specifico"), ("bambini", "Bambini che possono attraversare"), ("animali-selvatici", "Animali selvatici"),
       ("strada-sdrucciolevole", "Una strada scivolosa"), ("lavori", "Lavori in corso"), ("attraversamento-pedonale", "Un attraversamento pedonale"),
       ("ciclisti", "Ciclisti che attraversano"), ("pl-senza-barriere", "Un passaggio a livello senza barriere"), ("pl-barriere", "Un passaggio a livello con barriere"),
       ("discesa", "Una discesa pericolosa"), ("strettoia", "Una carreggiata che si restringe"), ("strada-deformata", "Dossi o buche sulla strada"),
       ("semaforo", "Un semaforo"), ("curva-destra", "Una curva a destra"), ("doppia-curva", "Due curve, la prima a sinistra"),
       ("precedenza-destra", "Un incrocio con precedenza a destra"), ("circolazione-rotatoria", "Una circolazione rotatoria")]


def hazard(R, lv):
    k, a = R.choice(HAZ)
    w = near(R, [x[1] for x in HAZ if x[0] != k], a)
    return item(S.one(k) + "Di quale pericolo ti avvisa questo segnale?", a, w,
                "Segnale «%s»: %s." % (S.SIGNS[k]["name"], S.SIGNS[k]["meaning"]))


def dist_time(R, lv):
    """tempo per arrivare al pericolo (fuori dai centri abitati, 150 m)"""
    d = 150
    v = R.choice([50, 60, 70, 80, 90, 100, 110])
    k = R.choice(PERICOLO[:14])
    ms = v / 3.6
    s = round(d / ms)
    if s < 2:
        return None
    a = "Circa %d secondi" % s
    w = ["Circa %d secondi" % x for x in sorted({max(1, s - 3), s + 3, s * 2, max(1, s // 2), s + 6}) if x != s]
    R.shuffle(w)
    return item(S.one(k) + "Viaggi a %d km/h fuori dal centro abitato e vedi questo segnale, posto alla distanza normale dal pericolo. "
                "In quanto tempo circa arrivi al pericolo se non rallenti?" % v,
                a, w[:3], "Il segnale è a circa 150 m dal pericolo. %d km/h ≈ %s m/s (si divide per 3,6). 150 ÷ %s ≈ %d secondi."
                % (v, ("%.1f" % ms).replace(".", ","), ("%.1f" % ms).replace(".", ","), s))


def dist_where(R, lv):
    k = R.choice(PERICOLO[:14])
    z = R.choice([None, None, 100, 200, 300, 400, 500, 800])
    if z:
        opts = ["Circa %d metri dopo il segnale" % x for x in (50, 100, 150, 200, 300, 400, 500, 800) if x != z]
        R.shuffle(opts)
        return item(S.one(k) + "Sotto questo segnale un pannello integrativo indica «%d m». Dove inizia il pericolo?" % z,
                    "Circa %d metri dopo il segnale" % z, opts[:3], "Il pannello di distanza indica dove si trova il pericolo: a circa %d m." % z)
    a = "Circa 150 metri prima del pericolo"
    w = ["Circa 30 metri prima del pericolo", "Proprio nel punto del pericolo", "Circa 1 chilometro prima del pericolo"]
    return item(S.one(k) + "Viaggi fuori dal centro abitato. Non c’è nessun pannello integrativo. Dove è posto di norma questo segnale?",
                a, w, "Fuori dai centri abitati i segnali di pericolo sono posti di norma a 150 m dal pericolo.")


# ================================================================ precedenza, divieto e obbligo
DIV_QA = [
    ("Che cosa devi fare a uno STOP?", "Fermarmi completamente alla linea e dare la precedenza, anche se la strada è libera",
     ["Fermarmi solo se arriva un veicolo", "Passare piano senza fermarmi se è libero", "Suonare il clacson e passare piano"],
     "Allo STOP la fermata è obbligatoria: ruote ferme alla linea di arresto, poi si dà la precedenza."),
    ("Che cosa devi fare al segnale «Dare precedenza»?", "Dare la precedenza e fermarmi solo se è necessario", ["Fermarmi sempre per tre secondi", "Accelerare per immettermi",
     "Suonare il clacson per avvisare"], "Al «Dare precedenza» ci si ferma solo se arriva un veicolo sulla strada che si incrocia."),
    ("Che forma ha il segnale «Dare precedenza»?", "Un triangolo con il vertice in basso", ["Un ottagono", "Un triangolo con il vertice in alto", "Un quadrato giallo"],
     "È l’unico segnale a forma di triangolo con il vertice in basso."),
    ("Che cosa indicano i segnali rotondi con il bordo rosso?", "Un divieto", ["Un obbligo", "Un pericolo", "Un’indicazione"],
     "I segnali rotondi con il bordo rosso vietano; quelli rotondi con il fondo blu obbligano."),
    ("Che cosa indicano i segnali rotondi con il fondo blu?", "Un obbligo", ["Un divieto", "Un pericolo", "Un luogo turistico"],
     "Un segnale rotondo blu obbliga, per esempio a svoltare a destra o a usare la pista ciclabile."),
    ("Con il segnale «Divieto di sosta» puoi fermarti per far scendere un passeggero?", "Sì, la fermata è permessa", ["No, è vietata anche la fermata",
     "Sì, ma solo di notte", "No, salvo con le luci di emergenza"], "Il divieto di sosta vieta la sosta, ma permette la fermata breve per far salire o scendere qualcuno."),
    ("Con il segnale «Divieto di fermata» puoi far scendere un passeggero?", "No, è vietata anche la fermata", ["Sì, per un minuto", "Sì, se resti al volante",
     "Sì, con le luci di emergenza"], "Il divieto di fermata vieta sia la fermata sia la sosta."),
    ("Che differenza c’è tra fermata e sosta?", "La fermata è una breve sospensione della marcia con il conducente presente e pronto a ripartire",
     ["La fermata dura sempre più di un’ora", "La sosta si fa con il motore acceso", "Non c’è nessuna differenza"],
     "La fermata è breve, per far salire o scendere persone o cose, con il conducente presente. Se il veicolo resta più a lungo, è sosta."),
    ("Fino a dove vale la precedenza data dal segnale con la barra nera verticale?", "Solo fino al prossimo incrocio", ["Fino alla fine del centro abitato",
     "Per 10 chilometri", "Fino al prossimo semaforo"],
     "L’intersezione con diritto di precedenza vale solo per il prossimo incrocio. Il quadrato giallo dà la precedenza su tutta la strada."),
    ("Che cosa significa il segnale «Via libera»?", "Finiscono tutti i divieti imposti prima, come un limite di velocità o il divieto di sorpasso",
     ["Non c’è più nessuna regola", "Finisce l’autostrada", "Non vale più la precedenza a destra"],
     "Dopo il segnale «Via libera» si applicano di nuovo le regole generali, per esempio 90 km/h su una strada extraurbana secondaria."),
    ("Con il segnale «Divieto di sorpasso» puoi sorpassare un ciclomotore?", "Sì, i veicoli a due ruote si possono sorpassare", ["No, nessun sorpasso è permesso",
     "Sì, ma solo oltre 90 km/h", "No, tranne di notte"], "Il divieto di sorpasso riguarda i veicoli a motore, salvo i veicoli a due ruote."),
    ("Che cosa indica il segnale rotondo blu con tre frecce in cerchio?", "Una rotatoria: si gira in senso antiorario", ["Un divieto di inversione",
     "Un parcheggio", "La fine dei divieti"], "Il segnale «Rotatoria» obbliga a girare intorno all’isola centrale in senso antiorario."),
    ("In una ZTL (zona a traffico limitato) chi può entrare negli orari indicati?", "Solo i veicoli autorizzati", ["Tutti i veicoli", "Solo i veicoli stranieri",
     "Tutti, se vanno piano"], "Nella ZTL possono entrare, negli orari indicati, solo i veicoli con autorizzazione; spesso le telecamere controllano gli accessi."),
    ("In una zona 30 puoi andare a 40 km/h se la strada è vuota?", "No, il limite di 30 km/h vale in tutta la zona", ["Sì, fino a 50 km/h", "Sì, di notte",
     "Sì, sulle strade larghe della zona"], "Il limite vale fino al segnale di fine zona."),
]
DIV_TF = [
    "allo STOP bisogna [fermarsi sempre|fermarsi solo se c’è traffico|rallentare senza fermarsi|fermarsi solo di notte]",
    "il segnale di STOP è un [ottagono|triangolo|cerchio|quadrato]",
    "il segnale «Dare precedenza» è un triangolo con il vertice rivolto verso [il basso|l’alto|sinistra|destra]",
    "i segnali rotondi con il bordo rosso [vietano|obbligano|avvisano di un pericolo|indicano un servizio]",
    "i segnali rotondi con il fondo blu [obbligano|vietano|avvisano di un pericolo|indicano un parcheggio]",
    "il segnale «Divieto di sosta» vieta [la sosta ma non la fermata|la fermata e la sosta|solo la fermata|il transito]",
    "il segnale «Divieto di fermata» vieta [la fermata e la sosta|solo la sosta|il sorpasso|il passaggio dei pedoni]",
    "nella rotatoria si gira in senso [antiorario|orario|libero|alternato]",
    "l’intersezione con diritto di precedenza (barra nera verticale) vale [solo per il prossimo incrocio|su tutta la strada|fino all’uscita dal paese|per i veicoli da destra]",
    "il quadrato giallo bordato di bianco indica [una strada con diritto di precedenza|un pericolo|un parcheggio|una zona 30]",
    "il divieto di sorpasso riguarda i veicoli a motore, salvo [i veicoli a due ruote|le auto|i camion|gli autobus]",
    "in una ZTL possono entrare negli orari indicati [solo i veicoli autorizzati|tutti i veicoli|solo i taxi stranieri|tutti, se vanno piano]",
    ("dopo il segnale «Via libera» valgono di nuovo i limiti generali di velocità", "dopo il segnale «Via libera» non c’è più nessun limite di velocità"),
    ("il limite di una zona 30 vale fino al segnale di fine zona", "il limite di una zona 30 vale solo fino al primo incrocio"),
]

LIMS = [30, 50, 70, 90, 110, 130]


def speed_scene(R, lv):
    lim = R.choice(LIMS)
    over = R.choice([4, 7, 9, 12, 15, 18, 22, 26, 31, 35, 39, 42, 46, 51, 55, 58, 62, 67, 74])
    v = lim + over
    p, susp = speed_pen(over)
    k = R.randrange(4)
    if k == 0:
        a = "Di %d km/h" % over
        w = ["Di %d km/h" % x for x in sorted({max(1, over - 3), over + 3, over + 7, max(1, over - 6), over + 10}) if x != over]
        R.shuffle(w)
        return item(S.one("limite-%d" % lim) + "Dopo questo segnale la tua velocità misurata è di %d km/h. Di quanto superi il limite?" % v, a, w[:3],
                    "%d − %d = %d km/h." % (v, lim, over))
    if k <= 2:
        young = k == 2 and p > 0
        pp = p * 2 if young else p
        a = pts(pp)[:1].upper() + pts(pp)[1:]
        w = [x for x in ["Nessun punto", "3 punti", "6 punti", "10 punti", "12 punti", "20 punti"] if x != a]
        R.shuffle(w)
        who = "Hai la patente da un anno (neopatentato). " if young else "Hai la patente da molti anni. "
        return item(S.one("limite-%d" % lim) + "%sViaggi a %d km/h (velocità misurata) dove questo segnale limita la velocità a %d km/h. Quanti punti perdi?"
                    % (who, v, lim), a, w[:3],
                    "Fino a 10 km/h oltre il limite: nessun punto; da 10 a 40: 3 punti; da 40 a 60: 6 punti; oltre 60: 10 punti. "
                    "Nei primi 3 anni di patente i punti tolti sono il doppio. Qui, %d km/h in più: %s." % (over, pts(pp)))
    if susp is None:
        a = "No, solo una multa" + (" e la perdita di punti" if p else "")
    elif over <= 60:
        a = "Sì, la patente è sospesa da 1 a 3 mesi"
    else:
        a = "Sì, la patente è sospesa da 6 a 12 mesi"
    opts = ["No, solo una multa", "No, solo una multa e la perdita di punti", "Sì, la patente è sospesa da 1 a 3 mesi",
            "Sì, la patente è sospesa da 6 a 12 mesi", "Sì, la patente è revocata subito"]
    w = pick3(R, opts, a)
    return item("Superi di %d km/h un limite di %d km/h (velocità misurata). Rischi la sospensione della patente?" % (over, lim), a, w,
                "Oltre 40 km/h in più, la patente è sospesa da 1 a 3 mesi; oltre 60 km/h in più, da 6 a 12 mesi. Qui: %d km/h in più." % over)


STAT = [("divieto-fermata", "Divieto di fermata"), ("divieto-sosta", "Divieto di sosta")]
WANT = [("far scendere un passeggero", "fermata"), ("far salire un bambino", "fermata"), ("scaricare delle scatole restando vicino all’auto", "fermata"),
        ("lasciare l’auto un’ora per fare la spesa", "sosta"), ("andare a comprare il pane lasciando l’auto", "sosta"),
        ("lasciare l’auto tutta la notte", "sosta"), ("mettere una valigia nel bagagliaio restando accanto all’auto", "fermata")]


def halt_scene(R, lv):
    key, nm = R.choice(STAT)
    want, x = R.choice(WANT)
    if key == "divieto-fermata":
        a, why = "No", "Il divieto di fermata vieta sia la fermata sia la sosta: non puoi fermarti nemmeno un istante."
    elif x == "fermata":
        a, why = "Sì", "È una fermata breve con il conducente presente. Il divieto di sosta vieta la sosta, non la fermata."
    else:
        a, why = "No", "Lasciare l’auto e allontanarsi è sosta. Il divieto di sosta la vieta."
    w = {"Sì": ["No", "Solo con le luci di emergenza accese", "Solo esponendo il disco orario"],
         "No": ["Sì", "Solo con le luci di emergenza accese", "Solo esponendo il disco orario"]}[a]
    return item(S.one(key) + "C’è questo segnale. Vuoi %s. È permesso?" % want, a, w, why)


ROUND = [("arrivi all’ingresso della rotatoria", "Dare la precedenza ai veicoli che girano già nella rotatoria"),
         ("vuoi prendere la prima uscita", "Mettere la freccia a destra e restare sulla corsia di destra"),
         ("vuoi prendere un’uscita più avanti", "Mettere la freccia a destra poco prima della tua uscita"),
         ("vuoi tornare indietro", "Fare il giro tenendo l’isola alla tua sinistra, poi freccia a destra prima dell’uscita")]


def roundabout(R, lv):
    i = R.randrange(len(ROUND))
    want, a = ROUND[i]
    w = pick3(R, [x[1] for x in ROUND if x[1] != a] + ["Passare prima dei veicoli che girano nella rotatoria", "Girare in senso orario intorno all’isola"], a)
    return item(S.one("rotatoria") + "Arrivi a una rotatoria con questo segnale e con il segnale «Dare precedenza» all’ingresso. Tu %s. Che cosa fai?" % want,
                a, w, "Con il «Dare precedenza» all’ingresso, i veicoli nella rotatoria hanno la precedenza. Si gira in senso antiorario "
                      "e si mette la freccia a destra prima di uscire.")


# ================================================================ indicazione, centri abitati e pannelli
IND_QA = [
    ("Qual è la velocità massima in un centro abitato se nessun segnale dice altro?", "50 km/h", ["30 km/h", "60 km/h", "70 km/h"],
     "Nei centri abitati il limite è 50 km/h, salvo segnali diversi (per esempio una zona 30, o 70 km/h su alcune strade)."),
    ("Da dove inizia il limite di 50 km/h del centro abitato?", "Dal segnale di inizio centro abitato", ["Dalle prime case", "Dal primo semaforo", "Dal centro del paese"],
     "Le regole del centro abitato valgono dal segnale di inizio, anche se non si vedono ancora case."),
    ("Qual è la velocità massima in autostrada con asfalto asciutto per chi ha la patente da molti anni?", "130 km/h", ["110 km/h", "120 km/h", "150 km/h"],
     "In autostrada il limite è 130 km/h; con pioggia o neve scende a 110 km/h."),
    ("Qual è la velocità massima su una strada extraurbana secondaria?", "90 km/h", ["70 km/h", "110 km/h", "100 km/h"],
     "Sulle strade extraurbane secondarie e locali il limite è 90 km/h."),
    ("Qual è la velocità massima su una strada extraurbana principale?", "110 km/h", ["90 km/h", "130 km/h", "100 km/h"],
     "Sulle strade extraurbane principali il limite è 110 km/h; con pioggia o neve scende a 90 km/h."),
    ("Chi non può circolare in autostrada?", "I pedoni, le biciclette e i ciclomotori", ["Le auto con rimorchio", "Gli autobus", "I camper"],
     "L’autostrada è vietata a pedoni, biciclette, ciclomotori e veicoli che non possono andare abbastanza veloci."),
    ("Di che colore sono i cartelli di direzione per l’autostrada in Italia?", "Verdi", ["Blu", "Bianchi", "Marroni"],
     "Verde: autostrada. Blu: strade extraurbane. Bianco: località nei centri abitati. Marrone: luoghi turistici."),
    ("Di che colore sono i cartelli di direzione sulle strade extraurbane?", "Blu", ["Verdi", "Bianchi", "Gialli"],
     "Sulle strade extraurbane i cartelli di direzione hanno il fondo blu."),
    ("Che cosa significa un cartello con il fondo giallo?", "Una segnaletica temporanea, per esempio lavori o una deviazione", ["Una strada con precedenza",
     "Un luogo turistico", "Un’autostrada a pagamento"], "La segnaletica temporanea ha il fondo giallo e prevale su quella permanente."),
    ("A che cosa serve un pannello integrativo?", "Completa o precisa il segnale posto sopra", ["Annulla sempre il segnale", "Riguarda solo i pedoni", "È una pubblicità"],
     "Un pannello integrativo indica per esempio una distanza, un orario, i giorni o i veicoli interessati."),
    ("Che cosa fai davanti a un attraversamento pedonale se un pedone vuole attraversare?", "Mi fermo e lo lascio attraversare", ["Suono e continuo",
     "Accelero per passare prima", "Rallento solo se è già a metà strada"],
     "Devi dare la precedenza ai pedoni che attraversano o stanno per attraversare sulle strisce."),
    ("Che cosa indica il segnale «Strada senza uscita»?", "Una strada senza sbocco", ["Una strada a senso unico", "Un parcheggio", "La fine dell’autostrada"],
     "La strada senza uscita non permette di proseguire con il veicolo."),
    ("Che cosa significa il segnale quadrato blu con una freccia bianca verso l’alto?", "La strada è a senso unico", ["Bisogna andare diritto", "C’è un’autostrada",
     "La strada ha la precedenza"], "Il segnale «Senso unico parallelo» indica la circolazione in un solo senso, quello della freccia."),
    ("Di che colore è il segnale di inizio centro abitato?", "Bianco, con il nome del comune", ["Giallo con il bordo nero", "Blu con il bordo bianco", "Verde con il bordo bianco"],
     "Il segnale di inizio centro abitato è bianco e porta il nome del comune."),
]
IND_TF = [
    "nei centri abitati il limite di velocità è di [50|30|60|70] km/h se nessun segnale dice altro",
    "in autostrada, con asfalto asciutto, il limite è di [130|110|120|150] km/h",
    "in autostrada, con pioggia o neve, il limite è di [110|100|120|90] km/h",
    "sulle strade extraurbane principali il limite è di [110|90|130|100] km/h",
    "sulle strade extraurbane secondarie il limite è di [90|70|110|130] km/h",
    "i cartelli di direzione per l’autostrada hanno il fondo [verde|blu|bianco|marrone]",
    "sulle strade extraurbane i cartelli di direzione hanno il fondo [blu|verde|giallo|rosso]",
    "i luoghi turistici sono indicati con il fondo [marrone|blu|verde|rosso]",
    "il segnale di inizio centro abitato ha il fondo [bianco|giallo|blu|verde]",
    "un pannello integrativo [precisa il segnale posto sopra|annulla il segnale|sostituisce un semaforo|riguarda solo i pedoni]",
    "l’autostrada è vietata [a pedoni, biciclette e ciclomotori|alle auto con rimorchio|agli autobus|ai camper]",
    "nei primi 3 anni di patente, in autostrada non si possono superare i [100|130|110|90] km/h",
    ("il limite di 50 km/h inizia al segnale di inizio centro abitato", "il limite di 50 km/h inizia dalle prime case"),
    ("la segnaletica temporanea gialla prevale su quella permanente", "la segnaletica temporanea è solo un consiglio"),
]

ORARI = [("giorni feriali 8–20", (0, 5), (8, 20)), ("dal lunedì al venerdì 7–19", (0, 4), (7, 19)), ("giorni feriali 9–19", (0, 5), (9, 19)),
         ("dal lunedì al sabato 8–14", (0, 5), (8, 14)), ("0–24", (0, 6), (0, 24))]


def pannello(R, lv):
    txt, (d0, d1), (h0, h1) = R.choice(ORARI)
    d = R.randrange(7)
    h = R.choice([6, 7, 8, 10, 12, 13, 15, 17, 18, 19, 20, 21, 22, 23])
    m = R.choice([0, 15, 30, 45])
    on = d0 <= d <= d1 and h0 <= h + m / 60.0 < h1
    a = "No, in questo momento il divieto vale" if on else "Sì, a quest’ora il divieto non vale"
    w = [x for x in ["No, in questo momento il divieto vale", "Sì, a quest’ora il divieto non vale",
                     "Sì, ma solo esponendo il disco orario", "No, il divieto vale a qualsiasi ora"] if x != a]
    return item(S.one("divieto-sosta") + "Sotto questo segnale un pannello integrativo indica «%s». È %s, sono le %d:%02d. Puoi lasciare l’auto in sosta per un’ora?"
                % (txt, GIORNI[d], h, m), a, w,
                "Il pannello limita il divieto a questi orari (i giorni feriali vanno dal lunedì al sabato). %s alle %d:%02d è %s."
                % (GIORNI[d].capitalize(), h, m, "dentro questi orari" if on else "fuori da questi orari"))


ROADS = [(130, 110, 100, "in autostrada"), (110, 90, 90, "su una strada extraurbana principale"),
         (90, 90, 90, "su una strada extraurbana secondaria"), (50, 50, 50, "in un centro abitato, senza segnali diversi")]


def pioggia(R, lv):
    lim, wet, young, road = R.choice(ROADS)
    k = R.randrange(3)
    if k == 0:
        a = "%d km/h" % wet
        w = pick3(R, ["%d km/h" % x for x in (30, 50, 70, 80, 90, 100, 110, 130)], a)
        return item("Viaggi %s e piove. Qual è la velocità massima per un’automobile?" % road, a, w[:3],
                    "Con pioggia o neve: autostrada 130 → 110 e strada extraurbana principale 110 → 90 km/h; sulle altre strade il limite non cambia. Qui: %d km/h." % wet)
    if k == 1:
        a = "%d km/h" % young
        w = pick3(R, ["%d km/h" % x for x in (30, 50, 70, 80, 90, 100, 110, 130)], a)
        return item("Hai la patente da un anno. Viaggi %s, con asfalto asciutto. Qual è la tua velocità massima?" % road, a, w[:3],
                    "Nei primi 3 anni di patente non si superano i 100 km/h in autostrada e i 90 km/h sulle strade extraurbane principali. Qui: %d km/h." % young)
    a = "%d km/h" % lim
    w = pick3(R, ["%d km/h" % x for x in (30, 50, 70, 80, 90, 100, 110, 130)], a)
    return item("Viaggi %s. L’asfalto è asciutto e hai la patente da 10 anni. Qual è la velocità massima?" % road, a, w[:3],
                "Con asfalto asciutto e senza segnali diversi, su questa strada il limite è %d km/h." % lim)


DIR = [("per l’autostrada", "Verde"), ("per una località su una strada extraurbana", "Blu"), ("per una località dentro il centro abitato", "Bianco"),
       ("per un castello da visitare", "Marrone"), ("per una deviazione durante i lavori", "Giallo")]


def direction(R, lv):
    wo, a = R.choice(DIR)
    w = pick3(R, ["Verde", "Blu", "Bianco", "Marrone", "Giallo", "Rosso"], a)
    return item("In Italia, di che colore è il fondo di un cartello di direzione %s?" % wo, a, w,
                "Verde: autostrada. Blu: strade extraurbane. Bianco: località nei centri abitati. Marrone: luoghi turistici. Giallo: segnaletica temporanea.")


ZONE = [("centro-abitato", "50 km/h al massimo"), ("zona-30", "30 km/h al massimo in tutta la zona"), ("extraurbana-principale", "110 km/h al massimo"),
        ("autostrada", "130 km/h al massimo con asfalto asciutto"), ("fine-centro-abitato", "90 km/h al massimo su una strada extraurbana secondaria")]


def zone_speed(R, lv):
    k, a = R.choice(ZONE)
    w = pick3(R, [x[1] for x in ZONE] + ["70 km/h al massimo in tutti i casi"], a)
    return item(S.one(k) + "L’auto non ha rimorchio, hai la patente da molti anni e l’asfalto è asciutto. Quale limite vale dopo questo segnale, salvo altre indicazioni?",
                a, w, "Dopo il segnale «%s»: %s." % (S.SIGNS[k]["name"], a))


STALLI = [("strisce blu", "Sosta a pagamento"), ("strisce bianche", "Sosta libera, salvo segnali diversi"),
          ("strisce gialle", "Sosta riservata, per esempio ai disabili o al carico e scarico"),
          ("strisce rosa", "Sosta riservata alle donne in gravidanza e ai genitori con bambini piccoli")]


def stalli(R, lv):
    s, a = R.choice(STALLI)
    w = pick3(R, [x[1] for x in STALLI] + ["Sosta vietata a tutti"], a)
    return item("In un parcheggio vedi degli stalli delimitati da %s. Che cosa significano di solito?" % s, a, w,
                "Strisce blu: sosta a pagamento. Bianche: sosta libera. Gialle: sosta riservata. Rosa: per donne in gravidanza e genitori con bambini fino a 2 anni.")


# ================================================================ semafori, agenti e segnaletica orizzontale
MARK_QA = [
    ("Che cosa significa la luce gialla fissa del semaforo?", "Fermarsi, a meno che non si sia troppo vicini per farlo in sicurezza",
     ["Accelerare per passare prima del rosso", "Sta per accendersi il verde", "Possono passare solo i veicoli che svoltano"],
     "Con la luce gialla fissa bisogna fermarsi, salvo quando si è così vicini all’incrocio da non poterlo fare in sicurezza."),
    ("Che cosa significa una luce gialla lampeggiante?", "Moderare la velocità e rispettare le regole di precedenza", ["Hai sempre la precedenza",
     "Bisogna sempre fermarsi", "Sta per accendersi il rosso"],
     "La luce gialla lampeggiante chiede prudenza. Il passaggio è regolato dai segnali o dalla precedenza a destra."),
    ("Che cosa significa una freccia verde accesa accanto alla luce rossa?", "Puoi andare nella direzione della freccia, con prudenza",
     ["Devi fermarti come con il rosso", "Possono passare solo gli autobus", "Puoi andare in tutte le direzioni"],
     "La freccia verde permette di passare nella direzione indicata, anche se le altre luci sono rosse."),
    ("In che ordine si accendono le luci del semaforo in Italia?", "Verde, giallo, rosso e poi verde", ["Verde, giallo, rosso, rosso e giallo, verde",
     "Rosso, verde, giallo, rosso", "Verde, rosso, giallo, verde"], "In Italia non c’è la fase rosso e giallo: dopo il rosso si accende direttamente il verde."),
    ("Che cosa bisogna seguire per primo?", "I segnali dell’agente, poi i semafori, poi i segnali stradali, poi le regole generali",
     ["I semafori prima dell’agente", "I segnali stradali prima dei semafori", "La precedenza a destra prima di tutto"],
     "I segnali degli agenti del traffico prevalgono su tutti gli altri segnali e sulle norme di circolazione."),
    ("Un agente alza il braccio verticalmente. Che cosa fai?", "Mi fermo, a meno che non sia già dentro l’incrocio", ["Passo", "Svolto solo a destra", "Faccio inversione"],
     "Il braccio alzato verticalmente significa «attenzione, arresto» per chi arriva; chi è già nell’incrocio deve liberarlo."),
    ("Un agente è di fronte a te con le braccia tese orizzontalmente. Che cosa fai?", "Mi fermo", ["Passo", "Suono il clacson", "Passo alla destra dell’agente"],
     "Chi arriva di fronte o alle spalle dell’agente deve fermarsi; chi arriva dai lati può passare."),
    ("Puoi oltrepassare una striscia continua?", "No", ["Sì, per sorpassare", "Sì, se non arriva nessuno", "Sì, di notte"],
     "La striscia continua non si deve mai oltrepassare né calpestare."),
    ("Che cosa prevale tra la segnaletica orizzontale gialla e quella bianca?", "La gialla, perché è temporanea", ["La bianca, perché è permanente",
     "Valgono entrambe allo stesso modo", "Nessuna delle due"], "Le strisce gialle dei lavori sono temporanee e prevalgono su quelle bianche."),
    ("Puoi circolare o fermarti su una zona zebrata (isola di traffico)?", "No, non va usata", ["Sì, per sostare", "Sì, per sorpassare", "Sì, di notte"],
     "Le zebrature delimitano zone in cui non si deve circolare, fermarsi né sostare."),
    ("Dove ti fermi allo STOP?", "Alla linea di arresto, una striscia bianca continua", ["In mezzo all’incrocio", "Sopra le strisce pedonali", "Dove voglio prima del segnale"],
     "Allo STOP la linea di arresto è continua; al «Dare precedenza» è una fila di triangoli o una linea discontinua."),
    ("Che cosa indicano le frecce di rientro disegnate sulla carreggiata?", "Che bisogna rientrare a destra: si avvicina una striscia continua",
     ["Che bisogna svoltare al prossimo incrocio", "Che c’è un parcheggio", "Che il limite aumenta"], "Le frecce di rientro chiedono di tornare nella propria corsia."),
    ("Che cosa significa la striscia gialla a zig-zag lungo il marciapiede?", "Che lì è la fermata dell’autobus e non si può sostare", ["Che la sosta è a pagamento",
     "Che la sosta è libera", "Che c’è una pista ciclabile"], "La striscia gialla a zig-zag delimita le fermate dei mezzi pubblici."),
]
MARK_TF = [
    "in Italia, dopo la luce rossa si accende direttamente la luce [verde|gialla|rossa e gialla|gialla lampeggiante]",
    "con la luce gialla fissa bisogna [fermarsi se è possibile farlo in sicurezza|accelerare|suonare il clacson|parcheggiare]",
    "la luce gialla lampeggiante chiede [prudenza|sempre la fermata|la precedenza per te|una velocità più alta]",
    "la freccia verde accesa permette di passare [nella direzione della freccia|in tutte le direzioni|solo diritto|solo dopo il rosso]",
    "i segnali dell’agente prevalgono [su tutti gli altri segnali|solo sui segnali stradali|dopo i semafori|dopo la precedenza a destra]",
    "il braccio alzato verticalmente dell’agente significa [arresto per chi arriva|via libera per tutti|svolta a destra|accelerare]",
    "una striscia continua [non si deve mai oltrepassare|si può oltrepassare per sorpassare|si può calpestare|si oltrepassa di notte]",
    "una striscia discontinua [si può oltrepassare se non c’è pericolo|non si può mai oltrepassare|indica un parcheggio|è riservata agli autobus]",
    "le strisce gialle dei lavori [prevalgono su quelle bianche|valgono solo di notte|sono un consiglio|valgono solo per i camion]",
    "le strisce blu indicano una sosta [a pagamento|libera|vietata|riservata ai disabili]",
    "allo STOP la linea di arresto è [continua|discontinua|gialla|a zig-zag]",
    "la striscia gialla a zig-zag indica [la fermata dei mezzi pubblici|una sosta a pagamento|una pista ciclabile|un attraversamento pedonale]",
    ("non si deve circolare né fermarsi sulle zebrature", "le zebrature servono per una breve sosta"),
    ("le frecce di rientro chiedono di tornare nella propria corsia", "le frecce di rientro permettono sempre di sorpassare"),
]

AGENT = [("alza il braccio verticalmente", "Fermarmi prima dell’incrocio", "Il braccio alzato verticalmente significa arresto per chi arriva, salvo chi è già nell’incrocio."),
         ("ha le braccia tese orizzontalmente e tu arrivi di fronte a lui", "Fermarmi", "Di fronte o alle spalle dell’agente: arresto."),
         ("ha le braccia tese orizzontalmente e tu arrivi alle sue spalle", "Fermarmi", "Di fronte o alle spalle dell’agente: arresto."),
         ("ha le braccia tese orizzontalmente e tu arrivi dal suo fianco", "Passare se la strada è libera", "Chi arriva dai lati dell’agente può passare."),
         ("ti fa segno con la mano di avanzare", "Passare con prudenza", "Il gesto dell’agente ti permette di passare, anche se il semaforo è rosso.")]


def agent(R, lv):
    pose, a, why = R.choice(AGENT)
    sem = R.choice(["", " Il semaforo è verde.", " Il semaforo è rosso.", " Sulla tua strada c’è uno STOP.", " Sei su una strada con diritto di precedenza."])
    same = {"Fermarmi": "Fermarmi prima dell’incrocio", "Fermarmi prima dell’incrocio": "Fermarmi",
            "Passare se la strada è libera": "Passare con prudenza", "Passare con prudenza": "Passare se la strada è libera"}
    w = pick3(R, [x for x in ["Fermarmi prima dell’incrocio", "Fermarmi", "Passare se la strada è libera", "Seguire solo il semaforo", "Passare con prudenza",
                              "Svoltare per forza a destra", "Suonare il clacson e passare"] if x != same.get(a)], a)
    return item("Un agente regola il traffico all’incrocio. Lui %s.%s Che cosa fai?" % (pose, sem), a, w,
                "I segnali dell’agente prevalgono sui semafori e sui segnali stradali. %s" % why)


def yellow_scene(R, lv):
    v = R.choice([30, 40, 50, 60, 70])
    d = R.choice([5, 10, 15, 20, 30, 40, 50, 60, 80])
    reac = v / 10 * 3
    brake = (v / 10) ** 2
    stop = reac + brake
    if abs(d - stop) < 5:
        return None
    can = d > stop
    a = "Mi fermo, perché posso farlo in sicurezza prima della linea" if can else "Passo, perché non posso più fermarmi in sicurezza"
    w = [x for x in ["Mi fermo, perché posso farlo in sicurezza prima della linea", "Passo, perché non posso più fermarmi in sicurezza",
                     "Accelero forte per passare prima del rosso", "Mi fermo in mezzo all’incrocio"] if x != a]
    return item("Viaggi a %d km/h. Il semaforo diventa giallo quando sei a %d m dalla linea di arresto. Il tuo spazio di arresto è di circa %d m. Che cosa fai?"
                % (v, d, round(stop)), a, w,
                "Spazio di arresto ≈ spazio percorso nel tempo di reazione (decine × 3 = %d m) + spazio di frenatura (decine al quadrato = %d m) = %d m. "
                "Se è più corto della distanza dalla linea (%d m), devi fermarti; altrimenti passi." % (round(reac), round(brake), round(stop), d))


def flash(R, lv):
    k = R.randrange(3)
    if k == 0:
        img = S.light_svg([None, "on", None], True)
        a = "Passo con prudenza rispettando i segnali e la precedenza a destra"
        w = ["Mi fermo come con il rosso", "Passo: ho la precedenza", "Aspetto che diventi verde"]
        sit = R.choice(["Non ci sono segnali prima dell’incrocio.", "Sono le 2 di notte.", "Il semaforo sembra guasto."])
        return item(img + "La luce gialla lampeggia. %s Che cosa fai?" % sit, a, w,
                    "La luce gialla lampeggiante chiede prudenza; non dà la precedenza. Senza segnali vale la precedenza a destra.")
    side = R.choice(["a destra", "a sinistra"])
    who = R.choice(["Dei pedoni attraversano la strada in cui entri.", "La strada in cui entri è libera.", "Un ciclista arriva di fronte."])
    if "libera" in who:
        a = "Svolto %s con prudenza" % side
    else:
        a = "Do la precedenza, poi svolto %s" % side
    w = pick3(R, ["Svolto %s con prudenza" % side, "Do la precedenza, poi svolto %s" % side, "Resto fermo fino al verde", "Svolto %s senza guardare" % side,
                  "Vado diritto nonostante il rosso"], a)
    return item("Il semaforo è rosso, ma è accesa una freccia verde verso %s. %s Che cosa fai?" % (side.replace("a ", ""), who), a, w,
                "La freccia verde permette di passare nella sua direzione; bisogna comunque dare la precedenza ai pedoni che attraversano.")


UNITS = [
    U("segnali-di-pericolo", 1, "Segnali di pericolo: curve, passaggi a livello, animali e lavori", "Segnali di pericolo",
      "Quiz patente B: i segnali di pericolo, la loro distanza dal pericolo, i pannelli integrativi, i passaggi a livello, gli animali selvatici e i lavori. 1000 domande con risposte.",
      "Un triangolo avvisa: fai più attenzione", "Riconoscere i segnali di pericolo, sapere dove sono posti e come comportarsi con curve, animali, lavori e passaggi a livello.",
      "Segnali di pericolo, croce di Sant’Andrea e comportamento davanti al pericolo",
      ["I <b>segnali di pericolo</b> sono triangoli con il vertice in alto e il bordo rosso. Non vietano nulla, ma chiedono <b>più attenzione</b>.",
       "Fuori dai centri abitati sono posti di norma a <b>150 m</b> dal pericolo; nei centri abitati la distanza può essere minore. Un pannello integrativo può indicare un’altra distanza.",
       "I segnali <b>temporanei</b> (lavori) hanno il fondo <b>giallo</b> e prevalgono su quelli permanenti."],
      [("Viaggi a 90 km/h fuori dal centro abitato e vedi un segnale di pericolo. Quanti secondi mancano al pericolo?",
        ["Il segnale è a circa 150 m", "90 km/h ÷ 3,6 = 25 m/s", "150 ÷ 25 = 6 secondi"], "Circa 6 secondi")],
      ["Non rallentare perché il pericolo non si vede ancora.", "Sterzare bruscamente davanti a un animale invece di frenare.",
       "Passare a un passaggio a livello quando le luci rosse lampeggiano."],
      [("Un segnale di pericolo mi obbliga a fermarmi?", "No. Chiede di fare più attenzione e di adattare la velocità."),
       ("Che cosa fare dopo l’urto con un animale selvatico?", "Accendere le luci di emergenza, indossare il giubbotto, mettere il triangolo e chiamare il 112.")],
      dict(qa=PER_QA, tf=PER_TF, topic="i segnali di pericolo"),
      [(14, ctx(Q.meaning(PERICOLO), GEN)), (10, ctx(Q.action(PERICOLO), GEN)), (8, ctx(Q.name(PERICOLO), GEN)), (12, Q.pick(PERICOLO, ALL)), (8, Q.odd_kind(PERICOLO, ALL)),
       (6, Q.pair(PERICOLO)), (8, ctx(hazard, WX)), (12, ctx(dist_where, GEN)), (14, ctx(dist_time, GEN))]),
    U("segnali-di-precedenza-divieto-e-obbligo", 2, "Precedenza, divieto e obbligo: STOP, dare precedenza e limiti", "Precedenza, divieto e obbligo",
      "Quiz patente B: STOP, dare precedenza, diritto di precedenza, rotatoria, divieti, obblighi, divieto di sosta e di fermata, ZTL, limiti di velocità, punti e sospensione. 1000 domande.",
      "Rotondo e rosso vieta, rotondo e blu obbliga", "STOP e dare precedenza, rotatoria, divieto di sosta o di fermata, ZTL, limiti di velocità, punti tolti e sospensione della patente.",
      "Segnali di precedenza, di divieto e di obbligo, limiti di velocità e sanzioni",
      ["<b>Rotondo con il bordo rosso</b>: divieto. <b>Rotondo con il fondo blu</b>: obbligo.",
       "<b>STOP</b>: fermata sempre obbligatoria. <b>Dare precedenza</b>: ci si ferma solo se è necessario.",
       "<b>Divieto di sosta</b>: la fermata è permessa. <b>Divieto di fermata</b>: sono vietate fermata e sosta."],
      [("Viaggi a 95 km/h (velocità misurata) dove il limite è 50 km/h. Che cosa rischi?", ["95 − 50 = 45 km/h in più", "Da 40 a 60 km/h in più: 6 punti e sospensione da 1 a 3 mesi"],
        "6 punti e la sospensione da 1 a 3 mesi")],
      ["Allo STOP, passare piano senza fermarsi.", "Pensare che con il divieto di sosta sia vietata anche la fermata.", "Entrare in rotatoria prima dei veicoli che già girano."],
      [("Che differenza c’è tra fermata e sosta?", "La fermata è breve, per far salire o scendere persone o cose, con il conducente presente. Se il veicolo resta più a lungo, è sosta."),
       ("Si perdono punti per un piccolo eccesso di velocità?", "Fino a 10 km/h oltre il limite non si perdono punti, ma la multa va pagata.")],
      dict(qa=DIV_QA, tf=DIV_TF, topic="i segnali di precedenza, divieto e obbligo"),
      [(10, ctx(Q.meaning(DIV + PREC + OBB), GEN)), (9, ctx(Q.action(DIV + PREC + OBB), GEN)), (6, Q.name(DIV + PREC + OBB)), (10, Q.pick(DIV + PREC + OBB, ALL)),
       (5, Q.odd_kind(DIV + PREC + OBB, ALL)), (5, Q.pair(DIV + PREC + OBB)), (4, Q.group_of(ALL)), (4, Q.shape), (24, ctx(speed_scene, GENP)), (12, ctx(halt_scene, GEN)),
       (8, ctx(roundabout, GEN))]),
    U("segnali-di-indicazione-e-limiti", 3, "Indicazione e limiti: centri abitati, autostrade e pannelli", "Indicazione e limiti",
      "Quiz patente B: segnali di indicazione, centro abitato, autostrada, strade extraurbane, zona 30, colori dei cartelli di direzione, pannelli integrativi e strisce dei parcheggi. 1000 domande.",
      "Centro abitato 50, autostrada 130", "Inizio centro abitato e 50 km/h, limiti su strade extraurbane e autostrade, pioggia e neopatentati, colori dei cartelli, pannelli e stalli di sosta.",
      "Segnali di indicazione, cartelli di direzione e pannelli integrativi; limiti di velocità secondo la strada, il meteo e l’anzianità di patente",
      ["Il segnale di <b>inizio centro abitato</b> è bianco: da quel segnale il limite è <b>50 km/h</b>.",
       "Limiti con asfalto asciutto e con pioggia: autostrada <b>130 / 110</b>, extraurbana principale <b>110 / 90</b>, extraurbana secondaria <b>90</b>. "
       "Nei primi 3 anni di patente: <b>100</b> in autostrada e <b>90</b> sulle extraurbane principali.",
       "Colori delle direzioni: <b>verde</b> autostrada, <b>blu</b> strade extraurbane, <b>bianco</b> centro abitato, <b>marrone</b> turismo, <b>giallo</b> temporaneo."],
      [("Sotto un divieto di sosta, un pannello indica «giorni feriali 8–20». È domenica alle 10. Puoi lasciare l’auto in sosta?",
        ["La domenica è un giorno festivo, non feriale"], "Sì, il divieto non vale")],
      ["Aspettare le prime case per rallentare a 50 km/h.", "Tenere 130 km/h in autostrada sotto la pioggia.", "Dimenticare i limiti più bassi nei primi 3 anni di patente."],
      [("Che limite c’è su una strada extraurbana secondaria?", "90 km/h, anche con la pioggia, salvo segnali diversi."),
       ("Chi può circolare in autostrada?", "I veicoli a motore che possono andare abbastanza veloci. Pedoni, biciclette e ciclomotori sono vietati.")],
      dict(qa=IND_QA, tf=IND_TF, topic="i segnali di indicazione e i limiti di velocità"),
      [(10, ctx(Q.meaning(IND + ["zona-30", "ztl"]), GEN)), (8, ctx(Q.action(IND + ["zona-30", "ztl"]), GEN)), (6, Q.name(IND)),
       (8, Q.pick(IND, ALL)), (5, Q.odd_kind(IND, ALL)), (4, Q.pair(IND)), (6, Q.shape), (14, ctx(pannello, GEN)), (16, ctx(pioggia, GENP)),
       (8, ctx(direction, GEN)), (12, ctx(zone_speed, GENP)), (8, ctx(stalli, GEN))]),
    U("semafori-agenti-e-segnaletica-orizzontale", 4, "Semafori, agenti del traffico e segnaletica orizzontale", "Semafori, agenti e strisce",
      "Quiz patente B: semafori, luce gialla lampeggiante, frecce verdi, segnali degli agenti, strisce continue e discontinue, strisce gialle, zebrature e linee di arresto. 1000 domande.",
      "Verde, giallo, rosso e poi verde", "Semaforo e luce gialla, frecce verdi, gesti degli agenti e ordine delle regole, strisce bianche e gialle, zebrature e linee di arresto.",
      "Segnali luminosi, segnali degli agenti, segnaletica orizzontale e ordine di prevalenza delle regole",
      ["In Italia il semaforo passa dal <b>verde al giallo e poi al rosso</b>, e dal rosso direttamente al verde. Con il giallo ci si ferma se è possibile farlo in sicurezza.",
       "<b>Ordine di prevalenza</b>: agente, poi semafori, poi segnali stradali, poi regole generali come la precedenza a destra.",
       "<b>Striscia continua</b>: non si oltrepassa mai. <b>Striscia discontinua</b>: si oltrepassa se non c’è pericolo. Le <b>strisce gialle</b> temporanee prevalgono su quelle bianche."],
      [("Il semaforo è verde, ma un agente alza il braccio verticalmente. Che cosa fai?", ["I segnali dell’agente prevalgono sui semafori", "Braccio alzato: arresto"],
        "Mi fermo prima dell’incrocio")],
      ["Accelerare con il giallo quando ci si può fermare.", "Credere che la luce gialla lampeggiante dia la precedenza.", "Oltrepassare una striscia continua per sorpassare un trattore."],
      [("Si può passare con il giallo?", "Solo se sei così vicino alla linea da non poterti fermare in sicurezza."),
       ("Che cosa fare se l’agente e il semaforo danno ordini diversi?", "Seguire l’agente: i suoi segnali prevalgono sul semaforo.")],
      dict(qa=MARK_QA, tf=MARK_TF, topic="i semafori e la segnaletica orizzontale"),
      [(12, ctx(Q.lights, GEN)), (6, ctx(Q.sequence, GEN)), (22, ctx(Q.lane, GEN)), (16, ctx(agent, GEN)), (16, ctx(yellow_scene, GEN)), (14, ctx(flash, GEN))]),
]
