# -*- coding: utf-8 -*-
"""Sprachbausteine: short letters and e-mails with gaps (DTZ / Goethe B1 style).
One question = one gap; the other gaps are already filled in.
Gap syntax: [[answer|wrong|wrong|wrong|explanation]]."""
import re
from de_b1_c import person, liebe, geehrt, date, hm, eur, mc, text, CITY, WD, FN, MN

GAP = re.compile(r"\[\[([^\]]+)\]\]")


def du_gruss(p):
    return ("Liebe " if p["g"] == "f" else "Lieber ") + p["first"]


# each template: fn(R) -> (title, body with [[...]] gaps, signature)
def t_einladung(R):
    a, b = person(R), person(R)
    d = R.choice(WD[4:6])
    body = ("%s,<br>am %s [[werde|wird|bin|habe|Futur: ich werde + Infinitiv]] ich 30 Jahre alt. Deshalb möchte ich dich herzlich zu meiner Party "
            "[[einladen|einlade|eingeladen|einzuladen|Nach „möchte“ steht der Infinitiv am Ende.]]. Wir feiern [[in|an|auf|zu|„in“ + Dativ: in meiner Wohnung]] meiner Wohnung, "
            "die Party beginnt [[um|am|im|seit|Uhrzeit → „um“]] %s. Kannst du mir bis Mittwoch sagen, [[ob|dass|wenn|weil|indirekte Ja/Nein-Frage → „ob“]] du kommst? "
            "Ich würde mich sehr [[freuen|freue|gefreut|Freude|„würde“ + Infinitiv]]!<br>Viele Grüße<br>%s") % (du_gruss(b), d, hm(R.choice([19, 20])), a["first"])
    return "E-Mail an eine Freundin / einen Freund", body


def t_absage(R):
    a, b = person(R), person(R)
    body = ("%s,<br>vielen Dank [[für|über|von|auf|danke für + Akkusativ]] deine Einladung zum Grillfest am Samstag. Leider kann ich nicht kommen, "
            "[[weil|denn|deshalb|trotzdem|Das Verb steht am Ende → Nebensatz mit „weil“]] meine Eltern mich an diesem Wochenende besuchen. "
            "Ich habe sie schon lange nicht mehr [[gesehen|sehen|gesieht|sah|Perfekt: haben + Partizip II]]. "
            "Vielleicht können wir uns nächste Woche [[treffen|getroffen|trifft|treffe|Modalverb + Infinitiv]]? Ich rufe dich [[an|auf|ab|mit|anrufen ist trennbar: Ich rufe dich an.]].<br>"
            "Liebe Grüße<br>%s") % (du_gruss(b), a["first"])
    return "E-Mail an eine Freundin / einen Freund", body


def t_vermieter(R):
    a, v = person(R), person(R)
    body = ("%s,<br>ich wohne seit drei Jahren in Ihrem Haus in der %s. Ich schreibe Ihnen, [[weil|denn|obwohl|damit|Grund + Verb am Ende]] die Heizung in meinem Bad seit "
            "einer Woche nicht mehr [[funktioniert|funktionieren|funktionierte|funktionierst|Nebensatz, Subjekt „die Heizung“ → 3. Person Singular]]. Es ist sehr kalt, "
            "[[besonders|besondere|besonderen|Besonderheit|Adverb: besonders]] am Morgen. Könnten Sie bitte einen Handwerker [[schicken|schickt|geschickt|schickte|Modalverb im Konjunktiv II + Infinitiv]]? "
            "Ich bin jeden Tag [[ab|seit|zwischen|während|ab + Uhrzeit = von … an]] %s zu Hause.<br>Mit freundlichen Grüßen<br>%s %s") % (
        geehrt(v), R.choice(["Gartenstraße 12", "Bahnhofstraße 5", "Lindenweg 8", "Schillerstraße 21", "Ringstraße 3"]), hm(R.choice([15, 16, 17])), a["first"], a["last"])
    return "Brief an den Vermieter / die Vermieterin", body


def t_kurs(R):
    a, v = person(R), person(R)
    body = ("%s,<br>in der Zeitung habe ich Ihre Anzeige [[für|über|an|zu|eine Anzeige für + Akkusativ]] den Abendkurs „Deutsch im Beruf“ gelesen. Ich interessiere mich "
            "sehr [[dafür|davon|darauf|daran|sich interessieren für → dafür]]. Leider habe ich noch einige Fragen. Wie [[viel|viele|lang|oft|Preis → wie viel]] kostet der Kurs? "
            "Und gibt es eine Prüfung [[am|im|um|an|am Ende]] Ende? Ich arbeite bis 17 Uhr. Deshalb [[kann|könne|kannst|können|„ich“ + Modalverb]] ich erst ab 18 Uhr. "
            "Ich [[würde|wäre|hätte|wurde|höfliche Bitte: würde + Infinitiv]] mich über eine schnelle Antwort freuen.<br>Mit freundlichen Grüßen<br>%s %s") % (geehrt(v), a["first"], a["last"])
    return "E-Mail an eine Sprachschule", body


def t_krank(R):
    a, v = person(R), person(R)
    body = ("%s,<br>leider muss ich Ihnen mitteilen, [[dass|ob|was|weil|Inhalt einer Mitteilung → dass]] ich heute nicht zur Arbeit kommen kann. Ich habe seit gestern Abend "
            "hohes Fieber und war heute Morgen [[beim|bei|zum|im|bei + dem = beim Arzt]] Arzt. Er hat mich für drei Tage krankgeschrieben. Die Bescheinigung schicke ich "
            "Ihnen [[morgen|gestern|vorgestern|letzte Woche|Zukunft → morgen]] per Post. Könnten Sie bitte meiner Kollegin %s Bescheid [[sagen|sagt|gesagt|sage|Konjunktiv II von „können“ + Infinitiv]]? "
            "Sie kann meine Termine [[übernehmen|übernimmt|übernommen|übernahm|Modalverb + Infinitiv]].<br>Mit freundlichen Grüßen<br>%s %s") % (geehrt(v), person(R, "f")["first"], a["first"], a["last"])
    return "E-Mail an den Chef / die Chefin", body


def t_umzug(R):
    a, b = person(R), person(R)
    c = R.choice(CITY)
    body = ("%s,<br>stell dir vor: Ich [[bin|habe|werde|war|umziehen → Perfekt mit „sein“]] umgezogen! Seit zwei Wochen wohne ich jetzt in %s. Die neue Wohnung ist "
            "[[größer|groß|größte|am größten|Vergleich → Komparativ]] als die alte und hat einen schönen Balkon. Meine Nachbarn sind sehr nett. Gestern [[hat|ist|wurde|haben|helfen → Perfekt mit „haben“]] "
            "mir eine Nachbarin beim Aufbauen der Möbel geholfen. Hast du Lust, mich bald [[zu|um|für|–|Infinitiv mit „zu“ nach „Lust haben“]] besuchen? "
            "Du kannst gern bei mir [[übernachten|übernachtest|übernachtet|zu übernachten|Modalverb + Infinitiv ohne „zu“]].<br>Bis bald<br>%s") % (du_gruss(b), c, a["first"])
    return "E-Mail an eine Freundin / einen Freund", body


def t_reklamation(R):
    a = person(R)
    thing = R.choice([("einen Wasserkocher", "Der Wasserkocher"), ("einen Toaster", "Der Toaster"), ("einen Föhn", "Der Föhn")])
    body = ("Sehr geehrte Damen und Herren,<br>am %s habe ich in Ihrem Online-Shop %s bestellt. Das Paket ist gestern [[angekommen|ankommen|angekommt|kam an|Perfekt von ankommen]]. "
            "Leider funktioniert das Gerät nicht. %s wird nicht warm, [[obwohl|weil|damit|denn|Gegensatz → obwohl]] ich alles nach der Anleitung gemacht habe. "
            "Ich möchte das Gerät [[zurückschicken|zurückgeschickt|schicke zurück|zurückzuschicken|Modalverb + Infinitiv]] und bitte Sie um mein Geld. Können Sie mir sagen, "
            "[[wie|wer|dass|was|Frage nach der Art → wie]] ich das machen soll? [[Vielen|Viele|Vieles|Vieler|Vielen Dank]] Dank im Voraus.<br>Mit freundlichen Grüßen<br>%s %s") % (
        date(R), thing[0], thing[1], a["first"], a["last"])
    return "E-Mail an einen Online-Shop", body


def t_schule(R):
    a, v = person(R), person(R)
    kid = R.choice(FN + MN)
    body = ("%s,<br>%s %s kann morgen leider nicht am Schulausflug [[teilnehmen|teilnimmt|teilgenommen|nimmt teil|Modalverb + Infinitiv]]. "
            "%s hat einen wichtigen Termin [[beim|im|vom|am|bei + dem → beim]] Zahnarzt, den wir nicht verschieben können. Gibt es an diesem Tag "
            "Unterricht in [[einer|einem|eine|einen|in + Dativ, „Klasse“ ist feminin]] anderen Klasse? Dann kann %s morgen in die Schule kommen. "
            "Bitte [[geben|gebt|gibst|gegeben|Sie-Form: Bitte geben Sie …]] Sie mir kurz Bescheid.<br>Mit freundlichen Grüßen<br>%s %s") % (
        geehrt(v), "mein Sohn" if kid in MN else "meine Tochter", kid, "Er" if kid in MN else "Sie", "er" if kid in MN else "sie", a["first"], a["last"])
    return "Brief an die Klassenlehrerin / den Klassenlehrer", body


def t_reise(R):
    a, b = person(R), person(R)
    c = R.choice(["Wien", "Prag", "Amsterdam", "Rom", "Kopenhagen", "Barcelona"])
    body = ("%s,<br>viele Grüße aus %s! Wir sind seit Montag hier und das Wetter ist [[wunderbar|wunderbare|wunderbaren|Wunder|prädikatives Adjektiv ohne Endung]]. "
            "Gestern [[haben|sind|hatten|werden|besuchen → Perfekt mit „haben“]] wir ein Museum besucht und am Abend sind wir am Fluss spazieren gegangen. "
            "Das Hotel liegt [[direkt|direkte|direkten|Direktheit|Adverb]] im Zentrum, deshalb können wir fast alles zu Fuß erreichen. Morgen machen wir eine Bootstour, "
            "[[wenn|als|wann|ob|Bedingung → wenn]] es nicht regnet. Ich bringe dir [[etwas|etwa|ein|einige|etwas = ein kleines Geschenk]] Schönes mit!<br>Bis bald<br>%s") % (du_gruss(b), c, a["first"])
    return "Postkarte an eine Freundin / einen Freund", body


def t_termin(R):
    a = person(R)
    d = R.choice(WD[:5])
    body = ("Sehr geehrte Damen und Herren,<br>ich habe am %s um %s einen Termin bei Frau Dr. %s. Leider kann ich an diesem Tag nicht kommen, "
            "[[weil|denn|deshalb|aber|Verb am Ende → weil]] ich kurzfristig eine Dienstreise machen muss. [[Könnten|Konnten|Können|Kann|höfliche Bitte → Könnten Sie …]] Sie mir bitte "
            "einen neuen Termin geben? Am besten passt es mir [[in|im|an|um|„in der nächsten Woche“]] der nächsten Woche am Vormittag. Sie [[erreichen|erreicht|erreichst|erreichten|Sie-Form, Präsens]] "
            "mich unter der Nummer 0176 4485210. [[Entschuldigen|Entschuldigung|Entschuldige|Entschuldigt|Sie-Form: Entschuldigen Sie …]] Sie bitte die Umstände.<br>Mit freundlichen Grüßen<br>%s %s") % (
        d, hm(R.choice([8, 9, 10, 11, 14, 15])), R.choice(["Wagner", "Lehmann", "Krause", "Sommer", "Brandt"]), a["first"], a["last"])
    return "E-Mail an eine Arztpraxis", body


def t_verein(R):
    a = person(R)
    sport = R.choice(["Volleyball", "Tischtennis", "Badminton", "Schwimmen", "Laufen"])
    body = ("Sehr geehrte Damen und Herren,<br>ich bin vor kurzem nach %s gezogen und suche einen Sportverein. Ich spiele seit vielen Jahren %s und möchte gern in einer Gruppe "
            "[[trainieren|trainiert|trainierte|zu trainieren|Modalverb + Infinitiv]]. Auf Ihrer Internetseite habe ich gelesen, [[dass|ob|was|wenn|Inhalt → dass]] Sie auch Kurse für Erwachsene anbieten. "
            "Wann [[finden|findet|fand|gefunden|„die Kurse“ ist Plural]] die Kurse statt? Kann man zuerst ein Probetraining [[machen|macht|gemacht|zu machen|Modalverb + Infinitiv]]? "
            "Ich freue mich [[auf|für|an|zu|Zukunft → sich freuen auf]] Ihre Antwort.<br>Mit freundlichen Grüßen<br>%s %s") % (R.choice(CITY), sport, a["first"], a["last"])
    return "E-Mail an einen Sportverein", body


def t_dank(R):
    a, b = person(R), person(R)
    body = ("%s,<br>ich möchte mich noch einmal herzlich [[für|über|an|bei|sich bedanken für + Akkusativ]] deine Hilfe beim Umzug bedanken. Ohne dich [[hätte|wäre|würde|habe|Konjunktiv II Vergangenheit: hätte … geschafft]] "
            "ich das nie an einem Tag geschafft. Jetzt ist die Wohnung fast fertig, nur die Lampen hängen noch nicht. Am Sonntag gebe ich eine kleine Party für alle, "
            "[[die|der|das|denen|Relativpronomen, Plural, Nominativ]] mir geholfen haben. Ich hoffe, du hast Zeit! Bring doch deinen Bruder [[mit|an|zu|ein|mitbringen ist trennbar]].<br>"
            "Herzliche Grüße<br>%s") % (du_gruss(b), a["first"])
    return "E-Mail an eine Freundin / einen Freund", body


def t_amt(R):
    a = person(R)
    body = ("Sehr geehrte Damen und Herren,<br>ich habe [[letzten|letzte|letztes|letzter|„Monat“ ist maskulin → letzten Monat]] Monat einen Antrag auf Wohngeld gestellt. Bis heute habe ich "
            "aber noch keine Antwort [[bekommen|bekommt|bekam|gekommen|Perfekt von bekommen]]. Können Sie mir bitte sagen, wie lange die Bearbeitung noch [[dauert|dauern|gedauert|dauerte|Nebensatz, Verb am Ende]]? "
            "Ich brauche die Information, [[weil|damit|obwohl|denn|Grund → weil]] ich meine Miete planen muss. Falls noch Unterlagen fehlen, schicke ich sie Ihnen [[gern|gernst|gerner|gernig|gern = mit Freude]].<br>"
            "Mit freundlichen Grüßen<br>%s %s") % (a["first"], a["last"])
    return "Brief an ein Amt", body


def t_nachbar(R):
    a = person(R)
    body = ("Liebe Nachbarinnen und Nachbarn,<br>am Samstag feiere ich meinen Geburtstag. Es kann ein bisschen [[lauter|laut|lautesten|am lautesten|Vergleich: lauter als sonst]] werden als sonst. "
            "Ich [[bitte|bittet|gebeten|bat|„ich“ + bitte]] Sie schon jetzt um Entschuldigung. Spätestens [[um|am|im|ab|Uhrzeit → um]] 23 Uhr machen wir die Musik leiser. "
            "Wenn Sie Lust haben, können Sie gern auf ein Stück Kuchen [[vorbeikommen|vorbeikommt|vorbeigekommen|kommen vorbei|Modalverb + Infinitiv]]. Ich wohne im [[dritten|dritte|drei|dritter|im dritten Stock]] Stock.<br>"
            "Viele Grüße<br>%s %s") % (a["first"], a["last"])
    return "Aushang im Treppenhaus", body


TEMPLATES = [t_einladung, t_absage, t_vermieter, t_kurs, t_krank, t_umzug, t_reklamation, t_schule, t_reise, t_termin, t_verein, t_dank, t_amt, t_nachbar]
INFORMAL = [t_einladung, t_absage, t_umzug, t_reise, t_dank, t_nachbar]
FORMAL = [t_vermieter, t_kurs, t_krank, t_reklamation, t_schule, t_termin, t_verein, t_amt]


def sb_maker(templates):
    def mk(R, lv):
        title, body = R.choice(templates)(R)
        gaps = GAP.findall(body)
        k = R.randrange(len(gaps))
        out, num = [], [0]

        def rep(m):
            i = num[0]
            num[0] += 1
            parts = m.group(1).split("|")
            if i == k:
                return "<b>(%d) ____</b>" % (i + 1)
            return parts[0]
        filled = GAP.sub(rep, body)
        parts = gaps[k].split("|")
        ans, wr, why = parts[0], parts[1:4], parts[4]
        q = "%s %s Was passt in Lücke (%d)?" % (title + ":", text(filled), k + 1)
        return mc(q, ans, wr, "Richtig: „%s“. %s" % (ans, why))
    return mk


MAKERS = dict(sb_all=sb_maker(TEMPLATES), sb_informal=sb_maker(INFORMAL), sb_formal=sb_maker(FORMAL))
