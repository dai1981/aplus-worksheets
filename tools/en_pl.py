# -*- coding: utf-8 -*-
"""
Language pack: polski (Polska) for the English generators (en_core, en_vocab, en_read).
Polecenia i wyjaśnienia po polsku, zwracamy się do ucznia na „ty”, krótkie zdania. Cudzysłów „…”.
Nazwy czasów jak w polskich podręcznikach: present simple, present continuous, past simple, present perfect …
"""

T = {
    # polecenia
    "fill": "Uzupełnij:", "fill_neg": "Uzupełnij przeczenie:", "fill_q": "Uzupełnij pytanie:", "fill_fact": "Uzupełnij:",
    "fill_wh": "Jakiego słowa pytającego brakuje?", "fill_plural": "Uzupełnij liczbę mnogą od „{w}”:", "fill_tag": "Uzupełnij question tag:",
    "fill_article": "Uzupełnij przedimek:", "no_article": "bez przedimka",
    "which_right": "Które zdanie jest poprawne?", "which_q": "Które pytanie jest poprawne?", "which_order": "W którym zdaniu szyk wyrazów jest poprawny?",
    "answer": "Która odpowiedź pasuje?", "ff_to_en": "Jak powiesz „{w}” po angielsku?", "ff_to_l1": "Co znaczy angielskie słowo „{w}”?",
    "ff_e": "„{w}” = {good}. Fałszywy przyjaciel: {false} znaczy „{l1f}”.", "ff_e2": "{w} = „{l1f}”. Fałszywy przyjaciel: „{l1}” to po angielsku {good}.",
    "which_word": "Które słowo pasuje do opisu?", "look": "Popatrz na obrazek:", "what_time": "Która jest godzina?",
    "plural": "Jak brzmi liczba mnoga od „{w}”?", "he_form": "Jak brzmi forma „{w}” z he, she i it?",
    "ing_form": "Jak brzmi forma -ing od „{w}”?", "past_of": "Jak brzmi forma past simple od „{w}”?",
    "pp_of": "Jak brzmi trzecia forma (past participle) od „{w}”?", "comp_of": "Jak brzmi stopień wyższy od „{w}”?",
    "sup_of": "Jak brzmi stopień najwyższy od „{w}”?", "a_an_q": "Która forma jest poprawna?",
    "num_word": "Jak napiszesz {n} po angielsku?", "word_num": "Jaka to liczba: „{w}”?", "ord_word": "Jak napiszesz {n} słowami?",
    "ord_short": "Jak skrócisz „{w}”?", "say_date": "Jak powiesz datę {d} po angielsku?", "say_price": "Jak powiesz {n}?",
    "day_after": "Jaki dzień jest po {w}?", "month_after": "Jaki miesiąc jest po {w}?", "month_n": "Jak nazywa się {n}. miesiąc roku?",
    "spell_right": "Które słowo jest napisane poprawnie?", "to_passive": "Jak brzmi to zdanie w stronie biernej? „{s}”",
    "report": "{n} mówi: „{d}”", "report_q": "{n} pyta: „{d}”", "report_cmd": "{n} mówi: „{d}”",
    "near": "blisko", "far": "dalej", "plural_w": "liczba mnoga", "singular_w": "liczba pojedyncza",
    # be, have got
    "be": "Do „{subj}” pasuje „{form}”: {s} (I → am, he/she/it → is, you/we/they → are)",
    "be_neg": "Przeczenie z be: am not, isn’t, aren’t. {s}",
    "be_q": "W pytaniu forma be stoi na początku: {s}",
    "be_short": "Krótka odpowiedź z be: {s} Po Yes nie ma skrótu na końcu (Yes, I am).",
    "have_got": "Z he, she i it mówimy has got, w pozostałych osobach have got: {s}",
    "have_got_neg": "Przeczenie: hasn’t got (he, she, it), w pozostałych osobach haven’t got. {s}",
    "have_got_q": "Pytania z have got: Has/Have na początku, got zostaje za podmiotem. {s}",
    # liczba mnoga
    "plural_s": "Zwykle dodajemy -s: {sg} → {pl}.",
    "plural_es": "Po s, x, ch, sh i o dodajemy -es: {sg} → {pl}.",
    "plural_ies": "Spółgłoska + y: y zmienia się w -ies. {sg} → {pl}.",
    "plural_ves": "W niektórych słowach na -f lub -fe powstaje -ves: {sg} → {pl}.",
    "plural_irr": "Nieregularna liczba mnoga – trzeba ją zapamiętać: {sg} → {pl}.",
    "plural_same": "Liczba pojedyncza i mnoga są takie same: one {sg}, two {pl}.",
    # a / an
    "a_an_an": "„an” stoi przed dźwiękiem samogłoski: {s}.", "a_an_a": "„a” stoi przed dźwiękiem spółgłoski: {s}. Liczy się dźwięk, nie litera.",
    # przynależność
    "poss_det": "Do „{who}” pasuje zaimek dzierżawczy „{form}”.",
    "gen_sg": "Przynależność z ’s: {s}.", "gen_pl": "Przy liczbie mnogiej na -s dodajemy tylko apostrof: {s}.", "gen_irr": "Liczba mnoga bez -s dostaje ’s: {s}.",
    "demonstr": "{near}, {pl} → {form}. (this/that = liczba pojedyncza, these/those = liczba mnoga; this/these = blisko, that/those = dalej)",
    # present simple
    "ps_3sg": "He, she, it – pamiętaj o -s: {s}",
    "ps_base": "Z {subj} czasownik zostaje bez -s: {s}",
    "ps_spell": "{w} → {form}. Po s, x, ch, sh, o: -es. Spółgłoska + y: -ies.",
    "ps_neg": "Przeczenie w present simple: doesn’t (he, she, it), w pozostałych osobach don’t + forma podstawowa. {s}",
    "ps_q": "Pytania w present simple z Does (he, she, it) albo Do + forma podstawowa: {s}",
    "ps_short": "Krótka odpowiedź z do/does: {s}",
    "freq": "Przysłówki częstotliwości stoją przed czasownikiem głównym: {s}",
    "freq_be": "Po be (am, is, are) przysłówek częstotliwości stoi za czasownikiem: {s}",
    # can
    "can_fact": "{s}", "can_form": "Po can jest forma podstawowa bez to i bez -s: {s}",
    "can_q": "Pytania z can: Can na początku, bez do: {s}", "can_short": "Krótka odpowiedź z can: {s}",
    # słowa pytające
    "wh_what": "What = co. {s}", "wh_where": "Where = gdzie/dokąd. {s}", "wh_when": "When = kiedy. {s}", "wh_who": "Who = kto. {s}",
    "wh_why": "Why = dlaczego. Odpowiedź często zaczyna się od Because. {s}", "wh_how": "How = jak. {s}", "wh_how_old": "How old = ile masz lat. {s}",
    "wh_how_many": "How many = ile (rzeczy policzalne). {s}", "wh_how_much": "How much = ile (niepoliczalne) / ile kosztuje. {s}", "wh_whose": "Whose = czyj. {s}",
    "wh_which": "Which = który (z wyboru). {s}", "wh_what_time": "What time = o której godzinie. {s}", "wh_how_often": "How often = jak często. {s}",
    "wh_how_long": "How long = jak długo. {s}",
    # przyimki
    "pt_at": "at z godzinami i stałymi porami (at night, at the weekend): {s}",
    "pt_on": "on z dniami i datami: {s}", "pt_in": "in z miesiącami, latami, porami roku i porami dnia: {s}",
    "pp_place": "Do miejsca pasuje słowo „{w}”.",
    # continuous
    "prog": "Present continuous: am/is/are + -ing dla czynności, która trwa teraz. {s}",
    "ing_spell": "{w} → {form}. Nieme -e znika, -ie zmienia się w -y, po krótkiej akcentowanej samogłosce spółgłoska się podwaja.",
    "prog_q": "Pytanie: am/is/are przed podmiotem: {s}", "prog_neg": "Przeczenie: am not, isn’t, aren’t + -ing: {s}",
    "sop_now": "„{sig}” pokazuje, że to dzieje się teraz → present continuous.",
    "sop_hab": "„{sig}” pokazuje, że to dzieje się regularnie → present simple.",
    # przeszłość
    "was_were": "Past simple od be: was (I, he, she, it), were (you, we, they). {s}",
    "past_reg": "Czasownik regularny: dodajemy -ed ({w} → {form}). {s}", "past_irr": "Czasownik nieregularny: {w} → {form}. {s}",
    "past_neg": "Przeczenie w past simple: didn’t + forma podstawowa. {s}", "past_q": "Pytania w past simple: Did + forma podstawowa. {s}",
    "past_prog": "Past continuous (was/were + -ing) dla dłuższej czynności, która właśnie trwała: {s}",
    "when_while_when": "when wprowadza zwykle krótką, nagłą czynność: {s}",
    "when_while_while": "while wprowadza dłuższą czynność, która właśnie trwała: {s}",
    # some / any, much / many
    "sa_pos": "some w zdaniach twierdzących: {s}", "sa_neg": "any w przeczeniach: {s}", "sa_q": "any w pytaniach: {s}",
    "sa_offer": "some w propozycjach i prośbach: {s}",
    "mm_count": "„{w}” można policzyć → many.", "mm_unc": "„{w}” jest niepoliczalne → much.",
    "mm_lot": "W zdaniach twierdzących zwykle mówimy a lot of: a lot of {w}.",
    "fl_count": "„{w}” jest policzalne → (a) few. a few = kilka, few = niewiele.", "fl_unc": "„{w}” jest niepoliczalne → (a) little. a little = trochę, little = mało.",
    # stopniowanie
    "comp_short": "Krótki przymiotnik: -er. {w} → {form}.", "comp_y": "Spółgłoska + y zmienia się w -ier: {w} → {form}.",
    "comp_double": "Krótka samogłoska + spółgłoska: podwajamy spółgłoskę: {w} → {form}.", "comp_e": "Kończy się na -e: dodajemy tylko -r: {w} → {form}.",
    "comp_long": "Długi przymiotnik: more + przymiotnik: {w} → {form}.", "comp_irr": "Nieregularnie: {w} → {form}.",
    "sup_short": "Krótki przymiotnik: the …-est. {w} → {form}.", "sup_y": "Spółgłoska + y zmienia się w -iest: {w} → {form}.",
    "sup_double": "Krótka samogłoska + spółgłoska: podwajamy spółgłoskę: {w} → {form}.", "sup_e": "Kończy się na -e: dodajemy tylko -st: {w} → {form}.",
    "sup_long": "Długi przymiotnik: the most + przymiotnik: {w} → {form}.", "sup_irr": "Nieregularnie: {w} → {form}.",
    "than": "W porównaniu „niż” to than (nie then): {s}", "as_as": "„tak … jak” to as … as: {s}",
    # przyszłość
    "going_to": "going to dla planów: am/is/are going to + forma podstawowa. {s}",
    "going_sign": "Już teraz widać, że to się stanie → going to.",
    "will_pred": "will dla przewidywań: {s}", "will_offer": "will dla spontanicznej propozycji: {s}",
    "will_spont": "will dla decyzji podjętej w chwili mówienia: {s}", "will_promise": "will dla obietnicy: {s}", "will_fact": "will dla faktów w przyszłości: {s}",
    "fut_arr": "Present continuous dla ustalonych planów w przyszłości: {s}",
    "fut_timetable": "Present simple dla rozkładów jazdy i stałych godzin: {s}",
    # zaimki
    "obj_pron": "Zamiast „{w}” stoi tu zaimek w formie dopełnienia „{form}”.", "poss_pron": "„{form}” stoi samodzielnie (bez rzeczownika): It’s {det} {w} → It’s {form}.",
    "reflex": "Zaimek zwrotny: {form}. {s}",
    # present perfect
    "presperf": "Present perfect: have/has + trzecia forma ({w} → {form}). {s}",
    "pp_irr": "Czasownik nieregularny: {w} – {p} – {form}.",
    "since": "since + punkt w czasie (od kiedy?): since {w}. {s}", "for": "for + okres (jak długo?): for {w}. {s}",
    "adv_ever": "ever = kiedykolwiek (w pytaniach): {s}", "adv_never": "never = nigdy: {s}", "adv_already": "already = już: {s}",
    "adv_yet_q": "yet = już (w pytaniach, na końcu zdania): {s}", "adv_yet_neg": "not … yet = jeszcze nie: {s}", "adv_just": "just = właśnie: {s}",
    "pop_past": "„{sig}” wskazuje zakończony moment w przeszłości → past simple.",
    "pop_perf": "„{sig}” to słowo-sygnał czasu present perfect.",
    "ppp": "Present perfect continuous dla czynności, która trwa do teraz: have/has been + -ing ({form}).",
    "pastperf": "Past perfect (had + trzecia forma) dla tego, co wydarzyło się wcześniej: {s}",
    # okresy warunkowe
    "if1_if": "Pierwszy okres warunkowy: w zdaniu z if jest present simple (bez will): {s}",
    "if1_main": "Pierwszy okres warunkowy: w zdaniu głównym jest will + forma podstawowa: {s}",
    "if2_if": "Drugi okres warunkowy: w zdaniu z if jest past simple: {s}", "if2_main": "Drugi okres warunkowy: w zdaniu głównym jest would + forma podstawowa: {s}",
    "if3_if": "Trzeci okres warunkowy: w zdaniu z if jest past perfect (had + trzecia forma): {s}",
    "if3_main": "Trzeci okres warunkowy: w zdaniu głównym jest would have + trzecia forma: {s}",
    # przysłówki
    "adv_ly": "Przysłówek mówi, jak ktoś coś robi: {w} → {form}.", "adv_irr": "Przysłówek nieregularny: {w} → {form}.",
    "aoa_link": "Po czasownikach be, look, feel, taste, smell stoi przymiotnik: {s}",
    "aoa_verb": "Przysłówek opisuje czasownik: {s}", "aoa_noun": "Przed rzeczownikiem stoi przymiotnik: {s}",
    # zdania względne
    "rel_person": "who dla osób: {s}", "rel_thing": "which dla rzeczy i zwierząt: {s}", "rel_whose": "whose = którego/której: {s}",
    "rel_place": "where dla miejsc: {s}",
    "contact_ok": "Zaimek względny jest tu dopełnieniem i można go pominąć: {s}",
    "contact_no": "Zaimek względny jest tu podmiotem i nie można go pominąć: {s}",
    # czasowniki modalne
    "mod_mustnt": "mustn’t = nie wolno (zakaz): {s}", "mod_donthave": "don’t have to = nie musieć: {s}", "mod_must": "must = musieć: {s}",
    "mod_can_perm": "Can/May I …? = Czy mogę …? {s}", "mod_neednt": "needn’t = nie trzeba: {s}",
    "mod_have_to": "have to/has to = musieć: {s}", "mod_could": "could = mógł/umiał (przeszłość od can): {s}", "mod_had_to": "had to = musiał: {s}",
    "mod_should": "should = powinien (rada): {s}", "mod_shouldnt": "shouldn’t = nie powinien: {s}",
    "mod_be_able": "Zamiennik can w przyszłości: will be able to. {s}", "mod_be_able_past": "Zamiennik „mógł/udało się”: was/were able to. {s}",
    "mod_cant": "can’t = nie móc / nie umieć: {s}", "mod_not_allowed": "not be allowed to = nie wolno: {s}", "mod_be_allowed": "Zamiennik „wolno” w przyszłości: will be allowed to. {s}",
    # strona bierna
    "pass_pres": "Strona bierna w present simple: am/is/are + trzecia forma. {s}", "pass_past": "Strona bierna w past simple: was/were + trzecia forma. {s}",
    "pass_fut": "Strona bierna w przyszłości: will be + trzecia forma. {s}", "pass_prog": "Strona bierna w present continuous: am/is/are being + trzecia forma. {s}",
    "pass_perf": "Strona bierna w present perfect: has/have been + trzecia forma. {s}", "pass_mod": "Strona bierna z czasownikiem modalnym: czasownik modalny + be + trzecia forma. {s}",
    "pass_pastprog": "Strona bierna w past continuous: was/were being + trzecia forma. {s}", "pass_pastperf": "Strona bierna w past perfect: had been + trzecia forma. {s}",
    "pass_rule": "Dopełnienie staje się podmiotem, czas zostaje ten sam (be + trzecia forma), wykonawca stoi po by: {s}",
    # mowa zależna
    "rs_is_was": "Następstwo czasów: am/is → was. Zmień zaimki. {s}", "rs_pres_past": "Present simple → past simple. {s}",
    "rs_can_could": "can → could. {s}", "rs_will_would": "will → would. {s}", "rs_perf_pastperf": "Present perfect → past perfect. {s}",
    "rs_past_pastperf": "Past simple → past perfect. {s}", "rs_prog": "Present continuous → past continuous. {s}", "rs_must": "must → had to. {s}",
    "rs_q": "Pytanie zależne: szyk jak w zdaniu twierdzącym (podmiot przed czasownikiem), pytania tak/nie z if. {s}",
    "rs_cmd": "Polecenie w mowie zależnej: told + osoba + to + forma podstawowa, zakaz z not to. {s}",
    # gerund / bezokolicznik
    "gerund_verb": "Po „{w}” stoi gerund (-ing): {s}", "inf_verb": "Po „{w}” stoi to + forma podstawowa: {s}",
    "gerund_prep": "Po przyimku (tu „{w}”) stoi gerund: {s}",
    # question tags
    "tag_pos": "Zdanie twierdzące → przeczący question tag z tym samym czasownikiem posiłkowym: {s}",
    "tag_neg": "Zdanie przeczące → twierdzący question tag: {s}", "tag_special": "Wyjątek: {s}",
    # spójniki
    "link_reason": "because = ponieważ: {s}", "link_contrast": "but = ale: {s}", "link_although": "although/even though = chociaż (+ zdanie): {s}",
    "link_however": "However = jednak (na początku zdania, z przecinkiem): {s}", "link_despite": "despite = pomimo (+ rzeczownik lub -ing): {s}",
    "link_result": "so = więc: {s}", "link_or": "or = albo / lub: {s}", "link_therefore": "Therefore = dlatego: {s}",
    "link_whereas": "whereas = podczas gdy (kontrast): {s}", "link_so_that": "so that = żeby / aby: {s}", "link_then": "Then = potem: {s}",
    "link_moreover": "Moreover = ponadto: {s}", "link_unless": "unless = chyba że: {s}",
    "word_order": "Szyk zdania: podmiot – orzeczenie – dopełnienie – miejsce – czas: {s}",
    # przedimki
    "art_general": "W wypowiedziach ogólnych nie ma przedimka: {s}", "art_general_pl": "Ogólna wypowiedź w liczbie mnogiej bez przedimka: {s}",
    "art_unique": "the przed czymś, co jest tylko jedno: {s}", "art_sport": "Przed nazwami sportów nie ma przedimka: {s}",
    "art_instrument": "Przed nazwami instrumentów stoi the: {s}", "art_institution": "go to school, be in hospital – bez przedimka: {s}",
    "art_specific": "the przed czymś konkretnym, co obaj rozmówcy znają: {s}", "art_job": "Przed nazwą zawodu stoi a/an: {s}", "art_meal": "Przed nazwami posiłków nie ma przedimka: {s}",
    "art_river": "Rzeki mają the: {s}", "art_country": "Większość krajów jest bez przedimka: {s}", "art_country_the": "the przed nazwami krajów ze słowami States, Kingdom lub Republic: {s}",
    # liczby, daty, czas, pieniądze
    "num": "{n} = {w}", "ord": "{n} = {w}. Wyjątki: first, second, third, fifth, ninth, twelfth.",
    "date": "Datę mówimy z liczebnikiem porządkowym: {s}", "days_list": "Dni tygodnia: Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday.",
    "months_list": "Miesiące: January, February, March, April, May, June, July, August, September, October, November, December.",
    "cap_days": "Dni tygodnia i miesiące piszemy po angielsku wielką literą: {w}.",
    "time_oclock": "Pełna godzina: … o’clock.", "time_half": "Uwaga: half past three = wpół do czwartej (3.30).",
    "time_qtr": "quarter past = kwadrans po, quarter to = za kwadrans.", "time_5": "Do pół godziny: … past, potem: … to.",
    "price": "Ceny: {s}",
    # słownictwo
    "v_to_en": "Jak powiesz „{w}” po angielsku?", "v_to_l1": "Co znaczy „{w}”?", "v_means": "{w} = {tr}",
    "v_odd": "Które słowo nie pasuje?", "v_odd_e": "„{w}” należy do tematu: {g}, a pozostałe do tematu: {g2}.",
    "v_group": "Do którego tematu należy „{w}”?", "v_group_e": "{w} = {tr} (temat: {g})",
    "v_spell": "Jak poprawnie napiszesz po angielsku „{tr}”?", "v_spell_e": "Poprawnie: „{w}” ({tr}).",
    # czytanie, dialogi, sytuacje
    "read": "Przeczytaj tekst i odpowiedz na pytanie:", "rd_e": "W tekście jest: „{s}”", "rd_true": "Tylko to zdanie zgadza się z tekstem.",
    "rd_text": "Odpowiedź jest w tekście.",
    "dia": "Która odpowiedź pasuje?", "dia_e": "Na „{a}” pasuje: „{b}”",
    "sit_q": "{s} Co mówisz?", "sit_e": "Poprawnie: „{s}” {why}",
    "sit_cola": "Jesteś w kawiarni i chcesz colę.", "sit_late": "Spóźniasz się na lekcję.",
    "sit_way_station": "Pytasz kobietę o drogę na dworzec.", "sit_price": "Chcesz wiedzieć, ile coś kosztuje.",
    "sit_name": "Chcesz wiedzieć, jak ma na imię nowe dziecko.", "sit_repeat": "Nie usłyszałeś i prosisz o powtórzenie.",
    "sit_spell": "Chcesz wiedzieć, jak się literuje jakieś słowo.", "sit_help": "Potrzebujesz pomocy i prosisz o nią.",
    "sit_birthday": "Twoja koleżanka ma dziś urodziny.", "sit_toilet": "Szukasz toalety.",
    "sit_open_window": "Jest gorąco. Chcesz zapytać, czy możesz otworzyć okno.", "sit_understand": "Nie rozumiesz pytania.",
    "sit_meet": "Poznajesz kogoś i się witasz.", "sit_thanks": "Serdecznie dziękujesz.",
    "sit_weather": "Pytasz, jaka jest dziś pogoda.", "sit_hungry": "Mówisz, że jesteś głodny.", "sit_cold_room": "Mówisz, że jest ci zimno.",
    "sit_age": "Mówisz, że masz trzynaście lat.", "sit_like_better": "Mówisz, że wolisz herbatę od kawy.",
    "sit_look_forward": "Piszesz, że nie możesz się doczekać spotkania z koleżanką z wymiany.", "sit_borrow": "Chcesz pożyczyć rower od kolegi.",
    "sit_since_years": "Mówisz, że mieszkasz tu od trzech lat.", "sit_become": "Mówisz, że chcesz zostać weterynarzem.",
    "sit_get_present": "Opowiadasz, że na urodziny dostałeś rower.", "sit_mobile": "Chcesz na chwilę skorzystać z telefonu kolegi.",
    "sit_ticket": "Kupujesz bilet w jedną stronę do Londynu.", "sit_menu": "W restauracji chcecie zobaczyć kartę dań.",
    "sit_cheaper": "W sklepie coś jest za drogie. Pytasz o coś tańszego.", "sit_ill": "Mówisz, że źle się czujesz.",
    "sit_agree": "Mówisz, że się z kimś zgadzasz.", "sit_opinion": "Mówisz, że twoim zdaniem pomysł jest świetny.",
    "sit_wait": "Grzecznie prosisz kogoś, żeby chwilę poczekał.",
    "why_cola": "Z please prośba jest uprzejma.", "why_name": "„How are you called?” to dosłowne tłumaczenie z polskiego (Jak się nazywasz?).",
    "why_price": "Ile kosztuje …? = How much is …? Szyk „How much costs …” jest błędny.",
    "why_weather": "Mówimy What’s the weather like? (nie How … like).", "why_hungry": "Po angielsku: I’m hungry (nie „I have hunger”).",
    "why_cold_room": "Po angielsku: I’m cold (nie „It is me cold”).", "why_age": "Wiek podajemy z be: I’m thirteen (years old), nie „I have thirteen years”.",
    "why_like_better": "prefer … to … = woleć … od ….", "why_look_forward": "Po look forward to stoi -ing.",
    "why_borrow": "borrow = pożyczyć (od kogoś), lend = pożyczyć (komuś).", "why_since_years": "od … lat (do teraz) = for + present perfect.",
    "why_become": "Przed zawodem stoi a/an: become a vet.",
    "why_get_present": "Zakończony moment (twoje urodziny) → past simple: I got.",
    "why_mobile": "telefon komórkowy = mobile (phone).", "why_menu": "karta dań = menu, nie card.",
    "why_agree": "Mówimy I agree (bez am).", "why_opinion": "„moim zdaniem” = in my opinion.",
    "why_ill": "Mówimy I don’t feel well (bez me).", "why_thanks": "Thank you very much to zwykła forma.",
    "why_meet": "meet = spotkać, meat = mięso.", "why_understand": "Przeczenie z don’t: I don’t understand.",
    "v_colour_q": "Jaki to kolor?", "v_what_is": "Co to jest po angielsku?", "v_weather_q": "Jaka jest pogoda?", "v_pic_label": "obrazek",
}

THEME = {"colours": "kolory", "school": "przybory szkolne", "animals": "zwierzęta", "family": "rodzina", "body": "ciało", "food": "jedzenie i picie",
         "clothes": "ubrania", "weather": "pogoda", "seasons": "pory roku", "house": "dom", "free_time": "czas wolny i sport",
         "town": "w mieście", "transport": "środki transportu", "jobs": "zawody", "feelings": "uczucia", "subjects": "przedmioty szkolne",
         "routine": "plan dnia", "holidays": "wakacje i podróże", "media": "media i technika", "environment": "środowisko",
         "health": "zdrowie", "shopping": "zakupy", "verbs_basic": "czynności", "adjectives": "cechy",
         "work": "praca i zawód", "society": "społeczeństwo i polityka", "technology": "nauka i technika"}

PL = {
    # work
    "job application": "podanie o pracę", "interview": "rozmowa kwalifikacyjna", "CV": "CV / życiorys", "salary": "pensja", "experience": "doświadczenie",
    "colleague": "kolega / koleżanka z pracy", "boss": "szef / szefowa", "employee": "pracownik", "part-time job": "praca na część etatu / dorywcza",
    "full-time job": "praca na pełny etat", "skills": "umiejętności", "career": "kariera", "work experience": "praktyki zawodowe",
    "training": "szkolenie", "company": "firma", "office": "biuro", "apply": "ubiegać się (o pracę)", "earn": "zarabiać", "unemployed": "bezrobotny",
    "qualifications": "kwalifikacje",
    # society
    "government": "rząd", "election": "wybory", "vote": "głosować", "law": "prawo / ustawa", "rights": "prawa", "poverty": "ubóstwo",
    "equality": "równość", "democracy": "demokracja", "citizen": "obywatel", "volunteer": "wolontariusz",
    "charity": "organizacja dobroczynna", "community": "społeczność", "protest": "protest", "opinion": "opinia / zdanie",
    "discrimination": "dyskryminacja", "tolerance": "tolerancja", "freedom of speech": "wolność słowa", "politician": "polityk",
    # technology
    "invention": "wynalazek", "research": "badania", "scientist": "naukowiec", "artificial intelligence": "sztuczna inteligencja",
    "robot": "robot", "data": "dane", "privacy": "prywatność", "device": "urządzenie", "experiment": "eksperyment", "discovery": "odkrycie",
    "software": "oprogramowanie", "network": "sieć", "cyberbullying": "cyberprzemoc", "fake news": "fałszywe wiadomości", "online banking": "bankowość internetowa",
    "screen time": "czas przed ekranem", "virtual reality": "wirtualna rzeczywistość", "update": "aktualizacja",
    # colours
    "red": "czerwony", "blue": "niebieski", "green": "zielony", "yellow": "żółty", "orange": "pomarańczowy", "purple": "fioletowy", "pink": "różowy", "brown": "brązowy",
    "black": "czarny", "white": "biały", "grey": "szary",
    # school
    "pen": "długopis", "pencil": "ołówek", "rubber": "gumka", "ruler": "linijka", "book": "książka", "exercise book": "zeszyt",
    "schoolbag": "tornister / plecak szkolny", "pencil case": "piórnik", "desk": "ławka / biurko", "chair": "krzesło", "board": "tablica",
    "scissors": "nożyczki", "glue": "klej", "sharpener": "temperówka", "classroom": "sala lekcyjna", "teacher": "nauczyciel / nauczycielka",
    "timetable": "plan lekcji", "felt tip": "flamaster", "calculator": "kalkulator", "dictionary": "słownik",
    # animals
    "dog": "pies", "cat": "kot", "horse": "koń", "cow": "krowa", "pig": "świnia", "sheep": "owca", "mouse": "mysz",
    "rabbit": "królik", "bird": "ptak", "fish": "ryba", "duck": "kaczka", "frog": "żaba", "lion": "lew", "tiger": "tygrys",
    "elephant": "słoń", "monkey": "małpa", "giraffe": "żyrafa", "snake": "wąż", "bear": "niedźwiedź", "guinea pig": "świnka morska",
    "hamster": "chomik", "chicken": "kura", "bee": "pszczoła", "butterfly": "motyl", "squirrel": "wiewiórka", "owl": "sowa",
    # family
    "mother": "mama / matka", "father": "tata / ojciec", "sister": "siostra", "brother": "brat", "grandmother": "babcia",
    "grandfather": "dziadek", "aunt": "ciocia", "uncle": "wujek", "cousin": "kuzyn / kuzynka", "parents": "rodzice",
    "son": "syn", "daughter": "córka", "baby": "niemowlę", "grandparents": "dziadkowie", "twins": "bliźnięta",
    # body
    "head": "głowa", "hair": "włosy", "eye": "oko", "ear": "ucho", "nose": "nos", "mouth": "usta", "tooth": "ząb",
    "arm": "ręka (ramię)", "hand": "dłoń", "finger": "palec", "leg": "noga", "foot": "stopa", "knee": "kolano", "back": "plecy",
    "stomach": "brzuch", "neck": "szyja", "shoulder": "bark", "face": "twarz", "toe": "palec u nogi",
    # food
    "bread": "chleb", "butter": "masło", "cheese": "ser", "milk": "mleko", "water": "woda", "juice": "sok",
    "apple": "jabłko", "banana": "banan", "orange juice": "sok pomarańczowy", "egg": "jajko", "potato": "ziemniak",
    "carrot": "marchewka", "tomato": "pomidor", "rice": "ryż", "cake": "ciasto", "chocolate": "czekolada", "ice cream": "lody",
    "sandwich": "kanapka", "soup": "zupa", "tea": "herbata", "sausage": "kiełbasa", "salad": "sałatka", "strawberry": "truskawka",
    "honey": "miód", "jam": "dżem", "pasta": "makaron", "biscuit": "herbatnik", "pear": "gruszka", "grapes": "winogrona",
    "onion": "cebula", "meat": "mięso", "sweets": "słodycze",
    # clothes
    "T-shirt": "koszulka", "jumper": "sweter", "trousers": "spodnie", "jeans": "dżinsy", "skirt": "spódnica", "dress": "sukienka",
    "shoes": "buty", "socks": "skarpetki", "jacket": "kurtka", "coat": "płaszcz", "hat": "kapelusz", "cap": "czapka z daszkiem",
    "scarf": "szalik", "gloves": "rękawiczki", "boots": "kozaki / buty za kostkę", "shorts": "krótkie spodenki", "shirt": "koszula",
    "pyjamas": "piżama", "trainers": "buty sportowe", "swimsuit": "strój kąpielowy",
    # weather, seasons
    "sunny": "słonecznie", "rainy": "deszczowo", "snowy": "śnieżnie", "windy": "wietrznie", "cloudy": "pochmurno", "foggy": "mgliście", "stormy": "burzowo",
    "hot": "gorąco", "cold": "zimno", "warm": "ciepło", "rain": "deszcz", "snow": "śnieg", "wind": "wiatr", "cloud": "chmura",
    "thunderstorm": "burza z piorunami", "rainbow": "tęcza",
    "spring": "wiosna", "summer": "lato", "autumn": "jesień", "winter": "zima",
    # house
    "kitchen": "kuchnia", "bathroom": "łazienka", "bedroom": "sypialnia", "living room": "salon / pokój dzienny", "garden": "ogród",
    "hall": "przedpokój", "stairs": "schody", "window": "okno", "door": "drzwi", "wall": "ściana", "floor": "podłoga", "roof": "dach",
    "garage": "garaż", "bed": "łóżko", "sofa": "kanapa", "table": "stół", "cupboard": "szafka", "wardrobe": "szafa",
    "shelf": "półka", "lamp": "lampa", "fridge": "lodówka", "cooker": "kuchenka", "shower": "prysznic", "bath": "wanna",
    "armchair": "fotel", "carpet": "dywan",
    # free time
    "football": "piłka nożna", "tennis": "tenis", "swimming": "pływanie", "riding": "jazda konna", "reading": "czytanie", "dancing": "taniec",
    "painting": "malowanie", "cycling": "jazda na rowerze", "skating": "jazda na łyżwach / rolkach", "chess": "szachy", "guitar": "gitara", "piano": "pianino",
    "drums": "perkusja", "basketball": "koszykówka", "hockey": "hokej", "volleyball": "siatkówka", "judo": "judo", "climbing": "wspinaczka",
    "gymnastics": "gimnastyka", "skiing": "narciarstwo",
    # town
    "station": "dworzec", "bus stop": "przystanek autobusowy", "supermarket": "supermarket", "baker’s": "piekarnia", "library": "biblioteka",
    "museum": "muzeum", "hospital": "szpital", "police station": "komisariat policji", "post office": "poczta", "cinema": "kino",
    "park": "park", "church": "kościół", "swimming pool": "basen", "café": "kawiarnia", "bank": "bank", "sports centre": "centrum sportowe",
    "shopping centre": "centrum handlowe", "bridge": "most", "street": "ulica", "zoo": "zoo", "town hall": "ratusz",
    "chemist’s": "drogeria / apteka",
    # transport
    "car": "samochód", "bus": "autobus", "train": "pociąg", "bike": "rower", "plane": "samolot", "ship": "statek",
    "underground": "metro", "taxi": "taksówka", "tram": "tramwaj", "motorbike": "motocykl", "lorry": "ciężarówka", "boat": "łódź",
    "helicopter": "helikopter", "scooter": "hulajnoga / skuter",
    # jobs
    "doctor": "lekarz / lekarka", "nurse": "pielęgniarz / pielęgniarka", "police officer": "policjant / policjantka",
    "firefighter": "strażak", "vet": "weterynarz", "farmer": "rolnik",
    "cook": "kucharz / kucharka", "baker": "piekarz", "shop assistant": "sprzedawca / sprzedawczyni", "pilot": "pilot",
    "bus driver": "kierowca autobusu", "mechanic": "mechanik", "hairdresser": "fryzjer / fryzjerka",
    "waiter": "kelner", "engineer": "inżynier", "artist": "artysta / artystka", "journalist": "dziennikarz / dziennikarka",
    "dentist": "dentysta / dentystka", "lawyer": "prawnik / prawniczka",
    # feelings
    "happy": "szczęśliwy", "sad": "smutny", "angry": "zły", "tired": "zmęczony", "hungry": "głodny", "thirsty": "spragniony", "bored": "znudzony",
    "excited": "podekscytowany", "scared": "przestraszony", "nervous": "zdenerwowany", "proud": "dumny", "surprised": "zaskoczony", "worried": "zmartwiony",
    "lonely": "samotny",
    # subjects
    "maths": "matematyka", "English": "angielski", "German": "niemiecki", "art": "plastyka", "music": "muzyka", "PE": "wychowanie fizyczne (WF)", "history": "historia",
    "geography": "geografia", "biology": "biologia", "chemistry": "chemia", "physics": "fizyka", "French": "francuski", "RE": "religia / etyka",
    "drama": "zajęcia teatralne", "computing": "informatyka",
    # routine
    "get up": "wstawać", "get dressed": "ubierać się", "have breakfast": "jeść śniadanie", "go to school": "iść do szkoły", "have lunch": "jeść obiad (w południe)",
    "do homework": "odrabiać lekcje", "watch TV": "oglądać telewizję", "go to bed": "iść spać", "brush your teeth": "myć zęby", "have a shower": "brać prysznic",
    "tidy your room": "sprzątać pokój", "feed the cat": "karmić kota", "walk the dog": "wyprowadzać psa", "make your bed": "ścielić łóżko",
    "have dinner": "jeść kolację",
    # holidays
    "beach": "plaża", "sea": "morze", "mountain": "góra", "river": "rzeka", "lake": "jezioro", "forest": "las", "island": "wyspa",
    "tent": "namiot", "suitcase": "walizka", "passport": "paszport", "ticket": "bilet", "map": "mapa", "hotel": "hotel",
    "campsite": "kemping", "sightseeing": "zwiedzanie", "souvenir": "pamiątka", "sunglasses": "okulary przeciwsłoneczne", "postcard": "pocztówka",
    # media
    "smartphone": "smartfon", "laptop": "laptop", "screen": "ekran", "keyboard": "klawiatura", "app": "aplikacja", "website": "strona internetowa",
    "password": "hasło", "message": "wiadomość", "download": "pobierać", "charger": "ładowarka", "headphones": "słuchawki",
    "social media": "media społecznościowe", "selfie": "selfie", "printer": "drukarka", "search engine": "wyszukiwarka", "battery": "bateria",
    # environment
    "pollution": "zanieczyszczenie", "rubbish": "śmieci", "recycling": "recykling", "climate change": "zmiany klimatu", "energy": "energia",
    "waste": "odpady / marnowanie", "plastic": "plastik", "solar power": "energia słoneczna", "flood": "powódź", "drought": "susza",
    "environment": "środowisko", "protect": "chronić", "wind farm": "farma wiatrowa", "greenhouse gas": "gaz cieplarniany", "deforestation": "wylesianie",
    "endangered species": "zagrożony gatunek", "public transport": "komunikacja miejska", "renewable energy": "energia odnawialna",
    # health
    "headache": "ból głowy", "a cold": "przeziębienie", "fever": "gorączka", "cough": "kaszel", "sore throat": "ból gardła",
    "medicine": "lekarstwo", "appointment": "wizyta (umówiona)", "injury": "uraz", "stomach ache": "ból brzucha", "plaster": "plaster",
    "temperature": "temperatura / gorączka", "toothache": "ból zęba", "healthy": "zdrowy", "ill": "chory",
    # shopping
    "price": "cena", "cheap": "tani", "expensive": "drogi", "receipt": "paragon", "size": "rozmiar", "try on": "przymierzać",
    "change": "reszta (pieniądze)", "sale": "wyprzedaż", "cash": "gotówka", "credit card": "karta kredytowa", "customer": "klient",
    "changing room": "przymierzalnia", "discount": "zniżka", "pay": "płacić", "queue": "kolejka",
    # verbs
    "run": "biegać", "jump": "skakać", "swim": "pływać", "sing": "śpiewać", "dance": "tańczyć", "read": "czytać", "write": "pisać", "draw": "rysować",
    "eat": "jeść", "drink": "pić", "sleep": "spać", "play": "grać / bawić się", "listen": "słuchać", "speak": "mówić", "open": "otwierać",
    "close": "zamykać", "help": "pomagać", "buy": "kupować", "ride": "jeździć", "climb": "wspinać się",
    # adjectives
    "big": "duży", "small": "mały", "old": "stary", "new": "nowy", "young": "młody", "long": "długi", "short": "krótki", "fast": "szybki", "slow": "wolny",
    "easy": "łatwy", "difficult": "trudny", "loud": "głośny", "quiet": "cichy", "clean": "czysty", "dirty": "brudny",
    "full": "pełny", "empty": "pusty", "heavy": "ciężki", "light": "lekki", "strong": "silny", "weak": "słaby", "friendly": "przyjazny", "funny": "zabawny",
    # pictures
    "flower": "kwiat", "ball": "piłka", "cup": "filiżanka", "star": "gwiazda", "moon": "księżyc", "umbrella": "parasol", "tree": "drzewo",
    "house": "dom", "heart": "serce", "button": "guzik",
}

# fałszywi przyjaciele: (polskie słowo, poprawny angielski, fałszywy przyjaciel, znaczenie fałszywego przyjaciela)
FALSE_FRIENDS = [
    ("aktualnie", "currently", "actually", "właściwie, tak naprawdę"), ("ewentualnie", "possibly", "eventually", "w końcu"),
    ("sympatyczny", "nice / friendly", "sympathetic", "współczujący"), ("ordynarny", "vulgar", "ordinary", "zwykły"),
    ("fabryka", "factory", "fabric", "tkanina"), ("dres", "tracksuit", "dress", "sukienka"), ("pensja", "salary", "pension", "emerytura"),
    ("recepta", "prescription", "receipt", "paragon"), ("lektura", "reading / set book", "lecture", "wykład"), ("data", "date", "data", "dane"),
    ("hazard", "gambling", "hazard", "zagrożenie"), ("chipsy", "crisps", "chips", "frytki"), ("golf (sweter)", "polo neck", "golf", "golf (gra)"),
    ("transparent", "banner", "transparent", "przezroczysty"), ("renta", "disability pension", "rent", "czynsz"), ("fatalny", "terrible", "fatal", "śmiertelny"),
    ("genialny", "brilliant", "genial", "miły, serdeczny"), ("magazyn", "warehouse", "magazine", "czasopismo"), ("klozet", "toilet", "closet", "szafa"),
    ("konkurs", "competition", "concourse", "hala (na dworcu)"), ("ekstra", "great / cool", "extra", "dodatkowy"), ("kontrolować", "check", "control", "kierować, panować nad"),
    ("pupil (ulubieniec)", "favourite", "pupil", "uczeń"), ("apartament", "luxury flat", "apartment", "mieszkanie"), ("lunatyk", "sleepwalker", "lunatic", "wariat"),
    ("parapet", "windowsill", "parapet", "balustrada, murek"),
    ("kemping (namiot)", "campsite", "camping", "biwakowanie"), ("kaucja", "deposit", "caution", "ostrożność"), ("rekord (w sporcie) bić", "break a record", "record", "nagrywać"),
]
FALSE_FRIENDS = [r for r in FALSE_FRIENDS if r[0] != "rekord (w sporcie) bić"]

# phrasal verbs: znaczenie po polsku
PHRASAL_L1 = {
    "look after": "opiekować się", "give up": "poddać się / rzucić", "find out": "dowiedzieć się", "put on": "założyć (ubranie)", "take off": "zdjąć (ubranie)",
    "turn on": "włączyć", "turn off": "wyłączyć", "look up": "sprawdzić (w słowniku)", "get on with": "dogadywać się z",
    "run out of": "skończyć się (zapas)", "come across": "natknąć się na", "set off": "wyruszyć", "pick up": "odebrać (kogoś)",
    "look forward to": "nie móc się doczekać", "grow up": "dorastać", "break down": "zepsuć się (o samochodzie)", "fill in": "wypełnić", "go on": "kontynuować",
    "wake up": "obudzić się", "get up": "wstać", "sit down": "usiąść", "call back": "oddzwonić", "throw away": "wyrzucić",
    "put off": "odłożyć (na później)", "carry on": "kontynuować", "show off": "popisywać się", "make up": "wymyślić", "check in": "zameldować się / odprawić się",
    "turn down": "ściszyć", "look for": "szukać",
}

# typowe błędy Polaków: (poprawne zdanie, [błędne], klucz wyjaśnienia)
ERR = [("I have lived here for three years.", ["I live here since three years.", "I am living here since three years.", "I have lived here since three years."], "since_for"),
       ("I am looking forward to seeing you.", ["I am looking forward to see you.", "I look forward to see you.", "I am looking forward seeing you."], "look_forward"),
       ("She is good at maths.", ["She is good in maths.", "She is strong in maths.", "She is good on maths."], "good_at"),
       ("I didn’t see him yesterday.", ["I haven’t seen him yesterday.", "I didn’t saw him yesterday.", "I have not see him yesterday."], "past"),
       ("He doesn’t like fish.", ["He don’t like fish.", "He doesn’t likes fish.", "He not likes fish."], "ps_neg"),
       ("There are a lot of people here.", ["There is a lot of people here.", "There are a lot of peoples here.", "Here is a lot of people."], "there_are"),
       ("I’m interested in history.", ["I’m interesting in history.", "I’m interested with history.", "I’m interesting of history."], "interested"),
       ("We discussed the problem.", ["We discussed about the problem.", "We discussed on the problem.", "We have discussed about the problem."], "discuss"),
       ("I’m 15 years old.", ["I have 15 years.", "I am 15 years.", "I have 15 years old."], "age"),
       ("If it rains, we will stay at home.", ["If it will rain, we will stay at home.", "If it rains, we stay at home tomorrow.", "If it would rain, we will stay at home."], "if1"),
       ("I play tennis every Saturday.", ["I play every Saturday tennis.", "Every Saturday I tennis play.", "I every Saturday play tennis."], "word_order"),
       ("She explained the problem to me.", ["She explained me the problem.", "She explained to me the problem.", "She has explained me the problem."], "explain"),
       ("My brother is older than me.", ["My brother is older that me.", "My brother is more old than me.", "My brother is older then me."], "than"),
       ("The news is good.", ["The news are good.", "The newses are good.", "The new is good."], "news"),
       ("I need some information.", ["I need some informations.", "I need an information.", "I need many informations."], "information"),
       ("He gave me some good advice.", ["He gave me some good advices.", "He gave me a good advice.", "He gave me many advices."], "advice"),
       ("Everybody knows the answer.", ["Everybody know the answer.", "Everybody are knowing the answer.", "Everybodys know the answer."], "everybody"),
       ("I agree with you.", ["I am agree with you.", "I agree you.", "I’m agreeing you."], "agree"),
       ("He made me laugh.", ["He made me to laugh.", "He made me laughing.", "He made that I laughed."], "make_let"),
       ("I want you to come.", ["I want that you come.", "I want you come.", "I want that you will come."], "want_you"),
       ("How long have you known her?", ["Since when do you know her?", "How long do you know her?", "Since how long do you know her?"], "since_when"),
       ("I’m afraid of spiders.", ["I have fear of spiders.", "I’m afraid from spiders.", "I’m afraid for spiders."], "afraid"),
       ("It depends on the weather.", ["It depends of the weather.", "It depends from the weather.", "It depends about the weather."], "depend"),
       ("I don’t have any money.", ["I don’t have no money.", "I have any money.", "I don’t have nothing money."], "any"),
       ("Can you lend me your pen?", ["Can you borrow me your pen?", "Can I lend your pen?", "Can you borrow your pen to me?"], "lend"),
       ("The people are very friendly.", ["The people is very friendly.", "The peoples are very friendly.", "The people is very friendlys."], "people"),
       ("My mother is a nurse.", ["My mother is nurse.", "My mother is the nurse.", "My mother is an nurse."], "job"),
       ("I’m listening to music.", ["I’m listening music.", "I’m listening a music.", "I’m hearing to music."], "listen"),
       ("We are waiting for the bus.", ["We are waiting on the bus.", "We are waiting the bus.", "We are expecting for the bus."], "wait"),
       ("She told me the truth.", ["She said me the truth.", "She told to me the truth.", "She said to me the truth."], "say_tell"),
       ("I met her two years ago.", ["I met her before two years.", "I have met her two years ago.", "I met her since two years."], "ago"),
       ("She has long hair.", ["She has long hairs.", "She has a long hair.", "She have long hairs."], "hair"),
       ("We bought some new furniture.", ["We bought some new furnitures.", "We bought a new furniture.", "We bought many new furnitures."], "furniture"),
       ("I have a lot of homework tonight.", ["I have a lot of homeworks tonight.", "I have many homeworks tonight.", "I have a homework tonight."], "homework"),
       ("She is married to a doctor.", ["She is married with a doctor.", "She is married a doctor.", "She is married at a doctor."], "married"),
       ("We arrived in London at six.", ["We arrived to London at six.", "We arrived at London at six.", "We arrived London at six."], "arrive"),
       ("He broke his arm.", ["He broke the arm.", "He broke him arm.", "He broke himself the arm."], "possessive"),
       ("I’m used to getting up early.", ["I’m used to get up early.", "I use to getting up early.", "I’m using to get up early."], "used_to")]

# sytuacje: te same klucze co en_read.Read.SIT; typowe błędy Polaków
SIT = [
    ("cola", "Can I have a cola, please?", ["Give me a cola.", "I take a cola.", "Where is a cola?"]),
    ("late", "Sorry I’m late.", ["Sorry, I’m early.", "You are late.", "Sorry for late."]),
    ("way_station", "Excuse me, how do I get to the station?", ["Where are you, station?", "Excuse me, is this a station?", "Go to the station!"]),
    ("price", "How much is this?", ["How many is this?", "How much costs this?", "How much does this cost it?"]),
    ("name", "What’s your name?", ["How are you called?", "How do you call yourself?", "What is your call?"]),
    ("repeat", "Could you say that again, please?", ["Can you repeat again, please?", "Say it new!", "What do you mean with that?"]),
    ("spell", "How do you spell that?", ["How do you letter that?", "How is the spelling from that?", "What is the spell?"]),
    ("help", "Can you help me, please?", ["Help me now!", "Can I help you, please?", "Do you need help?"]),
    ("birthday", "Happy birthday!", ["A hundred years!", "Good birthday!", "All the best to birthday!"]),
    ("toilet", "Excuse me, where is the toilet?", ["Excuse me, where is the WC-room?", "Where can I make toilet?", "Toilet is where?"]),
    ("open_window", "Can I open the window, please?", ["Open the window!", "Can you open, please?", "Can I to open the window?"]),
    ("understand", "Sorry, I don’t understand.", ["Sorry, I don’t know you.", "Sorry, I not understand.", "Sorry, I am not understanding nothing."]),
    ("meet", "Nice to meet you.", ["Nice to meat you.", "Good to see you again.", "I meet you nice."]),
    ("thanks", "Thank you very much.", ["Thank you very well.", "Many thanks very.", "Please very much."]),
    ("weather", "What’s the weather like today?", ["How is the weather like today?", "What weather is it today?", "Is today weather?"]),
    ("hungry", "I’m hungry.", ["I have hunger.", "I am hunger.", "It is me hungry."]),
    ("cold_room", "I’m cold.", ["It is me cold.", "I have cold.", "To me is cold."]),
    ("age", "I’m thirteen years old.", ["I have thirteen years.", "I am thirteen years.", "I have thirteen years old."]),
    ("like_better", "I prefer tea to coffee.", ["I prefer tea than coffee.", "I like more tea than coffee.", "I prefer tea from coffee."]),
    ("look_forward", "I’m looking forward to seeing you.", ["I’m looking forward to see you.", "I can’t wait to seeing you.", "I look forward you."]),
    ("borrow", "Can I borrow your bike?", ["Can I lend your bike?", "Can you borrow me your bike?", "Give your bike me."]),
    ("since_years", "I have lived here for three years.", ["I live here since three years.", "I live here from three years.", "I am living here since three years."]),
    ("become", "I’d like to become a vet.", ["I’d like to become vet.", "I want become a vet.", "I’d like to be become a vet."]),
    ("get_present", "I got a bike for my birthday.", ["I have got a bike for my birthday last year.", "I got a bike on my birthday present.", "I became a bike for my birthday."]),
    ("mobile", "Can I use your mobile phone?", ["Can I use your komórka?", "Can I use your cell?", "Can I take your telephone mobile?"]),
    ("ticket", "A single ticket to London, please.", ["One ticket London.", "A ticket in one side to London, please.", "A normal ticket for London, please."]),
    ("menu", "Could we see the menu, please?", ["Could we see the card, please?", "Give us the food list.", "Can we look the menu?"]),
    ("cheaper", "Have you got anything cheaper?", ["Have you got something more cheap?", "Is there cheaper?", "Make it cheaper, please."]),
    ("ill", "I don’t feel well.", ["I don’t feel me well.", "I feel myself bad.", "I am not good feeling."]),
    ("agree", "I agree with you.", ["I am agree with you.", "I agree to you.", "I give you right."]),
    ("opinion", "In my opinion, it’s a great idea.", ["According to me, it’s a great idea.", "In my meaning, it’s a great idea.", "My opinion is a great idea."]),
    ("wait", "Can you wait a moment, please?", ["Wait you a moment!", "Can you wait on a moment?", "You can wait a moment!"]),
]

DIA_FIX = {"I’m from Germany.": "I’m from Poland."}

T.update({
    "phrasal_q": "Uzupełnij phrasal verb ({de}):", "phrasal": "{w} = {de}. Partykuła zmienia znaczenie: {s}",
    "wf_noun": "Jaki rzeczownik pochodzi od „{w}”?", "wf_adj": "Jaki przymiotnik pochodzi od „{w}”?", "wf_opp": "Jakie jest przeciwieństwo „{w}”?",
    "wf_person": "Jak nazywa się osoba związana z „{w}”?",
    "wf_e_noun": "{w} → {form}. Rzeczowniki tworzymy często z -tion, -ment, -ness, -ity, -dom, -ship lub -hood.",
    "wf_e_adj": "{w} → {form}. Przymiotniki tworzymy często z -ful, -ous, -able, -al lub -y.",
    "wf_e_opp": "{w} → {form}. Przeciwieństwa tworzymy z un-, in-, im-, il-, ir-, dis- lub mis-; który przedrostek pasuje, trzeba zapamiętać.",
    "wf_e_person": "{w} → {form}. Nazwy osób tworzymy z -er, -or, -ist lub -ian.",
    "part_q": "Które zdanie z imiesłowem znaczy to samo? „{s}”",
    "part_pres": "Znaczenie czynne (who is … / who …): present participle (-ing): {s}",
    "part_past": "Znaczenie bierne (which was … / which are …): past participle (trzecia forma): {s}",
    "part_adv": "Zdanie podrzędne zmienia się w formę -ing, gdy obie części mają ten sam podmiot (przeczenie: Not + -ing): {s}",
    "part_adv_perf": "Czynność wcześniejsza (after he had …): Having + trzecia forma: {s}",
    "coll": "Stałe połączenie wyrazów (kolokacja), którego uczymy się w całości: {s}",
    "wish_now": "Życzenie dotyczące teraźniejszości: I wish + past simple (przy be często were): {s}",
    "wish_past": "Żal dotyczący przeszłości: I wish + past perfect (had + trzecia forma): {s}",
    "wish_would": "Irytacja zachowaniem innej osoby: I wish + would + forma podstawowa: {s}",
    "report_time": "Mowa zależna: {d}",
    "rs_time": "W mowie zależnej często zmieniają się określenia czasu i miejsca: {w} → {form}.",
    "formal_q": "Które sformułowanie pasuje do formalnego listu lub e-maila?",
    "formal_greet": "Formalny zwrot, gdy nie znasz nazwiska: {s}",
    "formal_close_ff": "Po „Dear Sir or Madam” kończymy „Yours faithfully”: {s}",
    "formal_close_s": "Po „Dear Mr/Ms …” (z nazwiskiem) kończymy „Yours sincerely”: {s}",
    "formal_purpose": "Cel listu podajemy uprzejmie i pełnym zdaniem: {s}",
    "formal_end": "Typowe formalne zakończenie: {s}",
    "formal_request": "Uprzejma prośba z would/could zamiast polecenia: {s}",
    "formal_decline": "Uprzejma odmowa z „I am afraid …” i bez skrótów: {s}",
    "formal_thanks": "Formalne podziękowanie z odniesieniem do listu: {s}",
    "formal_complain": "Rzeczowa skarga bez niegrzecznych słów: {s}",
    "formal_attach": "Formalna informacja o załączniku: {s}",
    "formal_apology": "Formalne przeprosiny z „apologise”: {s}",
    "formal_offer": "Formalna propozycja odpowiedzi na pytania: {s}",
    "err_since_for": "since z punktem w czasie, for z okresem; „od … (do teraz)” → present perfect: {s}",
    "err_look_forward": "look forward to + -ing (to jest tu przyimkiem): {s}",
    "err_good_at": "good at = dobry z/w: {s}", "err_past": "Z yesterday stoi past simple; po did jest forma podstawowa: {s}",
    "err_ps_neg": "he/she/it: doesn’t + forma podstawowa (bez -s): {s}", "err_there_are": "„jest / są” = there is/there are; people to liczba mnoga: {s}",
    "err_interested": "interested in = zainteresowany czymś (interesting = interesujący): {s}", "err_discuss": "discuss stoi bez about: {s}",
    "err_age": "Wiek podajemy z be: I’m 15 (years old), nie „I have 15 years”: {s}", "err_if1": "W zdaniu z if nie ma will: {s}",
    "err_word_order": "Szyk zdania: podmiot – orzeczenie – dopełnienie/miejsce – sposób – czas: {s}", "err_explain": "explain something to somebody: {s}",
    "err_than": "W porównaniu stoi than (nie as ani then): {s}", "err_news": "news jest po angielsku w liczbie pojedynczej: {s}",
    "err_information": "information nie ma liczby mnogiej ani przedimka a: {s}", "err_advice": "advice nie ma liczby mnogiej; „jedna rada” = a piece of advice: {s}",
    "err_used_to": "be used to + -ing = być przyzwyczajonym do: {s}", "err_everybody": "everybody łączy się z czasownikiem w liczbie pojedynczej: {s}",
    "err_agree": "agree to czasownik, więc bez am: I agree with you: {s}", "err_make_let": "make/let + osoba + forma podstawowa bez to: {s}",
    "err_want_you": "want + osoba + to + forma podstawowa (nie want that): {s}", "err_afraid": "afraid of = bać się czegoś: {s}",
    "err_depend": "depend on = zależeć od: {s}", "err_enjoy": "enjoy potrzebuje dopełnienia; o sobie: enjoy yourself: {s}",
    "err_any": "W angielskim nie ma podwójnego przeczenia: don’t … any: {s}", "err_lend": "lend = pożyczyć komuś, borrow = pożyczyć od kogoś: {s}",
    "err_people": "people to liczba mnoga: people are: {s}", "err_job": "Przed nazwą zawodu angielski wymaga a/an: {s}",
    "err_since_when": "„od kiedy?” = How long have you …? (present perfect): {s}",
    "err_listen": "listen to (słuchać kogoś/czegoś): {s}", "err_wait": "wait for (czekać na kogoś): {s}",
    "err_say_tell": "tell + osoba; say bez osoby: {s}", "err_ago": "„… temu” = … ago, z past simple: {s}",
    "err_hair": "hair jest niepoliczalne (włosy): {s}", "err_furniture": "furniture jest niepoliczalne (meble): {s}",
    "err_homework": "homework jest niepoliczalne (zadanie domowe): {s}", "err_married": "„żonaty z / zamężna z” = married to: {s}",
    "err_arrive": "arrive at (konkretne miejsce) / arrive in (miasto, kraj): {s}", "err_possessive": "Przy częściach ciała angielski używa zaimka dzierżawczego: {s}",
    "mperf_must": "must have + trzecia forma = musiał … (pewne przypuszczenie o przeszłości): {s}",
    "mperf_cant": "can’t have + trzecia forma = nie mógł … (to niemożliwe): {s}",
    "mperf_might": "might/may have + trzecia forma = mógł … (może): {s}",
    "mperf_should": "should have + trzecia forma = powinien był … (krytyka, żal): {s}",
    "mperf_shouldnt": "shouldn’t have + trzecia forma = nie powinien był …: {s}",
    "mperf_could": "could have + trzecia forma = mógł był … (niewykorzystana możliwość): {s}",
    "num_sum": "Policz po angielsku:", "num_sum_e": "{s} – po angielsku: {w}",
    "err_when_as": "Dla okresu w przeszłości („kiedy byłem …”) używamy when: {s}",
})

T.update({
    "adv_choose": "Które zdanie jest poprawne?",
    "rv_q": "Przekaż z odpowiednim czasownikiem relacjonującym: {d}",
    "pr_q": "Przekształć na stronę bierną z czasownikiem relacjonującym: {d}",
    "inv": "Gdy na początku zdania stoi słowo przeczące lub ograniczające (never, rarely, little, at no time, under no circumstances …), stosujemy szyk pytający (czasownik posiłkowy przed podmiotem): {s}",
    "inv_only": "Po Only then / Only when / Only by / Not until na początku zdania zdanie główne ma szyk pytający: {s}",
    "inv_notonly": "Not only na początku: czasownik posiłkowy przed podmiotem, potem but … also: {s}",
    "inv_nosooner": "No sooner … than / Hardly … when / Scarcely … when + past perfect z inwersją (ledwo … gdy): {s}",
    "inv_so": "So + przymiotnik na początku: czasownik przed podmiotem, potem that: {s}",
    "inv_cond": "Formalny okres warunkowy bez if: Had, Should lub Were na początku zdania: {s}",
    "cleft_it": "Wyróżnienie z It is/was … that/who (cleft sentence): wyróżniona część stoi po It is/was: {s}",
    "cleft_what": "Wyróżnienie z What/All …, potem is/was: To, czego potrzebuję, to … = What I need is …: {s}",
    "mixed_pn": "Mieszany okres warunkowy: warunek w przeszłości (if + past perfect), skutek teraz (would + forma podstawowa): {s}",
    "mixed_np": "Mieszany okres warunkowy: stały warunek teraz (if + past simple), skutek w przeszłości (would have + trzecia forma): {s}",
    "unreal_time": "It’s (high/about) time + podmiot + past simple = najwyższy czas, żeby …: {s}",
    "unreal_rather": "I’d rather + inna osoba + past simple = wolałbym, żebyś …: {s}",
    "unreal_rather_self": "I’d rather + forma podstawowa (bez to), gdy chodzi o ciebie samego: {s}",
    "unreal_better": "had better (’d better) + forma podstawowa bez to = lepiej, żebyś …: {s}",
    "unreal_asif": "as if / as though + past simple (teraźniejszość) lub past perfect (przeszłość) dla czegoś nieprawdziwego: {s}",
    "unreal_suppose": "Suppose / Imagine + past simple dla sytuacji wyobrażonej, potem would: {s}",
    "fperf": "Future perfect (will have + trzecia forma): do pewnego momentu w przyszłości coś będzie zakończone, często z by: {s}",
    "fprog": "Future continuous (will be + -ing): w pewnym momencie w przyszłości coś będzie trwało: {s}",
    "rv_ing": "deny, admit, suggest + forma -ing: {s}",
    "rv_to": "offer, refuse, promise, agree, threaten + to + forma podstawowa: {s}",
    "rv_obj": "advise, ask, tell, warn, order, remind, beg, allow, encourage + osoba + (not) to + forma podstawowa: {s}",
    "rv_prep": "Czasownik + przyimek (apologise for, accuse of, congratulate on, insist on, dream of) + forma -ing: {s}",
    "rv_that": "complain, claim + that + następstwo czasów (past simple → past perfect): {s}",
    "pr_inf": "Strona bierna z czasownikiem relacjonującym: podmiot + is said/believed/expected + to + forma podstawowa (równocześnie lub później): {s}",
    "pr_perf": "Gdy zdarzenie było wcześniej niż mówienie lub myślenie: to have + trzecia forma (w stronie biernej: to have been + trzecia forma): {s}",
    "pr_prog": "Dla czynności, która właśnie trwa: to be + -ing: {s}",
    "pr_it": "Konstrukcja bezosobowa: It is said/thought/known that … (mówi się, że …): {s}",
    "dc_contrast": "Kontrast: however, on the other hand, whereas: {s}",
    "dc_add": "Dodawanie: furthermore, moreover, in addition, what is more: {s}",
    "dc_result": "Skutek: as a result, therefore, so: {s}",
    "dc_cause": "Przyczyna: because, since + zdanie; because of, due to + rzeczownik: {s}",
    "dc_concession": "Przyzwolenie: although, even though + zdanie; despite, in spite of + rzeczownik; nevertheless na początku zdania: {s}",
    "dc_example": "Przykład: for example, for instance, such as: {s}",
    "dc_conclusion": "Podsumowanie: in conclusion, all things considered, to sum up: {s}",
    "dc_purpose": "Cel: so that + zdanie, in order to + forma podstawowa: {s}",
    "dc_condition": "Warunek: unless (= if not), provided that: {s}",
})
THEME.update({"global": "globalizacja i migracja", "economy": "gospodarka i finanse"})
PL.update({
    "globalisation": "globalizacja", "migration": "migracja", "refugee": "uchodźca", "immigrant": "imigrant",
    "asylum": "azyl", "border": "granica", "citizenship": "obywatelstwo", "human rights": "prawa człowieka",
    "developing country": "kraj rozwijający się", "inequality": "nierówność", "free trade": "wolny handel", "multinational company": "korporacja międzynarodowa",
    "cultural diversity": "różnorodność kulturowa", "identity": "tożsamość", "integration": "integracja", "prejudice": "uprzedzenie",
    "minority": "mniejszość", "emigrate": "emigrować", "native speaker": "rodzimy użytkownik języka", "heritage": "dziedzictwo",
    "economy": "gospodarka", "inflation": "inflacja", "unemployment": "bezrobocie", "tax": "podatek", "income": "dochód",
    "profit": "zysk", "debt": "dług", "loan": "pożyczka / kredyt", "interest rate": "stopa procentowa", "budget": "budżet",
    "consumer": "konsument", "supply and demand": "podaż i popyt", "market": "rynek", "investment": "inwestycja",
    "shareholder": "akcjonariusz", "recession": "recesja", "wage": "wynagrodzenie (godzinowe)", "economic growth": "wzrost gospodarczy",
    "industry": "przemysł", "bankruptcy": "upadłość",
})


class Pack:
    FALSE_FRIENDS = FALSE_FRIENDS
    PHRASAL_L1 = PHRASAL_L1
    ERR = ERR
    SIT = SIT
    DIA_FIX = DIA_FIX
    lang = "pl"
    T = T

    def t(self, k, **kw):
        s = T[k]
        return s.format(**kw) if kw else s

    def word(self, w):
        return PL.get(w)

    def theme(self, th):
        return THEME[th]

    def adj_kind(self, a):
        from en_core import ADJ
        c = ADJ[a][0]
        if a in ("good", "bad", "far"):
            return "irr"
        if c.startswith("more "):
            return "long"
        if a.endswith("y"):
            return "y"
        if a.endswith("e"):
            return "e"
        if c.endswith(a[-1] * 2 + "er"):
            return "double"
        return "short"

    def clock(self, h, m):
        from pl_common import zegar
        return zegar(h % 12 or 12, m)

    def label_svg(self, svg):
        return svg


P = Pack()
