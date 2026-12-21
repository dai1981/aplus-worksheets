# -*- coding: utf-8 -*-
"""Einbürgerungstest, Teil 3: Mensch und Gesellschaft (drv.py de-cit mensch-und-gesellschaft)."""
import drv
import de_cit_c as C
from sci_common import item


def U(*a, **k):
    return drv.U("de-cit", *a, **k)


# ================================================================ 1. Religion und Toleranz
FEST = [
    ("Weihnachten", "Christentum"), ("Ostern", "Christentum"), ("Pfingsten", "Christentum"), ("Christi Himmelfahrt", "Christentum"),
    ("Chanukka", "Judentum"), ("Jom Kippur", "Judentum"), ("Pessach", "Judentum"), ("Rosch ha-Schana", "Judentum"),
    ("Ramadan", "Islam"), ("Fest des Fastenbrechens", "Islam"), ("Opferfest", "Islam"),
    ("Diwali", "Hinduismus"), ("Vesakh", "Buddhismus"),
]
HAUS = [
    ("Kirche", "Gotteshaus der Christen"), ("Synagoge", "Gotteshaus der Juden"), ("Moschee", "Gebetshaus der Muslime"),
    ("Tempel", "Gebetshaus zum Beispiel im Hinduismus oder Buddhismus"), ("Pfarrer", "Geistlicher in der evangelischen oder katholischen Kirche"),
    ("Rabbiner", "religiöser Lehrer im Judentum"), ("Imam", "Vorbeter in der Moschee"),
]
G_REL = {
    "durch die Glaubensfreiheit erlaubt": ["eine Religion wechseln", "keiner Religion angehören", "ein Gebetshaus besuchen", "religiöse Feste feiern",
                                           "aus der Kirche austreten", "religiöse Kleidung tragen"],
    "in Deutschland nicht erlaubt": ["jemanden zu einer Religion zwingen", "Gotteshäuser beschädigen", "Menschen wegen ihrer Religion schlagen",
                                     "zu Hass gegen Gläubige aufrufen", "Kinder wegen ihres Glaubens von der Schule ausschließen"],
}
G_DIS = {
    "ein Merkmal, wegen dem niemand benachteiligt werden darf": ["Geschlecht", "Herkunft", "Religion", "Behinderung", "Alter", "sexuelle Identität", "Hautfarbe"],
    "eine Stelle, die bei Diskriminierung hilft": ["Antidiskriminierungsstelle des Bundes", "Beratungsstelle gegen Diskriminierung", "Gleichstellungsbeauftragte",
                                                    "Betriebsrat"],
}

G_FESTE = {
    "ein christliches Fest": ["Weihnachten", "Ostern", "Pfingsten", "Christi Himmelfahrt", "Erntedank", "Advent"],
    "ein jüdisches Fest": ["Chanukka", "Jom Kippur", "Pessach", "Rosch ha-Schana", "Purim", "Laubhüttenfest"],
    "ein islamisches Fest": ["Ramadan", "Fest des Fastenbrechens", "Opferfest", "Aschura", "Mevlid"],
}
REL_SC = [
    ("Eine Muslimin trägt an ihrem Arbeitsplatz in einem Büro ein Kopftuch.", "Erlaubt, das gehört zur Glaubensfreiheit"),
    ("Ein Christ tritt aus der Kirche aus.", "Erlaubt, das gehört zur Glaubensfreiheit"),
    ("Ein Mann wechselt vom Islam zum Christentum.", "Erlaubt, das gehört zur Glaubensfreiheit"),
    ("Eine Familie feiert zu Hause Chanukka.", "Erlaubt, das gehört zur Glaubensfreiheit"),
    ("Ein Schüler sagt, er glaubt an keinen Gott.", "Erlaubt, das gehört zur Glaubensfreiheit"),
    ("Eine Gemeinde baut eine neue Moschee mit Baugenehmigung.", "Erlaubt, das gehört zur Glaubensfreiheit"),
    ("Jemand beschmiert eine Synagoge mit Parolen.", "Verboten, das ist eine Straftat"),
    ("Ein Vater zwingt seine erwachsene Tochter, ihre Religion zu behalten.", "Verboten, niemand darf zu einer Religion gezwungen werden"),
    ("Ein Mann greift einen anderen wegen seiner Kippa an.", "Verboten, das ist eine Straftat"),
    ("Ein Vermieter lehnt Mieter wegen ihrer Religion ab.", "Verboten, das ist Diskriminierung"),
    ("Eine Chefin stellt niemanden mit muslimischem Namen ein.", "Verboten, das ist Diskriminierung"),
    ("Jemand ruft im Internet zu Hass gegen Christen auf.", "Verboten, das ist eine Straftat"),
    ("Ein Restaurant weist Gäste wegen ihrer Hautfarbe ab.", "Verboten, das ist Diskriminierung"),
    ("Eine Lehrerin benotet ein Kind schlechter, weil es Jude ist.", "Verboten, das ist Diskriminierung"),
]
REL_OPT = ["Erlaubt, das gehört zur Glaubensfreiheit", "Verboten, das ist eine Straftat", "Verboten, das ist Diskriminierung",
           "Verboten, niemand darf zu einer Religion gezwungen werden", "Erlaubt, wenn die Nachbarn zustimmen"]
REL_QA = [
    ("Was bedeutet Religionsfreiheit in Deutschland?", "Man darf eine Religion haben, wechseln oder keine haben", ["Man muss Christ sein",
     "Der Staat wählt die Religion aus", "Man darf nur zu Hause beten"], "Das garantiert Artikel 4 des Grundgesetzes."),
    ("Welche Religion hat in Deutschland die meisten Mitglieder?", "Das Christentum", ["Der Islam", "Das Judentum", "Der Buddhismus"],
     "Viele Menschen gehören aber auch keiner Religion an."),
    ("Wer muss in Deutschland Kirchensteuer zahlen?", "Mitglieder einer Kirche, die Kirchensteuer erhebt", ["Alle Arbeitnehmer", "Nur Beamte",
     "Alle Menschen über 18"], "Wer aus der Kirche austritt, zahlt keine Kirchensteuer mehr."),
    ("Ab welchem Alter darf ein Kind in Deutschland selbst über seine Religion entscheiden?", "Ab 14 Jahren", ["Ab 10 Jahren", "Ab 18 Jahren", "Ab 21 Jahren"],
     "Das regelt das Gesetz über die religiöse Kindererziehung."),
    ("Was ist Religionsunterricht an öffentlichen Schulen?", "In den meisten Ländern ein ordentliches Schulfach", ["Ein verbotenes Fach",
     "Ein Fach nur für Lehrer", "Ein Kurs nur in Kirchen"], "Eltern können ihr Kind abmelden; oft gibt es dann Ethikunterricht."),
    ("Darf der Staat in Deutschland eine Staatsreligion festlegen?", "Nein, es gibt keine Staatskirche", ["Ja, das Christentum", "Ja, jedes Land eine eigene",
     "Ja, alle zehn Jahre neu"], "Staat und Religion sind getrennt, arbeiten aber in manchen Bereichen zusammen."),
    ("Was bedeutet Toleranz?", "Andere Meinungen und Lebensweisen respektieren", ["Alles gut finden müssen", "Nur die eigene Meinung gelten lassen",
     "Mit niemandem sprechen"], "Toleranz hat Grenzen, wo andere verletzt werden."),
    ("Was ist das Allgemeine Gleichbehandlungsgesetz?", "Ein Gesetz gegen Benachteiligung, etwa bei der Arbeit oder der Wohnungssuche", ["Ein Gesetz über gleiche Löhne für alle",
     "Ein Gesetz über Steuern", "Ein Gesetz über die Schulpflicht"], "Es schützt vor Diskriminierung wegen Herkunft, Geschlecht, Religion und anderem."),
    ("Ein Vermieter will nicht an Menschen einer bestimmten Herkunft vermieten. Was ist das?", "Diskriminierung", ["Toleranz", "Gleichberechtigung", "Meinungsfreiheit"],
     "Dagegen kann man sich bei der Antidiskriminierungsstelle beraten lassen."),
    ("Was feiern Christen an Weihnachten?", "Die Geburt von Jesus Christus", ["Die Auferstehung von Jesus", "Das Ende des Fastens", "Den Auszug aus Ägypten"],
     "Weihnachten ist am 25. und 26. Dezember; Heiligabend ist der 24. Dezember."),
    ("Was feiern Christen an Ostern?", "Die Auferstehung von Jesus Christus", ["Die Geburt von Jesus", "Den Beginn des Advents", "Das Erntefest"],
     "Karfreitag und Ostermontag sind gesetzliche Feiertage."),
    ("Was ist der Ramadan?", "Der Fastenmonat der Muslime", ["Ein jüdischer Ruhetag", "Ein christliches Lichterfest", "Ein deutscher Nationalfeiertag"],
     "Am Ende feiert man das Fest des Fastenbrechens."),
]
REL_TF = [
    "ein Kind darf ab [14|10|18|21] Jahren selbst über seine Religion entscheiden",
    "die Glaubensfreiheit steht in Artikel [4|1|20|102] des Grundgesetzes",
    "das Gotteshaus der Juden heißt [Synagoge|Moschee|Kirche|Tempel]",
    "der Fastenmonat der Muslime heißt [Ramadan|Chanukka|Advent|Pessach]",
    "an Ostern feiern Christen die [Auferstehung|Geburt|Taufe|Hochzeit] von Jesus Christus",
    "Kirchensteuer zahlen nur [Mitglieder|Beamte|Arbeitgeber|Rentner] der Kirchen, die sie erheben",
    ("In Deutschland gibt es keine Staatskirche.", "In Deutschland ist das Christentum Staatsreligion."),
    ("Man darf in Deutschland aus der Kirche austreten.", "Wer getauft ist, darf in Deutschland nie aus der Kirche austreten."),
    ("Niemand darf wegen seiner Religion benachteiligt werden.", "Arbeitgeber dürfen Bewerber wegen ihrer Religion ablehnen."),
    ("Auch Menschen ohne Religion haben in Deutschland alle Rechte.", "Menschen ohne Religion dürfen in Deutschland nicht wählen."),
]


def fest_maker(R, lv):
    f, r = R.choice(FEST)
    w = [x for x in ("Christentum", "Judentum", "Islam", "Hinduismus", "Buddhismus") if x != r]
    R.shuffle(w)
    return item("Zu welcher Religion gehört das Fest „%s“?" % f, r, w[:3], "„%s“ ist ein Fest im %s." % (f, r))


# ================================================================ 2. Familie und Gleichberechtigung
FAM = [
    ("Standesamt", "Behörde für Eheschließungen und Geburtsurkunden"),
    ("Jugendamt", "Behörde, die Kinder schützt und Familien berät"),
    ("Familiengericht", "Gericht für Scheidung, Sorgerecht und Unterhalt"),
    ("Mutterschutz", "Schutzfrist für Mütter vor und nach der Geburt"),
    ("Elternzeit", "unbezahlte Freistellung von der Arbeit, um ein Kind zu betreuen"),
    ("Elterngeld", "Geld vom Staat für Eltern, die nach der Geburt weniger arbeiten"),
    ("Kindergeld", "monatliches Geld vom Staat für Eltern mit Kindern"),
    ("Unterhalt", "Geld, das ein Elternteil nach der Trennung für das Kind zahlt"),
    ("Sorgerecht", "Recht und Pflicht, für ein Kind zu sorgen und es zu erziehen"),
    ("Frauenhaus", "geschützte Unterkunft für Frauen, die Gewalt erleben"),
]
G_FAM = {
    "in Deutschland verboten": ["Zwangsheirat", "Gewalt in der Erziehung", "Ehe mit mehreren Partnern gleichzeitig", "Heirat unter 18 Jahren",
                                "Gewalt in der Ehe", "eine Frau am Arbeiten hindern"],
    "in Deutschland erlaubt": ["Heirat zweier Männer", "Heirat zweier Frauen", "Scheidung", "Zusammenleben ohne Trauschein", "Heirat über Religionsgrenzen hinweg",
                               "freie Partnerwahl"],
}
G_GLEICH = {
    "ein Recht, das Frauen in Deutschland genauso haben wie Männer": ["ohne Erlaubnis des Partners arbeiten", "ein eigenes Konto eröffnen",
                                                                       "sich scheiden lassen", "wählen und gewählt werden", "einen Beruf frei wählen",
                                                                       "einen Mietvertrag unterschreiben"],
    "eine Hilfe bei häuslicher Gewalt": ["Polizei unter 110", "Hilfetelefon Gewalt gegen Frauen", "Frauenhaus", "Beratungsstelle", "Jugendamt"],
}

G_LEIST = {
    "eine Leistung für Familien mit Kindern": ["Kindergeld", "Elterngeld", "Kinderzuschlag", "Unterhaltsvorschuss", "Mutterschaftsgeld"],
    "eine Leistung, die nichts mit Kindern zu tun hat": ["Altersrente", "Arbeitslosengeld", "Wohngeld für Rentner", "Pflegegeld für Senioren", "Krankengeld"],
}
FAM_SC = [
    ("Ein Paar möchte heiraten. Beide sind 17 Jahre alt.", "Nicht erlaubt, man muss mindestens 18 sein"),
    ("Zwei Frauen, beide 30, möchten heiraten.", "Erlaubt, seit 2017 gibt es die Ehe für alle"),
    ("Zwei Männer, beide 45, möchten heiraten.", "Erlaubt, seit 2017 gibt es die Ehe für alle"),
    ("Ein verheirateter Mann möchte eine zweite Frau heiraten.", "Nicht erlaubt, man darf nur eine Person heiraten"),
    ("Eltern wollen ihre Tochter gegen ihren Willen verheiraten.", "Nicht erlaubt, Zwangsheirat ist eine Straftat"),
    ("Ein Vater schlägt sein Kind, weil es schlechte Noten hat.", "Nicht erlaubt, Kinder haben ein Recht auf gewaltfreie Erziehung"),
    ("Eine Frau nimmt eine Arbeit an, ohne ihren Mann zu fragen.", "Erlaubt, Frauen entscheiden selbst über ihre Arbeit"),
    ("Eine Frau eröffnet allein ein eigenes Bankkonto.", "Erlaubt, Frauen entscheiden selbst über ihr Geld"),
    ("Ein Vater nimmt nach der Geburt acht Monate Elternzeit.", "Erlaubt, Väter können Elternzeit nehmen"),
    ("Eine Frau lässt sich nach Jahren der Trennung scheiden.", "Erlaubt, über die Scheidung entscheidet das Familiengericht"),
    ("Ein Mann schlägt seine Ehefrau bei einem Streit.", "Nicht erlaubt, Gewalt in der Ehe ist eine Straftat"),
    ("Ein Paar lebt zusammen, ohne verheiratet zu sein.", "Erlaubt, das entscheidet jedes Paar selbst"),
    ("Ein Bruder verbietet seiner erwachsenen Schwester, einen Freund zu haben.", "Nicht erlaubt, jeder Erwachsene wählt seinen Partner frei"),
]
FAM_OPT = sorted({b for _, b in FAM_SC})
FAM_QA = [
    ("Wer darf in Deutschland heiraten?", "Zwei Erwachsene, die das beide freiwillig wollen", ["Nur Mann und Frau mit gleicher Religion",
     "Jeder ab 14 Jahren mit Erlaubnis der Eltern", "Nur Deutsche"], "Seit 2017 dürfen auch zwei Männer oder zwei Frauen heiraten."),
    ("Ab welchem Alter darf man in Deutschland heiraten?", "Ab 18 Jahren", ["Ab 16 Jahren", "Ab 14 Jahren", "Ab 21 Jahren"],
     "Ehen von Minderjährigen sind seit 2017 nicht mehr erlaubt."),
    ("Seit wann dürfen gleichgeschlechtliche Paare in Deutschland heiraten?", "Seit 2017", ["Seit 1949", "Seit 1990", "Seit 2001"],
     "Das nennt man „Ehe für alle“."),
    ("Dürfen Eltern ihre Kinder in Deutschland schlagen?", "Nein, Kinder haben ein Recht auf gewaltfreie Erziehung", ["Ja, wenn das Kind lügt",
     "Ja, aber nur zu Hause", "Ja, bis das Kind 10 ist"], "Das steht seit 2000 im Bürgerlichen Gesetzbuch."),
    ("Was ist eine Zwangsheirat?", "Eine Heirat, zu der jemand gezwungen wird", ["Eine Heirat beim Standesamt", "Eine Heirat ohne Feier",
     "Eine Heirat im Ausland"], "Zwangsheirat ist in Deutschland eine Straftat."),
    ("Wo heiratet man in Deutschland, damit die Ehe staatlich gültig ist?", "Beim Standesamt", ["Beim Jugendamt", "Beim Finanzamt", "Bei der Polizei"],
     "Eine kirchliche Trauung kann man zusätzlich feiern."),
    ("Wer entscheidet in Deutschland über eine Scheidung?", "Ein Familiengericht", ["Der Bürgermeister", "Die Kirche", "Die Familie des Mannes"],
     "Normalerweise muss man vorher ein Jahr getrennt leben."),
    ("Wie lange schützt der Mutterschutz Frauen nach der Geburt in der Regel?", "Acht Wochen", ["Zwei Wochen", "Ein Jahr", "Drei Jahre"],
     "Vor der Geburt gelten sechs Wochen."),
    ("Bis zu welchem Geburtstag des Kindes kann man Elternzeit nehmen?", "Bis zum 3. Geburtstag", ["Bis zum 1. Geburtstag", "Bis zum 6. Geburtstag",
     "Bis zum 18. Geburtstag"], "Teile davon kann man bis zum 8. Geburtstag nehmen."),
    ("Wer kann Elternzeit nehmen?", "Mütter und Väter", ["Nur Mütter", "Nur Väter", "Nur verheiratete Mütter"], "Auch beide Eltern gleichzeitig."),
    ("Was steht in Artikel 3 Absatz 2 des Grundgesetzes?", "Männer und Frauen sind gleichberechtigt", ["Männer verdienen das Geld", "Frauen müssen den Haushalt führen",
     "Nur Männer dürfen Soldaten werden"], "Der Staat fördert die tatsächliche Gleichberechtigung."),
    ("Welche Telefonnummer hat das Hilfetelefon „Gewalt gegen Frauen“?", "116 016", ["110", "112", "116 117"],
     "Es ist kostenlos, anonym und rund um die Uhr erreichbar."),
    ("Ab welchem Alter ist man in Deutschland volljährig?", "Mit 18 Jahren", ["Mit 16 Jahren", "Mit 21 Jahren", "Mit 14 Jahren"],
     "Dann darf man zum Beispiel Verträge allein unterschreiben."),
    ("Wer hilft Familien, wenn das Wohl eines Kindes in Gefahr ist?", "Das Jugendamt", ["Das Finanzamt", "Das Standesamt", "Das Ordnungsamt"],
     "Es berät auch Eltern bei Erziehungsfragen."),
]
FAM_TF = [
    "in Deutschland darf man ab [18|16|14|21] Jahren heiraten",
    "die „Ehe für alle“ gibt es in Deutschland seit [2017|1990|2001|1949]",
    "eine Ehe ist staatlich gültig, wenn sie vor dem [Standesamt|Jugendamt|Pfarrer|Finanzamt] geschlossen wird",
    "Elternzeit kann man bis zum [3.|1.|6.|10.] Geburtstag des Kindes nehmen",
    "der Mutterschutz beginnt in der Regel [sechs|zwei|zwölf|vier] Wochen vor der Geburt",
    "das Hilfetelefon „Gewalt gegen Frauen“ hat die Nummer [116 016|110|112|116 117]",
    "über eine Scheidung entscheidet das [Familiengericht|Arbeitsgericht|Standesamt|Jugendamt]",
    ("Männer und Frauen sind in Deutschland gleichberechtigt.", "In Deutschland entscheidet der Mann allein über die Familie."),
    ("Eine Frau braucht in Deutschland keine Erlaubnis ihres Mannes, um zu arbeiten.", "Eine Frau braucht in Deutschland die Erlaubnis ihres Mannes, um zu arbeiten."),
    ("Gewalt in der Ehe ist in Deutschland strafbar.", "Was in der Ehe passiert, geht die Polizei nichts an."),
    ("Väter können genauso Elternzeit nehmen wie Mütter.", "Elternzeit gibt es in Deutschland nur für Mütter."),
    ("Man darf in Deutschland nur mit einer Person verheiratet sein.", "In Deutschland darf ein Mann mehrere Ehefrauen haben."),
]

# ================================================================ 3. Bildung und Arbeit
SCHULE = [
    ("Grundschule", "erste Schule für alle Kinder, meist vier Jahre"),
    ("Gymnasium", "Schule, die zum Abitur führt"),
    ("Realschule", "Schule, die zum mittleren Schulabschluss führt"),
    ("Gesamtschule", "Schule, an der man alle Abschlüsse machen kann"),
    ("Berufsschule", "Schule, die man neben der Ausbildung im Betrieb besucht"),
    ("Abitur", "Abschluss, mit dem man an einer Universität studieren kann"),
    ("duale Ausbildung", "Ausbildung im Betrieb und in der Berufsschule"),
    ("Volkshochschule", "Bildungseinrichtung für Erwachsene, zum Beispiel für Sprachkurse"),
    ("Kita", "Einrichtung zur Betreuung kleiner Kinder vor der Schule"),
    ("BAföG", "staatliche Förderung für Schüler und Studierende"),
    ("Integrationskurs", "Kurs mit Deutschunterricht und Orientierungskurs für Zugewanderte"),
]
ARBEIT = [
    ("Arbeitsvertrag", "regelt Lohn, Arbeitszeit und Urlaub"),
    ("Probezeit", "Zeit am Anfang einer Stelle, in der leichter gekündigt werden kann"),
    ("Betriebsrat", "gewählte Vertretung der Beschäftigten im Betrieb"),
    ("Gewerkschaft", "Vereinigung von Arbeitnehmern, die bessere Löhne aushandelt"),
    ("Tarifvertrag", "Vertrag zwischen Gewerkschaft und Arbeitgebern über Löhne und Arbeitszeiten"),
    ("Streik", "Arbeitnehmer legen gemeinsam die Arbeit nieder, um Forderungen durchzusetzen"),
    ("Kündigungsfrist", "Zeit zwischen Kündigung und Ende des Arbeitsverhältnisses"),
    ("Mindestlohn", "niedrigster Stundenlohn, den Arbeitgeber zahlen dürfen"),
    ("Schwarzarbeit", "Arbeit ohne Anmeldung und ohne Steuern und Sozialabgaben"),
    ("Agentur für Arbeit", "hilft bei der Arbeitssuche und zahlt Arbeitslosengeld"),
    ("Jobcenter", "betreut Menschen, die Bürgergeld bekommen"),
    ("Krankmeldung", "Bescheinigung vom Arzt, dass man nicht arbeiten kann"),
]
G_JOB = {
    "ein Recht von Arbeitnehmern in Deutschland": ["bezahlter Urlaub", "Lohn im Krankheitsfall", "Mitglied einer Gewerkschaft werden",
                                                   "einen Betriebsrat wählen", "gegen eine Kündigung klagen", "mindestens den Mindestlohn bekommen"],
    "in Deutschland nicht erlaubt": ["Schwarzarbeit", "Kinderarbeit", "Lohn unter dem Mindestlohn", "Kündigung wegen der Religion",
                                     "Arbeit ohne Pausen über viele Stunden", "Bewerber wegen der Herkunft ablehnen"],
    "eine Schulform in Deutschland": ["Grundschule", "Hauptschule", "Realschule", "Gymnasium", "Gesamtschule", "Förderschule"],
}
JOB_QA = [
    ("Wie lange dauert die Schulpflicht in Deutschland ungefähr?", "Neun bis zehn Jahre Vollzeit", ["Vier Jahre", "Sechs Jahre", "Fünfzehn Jahre"],
     "Danach gilt oft noch eine Berufsschulpflicht."),
    ("Ab welchem Alter beginnt in Deutschland meist die Schulpflicht?", "Mit etwa 6 Jahren", ["Mit 3 Jahren", "Mit 10 Jahren", "Mit 12 Jahren"],
     "Die genaue Regel bestimmt jedes Bundesland."),
    ("Wer ist in Deutschland für die Schulen zuständig?", "Die Bundesländer", ["Der Bund", "Die Kirchen", "Die Europäische Union"],
     "Deshalb unterscheiden sich die Schulsysteme."),
    ("Was ist das Besondere an der dualen Ausbildung?", "Man lernt im Betrieb und in der Berufsschule", ["Man lernt zwei Berufe gleichzeitig",
     "Man studiert an zwei Universitäten", "Man arbeitet nur am Wochenende"], "Eine Ausbildung dauert meist zwei bis dreieinhalb Jahre."),
    ("Mit welchem Abschluss kann man in Deutschland an einer Universität studieren?", "Mit dem Abitur", ["Mit dem Hauptschulabschluss",
     "Mit dem Führerschein", "Mit dem Integrationskurs"], "Auch beruflich Qualifizierte können unter Bedingungen studieren."),
    ("Was lernt man im Orientierungskurs des Integrationskurses?", "Wissen über Rechtsordnung, Geschichte und Kultur", ["Autofahren",
     "Einen Beruf", "Kochen"], "Er endet mit dem Test „Leben in Deutschland“."),
    ("Ab welchem Alter haben Kinder einen Anspruch auf einen Betreuungsplatz?", "Ab dem 1. Geburtstag", ["Ab der Geburt", "Ab dem 3. Geburtstag",
     "Ab dem 6. Geburtstag"], "Diesen Anspruch gibt es seit 2013."),
    ("Wie viele Tage Urlaub stehen Beschäftigten mit einer Fünftagewoche mindestens zu?", "20 Tage im Jahr", ["10 Tage im Jahr", "30 Tage im Jahr",
     "5 Tage im Jahr"], "Das Gesetz nennt 24 Werktage, gerechnet mit Samstag."),
    ("Wie hoch ist der gesetzliche Mindestlohn seit dem 1. Januar 2026?", "13,90 Euro pro Stunde", ["9,50 Euro pro Stunde", "12,00 Euro pro Stunde",
     "18,00 Euro pro Stunde"], "Die Mindestlohnkommission schlägt die Erhöhungen vor."),
    ("Was muss man tun, wenn man krank ist und nicht arbeiten kann?", "Den Arbeitgeber sofort informieren", ["Einfach zu Hause bleiben",
     "Die Polizei anrufen", "Einen Urlaubsantrag stellen"], "Ab dem vierten Tag braucht man in der Regel eine ärztliche Bescheinigung."),
    ("Wie lange zahlt der Arbeitgeber bei Krankheit in der Regel den Lohn weiter?", "Bis zu sechs Wochen", ["Zwei Tage", "Ein Jahr",
     "Gar nicht"], "Danach zahlt die Krankenkasse Krankengeld."),
    ("Was macht ein Betriebsrat?", "Er vertritt die Interessen der Beschäftigten im Betrieb", ["Er leitet die Firma", "Er zahlt die Löhne",
     "Er stellt die Arbeitszeugnisse aus"], "Er wird von den Beschäftigten gewählt."),
    ("Was ist ein Streik?", "Beschäftigte legen gemeinsam die Arbeit nieder", ["Der Chef schließt die Firma", "Ein Feiertag im Mai",
     "Eine Strafe für Arbeitnehmer"], "Streiks organisieren meist Gewerkschaften."),
    ("Wohin geht man, um Arbeitslosengeld zu beantragen?", "Zur Agentur für Arbeit", ["Zum Standesamt", "Zum Finanzamt", "Zum Jugendamt"],
     "Man sollte sich spätestens drei Monate vor dem Ende der Arbeit arbeitsuchend melden."),
    ("Was ist Schwarzarbeit?", "Arbeit ohne Anmeldung, Steuern und Sozialabgaben", ["Arbeit in der Nacht", "Arbeit im Bergbau",
     "Arbeit am Wochenende"], "Schwarzarbeit ist verboten und wird bestraft."),
]
JOB_TF = [
    "die Schulpflicht beginnt meist mit [6|3|10|12] Jahren",
    "für die Schulen sind [die Bundesländer|der Bund|die Gemeinden allein|die Kirchen] zuständig",
    "mit dem [Abitur|Hauptschulabschluss|mittleren Schulabschluss|Führerschein] kann man an einer Universität studieren",
    "der Mindestlohn beträgt seit dem 1. Januar 2026 [13,90|12,00|9,50|15,00] Euro pro Stunde",
    "bei Krankheit zahlt der Arbeitgeber den Lohn bis zu [sechs|zwei|zwölf|52] Wochen weiter",
    "einen Anspruch auf einen Betreuungsplatz haben Kinder ab dem [1.|3.|6.|5.] Geburtstag",
    "Arbeitslosengeld beantragt man bei der [Agentur für Arbeit|Ausländerbehörde|Krankenkasse|Gemeindeverwaltung]",
    ("Kinderarbeit ist in Deutschland grundsätzlich verboten.", "In Deutschland dürfen Kinder ab 10 Jahren in Fabriken arbeiten."),
    ("Arbeitnehmer dürfen Mitglied einer Gewerkschaft werden.", "Arbeitgeber dürfen ihren Beschäftigten verbieten, einer Gewerkschaft beizutreten."),
    ("In Deutschland besteht Schulpflicht.", "In Deutschland dürfen Eltern entscheiden, ob ihr Kind zur Schule geht."),
    ("Schwarzarbeit ist in Deutschland verboten.", "Schwarzarbeit ist in Deutschland erlaubt, wenn beide einverstanden sind."),
]


def ill_maker(R, lv):
    d = R.choice([1, 2, 3, 4, 5, 7, 10])
    need = d > 3
    q = "Frau Kaya ist %d %s krank. Braucht sie in der Regel schon eine ärztliche Bescheinigung für den Arbeitgeber?" % (d, "Tag" if d == 1 else "Tage")
    a = "Ja, bei mehr als drei Tagen Krankheit" if need else "Nein, erst bei mehr als drei Tagen"
    w = ["Nein, erst bei mehr als drei Tagen" if need else "Ja, bei mehr als drei Tagen Krankheit",
         "Ja, immer schon ab dem ersten Tag", "Nein, eine Bescheinigung ist nie nötig"]
    return item(q, a, w, "Dauert die Krankheit länger als drei Kalendertage, muss man spätestens am folgenden Arbeitstag eine Bescheinigung vorlegen. Der Arbeitgeber darf sie auch früher verlangen.")


def wage_maker(R, lv):
    h = R.choice([10, 12, 15, 18, 20, 25, 30, 40])
    tot = round(h * 13.90, 2)
    a = ("%.2f Euro" % tot).replace(".", ",")
    ws = [("%.2f Euro" % v).replace(".", ",") for v in (h * 12.00, h * 9.50, h * 15.00)]
    return item("Der Mindestlohn beträgt 13,90 Euro pro Stunde. Wie viel muss jemand für %d Stunden Arbeit mindestens bekommen (brutto)?" % h, a, ws,
                "%d × 13,90 Euro = %s." % (h, a))


# ================================================================ 4. Alltag, Symbole und Einbürgerung
AMT = [
    ("Bürgeramt", "Anmeldung der Wohnung nach einem Umzug"),
    ("Standesamt", "Eheschließung und Beurkundung einer Geburt"),
    ("Ausländerbehörde", "Aufenthaltstitel für ausländische Staatsangehörige"),
    ("Einbürgerungsbehörde", "Antrag auf die deutsche Staatsangehörigkeit"),
    ("Finanzamt", "Steuererklärung und Steuerbescheide"),
    ("Jobcenter", "Antrag auf Bürgergeld"),
    ("Kfz-Zulassungsstelle", "Anmeldung eines Autos"),
    ("Fundbüro", "Abgabe von gefundenen Sachen"),
]
NOT = [
    ("110", "Polizei"), ("112", "Feuerwehr und Rettungsdienst"), ("116 117", "ärztlicher Bereitschaftsdienst außerhalb der Sprechzeiten"),
    ("116 016", "Hilfetelefon Gewalt gegen Frauen"), ("116 111", "Nummer gegen Kummer für Kinder und Jugendliche"),
]
FEIER = [
    ("3. Oktober", "Tag der Deutschen Einheit"), ("1. Mai", "Tag der Arbeit"), ("25. Dezember", "Erster Weihnachtstag"), ("1. Januar", "Neujahr"),
    ("31. Oktober", "Reformationstag in einigen Bundesländern"), ("6. Dezember", "Nikolaustag"), ("11. November", "Sankt Martin"),
    ("31. Dezember", "Silvester"), ("24. Dezember", "Heiligabend"), ("9. Mai", "Europatag"),
]
G_SYM = {
    "ein Symbol der Bundesrepublik Deutschland": ["Flagge in Schwarz-Rot-Gold", "Bundesadler", "Nationalhymne"],
    "eine Voraussetzung für die Einbürgerung": ["Deutschkenntnisse auf dem Niveau B1", "bestandener Einbürgerungstest", "eigener Lebensunterhalt ohne Bürgergeld",
                                                "Bekenntnis zur freiheitlichen demokratischen Grundordnung", "keine Verurteilung wegen einer schweren Straftat",
                                                "in der Regel fünf Jahre rechtmäßiger Aufenthalt"],
    "ein freiwilliges Engagement": ["Mitarbeit im Sportverein", "Hilfe bei der Tafel", "Mitglied der Freiwilligen Feuerwehr", "Elternbeirat in der Schule",
                                    "Nachhilfe für Nachbarskinder"],
}

G_FEIERTAG = {
    "ein gesetzlicher Feiertag in ganz Deutschland": ["Neujahr", "Karfreitag", "Ostermontag", "Tag der Arbeit", "Christi Himmelfahrt", "Pfingstmontag",
                                                       "Tag der Deutschen Einheit", "Erster Weihnachtstag", "Zweiter Weihnachtstag"],
    "kein gesetzlicher Feiertag": ["Valentinstag", "Muttertag", "Nikolaustag", "Halloween", "Sankt Martin", "Europatag"],
}
NOT_SC = [
    ("In der Nachbarwohnung brennt es.", "112"), ("Ein Mensch liegt bewusstlos auf der Straße.", "112"), ("Ein Kind hat sich schwer verletzt.", "112"),
    ("Jemand bricht gerade in ein Haus ein.", "110"), ("Sie beobachten einen Unfall mit Fahrerflucht.", "110"), ("Ein Mann bedroht Menschen mit einem Messer.", "110"),
    ("Sie haben am Sonntag hohes Fieber, die Arztpraxis ist zu.", "116 117"), ("Ihr Kind hat in der Nacht starke Ohrenschmerzen, aber es ist kein Notfall.", "116 117"),
    ("Eine Frau wird von ihrem Partner bedroht und möchte Rat.", "116 016"), ("Ein Jugendlicher hat Kummer und möchte anonym reden.", "116 111"),
    ("Aus einem Keller kommt dichter Rauch.", "112"), ("Ein Auto ist in einen Fluss gefahren.", "112"), ("Ihr Fahrrad wurde gerade vor Ihren Augen gestohlen.", "110"),
]
AMT_SC = [
    ("Sie ziehen in eine neue Stadt.", "Bürgeramt"), ("Sie möchten heiraten.", "Standesamt"), ("Ihr Kind wurde geboren.", "Standesamt"),
    ("Ihr Aufenthaltstitel läuft bald ab.", "Ausländerbehörde"), ("Sie möchten deutsche Staatsbürgerin werden.", "Einbürgerungsbehörde"),
    ("Sie müssen eine Steuererklärung abgeben.", "Finanzamt"), ("Sie haben ein gebrauchtes Auto gekauft.", "Kfz-Zulassungsstelle"),
    ("Sie haben einen Schlüssel auf der Straße gefunden.", "Fundbüro"), ("Sie brauchen Bürgergeld, weil Sie kein Einkommen haben.", "Jobcenter"),
    ("Sie brauchen einen neuen Personalausweis.", "Bürgeramt"), ("Sie möchten Arbeitslosengeld beantragen.", "Agentur für Arbeit"),
]
ALL_QA = [
    ("Wie heißt die deutsche Nationalhymne mit ihrem ersten Satz?", "„Einigkeit und Recht und Freiheit“", ["„Ich bin ein Berliner“", "„Wir sind das Volk“",
     "„In Vielfalt geeint“"], "Die Nationalhymne ist die dritte Strophe des „Liedes der Deutschen“."),
    ("Welche Farben hat die deutsche Flagge?", "Schwarz, Rot, Gold", ["Schwarz, Weiß, Rot", "Rot, Weiß, Blau", "Blau, Gelb, Grün"],
     "Die Farben stehen für Einheit und Freiheit."),
    ("Welches Tier ist auf dem Bundeswappen?", "Ein Adler", ["Ein Löwe", "Ein Bär", "Ein Pferd"], "Der Bundesadler ist schwarz auf goldenem Grund."),
    ("Was ist die Hauptstadt Deutschlands?", "Berlin", ["Bonn", "Frankfurt am Main", "Hamburg"], "Berlin ist auch ein Bundesland."),
    ("Wie viele Bundesländer hat Deutschland?", "16", ["10", "12", "20"], "Drei davon sind Stadtstaaten: Berlin, Hamburg und Bremen."),
    ("Wie viele Nachbarländer hat Deutschland?", "9", ["5", "7", "12"], "Dänemark, Polen, Tschechien, Österreich, Schweiz, Frankreich, Luxemburg, Belgien und Niederlande."),
    ("Was muss man nach einem Umzug in Deutschland tun?", "Sich innerhalb von zwei Wochen beim Bürgeramt anmelden", ["Den Bundespräsidenten informieren",
     "Einen neuen Pass beantragen", "Nichts, eine Anmeldung gibt es nicht"], "Der Vermieter gibt dafür eine Wohnungsgeberbestätigung."),
    ("Welche Nummer wählt man, wenn es brennt?", "112", ["110", "116 117", "116 016"], "Die 112 gilt in ganz Europa."),
    ("Welche Nummer hat die Polizei im Notfall?", "110", ["112", "116 117", "19222"], "Notrufe sind kostenlos."),
    ("Wie viele Fragen hat der Einbürgerungstest?", "33", ["10", "50", "100"], "30 allgemeine Fragen und 3 Fragen zum Bundesland."),
    ("Wie viele Fragen muss man im Einbürgerungstest mindestens richtig beantworten?", "17", ["10", "25", "30"], "Für den Test hat man 60 Minuten Zeit."),
    ("Darf man nach der Einbürgerung in Deutschland seine alte Staatsangehörigkeit behalten?", "Ja, Mehrstaatigkeit ist seit 2024 grundsätzlich erlaubt",
     ["Nein, man muss sie immer abgeben", "Nur Bürger der USA", "Nur, wenn man über 60 ist"], "Das regelt das reformierte Staatsangehörigkeitsgesetz."),
    ("Welches Sprachniveau braucht man in der Regel für die Einbürgerung?", "B1", ["A1", "C2", "Keine Deutschkenntnisse"],
     "Das ist das Niveau des Deutsch-Tests für Zuwanderer, Stufe B1."),
    ("Was bedeutet Ehrenamt?", "Freiwillige Arbeit ohne Bezahlung für andere", ["Ein Amt im Rathaus mit hohem Gehalt", "Eine Arbeit nur für Beamte",
     "Ein Titel für Politiker"], "Viele Menschen engagieren sich in Vereinen, Feuerwehr oder Kirche."),
    ("Ab welchem Alter braucht man in Deutschland einen Personalausweis oder Pass?", "Ab 16 Jahren", ["Ab 18 Jahren", "Ab 14 Jahren", "Ab 21 Jahren"],
     "Man muss ihn besitzen, aber nicht immer dabei haben."),
]
ALL_TF = [
    "die deutsche Flagge ist [Schwarz-Rot-Gold|Schwarz-Weiß-Rot|Rot-Weiß-Blau|Schwarz-Rot-Weiß]",
    "die Polizei erreicht man unter der Nummer [110|112|116 117|116 016]",
    "Feuerwehr und Rettungsdienst erreicht man unter der Nummer [112|110|116 117|116 016]",
    "nach einem Umzug muss man sich innerhalb von [zwei Wochen|zwei Tagen|sechs Monaten|einem Jahr] anmelden",
    "Deutschland hat [16|12|10|20] Bundesländer",
    "Deutschland hat [9|5|7|12] Nachbarländer",
    "der Einbürgerungstest hat [33|30|50|100] Fragen",
    "im Einbürgerungstest muss man mindestens [17|10|25|30] Fragen richtig beantworten",
    "für die Einbürgerung braucht man in der Regel Deutschkenntnisse auf dem Niveau [B1|A1|A2|C2]",
    ("Seit 2024 darf man bei der Einbürgerung in der Regel seine alte Staatsangehörigkeit behalten.", "Bei der Einbürgerung muss man immer die alte Staatsangehörigkeit abgeben."),
    ("Wer eingebürgert wird, bekennt sich zur freiheitlichen demokratischen Grundordnung.", "Bei der Einbürgerung muss man einer Partei beitreten."),
    ("Der Bundesadler ist ein Symbol der Bundesrepublik.", "Der Bär ist das Wappentier der Bundesrepublik."),
]

UNITS = [
    U("religion-und-toleranz", 1, "Religion und Toleranz: Einbürgerungstest", "Religion und Toleranz",
      "Übungsfragen für den Einbürgerungstest zu Glaubensfreiheit, Religionen in Deutschland, religiösen Festen, Kirchensteuer, Toleranz und Schutz vor Diskriminierung.",
      "Jeder glaubt frei, niemand wird benachteiligt", "Artikel 4, keine Staatskirche, Religionsunterricht, Feste von Christen, Juden und Muslimen, Toleranz und Gleichbehandlung.",
      "Religion, Toleranz und Schutz vor Diskriminierung in Deutschland",
      ["Die <b>Glaubensfreiheit</b> (Artikel 4) erlaubt jede Religion und auch keine. Es gibt <b>keine Staatskirche</b>. Ab 14 entscheidet ein Kind selbst über seine Religion.",
       "Die meisten religiösen Menschen in Deutschland sind Christen. Es gibt auch viele Muslime, jüdische Gemeinden und Menschen anderer Religionen.",
       "<b>Niemand darf benachteiligt werden</b>, etwa wegen Religion, Herkunft oder Geschlecht. Toleranz heißt, andere zu respektieren."],
      [("Ein Arbeitgeber lehnt eine Bewerberin wegen ihrer Religion ab. Ist das erlaubt?", ["Religion ist ein geschütztes Merkmal", "Das Allgemeine Gleichbehandlungsgesetz verbietet das"], "Nein")],
      ["Denken, es gebe in Deutschland eine Staatsreligion.", "Denken, Kirchensteuer zahle jeder; sie zahlen nur Kirchenmitglieder.",
       "Toleranz mit „alles erlauben“ verwechseln: Gewalt und Hetze sind nie erlaubt."],
      [("Muss ich für die Einbürgerung meine Religion angeben?", "Nein. Die Religion spielt für die Einbürgerung keine Rolle."),
       ("Was mache ich bei Diskriminierung?", "Man kann sich kostenlos bei der Antidiskriminierungsstelle des Bundes oder bei örtlichen Beratungsstellen beraten lassen.")],
      dict(qa=REL_QA, tf=REL_TF, topic="Religion in Deutschland", w_roman=3, w_count=1),
      [(12, fest_maker), (18, C.scen(REL_SC, REL_OPT, "%s Ist das in Deutschland erlaubt?")), C.pr(HAUS, "Was ist mit „%s“ gemeint?", "Wie nennt man das: %s?", 16)] + C.grp(G_REL, 14, 8) + C.grp(G_DIS, 14, 8) + C.grp(G_FESTE, 14, 8)),
    U("familie-und-gleichberechtigung", 2, "Familie und Gleichberechtigung: Einbürgerungstest", "Familie und Gleichberechtigung",
      "Übungsfragen für den Einbürgerungstest zu Ehe und Familie, Gleichberechtigung von Frauen und Männern, Kinderrechten, Elternzeit, Mutterschutz und Hilfe bei Gewalt.",
      "Frauen und Männer sind gleichberechtigt", "Heirat ab 18 beim Standesamt, Ehe für alle, gewaltfreie Erziehung, Elternzeit, Mutterschutz und Hilfe bei häuslicher Gewalt.",
      "Familie, Gleichberechtigung und Kinderrechte in Deutschland",
      ["<b>Männer und Frauen sind gleichberechtigt</b> (Artikel 3). Eine Frau braucht keine Erlaubnis, um zu arbeiten, ein Konto zu eröffnen oder sich scheiden zu lassen.",
       "Heiraten darf man <b>ab 18</b>, freiwillig und mit nur einer Person. Staatlich gültig ist die Ehe vor dem <b>Standesamt</b>. Seit 2017 gibt es die Ehe für alle.",
       "Kinder haben ein <b>Recht auf gewaltfreie Erziehung</b>. Eltern helfen Mutterschutz, Elternzeit, Elterngeld und Kindergeld; bei Gefahr hilft das Jugendamt."],
      [("Ein Mann verbietet seiner Frau, eine Arbeit anzunehmen. Darf er das?", ["Männer und Frauen sind gleichberechtigt", "Jede Frau entscheidet selbst über ihre Arbeit"], "Nein")],
      ["Denken, eine kirchliche Hochzeit allein sei staatlich gültig.", "Denken, nur Mütter könnten Elternzeit nehmen.",
       "Denken, ein „Klaps“ sei bei der Erziehung erlaubt; jede Gewalt ist verboten."],
      [("Wo bekomme ich Hilfe bei Gewalt in der Familie?", "Im Notfall unter 110 bei der Polizei, rund um die Uhr beim Hilfetelefon 116 016, in Frauenhäusern und beim Jugendamt."),
       ("Gilt eine im Ausland geschlossene Ehe in Deutschland?", "Meist ja, wenn sie dort gültig war. Ehen mit Minderjährigen oder Mehrehen werden aber nicht anerkannt.")],
      dict(qa=FAM_QA, tf=FAM_TF, topic="Familie und Gleichberechtigung", w_roman=3, w_count=1),
      [C.pr(FAM, "Was ist mit „%s“ gemeint?", "Wie nennt man das: %s?", 20), (20, C.scen(FAM_SC, FAM_OPT, "%s Ist das in Deutschland erlaubt?"))] + C.grp(G_FAM, 16, 10) + C.grp(G_GLEICH, 14, 8) + C.grp(G_LEIST, 12, 6)),
    U("bildung-und-arbeit", 3, "Bildung und Arbeit: Einbürgerungstest", "Bildung und Arbeit",
      "Übungsfragen für den Einbürgerungstest zu Schulpflicht, Schulformen, Ausbildung, Integrationskurs, Arbeitsvertrag, Rechten von Arbeitnehmern, Mindestlohn und Krankmeldung.",
      "Schulpflicht ab 6, Rechte bei der Arbeit", "Schulformen und Abschlüsse, duale Ausbildung, Integrationskurs, Urlaub, Mindestlohn, Krankmeldung, Betriebsrat und Gewerkschaft.",
      "Bildung, Ausbildung und Arbeit in Deutschland",
      ["In Deutschland gilt <b>Schulpflicht</b>, meist ab 6 Jahren für neun bis zehn Jahre. Die Bundesländer sind für die Schulen zuständig.",
       "Viele lernen einen Beruf in der <b>dualen Ausbildung</b> (Betrieb und Berufsschule). Mit dem <b>Abitur</b> kann man studieren.",
       "Arbeitnehmer haben Rechte: <b>Mindestlohn</b> (13,90 Euro seit 2026), mindestens 20 Tage Urlaub bei fünf Tagen pro Woche, Lohn bei Krankheit, Betriebsrat und Gewerkschaft."],
      [("Wie viel bekommt man für 8 Stunden zum Mindestlohn mindestens?", ["Mindestlohn: 13,90 Euro pro Stunde", "8 × 13,90 Euro = 111,20 Euro"], "111,20 Euro brutto")],
      ["Denken, Eltern dürften ihr Kind zu Hause unterrichten; es gilt Schulpflicht.", "Agentur für Arbeit (Arbeitslosengeld) und Jobcenter (Bürgergeld) verwechseln.",
       "Denken, man brauche schon am ersten Krankheitstag immer eine Bescheinigung; meist erst nach drei Tagen."],
      [("Wird mein ausländischer Abschluss anerkannt?", "Das ist oft möglich. Informationen gibt es zum Beispiel beim Portal „Anerkennung in Deutschland“."),
       ("Kann ich als Erwachsener noch einen Schulabschluss machen?", "Ja, zum Beispiel an der Volkshochschule oder an Abendschulen.")],
      dict(qa=JOB_QA, tf=JOB_TF, topic="Bildung und Arbeit", w_roman=3, w_count=1),
      [C.pr(SCHULE, "Was ist mit „%s“ gemeint?", "Wie nennt man das: %s?", 16), C.pr(ARBEIT, "Was ist mit „%s“ gemeint?", "Wie nennt man das: %s?", 18),
       (10, ill_maker), (8, wage_maker)] + C.grp(G_JOB, 16, 10)),
    U("alltag-symbole-und-einbuergerung", 4, "Alltag, Symbole und Einbürgerung: Einbürgerungstest", "Alltag und Einbürgerung",
      "Übungsfragen für den Einbürgerungstest zu Behörden, Notrufnummern, Feiertagen, den Symbolen Deutschlands, Ehrenamt und den Voraussetzungen der Einbürgerung.",
      "Schwarz-Rot-Gold, Berlin und 16 Länder", "Bürgeramt und Standesamt, 110 und 112, Feiertage, Flagge, Hymne und Bundesadler, Ehrenamt und die Regeln für die Einbürgerung.",
      "Alltag in Deutschland, die Symbole des Staates und die Einbürgerung",
      ["Nach einem Umzug meldet man sich innerhalb von <b>zwei Wochen</b> beim Bürgeramt an. Im Notfall: <b>110</b> Polizei, <b>112</b> Feuerwehr und Rettungsdienst.",
       "Symbole: <b>Flagge Schwarz-Rot-Gold</b>, Bundesadler, Nationalhymne „Einigkeit und Recht und Freiheit“. Hauptstadt ist <b>Berlin</b>; es gibt 16 Bundesländer.",
       "Für die <b>Einbürgerung</b> braucht man in der Regel fünf Jahre Aufenthalt, Deutsch auf B1, den bestandenen Test (17 von 33) und eigenes Einkommen."],
      [("Sie finden auf der Straße eine Geldbörse. Wo geben Sie sie ab?", ["Gefundene Sachen gehören dem Besitzer", "Man gibt sie beim Fundbüro oder bei der Polizei ab"], "Beim Fundbüro")],
      ["110 und 112 verwechseln: 110 ist die Polizei, 112 Feuerwehr und Rettungsdienst.", "Denken, Bonn sei noch Hauptstadt; seit 1990 ist es Berlin.",
       "Denken, man müsse für die Einbürgerung immer die alte Staatsangehörigkeit abgeben; seit 2024 meist nicht mehr."],
      [("Wie oft darf ich den Einbürgerungstest wiederholen?", "Man darf ihn so oft wiederholen, wie man möchte. Jeder Versuch kostet eine Gebühr."),
       ("Brauche ich den Test, wenn ich in Deutschland zur Schule gegangen bin?", "Wer einen deutschen Schulabschluss hat, braucht den Test in der Regel nicht.")],
      dict(qa=ALL_QA, tf=ALL_TF, topic="Alltag und Einbürgerung", w_roman=3, w_count=1),
      [C.pr(AMT, "Wofür ist diese Stelle zuständig: %s?", "Welche Stelle ist zuständig für: %s?", 16), C.pr(NOT, "Wen erreicht man unter der Nummer %s?", "Welche Nummer wählt man für: %s?", 12),
       C.pr(FEIER, "Welcher Tag ist der %s?", "An welchem Datum ist: %s?", 14), (16, C.scen(NOT_SC, ["110", "112", "116 117", "116 016", "116 111"], "%s Welche Nummer wählen Sie?", "Richtig ist %s.")), (16, C.scen(AMT_SC, ["Bürgeramt", "Standesamt", "Ausländerbehörde", "Einbürgerungsbehörde", "Finanzamt", "Kfz-Zulassungsstelle", "Fundbüro", "Jobcenter", "Agentur für Arbeit"], "%s Wohin gehen Sie?", "Zuständig ist: %s."))] + C.grp(G_SYM, 16, 10) + C.grp(G_FEIERTAG, 10, 4)),
]
