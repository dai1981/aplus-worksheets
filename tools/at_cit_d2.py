# -*- coding: utf-8 -*-
"""Staatsbürgerschaftstest Österreich, Teil 2: Geschichte Österreichs (drv.py at-cit geschichte-oesterreichs)."""
import drv
import de_cit_c as C


def U(*a, **k):
    return drv.U("at-cit", *a, **k)


def ev_makers(ev, w=(14, 12, 12, 10)):
    return [(w[0], C.first_of(ev)), (w[1], C.order3(ev)), (w[2], C.when(ev)), (w[3], C.between(ev))]


# ================================================================ 1. Babenberger und Habsburger
EV1 = [
    (15, "die Eingliederung des Gebiets in das Römische Reich als Provinz Noricum"),
    (976, "der Beginn der Herrschaft der Babenberger in der Mark an der Donau"),
    (996, "die erste urkundliche Nennung des Namens „Ostarrichi“"),
    (1156, "das Privilegium minus, mit dem Österreich ein Herzogtum wird"),
    (1192, "die Gefangennahme von König Richard Löwenherz in Erdberg bei Wien"),
    (1246, "das Aussterben der Babenberger"),
    (1278, "die Schlacht auf dem Marchfeld und der Beginn der Herrschaft der Habsburger"),
    (1365, "die Gründung der Universität Wien"),
    (1452, "die Kaiserkrönung Friedrichs III."),
    (1529, "die erste Belagerung Wiens durch die Osmanen"),
    (1683, "die zweite Belagerung Wiens durch die Osmanen"),
    (1713, "die Pragmatische Sanktion über die Erbfolge der Habsburger"),
    (1740, "der Regierungsbeginn Maria Theresias"),
    (1774, "die Einführung der allgemeinen Unterrichtspflicht durch Maria Theresia"),
    (1781, "das Toleranzpatent Josephs II."),
    (1804, "die Gründung des Kaisertums Österreich"),
    (1814, "der Beginn des Wiener Kongresses"),
    (1848, "die Revolution in Wien und der Regierungsbeginn Franz Josephs I."),
    (1867, "der Ausgleich mit Ungarn und das Staatsgrundgesetz"),
    (1873, "die Weltausstellung in Wien"),
]
P1 = [
    ("Leopold I. von Babenberg", "erster Markgraf der Babenberger in Österreich", "b"),
    ("Leopold III.", "Babenberger Markgraf, der Stift Klosterneuburg gründete und später Landespatron wurde", "b"),
    ("Heinrich II. Jasomirgott", "Babenberger, der Wien zur Residenz machte und 1156 Herzog wurde", "b"),
    ("Rudolf I. von Habsburg", "König, der 1278 auf dem Marchfeld siegte", "h"),
    ("Maximilian I.", "Habsburger, der durch Heiratspolitik große Gebiete gewann", "h"),
    ("Karl V.", "Habsburger Kaiser, in dessen Reich „die Sonne nie unterging“", "h"),
    ("Prinz Eugen von Savoyen", "Feldherr, der gegen die Osmanen siegte und das Belvedere bauen ließ", "h"),
    ("Maria Theresia", "Herrscherin, die 1774 die allgemeine Unterrichtspflicht einführte", "h"),
    ("Joseph II.", "Kaiser, der mit dem Toleranzpatent religiöse Minderheiten duldete", "h"),
    ("Franz Joseph I.", "Kaiser von 1848 bis 1916", "h"),
    ("Kaiserin Elisabeth", "Ehefrau von Franz Joseph, bekannt als „Sisi“", "h"),
    ("Clemens von Metternich", "Staatskanzler und Leiter des Wiener Kongresses", "h"),
    ("Wolfgang Amadeus Mozart", "Komponist aus Salzburg", "k"),
    ("Joseph Haydn", "Komponist, dessen Melodie heute die deutsche Hymne ist", "k"),
    ("Franz Schubert", "Wiener Komponist vieler Lieder", "k"),
    ("Johann Strauss (Sohn)", "Komponist des Walzers „An der schönen blauen Donau“", "k"),
]
T1 = [
    ("Ostarrichi", "die älteste bekannte Form des Namens Österreich aus dem Jahr 996"),
    ("das Privilegium minus", "die Urkunde von 1156, die Österreich zum Herzogtum machte"),
    ("die Habsburgermonarchie", "das Reich der Habsburger in Mitteleuropa bis 1918"),
    ("die Heiratspolitik", "die Vergrößerung des Reiches durch Ehen statt durch Kriege"),
    ("die Unterrichtspflicht", "die Pflicht für Kinder, eine Schule zu besuchen, eingeführt 1774"),
    ("das Toleranzpatent", "das Gesetz Josephs II. von 1781, das Protestanten und Orthodoxen mehr Rechte gab"),
    ("der Wiener Kongress", "die Konferenz 1814/15, auf der Europa nach Napoleon neu geordnet wurde"),
    ("die Doppelmonarchie", "Österreich-Ungarn nach dem Ausgleich von 1867"),
    ("die Ringstraße", "die Prachtstraße in Wien, die anstelle der alten Stadtmauer gebaut wurde"),
    ("der Absolutismus", "eine Herrschaftsform, in der der Monarch allein regiert"),
]
G1 = {
    "etwas aus der Zeit der Babenberger": ["das Privilegium minus", "die Nennung von Ostarrichi", "die Gefangennahme von Richard Löwenherz", "die Gründung von Stift Klosterneuburg"],
    "etwas aus der Zeit Maria Theresias und Josephs II.": ["die Einführung der Unterrichtspflicht", "das Toleranzpatent", "der Ausbau von Schloss Schönbrunn", "die Abschaffung der Folter 1776"],
    "etwas aus der Zeit Franz Josephs I.": ["der Bau der Ringstraße", "der Ausgleich mit Ungarn", "die Weltausstellung 1873", "das Staatsgrundgesetz von 1867"],
}
QA1 = [
    ("In welchem Jahr wird der Name „Ostarrichi“ zum ersten Mal erwähnt?", "996", ["976", "1156", "1278"], "Darum feierte Österreich 1996 „1000 Jahre Österreich“."),
    ("Welche Familie herrschte vor den Habsburgern in Österreich?", "Die Babenberger", ["Die Hohenzollern", "Die Wittelsbacher", "Die Medici"],
     "Sie herrschten von 976 bis 1246."),
    ("Wie lange herrschten die Habsburger ungefähr in Österreich?", "Rund 640 Jahre, von 1278 bis 1918", ["Rund 50 Jahre", "Rund 200 Jahre", "Rund 1000 Jahre"],
     "Die Monarchie endete mit dem Ersten Weltkrieg."),
    ("Wer führte 1774 die allgemeine Unterrichtspflicht ein?", "Maria Theresia", ["Joseph II.", "Franz Joseph I.", "Karl V."], "Damit begann die Schule für alle Kinder."),
    ("Wann wurde Wien zum zweiten Mal von den Osmanen belagert?", "1683", ["1529", "1848", "1914"], "Ein Entsatzheer unter Johann III. Sobieski befreite die Stadt."),
    ("Was wurde 1867 durch den Ausgleich geschaffen?", "Die Doppelmonarchie Österreich-Ungarn", ["Die Republik Österreich", "Die Europäische Union", "Das Kaisertum Bayern"],
     "Ungarn wurde ein gleichberechtigter Teil."),
    ("Wo wurde Europa nach Napoleon 1814/15 neu geordnet?", "Beim Wiener Kongress", ["In Paris", "In Berlin", "In Salzburg"], "Gastgeber war Staatskanzler Metternich."),
    ("Wer war von 1848 bis 1916 Kaiser von Österreich?", "Franz Joseph I.", ["Joseph II.", "Karl I.", "Leopold I."], "Er regierte 68 Jahre."),
    ("Welche Universität wurde 1365 gegründet?", "Die Universität Wien", ["Die Universität Graz", "Die Universität Innsbruck", "Die Universität Salzburg"],
     "Sie ist die älteste Universität im heutigen deutschen Sprachraum."),
    ("Welches Gesetz von 1867 enthält wichtige Grundrechte, die heute noch gelten?", "Das Staatsgrundgesetz", ["Das Toleranzpatent", "Das Privilegium minus",
     "Die Pragmatische Sanktion"], "Es ist bis heute Teil der Verfassung."),
]
TF1 = [
    "der Name „Ostarrichi“ wird zum ersten Mal im Jahr [996|1156|1278|1683] erwähnt",
    "die Habsburger begannen ihre Herrschaft in Österreich im Jahr [1278|996|1529|1804]",
    "Maria Theresia führte die Unterrichtspflicht im Jahr [1774|1683|1848|1918] ein",
    "die zweite Belagerung Wiens durch die Osmanen war im Jahr [1683|1529|1278|1814]",
    "der Ausgleich mit Ungarn war im Jahr [1867|1848|1918|1781]",
    "der Wiener Kongress wurde geleitet von [Metternich|Prinz Eugen|Maria Theresia|Kaiser Karl V.]",
    ("Vor den Habsburgern herrschten die Babenberger.", "Vor den Habsburgern herrschten die Hohenzollern in Österreich."),
    ("Mozart stammte aus Salzburg.", "Mozart stammte aus Innsbruck."),
    ("Joseph II. gewährte mit dem Toleranzpatent Glaubensfreiheiten.", "Joseph II. verbot mit dem Toleranzpatent alle Kirchen."),
    ("Die Ringstraße wurde unter Franz Joseph I. gebaut.", "Die Ringstraße wurde von den Babenbergern gebaut."),
]

# ================================================================ 2. Vom Ersten Weltkrieg bis 1945
EV2 = [
    (1907, "das allgemeine Männerwahlrecht im Reichsrat"),
    (1914, "das Attentat von Sarajevo und der Beginn des Ersten Weltkriegs"),
    (1916, "der Tod von Kaiser Franz Joseph I."),
    (1918, "die Ausrufung der Republik Deutschösterreich am 12. November"),
    (1919, "der Vertrag von Saint-Germain und das Wahlrecht für Frauen bei der Nationalversammlung"),
    (1920, "das Bundes-Verfassungsgesetz"),
    (1921, "der Anschluss des Burgenlandes an Österreich"),
    (1922, "die Trennung Wiens von Niederösterreich als eigenes Bundesland"),
    (1925, "die Einführung des Schillings"),
    (1927, "der Brand des Justizpalastes in Wien"),
    (1929, "die Weltwirtschaftskrise"),
    (1933, "die Ausschaltung des Parlaments durch Engelbert Dollfuß"),
    (1934, "der Bürgerkrieg im Februar und die Ermordung von Dollfuß im Juli"),
    (1938, "der „Anschluss“ an das nationalsozialistische Deutsche Reich im März"),
    (1939, "der Beginn des Zweiten Weltkriegs"),
    (1945, "die Gründung der Zweiten Republik am 27. April"),
]
P2 = [
    ("Erzherzog Franz Ferdinand", "Thronfolger, der 1914 in Sarajevo ermordet wurde", "m"),
    ("Kaiser Karl I.", "letzter Kaiser von Österreich bis 1918", "m"),
    ("Karl Renner", "Staatskanzler 1918 und 1945, später Bundespräsident", "p"),
    ("Hans Kelsen", "Jurist und wichtigster Verfasser der Verfassung von 1920", "p"),
    ("Engelbert Dollfuß", "Bundeskanzler, der 1933 das Parlament ausschaltete", "p"),
    ("Kurt Schuschnigg", "Bundeskanzler zur Zeit des „Anschlusses“ 1938", "p"),
    ("Adolf Hitler", "in Braunau am Inn geborener Diktator des Deutschen Reiches", "n"),
    ("Franz Jägerstätter", "Bauer, der den Kriegsdienst für die Nationalsozialisten verweigerte", "w"),
    ("Käthe Leichter", "Sozialdemokratin im Widerstand, die 1942 von den Nationalsozialisten ermordet wurde", "w"),
    ("Bertha von Suttner", "Pazifistin und erste Frau mit dem Friedensnobelpreis", "w"),
    ("Sigmund Freud", "Wiener Arzt und Begründer der Psychoanalyse, der 1938 fliehen musste", "w"),
]
T2 = [
    ("die Erste Republik", "der österreichische Staat von 1918 bis 1938"),
    ("der Vertrag von Saint-Germain", "der Friedensvertrag von 1919, der den Anschluss an Deutschland verbot"),
    ("der Ständestaat", "die Diktatur in Österreich von 1933/34 bis 1938"),
    ("der „Anschluss“", "die Eingliederung Österreichs in das nationalsozialistische Deutsche Reich 1938"),
    ("der Holocaust", "die Ermordung von rund sechs Millionen europäischen Juden durch die Nationalsozialisten"),
    ("das Konzentrationslager Mauthausen", "das größte Konzentrationslager auf dem Gebiet des heutigen Österreich"),
    ("der Novemberpogrom", "die Gewalt gegen Juden im November 1938, bei der Synagogen zerstört wurden"),
    ("die Hyperinflation", "die starke Geldentwertung nach dem Ersten Weltkrieg"),
    ("der Widerstand", "der Kampf von Menschen gegen das NS-Regime"),
    ("die Gedenkstätte", "ein Ort, an dem an Opfer erinnert wird, zum Beispiel in Mauthausen"),
]
G2 = {
    "etwas aus der Ersten Republik": ["das Bundes-Verfassungsgesetz von 1920", "die Einführung des Schillings", "der Brand des Justizpalastes", "der Anschluss des Burgenlandes"],
    "etwas aus der NS-Zeit (1938–1945)": ["der Novemberpogrom", "das Konzentrationslager Mauthausen", "die Verfolgung der Juden", "der Zweite Weltkrieg"],
    "etwas aus dem Ersten Weltkrieg": ["das Attentat von Sarajevo", "der Tod Kaiser Franz Josephs", "die Kämpfe am Isonzo", "das Ende der Monarchie"],
}
QA2 = [
    ("Welches Ereignis löste 1914 den Ersten Weltkrieg aus?", "Das Attentat auf den Thronfolger Franz Ferdinand in Sarajevo", ["Der Brand des Justizpalastes",
     "Der Tod von Maria Theresia", "Der Wiener Kongress"], "Österreich-Ungarn erklärte danach Serbien den Krieg."),
    ("Wann wurde die Republik Österreich gegründet?", "Am 12. November 1918", ["Am 26. Oktober 1955", "Am 27. April 1945", "Am 1. Mai 1934"],
     "Damals hieß sie zunächst „Deutschösterreich“."),
    ("Seit wann dürfen Frauen in Österreich wählen?", "Seit 1918/1919", ["Seit 1867", "Seit 1955", "Seit 1971"], "Bei der Wahl im Februar 1919 wählten Frauen zum ersten Mal."),
    ("Was passierte im März 1938?", "Österreich wurde an das nationalsozialistische Deutsche Reich angeschlossen", ["Österreich trat der EU bei",
     "Die Monarchie wurde wieder eingeführt", "Österreich wurde neutral"], "Österreich hörte bis 1945 auf, als Staat zu bestehen."),
    ("Was war Mauthausen?", "Das größte Konzentrationslager auf österreichischem Gebiet", ["Ein Kloster der Babenberger", "Eine Burg der Habsburger",
     "Ein Ort der Weltausstellung"], "Heute ist dort eine Gedenkstätte."),
    ("Wer schaltete 1933 das Parlament aus?", "Engelbert Dollfuß", ["Karl Renner", "Hans Kelsen", "Leopold Figl"], "Danach regierte er diktatorisch."),
    ("Was verbot der Vertrag von Saint-Germain 1919?", "Den Anschluss Österreichs an Deutschland", ["Die Wahl von Frauen", "Die Gründung von Universitäten",
     "Den Bau der Eisenbahn"], "Der Staatsname musste „Republik Österreich“ lauten."),
    ("Welches Bundesland kam 1921 zu Österreich?", "Das Burgenland", ["Tirol", "Vorarlberg", "Salzburg"], "Es gehörte vorher zu Ungarn."),
    ("Wer wurde 1945 erster Staatskanzler der Zweiten Republik?", "Karl Renner", ["Engelbert Dollfuß", "Bruno Kreisky", "Kurt Schuschnigg"],
     "Er war auch schon 1918 Staatskanzler."),
    ("Wann wurde die Zweite Republik gegründet?", "Am 27. April 1945", ["Am 12. November 1918", "Am 15. Mai 1955", "Am 1. Jänner 1995"],
     "Mit der Unabhängigkeitserklärung der provisorischen Regierung."),
]
TF2 = [
    "die Republik wurde am [12. November 1918|26. Oktober 1955|27. April 1945|1. Mai 1919] ausgerufen",
    "der „Anschluss“ an das Deutsche Reich war im Jahr [1938|1918|1934|1945]",
    "das Burgenland kam im Jahr [1921|1918|1945|1955] zu Österreich",
    "die Zweite Republik wurde am [27. April 1945|12. November 1918|15. Mai 1955|8. Mai 1938] gegründet",
    "das größte Konzentrationslager auf österreichischem Gebiet war [Mauthausen|Dachau|Auschwitz|Theresienstadt]",
    "1933 schaltete [Engelbert Dollfuß|Karl Renner|Kaiser Karl I.|Hans Kelsen] das Parlament aus",
    ("Österreich hat eine Mitverantwortung für die Verbrechen der NS-Zeit.", "Kein Österreicher war an Verbrechen der NS-Zeit beteiligt."),
    ("Nach dem Ersten Weltkrieg endete die Monarchie.", "Nach dem Ersten Weltkrieg wurde Österreich ein Kaiserreich."),
    ("Frauen durften 1919 zum ersten Mal wählen.", "Frauen dürfen in Österreich erst seit 1955 wählen."),
    ("1934 gab es in Österreich einen Bürgerkrieg.", "Österreich war von 1918 bis 1938 immer eine stabile Demokratie."),
]

# ================================================================ 3. Die Zweite Republik und Europa
EV3 = [
    (1945, "das Ende des Zweiten Weltkriegs und der Beginn der Besatzung durch vier Mächte"),
    (1947, "der Beginn der Marshallplan-Hilfe"),
    (1955, "die Unterzeichnung des Staatsvertrags am 15. Mai"),
    (1956, "die Aufnahme von Flüchtlingen aus Ungarn"),
    (1960, "der Beitritt zur Europäischen Freihandelsassoziation EFTA"),
    (1961, "das Gipfeltreffen von Kennedy und Chruschtschow in Wien"),
    (1964, "die Olympischen Winterspiele in Innsbruck"),
    (1968, "die Aufnahme von Flüchtlingen aus der Tschechoslowakei"),
    (1970, "der Beginn der Regierung von Bundeskanzler Bruno Kreisky"),
    (1975, "die Fristenlösung beim Schwangerschaftsabbruch"),
    (1978, "die Volksabstimmung gegen das Atomkraftwerk Zwentendorf"),
    (1979, "die Eröffnung des UNO-Sitzes Vienna International Centre"),
    (1989, "der Fall des Eisernen Vorhangs an der Grenze zu Ungarn"),
    (1994, "die Volksabstimmung über den EU-Beitritt"),
    (1995, "der Beitritt zur Europäischen Union am 1. Jänner"),
    (1997, "der Wegfall der Grenzkontrollen nach dem Schengener Abkommen"),
    (2002, "die Einführung des Euro als Bargeld"),
    (2007, "die Senkung des Wahlalters auf 16 Jahre"),
    (2012, "die Änderung der Bundeshymne"),
    (2019, "die Ernennung der ersten Bundeskanzlerin Brigitte Bierlein"),
]
P3 = [
    ("Leopold Figl", "Bundeskanzler und Außenminister, der 1955 „Österreich ist frei!“ sagte", "p"),
    ("Julius Raab", "Bundeskanzler zur Zeit des Staatsvertrags", "p"),
    ("Bruno Kreisky", "Bundeskanzler von 1970 bis 1983", "p"),
    ("Adolf Schärf", "Bundespräsident ab 1957", "p"),
    ("Kurt Waldheim", "UNO-Generalsekretär und später Bundespräsident", "p"),
    ("Alois Mock", "Außenminister, der den EU-Beitritt vorbereitete", "p"),
    ("Johanna Dohnal", "erste Frauenministerin Österreichs", "p"),
    ("Brigitte Bierlein", "erste Frau als Bundeskanzlerin Österreichs", "p"),
    ("Annemarie Moser-Pröll", "eine der erfolgreichsten Skirennläuferinnen", "s"),
    ("Toni Sailer", "Skifahrer mit drei Goldmedaillen 1956", "s"),
    ("Hermann Maier", "Skirennläufer mit dem Spitznamen „Herminator“", "s"),
    ("Niki Lauda", "dreifacher Formel-1-Weltmeister aus Wien", "s"),
]
T3 = [
    ("die Besatzungszeit", "die Zeit von 1945 bis 1955, in der vier Mächte Österreich besetzten"),
    ("die vier Besatzungsmächte", "die USA, die Sowjetunion, Großbritannien und Frankreich"),
    ("der Staatsvertrag", "der Vertrag von 1955, mit dem Österreich wieder frei und unabhängig wurde"),
    ("die immerwährende Neutralität", "die Pflicht, keinem Militärbündnis beizutreten"),
    ("die Sozialpartnerschaft", "die Zusammenarbeit von Arbeitgeber- und Arbeitnehmervertretungen"),
    ("der Marshallplan", "die Wiederaufbauhilfe der USA nach dem Zweiten Weltkrieg"),
    ("der Eiserne Vorhang", "die bewachte Grenze zwischen West- und Osteuropa im Kalten Krieg"),
    ("das Schengener Abkommen", "das Abkommen über den Wegfall der Grenzkontrollen in Europa"),
    ("die Wiener UNO-City", "einer der Amtssitze der Vereinten Nationen in Wien"),
    ("Zwentendorf", "das fertig gebaute Atomkraftwerk, das nach einer Volksabstimmung nie in Betrieb ging"),
]
G3 = {
    "eine der vier Besatzungsmächte": ["die USA", "die Sowjetunion", "Großbritannien", "Frankreich"],
    "eine Organisation, deren Mitglied Österreich ist": ["die Europäische Union", "die Vereinten Nationen", "der Europarat", "die OSZE"],
    "ein Teil der Sozialpartnerschaft": ["die Wirtschaftskammer", "die Arbeiterkammer", "der Österreichische Gewerkschaftsbund", "die Landwirtschaftskammer"],
}
QA3 = [
    ("Wann wurde der Staatsvertrag unterzeichnet?", "Am 15. Mai 1955", ["Am 26. Oktober 1955", "Am 27. April 1945", "Am 1. Jänner 1995"],
     "Er wurde im Schloss Belvedere in Wien unterzeichnet."),
    ("Wo wurde der Staatsvertrag unterzeichnet?", "Im Schloss Belvedere in Wien", ["In der Hofburg in Innsbruck", "Im Parlament in Graz", "In Moskau"],
     "Leopold Figl zeigte den Vertrag vom Balkon."),
    ("Welche vier Mächte besetzten Österreich nach 1945?", "USA, Sowjetunion, Großbritannien und Frankreich", ["USA, Deutschland, Italien und Japan",
     "Ungarn, Schweiz, Italien und Frankreich", "Großbritannien, Spanien, Polen und Russland"], "Auch Wien war in vier Sektoren geteilt."),
    ("Wann trat Österreich der Europäischen Union bei?", "Am 1. Jänner 1995", ["Im Jahr 1955", "Im Jahr 2002", "Im Jahr 1978"], "Vorher stimmte das Volk 1994 zu."),
    ("Worüber stimmten die Österreicher 1978 ab?", "Über das Atomkraftwerk Zwentendorf", ["Über den EU-Beitritt", "Über die Neutralität", "Über das Wahlalter 16"],
     "Eine knappe Mehrheit stimmte dagegen; das Kraftwerk ging nie in Betrieb."),
    ("Wer war von 1970 bis 1983 Bundeskanzler?", "Bruno Kreisky", ["Leopold Figl", "Karl Renner", "Julius Raab"], "In seiner Zeit gab es viele soziale Reformen."),
    ("Seit wann ist der Euro in Österreich Bargeld?", "Seit 2002", ["Seit 1995", "Seit 1955", "Seit 2012"], "Vorher war der Schilling die Währung."),
    ("Welche internationale Organisation hat einen Amtssitz in Wien?", "Die Vereinten Nationen (UNO)", ["Die NATO", "Der Europäische Gerichtshof", "Die Weltbank"],
     "Dazu kommen zum Beispiel die OPEC und die OSZE."),
    ("Welche Flüchtlinge nahm Österreich 1956 auf?", "Menschen aus Ungarn", ["Menschen aus Frankreich", "Menschen aus Italien", "Menschen aus der Schweiz"],
     "Rund 180.000 Menschen flohen nach dem Volksaufstand über die Grenze."),
    ("Was bedeutet „Österreich ist frei!“?", "Den Ausruf von Leopold Figl nach der Unterzeichnung des Staatsvertrags", ["Den Text der Bundeshymne",
     "Den Wahlspruch der Habsburger", "Den Namen eines Volksbegehrens"], "Nach zehn Jahren Besatzung wurde Österreich wieder souverän."),
]
TF3 = [
    "der Staatsvertrag wurde am [15. Mai 1955|26. Oktober 1955|12. November 1918|1. Jänner 1995] unterzeichnet",
    "Österreich trat der EU im Jahr [1995|1955|2002|1978] bei",
    "nach 1945 wurde Österreich von [vier|zwei|drei|sechs] Mächten besetzt",
    "Bundeskanzler von 1970 bis 1983 war [Bruno Kreisky|Leopold Figl|Julius Raab|Kurt Waldheim]",
    "die Volksabstimmung über Zwentendorf war im Jahr [1978|1994|1955|2013]",
    "der Euro ist in Österreich Bargeld seit [2002|1995|1999|2012]",
    ("Das Atomkraftwerk Zwentendorf ging nie in Betrieb.", "Das Atomkraftwerk Zwentendorf liefert heute Strom für ganz Österreich."),
    ("Wien ist ein Sitz der Vereinten Nationen.", "Österreich ist kein Mitglied der UNO."),
    ("Die Besatzungszeit endete 1955.", "Österreich war bis 1995 besetzt."),
    ("Österreich nahm 1956 viele Flüchtlinge aus Ungarn auf.", "1956 schloss Österreich die Grenze für alle Flüchtlinge."),
]


def ppl(rows, g):
    return [r for r in rows if r[2] in g]


UNITS = [
    U("babenberger-und-habsburger", 1, "Babenberger und Habsburger: Staatsbürgerschaftstest", "Babenberger und Habsburger",
      "Übungsfragen zur Staatsbürgerschaftsprüfung über Ostarrichi 996, die Babenberger, die Habsburger, die Türkenbelagerungen, Maria Theresia und Franz Joseph.",
      "996 Ostarrichi, 1278 Habsburger", "Babenberger, Privilegium minus 1156, Habsburger, Osmanen 1529 und 1683, Maria Theresia, Wiener Kongress und der Ausgleich 1867.",
      "Die Geschichte Österreichs vom Mittelalter bis 1900",
      ["976 begann die Herrschaft der <b>Babenberger</b>; <b>996</b> wird der Name „<b>Ostarrichi</b>“ erstmals erwähnt. 1156 wurde Österreich Herzogtum.",
       "Ab <b>1278</b> herrschten die <b>Habsburger</b> bis 1918. Die Osmanen belagerten Wien <b>1529</b> und <b>1683</b>.",
       "<b>Maria Theresia</b> führte 1774 die Unterrichtspflicht ein. <b>Franz Joseph I.</b> war Kaiser von 1848 bis 1916; 1867 kam der Ausgleich mit Ungarn."],
      [("Was war früher: die erste Belagerung Wiens oder das Toleranzpatent?", ["Belagerung: 1529", "Toleranzpatent: 1781"], "Die erste Belagerung Wiens")],
      ["Babenberger und Habsburger verwechseln.", "Die beiden Türkenbelagerungen (1529 und 1683) vertauschen.", "Maria Theresia und Kaiserin Elisabeth verwechseln."],
      [("Warum feierte Österreich 1996 ein Jubiläum?", "Weil der Name „Ostarrichi“ in einer Urkunde von 996 zum ersten Mal erscheint: 1000 Jahre Österreich."),
       ("Wer gehört zu den bekanntesten österreichischen Komponisten?", "Zum Beispiel Mozart, Haydn, Schubert und Johann Strauss.")],
      dict(qa=QA1, tf=TF1, topic="die Babenberger und Habsburger", w_roman=2, w_count=1),
      ev_makers(EV1) + [(14, C.people(P1, "Wer war %s?", "Wer war %s?")), C.pr(T1, "Was ist mit „%s“ gemeint?", "Wie nennt man das: %s?", 14)] + C.grp(G1, 10, 6)),
    U("vom-ersten-weltkrieg-bis-1945", 2, "Vom Ersten Weltkrieg bis 1945: Staatsbürgerschaftstest", "Erster Weltkrieg bis 1945",
      "Übungsfragen zur Staatsbürgerschaftsprüfung über den Ersten Weltkrieg, die Gründung der Republik 1918, die Erste Republik, den Ständestaat und die NS-Zeit.",
      "12. November 1918: Republik", "Sarajevo 1914, Republik 1918, Frauenwahlrecht, Verfassung 1920, Bürgerkrieg 1934, „Anschluss“ 1938, Holocaust und Mauthausen.",
      "Österreich von 1914 bis 1945",
      ["Das Attentat von <b>Sarajevo</b> 1914 löste den Ersten Weltkrieg aus. Am <b>12. November 1918</b> wurde die <b>Republik</b> ausgerufen.",
       "Die Erste Republik hatte viele Probleme: Inflation, Weltwirtschaftskrise, 1933 Ausschaltung des Parlaments, <b>1934</b> Bürgerkrieg.",
       "Im März <b>1938</b> kam der „<b>Anschluss</b>“ an NS-Deutschland. Hunderttausende wurden verfolgt und ermordet; Österreicher waren Opfer und Täter."],
      [("Was kam zuerst: das Frauenwahlrecht oder der „Anschluss“?", ["Frauenwahlrecht: 1918/19", "„Anschluss“: 1938"], "Das Frauenwahlrecht")],
      ["Den 12. November 1918 (Republik) mit dem 26. Oktober (Nationalfeiertag) verwechseln.", "Denken, dass Österreich nur Opfer der NS-Zeit war.",
       "Die Erste Republik (1918–1938) mit der Zweiten Republik (ab 1945) verwechseln."],
      [("Warum ist die Erinnerung an die NS-Zeit wichtig?", "Österreich bekennt sich zu seiner Mitverantwortung. Gedenkstätten wie Mauthausen erinnern an die Opfer."),
       ("Was ist Wiederbetätigung?", "Jede Tätigkeit im Sinn des Nationalsozialismus. Sie ist nach dem Verbotsgesetz streng verboten.")],
      dict(qa=QA2, tf=TF2, topic="die Zeit von 1914 bis 1945", w_roman=2, w_count=1),
      ev_makers(EV2) + [(12, C.people(P2, "Wer war %s?", "Wer war %s?")), C.pr(T2, "Was ist mit „%s“ gemeint?", "Wie nennt man das: %s?", 14)] + C.grp(G2, 10, 6)),
    U("zweite-republik-und-europa", 3, "Die Zweite Republik und Europa: Staatsbürgerschaftstest", "Zweite Republik und Europa",
      "Übungsfragen zur Staatsbürgerschaftsprüfung über die Besatzungszeit, den Staatsvertrag 1955, die Neutralität, Kreisky, Zwentendorf, den EU-Beitritt und den Euro.",
      "Staatsvertrag 15. Mai 1955", "Besatzung durch vier Mächte, Staatsvertrag, Neutralität, Flüchtlinge 1956, UNO-City, EU-Beitritt 1995, Schengen und Euro.",
      "Die Zweite Republik von 1945 bis heute",
      ["Von 1945 bis 1955 war Österreich von <b>vier Mächten</b> besetzt. Am <b>15. Mai 1955</b> wurde im Belvedere der <b>Staatsvertrag</b> unterzeichnet.",
       "Am 26. Oktober 1955 folgte die <b>Neutralität</b>. 1978 stimmte das Volk gegen das Atomkraftwerk <b>Zwentendorf</b>.",
       "Am <b>1. Jänner 1995</b> trat Österreich der <b>EU</b> bei, 2002 kam der <b>Euro</b> als Bargeld."],
      [("Welches Ereignis war zuerst: der Staatsvertrag oder der UNO-Beitritt?", ["Staatsvertrag: 15. Mai 1955", "UNO: 14. Dezember 1955"], "Der Staatsvertrag")],
      ["Staatsvertrag (15. Mai) und Neutralitätsgesetz (26. Oktober) verwechseln.", "Den EU-Beitritt (1995) mit der Euro-Einführung (2002) verwechseln.",
       "Denken, dass Zwentendorf Strom liefert."],
      [("Warum war die Besatzung 1955 zu Ende?", "Mit dem Staatsvertrag zogen die vier Mächte ab; Österreich verpflichtete sich zur Neutralität."),
       ("Was ist die Sozialpartnerschaft?", "Die Zusammenarbeit von Wirtschaftskammer, Arbeiterkammer, Gewerkschaftsbund und Landwirtschaftskammer, zum Beispiel bei Kollektivverträgen.")],
      dict(qa=QA3, tf=TF3, topic="die Zweite Republik", w_roman=2, w_count=1),
      ev_makers(EV3) + [(12, C.people(P3, "Wer war %s?", "Wer war %s?")), C.pr(T3, "Was ist mit „%s“ gemeint?", "Wie nennt man das: %s?", 14)] + C.grp(G3, 10, 6)),
]
