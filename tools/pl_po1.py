# -*- coding: utf-8 -*-
"""Język polski, klasy 1–3（edukacja polonistyczna）。UNITS(grade) → [I(...)]"""
from pl_pol import I, S5
import pl_pol_gen as G
from pl_sci import it

W1 = ["kot", "dom", "las", "mama", "tata", "lalka", "rower", "zebra", "babcia", "jabłko", "ryba", "ogród", "auto", "góra", "igła",
      "żaba", "łódka", "nos", "wilk", "chleb", "pies", "osa", "ul", "ekran", "foka", "sowa", "tort", "koza", "dynia", "hamak", "wiatr", "ciasto"]
SYL = ["kot", "dom", "ser", "las", "mama", "lody", "rower", "zebra", "lalka", "góra", "ryba", "sowa", "kino", "pomidor", "samolot", "telefon",
       "kolorowy", "biedronka", "parasol", "krokodyl", "motyl", "ul", "nos", "jabłko", "banan", "ogórek", "dzwonek", "tramwaj", "hipopotam", "lokomotywa",
       "pies", "nie", "kwiat", "siano", "ziemniak", "dzieci", "kaczka", "wiewiórka", "pociąg", "szkoła"]
SPLIT = [("mama", "ma-ma"), ("lody", "lo-dy"), ("rower", "ro-wer"), ("zebra", "ze-bra"), ("lalka", "lal-ka"), ("góra", "gó-ra"), ("ryba", "ry-ba"),
         ("sowa", "so-wa"), ("kino", "ki-no"), ("pomidor", "po-mi-dor"), ("samolot", "sa-mo-lot"), ("telefon", "te-le-fon"), ("banan", "ba-nan"),
         ("ogórek", "o-gó-rek"), ("parasol", "pa-ra-sol"), ("motyle", "mo-ty-le"), ("kolano", "ko-la-no"), ("koza", "ko-za"), ("woda", "wo-da"),
         ("buty", "bu-ty"), ("domek", "do-mek"), ("kotek", "ko-tek"), ("baba", "ba-ba"), ("tata", "ta-ta"), ("lato", "la-to"), ("zima", "zi-ma")]
NAMES = ["Ala", "Ola", "Tomek", "Kasia", "Bartek", "Zosia", "Janek", "Maja", "Kraków", "Gdańsk", "Warszawa", "Wisła", "Polska", "Burek", "Mruczek", "Poznań",
         "Ewa", "Adam", "Lena", "Kuba", "Hania", "Antek", "Wrocław", "Łódź", "Lublin", "Odra", "Tatry", "Bałtyk", "Azor", "Filemon", "Niemcy", "Szczecin"]
COMMON = ["kot", "dom", "las", "rzeka", "piłka", "ławka", "szkoła", "pies", "miasto", "drzewo", "kwiat", "okno", "stół", "książka", "lampa", "chmura", "ptak", "rower"]


def cap_pick(R):
    a = R.choice(NAMES)
    ws = R.sample(COMMON, 3)
    from ela_common import item_cs
    return item_cs("Który wyraz zawsze piszemy wielką literą?", a.lower(), ws, "„%s” to nazwa własna (imię lub nazwa miejsca), więc piszemy: %s." % (a, a))


CAP = [("Ala ma kota.", ["ala ma kota.", "Ala ma Kota."], "Zdanie i imię zaczynamy wielką literą."),
       ("Tomek jedzie do Krakowa.", ["tomek jedzie do Krakowa.", "Tomek jedzie do krakowa."], "Imię i nazwę miasta piszemy wielką literą."),
       ("Mój pies ma na imię Burek.", ["mój pies ma na imię Burek.", "Mój pies ma na imię burek."], "Imię zwierzęcia piszemy wielką literą."),
       ("Kasia mieszka w Gdańsku.", ["Kasia mieszka w gdańsku.", "kasia mieszka w Gdańsku."], "Imię i nazwę miasta piszemy wielką literą."),
       ("Rzeka Wisła płynie przez Warszawę.", ["Rzeka wisła płynie przez Warszawę.", "Rzeka Wisła płynie przez warszawę."], "Nazwy rzek i miast piszemy wielką literą."),
       ("Dziś jest ładna pogoda.", ["dziś jest ładna pogoda.", "Dziś Jest ładna pogoda."], "Zdanie zaczynamy wielką literą."),
       ("Zosia i Janek grają w piłkę.", ["Zosia i janek grają w piłkę.", "zosia i Janek grają w piłkę."], "Imiona piszemy wielką literą."),
       ("Mieszkam w Polsce.", ["Mieszkam w polsce.", "mieszkam w Polsce."], "Nazwę państwa piszemy wielką literą."),
       ("Kot Mruczek śpi na kanapie.", ["Kot mruczek śpi na kanapie.", "kot Mruczek śpi na kanapie."], "Imię kota i początek zdania piszemy wielką literą."),
       ("Maja lubi czytać książki.", ["maja lubi czytać książki.", "Maja lubi Czytać książki."], "Zdanie i imię zaczynamy wielką literą."),
       ("Bartek był w Poznaniu.", ["Bartek był w poznaniu.", "bartek był w Poznaniu."], "Imię i nazwę miasta piszemy wielką literą."),
       ("Mama piecze ciasto.", ["mama piecze ciasto.", "Mama piecze Ciasto."], "Zdanie zaczynamy wielką literą, a zwykłe wyrazy – małą."),
       ("Ola ma psa Azora.", ["Ola ma psa azora.", "ola ma psa Azora."], "Imiona ludzi i zwierząt piszemy wielką literą."),
       ("W ogrodzie rosną róże.", ["w ogrodzie rosną róże.", "W ogrodzie rosną Róże."], "Zdanie zaczynamy wielką literą.")]

END = [("Ala ma kota", "."), ("Czy lubisz lody", "?"), ("Uwaga, pies", "!"), ("Kot śpi na kanapie", "."), ("Gdzie jest moja piłka", "?"),
       ("Jak pięknie świeci słońce", "!"), ("Tata czyta gazetę", "."), ("Kiedy przyjdzie babcia", "?"), ("Hura, wygraliśmy", "!"),
       ("Jutro jedziemy nad morze", "."), ("Co jesz na śniadanie", "?"), ("Ratunku", "!"), ("Mama piecze ciasto", "."), ("Ile masz lat", "?"),
       ("Ojej, jak zimno", "!"), ("Zosia rysuje kota", "."), ("Dlaczego pada deszcz", "?"), ("Brawo, świetnie ci poszło", "!"),
       ("W lesie rosną grzyby", "."), ("Czy pójdziesz ze mną do parku", "?"), ("Uważaj, ślisko", "!"), ("Pies szczeka na listonosza", "."),
       ("Kto zjadł moje jabłko", "?"), ("Ale wielki tort", "!"), ("Bartek gra w piłkę", "."), ("Czy to twój rower", "?"), ("Stój", "!"),
       ("Na drzewie siedzi ptak", "."), ("Gdzie mieszkasz", "?"), ("Jak tu wesoło", "!")]
WHY = {".": "To zdanie coś opowiada, więc na końcu stawiamy kropkę.", "?": "To jest pytanie, więc na końcu stawiamy znak zapytania.",
       "!": "To zdanie wyraża silne uczucie, okrzyk albo rozkaz, więc stawiamy wykrzyknik."}


def end_mark(R, rows=END):
    s, a = R.choice(rows)
    return it("Jaki znak postawisz na końcu zdania?<br>%s…" % s, a, [x for x in [".", "?", "!", ","] if x != a], WHY[a])


ANT_ADJ = [("duży", "mały"), ("wysoki", "niski"), ("szybki", "wolny"), ("ciepły", "zimny"), ("jasny", "ciemny"), ("wesoły", "smutny"),
           ("długi", "krótki"), ("gruby", "cienki"), ("ciężki", "lekki"), ("mokry", "suchy"), ("stary", "młody"), ("czysty", "brudny"),
           ("głośny", "cichy"), ("pełny", "pusty"), ("szeroki", "wąski"), ("twardy", "miękki"), ("słodki", "gorzki"), ("dobry", "zły")]
ANT_VERB = [("otwierać", "zamykać"), ("wchodzić", "wychodzić"), ("dawać", "brać"), ("śmiać się", "płakać"), ("kupować", "sprzedawać"),
            ("zaczynać", "kończyć"), ("pamiętać", "zapominać"), ("wstawać", "kłaść się"), ("zapalać", "gasić"), ("wygrywać", "przegrywać"),
            ("pytać", "odpowiadać"), ("pchać", "ciągnąć"), ("rzucać", "łapać"), ("zbudować", "zburzyć")]
ANT_OTHER = [("dzień", "noc"), ("lato", "zima"), ("góra", "dół"), ("początek", "koniec"), ("przyjaciel", "wróg"), ("rano", "wieczorem"),
             ("dużo", "mało"), ("blisko", "daleko"), ("wysoko", "nisko"), ("szybko", "wolno"), ("tu", "tam"), ("zawsze", "nigdy"),
             ("przód", "tył"), ("prawda", "kłamstwo"), ("radość", "smutek"), ("ciepło", "zimno")]

DIM_ZW = [("kot", "kotek"), ("pies", "piesek"), ("koń", "konik"), ("ptak", "ptaszek"), ("ryba", "rybka"), ("żaba", "żabka"), ("mysz", "myszka"),
          ("kaczka", "kaczuszka"), ("koza", "kózka"), ("krowa", "krówka"), ("wiewiórka", "wiewióreczka"), ("zając", "zajączek"), ("lis", "lisek"),
          ("miś", "misiaczek"), ("słoń", "słonik")]
DIM_RZ = [("dom", "domek"), ("stół", "stolik"), ("książka", "książeczka"), ("kwiat", "kwiatek"), ("drzewo", "drzewko"), ("but", "bucik"),
          ("łyżka", "łyżeczka"), ("okno", "okienko"), ("ręka", "rączka"), ("noga", "nóżka"), ("nos", "nosek"), ("głowa", "główka"),
          ("serce", "serduszko"), ("las", "lasek"), ("sukienka", "sukieneczka"), ("kubek", "kubeczek")]
DIM_OS = [("mama", "mamusia"), ("tata", "tatuś"), ("babcia", "babunia"), ("dziadek", "dziadziuś"), ("siostra", "siostrzyczka"),
          ("brat", "braciszek"), ("córka", "córeczka"), ("syn", "synek"), ("chłopiec", "chłopczyk"), ("dziewczynka", "dziewczyneczka"),
          ("Ola", "Oleńka"), ("Kasia", "Kasieńka"), ("Janek", "Jaś"), ("Zosia", "Zosieńka")]

POS = {"nazwy osób, zwierząt i rzeczy (rzeczowniki)": ["mama", "kot", "stół", "rower", "babcia", "szkoła", "piłka", "pies", "lekarz", "kwiat", "auto", "chleb", "dziecko", "okno", "nauczyciel"],
       "nazwy czynności (czasowniki)": ["biega", "czyta", "śpiewa", "pisze", "skacze", "je", "rysuje", "pływa", "śpi", "gotuje", "płacze", "maluje", "liczy", "tańczy"],
       "nazwy cech (przymiotniki)": ["wesoły", "duży", "zielony", "szybki", "miły", "słodki", "wysoki", "puszysty", "kolorowy", "zimny", "mądry", "smutny", "nowy", "ciepły"]}
POS_S = ["[Mama|rz] [czyta|cz] [ciekawą|pr] książkę.", "[Mały|pr] [kotek|rz] [śpi|cz] na kanapie.", "[Tata|rz] [gotuje|cz] [pyszną|pr] zupę.",
         "[Wesoły|pr] [pies|rz] [biega|cz] po trawie.", "[Zosia|rz] [maluje|cz] [kolorowy|pr] obrazek.", "[Szybki|pr] [pociąg|rz] [jedzie|cz] do miasta.",
         "[Babcia|rz] [piecze|cz] [słodkie|pr] ciasto.", "[Zielona|pr] [żaba|rz] [skacze|cz] do stawu.", "[Bartek|rz] [pisze|cz] [długi|pr] list.",
         "[Mądra|pr] [sowa|rz] [patrzy|cz] na las.", "[Ola|rz] [śpiewa|cz] [wesołą|pr] piosenkę.", "[Duży|pr] [słoń|rz] [pije|cz] wodę.",
         "[Janek|rz] [buduje|cz] [wysoki|pr] zamek.", "[Puszysty|pr] [miś|rz] [leży|cz] na łóżku.", "[Nauczycielka|rz] [czyta|cz] [śmieszną|pr] bajkę.",
         "[Czerwony|pr] [balon|rz] [leci|cz] do nieba.", "[Kasia|rz] [je|cz] [soczyste|pr] jabłko.", "[Mały|pr] [ptaszek|rz] [śpiewa|cz] na gałęzi."]
POS_ASK = {"rz": "nazwę osoby, zwierzęcia lub rzeczy (rzeczownik)", "cz": "nazwę czynności (czasownik)", "pr": "nazwę cechy (przymiotnik)"}
POS_LAB = {"rz": "rzeczownik", "cz": "czasownik", "pr": "przymiotnik"}

PL_ZW = [("kot", "koty"), ("pies", "psy"), ("koń", "konie"), ("krowa", "krowy"), ("ptak", "ptaki"), ("ryba", "ryby"), ("żaba", "żaby"),
         ("mysz", "myszy"), ("lis", "lisy"), ("słoń", "słonie"), ("zając", "zające"), ("kura", "kury"), ("osa", "osy"), ("motyl", "motyle")]
PL_RZ = [("dom", "domy"), ("stół", "stoły"), ("książka", "książki"), ("okno", "okna"), ("drzewo", "drzewa"), ("krzesło", "krzesła"),
         ("piłka", "piłki"), ("kwiat", "kwiaty"), ("but", "buty"), ("rower", "rowery"), ("jabłko", "jabłka"), ("lampa", "lampy"),
         ("łóżko", "łóżka"), ("miasto", "miasta"), ("klucz", "klucze")]
PL_OS = [("człowiek", "ludzie"), ("dziecko", "dzieci"), ("oko", "oczy"), ("ucho", "uszy"), ("ręka", "ręce"), ("brat", "bracia"),
         ("chłopiec", "chłopcy"), ("lekarz", "lekarze"), ("pani", "panie"), ("pan", "panowie"), ("przyjaciel", "przyjaciele"),
         ("siostra", "siostry"), ("córka", "córki"), ("nauczyciel", "nauczyciele")]

SYN1 = [("duży", "wielki"), ("mały", "malutki"), ("ładny", "piękny"), ("szybki", "prędki"), ("wesoły", "radosny"), ("smutny", "przygnębiony"),
        ("mądry", "inteligentny"), ("silny", "mocny"), ("odważny", "dzielny"), ("miły", "uprzejmy"), ("zmęczony", "znużony"),
        ("głodny", "wygłodniały"), ("dziwny", "niezwykły"), ("cichy", "bezgłośny")]
SYN2 = [("mówić", "powiedzieć"), ("biec", "pędzić"), ("patrzeć", "spoglądać"), ("jeść", "spożywać"), ("krzyczeć", "wrzeszczeć"),
        ("płakać", "szlochać"), ("myśleć", "rozmyślać"), ("pomagać", "wspierać"), ("iść", "maszerować"), ("spać", "drzemać"),
        ("budować", "konstruować"), ("dostać", "otrzymać"), ("zacząć", "rozpocząć")]
SYN3 = [("auto", "samochód"), ("przyjaciel", "kolega"), ("dom", "mieszkanie"), ("dziecko", "maluch"), ("lekarz", "doktor"),
        ("buzia", "twarz"), ("droga", "ścieżka"), ("strach", "lęk"), ("radość", "szczęście"), ("prezent", "upominek"),
        ("deszcz", "ulewa"), ("rozmowa", "pogawędka")]

O_U = [("st_ł", "ó", ["u", "o", "e"], "bo stoły"), ("r_g", "ó", ["u", "o", "a"], "bo rogi"), ("w_z", "ó", ["u", "o", "e"], "bo wozy"),
       ("n_żka", "ó", ["u", "o", "a"], "bo noga"), ("kr_wka", "ó", ["u", "o", "a"], "bo krowa"), ("g_ra", "ó", ["u", "o", "e"], "to trzeba zapamiętać"),
       ("dw_r", "ó", ["u", "o", "a"], "bo dwory"), ("l_d", "ó", ["u", "o", "e"], "bo lody"), ("s_l", "ó", ["u", "o", "a"], "bo solić"),
       ("m_j", "ó", ["u", "o", "e"], "bo moja"), ("tw_j", "ó", ["u", "o", "e"], "bo twoja"), ("k_łko", "ó", ["u", "o", "a"], "bo koło"),
       ("kr_l", "ó", ["u", "o", "e"], "to trzeba zapamiętać"), ("pr_g", "ó", ["u", "o", "a"], "bo progi"), ("m_wić", "ó", ["u", "o", "e"], "bo mowa"),
       ("pi_ro", "ó", ["u", "o", "e"], "bo pierze"), ("mal_je", "u", ["ó", "o", "e"], "bo zakończenie -uje piszemy przez u"),
       ("rys_nek", "u", ["ó", "o", "e"], "bo zakończenie -unek piszemy przez u"), ("kwiat_szek", "u", ["ó", "o", "e"], "bo zakończenie -uszek piszemy przez u"),
       ("tat_ś", "u", ["ó", "o", "e"], "bo zakończenie -uś piszemy przez u"), ("_l", "u", ["ó", "o", "e"], "bo na początku wyrazu piszemy u"),
       ("_cho", "u", ["ó", "o", "e"], "bo na początku wyrazu piszemy u"), ("pacz_szka", "u", ["ó", "o", "e"], "bo zakończenie -uszka piszemy przez u"),
       ("bud_je", "u", ["ó", "o", "e"], "bo zakończenie -uje piszemy przez u"), ("_czeń", "u", ["ó", "o", "e"], "bo na początku wyrazu piszemy u")]
O_PROOF = [("stół", "stoły"), ("róg", "rogi"), ("wóz", "wozy"), ("nóżka", "noga"), ("krówka", "krowa"), ("lód", "lody"), ("sól", "solić"),
           ("mój", "moja"), ("twój", "twoja"), ("kółko", "koło"), ("próg", "progi"), ("dwór", "dwory"), ("mówić", "mowa"), ("pióro", "pierze"), ("wieżówka", "wieża")]
O_PROOF = O_PROOF[:-1]
O_SP = [("stół", ["stuł"], "bo stoły"), ("lód", ["lud"], "bo lody"), ("wóz", ["wuz"], "bo wozy"), ("róg", ["rug"], "bo rogi"), ("góra", ["gura"], "to trzeba zapamiętać"),
        ("król", ["krul"], "to trzeba zapamiętać"), ("maluje", ["malóje"], "bo zakończenie -uje"), ("rysunek", ["rysónek"], "bo zakończenie -unek"),
        ("kwiatuszek", ["kwiatószek"], "bo zakończenie -uszek"), ("ucho", ["ócho"], "bo na początku wyrazu u"), ("nóżka", ["nużka"], "bo noga"),
        ("krówka", ["krufka", "krufka"], "bo krowa"), ("ołówek", ["ołuwek"], "to trzeba zapamiętać"), ("ogórek", ["ogurek"], "to trzeba zapamiętać"),
        ("buduje", ["budóje"], "bo zakończenie -uje"), ("ul", ["ól"], "bo na początku wyrazu u"), ("dwór", ["dwur"], "bo dwory"), ("sól", ["sul"], "bo solić"),
        ("próg", ["pruk"], "bo progi"), ("chmura", ["chmóra"], "to trzeba zapamiętać"), ("skóra", ["skura"], "to trzeba zapamiętać"),
        ("pióro", ["piuro"], "bo pierze"), ("mówić", ["muwić"], "bo mowa"), ("wróbel", ["wrubel"], "to trzeba zapamiętać"), ("kółko", ["kułko"], "bo koło")]
O_SP = [(g, [b[0]], w) for g, b, w in O_SP]


def o_spell(R):
    """błędne formy: zamiana ó/u w wyrazie"""
    g, b, why = R.choice(O_SP)
    bad = set(b)
    sw = g.replace("ó", "u") if "ó" in g else g.replace("u", "ó")
    bad.add(sw)
    for x in ("o", "ą"):
        if "ó" in g:
            bad.add(g.replace("ó", x, 1))
        elif "u" in g:
            bad.add(g.replace("u", x, 1))
    bad = sorted(x for x in bad if x != g)
    if len(bad) < 3:
        return None
    return it("Który wyraz jest napisany poprawnie?", g, R.sample(bad, 3), "Poprawnie: %s – %s." % (g, why))


SENT_T = {"oznajmujące": ["Ala ma kota.", "Dziś pada deszcz.", "Tata naprawia rower.", "W parku rosną dęby.", "Lubię lody truskawkowe.",
                         "Pies śpi w budzie.", "Jutro jest sobota.", "Babcia mieszka na wsi.", "Zosia czyta bajkę.", "Lato jest ciepłe."],
          "pytające": ["Czy masz kota?", "Kiedy pójdziemy do kina?", "Gdzie jest mój plecak?", "Jak masz na imię?", "Co jesz na obiad?",
                       "Dlaczego niebo jest niebieskie?", "Kto zjadł ciasto?", "Ile masz lat?", "Czy lubisz pływać?", "Gdzie mieszkasz?"],
          "rozkazujące": ["Zamknij drzwi!", "Posprzątaj pokój.", "Podaj mi sól.", "Usiądź na krześle.", "Umyj ręce przed jedzeniem!",
                          "Przynieś piłkę.", "Otwórz okno.", "Nie biegaj po korytarzu!", "Zjedz zupę.", "Napisz list do babci."]}
ASK_Q = [("Ala ma kota.", "Czy Ala ma kota?"), ("Tomek lubi lody.", "Czy Tomek lubi lody?"), ("Pies śpi w budzie.", "Gdzie śpi pies?"),
         ("Mama piecze ciasto.", "Co piecze mama?"), ("Zosia ma siedem lat.", "Ile lat ma Zosia?"), ("Babcia przyjedzie jutro.", "Kiedy przyjedzie babcia?"),
         ("Kot pije mleko.", "Co pije kot?"), ("Janek mieszka w Gdańsku.", "Gdzie mieszka Janek?"), ("Tata czyta gazetę.", "Kto czyta gazetę?"),
         ("Lekcja zaczyna się o ósmej.", "O której zaczyna się lekcja?"), ("Ola płacze, bo jest smutna.", "Dlaczego Ola płacze?"),
         ("Ptaki odlatują jesienią.", "Kiedy odlatują ptaki?"), ("Bartek gra w piłkę.", "W co gra Bartek?"), ("Kasia ma czerwony rower.", "Jaki rower ma Kasia?"),
         ("Do szkoły idziemy pieszo.", "Jak idziemy do szkoły?"), ("Na stole leżą trzy jabłka.", "Ile jabłek leży na stole?"), ("Kot śpi na kanapie.", "Gdzie śpi kot?"), ("Mama kupiła chleb.", "Co kupiła mama?"),
         ("Dziadek naprawia płot.", "Kto naprawia płot?"), ("Pociąg odjeżdża o dziewiątej.", "O której odjeżdża pociąg?"), ("Zimą pada śnieg.", "Kiedy pada śnieg?"),
         ("Bartek jest zmęczony, bo długo biegał.", "Dlaczego Bartek jest zmęczony?"), ("Zosia ma niebieską sukienkę.", "Jaką sukienkę ma Zosia?"),
         ("Babcia mieszka nad jeziorem.", "Gdzie mieszka babcia?"), ("Janek ma dwie siostry.", "Ile sióstr ma Janek?"), ("Ola lubi rysować koty.", "Co lubi rysować Ola?")]


def ask_q(R):
    s, q = R.choice(ASK_Q)
    w = [x for _, x in ASK_Q if x != q]
    return it("Które pytanie pasuje do odpowiedzi: „%s”?" % s.rstrip("."), q, R.sample(w, 3), "Odpowiedź „%s” pasuje do pytania „%s”" % (s.rstrip("."), q))


def K1():
    return [
        I("J", "alfabet", "Alfabet i kolejność liter", "Alfabet",
          "Zna litery alfabetu i ich kolejność; układa wyrazy w kolejności alfabetycznej.",
          "litery alfabetu, litera przed i po, kolejność alfabetyczna",
          "Alfabet ma 32 litery: od A do Ż.", "Wyrazy w kolejności alfabetycznej układamy według pierwszej litery.",
          ["Polski alfabet ma 32 litery. Zaczyna się od A, a kończy na Ż.",
           "Po literze A jest Ą, a po literze C jest Ć. Litery z kreską lub ogonkiem stoją zaraz po swojej literze.",
           "Aby ułożyć wyrazy w kolejności alfabetycznej, patrzymy na pierwszą literę. Gdy jest taka sama, patrzymy na drugą."],
          [("Jaka litera jest po literze L?", ["Fragment alfabetu: K, L, Ł, M."], "Ł"),
           ("Który wyraz będzie pierwszy: kot, dom, las?", ["Pierwsze litery: k, d, l.", "D jest w alfabecie przed K i L."], "dom")],
          [("Po literze L jest M.", "Po literze L jest Ł."), ("Wyrazy układamy według ostatniej litery.", "Wyrazy układamy według pierwszej litery.")],
          [("Ile liter ma polski alfabet?", "Polski alfabet ma 32 litery."), ("Gdzie w alfabecie są litery z ogonkiem i kreską?", "Zaraz po swojej literze: A, Ą, C, Ć, E, Ę.")],
          lambda K: S5(K, [("Litera po literze", [(K.F(G.litera_po), 20)]),
                           ("Litera przed literą", [(K.F(G.litera_po, True), 20)]),
                           ("Kolejność alfabetyczna", [(K.F(G.abc_first, W1), 10), (K.F(G.abc_first, W1, True), 10)])],
                       ["Polski alfabet ma 32 litery.", "Alfabet zaczyna się od litery A.", "Ostatnia litera alfabetu to Ż.", "Po literze A jest litera Ą.",
                        "Litera Ł stoi po literze L.", "W kolejności alfabetycznej najpierw patrzymy na pierwszą literę."],
                       [("Alfabet kończy się na literze Z.", "Ostatnia litera to Ż."), ("Po literze C jest litera D.", "Po literze C jest Ć."),
                        ("Polski alfabet ma 26 liter.", "Ma 32 litery."), ("Litera Ó stoi na końcu alfabetu.", "Ó stoi zaraz po O."),
                        ("Wyrazy układamy według długości.", "Układamy je według liter."), ("Po literze N jest litera O.", "Po literze N jest Ń.")],
                       "alfabecie", mix=[(K.F(G.abc_order, W1), 12), (K.F(G.abc_first, W1), 8)])),
        I("J", "gloski-i-sylaby", "Głoski, samogłoski i sylaby", "Głoski i sylaby",
          "Rozróżnia samogłoski i spółgłoski; dzieli wyrazy na sylaby.",
          "samogłoski i spółgłoski, liczenie sylab, podział wyrazu na sylaby",
          "Każda sylaba ma jedną samogłoskę.", "Samogłoski: a, ą, e, ę, i, o, ó, u, y. Pozostałe litery to spółgłoski.",
          ["Samogłoski to: a, ą, e, ę, i, o, ó, u, y. Inne głoski to spółgłoski.",
           "Sylabę tworzy samogłoska z sąsiednimi spółgłoskami. Ile samogłosek, tyle sylab: ma-ma, ro-wer.",
           "Uwaga: w wyrazach takich jak nie, siano litera i tylko zmiękcza głoskę, więc nie tworzy osobnej sylaby."],
          [("Ile sylab ma wyraz pomidor?", ["Samogłoski: o, i, o.", "Dzielimy: po-mi-dor."], "3"),
           ("Jak podzielić wyraz rower?", ["Samogłoski: o, e.", "Dzielimy: ro-wer."], "ro-wer")],
          [("kot – 2 sylaby", "kot – 1 sylaba"), ("ro-w-er", "ro-wer")],
          [("Co to jest sylaba?", "To część wyrazu, którą wymawiamy jednym otwarciem ust. Każda sylaba ma samogłoskę."), ("Ile jest samogłosek?", "Dziewięć: a, ą, e, ę, i, o, ó, u, y.")],
          lambda K: S5(K, [("Samogłoski w wyrazach", [(K.F(G.samogloski, SYL), 20)]),
                           ("Ile sylab?", [(K.F(G.sylaby, SYL), 20)]),
                           ("Podział na sylaby", [(K.F(G.podzial, SPLIT), 20)])],
                       ["Litera a jest samogłoską.", "Litera k jest spółgłoską.", "Wyraz kot ma jedną sylabę.", "Wyraz mama ma dwie sylaby.",
                        "Każda sylaba ma samogłoskę.", "Wyraz pomidor dzielimy: po-mi-dor."],
                       [("Litera m jest samogłoską.", "To spółgłoska."), ("Wyraz rower ma trzy sylaby.", "Ma dwie: ro-wer."),
                        ("Sylaba nie musi mieć samogłoski.", "Każda sylaba ma samogłoskę."), ("Litera y jest spółgłoską.", "Y jest samogłoską."),
                        ("Wyraz lody dzielimy: l-ody.", "Dzielimy: lo-dy."), ("Wyraz pies ma dwie sylaby.", "Pies ma jedną sylabę.")],
                       "głoskach i sylabach")),
        I("P", "wielka-litera-i-kropka", "Wielka litera, kropka i znak zapytania", "Wielka litera i kropka",
          "Rozpoczyna zdanie wielką literą, kończy je kropką, znakiem zapytania lub wykrzyknikiem; pisze wielką literą imiona i nazwy miast.",
          "wielka litera w zdaniu i w imionach, kropka, znak zapytania, wykrzyknik",
          "Zdanie zaczynamy wielką literą.", "Na końcu stawiamy kropkę, znak zapytania albo wykrzyknik. Imiona też piszemy wielką literą.",
          ["Każde zdanie zaczynamy wielką literą.",
           "Wielką literą piszemy też imiona ludzi i zwierząt oraz nazwy miast, rzek i państw: Ala, Burek, Kraków, Wisła, Polska.",
           "Na końcu zdania stawiamy kropkę. Po pytaniu – znak zapytania. Po okrzyku lub rozkazie – wykrzyknik."],
          [("Jaki znak postawisz: Czy lubisz lody…", ["To jest pytanie."], "?"),
           ("Popraw zdanie: ola mieszka w krakowie.", ["Początek zdania i imię: Ola.", "Nazwa miasta: Krakowie."], "Ola mieszka w Krakowie.")],
          [("tomek ma psa.", "Tomek ma psa."), ("Czy idziesz do szkoły.", "Czy idziesz do szkoły?")],
          [("Kiedy piszemy wielką literą?", "Na początku zdania oraz w imionach i nazwach miast, rzek i państw."), ("Kiedy stawiamy wykrzyknik?", "Po okrzyku, zawołaniu albo rozkazie: Uwaga! Stój!")],
          lambda K: S5(K, [("Wielka litera", [(K.F(G.sent_right, CAP), 10), (K.F(G.sent_wrong, CAP), 10)]),
                           ("Znak na końcu zdania", [(K.F(end_mark), 20)]),
                           ("Imiona i nazwy", [(K.F(cap_pick), 20)])],
                       ["Zdanie zaczynamy wielką literą.", "Imię Ala piszemy wielką literą.", "Na końcu pytania stawiamy znak zapytania.",
                        "Nazwę miasta Kraków piszemy wielką literą.", "Po rozkazie Stój! stawiamy wykrzyknik.", "Na końcu zdania oznajmującego stawiamy kropkę."],
                       [("Imię kota piszemy małą literą.", "Imię zwierzęcia piszemy wielką literą."), ("Pytanie kończymy kropką.", "Pytanie kończymy znakiem zapytania."),
                        ("Zdanie zaczynamy małą literą.", "Zaczynamy wielką literą."), ("Wyraz kot piszemy wielką literą.", "Kot to zwykły wyraz – piszemy małą literą."),
                        ("Nazwę rzeki Wisła piszemy małą literą.", "Piszemy ją wielką literą."), ("Po okrzyku Hura stawiamy przecinek.", "Stawiamy wykrzyknik.")],
                       "pisaniu zdań")),
        I("J", "wyrazy-o-przeciwnym-znaczeniu", "Wyrazy o przeciwnym znaczeniu", "Wyrazy przeciwne",
          "Dobiera wyrazy o przeciwnym znaczeniu (przeciwieństwa).",
          "przeciwieństwa cech, czynności, miejsc i czasu",
          "Duży – mały, dzień – noc: to przeciwieństwa.", "Wyraz o przeciwnym znaczeniu mówi coś zupełnie odwrotnego.",
          ["Wyrazy o przeciwnym znaczeniu to przeciwieństwa, np. duży – mały, otwierać – zamykać, dzień – noc.",
           "Szukamy wyrazu, który znaczy coś odwrotnego. Wyraz podobny, np. duży – wielki, to nie jest przeciwieństwo."],
          [("Podaj przeciwieństwo wyrazu zimny.", ["Zimny mówi o temperaturze.", "Odwrotnie: ciepły."], "ciepły"),
           ("Podaj przeciwieństwo wyrazu otwierać.", ["Otwieramy drzwi, a potem…", "zamykamy."], "zamykać")],
          [("duży – wielki", "duży – mały"), ("dzień – rano", "dzień – noc")],
          [("Co to są wyrazy o przeciwnym znaczeniu?", "Wyrazy, które znaczą coś odwrotnego, np. wesoły – smutny."), ("Czy duży i wielki to przeciwieństwa?", "Nie, to wyrazy o podobnym znaczeniu.")],
          lambda K: S5(K, [("Przeciwieństwa cech", ANT_ADJ, "Jaki wyraz ma przeciwne znaczenie do „{k}”?", "Przeciwieństwem którego wyrazu jest „{v}”?", dict(fe="„{k}” – „{v}”")),
                           ("Przeciwieństwa czynności", ANT_VERB, "Jaki wyraz ma przeciwne znaczenie do „{k}”?", "Przeciwieństwem którego wyrazu jest „{v}”?", dict(fe="„{k}” – „{v}”")),
                           ("Przeciwieństwa miejsc i czasu", ANT_OTHER, "Jaki wyraz ma przeciwne znaczenie do „{k}”?", "Przeciwieństwem którego wyrazu jest „{v}”?", dict(fe="„{k}” – „{v}”"))],
                       ["Duży i mały to przeciwieństwa.", "Przeciwieństwem dnia jest noc.", "Otwierać i zamykać mają przeciwne znaczenie.",
                        "Przeciwieństwem lata jest zima.", "Wesoły i smutny to przeciwieństwa.", "Przeciwieństwem słowa pełny jest pusty."],
                       [("Duży i wielki to przeciwieństwa.", "To wyrazy o podobnym znaczeniu."), ("Przeciwieństwem dnia jest rano.", "Przeciwieństwem dnia jest noc."),
                        ("Przeciwieństwem słowa ciepły jest gorący.", "Przeciwieństwem jest zimny."), ("Wysoki i duży to przeciwieństwa.", "Przeciwieństwem słowa wysoki jest niski."),
                        ("Przeciwieństwem słowa dawać jest pożyczać.", "Przeciwieństwem jest brać."), ("Blisko i obok to przeciwieństwa.", "Przeciwieństwem słowa blisko jest daleko.")],
                       "wyrazach przeciwnych")),
        I("J", "zdrobnienia", "Zdrobnienia: kot – kotek", "Zdrobnienia",
          "Tworzy zdrobnienia rzeczowników i rozpoznaje je w tekście.",
          "zdrobnienia nazw zwierząt, rzeczy i osób",
          "Zdrobnienie to czuła nazwa: kot – kotek.", "Zdrobnienia często kończą się na -ek, -ka, -ko, -uś, -eczka.",
          ["Zdrobnienie to wyraz, który mówi o czymś małym albo miłym: kot – kotek, dom – domek, mama – mamusia.",
           "Zdrobnienia często mają końcówki -ek, -ik, -ka, -ko, -eczka, -uś, -unia.",
           "Czasem w zdrobnieniu zmienia się litera: noga – nóżka, krowa – krówka, ręka – rączka."],
          [("Jak brzmi zdrobnienie wyrazu stół?", ["Mały stół to…", "stolik."], "stolik"),
           ("Od jakiego wyrazu pochodzi zdrobnienie nóżka?", ["Nóżka to mała…", "noga."], "noga")],
          [("noga – nogka", "noga – nóżka"), ("pies – piesik", "pies – piesek")],
          [("Po co używamy zdrobnień?", "Aby mówić o czymś małym albo czule, np. do dziecka."), ("Czy każde zdrobnienie kończy się na -ek?", "Nie. Są też -ka, -ko, -uś, -eczka: rybka, okienko, tatuś, łyżeczka.")],
          lambda K: S5(K, [("Zdrobnienia nazw zwierząt", DIM_ZW, "Jak brzmi zdrobnienie wyrazu „{k}”?", "Od jakiego wyrazu pochodzi zdrobnienie „{v}”?", dict(fe="„{k}” – zdrobnienie: „{v}”")),
                           ("Zdrobnienia nazw rzeczy", DIM_RZ, "Jak brzmi zdrobnienie wyrazu „{k}”?", "Od jakiego wyrazu pochodzi zdrobnienie „{v}”?", dict(fe="„{k}” – zdrobnienie: „{v}”")),
                           ("Zdrobnienia nazw osób", DIM_OS, "Jak brzmi zdrobnienie wyrazu „{k}”?", "Od jakiego wyrazu pochodzi zdrobnienie „{v}”?", dict(fe="„{k}” – zdrobnienie: „{v}”"))],
                       ["Kotek to zdrobnienie od wyrazu kot.", "Zdrobnieniem wyrazu dom jest domek.", "Nóżka to zdrobnienie od wyrazu noga.",
                        "Mamusia to zdrobnienie od wyrazu mama.", "Zdrobnienia mówią o czymś małym albo miłym.", "Zdrobnieniem wyrazu ręka jest rączka."],
                       [("Zdrobnieniem wyrazu noga jest nogka.", "Poprawnie: nóżka."), ("Kotek to zdrobnienie od wyrazu kotka.", "Kotek pochodzi od wyrazu kot."),
                        ("Zdrobnienia mówią zawsze o czymś dużym.", "Mówią o czymś małym albo miłym."), ("Zdrobnieniem wyrazu stół jest stółek.", "Poprawnie: stolik."),
                        ("Zdrobnieniem wyrazu pies jest psina.", "Zdrobnieniem jest piesek."), ("Rączka to zdrobnienie od wyrazu rak.", "Rączka pochodzi od wyrazu ręka.")],
                       "zdrobnieniach")),
    ]


def K2():
    return [
        I("J", "rzeczownik-czasownik-przymiotnik", "Rzeczownik, czasownik, przymiotnik", "Części mowy",
          "Rozpoznaje nazwy osób, zwierząt i rzeczy (rzeczowniki), nazwy czynności (czasowniki) i nazwy cech (przymiotniki).",
          "rzeczowniki, czasowniki i przymiotniki w wyrazach i zdaniach",
          "Kto? Co? – rzeczownik. Co robi? – czasownik.", "Jaki? Jaka? Jakie? – przymiotnik. Pytania pomagają rozpoznać część mowy.",
          ["Rzeczownik to nazwa osoby, zwierzęcia lub rzeczy. Pytamy: kto? co? – mama, kot, stół.",
           "Czasownik to nazwa czynności. Pytamy: co robi? – biega, czyta, śpiewa.",
           "Przymiotnik to nazwa cechy. Pytamy: jaki? jaka? jakie? – wesoły, zielona, duże."],
          [("Jaką częścią mowy jest wyraz skacze?", ["Pytamy: co robi kot? – skacze.", "To nazwa czynności."], "czasownik"),
           ("Wskaż przymiotnik: Wesoły pies biega.", ["Jaki pies?", "Wesoły."], "wesoły")],
          [("biega – rzeczownik", "biega – czasownik"), ("zielony – czasownik", "zielony – przymiotnik")],
          [("Jak odróżnić rzeczownik od czasownika?", "Do rzeczownika pasuje pytanie kto? co?, a do czasownika – co robi?"), ("Na jakie pytania odpowiada przymiotnik?", "Jaki? jaka? jakie?")],
          lambda K: S5(K, [("Do jakiej grupy pasuje wyraz?", POS),
                           ("Znajdź w zdaniu", [(K.F(G.mark_find, POS_S, POS_ASK), 20)]),
                           ("Czym jest podkreślony wyraz?", [(K.F(G.mark_name, POS_S, POS_LAB, "Jaką częścią mowy jest podkreślony wyraz?<br>%s", ("liczebnik",)), 20)])],
                       ["Wyraz kot jest rzeczownikiem.", "Wyraz biega jest czasownikiem.", "Wyraz wesoły jest przymiotnikiem.",
                        "Rzeczownik odpowiada na pytanie kto? co?", "Czasownik odpowiada na pytanie co robi?", "Przymiotnik odpowiada na pytanie jaki?"],
                       [("Wyraz czyta jest rzeczownikiem.", "To czasownik – nazwa czynności."), ("Wyraz zielony jest czasownikiem.", "To przymiotnik – nazwa cechy."),
                        ("Rzeczownik odpowiada na pytanie co robi?", "Rzeczownik odpowiada na pytanie kto? co?"), ("Wyraz stół jest przymiotnikiem.", "To rzeczownik."),
                        ("Przymiotnik to nazwa czynności.", "Przymiotnik to nazwa cechy."), ("Wyraz mama jest czasownikiem.", "To rzeczownik.")],
                       "częściach mowy")),
        I("J", "liczba-pojedyncza-i-mnoga", "Liczba pojedyncza i mnoga", "Liczba pojedyncza i mnoga",
          "Rozróżnia liczbę pojedynczą i mnogą rzeczowników i tworzy ich formy.",
          "jeden i wiele: kot – koty, dziecko – dzieci",
          "Jeden kot – liczba pojedyncza, koty – mnoga.", "Niektóre wyrazy zmieniają się bardzo: człowiek – ludzie, dziecko – dzieci.",
          ["Liczba pojedyncza mówi o jednej rzeczy: kot, dom, książka.",
           "Liczba mnoga mówi o wielu: koty, domy, książki.",
           "Czasem wyraz zmienia się mocno: człowiek – ludzie, dziecko – dzieci, oko – oczy, ręka – ręce."],
          [("Jak brzmi liczba mnoga wyrazu stół?", ["Jeden stół, dwa…", "stoły."], "stoły"),
           ("Jak brzmi liczba mnoga wyrazu człowiek?", ["To wyjątek."], "ludzie")],
          [("człowieki", "ludzie"), ("dzieckowie", "dzieci")],
          [("Co to jest liczba mnoga?", "Forma, która mówi o wielu osobach lub rzeczach, np. domy, psy."), ("Jak brzmi liczba mnoga wyrazu ucho?", "Uszy.")],
          lambda K: S5(K, [("Zwierzęta", PL_ZW, "Jak brzmi liczba mnoga wyrazu „{k}”?", "Jak brzmi liczba pojedyncza wyrazu „{v}”?", dict(fe="Jeden: „{k}”, wiele: „{v}”")),
                           ("Rzeczy", PL_RZ, "Jak brzmi liczba mnoga wyrazu „{k}”?", "Jak brzmi liczba pojedyncza wyrazu „{v}”?", dict(fe="Jeden: „{k}”, wiele: „{v}”")),
                           ("Ludzie i części ciała", PL_OS, "Jak brzmi liczba mnoga wyrazu „{k}”?", "Jak brzmi liczba pojedyncza wyrazu „{v}”?", dict(fe="Jeden: „{k}”, wiele: „{v}”"))],
                       ["Liczba mnoga wyrazu kot to koty.", "Liczba mnoga wyrazu człowiek to ludzie.", "Wyraz dzieci jest w liczbie mnogiej.",
                        "Wyraz dom jest w liczbie pojedynczej.", "Liczba mnoga wyrazu oko to oczy.", "Liczba mnoga wyrazu ręka to ręce."],
                       [("Liczba mnoga wyrazu człowiek to człowieki.", "Poprawnie: ludzie."), ("Wyraz koty jest w liczbie pojedynczej.", "Koty to liczba mnoga."),
                        ("Liczba mnoga wyrazu dziecko to dziecka.", "Poprawnie: dzieci."), ("Liczba mnoga wyrazu ucho to ucha.", "Poprawnie: uszy."),
                        ("Wyraz psy jest w liczbie pojedynczej.", "Psy to liczba mnoga od wyrazu pies."), ("Liczba mnoga wyrazu brat to braty.", "Poprawnie: bracia.")],
                       "liczbie rzeczowników")),
        I("J", "wyrazy-bliskoznaczne", "Wyrazy bliskoznaczne", "Wyrazy bliskoznaczne",
          "Dobiera wyrazy o podobnym znaczeniu i używa ich, aby uniknąć powtórzeń.",
          "wyrazy o podobnym znaczeniu: cechy, czynności, nazwy",
          "Duży i wielki znaczą prawie to samo.", "Wyrazy bliskoznaczne pomagają nie powtarzać tego samego słowa.",
          ["Wyrazy bliskoznaczne mają podobne znaczenie, np. duży – wielki, auto – samochód, mówić – powiedzieć.",
           "Używamy ich, aby tekst był ciekawszy i żeby nie powtarzać tego samego wyrazu.",
           "Wyraz o przeciwnym znaczeniu (duży – mały) to nie jest wyraz bliskoznaczny."],
          [("Podaj wyraz bliskoznaczny do wyrazu auto.", ["Auto to inaczej…", "samochód."], "samochód"),
           ("Jaki wyraz ma podobne znaczenie do wyrazu radosny?", ["Radosny to inaczej…", "wesoły."], "wesoły")],
          [("duży – mały", "duży – wielki"), ("szybki – wolny", "szybki – prędki")],
          [("Po co nam wyrazy bliskoznaczne?", "Aby nie powtarzać ciągle tego samego słowa."), ("Czy wyrazy bliskoznaczne znaczą dokładnie to samo?", "Nie zawsze – znaczą podobnie.")],
          lambda K: S5(K, [("Cechy", SYN1, "Który wyraz ma podobne znaczenie do „{k}”?", "Który wyraz ma podobne znaczenie do „{v}”?", dict(fe="„{k}” i „{v}” to wyrazy bliskoznaczne")),
                           ("Czynności", SYN2, "Który wyraz ma podobne znaczenie do „{k}”?", "Który wyraz ma podobne znaczenie do „{v}”?", dict(fe="„{k}” i „{v}” to wyrazy bliskoznaczne")),
                           ("Nazwy", SYN3, "Który wyraz ma podobne znaczenie do „{k}”?", "Który wyraz ma podobne znaczenie do „{v}”?", dict(fe="„{k}” i „{v}” to wyrazy bliskoznaczne"))],
                       ["Auto i samochód to wyrazy bliskoznaczne.", "Duży i wielki mają podobne znaczenie.", "Lekarz to inaczej doktor.",
                        "Wyrazy bliskoznaczne pomagają uniknąć powtórzeń.", "Prezent i upominek znaczą podobnie.", "Dzielny to inaczej odważny."],
                       [("Duży i mały to wyrazy bliskoznaczne.", "To przeciwieństwa."), ("Lekarz to inaczej pacjent.", "Lekarz to inaczej doktor."),
                        ("Wyrazy bliskoznaczne mają przeciwne znaczenie.", "Mają podobne znaczenie."), ("Szybki i wolny znaczą podobnie.", "To przeciwieństwa."),
                        ("Auto to inaczej rower.", "Auto to inaczej samochód."), ("Smutny i wesoły to wyrazy bliskoznaczne.", "To przeciwieństwa.")],
                       "wyrazach bliskoznacznych")),
        I("P", "pisownia-o-z-kreska-i-u", "Pisownia ó i u", "Ó i u",
          "Pisze poprawnie wyrazy z ó wymiennym na o, e, a oraz z u w zakończeniach -uje, -unek, -uszek.",
          "ó wymienne, u na początku wyrazu i w zakończeniach",
          "Ó wymienia się na o: stół – stoły.", "U piszemy w zakończeniach -uje, -unek, -uszek, -uś i na początku wyrazu.",
          ["Ó piszemy, gdy w innej formie wyrazu słychać o, e lub a: stół – stoły, lód – lody, pióro – pierze.",
           "U piszemy w zakończeniach -uje, -unek, -uszek, -uś: maluje, rysunek, kwiatuszek, tatuś.",
           "Na początku wyrazu piszemy u: ul, ucho, uczeń. Wyjątki to na przykład ósmy i ówczesny.",
           "Niektóre wyrazy trzeba zapamiętać: góra, król, ogórek."],
          [("Jak napisać: st_ł?", ["Inna forma: stoły.", "O wymienia się na ó."], "stół"),
           ("Jak napisać: mal_je?", ["Zakończenie -uje.", "Piszemy u."], "maluje")],
          [("stuł", "stół"), ("rysónek", "rysunek")],
          [("Kiedy piszemy ó?", "Gdy wymienia się na o, e lub a w innej formie wyrazu: lód – lody."), ("Kiedy piszemy u?", "Na początku wyrazu i w zakończeniach -uje, -unek, -uszek, -uś.")],
          lambda K: S5(K, [("Ó czy u?", [(K.F(G.fill, O_U), 20)]),
                           ("Dlaczego ó?", O_PROOF, "Która forma wyjaśnia pisownię wyrazu „{k}”?", "Do jakiego wyrazu z ó pasuje forma „{v}”?", dict(fe="„{k}” piszemy przez ó, bo „{v}”")),
                           ("Popraw pisownię", [(K.F(o_spell), 20)])],
                       ["Wyraz stół piszemy przez ó, bo stoły.", "Wyraz maluje piszemy przez u.", "Wyraz ul zaczyna się od u.", "Wyraz lód piszemy przez ó, bo lody.",
                        "Wyraz rysunek kończy się na -unek.", "Wyraz góra piszemy przez ó."],
                       [("Wyraz stół piszemy przez u.", "Piszemy ó, bo stoły."), ("Wyraz maluje piszemy przez ó.", "Zakończenie -uje piszemy przez u."),
                        ("Wyraz ucho piszemy przez ó.", "Na początku wyrazu piszemy u."), ("Wyraz lód piszemy przez u.", "Piszemy ó, bo lody."),
                        ("Wyraz kwiatuszek piszemy przez ó.", "Zakończenie -uszek piszemy przez u."), ("Wyraz nóżka piszemy przez u.", "Piszemy ó, bo noga.")],
                       "pisowni ó i u")),
        I("J", "rodzaje-zdan", "Zdania oznajmujące, pytające i rozkazujące", "Rodzaje zdań",
          "Rozpoznaje i tworzy zdania oznajmujące, pytające i rozkazujące.",
          "zdanie oznajmujące, pytające i rozkazujące, układanie pytań",
          "Zdanie opowiada, pyta albo wydaje polecenie.", "Oznajmujące – kropka, pytające – znak zapytania, rozkazujące – kropka lub wykrzyknik.",
          ["Zdanie oznajmujące coś opowiada: Kot śpi. Kończy się kropką.",
           "Zdanie pytające o coś pyta: Czy kot śpi? Kończy się znakiem zapytania.",
           "Zdanie rozkazujące wydaje polecenie albo prosi: Zamknij okno! Kończy się wykrzyknikiem albo kropką."],
          [("Jakie to zdanie: Gdzie jest mój plecak?", ["Pyta o coś.", "Ma znak zapytania."], "pytające"),
           ("Jakie to zdanie: Podaj mi sól.", ["To prośba, polecenie."], "rozkazujące")],
          [("Czy masz kota.", "Czy masz kota?"), ("Zamknij drzwi – zdanie pytające", "Zamknij drzwi – zdanie rozkazujące")],
          [("Jak rozpoznać zdanie pytające?", "Pyta o coś, często zaczyna się od czy, kto, gdzie, kiedy i kończy się znakiem zapytania."), ("Jaki znak stawiamy po zdaniu rozkazującym?", "Wykrzyknik albo kropkę.")],
          lambda K: S5(K, [("Jakie to zdanie?", SENT_T, "Które zdanie jest {g}?", "Które zdanie NIE jest {g}?"),
                           ("Znak na końcu zdania", [(K.F(end_mark), 20)]),
                           ("Pytanie do odpowiedzi", [(K.F(ask_q), 20)])],
                       ["Zdanie pytające kończy się znakiem zapytania.", "Zdanie Czy masz kota? jest pytające.", "Zdanie Zamknij drzwi! jest rozkazujące.",
                        "Zdanie Kot śpi. jest oznajmujące.", "Zdanie oznajmujące kończy się kropką.", "Zdanie rozkazujące wydaje polecenie."],
                       [("Zdanie Gdzie mieszkasz? jest oznajmujące.", "To zdanie pytające."), ("Zdanie pytające kończy się kropką.", "Kończy się znakiem zapytania."),
                        ("Zdanie Podaj mi sól. jest pytające.", "To zdanie rozkazujące."), ("Zdanie oznajmujące o coś pyta.", "Zdanie oznajmujące coś opowiada."),
                        ("Zdanie Ala ma kota. jest rozkazujące.", "To zdanie oznajmujące."), ("Zdanie rozkazujące zawsze zaczyna się od czy.", "Od czy zaczynają się pytania.")],
                       "rodzajach zdań")),
    ]


RZ = [("mo_e (woda)", "rz", ["ż", "sz", "ch"], "bo morski (rz wymienia się na r)"), ("do_ucić", "rz", ["ż", "sz", "ch"], "bo dorzucić = do + rzucić"),
      ("ka_eł", "rz", ["ż", "sz", "ch"], "bo karła (rz wymienia się na r)"), ("dwo_ec", "rz", ["ż", "sz", "ch"], "bo dwór (rz wymienia się na r)"),
      ("sta_ec", "rz", ["ż", "sz", "ch"], "bo stary (rz wymienia się na r)"), ("dob_e", "rz", ["ż", "sz", "ch"], "bo dobry (rz wymienia się na r)"),
      ("ksią_ka", "ż", ["rz", "sz", "z"], "bo księga (ż wymienia się na g)"), ("nó_ka", "ż", ["rz", "sz", "z"], "bo noga (ż wymienia się na g)"),
      ("dró_ka", "ż", ["rz", "sz", "z"], "bo droga (ż wymienia się na g)"), ("wy_ej", "ż", ["rz", "sz", "z"], "bo wysoko (ż wymienia się na s)"),
      ("ma_e (mazakiem)", "ż", ["rz", "sz", "z"], "bo mazać (ż wymienia się na z)"), ("ło_ko", "ż", ["rz", "sz", "z"], "zapamiętaj: łóżko"),
      ("_aba", "ż", ["rz", "sz", "z"], "zapamiętaj: żaba"), ("_ółw", "ż", ["rz", "sz", "z"], "zapamiętaj: żółw"), ("_yrafa", "ż", ["rz", "sz", "z"], "zapamiętaj: żyrafa"),
      ("p_ed", "rz", ["ż", "sz", "z"], "bo po p piszemy rz"), ("t_y", "rz", ["ż", "sz", "z"], "bo po t piszemy rz"), ("k_esło", "rz", ["ż", "sz", "z"], "bo po k piszemy rz"),
      ("b_eg", "rz", ["ż", "sz", "z"], "bo po b piszemy rz"), ("d_ewo", "rz", ["ż", "sz", "z"], "bo po d piszemy rz"), ("g_yb", "rz", ["ż", "sz", "z"], "bo po g piszemy rz"),
      ("w_esień", "rz", ["ż", "sz", "z"], "bo po w piszemy rz"), ("leka_", "rz", ["ż", "sz", "sz"], "bo zakończenie -arz piszemy przez rz"),
      ("mala_", "rz", ["ż", "sz", "z"], "bo zakończenie -arz piszemy przez rz"), ("ryce_", "rz", ["ż", "sz", "z"], "bo zakończenie -erz piszemy przez rz"),
      ("tale_", "rz", ["ż", "sz", "z"], "bo zakończenie -erz piszemy przez rz")]
RZ = [(a, b, [x for x in ["rz", "ż", "sz", "z", "ch"] if x != b][:3], d) for a, b, c, d in RZ]
RZ_SP = [("morze", ["może"], "bo morski"), ("drzewo", ["dżewo"], "bo po d piszemy rz"), ("krzesło", ["kżesło"], "bo po k piszemy rz"),
         ("trzy", ["tży"], "bo po t piszemy rz"), ("przed", ["pżed"], "bo po p piszemy rz"), ("grzyb", ["gżyb"], "bo po g piszemy rz"),
         ("lekarz", ["lekaż"], "bo zakończenie -arz"), ("malarz", ["malaż"], "bo zakończenie -arz"), ("rycerz", ["ryceż"], "bo zakończenie -erz"),
         ("książka", ["ksiąrzka"], "bo księga"), ("dróżka", ["drórzka"], "bo droga"), ("żaba", ["rzaba"], "to trzeba zapamiętać"),
         ("żółw", ["rzółw"], "to trzeba zapamiętać"), ("łóżko", ["łórzko"], "to trzeba zapamiętać"), ("brzeg", ["bżeg"], "bo po b piszemy rz"),
         ("wrzesień", ["wżesień"], "bo po w piszemy rz"), ("talerz", ["tależ"], "bo zakończenie -erz"), ("żyrafa", ["rzyrafa"], "to trzeba zapamiętać"),
         ("rzeka", ["żeka"], "to trzeba zapamiętać"), ("jeż", ["jerz"], "to trzeba zapamiętać"), ("rzodkiewka", ["żodkiewka"], "to trzeba zapamiętać"),
         ("żaglówka", ["rzaglówka"], "bo żagiel"), ("nóżka", ["nórzka"], "bo noga"), ("dworzec", ["dworzec".replace("rz", "ż")], "bo dwór"),
         ("starzec", ["starzec".replace("rz", "ż")], "bo stary"), ("trzmiel", ["tżmiel"], "bo po t piszemy rz")]
RZ_WHY = [("morze", "morski", "r"), ("dworzec", "dwór", "r"), ("starzec", "stary", "r"), ("dobrze", "dobry", "r"), ("chmurzyć się", "chmura", "r"),
          ("podwórze", "podwórko", "r"), ("książka", "księga", "g"), ("nóżka", "noga", "g"), ("dróżka", "droga", "g"),
          ("mażę", "mazać", "g"), ("wyżej", "wysoko", "g"), ("bliżej", "blisko", "g"), ("niżej", "nisko", "g"), ("ważę", "waga", "g"), ("drużyna", "druh", "g")]
RZ_WHY = [(a, b, "r" if t == "r" else "g") for a, b, t in RZ_WHY]

H_CH = [("_leb", "ch", "zapamiętaj: chleb"), ("_mura", "ch", "zapamiętaj: chmura"), ("mu_a", "ch", "bo musze (ch wymienia się na sz)"),
        ("u_o", "ch", "bo uszy (ch wymienia się na sz)"), ("da_", "ch", "bo dasze (ch wymienia się na sz)"),
        ("stra_", "ch", "bo straszyć (ch wymienia się na sz)"), ("ce_a", "ch", "zapamiętaj: cecha"), ("_omik", "ch", "zapamiętaj: chomik"),
        ("_ata", "ch", "zapamiętaj: chata"), ("_ustka", "ch", "zapamiętaj: chustka"), ("_łopiec", "ch", "zapamiętaj: chłopiec"),
        ("pu_aty", "ch", "zapamiętaj: puchaty"), ("ku_nia", "ch", "zapamiętaj: kuchnia"), 
        ("_erbata", "h", "zapamiętaj: herbata"), ("_ulajnoga", "h", "zapamiętaj: hulajnoga"), ("_amak", "h", "zapamiętaj: hamak"),
        ("_ipopotam", "h", "zapamiętaj: hipopotam"), ("_onor", "h", "zapamiętaj: honor"), ("_ałas", "h", "zapamiętaj: hałas"),
        ("_ak", "h", "zapamiętaj: hak"), ("_istoria", "h", "zapamiętaj: historia"), ("dru_", "h", "bo drużyna (h wymienia się na ż)"),
        ("wa_ać się", "h", "zapamiętaj: wahać się"), ("_ymn", "h", "zapamiętaj: hymn"), ("_ala", "h", "zapamiętaj: hala"), ("_arcerz", "h", "zapamiętaj: harcerz"), ("_ełm", "h", "zapamiętaj: hełm"), ("ma_ać", "ch", "zapamiętaj: machać")]
H_CH = [r for r in H_CH if "?" not in r[2]]


def ch_fill(R):
    w, a, why = R.choice(H_CH)
    alt = "h" if a == "ch" else "ch"
    return it("Co wpiszesz w miejsce kreski: %s?" % G.b(w), a, [alt, "sz", "k"], "%s – %s." % (w.replace("_", a), why))


CH_SP = [(w.replace("_", a), why) for w, a, why in H_CH]


FAM = {"rodzina wyrazu las": ["lasek", "leśny", "leśniczy", "zalesić", "leśnik"],
       "rodzina wyrazu szkoła": ["szkolny", "szkolić", "przedszkole", "szkółka", "szkolenie"],
       "rodzina wyrazu woda": ["wodny", "wodospad", "podwodny", "wodnik", "nawodnić"],
       "rodzina wyrazu dom": ["domek", "domowy", "domownik", "bezdomny", "domostwo"],
       "rodzina wyrazu ryba": ["rybka", "rybak", "rybny", "rybołówstwo", "rybacki"],
       "rodzina wyrazu kwiat": ["kwiatek", "kwiaciarnia", "kwitnąć", "kwiecisty", "kwiaciarka"],
       "rodzina wyrazu śnieg": ["śnieżny", "śnieżka", "śnieżyca", "śniegowy", "ośnieżony"]}
FAM_P = [("las", "leśniczy"), ("szkoła", "przedszkole"), ("woda", "wodospad"), ("dom", "bezdomny"), ("ryba", "rybak"), ("kwiat", "kwiaciarnia"),
         ("chleb", "chlebak"), ("śnieg", "śnieżyca"), ("pies", "psiarnia"), ("góra", "górski"), ("ogród", "ogrodnik"),
         ("zima", "zimowy"), ("pisać", "pisarz"), ("czytać", "czytelnik"), ("słońce", "słoneczny"), ("morze", "morski"), ("mleko", "mleczarz"), ("koń", "konik")]
FAM_ODD = [("las", ["lasek", "leśny", "leśniczy", "zalesić"], ["łasica", "lasso"]), ("dom", ["domek", "domowy", "domownik", "bezdomny"], ["dąb", "domino"]),
           ("ryba", ["rybka", "rybak", "rybny", "rybacki"], ["rydz", "rynek"]), ("woda", ["wodny", "wodospad", "podwodny", "wodnik"], ["wózek", "wódz"]),
           ("góra", ["górski", "górzysty", "góral", "pagórek"], ["gorący", "gorycz"]), ("mleko", ["mleczny", "mleczarz", "mleczarnia", "mleczko"], ["młot", "młody"]),
           ("śnieg", ["śnieżny", "śnieżka", "śnieżyca", "ośnieżony"], ["ściana", "śniadanie"]), ("pies", ["piesek", "psiarnia", "psina", "psi"], ["piec", "pieśń"]),
           ("pisać", ["pisarz", "napis", "pisak", "zapisać"], ["pistolet", "pisklę"]), ("szkoła", ["szkolny", "szkolić", "przedszkole", "szkółka"], ["szkło", "szkoda"]),
           ("ogród", ["ogrodnik", "ogródek", "ogrodzenie", "ogrodowy"], ["orzech", "ogień"]), ("kot", ["kotek", "kotka", "koci", "kocur"], ["kotlet", "kotwica"]),
           ("ser", ["serek", "serowy", "serowiec", "serniczek"], ["serce", "serweta"]), ("koń", ["konik", "koński", "konny", "koniarz"], ["koniec", "konewka"])]
FAM_ODD = [(a, b, [x for x in c if x]) for a, b, c in FAM_ODD]


def fam_odd(R):
    base, fam, odds = R.choice(FAM_ODD)
    odd = R.choice(odds)
    ws = R.sample(fam, 3)
    return it("Który wyraz NIE należy do rodziny wyrazu %s?" % G.b(base), odd, ws,
              "„%s” brzmi podobnie, ale nie jest spokrewniony z wyrazem „%s”. Rodzina: %s." % (odd, base, ", ".join(fam)))


TENSE = [("czytałam", "przeszły"), ("czytam", "teraźniejszy"), ("będę czytać", "przyszły"), ("piszesz", "teraźniejszy"), ("pisałeś", "przeszły"),
         ("napiszesz", "przyszły"), ("biegł", "przeszły"), ("biegnie", "teraźniejszy"), ("pobiegnie", "przyszły"), ("śpiewaliśmy", "przeszły"),
         ("śpiewamy", "teraźniejszy"), ("będziemy śpiewać", "przyszły"), ("jadłaś", "przeszły"), ("jemy", "teraźniejszy"), ("zjecie", "przyszły"),
         ("grali", "przeszły"), ("grają", "teraźniejszy"), ("będą grać", "przyszły"), ("rysowałem", "przeszły"), ("rysuję", "teraźniejszy"),
         ("narysuję", "przyszły"), ("spał", "przeszły"), ("śpi", "teraźniejszy"), ("będzie spać", "przyszły"), ("tańczyła", "przeszły"),
         ("tańczy", "teraźniejszy"), ("zatańczy", "przyszły")]
T_LAB = {"przeszły": "czas przeszły", "teraźniejszy": "czas teraźniejszy", "przyszły": "czas przyszły"}
T_LOC = {"przeszły": "przeszłym", "teraźniejszy": "teraźniejszym", "przyszły": "przyszłym"}


def tense_q(R):
    f, t = R.choice(TENSE)
    return it("W jakim czasie jest czasownik %s?" % G.b(f), T_LAB[t], [v for v in T_LAB.values() if v != T_LAB[t]] + ["to nie jest czasownik"],
              "„%s” – %s." % (f, T_LAB[t]))


def tense_pick(R):
    t = R.choice(sorted(T_LAB))
    a = R.choice([f for f, x in TENSE if x == t])
    w = R.sample([f for f, x in TENSE if x != t], 3)
    return it("Który czasownik jest w czasie %s?" % T_LOC[t], a, w, "„%s” – %s." % (a, T_LAB[t]))


T_FORM = [("czytać", "czytałem", "czytam", "będę czytać"), ("pisać", "pisałem", "piszę", "będę pisać"), ("rysować", "rysowałem", "rysuję", "będę rysować"),
          ("grać", "grałem", "gram", "będę grać"), ("śpiewać", "śpiewałem", "śpiewam", "będę śpiewać"), ("tańczyć", "tańczyłem", "tańczę", "będę tańczyć"),
          ("liczyć", "liczyłem", "liczę", "będę liczyć"), ("pływać", "pływałem", "pływam", "będę pływać"), ("skakać", "skakałem", "skaczę", "będę skakać"),
          ("gotować", "gotowałem", "gotuję", "będę gotować"), ("malować", "malowałem", "maluję", "będę malować"), ("budować", "budowałem", "buduję", "będę budować")]


def tense_gap(R):
    v, p, n, f = R.choice(T_FORM)
    k = R.randrange(3)
    when = ["Wczoraj", "Teraz", "Jutro"][k]
    a = [p, n, f][k]
    return it("Uzupełnij zdanie: %s ja ___ (%s)." % (when, v), a, [x for x in (p, n, f) if x != a] + [v],
              "Wyraz „%s” wskazuje czas %s: %s." % (when.lower(), ["przeszły", "teraźniejszy", "przyszły"][k], a))


TEXTS = {"zaproszenie": ["Zapraszam Cię na moje urodziny w sobotę o 15:00.", "Klasa 3b zaprasza rodziców na przedstawienie.", "Zapraszamy wszystkich na festyn szkolny w niedzielę.",
                         "Serdecznie zapraszam na wspólne pieczenie pierników."],
         "ogłoszenie": ["Zgubiono brązowego psa. Znalazcę prosimy o telefon.", "Sprzedam rower. Cena: 200 zł.", "Kółko plastyczne odbywa się we wtorki o 13:00.",
                        "Znaleziono klucze przy bramie szkoły."],
         "list": ["Droga Babciu! Piszę do Ciebie z wakacji nad morzem.", "Kochany Kubo! Dziękuję za życzenia i zdjęcia.", "Drogi Wujku! U nas wszystko dobrze, a co u Ciebie?",
                  "Kochana Ciociu! Opiszę Ci mój pierwszy dzień w nowej szkole."],
         "życzenia": ["Wszystkiego najlepszego z okazji urodzin!", "Zdrowych i wesołych świąt!", "Sto lat, droga Mamo!", "Życzę Ci samych szóstek i wielu przyjaciół!"]}
LETTER = [("miejscowość i data", "Kraków, 5 maja"), ("zwrot do adresata", "Droga Babciu!"), ("treść", "Opowiadam, co u mnie słychać."),
          ("pozdrowienia", "Serdecznie Cię pozdrawiam."), ("podpis", "Twoja wnuczka Ola"), ("dopisek", "PS Ucałuj ode mnie dziadka.")]
INVITE = [("kto zaprasza", "Kasia"), ("kogo zapraszamy", "Drogi Tomku!"), ("na co", "na moje urodziny"), ("kiedy", "w sobotę 12 marca o 16:00"),
          ("gdzie", "w moim domu przy ulicy Lipowej 3"), ("zachęta", "Będzie tort i wesołe zabawy!")]
INFO = [("Kto?", "Kasia"), ("Kogo?", "Tomka"), ("Na co?", "na urodziny"), ("Kiedy?", "w sobotę o 16:00"), ("Gdzie?", "przy ulicy Lipowej 3")]


def text_kind(R):
    k = R.choice(sorted(TEXTS))
    a = R.choice(TEXTS[k])
    w = [x for kk in sorted(TEXTS) if kk != k for x in TEXTS[kk]]
    return it("Który tekst jest fragmentem: %s?" % {"zaproszenie": "zaproszenia", "ogłoszenie": "ogłoszenia", "list": "listu", "życzenia": "życzeń"}[k], a, R.sample(w, 3),
              "„%s” – to %s." % (a.rstrip(".!"), k))


def text_name(R):
    k = R.choice(sorted(TEXTS))
    a = R.choice(TEXTS[k])
    return it("Jaki to rodzaj tekstu?<br>„%s”" % a, k, [x for x in sorted(TEXTS) if x != k], "To %s." % k)


def UNITS(grade):
    n = int(grade.split("-")[1])
    return {1: K1, 2: K2, 3: K3}[n]()


TRUE_LIST = ["Po literze p piszemy rz.", "Wyraz lekarz kończy się na -arz.", "Wyraz morze piszemy przez rz, bo morski.", "Wyraz książka piszemy przez ż, bo księga.",
             "Wyraz drzewo piszemy przez rz.", "Pisownię wyrazu żaba trzeba zapamiętać."]


def K3():
    return [
        I("P", "pisownia-rz-i-z-z-kropka", "Pisownia rz i ż", "Rz i ż",
          "Pisze poprawnie wyrazy z rz wymiennym na r, z ż wymiennym na g, s, z oraz z rz po spółgłoskach.",
          "rz wymienne na r, ż wymienne na g, s, z, rz po spółgłoskach, zakończenia -arz i -erz",
          "Rz wymienia się na r, a ż na g, s lub z.", "Po p, b, t, d, k, g, w piszemy rz. Zakończenia -arz i -erz piszemy przez rz.",
          ["Rz piszemy, gdy w innej formie wyrazu słychać r: morze – morski, dobrze – dobry.",
           "Ż piszemy, gdy w innej formie słychać g, s lub z: książka – księga, wyżej – wysoko, mażę – mazać.",
           "Po spółgłoskach p, b, t, d, k, g, w piszemy rz: przed, brzeg, trzy, drzewo, krzesło, grzyb, wrzesień.",
           "Zakończenia -arz i -erz piszemy przez rz: lekarz, malarz, rycerz. Niektóre wyrazy trzeba zapamiętać: żaba, żółw, łóżko, rzeka."],
          [("Jak napisać: mo_e (woda)?", ["Inna forma: morski.", "R wymienia się na rz."], "morze"),
           ("Jak napisać: nó_ka?", ["Inna forma: noga.", "G wymienia się na ż."], "nóżka")],
          [("może (woda)", "morze"), ("lekaż", "lekarz")],
          [("Kiedy piszemy rz?", "Gdy wymienia się na r, po spółgłoskach p, b, t, d, k, g, w oraz w zakończeniach -arz i -erz."),
           ("Kiedy piszemy ż?", "Gdy wymienia się na g, s lub z. Część wyrazów trzeba zapamiętać, np. żaba, żółw.")],
          lambda K: S5(K, [("Rz czy ż?", [(K.F(G.fill, RZ), 20)]),
                           ("Popraw pisownię", [(K.F(G.spell2, [(g, w) for g, _, w in RZ_SP], "Który wyraz jest napisany poprawnie?", [("rz", "ż"), ("ż", "rz"), ("rz", "sz"), ("ż", "sz"), ("ó", "u"), ("u", "ó"), ("ę", "en"), ("ch", "h"), ("t", "d"), ("d", "t"), ("k", "g"), ("g", "k"), ("p", "b"), ("b", "p"), ("w", "f"), ("e", "ę"), ("o", "ó"), ("rz", "rż"), ("ż", "rż")]), 20)]),
                           ("Jak sprawdzić pisownię?", [(r[0], r[1], r[2]) for r in RZ_WHY], "Jaki wyraz wyjaśnia pisownię wyrazu „{k}”?", None,
                            dict(fe="„{k}” – sprawdzamy wyrazem „{v}”"))],
                       TRUE_LIST,
                       [("Po literze t piszemy ż.", "Po t piszemy rz: trzy."), ("Wyraz lekarz kończy się na -arż.", "Kończy się na -arz."),
                        ("Wyraz książka piszemy przez rz.", "Piszemy ż, bo księga."), ("Wyraz morze piszemy przez ż.", "Piszemy rz, bo morski."),
                        ("Wyraz krzesło piszemy przez ż.", "Po k piszemy rz."), ("Wyraz żółw piszemy przez rz.", "Piszemy ż.")],
                       "pisowni rz i ż")),
        I("P", "pisownia-ch-i-h", "Pisownia ch i h", "Ch i h",
          "Pisze poprawnie wyrazy z ch i h; zna wymianę ch na sz i h na ż.",
          "ch wymienne na sz, h wymienne na ż, wyrazy do zapamiętania",
          "Ch wymienia się na sz: mucha – musze.", "H wymienia się na ż: druh – drużyna. Wiele wyrazów z h trzeba zapamiętać.",
          ["Ch piszemy, gdy w innej formie słychać sz: mucha – musze, ucho – uszy, strach – straszyć.",
           "H piszemy, gdy w innej formie słychać ż: druh – drużyna.",
           "Częściej piszemy ch. Wyrazy z h trzeba zapamiętać: herbata, hulajnoga, hamak, historia, hałas."],
          [("Jak napisać: mu_a?", ["Inna forma: musze.", "Sz wymienia się na ch."], "mucha"),
           ("Jak napisać: _erbata?", ["To wyraz do zapamiętania."], "herbata")],
          [("mucha – muha", "mucha"), ("cherbata", "herbata")],
          [("Kiedy piszemy ch?", "Gdy wymienia się na sz oraz w wielu wyrazach, które trzeba zapamiętać: chleb, chmura."), ("Kiedy piszemy h?", "Gdy wymienia się na ż (druh – drużyna) i w wyrazach do zapamiętania: herbata, hamak.")],
          lambda K: S5(K, [("Ch czy h?", [(K.F(ch_fill), 20)]),
                           ("Popraw pisownię", [(K.F(G.spell2, CH_SP, "Który wyraz jest napisany poprawnie?", [("ch", "h"), ("h", "ch"), ("ch", "sz"), ("h", "sz"), ("ó", "u"), ("u", "ó"), ("rz", "ż"), ("ż", "rz"), ("ę", "en"), ("ą", "on"), ("t", "d"), ("d", "t"), ("k", "g"), ("g", "k"), ("p", "b"), ("b", "p"), ("w", "f"), ("e", "ę"), ("o", "ó"), ("rz", "rż"), ("ż", "rż")]), 20)]),
                           ("Wyrazy z ch i z h", {"wyrazy z ch": ["chleb", "chmura", "mucha", "ucho", "chata", "chomik", "chustka", "kuchnia", "puchaty", "cecha"],
                                                   "wyrazy z h": ["herbata", "hulajnoga", "hamak", "hipopotam", "honor", "hałas", "hak", "historia", "hymn", "hala"]},
                            "Który wyraz należy do grupy: {g}?", "Który wyraz NIE należy do grupy: {g}?")],
                       ["Wyraz mucha piszemy przez ch, bo musze.", "Wyraz herbata piszemy przez h.", "Wyraz ucho piszemy przez ch, bo uszy.",
                        "Wyraz hulajnoga piszemy przez h.", "Częściej piszemy ch niż h.", "Wyraz chleb piszemy przez ch."],
                       [("Wyraz herbata piszemy przez ch.", "Piszemy h."), ("Wyraz mucha piszemy przez h.", "Piszemy ch, bo musze."),
                        ("Ch wymienia się na ż.", "Ch wymienia się na sz."), ("Wyraz chmura piszemy przez h.", "Piszemy ch."),
                        ("Wyraz hamak piszemy przez ch.", "Piszemy h."), ("H wymienia się na sz.", "H wymienia się na ż: druh – drużyna.")],
                       "pisowni ch i h")),
        I("J", "wyrazy-pokrewne", "Wyrazy pokrewne – rodzina wyrazów", "Wyrazy pokrewne",
          "Rozpoznaje wyrazy pokrewne i tworzy rodziny wyrazów; korzysta z nich przy sprawdzaniu pisowni.",
          "rodziny wyrazów, wyrazy pokrewne i wyrazy tylko podobne",
          "Wyrazy pokrewne mają wspólną część i podobne znaczenie.", "Las, lasek, leśny, leśniczy – to jedna rodzina wyrazów.",
          ["Wyrazy pokrewne mają wspólną część i są związane znaczeniem: las – lasek – leśny – leśniczy.",
           "Wyraz, który tylko brzmi podobnie, nie jest pokrewny: las i łasica nie są rodziną.",
           "Wyrazy pokrewne pomagają w pisowni: morze – morski, książka – księga."],
          [("Który wyraz jest pokrewny z wyrazem ryba?", ["Szukamy wyrazu o podobnym znaczeniu.", "Rybak łowi ryby."], "rybak"),
           ("Czy wyrazy dom i dąb są pokrewne?", ["Brzmią podobnie.", "Nie mają związku znaczeniowego."], "nie")],
          [("las – łasica (pokrewne)", "las – lasek (pokrewne)"), ("szkoła – szkło (pokrewne)", "szkoła – szkolny (pokrewne)")],
          [("Co to są wyrazy pokrewne?", "Wyrazy, które mają wspólną część i są związane znaczeniem."), ("Jak pomagają w pisowni?", "Pokazują wymianę głosek, np. morze – morski, więc piszemy rz.")],
          lambda K: S5(K, [("Rodziny wyrazów", FAM, "Który wyraz należy do grupy: {g}?", "Który wyraz NIE należy do grupy: {g}?"),
                           ("Wyraz pokrewny", FAM_P, "Który wyraz jest pokrewny z wyrazem „{k}”?", "Z którym wyrazem jest pokrewny wyraz „{v}”?", dict(fe="„{k}” i „{v}” to wyrazy pokrewne")),
                           ("Wyraz nie z tej rodziny", [(K.F(fam_odd), 20)])],
                       ["Las i leśniczy to wyrazy pokrewne.", "Wyrazy pokrewne mają wspólną część.", "Rybak i ryba należą do jednej rodziny.",
                        "Szkoła i szkło nie są wyrazami pokrewnymi.", "Wyrazy pokrewne pomagają sprawdzić pisownię.", "Przedszkole jest pokrewne ze szkołą."],
                       [("Las i łasica to wyrazy pokrewne.", "Brzmią podobnie, ale nie są pokrewne."), ("Wyrazy pokrewne mają przeciwne znaczenie.", "Mają wspólną część i związane znaczenie."),
                        ("Dom i dąb należą do jednej rodziny.", "Nie są pokrewne."), ("Rybak nie jest pokrewny z rybą.", "Rybak i ryba to wyrazy pokrewne."),
                        ("Szkło jest pokrewne ze szkołą.", "To tylko podobne brzmienie."), ("Wyrazy pokrewne nie pomagają w pisowni.", "Pomagają, np. morze – morski.")],
                       "wyrazach pokrewnych")),
        I("J", "czasy-czasownika", "Czas przeszły, teraźniejszy i przyszły", "Czasy czasownika",
          "Rozpoznaje czasowniki w czasie przeszłym, teraźniejszym i przyszłym i używa ich poprawnie.",
          "czas przeszły, teraźniejszy i przyszły, formy czasowników",
          "Wczoraj – przeszły, dziś – teraźniejszy, jutro – przyszły.", "Czasownik mówi nam, kiedy coś się dzieje.",
          ["Czas przeszły mówi o tym, co już było: czytałem, biegła, grali.",
           "Czas teraźniejszy mówi o tym, co dzieje się teraz: czytam, biegnie, grają.",
           "Czas przyszły mówi o tym, co będzie: będę czytać, pobiegnie, zagrają. Pomagają wyrazy: wczoraj, teraz, jutro."],
          [("W jakim czasie jest czasownik rysowałem?", ["To już się wydarzyło.", "Końcówka -łem."], "czas przeszły"),
           ("Uzupełnij: Jutro ja ___ (pisać).", ["Jutro – czas przyszły."], "będę pisać")],
          [("Wczoraj czytam książkę.", "Wczoraj czytałem książkę."), ("Jutro grałem w piłkę.", "Jutro będę grać w piłkę.")],
          [("Jak rozpoznać czas przeszły?", "Często ma -ł-: czytał, grała, biegli."), ("Jak tworzymy czas przyszły?", "Z wyrazem będę, będziesz…: będę czytać albo inną formą: napiszę, zagramy.")],
          lambda K: S5(K, [("W jakim czasie?", [(K.F(tense_q), 20)]),
                           ("Znajdź czasownik w danym czasie", [(K.F(tense_pick), 20)]),
                           ("Uzupełnij zdanie", [(K.F(tense_gap), 20)])],
                       ["Czasownik czytałam jest w czasie przeszłym.", "Czasownik będę grać jest w czasie przyszłym.", "Czasownik śpiewamy jest w czasie teraźniejszym.",
                        "Wyraz wczoraj pasuje do czasu przeszłego.", "Wyraz jutro pasuje do czasu przyszłego.", "Czas przeszły mówi o tym, co już się wydarzyło."],
                       [("Czasownik czytam jest w czasie przeszłym.", "To czas teraźniejszy."), ("Wyraz jutro pasuje do czasu przeszłego.", "Pasuje do czasu przyszłego."),
                        ("Czasownik grali jest w czasie przyszłym.", "To czas przeszły."), ("Czas przyszły mówi o tym, co było.", "Mówi o tym, co będzie."),
                        ("Czasownik narysuję jest w czasie teraźniejszym.", "To czas przyszły."), ("Wczoraj zjem obiad – to poprawne zdanie.", "Poprawnie: Wczoraj zjadłem obiad.")],
                       "czasach czasownika")),
        I("P", "list-zaproszenie-i-ogloszenie", "List, zaproszenie i ogłoszenie", "List i zaproszenie",
          "Pisze list, zaproszenie, ogłoszenie i życzenia; zna ich elementy.",
          "części listu, informacje w zaproszeniu, rodzaje krótkich tekstów",
          "Zaproszenie mówi: kto, kogo, na co, kiedy i gdzie.", "List ma datę, zwrot do adresata, treść, pozdrowienia i podpis.",
          ["List zaczynamy od miejscowości i daty, potem piszemy zwrot do adresata, treść, pozdrowienia i podpis.",
           "Zaproszenie musi mówić: kto zaprasza, kogo, na co, kiedy i gdzie.",
           "Ogłoszenie podaje krótką informację dla wielu osób. Życzenia wyrażają dobre myśli z jakiejś okazji.",
           "W listach i zaproszeniach zwroty do adresata piszemy wielką literą: Ciebie, Ty."],
          [("Co jest w zaproszeniu: Zapraszam Cię na urodziny w sobotę o 16:00 do mojego domu?", ["na co – na urodziny", "kiedy – w sobotę o 16:00", "gdzie – w moim domu"], "kogo, na co, kiedy i gdzie"),
           ("Od czego zaczynamy list?", ["Na górze, po prawej stronie."], "od miejscowości i daty")],
          [("droga babciu!", "Droga Babciu!"), ("Zaproszenie bez daty i godziny", "Zaproszenie z datą i godziną")],
          [("Co musi zawierać zaproszenie?", "Kto zaprasza, kogo, na co, kiedy i gdzie."), ("Gdzie piszemy datę w liście?", "Na górze, zwykle po prawej stronie, razem z nazwą miejscowości.")],
          lambda K: S5(K, [("Części listu", LETTER, "Co jest przykładem tej części listu: {k}?", "Jak nazywa się ta część listu: „{v}”?", dict(fe="{k}: „{v}”")),
                           ("Rodzaj tekstu", [(K.F(text_name), 10), (K.F(text_kind), 10)]),
                           ("Informacje w zaproszeniu", INVITE, "Co w zaproszeniu odpowiada na pytanie: {k}?", "Na jakie pytanie odpowiada fragment zaproszenia: „{v}”?", dict(fe="{k} – „{v}”"))],
                       ["List kończymy podpisem.", "Zaproszenie mówi, kiedy i gdzie odbędzie się uroczystość.", "Zwrot Droga Babciu! piszemy wielką literą.",
                        "Ogłoszenie podaje informację wielu osobom.", "Datę w liście piszemy na górze.", "Życzenia składamy z jakiejś okazji."],
                       [("List zaczynamy od podpisu.", "Podpis jest na końcu listu."), ("Zaproszenie nie musi mówić, gdzie jest impreza.", "Musi podać miejsce."),
                        ("Zwrot do adresata piszemy małą literą.", "Piszemy go wielką literą."), ("Ogłoszenie piszemy tylko do jednej osoby.", "Ogłoszenie jest dla wielu osób."),
                        ("W liście nie piszemy daty.", "Na górze listu piszemy miejscowość i datę."), ("Życzenia to tekst, w którym coś sprzedajemy.", "W życzeniach wyrażamy dobre myśli.")],
                       "listach i zaproszeniach")),
    ]
