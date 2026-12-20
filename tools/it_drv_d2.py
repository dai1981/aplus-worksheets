# -*- coding: utf-8 -*-
"""Quiz patente B, parte 2: precedenza e incroci, velocità e distanze, sorpasso e autostrada, fermata e sosta (drv.py it norme-di-comportamento)."""
import drv
import it_drv_signs as S
from sci_common import item
from us_dmv import near
from it_drv_d1 import ctx, pick3, GEN, WX


def U(*a, **k):
    return drv.U("it", *a, **k)


def num(x):
    x = round(x, 1)
    return ("%d" % x) if x == int(x) else ("%.1f" % x).replace(".", ",")


def opts_m(R, a, cand, unit="m"):
    w = [c for c in dict.fromkeys(round(c, 1) for c in cand) if c > 0 and abs(c - a) > 0.4]
    R.shuffle(w)
    if len(w) < 3:
        return None
    return "%s %s" % (num(a), unit), ["%s %s" % (num(c), unit) for c in w[:3]]


VEH = ["un’automobile", "un camion", "una moto", "un furgone", "un autobus", "un taxi", "un camper"]


# ================================================================ precedenza e incroci
PR_QA = [
    ("Chi ha la precedenza a un incrocio senza segnali né semaforo?", "Il veicolo che arriva da destra", ["Il veicolo che arriva da sinistra", "Il veicolo più grande",
     "Il primo che suona il clacson"], "Senza segnaletica vale la precedenza a destra."),
    ("Esci da un passo carrabile, da un parcheggio o da una strada sterrata. Chi ha la precedenza?", "I veicoli che circolano sulla strada", ["Tu, se arrivi da destra",
     "Il più veloce", "Nessuno"], "Chi esce da un’area privata, da un passo carrabile o da una strada sterrata deve dare la precedenza a tutti."),
    ("Svolti a sinistra a un incrocio. Di fronte arriva un’auto che va diritto. Chi passa per primo?", "L’auto che arriva di fronte",
     ["Tu, perché hai messo la freccia", "Chi arriva da destra", "Il veicolo più piccolo"], "Per svoltare a sinistra si lasciano passare i veicoli che arrivano di fronte."),
    ("Svolti a destra. Un ciclista va diritto alla tua destra su una corsia ciclabile. Che cosa fai?", "Lo lascio passare prima di svoltare",
     ["Passo: sono più grande", "Suono perché si fermi", "Svolto insieme a lui"],
     "Prima di svoltare guarda nello specchietto e sopra la spalla (angolo cieco) e lascia passare i ciclisti che vanno diritto."),
    ("Svolti in una strada. Dei pedoni la stanno attraversando. Che cosa fai?", "Aspetto che abbiano attraversato", ["Passo tra di loro", "Suono il clacson",
     "Passo se non sono sulle strisce"], "Quando svolti devi dare la precedenza ai pedoni che attraversano la strada in cui entri."),
    ("Arriva un’ambulanza con il lampeggiante blu e la sirena accesi. Che cosa fai?", "Le lascio libero il passaggio accostando, senza pericolo",
     ["Continuo normalmente", "La seguo per andare più veloce", "Mi fermo in mezzo alla strada"],
     "I veicoli in servizio di emergenza con lampeggiante blu e sirena accesi hanno la precedenza: bisogna lasciare loro il passaggio."),
    ("Che cosa fai quando le barriere di un passaggio a livello cominciano ad abbassarsi?", "Mi fermo prima del passaggio a livello", ["Accelero per passare",
     "Attraverso piano", "Suono e passo"], "Barriere che si abbassano o luci rosse lampeggianti: è obbligatorio fermarsi."),
    ("L’auto si blocca su un passaggio a livello. Che cosa fai per prima cosa?", "Faccio scendere tutti e mi allontano dai binari",
     ["Resto in auto e aspetto", "Provo a ripararla sul posto", "Apro il cofano e aspetto"],
     "Prima si fanno allontanare le persone dai binari, poi si dà l’allarme (112)."),
    ("Chi ha in genere la precedenza a un incrocio con un tram?", "Il tram", ["L’auto che arriva da destra", "Il più veloce", "Chi suona il clacson"],
     "I veicoli che circolano su rotaie hanno in genere la precedenza, salvo diversa segnalazione."),
    ("Come ti comporti a un incrocio intasato?", "Non entro se rischio di restare bloccato in mezzo", ["Entro per tenere il mio posto", "Suono per passare",
     "Passo anche con il rosso"], "Non entrare nell’incrocio se rischi di fermarti in mezzo e di bloccare il traffico trasversale."),
    ("Che cosa fai prima di svoltare, oltre a mettere la freccia?", "Controllo lo specchietto e l’angolo cieco", ["Suono il clacson", "Accendo le luci di emergenza", "Accelero"],
     "Specchietto, freccia, angolo cieco: questo controllo evita di sorprendere un ciclista o una moto."),
    ("Un veicolo con il lampeggiante giallo (per esempio un mezzo lento o di soccorso stradale) ha la precedenza?", "No, segnala solo un pericolo o un veicolo lento",
     ["Sì, sempre", "Sì, ma solo di notte", "Sì, se suona la sirena di giorno"],
     "Il lampeggiante giallo avvisa di un veicolo lento o che crea pericolo; non dà la precedenza."),
]
PR_TF = [
    "a un incrocio senza segnali ha la precedenza il veicolo che arriva da [destra|sinistra|di fronte|dietro]",
    "chi esce da un passo carrabile o da una strada sterrata dà la precedenza [a tutti i veicoli della strada|solo ai pedoni|solo ai veicoli da destra|a nessuno]",
    "per svoltare a sinistra si lasciano passare i veicoli che [arrivano di fronte|vengono da dietro|sono in sosta|sono parcheggiati a destra]",
    "i veicoli in servizio di emergenza hanno la precedenza con [lampeggiante blu e sirena|le luci di emergenza|i fendinebbia|il solo clacson]",
    "a un passaggio a livello le luci rosse lampeggianti impongono [di fermarsi|di rallentare|di suonare|di accelerare]",
    "il lampeggiante giallo di un veicolo [segnala un pericolo ma non dà la precedenza|dà sempre la precedenza|vale solo di notte|vieta il sorpasso]",
    "quando si svolta si dà la precedenza ai [pedoni che attraversano|veicoli in sosta|veicoli che seguono|bus fermi]",
    "prima di svoltare si controllano [lo specchietto e l’angolo cieco|solo il tachimetro|solo lo specchietto interno|solo la radio]",
    "i veicoli su rotaie, come il tram, hanno in genere [la precedenza|l’obbligo di fermarsi|il divieto di entrare in città|la precedenza solo da destra]",
    "non si entra in un incrocio se si rischia di [restare bloccati in mezzo|arrivare tardi|rallentare|vedere il verde]",
    ("se l’auto si blocca su un passaggio a livello, per prima cosa si fanno allontanare le persone", "se l’auto si blocca su un passaggio a livello, si resta in auto"),
    ("allo STOP si dà la precedenza anche a chi arriva da sinistra", "allo STOP si dà la precedenza solo a chi arriva da destra"),
]

MYSIGN = [("senza segnali né semaforo", None), ("con uno STOP sulla tua strada", "stop"), ("con il segnale «Dare precedenza» sulla tua strada", "dare"),
          ("con il segnale di intersezione con diritto di precedenza (hai la precedenza a questo incrocio)", "prio"),
          ("percorrendo una strada con diritto di precedenza (quadrato giallo)", "prio")]
OTHER = [("da destra", "destra"), ("da sinistra", "sinistra"), ("di fronte, e va diritto", "fronte")]
MOVE = [("andare diritto", "diritto"), ("svoltare a sinistra", "sinistra"), ("svoltare a destra", "destra")]


def crossing(R, lv):
    ms, kind = R.choice(MYSIGN)
    od, o = R.choice(OTHER)
    mv, m = R.choice(MOVE)
    veh = R.choice(VEH)
    if o == "fronte":
        if m != "sinistra":
            return None
        first = "lui"
        why = "Quando svolti a sinistra lasci passare i veicoli che arrivano di fronte e vanno diritto."
    elif kind in ("stop", "dare"):
        first, why = "lui", "Con %s devi dare la precedenza ai veicoli della strada che incroci." % ("lo STOP" if kind == "stop" else "il «Dare precedenza»")
    elif kind == "prio":
        first, why = "io", "Con questo segnale i veicoli che arrivano dalla strada trasversale devono darti la precedenza."
    else:
        first = "lui" if o == "destra" else "io"
        why = "Senza segnali vale la precedenza a destra: %s." % ("passa prima il veicolo da destra" if o == "destra" else "il veicolo da sinistra deve lasciarti passare")
    a = {"lui": "Lascio passare l’altro veicolo", "io": "Passo per primo, con prudenza"}[first]
    w = [x for x in ["Lascio passare l’altro veicolo", "Passo per primo, con prudenza", "Passa per primo chi suona il clacson", "Passiamo insieme"] if x != a]
    return item("Arrivi a un incrocio %s. Vuoi %s. Arriva %s %s. Chi passa per primo?" % (ms, mv, veh, od), a, w, why)


EMERG = [("un camion dei vigili del fuoco con lampeggiante blu e sirena", True), ("un’ambulanza con lampeggiante blu e sirena", True),
         ("un’auto della polizia con lampeggiante blu e sirena", True), ("un carro attrezzi con il lampeggiante giallo", False),
         ("uno spazzaneve con il lampeggiante giallo", False), ("un’ambulanza senza lampeggiante né sirena", False)]


def emergency(R, lv):
    who, prio = R.choice(EMERG)
    a = "Gli lascio il passaggio accostando senza pericolo" if prio else "Lo lascio passare se serve, ma non ha la precedenza"
    w = [x for x in ["Gli lascio il passaggio accostando senza pericolo", "Lo lascio passare se serve, ma non ha la precedenza",
                     "Non cambio nulla, ho io la precedenza", "Mi fermo in mezzo alla strada"] if x != a]
    return item("Nello specchietto vedi %s. Che cosa fai?" % who, a, w,
                "I veicoli in servizio di emergenza (vigili del fuoco, polizia, ambulanze) hanno la precedenza quando usano lampeggiante blu e sirena. "
                "Il lampeggiante giallo segnala solo un veicolo lento o un pericolo: non dà la precedenza.")


def rail(R, lv):
    k = R.randrange(3)
    if k == 0:
        st = R.choice(["Le luci rosse lampeggiano.", "Le semibarriere cominciano ad abbassarsi.", "Suona il campanello e le luci rosse lampeggiano."])
        a = "Mi fermo prima del passaggio a livello"
        w = ["Accelero per passare prima del treno", "Attraverso a passo d’uomo", "Giro intorno alle semibarriere"]
        return item("Arrivi a un passaggio a livello. %s Che cosa fai?" % st, a, w, "Luci rosse lampeggianti o barriere che si abbassano: fermarsi, il treno sta arrivando.")
    if k == 1:
        a = "Non entro finché non posso liberare del tutto i binari"
        w = ["Mi fermo sui binari ad aspettare", "Entro per tenere il mio posto", "Suono per far avanzare la fila"]
        return item("Davanti a un passaggio a livello il traffico è bloccato dall’altra parte. Che cosa fai?", a, w,
                    "Si entra in un passaggio a livello solo se si può liberarlo senza fermarsi.")
    a = "Faccio scendere i passeggeri e ci allontaniamo dai binari, poi do l’allarme"
    w = ["Resto in auto per sorvegliarla", "Spingo l’auto da solo restando sui binari", "Aspetto il carro attrezzi seduto al volante"]
    return item("L’auto si spegne su un passaggio a livello e non riparte. Che cosa fai per prima cosa?", a, w,
                "Prima la vita: si scende e ci si allontana dai binari, poi si dà l’allarme chiamando il 112.")


# ================================================================ velocità e distanze
V = [30, 40, 50, 60, 70, 80, 90, 100, 110, 120, 130]


def reac(v):
    return v / 10 * 3


def brk(v, wet=False):
    return (v / 10) ** 2 * (1.5 if wet else 1)


def calc(R, lv):
    v = R.choice(V if lv > 0.3 else V[:7])
    k = R.randrange(6)
    if k == 0:
        a = reac(v)
        r = opts_m(R, a, [brk(v), a * 2, a / 2, a + 6, a - 3, v / 2])
        if not r:
            return None
        return item("Secondo la regola pratica, quanta strada percorri nel tempo di reazione (circa 1 secondo) a %d km/h?" % v, r[0], r[1],
                    "Si moltiplica la cifra delle decine per 3: %d × 3 = %s m." % (v // 10, num(a)))
    if k == 1:
        a = brk(v)
        r = opts_m(R, a, [reac(v), a / 2, a * 2, (v / 10) * 2, a + 10, v])
        if not r:
            return None
        return item("Secondo la regola pratica, quanto è lo spazio di frenatura su strada asciutta a %d km/h?" % v, r[0], r[1],
                    "Si fa il quadrato della cifra delle decine: %d × %d = %s m." % (v // 10, v // 10, num(a)))
    if k == 2:
        a = brk(v, True)
        r = opts_m(R, a, [brk(v), reac(v), a * 2, a / 2, a + reac(v)])
        if not r:
            return None
        return item("Secondo la regola pratica, quanto è lo spazio di frenatura su strada bagnata a %d km/h?" % v, r[0], r[1],
                    "Su strada bagnata lo spazio di frenatura è circa 1,5 volte più lungo: %d × %d × 1,5 = %s m." % (v // 10, v // 10, num(a)))
    if k == 3:
        a = reac(v) + brk(v)
        r = opts_m(R, a, [brk(v), reac(v) + brk(v, True), reac(v) * 2, a + 15, a - 10])
        if not r:
            return None
        return item("Secondo la regola pratica, quanto è lo spazio di arresto su strada asciutta a %d km/h?" % v, r[0], r[1],
                    "Spazio di reazione %s m + spazio di frenatura %s m = %s m." % (num(reac(v)), num(brk(v)), num(a)))
    if k == 4:
        a = reac(v) + brk(v, True)
        r = opts_m(R, a, [reac(v) + brk(v), brk(v, True), reac(v), a + 12, a - 8])
        if not r:
            return None
        return item("Secondo la regola pratica, quanto è lo spazio di arresto su strada bagnata a %d km/h?" % v, r[0], r[1],
                    "Reazione %s m + frenatura su strada bagnata %s m = %s m." % (num(reac(v)), num(brk(v, True)), num(a)))
    a = v / 10 * 6
    r = opts_m(R, a, [reac(v), v / 2, v, a + 12, a / 2])
    if not r:
        return None
    return item("Viaggi a %d km/h. Quanta distanza tenere almeno dal veicolo che precede, con la regola dei 2 secondi?" % v, r[0], r[1],
                "In 2 secondi si percorrono circa le decine × 6: %d × 6 = %s m." % (v // 10, num(a)))


def compare(R, lv):
    v1 = R.choice([30, 40, 50, 60])
    f = R.choice([2, 3])
    v2 = v1 * f
    if v2 > 130:
        return None
    if R.random() < 0.5:
        a = "Diventa %d volte più lungo" % (f * f)
        w = ["Diventa %d volte più lungo" % x for x in (2, 3, 4, 6, 8, 9, 12) if x != f * f]
        R.shuffle(w)
        return item("Passi da %d km/h a %d km/h. Come cambia lo spazio di frenatura?" % (v1, v2), a, w[:3],
                    "Lo spazio di frenatura cresce con il quadrato della velocità: velocità × %d, frenatura × %d (%s m invece di %s m)."
                    % (f, f * f, num(brk(v2)), num(brk(v1))))
    a = "Diventa %d volte più lungo" % f
    w = ["Diventa %d volte più lungo" % x for x in (2, 3, 4, 6, 9) if x != f]
    R.shuffle(w)
    return item("Passi da %d km/h a %d km/h. Come cambia lo spazio percorso nel tempo di reazione?" % (v1, v2), a, w[:3],
                "Cresce come la velocità: %s m invece di %s m." % (num(reac(v2)), num(reac(v1))))


def mps(R, lv):
    v = R.choice([36, 54, 72, 90, 108, 126])
    a = v / 3.6
    t = R.choice([1, 2, 3, 4])
    if R.random() < 0.4:
        r = opts_m(R, a, [v / 3, v / 10, a * 2, a + 5, v / 2], "metri al secondo")
        if not r:
            return None
        return item("Quanti metri percorri in un secondo a %d km/h?" % v, r[0], r[1], "km/h ÷ 3,6 = m/s: %d ÷ 3,6 = %s m/s." % (v, num(a)))
    d = a * t
    r = opts_m(R, d, [d / 2, d * 2, v / 10 * 3, d + 10, a])
    if not r:
        return None
    return item("Viaggi a %d km/h e guardi il telefono per %d %s. Quanta strada percorri senza guardare la strada?"
                % (v, t, "secondo" if t == 1 else "secondi"), r[0], r[1], "%d ÷ 3,6 = %s m/s; × %d s = %s m." % (v, num(a), t, num(d)))


SIT = [("in un centro abitato, senza segnali diversi", "50 km/h", "50 km/h"), ("su una strada extraurbana secondaria", "90 km/h", "90 km/h"),
       ("su una strada extraurbana principale, con asfalto asciutto", "110 km/h", "90 km/h"), ("in autostrada, con asfalto asciutto", "130 km/h", "100 km/h"),
       ("in autostrada, sotto la pioggia", "110 km/h", "100 km/h"), ("su una strada extraurbana principale, sotto la pioggia", "90 km/h", "90 km/h"),
       ("in una zona 30", "30 km/h", "30 km/h"), ("su una strada extraurbana locale", "90 km/h", "90 km/h")]


def speed_sit(R, lv):
    sit, exp, young = R.choice(SIT)
    yg = R.random() < 0.4
    a = young if yg else exp
    who = "Hai la patente da 6 mesi (neopatentato)." if yg else "Hai la patente da 12 anni."
    w = pick3(R, ["30 km/h", "50 km/h", "70 km/h", "80 km/h", "90 km/h", "100 km/h", "110 km/h", "130 km/h"], a)
    return item("%s Qual è la tua velocità massima %s?" % (who, sit), a, w,
                "Limiti: centro abitato 50; strade extraurbane secondarie e locali 90; extraurbane principali 110 (90 con pioggia o neve); "
                "autostrade 130 (110 con pioggia o neve). Nei primi 3 anni di patente: 100 in autostrada e 90 sulle extraurbane principali. Qui: %s." % a)


def gap(R, lv):
    v = R.choice([70, 80, 90, 110, 130])
    k = R.randrange(2)
    if k == 0:
        a = "Almeno 2 secondi"
        w = ["Almeno mezzo secondo", "Almeno 1 secondo", "Almeno 6 secondi"]
        return item("Viaggi a %d km/h. Secondo la regola pratica, quanto tempo almeno deve separarti dal veicolo che precede?" % v, a, w,
                    "La distanza di sicurezza deve permettere di fermarsi in tempo: con la regola pratica, almeno 2 secondi; con la pioggia, di più.")
    d = R.choice([15, 20, 25, 30, 40, 50])
    need = v / 10 * 6
    if abs(d - need) < 6:
        return None
    ok = d >= need
    a = "Sì, la distanza è sufficiente" if ok else "No, la distanza è troppo corta"
    w = [x for x in ["Sì, la distanza è sufficiente", "No, la distanza è troppo corta", "Sì, se è giorno", "No, servono sempre 200 m"] if x != a]
    return item("Viaggi a %d km/h a %d m dall’auto davanti. Rispetti la regola dei 2 secondi?" % (v, d), a, w,
                "A %d km/h si percorrono circa %s m in 2 secondi. %d m è %s." % (v, num(need), d, "sufficiente" if ok else "troppo poco"))


SP_QA = [
    ("Qual è il limite di velocità su una strada extraurbana secondaria?", "90 km/h, salvo segnali diversi", ["110 km/h in tutti i casi", "70 km/h", "100 km/h"],
     "Sulle strade extraurbane secondarie e locali il limite generale è 90 km/h."),
    ("Qual è il limite in autostrada per chi ha la patente da meno di 3 anni?", "100 km/h", ["130 km/h", "90 km/h", "110 km/h"],
     "I neopatentati non possono superare i 100 km/h in autostrada e i 90 km/h sulle strade extraurbane principali."),
    ("Quale limite vale in autostrada quando piove?", "110 km/h", ["130 km/h", "90 km/h", "100 km/h"],
     "Con pioggia o neve il limite scende a 110 km/h in autostrada e a 90 km/h sulle extraurbane principali."),
    ("Che cosa comprende lo spazio di arresto?", "Lo spazio percorso nel tempo di reazione più lo spazio di frenatura",
     ["Solo lo spazio di frenatura", "Solo lo spazio di reazione", "La distanza fino al prossimo semaforo"], "Spazio di arresto = spazio di reazione + spazio di frenatura."),
    ("Quanto dura circa il tempo di reazione di un conducente attento?", "Circa 1 secondo", ["Circa 0,1 secondi", "Circa 5 secondi", "Circa 10 secondi"],
     "Serve circa 1 secondo per vedere il pericolo e premere il freno. Stanchezza, alcol o telefono lo allungano."),
    ("Se vai due volte più veloce, lo spazio di frenatura è…", "circa quattro volte più lungo", ["due volte più lungo", "lo stesso", "tre volte più lungo"],
     "Lo spazio di frenatura cresce con il quadrato della velocità."),
    ("Che cosa fa l’alcol al tempo di reazione?", "Lo allunga", ["Lo accorcia", "Non cambia nulla", "Lo annulla"],
     "Con alcol, stanchezza o telefono si reagisce più tardi e si percorre più strada prima di frenare."),
    ("Che cosa fai con la velocità prima di una curva stretta?", "La riduco prima della curva", ["La riduco a metà curva", "Accelero in curva", "La tengo e freno forte in curva"],
     "La velocità si adegua prima di entrare in curva, sul rettilineo, per non frenare in curva."),
    ("Che cosa significa «velocità adeguata»?", "Una velocità che permette di fermarsi entro lo spazio visibile davanti", ["Sempre la velocità massima consentita",
     "Sempre 50 km/h", "La velocità degli altri veicoli"], "Il limite è un massimo: la velocità va adattata a traffico, visibilità, meteo e strada."),
    ("Che cosa succede allo spazio di frenatura con pneumatici consumati?", "Diventa più lungo", ["Diventa più corto", "Non cambia", "Si annulla"],
     "Con pneumatici consumati l’aderenza diminuisce e lo spazio di frenatura cresce, soprattutto sul bagnato."),
]
SP_TF = [
    "lo spazio di frenatura cresce con [il quadrato della velocità|la metà della velocità|la radice della velocità|il tempo di viaggio]",
    "il tempo di reazione di un conducente attento è di circa [1 secondo|0,1 secondi|5 secondi|10 secondi]",
    "con la regola pratica, la distanza minima dal veicolo davanti corrisponde ad almeno [2 secondi|mezzo secondo|5 secondi|10 secondi]",
    "su strada bagnata lo spazio di frenatura è [più lungo|più corto|lo stesso|nullo]",
    "nei primi 3 anni di patente, in autostrada il limite è di [100|130|90|110] km/h",
    "in autostrada, con la pioggia, il limite è di [110|130|90|100] km/h",
    "sulle strade extraurbane principali, con la pioggia, il limite è di [90|110|70|100] km/h",
    "nei primi 3 anni di patente, sulle strade extraurbane principali il limite è di [90|110|70|100] km/h",
    "la regola pratica dello spazio di reazione è: cifra delle decine [moltiplicata per 3|al quadrato|divisa per 2|più 10]",
    "la regola pratica dello spazio di frenatura su strada asciutta è: cifra delle decine [al quadrato|moltiplicata per 3|più 10|divisa per 2]",
    ("la stanchezza allunga il tempo di reazione", "la stanchezza accorcia il tempo di reazione"),
    ("lo spazio di arresto è la somma dello spazio di reazione e dello spazio di frenatura", "lo spazio di arresto è uguale al solo spazio di frenatura"),
]


# ================================================================ sorpasso e autostrada
SOR_QA = [
    ("Da quale lato si sorpassa di regola?", "A sinistra", ["A destra", "Dal lato più libero", "Sul marciapiede"],
     "Si sorpassa a sinistra. Si può sorpassare a destra un veicolo che ha segnalato di svoltare a sinistra e si è spostato al centro, e il tram."),
    ("Quando puoi sorpassare a destra?", "Quando il veicolo davanti ha segnalato di svoltare a sinistra e si è spostato a sinistra", ["Quando la corsia di destra è libera",
     "Mai", "Quando il veicolo davanti va troppo piano"], "Il sorpasso a destra è permesso soprattutto quando il veicolo davanti svolta a sinistra, e per il tram."),
    ("Quanta distanza laterale lasciare a un ciclista quando lo sorpassi, se le condizioni lo permettono?", "Almeno 1,5 metri", ["Almeno 50 centimetri", "Almeno 1 metro",
     "Almeno 3 metri"], "Dal 2024 il Codice chiede, dove le condizioni lo permettono, almeno 1,5 m di distanza laterale dal ciclista."),
    ("Puoi sorpassare su un dosso senza visibilità?", "No, salvo che la strada abbia due corsie per il tuo senso di marcia", ["Sì, suonando il clacson",
     "Sì, se vai veloce", "Sì, di notte con gli abbaglianti"], "Il sorpasso è vietato in prossimità di curve e dossi senza sufficiente visibilità."),
    ("Puoi sorpassare un veicolo fermo davanti a un attraversamento pedonale per far passare un pedone?", "No", ["Sì, sempre", "Sì, suonando", "Sì, se hai fretta"],
     "Un veicolo fermo davanti alle strisce può nascondere un pedone che attraversa: non sorpassarlo."),
    ("Come ti immetti in autostrada?", "Uso la corsia di accelerazione e do la precedenza a chi è già in autostrada",
     ["Mi fermo alla fine della corsia di accelerazione", "Entro direttamente nella corsia di sinistra", "Forzo il passaggio perché ho la precedenza"],
     "Nella corsia di accelerazione si prende velocità, si mette la freccia e ci si immette senza disturbare chi circola."),
    ("Quando puoi usare la corsia di emergenza dell’autostrada?", "Solo in caso di emergenza o di guasto", ["Per superare una coda", "Per telefonare", "Per fare una pausa"],
     "La corsia di emergenza è riservata alle emergenze e ai veicoli di soccorso."),
    ("L’auto si guasta in autostrada. Che cosa fai per prima cosa?", "Accendo le luci di emergenza e indosso il giubbotto prima di scendere",
     ["Metto il triangolo in mezzo alla corsia", "Resto seduto in auto", "Attraverso l’autostrada per chiedere aiuto"],
     "Luci di emergenza, giubbotto retroriflettente prima di scendere, poi tutti oltre il guard-rail e chiamata al 112 o dalla colonnina SOS."),
    ("Che cosa fai se hai saltato l’uscita in autostrada?", "Proseguo fino all’uscita successiva", ["Faccio retromarcia sulla corsia di emergenza", "Faccio inversione",
     "Mi fermo a pensare"], "In autostrada sono vietate la retromarcia e l’inversione del senso di marcia."),
    ("Quando rientri dopo un sorpasso?", "Quando vedo nello specchietto interno il veicolo sorpassato", ["Subito dopo averlo superato di un metro",
     "Quando suona il clacson", "Solo al prossimo incrocio"], "Si rientra senza disturbare: il veicolo sorpassato deve vedersi per intero nello specchietto interno."),
    ("In autostrada, su quale corsia si circola normalmente?", "Sulla corsia libera più a destra", ["Sempre sulla corsia di sinistra", "Sulla corsia di emergenza",
     "Su quella centrale in ogni caso"], "Si circola sulla corsia libera più a destra; quelle a sinistra servono per sorpassare."),
    ("Puoi sorpassare quando il veicolo dietro di te ha già iniziato a sorpassarti?", "No", ["Sì, se sei più veloce", "Sì, suonando", "Sì, di notte"],
     "Non si inizia un sorpasso se chi ti segue ha già iniziato a sorpassarti."),
]
SOR_TF = [
    "di regola si sorpassa a [sinistra|destra|lungo la corsia di emergenza|sul marciapiede]",
    "per sorpassare un ciclista si lasciano, dove possibile, almeno [1,5 m|50 cm|1 m|3 m] di distanza laterale",
    "in autostrada si circola sulla corsia libera più a [destra|sinistra|centrale|esterna]",
    "in autostrada la retromarcia è [vietata|permessa sulla corsia di emergenza|permessa di notte|permessa se si è saltata l’uscita]",
    "in caso di guasto in autostrada, il giubbotto retroriflettente si indossa [prima di scendere dal veicolo|dopo aver messo il triangolo|solo di notte|una volta a casa]",
    "in autostrada si chiede soccorso con [la colonnina SOS o il 112|un gesto agli altri conducenti|gli abbaglianti|il clacson]",
    "si rientra dopo il sorpasso quando si vede il veicolo sorpassato nello [specchietto interno|specchietto destro soltanto|angolo cieco|parabrezza]",
    "si può sorpassare a destra un veicolo che [svolta a sinistra e si è spostato|va piano|suona il clacson|ha le luci di emergenza]",
    "il tram che viaggia al centro della carreggiata si sorpassa di regola a [destra|sinistra|nessun lato|lato marciapiede sinistro]",
    "la corsia di emergenza è riservata [alle emergenze e ai soccorsi|ai camion|a chi ha fretta|alle moto]",
    ("non si sorpassa quando la visibilità davanti è insufficiente", "si può sorpassare su un dosso se si suona il clacson"),
    ("nella corsia di accelerazione si dà la precedenza a chi circola in autostrada", "nella corsia di accelerazione si ha sempre la precedenza"),
]

NO_OV = [("davanti a te la striscia è continua", False, "La striscia continua vieta il sorpasso."),
         ("arrivi in cima a un dosso senza visibilità", False, "Senza visibilità davanti il sorpasso è vietato."),
         ("c’è il segnale «Divieto di sorpasso» e davanti a te va un camion", False, "Il divieto di sorpasso vale per i veicoli a motore, salvo quelli a due ruote."),
         ("c’è il segnale «Divieto di sorpasso» e davanti a te va un ciclomotore", True, "Il divieto di sorpasso permette di sorpassare i veicoli a due ruote."),
         ("la striscia è discontinua, la strada è libera per 600 m e davanti a te va un trattore", True, "Striscia discontinua e buona visibilità: il sorpasso è possibile."),
         ("un veicolo è fermo davanti a un attraversamento pedonale", False, "Può nascondere un pedone che attraversa: non sorpassarlo."),
         ("il veicolo dietro di te ha già messo la freccia per sorpassarti", False, "Non si sorpassa quando si è già sorpassati da un altro."),
         ("ti avvicini a un incrocio in cui non hai la precedenza", False, "Il sorpasso è vietato in prossimità degli incroci, salvo casi particolari."),
         ("ti avvicini a un passaggio a livello senza barriere", False, "Il sorpasso è vietato in prossimità dei passaggi a livello senza barriere.")]


def no_over(R, lv):
    s, ok, why = R.choice(NO_OV)
    a = "Sì, se non c’è pericolo" if ok else "No, resto dietro"
    w = [x for x in ["Sì, se non c’è pericolo", "No, resto dietro", "Sì, se suono il clacson", "Sì, con le luci di emergenza"] if x != a]
    return item("Fuori dal centro abitato, %s. Puoi sorpassare?" % s, a, w, why)


def ov_calc(R, lv):
    v1 = R.choice([70, 80, 90])
    v2 = v1 - R.choice([20, 30, 40])
    L = R.choice([40, 50, 60])
    dv = (v1 - v2) / 3.6
    t = L / dv
    if t > 12:
        return None
    if R.randrange(2) == 0:
        a = "Circa %d secondi" % round(t)
        w = ["Circa %d secondi" % x for x in sorted({max(1, round(t / 2)), round(t * 2), round(t) + 3, max(1, round(t) - 2), round(t) + 6}) if x != round(t)]
        R.shuffle(w)
        return item("Viaggi a %d km/h e sorpassi un veicolo che va a %d km/h. Per superarlo devi guadagnare %d m su di lui. Quanto dura circa il sorpasso?"
                    % (v1, v2, L), a, w[:3], "Differenza di velocità: %d km/h ≈ %s m/s. %d ÷ %s ≈ %d secondi." % (v1 - v2, num(dv), L, num(dv), round(t)))
    d = round(v1 / 3.6 * round(t))
    r = opts_m(R, d, [round(d / 2), d * 2, L, d + 100, d - 60])
    if not r:
        return None
    return item("Il tuo sorpasso dura circa %d secondi a %d km/h. Quanta strada percorri durante il sorpasso?" % (round(t), v1), r[0], r[1],
                "%d km/h ≈ %s m/s; × %d s ≈ %s m. Serve strada libera per più del doppio di questa distanza, perché un veicolo può arrivare di fronte."
                % (v1, num(v1 / 3.6), round(t), num(d)))


def lateral(R, lv):
    who = R.choice(["un ciclista", "un ciclista in salita", "un gruppo di ciclisti in fila", "una bicicletta a pedalata assistita"])
    road = R.choice(["fuori dal centro abitato", "in un centro abitato, su una strada larga", "su una strada extraurbana con buona visibilità"])
    a = "Almeno 1,5 m, se le condizioni lo permettono"
    w = ["Almeno 50 cm", "Almeno 1 m, in ogni caso", "Nessuna distanza, basta suonare"]
    return item("Sorpassi %s %s. Quanta distanza laterale devi lasciare?" % (who, road), a, w,
                "Dal 2024, nel sorpasso dei ciclisti va lasciata una distanza laterale di almeno 1,5 m, dove le condizioni della strada lo permettono. "
                "Se non è possibile, si resta dietro e si aspetta.")


SIDE = [("davanti a te un’auto ha messo la freccia a sinistra e si è spostata al centro della carreggiata per svoltare", True,
         "Si può sorpassare a destra un veicolo che svolta a sinistra e si è spostato a sinistra."),
        ("in città segui un tram che viaggia al centro della carreggiata e a destra c’è abbastanza spazio", True, "Il tram si sorpassa di regola a destra."),
        ("in autostrada la corsia di sinistra è occupata da un’auto lenta e la corsia di destra è libera", False,
         "In autostrada con traffico scorrevole non si sorpassa a destra: si aspetta che la corsia di sinistra si liberi."),
        ("su una strada a doppio senso un camion va piano e la banchina a destra è larga", False, "Non si sorpassa mai passando sulla banchina."),
        ("in autostrada il traffico è in file continue e la tua fila di destra avanza più veloce", True,
         "Con il traffico in file parallele continue, le file possono procedere a velocità diverse."),
        ("su una strada a doppio senso l’auto davanti va a 60 km/h e non svolta", False, "Si sorpassa a sinistra, non a destra.")]


def ov_side(R, lv):
    s, ok, why = R.choice(SIDE)
    a = "Sì, qui è permesso" if ok else "No, qui non a destra"
    w = [x for x in ["Sì, qui è permesso", "No, qui non a destra", "Sì, se prima suono il clacson", "Sì, con le luci di emergenza"] if x != a]
    return item("%s. Puoi sorpassare a destra?" % (s[:1].upper() + s[1:]), a, w, why)


def ov_safe(R, lv):
    v1 = R.choice([70, 80, 90])
    t = R.choice([5, 6, 7, 8])
    v3 = R.choice([70, 80, 90])
    D = R.choice([200, 250, 300, 350, 400, 450, 500])
    need = (v1 + v3) / 3.6 * t
    if abs(D - need) < 25:
        return None
    ok = D > need
    a = "Sì, c’è abbastanza spazio" if ok else "No, l’auto di fronte arriverà prima della fine del sorpasso"
    w = [x for x in ["Sì, c’è abbastanza spazio", "No, l’auto di fronte arriverà prima della fine del sorpasso",
                     "Sì, se lampeggio con i fari", "Sì, l’auto di fronte rallenterà"] if x != a]
    return item("Vuoi sorpassare a %d km/h. Il sorpasso durerà circa %d secondi. Di fronte arriva un’auto a %d km/h, a %d m da te. Puoi iniziare il sorpasso?"
                % (v1, t, v3, D), a, w, "I due veicoli si avvicinano a %d + %d = %d km/h ≈ %s m/s. In %d s: circa %s m. %s"
                % (v1, v3, v1 + v3, num((v1 + v3) / 3.6), t, num(need), "È meno di %d m." % D if ok else "È più di %d m: troppo rischioso." % D))


STEPS = ["Accendere le luci di emergenza", "Accostare il più a destra possibile", "Indossare il giubbotto retroriflettente", "Far uscire i passeggeri oltre il guard-rail",
         "Chiamare i soccorsi"]


def panne_order(R, lv):
    i = R.randrange(len(STEPS) - 1)
    a = STEPS[i + 1]
    w = [x for x in STEPS if x != a and x != STEPS[i]] + ["Aprire il cofano per riparare"]
    R.shuffle(w)
    return item("Hai un guasto in autostrada. Nell’ordine abituale, quale azione viene subito dopo «%s»?" % STEPS[i], a, w[:3],
                "L’ordine abituale: %s." % " → ".join(STEPS))


AUTO = [("hai saltato l’uscita", "Proseguire fino all’uscita successiva"),
        ("hai una gomma a terra", "Luci di emergenza, accostare sulla corsia di emergenza, giubbotto e passeggeri oltre il guard-rail"),
        ("sei stanco e sbadigli spesso", "Fermarsi alla prossima area di servizio per riposare"),
        ("vuoi immetterti dalla corsia di accelerazione", "Mettere la freccia e dare la precedenza ai veicoli in autostrada"),
        ("davanti a te si forma una coda", "Rallentare e accendere le luci di emergenza per avvisare chi segue"),
        ("hai sorpassato un camion e la corsia di destra è libera", "Rientrare nella corsia di destra")]


def autostrada(R, lv):
    s, a = R.choice(AUTO)
    w = pick3(R, [x[1] for x in AUTO] + ["Fare retromarcia sulla corsia di emergenza", "Restare nella corsia di sinistra"], a)
    return item("In autostrada %s. Che cosa fai?" % s, a, w,
                "In autostrada retromarcia e inversione sono vietate, la corsia di emergenza è riservata alle emergenze e si circola sulla corsia libera più a destra.")


# ================================================================ fermata e sosta
ST_QA = [
    ("A che distanza minima da un’intersezione è vietata la sosta?", "Meno di 5 metri", ["Meno di 1 metro", "Meno di 20 metri", "Meno di 50 metri"],
     "La sosta è vietata in prossimità delle intersezioni, a meno di 5 m dall’incrocio, perché toglie visibilità."),
    ("Puoi sostare davanti a un passo carrabile?", "No, è vietato", ["Sì, per 10 minuti", "Sì, di notte", "Sì, se resti al volante"],
     "Davanti ai passi carrabili segnalati la sosta è vietata: impedisce l’uscita dei veicoli."),
    ("Puoi sostare in uno stallo per disabili senza il contrassegno?", "No, è vietato", ["Sì, 5 minuti", "Sì, di notte", "Sì, se resti al volante"],
     "Gli stalli con le strisce gialle e il simbolo sono riservati ai veicoli con il contrassegno per persone con disabilità."),
    ("Che cosa devi fare in una zona con disco orario?", "Esporre il disco orario ben visibile con l’ora di arrivo", ["Pagare al parcometro",
     "Lasciare le luci di emergenza accese", "Niente di particolare"], "Il disco orario indica l’ora di arrivo; la durata permessa è indicata dal segnale."),
    ("Che cosa fai prima di aprire la portiera dal lato della strada?", "Guardo nello specchietto e mi giro per vedere ciclisti e moto", ["Apro di colpo",
     "Suono il clacson", "Non devo fare niente"], "Una portiera aperta senza guardare può far cadere un ciclista. Aprire con la mano opposta obbliga a girarsi."),
    ("In salita, quale marcia inserisci quando parcheggi?", "La prima", ["La retromarcia", "La folle", "La quinta"],
     "In salita si inserisce la prima, in discesa la retromarcia; il freno di stazionamento va sempre tirato."),
    ("In discesa, quale marcia inserisci quando parcheggi?", "La retromarcia", ["La prima", "La folle", "La terza"],
     "La marcia inserita trattiene l’auto se il freno di stazionamento cede."),
    ("Da che lato si sosta su una strada a doppio senso?", "A destra, nel senso di marcia", ["A sinistra, di fronte alle auto", "Al centro della carreggiata", "Sul marciapiede"],
     "Su una strada a doppio senso si sosta a destra. Nelle strade urbane a senso unico si può sostare anche a sinistra, se non c’è un divieto."),
    ("Puoi fermarti sulle strisce pedonali per far scendere un passeggero?", "No", ["Sì, per un minuto", "Sì, con le luci di emergenza", "Sì, di notte"],
     "Sugli attraversamenti pedonali sono vietate la fermata e la sosta."),
    ("Che cosa fai quando lasci l’auto in sosta?", "Spengo il motore, tiro il freno di stazionamento e chiudo a chiave", ["Lascio il motore acceso",
     "Lascio le chiavi nel quadro", "Lascio i finestrini aperti"], "Un’auto ben bloccata e chiusa evita incidenti e furti."),
    ("Puoi sostare in doppia fila?", "No, è vietato", ["Sì, per 15 minuti", "Sì, con le luci di emergenza", "Sì, se resti vicino all’auto"],
     "La sosta in doppia fila è vietata perché ostacola il traffico."),
    ("Puoi sostare su una pista ciclabile o sul marciapiede?", "No", ["Sì, per poco tempo", "Sì, di notte", "Sì, se non passa nessuno"],
     "Sulle piste ciclabili e sui marciapiedi la sosta è vietata (salvo diversa segnalazione per il marciapiede)."),
]
ST_TF = [
    "la distanza minima da un’intersezione per poter sostare è di [5 metri|1 metro|20 metri|50 metri]",
    "la sosta davanti a un passo carrabile è [vietata|permessa per 10 minuti|permessa di notte|consigliata]",
    "con il disco orario si indica [l’ora di arrivo|l’ora di partenza|la targa|il nome del conducente]",
    "in salita si parcheggia con [la prima|la retromarcia|la folle|la quinta] inserita",
    "in discesa si parcheggia con [la retromarcia|la prima|la folle|la terza] inserita",
    "su una strada a doppio senso si sosta [a destra|a sinistra|al centro|sul marciapiede]",
    "nelle strade urbane a senso unico si può sostare anche [a sinistra|in doppia fila|sulle strisce|sulla pista ciclabile], se non c’è un divieto",
    "prima di aprire la portiera dal lato strada si guarda [nello specchietto e dietro di sé|solo davanti|solo il cruscotto|solo il volante]",
    "sugli attraversamenti pedonali sono vietate [la fermata e la sosta|solo la sosta|solo la fermata di notte|nessuna delle due]",
    "la sosta in doppia fila è [vietata|permessa per 15 minuti|permessa con le luci di emergenza|permessa la domenica]",
    ("quando si lascia l’auto si spegne il motore e si tira il freno di stazionamento", "quando si lascia l’auto si lascia il motore acceso"),
    ("lo stallo per disabili è riservato ai veicoli con il contrassegno", "lo stallo per disabili è libero per 5 minuti"),
]

WHERE = [("sul marciapiede", "No, è vietato"), ("sulle strisce pedonali", "No, sono vietate fermata e sosta"),
         ("su una pista ciclabile", "No, è vietato"), ("davanti a un passo carrabile", "No, è vietato"),
         ("a 3 metri da un incrocio", "No, è vietato: serve almeno 5 metri"), ("in doppia fila", "No, è vietato"),
         ("in uno stallo con strisce blu, dopo aver pagato", "Sì, per il tempo pagato"),
         ("in uno stallo con strisce bianche, lungo il marciapiede a destra", "Sì, se nessun segnale lo vieta")]


def park_where(R, lv):
    s, a = R.choice(WHERE)
    if a.startswith("No"):
        w = ["Sì, per il tempo pagato", "Sì, se nessun segnale lo vieta", "Sì, con le luci di emergenza accese"]
    else:
        w = pick3(R, ["No, è vietato", "Sì, per il tempo pagato", "Sì, se nessun segnale lo vieta", "Sì, con le luci di emergenza accese"], a)
    return item("Puoi lasciare l’auto in sosta %s?" % s, a, w,
                "Sosta vietata su marciapiedi, piste ciclabili, davanti ai passi carrabili, in doppia fila e a meno di 5 m dagli incroci; sulle strisce pedonali "
                "sono vietate anche le fermate. Strisce blu: a pagamento. Strisce bianche: libere. Qui: %s." % a)


def disco(R, lv):
    h = R.choice([8, 9, 10, 11, 13, 14, 15, 16])
    m = R.choice([0, 10, 15, 20, 30, 40, 45, 50])
    dur = R.choice([60, 90, 120])
    end = h * 60 + m + dur
    a = "Alle %d:%02d" % (end // 60, end % 60)
    w = ["Alle %d:%02d" % (x // 60, x % 60) for x in sorted({end - 30, end + 30, end + 60, h * 60 + m + 60 if dur != 60 else end - 15}) if x != end]
    R.shuffle(w)
    return item("Arrivi in una zona con disco orario alle %d:%02d e imposti il disco su quest’ora. La durata permessa è di %s. Entro che ora devi ripartire?"
                % (h, m, {60: "1 ora", 90: "1 ora e mezza", 120: "2 ore"}[dur]), a, w[:3],
                "%d:%02d + %s = %d:%02d." % (h, m, {60: "1 h", 90: "1 h 30 min", 120: "2 h"}[dur], end // 60, end % 60))


def slope(R, lv):
    up = R.random() < 0.5
    a = "La prima" if up else "La retromarcia"
    w = [x for x in ["La prima", "La retromarcia", "La folle", "La quinta"] if x != a]
    return item("Parcheggi in una strada in %s. Quale marcia inserisci, oltre a tirare il freno di stazionamento?" % ("salita (il muso dell’auto verso l’alto)" if up else
                                                                                                            "discesa (il muso dell’auto verso il basso)"), a, w,
                "In salita la prima, in discesa la retromarcia. Così il motore trattiene l’auto se il freno di stazionamento cede.")


def time_gain(R, lv):
    d = R.choice([20, 30, 40, 50, 60, 100])
    v1, v2 = R.choice([(110, 130), (80, 90), (70, 90), (100, 110), (90, 110)])
    t1, t2 = d / v1 * 60, d / v2 * 60
    g = t1 - t2
    if round(g) < 1:
        return None
    a = "Circa %d %s" % (round(g), "minuto" if round(g) == 1 else "minuti")
    opts = sorted({round(g) * 3, round(g) + 5, round(g) * 10, round(g) + 2})
    w = ["Circa %d minuti" % x for x in opts if x != round(g) and x > 1]
    R.shuffle(w)
    if len(w) < 3:
        return None
    return item("Devi fare %d km. Quanto tempo guadagni andando a %d km/h invece che a %d km/h, senza fermarti?" % (d, v2, v1), a, w[:3],
                "A %d km/h: %d ÷ %d × 60 ≈ %s min. A %d km/h: ≈ %s min. Guadagno ≈ %s min, con uno spazio di arresto molto più lungo e più rischi."
                % (v1, d, v1, num(t1), v2, num(t2), num(g)))


AS = [("fai scendere un passeggero, motore acceso, senza lasciare il volante", "È una fermata"),
      ("carichi la spesa nel bagagliaio restando accanto all’auto", "È una fermata"),
      ("lasci l’auto davanti al panificio il tempo di comprare il pane", "È una sosta"),
      ("resti al volante mentre il tuo amico sale con i bagagli", "È una fermata"),
      ("lasci l’auto per andare al cinema", "È una sosta"),
      ("lasci l’auto davanti a casa per la notte", "È una sosta"),
      ("ti fermi un minuto per lasciare un pacco alla porta, accanto all’auto", "È una fermata")]


def ferma_sosta(R, lv):
    s, a = R.choice(AS)
    w = [x for x in ["È una fermata", "È una sosta", "Non è né fermata né sosta", "È una fermata solo di notte"] if x != a]
    return item("Fermi la tua auto: %s. È una fermata o una sosta?" % s, a, w,
                "La fermata è una breve sospensione della marcia per far salire o scendere persone o cose, con il conducente presente e pronto a ripartire. Altrimenti è sosta.")


UNITS = [
    U("precedenza-e-incroci", 1, "Precedenza: incroci, veicoli di emergenza e passaggi a livello", "Precedenza e incroci",
      "Quiz patente B: precedenza a destra, svolta a sinistra, pedoni e ciclisti, veicoli in servizio di emergenza, tram, lampeggiante giallo e passaggi a livello. 1000 domande con risposte.",
      "Senza segnali, la precedenza è a destra", "Precedenza a destra, segnali di precedenza, svolta a sinistra, pedoni e ciclisti, veicoli di emergenza, tram e passaggi a livello.",
      "Norme sulla precedenza agli incroci, veicoli in servizio di emergenza e passaggi a livello",
      ["Senza segnali né semaforo vale la <b>precedenza a destra</b>.",
       "Per <b>svoltare a sinistra</b> si lasciano passare i veicoli che arrivano di fronte. Quando si svolta si dà la precedenza ai <b>pedoni</b> e ai <b>ciclisti</b>.",
       "I veicoli in servizio di <b>emergenza</b> passano per primi quando usano <b>lampeggiante blu e sirena</b>; il lampeggiante giallo non dà la precedenza."],
      [("Vai diritto a un incrocio senza segnali. Un’auto arriva da sinistra. Chi passa?", ["Senza segnali: precedenza a destra", "L’auto arriva da sinistra"],
        "Passo per primo, con prudenza")],
      ["Credere che la strada più grande abbia sempre la precedenza senza segnali.", "Svoltare a destra senza guardare l’angolo cieco.", "Entrare in un passaggio a livello senza poterlo liberare."],
      [("Il veicolo da sinistra deve sempre lasciarmi passare?", "Solo se nessun segnale ti chiede di dare la precedenza. Con uno STOP o un «Dare precedenza» la dai tu."),
       ("Un carro attrezzi con il lampeggiante giallo ha la precedenza?", "No. Il lampeggiante giallo segnala un pericolo o un veicolo lento; la precedenza spetta ai veicoli di emergenza con lampeggiante blu e sirena.")],
      dict(qa=PR_QA, tf=PR_TF, topic="la precedenza"),
      [(36, ctx(crossing, GEN)), (12, ctx(emergency, GEN)), (12, ctx(rail, GEN))]),
    U("velocita-e-distanze", 2, "Velocità e distanze: limiti, spazio di arresto e distanza di sicurezza", "Velocità e distanze",
      "Quiz patente B: limiti di velocità secondo la strada, il meteo e l’anzianità di patente, spazio di reazione, di frenatura e di arresto, distanza di sicurezza. 1000 domande.",
      "Spazio di arresto = reazione + frenatura", "Limiti per strada, pioggia e neopatentati, regole pratiche per reazione e frenatura, velocità doppia e frenatura quadrupla, distanza di sicurezza.",
      "Limiti di velocità, velocità adeguata, spazio di arresto e distanza di sicurezza",
      ["<b>Spazio di reazione</b> (1 secondo): cifra delle decine × 3. <b>Spazio di frenatura</b> su strada asciutta: cifra delle decine al quadrato; sul bagnato circa 1,5 volte di più.",
       "Velocità <b>doppia</b>: spazio di frenatura <b>quattro volte</b> più lungo.",
       "Distanza di sicurezza: almeno <b>2 secondi</b> (decine × 6 in metri). Il limite è un massimo: la velocità va adattata a traffico e meteo."],
      [("Qual è lo spazio di arresto su strada asciutta a 80 km/h?", ["Reazione: 8 × 3 = 24 m", "Frenatura: 8 × 8 = 64 m", "24 + 64 = 88 m"], "Circa 88 m")],
      ["Pensare che a velocità doppia lo spazio di frenatura sia solo doppio.", "Tenere la stessa distanza dal veicolo davanti sotto la pioggia.",
       "Dimenticare i limiti più bassi dei neopatentati in autostrada."],
      [("Le regole pratiche sono esatte?", "No, danno un ordine di grandezza. Lo spazio reale dipende da pneumatici, freni, fondo stradale e stato del conducente."),
       ("Perché il limite cambia con la pioggia?", "Perché sul bagnato l’aderenza diminuisce e lo spazio di frenatura si allunga.")],
      dict(qa=SP_QA, tf=SP_TF, topic="la velocità e le distanze"),
      [(26, ctx(calc, GEN)), (10, ctx(compare, GEN)), (10, ctx(mps, GEN)), (14, ctx(speed_sit, WX)), (10, ctx(gap, GEN))]),
    U("sorpasso-e-autostrada", 3, "Sorpasso e autostrada: regole, divieti e guasti", "Sorpasso e autostrada",
      "Quiz patente B: sorpasso a sinistra e a destra, divieti di sorpasso, distanza dai ciclisti, durata del sorpasso, immissione in autostrada, corsia di emergenza e guasti. 1000 domande.",
      "Si sorpassa a sinistra, solo se si vede bene", "Lato del sorpasso, quando è vietato, 1,5 m dai ciclisti, tempo e spazio del sorpasso, autostrada, corsia di emergenza e cosa fare in caso di guasto.",
      "Sorpasso, circolazione in autostrada e comportamento in caso di guasto",
      ["Si sorpassa a <b>sinistra</b>. A destra solo un veicolo che svolta a sinistra e si è spostato, e il tram.",
       "Niente sorpasso con <b>striscia continua</b>, vicino a curve e dossi senza visibilità, agli incroci e ai passaggi a livello senza barriere. Ai ciclisti si lasciano, se possibile, <b>1,5 m</b>.",
       "In autostrada si circola sulla corsia libera più a <b>destra</b>; retromarcia e inversione sono vietate. In caso di guasto: luci di emergenza, <b>giubbotto prima di scendere</b>, passeggeri oltre il guard-rail."],
      [("Sorpassi a 90 km/h un camion che va a 60 km/h e devi guadagnare 50 m. Quanto dura il sorpasso?", ["Differenza: 30 km/h ≈ 8,3 m/s", "50 ÷ 8,3 ≈ 6 secondi"],
        "Circa 6 secondi")],
      ["Sorpassare su un dosso pensando che nessuno arrivi.", "Rientrare troppo presto davanti al veicolo sorpassato.", "Scendere dall’auto in autostrada senza giubbotto."],
      [("Si può sorpassare a destra in autostrada?", "Solo quando il traffico procede in file parallele continue. Con traffico scorrevole si sorpassa a sinistra."),
       ("Dove si mette il triangolo in caso di guasto?", "Dietro il veicolo, ad almeno 50 m e in modo che sia visibile da almeno 100 m, se si può fare senza pericolo.")],
      dict(qa=SOR_QA, tf=SOR_TF, topic="il sorpasso e l’autostrada"),
      [(14, ctx(no_over, GEN)), (12, ctx(ov_calc, GEN)), (8, ctx(lateral, GEN)), (10, ctx(ov_side, GEN)), (12, ctx(ov_safe, GEN)), (8, panne_order), (10, autostrada)]),
    U("fermata-e-sosta", 4, "Fermata e sosta: divieti, disco orario e strisce", "Fermata e sosta",
      "Quiz patente B: differenza tra fermata e sosta, dove è vietato sostare, 5 m dagli incroci, passi carrabili, doppia fila, disco orario, strisce blu e bianche, parcheggio in salita. 1000 domande.",
      "Fermata breve, sosta lunga", "Fermata o sosta, divieti vicino a incroci, strisce pedonali e passi carrabili, doppia fila, disco orario e parcheggio in salita e in discesa.",
      "Fermata e sosta: divieti, disco orario, stalli e sicurezza quando si lascia il veicolo",
      ["La <b>fermata</b> è breve, per far salire o scendere persone o cose, con il conducente presente. Altrimenti è <b>sosta</b>.",
       "Sosta vietata a meno di <b>5 m</b> dagli incroci, davanti ai passi carrabili, sul marciapiede, sulle piste ciclabili e in <b>doppia fila</b>; sulle strisce pedonali è vietata anche la fermata.",
       "In salita si inserisce la <b>prima</b>, in discesa la <b>retromarcia</b>, sempre con il freno di stazionamento tirato."],
      [("Arrivi alle 9:40 in una zona con disco orario di 1 ora e mezza. Entro che ora riparti?", ["9:40 + 1 h 30 min"], "Alle 11:10")],
      ["Lasciare l’auto in doppia fila «solo un minuto».", "Aprire la portiera senza guardare dietro.", "Parcheggiare in discesa con la folle."],
      [("Che cosa rischio se sosto in uno stallo per disabili?", "Una multa e la rimozione del veicolo: lo stallo è riservato ai veicoli con il contrassegno."),
       ("Le strisce blu sono sempre a pagamento?", "Di solito sì, negli orari indicati dal comune; fuori da quegli orari la sosta può essere gratuita.")],
      dict(qa=ST_QA, tf=ST_TF, topic="la fermata e la sosta"),
      [(16, ctx(park_where, GEN)), (14, ctx(disco, GEN)), (8, ctx(slope, GEN)), (12, ctx(ferma_sosta, GEN)), (10, ctx(time_gain, GEN))]),
]
