# -*- coding: utf-8 -*-
"""Teoriprøven klasse B, del 1: fareskilt, forbuds- og påbudsskilt, vikeplikt, forkjørsvei og opplysningsskilt,
trafikklys, politiets tegn og oppmerking (drv.py no trafikkskilt-og-oppmerking)."""
import drv
import no_drv_signs as S
import no_drv_q as Q
from sci_common import item
from us_dmv import near, cap

A_, B_, C_, D_, E_ = S.keys("A"), S.keys("B"), S.keys("C"), S.keys("D"), S.keys("E")
ALL = list(S.SIGNS)


def U(*a, **k):
    return drv.U("no", *a, **k)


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


GEN = ["", "Du kjører personbil.", "Du kjører med to venner til stranda.", "Du øvelseskjører med ledsageren din.",
       "Du kjører til jobben en tidlig morgen.", "Du kjører lillesøsteren din til skolen.", "Du kjører en lånt bil.", "Du kjører med fullt bagasjerom.",
       "Du kjører gjennom en bygd på Østlandet.", "Du kjører hjem fra hytta en søndag."]
WX = ["", "Det er mørkt.", "Det regner.", "Det er tåke.", "Det er tidlig om morgenen.", "Sola står lavt rett foran deg.", "Det er skumring."]


def stop_dist(v):
    return v / 3.6, (v / 10) ** 2 / 2


# ================================================================ fareskilt
A_QA = [
    ("Hvilken form og farge har fareskilt i Norge?", "En trekant med hvit bunn, rød kant og spissen opp",
     ["Et rundt skilt med hvit bunn og rød kant", "Et blått rektangel med hvitt symbol", "En trekant med hvit bunn og spissen ned"],
     "Fareskilt er trekanter med hvit bunn, rød kant og spissen opp. En trekant med spissen ned betyr vikeplikt."),
    ("Hva krever et fareskilt av deg?", "At du er ekstra oppmerksom og tilpasser farten til faren",
     ["At du alltid stanser ved skiltet", "At du bruker lydhornet", "At du slår på nødblinklyset"],
     "Et fareskilt forbyr ingenting, men forteller at det kommer en fare. Du skal være ekstra oppmerksom og senke farten om det trengs."),
    ("Under et fareskilt står et underskilt med «200 m». Hva betyr det?", "Faren begynner om omtrent 200 meter",
     ["Faren er 200 meter lang", "Du får kjøre 200 meter til", "Du skal holde 200 meters avstand til bilen foran"],
     "Et underskilt med bare en avstand forteller hvor langt det er til faren."),
    ("Når er faren for viltpåkjørsler størst?", "I grålysningen og skumringen, særlig om høsten og vinteren",
     ["Midt på dagen", "Bare om sommeren", "Bare i helgene"],
     "Elg, hjort og rådyr er mest i bevegelse i grålysningen og skumringen, og faren er størst i den mørke tiden av året."),
    ("Et rådyr dukker plutselig opp i vegen. Hva er som regel klokest?", "Bremse kraftig og holde rattet rett",
     ["Svinge kraftig til siden", "Gi gass for å rekke forbi", "Slippe rattet"],
     "En kraftig unnamanøver ender ofte i grøfta eller mot møtende trafikk. Det er bedre å bremse og styre rett fram."),
    ("Du ser et rådyr krysse vegen foran deg. Hva bør du tenke på?", "Det kommer ofte flere dyr etter det første",
     ["Dyret springer alltid tilbake", "Det er aldri mer enn ett dyr", "Du skal bruke lydhornet og gi gass forbi"],
     "Rådyr og elg går ofte flere sammen. Senk farten og vær klar for flere dyr."),
    ("Hva står rett foran en planovergang uten bommer?", "Et kryssmerke",
     ["Et stoppskilt", "Et vikepliktskilt", "Et skilt om parkering forbudt"],
     "Kryssmerket står ved planovergangen. Toget har alltid forrang."),
    ("Hva gjør du ved skiltet «glattkjøring»?", "Kjører rolig og unngår brå bremsing, gasspådrag og rattbevegelser",
     ["Kjører fortere for å komme fort forbi", "Holder bremsepedalen inne", "Slår på tåkebaklyset"],
     "På en glatt veg mister dekkene fort grepet. Rolig kjøring uten brå bevegelser hjelper."),
    ("Hva gjør du før en lang og bratt nedoverbakke?", "Girer ned i tide og bruker motorbremsen",
     ["Kjører i fri", "Bremser bare med fotbremsen hele vegen", "Setter på parkeringsbremsen"],
     "I en lang nedoverbakke kan bremsene bli overopphetet hvis du bare bruker fotbremsen. Et lavere gir hjelper deg å bremse."),
    ("Hva varsler skiltet med et utropstegn om?", "En fare som ikke har et eget skilt",
     ["En politikontroll", "Slutten på alle forbud", "En parkeringsplass"],
     "Skiltet «annen fare» varsler om en fare som ikke har eget skilt. Ofte står det på et underskilt hva det er."),
    ("Hva betyr kryssmerket med et underskilt som viser flere spor?", "Planovergangen har mer enn ett spor",
     ["Det kommer flere tog etter hverandre", "Overgangen har bommer", "Du kan kjøre over uten å se"],
     "Ved flere spor kan ett tog skjule et annet. Vent til du ser at alle spor er frie."),
    ("Hva gjør du ved skiltet «smalere veg»?", "Senker farten og ser opp for møtende trafikk",
     ["Tar alltid forkjørsretten", "Kjører opp på fortauet", "Slår på nødblinklyset"],
     "Når vegen blir smalere, blir det mindre plass. Kjør rolig og tilpass deg møtende trafikk."),
    ("Du har kjørt på en elg. Hva må du gjøre?", "Sikre stedet, ringe politiet og merke stedet om du kan",
     ["Kjøre videre hvis bilen virker", "Ringe bare forsikringsselskapet neste dag", "Flytte dyret selv og kjøre videre"],
     "Påkjørsel av elg, hjort og rådyr skal meldes til politiet, også om dyret løp videre. Merk stedet slik at ettersøket finner det."),
]
A_TF = [
    "fareskilt er trekanter med spissen [opp|ned|til venstre|til høyre]",
    "fareskilt har i Norge [hvit|gul|blå|grønn] bunn",
    "et underskilt med bare en avstand forteller [hvor langt det er til faren|hvor fort du får kjøre|hvor du får parkere|hvor lang strekningen er]",
    "skiltet med et kryss varsler om et vegkryss der [høyreregelen|forkjørsregelen|venstreregelen|stopplikten] gjelder",
    "elg og rådyr er mest i bevegelse [i grålysningen og skumringen|midt på dagen|bare om sommeren|bare på søndager]",
    "på en glatt veg skal du unngå [brå bremsing og rattbevegelser|å holde jevn fart|lav fart|lang avstand til bilen foran]",
    "før en bratt nedoverbakke skal du i tide [gire ned|gire opp|kjøre i fri|sette på parkeringsbremsen]",
    "kryssmerket står ved en planovergang [uten bommer|med bommer|for trikk|etter krysset]",
    "skiltet med et utropstegn varsler om [en annen fare|en politikontroll|en parkeringsplass|slutten på et forbud]",
    "skiltet med barn står ofte ved [en skole eller lekeplass|en motorvei|en bensinstasjon|en planovergang]",
    "når et rådyr har krysset vegen, skal du være klar for [flere dyr|at det ikke kommer flere|å øke farten igjen med en gang|at vegen er fri resten av turen]",
    "påkjørsel av elg skal meldes til [politiet|kommunen|bilforhandleren|ingen]",
    ("et fareskilt krever ekstra oppmerksomhet", "et fareskilt betyr alltid at du skal stanse"),
    ("ved smalere veg skal du se opp for møtende trafikk", "ved smalere veg har du alltid forkjørsrett"),
]
HAZ = [("fare", "En fare som ikke har et eget skilt"), ("barn", "Barn ved en skole eller lekeplass"), ("elg", "Elg som kan komme ut i vegen"),
       ("dyr", "Rådyr som kan krysse vegen"), ("glatt", "Glatt kjørebane"), ("is", "Frossen eller snødekt kjørebane"), ("vegarbeid", "Arbeid på vegen"),
       ("gangfelt-a", "Et gangfelt"), ("syklende", "Syklister og mopedførere"), ("uten-bommer", "En planovergang uten bommer"),
       ("bommer", "En planovergang med bommer"), ("bakke", "En bratt nedoverbakke"), ("smalere", "En veg som blir smalere fra begge sider"),
       ("ujevn", "En ujevn veg eller et fartshump"), ("lys-a", "Et trafikklys"), ("kurve", "En farlig sving"),
       ("kurver", "Flere farlige svinger, den første til venstre"), ("kryss", "Et vegkryss der høyreregelen gjelder"), ("sporveg", "En sporvei som krysser vegen"),
       ("rundkjoring-a", "En rundkjøring")]


def hazard(R, lv):
    k, a = R.choice(HAZ)
    w = near(R, [x[1] for x in HAZ if x[0] != k], a)
    return item(S.one(k) + "Hva varsler dette skiltet om?", a, w, "Dette er skiltet «%s»: %s." % (S.SIGNS[k]["name"], S.SIGNS[k]["meaning"]))


def a_dist(R, lv):
    k = R.choice([x for x in A_ if not x.startswith("kryssmerke")])
    z = R.choice([50, 100, 150, 200, 250, 300, 400, 500, 800])
    if R.random() < 0.6:
        opts = ["Om omtrent %d meter" % x for x in (50, 100, 150, 200, 250, 300, 400, 500, 800) if x != z]
        R.shuffle(opts)
        return item(S.one(k) + "Under dette skiltet står et underskilt med «%d m». Hvor begynner faren?" % z, "Om omtrent %d meter" % z,
                    opts[:3], "Et underskilt med en avstand forteller hvor langt det er til faren: omtrent %d meter." % z)
    km = R.choice([1, 2, 3, 4, 5])
    a = "På en strekning på omtrent %d km" % km
    w = ["Om omtrent %d km" % km, "Bare de første %d meterne" % (km * 100), "På en strekning på omtrent %d km" % (km + 2)]
    return item(S.one(k) + "Under dette skiltet står et underskilt med «%d km» og piler opp og ned. Hva betyr det?" % km, a, w,
                "Piler på underskiltet betyr at faren gjelder på hele strekningen: her omtrent %d km." % km)


def moose(R, lv):
    v = R.choice([50, 60, 70, 80, 90, 100])
    react, brake = stop_dist(v)
    s = round(react + brake)
    a = "Omtrent %d meter" % s
    w = ["Omtrent %d meter" % x for x in sorted({round(react), round(brake), s * 2, s + 20, max(5, s - 20)}) if x != s]
    R.shuffle(w)
    animal = R.choice(["en elg", "et rådyr", "en hjort", "en rein"])
    return item(S.one("elg" if animal in ("en elg", "en hjort", "en rein") else "dyr") + "Du kjører i %d km/t forbi dette skiltet og ser plutselig %s i vegen. Hvor lang er stopplengden din omtrent? "
                "Regn med reaksjonstid på 1 sekund (farten ÷ 3,6) og bremselengden (farten ÷ 10)² ÷ 2." % (v, animal), a, w[:3],
                "Reaksjonslengde: %d ÷ 3,6 ≈ %d m. Bremselengde: (%d ÷ 10)² ÷ 2 = %d m. Til sammen omtrent %d m." % (v, round(react), v, round(brake), s))


RAIL = [("Ved planovergangen blinker de røde lysene og en klokke ringer.", "Stanse foran overgangen og vente til lysene slukker"),
        ("Ved planovergangen begynner bommene å gå ned.", "Ikke kjøre ut på overgangen, men stanse foran den"),
        ("Ved en overgang med kryssmerke ser du et tog et stykke unna.", "Stanse og la toget passere"),
        ("Etter overgangen står det kø, og det er ikke plass til bilen din etter sporene.", "Vente foran overgangen til det er plass etter sporene"),
        ("Bilen stopper midt på sporene og klokka begynner å ringe.", "Straks gå ut, få alle bort fra sporene og ringe 112"),
        ("Et tog har nettopp passert en overgang med flere spor, men de røde lysene blinker fortsatt.", "Vente, fordi et tog til kan komme på et annet spor")]


def rail(R, lv):
    sit, a = R.choice(RAIL)
    w = pick3(R, [x[1] for x in RAIL] + ["Kjøre fort over før toget kommer", "Kjøre i sikksakk rundt bommene"], a)
    return item("%s Hva gjør du?" % sit, a, w,
                "Røde blinkende lys og bommer som går ned betyr at du ikke får kjøre ut på overgangen. På sporene får du aldri stanse, "
                "så du kjører bare over hvis det er plass etter sporene.")


# ================================================================ forbuds- og påbudsskilt
C_QA = [
    ("Hva betyr runde skilt med hvit bunn og rød kant?", "Et forbud, for eksempel innkjøring forbudt eller en fartsgrense",
     ["En advarsel om fare", "Vegvisning til en by", "Et påbud om å kjøre en bestemt veg"],
     "Runde skilt med hvit bunn og rød kant er forbudsskilt. Runde blå skilt er påbudsskilt."),
    ("Hva betyr runde blå skilt?", "Et påbud, for eksempel påbudt kjøreretning eller påbudt sykkelveg",
     ["Et forbud", "En advarsel", "En parkeringsplass"],
     "Runde blå skilt forteller hva du skal gjøre. De er påbudsskilt."),
    ("Hva er forskjellen på å stanse og å parkere?", "Å stanse er å stå stille kort for å slippe av eller på passasjerer eller laste; å parkere er å forlate kjøretøyet lenger",
     ["Å stanse kan vare høyst fem minutter, å parkere lenger", "Når du stanser, går alltid motoren", "Det er ingen forskjell"],
     "Du parkerer når kjøretøyet blir stående lenger enn det som trengs for å slippe av eller på passasjerer eller laste."),
    ("Får du stanse for å slippe av en passasjer der det er parkering forbudt?", "Ja, det er å stanse, og det er tillatt",
     ["Nei, du får ikke stanse i det hele tatt", "Ja, men høyst et kvarter", "Ja, hvis du har nødblinklyset på i en halvtime"],
     "Skiltet «parkering forbudt» forbyr parkering. Å stanse for å slippe av eller på noen er tillatt."),
    ("Får du slippe av en passasjer der det er stans forbudt?", "Nei, her får du ikke stanse i det hele tatt",
     ["Ja, hvis det går fort", "Ja, hvis du slår på nødblinklyset", "Ja, hvis du blir sittende i bilen"],
     "Ved «stans forbudt» får du ikke stanse, ikke engang en kort stund."),
    ("Får du kjøre forbi en syklist der det er forbikjøring forbudt?", "Ja, forbudet gjelder motorvogner med mer enn to hjul",
     ["Nei, du får ikke kjøre forbi noen", "Bare hvis syklisten vinker", "Bare i tettbygd strøk"],
     "Forbikjøringsforbudet gjelder motorvogner med mer enn to hjul. Syklister, mopeder og motorsykler får du kjøre forbi når det kan skje trygt."),
    ("Hva betyr skiltet «innkjøring forbudt»?", "Du får ikke kjøre inn på vegen fra denne retningen",
     ["Du får ikke parkere her", "Vegen er stengt for gående", "Du må stanse her"],
     "Det røde skiltet med en hvit strek betyr at du ikke får kjøre inn fra din side, ofte fordi vegen er enveiskjørt."),
    ("Hvordan bruker du retningsviser i en rundkjøring?", "Du blinker til høyre før du kjører ut",
     ["Du blinker til venstre hele tiden i rundkjøringen", "Du blinker aldri i en rundkjøring", "Du blinker til venstre når du kjører ut"],
     "Når du kjører ut av rundkjøringen, blinker du til høyre, slik at andre forstår hva du skal gjøre."),
    ("Hvem har som regel forkjørsrett i en rundkjøring?", "Trafikken i rundkjøringen, fordi det står vikepliktskilt ved innkjøringene",
     ["Trafikken som skal kjøre inn", "Alltid det største kjøretøyet", "Alltid trafikken fra høyre, også med vikeplikt"],
     "Nesten alle rundkjøringer har vikeplikt ved innkjøringene. Da har du vikeplikt for trafikken i rundkjøringen."),
    ("Hvor lenge gjelder et fartsgrenseskilt?", "Til et nytt fartsgrenseskilt kommer eller grensen oppheves",
     ["Alltid bare 500 meter", "Til neste kryss, også uten skilt", "Til slutten av dagen"],
     "En fartsgrense gjelder til det kommer et nytt fartsgrenseskilt eller et skilt som viser at grensen opphører."),
    ("Får du snu ved skiltet «forbudt for u-sving»?", "Nei, du får ikke snu på det stedet",
     ["Ja, hvis ingen kommer", "Ja, men bare om natta", "Ja, hvis du har nødblinklyset på"],
     "Skiltet forbyr u-sving på stedet. Finn et annet sted der det er tillatt og trygt."),
    ("Hva betyr et blått rundt skilt med en hvit pil på skrå ned til høyre?", "Du må passere på høyre side av skiltet",
     ["Du må svinge til høyre", "Vegen heller nedover", "Du får ikke kjøre forbi til høyre"],
     "Det er skiltet «påbudt kjørefelt til høyre»: du kjører til høyre for skiltet eller hindringen."),
]
C_TF = [
    "runde skilt med hvit bunn og rød kant er [forbudsskilt|påbudsskilt|fareskilt|opplysningsskilt]",
    "runde blå skilt er [påbudsskilt|forbudsskilt|fareskilt|vikepliktskilt]",
    "der det er parkering forbudt, får du [stanse for å slippe av noen|parkere en time|parkere hele natta|ikke stanse i det hele tatt]",
    "der det er stans forbudt, får du [ikke stanse|parkere kort|laste i en time|slippe av noen]",
    "forbikjøringsforbudet gjelder motorvogner med [mer enn to hjul|to hjul|bare fire hjul|alle slags hjul]",
    "skiltet «innkjøring forbudt» betyr at du ikke får kjøre inn [fra din side|i begge retninger med sykkel|om natta|hvis du har tilhenger]",
    "når du kjører ut av en rundkjøring, blinker du til [høyre|venstre|ingen side|først venstre og så høyre]",
    "i en rundkjøring kjører du [mot klokka|med klokka|i den retningen du vil|alltid i det ytterste feltet]",
    "en fartsgrense gjelder til [et nytt fartsgrenseskilt kommer eller den opphører|neste kryss uten skilt|500 meter etter skiltet|slutten av dagen]",
    "på en påbudt sykkelveg får du [ikke|bare om natta|alltid|bare med nødblinklys] kjøre bil",
    "skiltet med tallet 30 og ordet SONE gjelder i [hele området|bare 100 meter|bare om natta|bare for lastebiler]",
    ("der det er parkering forbudt, får du laste og losse", "der det er parkering forbudt, får du ikke laste og losse"),
    ("ved forbudt for alle kjøretøy får du trille en sykkel", "ved forbudt for alle kjøretøy får du ikke engang trille en sykkel"),
]


def speed_scene(R, lv):
    lim = R.choice([30, 40, 50, 60, 70, 80])
    over = R.choice([4, 7, 9, 12, 14, 17, 21, 24, 28, 33, 38, 44, 53, 58])
    v = lim + over
    k = R.randrange(3)
    if k == 0:
        a = "%d km/t" % over
        w = ["%d km/t" % x for x in sorted({max(1, over - 3), over + 3, over + 7, max(1, over - 6), over + 10}) if x != over]
        R.shuffle(w)
        return item(S.one("fart-%d" % lim) + "Du kjører i %d km/t forbi dette skiltet. Hvor mange km/t for fort kjører du?" % v, a, w[:3], "%d − %d = %d km/t." % (v, lim, over))
    if k == 1:
        d = R.choice([5, 10, 15, 20, 30])
        t0, t1 = d / lim * 60, d / v * 60
        gain = round(t0 - t1, 1)
        if gain < 0.5:
            return None
        f = lambda x: ("%.1f" % x).replace(".", ",").replace(",0", "") + " minutter"
        a = f(gain)
        w = list(dict.fromkeys(f(x) for x in (gain * 2, gain + 3, max(0.5, round(gain / 2, 1)), round(t1, 1)) if abs(x - gain) > 0.2))
        if len(w) < 3:
            return None
        return item(S.one("fart-%d" % lim) + "Du skal kjøre %d km. Hvor mye tid sparer du hvis du kjører i %d km/t i stedet for %d km/t?" % (d, v, lim),
                    a, w[:3], "I %d km/t tar det %s, i %d km/t tar det %s. Du sparer bare %s, men stopplengden blir mye lengre."
                    % (lim, f(round(t0, 1)), v, f(round(t1, 1)), a))
    react0, brake0 = stop_dist(lim)
    react1, brake1 = stop_dist(v)
    a = "Omtrent %d meter" % round(react1 + brake1)
    w = ["Omtrent %d meter" % x for x in sorted({round(react0 + brake0), round(brake1), round(react1 + brake1) + 25, round(react1)}) if x != round(react1 + brake1)]
    R.shuffle(w)
    return item(S.one("fart-%d" % lim) + "Du kjører i %d km/t forbi dette skiltet. Hvor lang er stopplengden din? Regn reaksjonslengden som farten ÷ 3,6 "
                "og bremselengden som (farten ÷ 10)² ÷ 2." % v, a, w[:3],
                "Reaksjonslengde %d ÷ 3,6 ≈ %d m og bremselengde (%d ÷ 10)² ÷ 2 = %d m, altså omtrent %d m. I %d km/t hadde den vært omtrent %d m."
                % (v, round(react1), v, round(brake1), round(react1 + brake1), lim, round(react0 + brake0)))


WANT = [("slippe av en passasjer", True), ("gi passasjeren din en eske fra bagasjerommet", True), ("handle i en time", False),
        ("vente ti minutter på en venn som ikke er klar", False), ("la bilen stå over natta", False),
        ("la bestemoren din stige inn", True), ("raskt laste ut en pakke som du leverer med en gang", True), ("gå og kjøpe en kaffe på kafeen", False)]


def halt_scene(R, lv):
    key = R.choice(["parkering-forbudt", "stans-forbudt"])
    want, quick = R.choice(WANT)
    if key == "stans-forbudt":
        a, why = "Nei", "Ved stans forbudt får du ikke stanse i det hele tatt, ikke engang kort."
    elif quick:
        a, why = "Ja", "Det er å stanse: slippe av eller på passasjerer eller laste. Det er tillatt der det bare er parkering forbudt."
    else:
        a, why = "Nei", "Da forlater du bilen lenger enn det som trengs for å slippe av eller laste. Det er parkering, og det er forbudt her."
    w = {"Ja": ["Nei", "Bare med nødblinklyset på", "Bare med en parkeringsskive"],
         "Nei": ["Ja", "Bare med nødblinklyset på", "Bare med en parkeringsskive"]}[a]
    return item(S.one(key) + "Her står dette skiltet. Du vil %s. Får du det?" % want, a, w, why)


ROUND = [("du kjører inn og skal ta første avkjøring", "Du blinker til høyre allerede når du kjører inn"),
         ("du skal ta tredje avkjøring", "Du blinker til høyre før du kjører ut ved tredje avkjøring"),
         ("du skal kjøre hele runden for å snu", "Du kjører mot klokka rundt og blinker til høyre før du kjører ut"),
         ("du har passert avkjøringen før den du skal ta", "Du blinker til høyre for å vise at du skal ut ved neste avkjøring")]
ROUND_W = ["Du blinker til venstre til du har forlatt rundkjøringen", "Du slår på nødblinklyset", "Du blinker til venstre før du kjører ut"]


def roundabout(R, lv):
    if R.random() < 0.5:
        sit, a = R.choice(ROUND)
        w = pick3(R, [x[1] for x in ROUND if x[1] != a] + ROUND_W, a)
        return item(S.one("rundkjoring") + "Foran deg står dette skiltet, og %s. Hvordan bruker du retningsviseren?" % sit, a, w,
                    "Det viktigste er at du blinker til høyre før du kjører ut av rundkjøringen, slik at de som venter ved innkjøringene forstår hva du gjør.")
    teeth = R.random() < 0.65
    who = R.choice(["en varebil", "en buss", "en motorsykkel", "en personbil"])
    a = "Du, fordi det er vikeplikt ved innkjøringen" if teeth else "%s, fordi høyreregelen gjelder når det ikke er vikeplikt" % cap(who)
    w = ["Du, fordi det er vikeplikt ved innkjøringen", "%s, fordi høyreregelen gjelder når det ikke er vikeplikt" % cap(who),
         "Den som kjører fortest", "%s, fordi den er størst" % cap(who)]
    w = [x for x in w if x != a]
    return item(S.one("rundkjoring") + "Du kjører i rundkjøringen. Fra høyre vil %s kjøre inn. Ved den innkjøringen %s. Hvem har forkjørsrett?"
                % (who, "er det vikelinje og vikepliktskilt" if teeth else "er det verken vikelinje eller vikepliktskilt"), a, w,
                "Med vikeplikt ved innkjøringen har trafikken i rundkjøringen forkjørsrett. Uten vikeplikt gjelder høyreregelen.")


OVERTAKE = [("en syklist", "Ja, hvis det kan skje trygt", "Forbikjøringsforbudet gjelder ikke syklister."),
            ("en moped som kjører 40 km/t", "Ja, hvis det kan skje trygt", "En moped har to hjul, så den omfattes ikke av forbudet."),
            ("en motorsykkel uten sidevogn", "Ja, hvis det kan skje trygt", "Tohjuls motorsykler omfattes ikke av forbudet."),
            ("en personbil som kjører 60 km/t", "Nei", "En personbil er en motorvogn med mer enn to hjul."),
            ("en lastebil", "Nei", "En lastebil er en motorvogn med mer enn to hjul."),
            ("en traktor", "Nei", "En traktor er en motorvogn med mer enn to hjul."),
            ("en rytter til hest", "Ja, hvis det kan skje trygt", "En hest er ikke en motorvogn.")]


def overtake(R, lv):
    who, a, why = R.choice(OVERTAKE)
    w = ["Ja, hvis det kan skje trygt", "Nei", "Bare hvis du bruker lydhornet først", "Bare utenfor tettbygd strøk"]
    w = [x for x in w if x != a]
    return item(S.one("forbikjoring") + "Her står dette skiltet. Foran deg kjører %s. Får du kjøre forbi?" % who, a, w, why)


# ================================================================ vikeplikt, forkjørsvei og opplysningsskilt
B_QA = [
    ("Hvilken fartsgrense gjelder i tettbygd strøk når ingen skilt viser noe annet?", "50 km/t", ["30 km/t", "40 km/t", "60 km/t"],
     "Den generelle fartsgrensen i tettbygd strøk er 50 km/t. Mange steder er det skiltet lavere grenser, for eksempel 40 eller 30 km/t."),
    ("Hvilken fartsgrense gjelder utenfor tettbygd strøk når ingen skilt viser noe annet?", "80 km/t", ["70 km/t", "90 km/t", "60 km/t"],
     "Den generelle fartsgrensen utenfor tettbygd strøk er 80 km/t. På mange veger viser skilt en annen grense."),
    ("Hva er den høyeste fartsgrensen på norske motorveier?", "110 km/t", ["120 km/t", "130 km/t", "100 km/t"],
     "Den høyeste fartsgrensen i Norge er 110 km/t, og den gjelder bare der det er skiltet, på deler av motorveinettet."),
    ("Hvor fort får du kjøre i et gatetun?", "I gangfart", ["30 km/t", "20 km/t", "50 km/t"],
     "I et gatetun får du ikke kjøre fortere enn gangfart. De gående har forrang."),
    ("Hvor får du parkere i et gatetun?", "Bare på plasser som er merket for parkering", ["Overalt unntatt på fortauet", "Overalt, men høyst en time", "Ingen steder"],
     "I et gatetun får du bare parkere på plasser som er merket for parkering."),
    ("Du kjører ut fra et gatetun. Hvem har forkjørsrett?", "Trafikken på vegen du kjører ut på; du har vikeplikt",
     ["Du, hvis du kommer fra høyre", "Den som kommer først", "Bare de gående"],
     "Den som kjører ut fra et gatetun, har vikeplikt for all trafikk på vegen."),
    ("Hvilke kjøretøy får kjøre på motorvei?", "Kjøretøy som kan og får kjøre minst 40 km/t",
     ["Alle kjøretøy, også sykler", "Bare personbiler", "Kjøretøy som kan kjøre minst 100 km/t"],
     "På motorvei og motortrafikkvei får bare kjøretøy som kan og får kjøre minst 40 km/t, kjøre."),
    ("Hva betyr det gule rombeformede skiltet med hvit kant?", "Du kjører på en forkjørsvei, og trafikk fra sidevegene har vikeplikt",
     ["Det kommer et kryss med høyreregel", "Du har vikeplikt", "Tettbygd strøk begynner"],
     "På en forkjørsvei har trafikk fra sidevegene vikeplikt for deg, også trafikk fra høyre."),
    ("Hva betyr den røde trekanten med spissen ned?", "Du har vikeplikt for trafikken på vegen du kjører inn på",
     ["Du har alltid forkjørsrett", "Det kommer en farlig sving", "Du må alltid stanse helt"],
     "Vikeplikt betyr at du skal la andre kjøre først. Stanse trenger du bare hvis det er nødvendig."),
    ("Hva er forskjellen på vikeplikt og stopplikt?", "Ved stopplikt må du alltid stanse, ved vikeplikt bare når det trengs",
     ["Det er ingen forskjell", "Ved vikeplikt må du alltid stanse", "Ved stopplikt trenger du bare å senke farten"],
     "Ved stoppskiltet skal du alltid stanse helt ved stopplinjen, selv om vegen er fri."),
    ("Hvor skal du stanse ved stoppskilt hvis det ikke er noen stopplinje?", "Der du har god oversikt over vegen du skal kjøre inn på",
     ["Midt i krysset", "Akkurat ved skiltet, selv om du ikke ser noe", "Du trenger ikke stanse uten stopplinje"],
     "Uten stopplinje stanser du der du har god oversikt over den kryssende vegen."),
    ("Hva gjelder når forkjørsveien slutter?", "Andre regler, ofte høyreregelen, gjelder i kryssene etter skiltet",
     ["Du har fortsatt forkjørsrett overalt", "Du må stanse i hvert kryss", "Fartsgrensen blir automatisk 30 km/t"],
     "Etter skiltet «slutt på forkjørsvei» har du ikke lenger forkjørsrett. Se etter skilt, ellers gjelder høyreregelen."),
]
B_TF = [
    "den generelle fartsgrensen i tettbygd strøk er [50|30|40|60] km/t",
    "den generelle fartsgrensen utenfor tettbygd strøk er [80|70|90|60] km/t",
    "den høyeste fartsgrensen i Norge er [110|120|130|100] km/t",
    "i et gatetun får du kjøre høyst i [gangfart|30 km/t|20 km/t|40 km/t]",
    "i et gatetun får du parkere [bare på merkede plasser|overalt|høyst en time hvor som helst|på fortauet]",
    "den som kjører ut fra et gatetun, har [vikeplikt|forkjørsrett|alltid stopplikt|alltid grønt lys]",
    "på motorvei får bare kjøretøy som kan og får kjøre minst [40|30|50|60] km/t, kjøre",
    "det gule rombeformede skiltet betyr [forkjørsvei|vikeplikt|tettbygd strøk|motorvei]",
    "ved stoppskilt må du [alltid stanse|bare senke farten|bruke lydhornet|blinke til høyre]",
    "ved vikeplikt trenger du bare å stanse [når det trengs|i hvert kryss|om natta|ved rødt lys]",
    "etter skiltet «slutt på forkjørsvei» gjelder ofte [høyreregelen|forkjørsregelen|stopplikt|venstreregelen]",
    ("på motorvei får du ikke snu", "på motorvei får du snu hvis det er tomt"),
    ("i et gatetun har de gående forrang", "i et gatetun har bilene forrang foran de gående"),
]


def zone_speed(R, lv):
    k = R.choice(["gatetun", "motorveg", "motortrafikkveg", "sone-30", "fart-60", "fart-90"])
    s = {"gatetun": "Gangfart", "motorveg": "Det skiltene viser, høyst 110 km/t",
         "motortrafikkveg": "Det skiltene viser, ofte 80 eller 90 km/t", "sone-30": "30 km/t", "fart-60": "60 km/t", "fart-90": "90 km/t"}[k]
    w = [x for x in ["50 km/t", "80 km/t", "Gangfart", "30 km/t", "60 km/t", "90 km/t", "Det skiltene viser, høyst 110 km/t"] if x != s]
    R.shuffle(w)
    extra = R.choice(["", " Ingen andre fartsgrenseskilt er å se.", " Det er natt og vegen er tom.", " Det er fint vær."])
    return item(S.one(k) + "Du har nettopp passert dette skiltet.%s Hvilken fart gjelder?" % extra, s, w[:3],
                "Ved %s gjelder: %s." % (Q.nm(k), S.SIGNS[k]["meaning"]))


def area_speed(R, lv):
    place, a, why = R.choice([
        ("i et boligområde i tettbygd strøk", "50 km/t", "I tettbygd strøk er den generelle fartsgrensen 50 km/t."),
        ("på en landeveg mellom to bygder", "80 km/t", "Utenfor tettbygd strøk er den generelle fartsgrensen 80 km/t."),
        ("gjennom et sentrum med gatelys og hus tett i tett", "50 km/t", "I tettbygd strøk er den generelle fartsgrensen 50 km/t."),
        ("på en grusveg i skogen", "80 km/t", "Den generelle grensen utenfor tettbygd strøk er 80 km/t, men du må tilpasse farten til vegen."),
        ("på en fjellovergang uten bebyggelse", "80 km/t", "Utenfor tettbygd strøk gjelder 80 km/t hvis ikke skilt viser noe annet.")])
    w = [x for x in ["50 km/t", "80 km/t", "60 km/t", "70 km/t", "90 km/t"] if x != a]
    R.shuffle(w)
    return item("Du kjører %s. Du har ikke sett noe fartsgrenseskilt. Hvilken fartsgrense gjelder?" % place, a, w[:3],
                why + " Uansett skal du alltid tilpasse farten til forholdene.")


def motorway_rules(R, lv):
    rows = [("snu", "Nei"), ("rygge", "Nei"), ("stanse på vegskulderen for å ta en pause", "Nei"), ("kjøre med en moped", "Nei"),
            ("sykle", "Nei"), ("stanse på vegskulderen når motoren har stoppet", "Ja, hvis du ikke kan kjøre av vegen"),
            ("kjøre bil med tilhenger i 80 km/t", "Ja"), ("kjøre forbi på høyre side når trafikken står i kø", "Ja, hvis trafikken i alle felt står i kø"),
            ("stanse for å plukke opp en haiker", "Nei"), ("kjøre inn på motorveien fra påkjøringsrampen", "Ja")]
    act, a = R.choice(rows)
    w = [x for x in ["Ja", "Nei", "Ja, hvis du ikke kan kjøre av vegen", "Ja, hvis trafikken i alle felt står i kø", "Bare om natta", "Bare med nødblinklyset på"] if x != a]
    R.shuffle(w)
    k = R.choice(["motorveg", "motortrafikkveg"])
    return item(S.one(k) + "Du kjører på en %s. Får du %s?" % ("motorvei" if k == "motorveg" else "motortrafikkvei", act), a, w[:3],
                "På motorvei og motortrafikkvei får du ikke snu, rygge eller stanse unntatt i nødsfall, og bare kjøretøy som kan kjøre minst 40 km/t, får kjøre der.")


PRIO = [("forkjorsveg", "Fra en sideveg til høyre kommer en bil.", "Kjøre videre forsiktig, fordi bilen fra høyre har vikeplikt"),
        ("forkjorsveg", "Fra venstre kommer en lastebil fra en sideveg.", "Kjøre videre forsiktig, fordi lastebilen har vikeplikt"),
        ("forkjorsveg-slutt", "I neste kryss er det ingen skilt, og fra høyre kommer en bil.", "Vike for bilen fra høyre"),
        ("vikeplikt", "Fra venstre kommer en syklist på vegen du skal ut på.", "Vike for syklisten"),
        ("vikeplikt", "Vegen du skal ut på er helt fri.", "Kjøre videre uten å stanse"),
        ("stopp", "Vegen du skal ut på er helt fri.", "Stanse ved stopplinjen og så kjøre videre"),
        ("stopp", "Fra høyre kommer en bil på den kryssende vegen.", "Stanse ved stopplinjen og vike"),
        ("kryss", "Det er ingen andre skilt. Fra høyre kommer en moped.", "Vike for mopeden fra høyre"),
        ("kryss", "Det er ingen andre skilt. Fra venstre kommer en varebil.", "Kjøre videre forsiktig, fordi varebilen fra venstre skal vike for deg")]


def priority(R, lv):
    k, sit, a = R.choice(PRIO)
    w = pick3(R, [x[2] for x in PRIO] + ["Bruke lydhornet og kjøre", "Alltid vente til krysset er helt tomt i begge retninger"], a)
    return item(S.one(k) + "Du kommer fram til et kryss og har passert dette skiltet. %s Hva gjør du?" % sit, a, w,
                "Ved %s gjelder: %s. %s" % (Q.nm(k), S.SIGNS[k]["meaning"], a + "."))


# ================================================================ trafikklys, politiet og oppmerking
L_QA = [
    ("Hva betyr rødt og gult lys samtidig?", "At det snart blir grønt; du skal gjøre deg klar, men vente til det blir grønt",
     ["At du får kjøre med en gang", "At lyset er i ustand", "At du skal stå selv når det blir grønt"],
     "I Norge viser lyset rødt og gult samtidig rett før det blir grønt. Du får ikke kjøre før det er grønt."),
    ("Hva betyr gult lys?", "At du skal stanse, hvis du ikke kan stanse trygt",
     ["At du skal gi gass for å rekke over", "At du får kjøre hvis vegen er fri", "At lyset snart blir grønt"],
     "Gult lys betyr stopp, med mindre du er så nær at du ikke kan stanse trygt."),
    ("Hva betyr blinkende gult lys?", "At du skal være forsiktig; skiltene og vikepliktsreglene gjelder",
     ["At du alltid har forkjørsrett", "At du må stanse", "At lyset straks blir grønt"],
     "Ved blinkende gult lys gjelder skiltene og de vanlige vikepliktsreglene. Kjør forsiktig."),
    ("Du svinger til høyre på grønt lys. En syklist kjører rett fram til høyre for deg. Hva gjør du?", "Viker for syklisten",
     ["Kjører først fordi du har grønt", "Bruker lydhornet", "Svinger raskt foran syklisten"],
     "Når du svinger, skal du vike for syklister og gående som krysser vegen du svinger inn på."),
    ("En politibetjent står i et kryss og strekker en arm rett opp. Hva betyr det?", "Stopp for all trafikk som nærmer seg",
     ["Kjør hvis vegen er fri", "Sving til høyre", "Øk farten"],
     "En arm strakt rett opp betyr stopp for alle som nærmer seg krysset."),
    ("Hva gjelder først: politiets tegn eller trafikklyset?", "Politiets tegn",
     ["Trafikklyset", "Skiltene", "Høyreregelen"],
     "Rekkefølgen er: politiets tegn, trafikklys, skilt og til sist trafikkreglene."),
    ("Hva er en sperrelinje?", "En heltrukken gul linje som du ikke får krysse eller kjøre på",
     ["En stiplet linje som du får krysse", "En linje ved en parkeringsplass", "En linje som bare gjelder lastebiler"],
     "En sperrelinje er heltrukken. Du får ikke krysse den eller kjøre på den."),
    ("Hva betyr en varsellinje?", "At du skal være ekstra forsiktig hvis du krysser den, fordi sikten eller trafikken gjør det farlig",
     ["At du aldri får krysse den", "At det kommer en jernbane", "At du kjører på forkjørsvei"],
     "En varsellinje har lange streker og korte mellomrom. Du får krysse den, men det krever ekstra forsiktighet."),
    ("Hva betyr en rad med hvite trekanter på tvers av kjørefeltet?", "En vikelinje: du har vikeplikt",
     ["Et fartshump", "Du har forkjørsrett", "En planovergang"],
     "Vikelinjen med trekanter viser hvor du skal stanse hvis du må vike."),
    ("Hva viser en heltrukken hvit linje på tvers av kjørefeltet ved et stoppskilt?", "Hvor du skal stanse",
     ["At du får kjøre hvis vegen er fri", "At du bare skal blinke", "At den bare gjelder om natta"],
     "Stopplinjen viser hvor du skal stanse ved stopplikt eller rødt lys."),
    ("Hva betyr et rødt kryss over kjørefeltet ditt i en tunnel?", "Kjørefeltet er stengt, og du skal skifte felt",
     ["Du får kjøre fortere", "Det er parkering forbudt", "Tunnelen slutter"],
     "Et rødt kryss over kjørefeltet betyr at feltet er stengt lenger fram. Skift felt i god tid og på en trygg måte."),
    ("Hvilken farge har midtlinjen på norske veger med trafikk i begge retninger?", "Gul",
     ["Hvit", "Blå", "Oransje"],
     "I Norge er linjer som skiller trafikk i motsatt retning gule. Hvite linjer skiller felt med samme kjøreretning og markerer kanten."),
]
L_TF = [
    "etter rødt lys viser lyset [rødt og gult samtidig|gult|blinkende gult|grønt og gult]",
    "rødt og gult samtidig betyr at du skal [vente til det blir grønt|kjøre med en gang|stå selv ved grønt|rygge]",
    "ved gult lys skal du stanse [hvis det kan skje trygt|alltid midt i krysset|aldri|bare om natta]",
    "ved blinkende gult lys gjelder [skiltene og vikepliktsreglene|alltid stopplikt|alltid forkjørsrett for deg|bare høyreregelen for syklister]",
    "politiets tegn gjelder foran [trafikklys og skilt|ingenting|bare skilt|bare høyreregelen]",
    "en arm strakt rett opp hos politiet betyr [stopp|kjør|sving til høyre|øk farten]",
    "en sperrelinje får du [ikke krysse|krysse hvis det er trygt|krysse om natta|krysse med tilhenger]",
    "en varsellinje har [lange streker og korte mellomrom|korte streker og lange mellomrom|ingen mellomrom|bare prikker]",
    "en rad med hvite trekanter på tvers av kjørefeltet er en [vikelinje|stopplinje|sperrelinje|kantlinje]",
    "linjer som skiller trafikk i motsatt retning er i Norge [gule|hvite|blå|grønne]",
    "et rødt kryss over kjørefeltet betyr at feltet er [stengt|åpent|for busser|for motorsykler]",
    ("når to linjer ligger ved siden av hverandre, gjelder linjen på din side", "når to linjer ligger ved siden av hverandre, gjelder alltid den stiplede"),
    ("en vikelinje viser hvor du skal stanse hvis du må vike", "en vikelinje betyr at du alltid skal stanse"),
]
POLICE = [("strekker en arm rett opp", "Stanse", "En arm strakt rett opp betyr stopp for all trafikk som nærmer seg."),
          ("holder en arm rett ut til siden og har ansiktet mot deg", "Stanse", "Trafikk forfra og bakfra skal stanse når politiet holder armen ut til siden."),
          ("holder en arm rett ut til siden og har siden mot deg", "Kjøre hvis vegen er fri", "Trafikk fra siden får kjøre."),
          ("svinger en lykt opp og ned foran bilen", "Stanse", "Et lys som svinges opp og ned betyr stopp."),
          ("viser et stoppskilt med hånden", "Stanse", "En politibetjent eller vegarbeider med stoppskilt skal du alltid følge.")]


def police(R, lv):
    pose, a, why = R.choice(POLICE)
    lamp = R.choice(["", " Trafikklyset viser grønt.", " Trafikklyset viser rødt.", " Ved vegen din står et stoppskilt.", " Du kjører på forkjørsvei."])
    w = pick3(R, ["Stanse", "Kjøre hvis vegen er fri", "Følge trafikklyset", "Bare svinge til høyre", "Bruke lydhornet og kjøre"], a)
    return item("I et kryss dirigerer en politibetjent trafikken. Politiet %s.%s Hva gjør du?" % (pose, lamp), a, w,
                "Politiets tegn gjelder foran trafikklys og skilt. %s" % why)


def yellow_scene(R, lv):
    v = R.choice([30, 40, 50, 60, 70])
    d = R.choice([5, 10, 15, 20, 30, 40, 50, 60, 70])
    react, brake = stop_dist(v)
    stop = react + brake
    if abs(d - stop) < 4:
        return None
    can = d > stop
    a = "Stanse, fordi det går an å stanse trygt" if can else "Kjøre videre, fordi jeg ikke kan stanse trygt"
    w = ["Stanse, fordi det går an å stanse trygt", "Kjøre videre, fordi jeg ikke kan stanse trygt", "Gi kraftig gass for å rekke over", "Stanse midt i krysset"]
    w = [x for x in w if x != a]
    return item("Du kjører i %d km/t. Lyset skifter til gult når du er %d meter fra stopplinjen. Stopplengden din er omtrent %d meter. Hva gjør du?"
                % (v, d, round(stop)), a, w,
                ("Stopplengden din (%d m) er kortere enn avstanden til linjen (%d m). Kan du stanse trygt, skal du stanse på gult." if can else
                 "Stopplengden din (%d m) er lengre enn avstanden til linjen (%d m). Du kan ikke stanse trygt, så du kjører forsiktig videre.") % (round(stop), d))


FLASH = [("«vikeplikt»", "høyre", "Vike for bilen"), ("«vikeplikt»", "venstre", "Vike for bilen"),
         ("«forkjørsvei»", "høyre", "Kjøre videre forsiktig, fordi bilen har vikeplikt"),
         ("«stopp»", "venstre", "Stanse helt og vike for bilen"),
         ("inget skilt", "høyre", "Vike for bilen, fordi høyreregelen gjelder"),
         ("inget skilt", "venstre", "Kjøre videre forsiktig, fordi bilen fra venstre skal vike")]


def yellow_flash(R, lv):
    sg, side, a = R.choice(FLASH)
    w = pick3(R, [x[2] for x in FLASH] + ["Vente til lyset blir grønt"], a)
    txt = "Det står ikke noe skilt ved vegen din" if sg == "inget skilt" else "Ved vegen din står skiltet %s" % sg
    return item(S.light_svg([None, "flash", None]) + "Lyset blinker gult. %s. Fra %s kommer en bil. Hva gjør du?" % (txt, side), a, w,
                "Ved blinkende gult lys avgjør skiltene hvem som har forkjørsrett. Er det ikke noe skilt, gjelder høyreregelen.")


TEETH = [("På vegen du skal ut på, kommer en syklist fra venstre.", "Vike for syklisten"),
         ("På vegen du skal ut på, nærmer en bil seg fra høyre.", "Vike for bilen"),
         ("Vegen du skal ut på, er helt fri.", "Kjøre videre uten å stanse, fordi du bare trenger å stanse når det er nødvendig"),
         ("På vegen du skal ut på, nærmer en moped seg fra høyre.", "Vike for mopeden"),
         ("På vegen du skal ut på, kommer en buss fra venstre.", "Vike for bussen")]


def teeth(R, lv):
    sit, a = R.choice(TEETH)
    w = pick3(R, [x[1] for x in TEETH] + ["Kjøre videre, fordi trekantene gir deg forkjørsrett", "Alltid stanse i tre sekunder"], a)
    return item(S.teeth_svg() + "Du kjører den blå bilen mot vikelinjen. %s Hva gjør du?" % sit, a, w,
                "Vikelinjen betyr vikeplikt for all trafikk på vegen du kjører ut på. Du trenger bare å stanse når det er nødvendig.")


ORDER = [("En politibetjent vinker deg fram selv om lyset viser rødt", "Kjøre, fordi politiets tegn gjelder foran lyset"),
         ("Lyset viser grønt, men ved vegen din står et vikepliktskilt", "Følge lyset, fordi trafikklys gjelder foran skilt"),
         ("Lyset blinker gult, og ved vegen din står et stoppskilt", "Stanse, fordi skiltene gjelder ved blinkende gult"),
         ("Det er verken skilt eller lys, og fra høyre kommer en bil", "Vike, fordi høyreregelen gjelder"),
         ("En vegarbeider viser deg et stoppskilt mens lyset er grønt", "Stanse, fordi tegnet fra vegarbeideren gjelder foran lyset")]


def order(R, lv):
    sit, a = R.choice(ORDER)
    w = pick3(R, [x[1] for x in ORDER] + ["Kjøre, fordi jeg kjører på den breieste vegen", "Alltid vente på politiet"], a)
    return item("%s. Hva gjør du?" % sit, a, w,
                "Rekkefølgen er: tegn fra politiet eller vegarbeidere, trafikklys, skilt og til sist trafikkreglene.")


UNITS = [
    U("fareskilt", 1, "Fareskilt: svinger, kryss, planovergang, elg og rådyr", "Fareskilt",
      "Teoriprøven klasse B: fareskilt – svinger, kryss, glatt veg, barn, elg og rådyr, vegarbeid og planoverganger. 1000 spørsmål med svar.",
      "Rød trekant: følg ekstra godt med", "Hva underskiltene sier, hva du gjør når det dukker opp vilt, og hvordan du kjører ved en planovergang.",
      "Fareskilt (100-serien), underskilt og riktig atferd ved fare",
      ["<b>Fareskilt</b> er trekanter med hvit bunn, rød kant og spissen opp. De forbyr ingenting, men krever at du er <b>ekstra oppmerksom</b>.",
       "Et <b>underskilt</b> med en avstand forteller hvor langt det er til faren. Piler på underskiltet viser hvor lang strekningen er.",
       "Ved en <b>planovergang</b> stanser du når lysene blinker eller bommene går ned. På sporene får du aldri stanse."],
      [("Du kjører i 80 km/t forbi skiltet «elg». Hvor lang er stopplengden din omtrent?",
        ["Reaksjonslengde: 80 ÷ 3,6 ≈ 22 m", "Bremselengde: (80 ÷ 10)² ÷ 2 = 32 m"], "Omtrent 54 meter")],
      ["Overse skiltet fordi du ikke ser faren ennå.", "Svinge kraftig unna et dyr i stedet for å bremse.", "Kjøre ut på en planovergang når det ikke er plass etter sporene."],
      [("Må jeg stanse ved et fareskilt?", "Nei. Et fareskilt krever ekstra oppmerksomhet og, om det trengs, lavere fart."),
       ("Hva gjør jeg etter en viltpåkjørsel?", "Slå på nødblinklyset, sett ut varseltrekanten, merk stedet om du kan og ring politiet. Påkjørsel av elg, hjort og rådyr skal meldes til politiet.")],
      dict(qa=A_QA, tf=A_TF, topic="fareskilt"),
      [(14, ctx(Q.meaning(A_), GEN)), (10, ctx(Q.action(A_), GEN)), (8, ctx(Q.name(A_), GEN)), (12, Q.pick(A_, ALL)), (8, Q.odd_kind(A_, ALL)),
       (6, Q.pair(A_)), (8, ctx(hazard, WX)), (12, ctx(a_dist, GEN)), (10, ctx(moose, WX)), (12, ctx(rail, GEN))]),
    U("forbudsskilt-og-pabudsskilt", 2, "Forbuds- og påbudsskilt: parkering, forbikjøring og rundkjøring", "Forbuds- og påbudsskilt",
      "Teoriprøven klasse B: forbuds- og påbudsskilt – fartsgrense, innkjøring forbudt, parkering forbudt og stans forbudt, forbikjøring forbudt og rundkjøring. 1000 spørsmål.",
      "Rød kant forbyr, blått rundt skilt påbyr", "Stanse eller parkere, hvem du får kjøre forbi ved forbikjøringsforbud, blinking i rundkjøring og for høy fart.",
      "Forbudsskilt (300-serien) og påbudsskilt (400-serien), stans og parkering og fartsoverskridelser",
      ["<b>Runde skilt med hvit bunn og rød kant</b> forbyr noe, <b>runde blå skilt</b> påbyr noe.",
       "Å <b>stanse</b> er å stå stille kort for å slippe av eller på passasjerer eller laste. Å <b>parkere</b> er å forlate bilen lenger. Ved parkering forbudt får du stanse, ved stans forbudt ikke.",
       "I en <b>rundkjøring</b> blinker du til høyre før du kjører ut. Med vikeplikt ved innkjøringen har trafikken i rundkjøringen forkjørsrett."],
      [("Du kjører i 58 km/t der grensen er 40 km/t. Hvor lang er stopplengden?", ["58 ÷ 3,6 ≈ 16 m", "(58 ÷ 10)² ÷ 2 ≈ 17 m"], "Omtrent 33 meter, mot omtrent 19 meter i 40 km/t")],
      ["Stanse for å slippe av noen der det er stans forbudt.", "Tro at du ikke får kjøre forbi en syklist ved forbikjøringsforbud.",
       "Blinke til venstre når du kjører inn i en rundkjøring."],
      [("Hvem har forkjørsrett i en rundkjøring?", "Nesten alltid trafikken i rundkjøringen, fordi det er vikeplikt ved innkjøringene. Uten vikeplikt gjelder høyreregelen."),
       ("Hvor lenge gjelder et fartsgrenseskilt?", "Til et nytt fartsgrenseskilt kommer eller grensen opphører.")],
      dict(qa=C_QA, tf=C_TF, topic="forbuds- og påbudsskilt"),
      [(12, ctx(Q.meaning(C_ + D_), GEN)), (10, ctx(Q.action(C_ + D_), GEN)), (6, Q.name(C_ + D_)), (10, Q.pick(C_ + D_, ALL)), (5, Q.odd_kind(C_ + D_, ALL)),
       (5, Q.pair(C_ + D_)), (4, Q.group_of(ALL)), (4, Q.shape), (20, ctx(speed_scene, GEN)), (12, ctx(halt_scene, GEN)), (10, ctx(roundabout, GEN)),
       (10, ctx(overtake, GEN))]),
    U("vikeplikt-forkjorsvei-og-opplysningsskilt", 3, "Vikeplikt, stopp, forkjørsvei, gatetun, motorvei og fartsgrenser", "Vikeplikt og fartsgrenser",
      "Teoriprøven klasse B: vikeplikt og stopplikt, forkjørsvei, gatetun, motortrafikkvei, motorvei og de generelle fartsgrensene. 1000 spørsmål med svar.",
      "Gul rombe gir forkjørsrett, 50 og 80 km/t", "Vikepliktskilt i kryss, de generelle fartsgrensene, gatetun og hvilke kjøretøy som får kjøre på motorvei.",
      "Vikepliktskilt (200-serien), opplysningsskilt (500-serien) og fartsgrenser",
      ["Det <b>gule rombeformede skiltet</b> er forkjørsvei. Ved <b>vikeplikt</b> lar du andre kjøre først, ved <b>stoppskilt</b> stanser du alltid.",
       "I <b>tettbygd strøk</b> gjelder 50 km/t, utenfor 80 km/t hvis ikke skilt viser noe annet. Høyeste grense er 110 km/t på enkelte <b>motorveier</b>.",
       "I et <b>gatetun</b> kjører du i gangfart og parkerer bare på merkede plasser. Den som kjører ut, har vikeplikt."],
      [("Du kjører på en landeveg utenfor tettbygd strøk. Du har ikke sett noe fartsgrenseskilt. Hvilken fart gjelder?", ["Utenfor tettbygd strøk er den generelle grensen 80 km/t"], "80 km/t")],
      ["Tro at den generelle grensen utenfor tettbygd strøk er 70 eller 90 km/t.", "Kjøre fortere enn gangfart i et gatetun.",
       "Ikke stanse helt ved stoppskilt fordi vegen ser fri ut."],
      [("Gjelder 50 km/t i tettbygd strøk også om natta?", "Ja, hvis ikke skilt viser noe annet."),
       ("Får jeg kjøre moped på motorveien?", "Nei. På motorvei får bare kjøretøy som kan og får kjøre minst 40 km/t, kjøre.")],
      dict(qa=B_QA, tf=B_TF, topic="vikeplikt og fartsgrenser"),
      [(10, ctx(Q.meaning(B_ + E_), GEN)), (8, ctx(Q.action(B_ + E_), GEN)), (6, Q.name(B_ + E_)), (10, Q.pick(B_ + E_, ALL)), (5, Q.odd_kind(B_ + E_, ALL)),
       (5, Q.pair(B_ + E_)), (5, Q.shape), (14, ctx(zone_speed, GEN)), (10, ctx(area_speed, GEN)), (14, ctx(motorway_rules, GEN)), (18, ctx(priority, GEN))]),
    U("trafikklys-politi-og-oppmerking", 4, "Trafikklys, politiets tegn og oppmerking", "Lys og linjer",
      "Teoriprøven klasse B: rekkefølgen i trafikklyset, rødt og gult samtidig, blinkende gult, politiets tegn, vikelinje, sperrelinje, varsellinje og rødt kryss. 1000 spørsmål.",
      "Rødt og gult: snart grønt, men vent", "Gult og blinkende gult lys, politiets tegn, rekkefølgen mellom reglene, vikelinjen og sperrelinjen.",
      "Trafikklys, tegn fra politiet, vegoppmerking og kjørefeltsignaler",
      ["Lyset går fra <b>grønt til gult til rødt</b>, så <b>rødt og gult</b> og til sist grønt. På gult stanser du hvis det kan skje trygt.",
       "<b>Rekkefølgen</b>: politiets tegn, trafikklys, skilt og til sist trafikkreglene.",
       "Midtlinjer er <b>gule</b>. En <b>sperrelinje</b> får du ikke krysse. En <b>vikelinje</b> betyr vikeplikt. Et <b>rødt kryss</b> stenger feltet."],
      [("Lyset viser grønt, men politiet strekker en arm rett opp. Hva gjør du?", ["Politiets tegn gjelder foran lyset", "En arm rett opp betyr stopp"], "Stanser")],
      ["Kjøre allerede på rødt og gult lys.", "Gi gass på gult selv om du kan stanse trygt.", "Krysse en sperrelinje for å kjøre forbi."],
      [("Får jeg kjøre på gult?", "Bare hvis du ikke kan stanse trygt foran stopplinjen."),
       ("Hva gjelder først: politiet eller trafikklyset?", "Politiets tegn gjelder foran trafikklys og skilt.")],
      dict(qa=L_QA, tf=L_TF, topic="lys og linjer", w_roman=3, w_count=2),
      [(10, ctx(Q.line_name, GEN)), (12, ctx(yellow_flash, GEN)), (12, ctx(Q.lights, GEN)), (6, ctx(Q.sequence, GEN)), (14, ctx(Q.centre, GEN)),
       (16, ctx(police, GEN)), (14, ctx(yellow_scene, GEN)), (10, ctx(teeth, GEN)), (10, ctx(order, GEN))]),
]
