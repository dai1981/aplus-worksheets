# -*- coding: utf-8 -*-
"""Polska / Informatyka, klasa 4 i klasa 5 (podstawa programowa, II etap edukacyjny, klasy IV–VIII).
Programowanie w Scratchu (bloki zapisane tekstem), praca z edytorem grafiki, edytorem tekstu i prezentacjami, bezpieczeństwo i prawo."""
from pl_inf import I
import pl_inf_gen as D
from fr_inf_gen import code

VQ = "Co oznacza pojęcie „{k}”?"
VB = "Które pojęcie pasuje do opisu: {v}?"
NB = " "
FLAG = "kiedy kliknięto zieloną flagę"


def blk(lines):
    """bloki Scratcha: wcięcie dwiema spacjami → NB"""
    return code(lines)


# ------------------------------------------------------------------ generatory (Scratch)
def s_x(R):
    a, n, d, e = R.choice([0, 10, -20, 50, 100, -50]), R.randint(2, 6), R.choice([5, 10, 15, 20, -10]), R.choice([0, 0, 10, -5])
    lines = [FLAG, "ustaw x na %d" % a, "powtórz %d razy" % n, "  zmień x o %d" % d]
    if e:
        lines.append("zmień x o %d" % e)
    v = a + n * d + e
    return D.sq("Duszek wykonuje skrypt:" + blk(lines) + "Ile wynosi <b>x</b> na końcu?", D._f(v, 0),
                [D._f(a + d + e, 0), D._f(n * d + e, 0), D._f(a + n * d, 0) if e else D._f(a + (n + 1) * d, 0), D._f(a + n + d + e, 0)],
                "Blok w pętli wykonuje się %d razy: %d + %d × %d%s = %s." % (n, a, n, d, (" + %d" % e) if e > 0 else ((" − %d" % -e) if e else ""), D._f(v, 0)))


def s_nested(R):
    n, m = R.randint(2, 5), R.randint(2, 5)
    lines = [FLAG, "powtórz %d razy" % n, "  powtórz %d razy" % m, "    zagraj dźwięk Miau", "  czekaj 1 sekund"]
    k = R.choice(["miau", "czekaj"])
    v = n * m if k == "miau" else n
    return D.sq("Spójrz na skrypt:" + blk(lines) + ("Ile razy kot zagra dźwięk <b>Miau</b>?" if k == "miau" else "Ile razy wykona się blok <b>czekaj 1 sekund</b>?"), str(v),
                [str(n + m), str(n), str(m), str(n * m + 1)] if k == "miau" else [str(n * m), str(m), str(n + 1), str(1)],
                "Pętla wewnętrzna wykonuje się w całości przy każdym obrocie pętli zewnętrznej. %s" % ("%d × %d = %d." % (n, m, v) if k == "miau" else "Blok czekaj jest tylko w pętli zewnętrznej: %d razy." % n))


SHAPES = [(3, 120, "trójkąt"), (4, 90, "kwadrat"), (5, 72, "pięciokąt foremny"), (6, 60, "sześciokąt foremny"), (8, 45, "ośmiokąt foremny"), (10, 36, "dziesięciokąt foremny")]


def s_shape(R):
    n, a, f = R.choice(SHAPES)
    L = R.choice([50, 60, 80, 100])
    if R.random() < 0.5:
        lines = [FLAG, "pisak opuść", "powtórz %d razy" % n, "  przesuń o %d kroków" % L, "  obróć się w prawo o %d stopni" % a]
        return D.sq("Co narysuje duszek?" + blk(lines), f, [x for _, _, x in SHAPES if x != f] + ["okrąg"],
                    "Duszek %d razy rysuje bok i obraca się o %d°. Razem obraca się o %d × %d = 360°, więc rysuje %s." % (n, a, n, a, f))
    return D.sq("Chcesz narysować <b>%s</b> pętlą „powtórz %d razy: przesuń o %d kroków, obróć się w prawo o ? stopni”. Jaki kąt wpisać?" % (f, n, L), str(a),
                [str(180 - a) if 180 - a != a else "45", str(360), str(a // 2) if a != 90 else "60", str(a * 2) if a * 2 <= 180 else "30"],
                "Po narysowaniu figury duszek musi obrócić się razem o 360°: 360 : %d = %d." % (n, a))


def s_var(R):
    a, n, d = R.choice([0, 0, 5, 10, 100]), R.randint(2, 8), R.choice([1, 2, 3, 5, 10, -1, -5])
    name = R.choice(["punkty", "licznik", "monety", "życia"])
    lines = [FLAG, "ustaw %s na %d" % (name, a), "powtórz %d razy" % n, "  zmień %s o %d" % (name, d)]
    v = a + n * d
    return D.sq("Spójrz na skrypt:" + blk(lines) + "Jaką wartość ma zmienna <b>%s</b> na końcu?" % name, D._f(v, 0),
                [D._f(a + d, 0), D._f(n * d, 0) if a else D._f(v + d, 0), D._f(a + n + d, 0), D._f(a * n * d if a else d, 0)],
                "Na początku %s = %d. Pętla %d razy zmienia ją o %d: %d + %d × %d = %s." % (name, a, n, d, a, n, d, D._f(v, 0)))


def s_if(R):
    v, k = R.randint(1, 30), R.randint(5, 25)
    op = R.choice([">", "<", "="])
    ok = {">": v > k, "<": v < k, "=": v == k}[op]
    if op == "=" and R.random() < 0.6:
        v = k
        ok = True
    yes, no = R.choice([("Brawo!", "Spróbuj jeszcze raz"), ("Wygrałeś!", "Przegrałeś"), ("Duża liczba", "Mała liczba"), ("Tak", "Nie")])
    lines = [FLAG, "ustaw liczba na %d" % v, "jeżeli liczba %s %d to" % (op, k), "  powiedz %s" % yes, "w przeciwnym razie", "  powiedz %s" % no]
    a = yes if ok else no
    return D.sq("Co powie duszek?" + blk(lines), a, [no if ok else yes, "nic nie powie", "powie oba napisy"],
                "liczba = %d, warunek „%d %s %d” jest %s, więc wykonuje się gałąź „%s”." % (v, v, op, k, "prawdziwy" if ok else "fałszywy", "jeżeli" if ok else "w przeciwnym razie"))


def s_order(R):
    tasks = [("umyć zęby", ["nałożyć pastę na szczoteczkę", "szczotkować zęby", "wypłukać usta", "odłożyć szczoteczkę"]),
             ("zrobić kanapkę", ["wziąć kromkę chleba", "posmarować masłem", "położyć ser", "przykryć drugą kromką"]),
             ("wysłać e-mail", ["wpisać adres odbiorcy", "wpisać temat", "napisać treść", "kliknąć Wyślij"]),
             ("zapisać plik w nowym folderze", ["utworzyć folder", "nazwać folder", "otworzyć folder", "zapisać w nim plik"]),
             ("zasadzić roślinę", ["nasypać ziemię do doniczki", "zrobić dołek", "włożyć nasiono", "podlać ziemię"]),
             ("narysować kwadrat w Scratchu", ["opuścić pisak", "przesunąć o 100 kroków", "obrócić się o 90°", "powtórzyć to jeszcze 3 razy"]),
             ("wydrukować dokument", ["otworzyć dokument", "wybrać Plik → Drukuj", "sprawdzić liczbę kopii", "kliknąć Drukuj"]),
             ("zalogować się do konta", ["otworzyć stronę logowania", "wpisać login", "wpisać hasło", "kliknąć Zaloguj"])]
    t, steps = R.choice(tasks)
    k = R.randrange(4)
    pos = ["pierwszy", "drugi", "trzeci", "ostatni"][k]
    return D.sq("Algorytm: <b>%s</b>. Który krok jest <b>%s</b>?" % (t, pos), steps[k], [s for s in steps if s != steps[k]],
                "Kolejność: %s." % " → ".join(steps))


# ------------------------------------------------------------------ tabele
SCR = [("duszek", "postać lub obiekt, który wykonuje skrypt w Scratchu"), ("scena", "tło, na którym poruszają się duszki"), ("skrypt", "bloki połączone w całość, które wykonuje duszek"),
       ("kostium", "wygląd duszka; duszek może mieć kilka kostiumów"), ("blok", "jedno polecenie w Scratchu, które przeciąga się myszką"),
       ("zdarzenie", "coś, co uruchamia skrypt, na przykład kliknięcie zielonej flagi"), ("pętla", "blok, który powtarza polecenia, na przykład ‘powtórz 10 razy’"),
       ("pisak", "rozszerzenie, którym duszek rysuje linię, gdy się przesuwa"), ("współrzędna x", "położenie duszka w poziomie, od lewej do prawej"),
       ("współrzędna y", "położenie duszka w pionie, od dołu do góry"), ("zielona flaga", "przycisk, który uruchamia program"), ("czerwony znak stop", "przycisk, który zatrzymuje program")]
SCR_G = {"bloki ruchu": ["przesuń o 10 kroków", "obróć się w prawo o 15 stopni", "ustaw x na 0", "zmień y o 10", "idź do losowej pozycji"],
         "bloki wyglądu": ["powiedz Cześć!", "następny kostium", "zmień rozmiar o 10", "ukryj", "pokaż"],
         "bloki zdarzeń": ["kiedy kliknięto zieloną flagę", "kiedy klawisz spacja naciśnięty", "kiedy duszek kliknięty", "nadaj komunikat"],
         "bloki dźwięku": ["zagraj dźwięk Miau", "zatrzymaj wszystkie dźwięki", "zmień głośność o 10", "ustaw głośność na 100"]}
SCR_TF = (["Skrypt w Scratchu można uruchomić zieloną flagą.", "Duszek może mieć kilka kostiumów.", "Blok ‘powtórz 4 razy’ jest pętlą.",
           "Środek sceny ma współrzędne (0, 0).", "Duszek rysuje linię, gdy pisak jest opuszczony.", "Kolejność bloków w skrypcie ma znaczenie."],
          [("Scena to postać w Scratchu.", "Scena to tło; postać to duszek."), ("Współrzędna x mówi, jak wysoko jest duszek.", "Wysokość to y; x to położenie w poziomie."),
           ("Blok ‘ukryj’ to blok ruchu.", "To blok wyglądu."), ("Kolejność bloków nie ma znaczenia.", "Duszek wykonuje bloki po kolei, od góry.")])

PNT = [("ołówek", "narzędzie do rysowania cienkiej linii odręcznie"), ("gumka", "narzędzie do wymazywania fragmentu rysunku"),
       ("wypełnienie", "narzędzie, które wypełnia zamknięty obszar jednym kolorem"), ("zaznaczenie", "narzędzie do wybrania fragmentu rysunku, aby go przesunąć lub skopiować"),
       ("pipeta", "narzędzie, które pobiera kolor z rysunku"), ("tekst", "narzędzie do wpisania napisu na rysunku"), ("lupa", "narzędzie do powiększenia widoku rysunku"),
       ("kształty", "gotowe figury, na przykład prostokąt, elipsa i strzałka"), ("pędzel", "narzędzie do malowania grubszą linią"), ("kolor 1", "kolor pierwszoplanowy, którym rysujesz lewym przyciskiem myszy")]
PNT_G = {"formaty grafiki": ["PNG", "JPG", "BMP", "GIF"], "formaty dokumentów tekstowych": ["DOCX", "ODT", "PDF", "TXT"], "formaty dźwięku": ["MP3", "WAV", "OGG", "FLAC"]}
PNT_TF = (["Narzędzie wypełnienie zmienia kolor zamkniętego obszaru.", "Kombinacja Ctrl+Z cofa ostatnią czynność.", "Rysunek można zapisać jako plik PNG.",
           "Z kółka i prostokątów można złożyć rysunek domu.", "Zaznaczony fragment rysunku można skopiować i wkleić.", "Pipeta pobiera kolor z rysunku."],
          [("Gumka służy do rysowania linii.", "Gumka wymazuje; do rysowania służy ołówek lub pędzel."), ("Wypełnienie działa tylko na otwartym obszarze.", "Wypełnienie działa w zamkniętym obszarze; inaczej kolor ‘wycieknie’."),
           ("Lupa zmienia rozmiar rysunku na stałe.", "Lupa tylko powiększa widok."), ("PNG to format dźwięku.", "PNG to format grafiki.")])

TXT = [("Ctrl+C", "kopiuj"), ("Ctrl+V", "wklej"), ("Ctrl+X", "wytnij"), ("Ctrl+Z", "cofnij"), ("Ctrl+S", "zapisz"), ("Ctrl+B", "pogrubienie"),
       ("Ctrl+I", "kursywa"), ("Ctrl+U", "podkreślenie"), ("Ctrl+P", "drukuj"), ("Ctrl+A", "zaznacz wszystko"), ("Shift", "wielka litera przy pisaniu"), ("Enter", "nowy akapit")]
TXT_P = [("akapit", "fragment tekstu zakończony klawiszem Enter"), ("wyrównanie do środka", "tekst ułożony równo na środku wiersza"),
         ("wyjustowanie", "tekst równy z lewej i z prawej strony"), ("kursor tekstowy", "migająca kreska, w miejscu której pojawi się wpisywany znak"),
         ("czcionka", "krój liter, na przykład Arial lub Times New Roman"), ("rozmiar czcionki", "wielkość liter mierzona w punktach"),
         ("nagłówek", "tytuł rozdziału wyróżniony stylem"), ("wypunktowanie", "lista z kropkami na początku każdego punktu"), ("numerowanie", "lista z kolejnymi numerami"),
         ("interlinia", "odstęp między wierszami tekstu"), ("sprawdzanie pisowni", "funkcja, która podkreśla błędy w słowach")]
TXT_TF = (["Ctrl+C kopiuje zaznaczony tekst.", "Akapit kończy się klawiszem Enter.", "Tytuł można wyróżnić pogrubieniem.", "Ctrl+Z cofa ostatnią zmianę.",
           "Listę zakupów najlepiej zapisać z wypunktowaniem.", "Przed kopiowaniem trzeba zaznaczyć tekst."],
          [("Spacjami najlepiej wyrównać tekst do środka.", "Do tego służy przycisk wyrównania do środka."), ("Ctrl+V usuwa tekst.", "Ctrl+V wkleja tekst."),
           ("Enter wstawia spację.", "Enter zaczyna nowy akapit."), ("Kursywa to litery pogrubione.", "Kursywa to litery pochylone.")])

BEZ = [("hasło", "tajny ciąg znaków, którym chronisz konto"), ("login", "nazwa użytkownika podawana przy logowaniu"), ("netykieta", "zasady dobrego zachowania w internecie"),
       ("cyberprzemoc", "dokuczanie, ośmieszanie lub straszenie kogoś przez internet"), ("wirus komputerowy", "szkodliwy program, który może uszkodzić pliki"),
       ("program antywirusowy", "program, który wykrywa i usuwa szkodliwe programy"), ("spam", "niechciane wiadomości wysyłane do wielu osób"),
       ("dane osobowe", "informacje o tobie, takie jak imię, nazwisko i adres"), ("ergonomia", "zasady wygodnej i zdrowej pracy przy komputerze"),
       ("wylogowanie", "zakończenie pracy z kontem, aby nikt inny z niego nie korzystał")]
BEZ_G = {"zasady bezpiecznej pracy": ["siedzieć prosto przy biurku", "robić przerwy co 30–45 minut", "nie podawać hasła kolegom", "wylogować się na wspólnym komputerze",
                                     "powiedzieć dorosłemu o dziwnej wiadomości"],
         "zachowania ryzykowne": ["podać adres domowy w grze", "otworzyć załącznik od nieznajomego", "spotkać się z kimś poznanym w sieci bez rodziców",
                                  "używać hasła 123456", "pić sok przy klawiaturze"]}
BEZ_TF = (["Hasła nie podaje się nawet najlepszemu koledze.", "Monitor powinien stać mniej więcej na wysokości oczu.", "O cyberprzemocy trzeba powiedzieć dorosłemu.",
           "Na wspólnym komputerze trzeba się wylogować.", "Dobre hasło ma litery, cyfry i znaki specjalne.", "Przy komputerze warto robić przerwy."],
          [("Adres domowy można podać każdemu w grze online.", "Danych osobowych nie podaje się nieznajomym."), ("Hasło 123456 jest bezpieczne.", "Jest bardzo łatwe do odgadnięcia."),
           ("Załącznik od nieznajomego warto od razu otworzyć.", "Może zawierać wirusa."), ("Można grać bez przerwy przez wiele godzin.", "Długie siedzenie męczy oczy i plecy.")])

NET = [("przeglądarka internetowa", "program do oglądania stron, na przykład Firefox lub Chrome"), ("wyszukiwarka", "usługa do szukania stron po słowach kluczowych"),
       ("adres strony (URL)", "zapis, pod którym znajduje się strona, na przykład https://www.gov.pl"), ("link", "odnośnik, który po kliknięciu przenosi na inną stronę"),
       ("słowa kluczowe", "najważniejsze słowa wpisane do wyszukiwarki"), ("zakładka", "zapamiętany adres ulubionej strony w przeglądarce"),
       ("pobieranie", "kopiowanie pliku z internetu na komputer"), ("historia przeglądania", "lista stron, które były otwierane w przeglądarce"),
       ("encyklopedia internetowa", "strona z hasłami opisującymi różne tematy"), ("https", "początek adresu strony z bezpiecznym, szyfrowanym połączeniem")]
NET_TF = (["Wyszukiwarka pomaga znaleźć strony po słowach kluczowych.", "Informacje z internetu warto sprawdzić w kilku źródłach.", "Link przenosi na inną stronę.",
           "Ulubione strony można zapisać w zakładkach.", "Dokładniejsze słowa kluczowe dają lepsze wyniki.", "Przeglądarka to program do oglądania stron."],
          [("Wszystko, co jest w internecie, jest prawdą.", "Informacje trzeba sprawdzać."), ("Wyszukiwarka i przeglądarka to to samo.", "Przeglądarka otwiera strony, a wyszukiwarka je wyszukuje."),
           ("Zakładka usuwa stronę z internetu.", "Zakładka tylko zapamiętuje adres."), ("Słowa kluczowe powinny być jak najdłuższym zdaniem.", "Lepsze są krótkie, dokładne słowa.")])

PRE = [("slajd", "jedna strona prezentacji"), ("przejście", "efekt pokazywany przy zmianie slajdu na następny"), ("animacja", "ruch elementu na slajdzie, na przykład wlatujący tytuł"),
       ("układ slajdu", "rozmieszczenie miejsc na tytuł, tekst i obrazy"), ("pokaz slajdów", "wyświetlanie prezentacji na pełnym ekranie"), ("motyw", "gotowy zestaw kolorów i czcionek dla całej prezentacji"),
       ("notatki prelegenta", "uwagi dla osoby, która przedstawia prezentację; widzowie ich nie widzą"), ("slajd tytułowy", "pierwszy slajd z tematem i autorem"),
       ("hiperłącze", "odnośnik w prezentacji do strony internetowej lub innego slajdu"), ("źródło", "informacja, skąd pochodzą tekst lub obraz")]
PRE_TF = (["Na slajdzie lepiej umieścić krótkie hasła niż długi tekst.", "Pierwszy slajd zwykle zawiera temat i autora.", "Na końcu prezentacji warto podać źródła obrazów.",
           "Klawisz F5 często uruchamia pokaz slajdów.", "Zbyt wiele animacji rozprasza widzów.", "Czcionka na slajdzie powinna być duża i czytelna."],
          [("Im więcej tekstu na slajdzie, tym lepsza prezentacja.", "Lepiej użyć krótkich haseł."), ("Widzowie widzą notatki prelegenta.", "Notatki widzi tylko osoba prezentująca."),
           ("Obrazy z internetu zawsze można wziąć bez podania źródła.", "Trzeba podać źródło i sprawdzić licencję."), ("Przejście to ruch tytułu na slajdzie.", "To animacja; przejście dotyczy zmiany slajdu.")])

PRAW = [("prawo autorskie", "prawo, które chroni twórcę i jego utwór"), ("utwór", "dzieło twórcy, na przykład książka, zdjęcie, piosenka lub program"),
        ("licencja", "zgoda twórcy na korzystanie z utworu na określonych zasadach"), ("plagiat", "podpisanie się pod cudzą pracą jak pod własną"),
        ("cytat", "fragment cudzego tekstu podany z autorem i źródłem"), ("domena publiczna", "utwory, z których każdy może korzystać bez ograniczeń"),
        ("licencja Creative Commons", "licencja, która mówi, jak wolno korzystać z utworu, na przykład z podaniem autora"), ("dozwolony użytek", "prawo do korzystania z utworu na przykład w szkole lub w domu"),
        ("pirat komputerowy", "osoba, która nielegalnie kopiuje i rozpowszechnia programy lub filmy"), ("autor", "osoba, która stworzyła utwór")]
PRAW_TF = (["Plagiat jest nieuczciwy i niezgodny z prawem.", "Pod cytatem podaje się autora i źródło.", "Z utworów z domeny publicznej może korzystać każdy.",
            "Licencja mówi, jak wolno korzystać z utworu.", "Program komputerowy też jest utworem.", "Nielegalne kopiowanie filmów jest piractwem."],
           [("Wszystko, co jest w internecie, można używać bez pytania.", "Większość utworów chroni prawo autorskie."), ("Zmiana kilku słów robi z cudzego tekstu twój.", "To nadal plagiat."),
            ("Licencja Creative Commons zabrania korzystania z utworu.", "Pozwala korzystać na określonych zasadach."), ("Autorem zdjęcia jest osoba, która je pobrała.", "Autorem jest osoba, która je zrobiła.")])


def UNITS(grade):
    if grade == "klasa-4":
        return [
            I("V", "bezpieczna-praca-z-komputerem", "Bezpieczna praca z komputerem", "Bezpieczna praca",
              "Uczeń przestrzega zasad bezpiecznej i higienicznej pracy przy komputerze, dba o swoje hasło i dane osobowe oraz wie, do kogo zwrócić się po pomoc.",
              "zasady pracy w pracowni, ergonomia, hasła, dane osobowe i netykieta",
              "Siedź prosto, rób przerwy, chroń hasło", "Bezpieczna praca to zdrowe oczy i plecy oraz bezpieczne konto.",
              ["Siedź prosto, a monitor ustaw na wysokości oczu. Co 30–45 minut zrób przerwę.",
               "<b>Hasła</b> nie podajesz nikomu oprócz rodziców. Dobre hasło jest długie i ma litery, cyfry oraz znaki.",
               "Nie podawaj w sieci adresu ani numeru telefonu. O dziwnych wiadomościach powiedz dorosłemu."],
              [("Kolega prosi o twoje hasło do gry. Co robisz?", ["Hasło jest tajne.", "Mogę powiedzieć tylko rodzicom."], "nie podaję hasła")],
              [("Myślenie, że łatwe hasło jest wygodne i bezpieczne.", "Łatwe hasło łatwo odgadnąć."), ("Granie bez przerwy.", "Przerwy chronią oczy i kręgosłup.")],
              [("Jak długo można pracować przy komputerze?", "Najlepiej robić krótką przerwę co 30–45 minut."), ("Co zrobić, gdy ktoś w sieci jest niemiły?", "Nie odpowiadać, zrobić zrzut ekranu i powiedzieć dorosłemu.")],
              lambda K: [("Pojęcia", [(K.P(BEZ, VQ, VB), 20)]), ("Bezpiecznie czy ryzykownie?", [(K.G(BEZ_G), 20)]), ("Dobre hasło", [(K.F(D.haslo), 20)]),
                         ("Prawda czy fałsz?", [(K.TF(*BEZ_TF, topic="bezpiecznej pracy"), 10), (K.TF(*BEZ_TF, topic="hasłach i danych osobowych"), 10)]),
                         ("Ćwiczenia mieszane", [(K.P(BEZ, VQ, VB), 7), (K.G(BEZ_G), 7), (K.F(D.haslo), 6)])]),
            I("III", "rysowanie-w-edytorze-grafiki", "Rysowanie w edytorze grafiki", "Edytor grafiki",
              "Uczeń tworzy rysunki w edytorze grafiki, korzysta z narzędzi ołówek, wypełnienie, kształty, zaznaczenie i tekst oraz zapisuje rysunek w pliku.",
              "narzędzia edytora grafiki, kopiowanie fragmentów rysunku i formaty plików",
              "Każde narzędzie ma swoje zadanie", "Ołówek rysuje, gumka wymazuje, wypełnienie koloruje zamknięty obszar.",
              ["Edytor grafiki, na przykład Paint, ma <b>narzędzia</b>: ołówek, pędzel, gumkę, wypełnienie, kształty i tekst.",
               "Fragment rysunku <b>zaznaczasz</b>, a potem kopiujesz (Ctrl+C) i wklejasz (Ctrl+V).",
               "Rysunek zapisujesz w pliku, na przykład w formacie PNG lub JPG."],
              [("Chcesz pokolorować dach domu na czerwono. Którego narzędzia użyjesz?", ["Dach to zamknięty obszar."], "wypełnienia")],
              [("Używanie wypełnienia, gdy kontur nie jest zamknięty.", "Kolor ‘wycieknie’ na cały rysunek; najpierw zamknij kontur."), ("Rysowanie każdego okna od nowa.", "Narysuj jedno, zaznacz je i skopiuj.")],
              [("Czym różni się PNG od JPG?", "Oba to formaty grafiki; PNG lepiej zapisuje rysunki z ostrymi krawędziami, a JPG zdjęcia."), ("Jak cofnąć błąd?", "Kombinacją Ctrl+Z.")],
              lambda K: [("Narzędzia", [(K.P(PNT, "Do czego służy narzędzie „{k}”?", "Które narzędzie: {v}?"), 20)]), ("Formaty plików", [(K.G(PNT_G), 20)]),
                         ("Skróty klawiszowe", [(K.P(TXT, "Co robi skrót {k}?", "Jaki skrót: {v}?"), 20)]),
                         ("Prawda czy fałsz?", [(K.TF(*PNT_TF, topic="edytorze grafiki"), 10), (K.TF(*PNT_TF, topic="rysowaniu na komputerze"), 10)]),
                         ("Ćwiczenia mieszane", [(K.P(PNT, "Do czego służy narzędzie „{k}”?", "Które narzędzie: {v}?"), 10), (K.G(PNT_G), 10)])]),
            I("III", "pisanie-w-edytorze-tekstu", "Pisanie w edytorze tekstu", "Edytor tekstu",
              "Uczeń pisze i formatuje tekst w edytorze: zmienia czcionkę, wyróżnia tekst, wyrównuje akapity, tworzy listy i korzysta ze skrótów klawiszowych.",
              "akapity, czcionka, pogrubienie, kursywa, wyrównanie, listy i skróty klawiszowe",
              "Najpierw zaznacz, potem formatuj", "Zaznacz tekst, a dopiero potem zmień czcionkę, kolor lub wyrównanie.",
              ["Tekst piszesz w <b>akapitach</b>; nowy akapit zaczynasz klawiszem Enter.",
               "Aby zmienić wygląd tekstu, najpierw go <b>zaznacz</b>. Potem wybierz pogrubienie, kursywę, czcionkę lub kolor.",
               "Przydatne skróty: Ctrl+C kopiuj, Ctrl+V wklej, Ctrl+Z cofnij, Ctrl+S zapisz."],
              [("Jak pogrubić tytuł?", ["Zaznacz tytuł.", "Naciśnij Ctrl+B albo przycisk B."], "zaznaczyć i nacisnąć Ctrl+B")],
              [("Wyrównywanie tekstu spacjami.", "Używaj przycisków wyrównania."), ("Pisanie wielkich liter z włączonym Caps Lockiem przez cały tekst.", "Wielką literę na początku zdania piszesz z Shiftem.")],
              [("Co to jest akapit?", "Fragment tekstu zakończony klawiszem Enter."), ("Czym różni się wycinanie od kopiowania?", "Wycinanie usuwa tekst z miejsca, kopiowanie go zostawia.")],
              lambda K: [("Skróty klawiszowe", [(K.P(TXT, "Co robi skrót {k}?", "Jaki skrót: {v}?"), 20)]), ("Pojęcia", [(K.P(TXT_P, VQ, VB), 20)]),
                         ("Kolejność czynności", [(K.F(s_order), 20)]),
                         ("Prawda czy fałsz?", [(K.TF(*TXT_TF, topic="edytorze tekstu"), 10), (K.TF(*TXT_TF, topic="formatowaniu tekstu"), 10)]),
                         ("Ćwiczenia mieszane", [(K.P(TXT, "Co robi skrót {k}?", "Jaki skrót: {v}?"), 10), (K.P(TXT_P, VQ, VB), 10)])]),
            I("I", "algorytmy-na-co-dzien", "Algorytmy na co dzień", "Algorytmy",
              "Uczeń układa w odpowiedniej kolejności kroki algorytmu z życia codziennego i steruje robotem na planszy za pomocą poleceń.",
              "kolejność kroków, algorytmy z życia, polecenia dla robota i kierunki",
              "Algorytm to kroki po kolei", "Każdy krok musi być jasny, a kolejność ma znaczenie.",
              ["<b>Algorytm</b> to plan działania: ciąg jasnych kroków wykonywanych po kolei.",
               "Przepis na kanapkę czy instrukcja mycia zębów to algorytmy z życia codziennego.",
               "Robot na planszy rozumie polecenia ‘naprzód’, ‘w prawo’ i ‘w lewo’. Obrót zmienia kierunek, a nie miejsce."],
              [("Robot patrzy na północ. Polecenia: w prawo, naprzód. Gdzie patrzy i gdzie stoi?", ["‘w prawo’: patrzy na wschód.", "‘naprzód’: przesuwa się o jedno pole na wschód."], "stoi w (1, 0), patrzy na wschód")],
              [("Zamiana kolejności kroków.", "Najpierw nałóż pastę, potem szczotkuj."), ("Myślenie, że obrót przesuwa robota.", "Obrót tylko zmienia kierunek.")],
              [("Czy przepis kulinarny to algorytm?", "Tak, to ciąg kroków prowadzących do celu."), ("Czy jeden problem ma tylko jeden algorytm?", "Nie, często są różne drogi do celu.")],
              lambda K: [("Kolejność kroków", [(K.F(s_order), 20)]), ("Robot na planszy", [(K.F(D.robot), 20)]), ("Pojęcia", [(K.P(SCR[:6] + SCR[6:8], VQ, VB), 20)]),
                         ("Prawda czy fałsz?", [(K.TF(*SCR_TF, topic="algorytmach w Scratchu"), 10), (K.TF(*SCR_TF, topic="duszkach i skryptach"), 10)]),
                         ("Ćwiczenia mieszane", [(K.F(s_order), 7), (K.F(D.robot), 7), (K.P(SCR, VQ, VB), 6)])]),
            I("II", "pierwsze-kroki-w-scratchu", "Pierwsze kroki w Scratchu", "Scratch",
              "Uczeń tworzy proste skrypty w Scratchu: uruchamia je zieloną flagą, porusza duszkiem, zmienia jego wygląd i rysuje figury pisakiem.",
              "duszek, scena, bloki ruchu i wyglądu, współrzędne x i y, rysowanie figur pętlą",
              "Skrypt to bloki połączone w całość", "Duszek wykonuje bloki po kolei, od góry do dołu.",
              ["Program w Scratchu składa się z <b>bloków</b>, które łączysz w <b>skrypt</b>. Skrypt zwykle zaczyna się blokiem ‘kiedy kliknięto zieloną flagę’.",
               "Położenie duszka opisują <b>współrzędne</b>: x w poziomie, y w pionie. Środek sceny to (0, 0).",
               "Blok <b>powtórz</b> to pętla. Kwadrat narysujesz pętlą ‘powtórz 4 razy: przesuń o 100 kroków, obróć się o 90 stopni’."],
              [("Duszek ma x = 0. Skrypt: powtórz 3 razy, zmień x o 10. Ile wynosi x?", ["Pętla wykona się 3 razy.", "0 + 3 × 10 = 30."], "30")],
              [("Zapominanie o bloku ‘kiedy kliknięto zieloną flagę’.", "Bez zdarzenia skrypt sam się nie uruchomi."), ("Obrót o 360° przy rysowaniu kwadratu.", "Każdy kąt kwadratu to obrót o 90°.")],
              [("Czy Scratch jest darmowy?", "Tak, można go używać w przeglądarce lub pobrać na komputer."), ("Ile kostiumów może mieć duszek?", "Wiele; blok ‘następny kostium’ zmienia wygląd.")],
              lambda K: [("Duszek i scena", [(K.P(SCR, VQ, VB), 20)]), ("Rodzaje bloków", [(K.G(SCR_G), 20)]), ("Zmiana x w pętli", [(K.F(s_x), 20)]),
                         ("Rysowanie figur", [(K.F(s_shape), 20)]), ("Prawda czy fałsz?", [(K.TF(*SCR_TF, topic="Scratchu"), 10), (K.TF(*SCR_TF, topic="duszkach i skryptach"), 10)])]),
            I("III", "internet-i-wyszukiwanie-informacji", "Internet i wyszukiwanie informacji", "Internet",
              "Uczeń korzysta z przeglądarki i wyszukiwarki, dobiera słowa kluczowe, sprawdza wiarygodność informacji i stosuje zasady netykiety.",
              "przeglądarka, wyszukiwarka, adres strony, słowa kluczowe, zakładki i wiarygodność informacji",
              "Szukaj krótkimi słowami kluczowymi", "Sprawdzaj informacje w kilku źródłach.",
              ["<b>Przeglądarka</b> otwiera strony internetowe, a <b>wyszukiwarka</b> pomaga je znaleźć.",
               "Do wyszukiwarki wpisuj krótkie <b>słowa kluczowe</b>, na przykład ‘najdłuższa rzeka Polski’.",
               "Nie wszystko w internecie jest prawdą. Sprawdzaj informacje w kilku miejscach i patrz, kto jest autorem."],
              [("Szukasz, ile ma metrów Rysy. Co wpiszesz?", ["Wybierz najważniejsze słowa."], "Rysy wysokość")],
              [("Wpisywanie do wyszukiwarki długich zdań.", "Lepsze są krótkie słowa kluczowe."), ("Wierzenie w pierwszą znalezioną stronę.", "Porównaj kilka źródeł.")],
              [("Co oznacza https na początku adresu?", "Połączenie ze stroną jest szyfrowane."), ("Jak zapamiętać ulubioną stronę?", "Dodać ją do zakładek.")],
              lambda K: [("Pojęcia", [(K.P(NET, VQ, VB), 20)]), ("Bezpiecznie czy ryzykownie?", [(K.G(BEZ_G), 20)]), ("Prawda czy fałsz?", [(K.TF(*NET_TF, topic="internecie"), 10), (K.TF(*NET_TF, topic="wyszukiwaniu informacji"), 10)]),
                         ("Netykieta i bezpieczeństwo", [(K.P(BEZ, VQ, VB), 20)]), ("Ćwiczenia mieszane", [(K.P(NET, VQ, VB), 10), (K.TF(*BEZ_TF, topic="bezpieczeństwie w sieci"), 10)])]),
        ]
    return [
        I("II", "petle-w-scratchu", "Pętle w Scratchu", "Pętle",
          "Uczeń stosuje w Scratchu pętle ‘powtórz’ i ‘zawsze’, w tym pętle zagnieżdżone, oraz przewiduje wynik działania skryptu.",
          "pętla powtórz, pętla zawsze, pętle zagnieżdżone i rysowanie wielokątów foremnych",
          "Pętla powtarza bloki", "Zamiast pisać ten sam blok wiele razy, umieść go w pętli.",
          ["Pętla <b>powtórz N razy</b> wykonuje bloki w środku dokładnie N razy. Pętla <b>zawsze</b> powtarza je bez końca, aż do kliknięcia znaku stop.",
           "Wielokąt foremny o n bokach narysujesz pętlą ‘powtórz n razy: przesuń, obróć się o 360 : n stopni’.",
           "Pętla w pętli to pętla <b>zagnieżdżona</b>: blok w środku wykona się (liczba obrotów zewnętrznej) × (liczba obrotów wewnętrznej) razy."],
          [("Ile razy wykona się blok w pętli ‘powtórz 3 razy’ wewnątrz ‘powtórz 4 razy’?", ["3 × 4 = 12."], "12")],
          [("Dodawanie liczby obrotów zamiast mnożenia.", "W pętli zagnieżdżonej mnożysz."), ("Kąt 60° przy trójkącie.", "Duszek obraca się o kąt zewnętrzny 360 : 3 = 120°.")],
          [("Kiedy używać pętli ‘zawsze’?", "Gdy coś ma działać przez cały czas gry, na przykład ruch tła."), ("Jak przerwać pętlę ‘zawsze’?", "Kliknąć czerwony znak stop.")],
          lambda K: [("Zmiana x w pętli", [(K.F(s_x), 20)]), ("Pętle zagnieżdżone", [(K.F(s_nested), 20)]), ("Wielokąty foremne", [(K.F(s_shape), 20)]),
                     ("Bloki Scratcha", [(K.G(SCR_G), 20)]), ("Ćwiczenia mieszane", [(K.F(s_x), 7), (K.F(s_nested), 7), (K.F(s_shape), 6)])]),
        I("II", "warunki-i-zdarzenia", "Warunki i zdarzenia", "Warunki",
          "Uczeń stosuje w Scratchu instrukcję warunkową ‘jeżeli … to … w przeciwnym razie’ i zdarzenia uruchamiające skrypty.",
          "instrukcja jeżeli, w przeciwnym razie, porównania i zdarzenia",
          "Jeżeli warunek jest prawdziwy …", "… duszek wykonuje pierwszą gałąź, w przeciwnym razie drugą.",
          ["Blok <b>jeżeli … to</b> sprawdza warunek, na przykład ‘liczba &gt; 10’. Gdy warunek jest prawdziwy, wykonują się bloki w środku.",
           "Blok <b>jeżeli … to … w przeciwnym razie</b> ma dwie gałęzie: jedną dla prawdy, drugą dla fałszu.",
           "<b>Zdarzenie</b> uruchamia skrypt, na przykład kliknięcie flagi, naciśnięcie klawisza lub kliknięcie duszka."],
          [("liczba = 7. Jeżeli liczba &gt; 10 to powiedz Duża, w przeciwnym razie powiedz Mała. Co powie duszek?", ["7 &gt; 10 to fałsz."], "Mała")],
          [("Mylenie znaków &lt; i &gt;.", "Otwarta strona znaku jest przy większej liczbie."), ("Myślenie, że wykonują się obie gałęzie.", "Wykonuje się tylko jedna.")],
          [("Czy warunek może być złożony?", "Tak, bloki ‘i’ oraz ‘lub’ łączą kilka warunków."), ("Jak sprawdzić, czy duszek dotyka krawędzi?", "Blokiem ‘dotyka krawędź?’ w warunku.")],
          lambda K: [("Co powie duszek?", [(K.F(s_if), 20)]), ("Rodzaje bloków", [(K.G(SCR_G), 20)]), ("Pojęcia", [(K.P(SCR, VQ, VB), 20)]),
                     ("Prawda czy fałsz?", [(K.TF(*SCR_TF, topic="Scratchu"), 10), (K.TF(*SCR_TF, topic="skryptach i blokach"), 10)]),
                     ("Ćwiczenia mieszane", [(K.F(s_if), 10), (K.F(s_x), 10)])]),
        I("II", "zmienne-w-scratchu", "Zmienne w Scratchu", "Zmienne",
          "Uczeń tworzy i zmienia zmienne w Scratchu, na przykład licznik punktów w grze, i przewiduje ich wartość po wykonaniu skryptu.",
          "tworzenie zmiennej, bloki ustaw i zmień, licznik punktów i współrzędne",
          "Zmienna przechowuje wartość", "Blok ‘ustaw’ nadaje wartość, a ‘zmień o’ ją zwiększa lub zmniejsza.",
          ["<b>Zmienna</b> to pudełko z nazwą, w którym program przechowuje liczbę lub tekst, na przykład liczbę punktów.",
           "Blok <b>ustaw punkty na 0</b> nadaje wartość, a blok <b>zmień punkty o 1</b> dodaje 1 (o −1 odejmuje 1).",
           "Współrzędne x i y to też liczby, które zmieniają się, gdy duszek się porusza."],
          [("punkty = 5, potem powtórz 3 razy: zmień punkty o 2. Ile punktów?", ["5 + 3 × 2."], "11")],
          [("Brak bloku ‘ustaw’ na początku gry.", "Bez niego licznik zaczyna od wyniku poprzedniej gry."), ("Mylenie ‘ustaw na’ i ‘zmień o’.", "‘ustaw’ wpisuje nową wartość, ‘zmień’ dodaje.")],
          [("Jak nazwać zmienną?", "Krótko i jasno, na przykład ‘punkty’ lub ‘życia’."), ("Czy zmienna może być ujemna?", "Tak, na przykład po zmianie o −5.")],
          lambda K: [("Wartość zmiennej", [(K.F(s_var), 20)]), ("Zmiana x w pętli", [(K.F(s_x), 20)]), ("Warunki", [(K.F(s_if), 20)]),
                     ("Pojęcia", [(K.P(SCR, VQ, VB), 20)]), ("Ćwiczenia mieszane", [(K.F(s_var), 10), (K.F(s_nested), 10)])]),
        I("III", "prezentacje-multimedialne", "Prezentacje multimedialne", "Prezentacje",
          "Uczeń tworzy prezentację multimedialną: dobiera układ slajdów, wstawia tekst i obrazy, stosuje przejścia i animacje oraz podaje źródła.",
          "slajdy, układ, motyw, obrazy, przejścia i animacje, pokaz slajdów i źródła",
          "Mało tekstu, dużo treści", "Na slajdzie umieszczaj krótkie hasła i czytelne obrazy.",
          ["<b>Prezentacja</b> składa się ze <b>slajdów</b>. Pierwszy slajd to zwykle temat i autor.",
           "Na slajdzie piszesz krótkie hasła dużą czcionką. Obrazy pomagają zrozumieć temat.",
           "<b>Przejście</b> to efekt przy zmianie slajdu, a <b>animacja</b> to ruch elementu na slajdzie. Na końcu podajesz źródła."],
          [("Gdzie umieścisz temat i swoje imię?", ["To pierwsze, co zobaczą widzowie."], "na slajdzie tytułowym")],
          [("Przepisywanie całego tekstu na slajd.", "Wybierz najważniejsze hasła."), ("Dodawanie animacji do każdego słowa.", "Za dużo ruchu rozprasza.")],
          [("Jak uruchomić pokaz slajdów?", "Zwykle klawiszem F5 albo przyciskiem ‘Pokaz slajdów’."), ("Ile slajdów powinna mieć prezentacja?", "Tyle, ile trzeba; na 5 minut wystarczy zwykle 5–8 slajdów.")],
          lambda K: [("Pojęcia", [(K.P(PRE, VQ, VB), 20)]), ("Formaty plików", [(K.G(PNT_G), 20)]), ("Prawda czy fałsz?", [(K.TF(*PRE_TF, topic="prezentacjach"), 10), (K.TF(*PRE_TF, topic="slajdach"), 10)]),
                     ("Kolejność czynności", [(K.F(s_order), 20)]), ("Ćwiczenia mieszane", [(K.P(PRE, VQ, VB), 10), (K.P(TXT_P, VQ, VB), 10)])]),
        I("III", "tekst-z-tabelami-i-obrazami", "Tekst z tabelami i obrazami", "Dokumenty",
          "Uczeń tworzy w edytorze tekstu dokument z nagłówkami, listami, tabelą i obrazem oraz korzysta ze sprawdzania pisowni.",
          "nagłówki, listy, tabele, obrazy w dokumencie, sprawdzanie pisowni i skróty",
          "Dokument ma porządek", "Nagłówki, listy i tabele porządkują treść.",
          ["<b>Nagłówki</b> wyróżniają tytuły rozdziałów, a <b>listy</b> porządkują punkty.",
           "<b>Tabela</b> ma wiersze i kolumny; dobrze nadaje się na plan lekcji lub wyniki.",
           "Obraz wstawiasz z menu Wstaw. Edytor podkreśla błędy w słowach — sprawdzaj je przed zapisaniem."],
          [("Chcesz zapisać plan lekcji na 5 dni po 6 lekcji. Ile kolumn i wierszy?", ["5 dni to kolumny.", "6 lekcji to wiersze (plus wiersz nagłówka)."], "5 kolumn, 7 wierszy")],
          [("Robienie tabeli spacjami.", "Użyj polecenia Wstaw tabelę."), ("Ignorowanie podkreślonych słów.", "Sprawdź, czy to błąd.")],
          [("Jak dodać wiersz do tabeli?", "Kliknąć tabelę prawym przyciskiem i wybrać Wstaw wiersz."), ("Po co są nagłówki?", "Porządkują dokument i pozwalają zrobić spis treści.")],
          lambda K: [("Pojęcia", [(K.P(TXT_P, VQ, VB), 20)]), ("Skróty klawiszowe", [(K.P(TXT, "Co robi skrót {k}?", "Jaki skrót: {v}?"), 20)]),
                     ("Prawda czy fałsz?", [(K.TF(*TXT_TF, topic="edytorze tekstu"), 10), (K.TF(*TXT_TF, topic="dokumentach"), 10)]),
                     ("Formaty plików", [(K.G(PNT_G), 20)]), ("Ćwiczenia mieszane", [(K.P(TXT_P, VQ, VB), 10), (K.P(TXT, "Co robi skrót {k}?", "Jaki skrót: {v}?"), 10)])]),
        I("V", "prawo-autorskie-i-netykieta", "Prawo autorskie i netykieta", "Prawo autorskie",
          "Uczeń szanuje prawo autorskie, odróżnia cytat od plagiatu, korzysta z utworów na licencjach i przestrzega netykiety.",
          "prawo autorskie, licencje, cytat i plagiat, domena publiczna i netykieta",
          "Podaj autora i źródło", "Korzystając z cudzej pracy, zawsze podawaj autora i źródło.",
          ["<b>Prawo autorskie</b> chroni twórców książek, zdjęć, muzyki i programów.",
           "<b>Cytat</b> to fragment z podaniem autora i źródła. Podpisanie się pod cudzą pracą to <b>plagiat</b>.",
           "<b>Licencja</b> mówi, jak wolno korzystać z utworu; utwory z <b>domeny publicznej</b> są dla wszystkich."],
          [("Do prezentacji bierzesz zdjęcie z internetu. Co robisz?", ["Sprawdzasz licencję.", "Podajesz autora i źródło."], "podaję autora i źródło")],
          [("Myślenie, że zmiana kilku słów to własny tekst.", "To nadal plagiat."), ("Pobieranie filmów z nielegalnych stron.", "To piractwo.")],
          [("Czy w szkole można korzystać z utworów?", "Tak, w ramach dozwolonego użytku, ale trzeba podać źródło."), ("Co oznacza CC BY?", "Wolno korzystać z utworu, podając autora.")],
          lambda K: [("Pojęcia", [(K.P(PRAW, VQ, VB), 20)]), ("Prawda czy fałsz?", [(K.TF(*PRAW_TF, topic="prawie autorskim"), 10), (K.TF(*PRAW_TF, topic="licencjach i plagiacie"), 10)]),
                     ("Netykieta i bezpieczeństwo", [(K.P(BEZ, VQ, VB), 20)]), ("Bezpiecznie czy ryzykownie?", [(K.G(BEZ_G), 20)]),
                     ("Ćwiczenia mieszane", [(K.P(PRAW, VQ, VB), 10), (K.TF(*NET_TF, topic="internecie"), 10)])]),
    ]
