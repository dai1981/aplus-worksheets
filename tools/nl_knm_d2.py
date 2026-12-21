# -*- coding: utf-8 -*-
"""KNM, deel 2: geschiedenis en geografie (drv.py nl-knm geschiedenis-en-geografie)."""
import drv
import nl_cit_c as C
from sci_common import item


def U(*a, **k):
    return drv.U("nl-knm", *a, **k)


# ================================================================ 1. Van Republiek tot koninkrijk
EV1 = [
    (1568, "het begin van de Tachtigjarige Oorlog tegen Spanje"),
    (1581, "het Plakkaat van Verlatinghe, waarmee de gewesten de Spaanse koning afzweren"),
    (1584, "de moord op Willem van Oranje in Delft"),
    (1602, "de oprichting van de Verenigde Oost-Indische Compagnie (VOC)"),
    (1621, "de oprichting van de West-Indische Compagnie (WIC)"),
    (1642, "het voltooien van De Nachtwacht door Rembrandt"),
    (1648, "de Vrede van Münster en het einde van de Tachtigjarige Oorlog"),
    (1672, "het Rampjaar, waarin vier landen de Republiek aanvallen"),
    (1795, "het begin van de Bataafse Republiek"),
    (1806, "het Koninkrijk Holland onder Lodewijk Napoleon"),
    (1813, "het einde van de Franse overheersing"),
    (1815, "Willem I wordt koning van het Verenigd Koninkrijk der Nederlanden"),
    (1830, "de Belgische opstand"),
    (1839, "Nederland erkent de onafhankelijkheid van België"),
    (1848, "de nieuwe Grondwet van Thorbecke"),
    (1863, "de afschaffing van de slavernij in Suriname en op de Antillen"),
    (1874, "het Kinderwetje van Van Houten tegen kinderarbeid"),
    (1890, "Wilhelmina wordt koningin"),
]
PEOPLE1 = [
    ("Willem van Oranje", "de leider van de Opstand tegen Spanje, de ‘Vader des Vaderlands’", "g"),
    ("Michiel de Ruyter", "een beroemde admiraal uit de zeventiende eeuw", "g"),
    ("Johan van Oldenbarnevelt", "de landsadvocaat van Holland die in 1619 werd onthoofd", "g"),
    ("Hugo de Groot", "een rechtsgeleerde die schreef over het internationale recht", "g"),
    ("Tula", "de leider van de slavenopstand op Curaçao in 1795", "g"),
    ("Rembrandt van Rijn", "de schilder van De Nachtwacht", "c"),
    ("Johannes Vermeer", "de schilder van Het meisje met de parel", "c"),
    ("Antoni van Leeuwenhoek", "een onderzoeker die met zijn microscoop als eerste bacteriën zag", "c"),
    ("Christiaan Huygens", "een wetenschapper die het slingeruurwerk uitvond", "c"),
    ("Erasmus", "een geleerde humanist uit Rotterdam", "c"),
    ("Johan Rudolph Thorbecke", "de politicus die de Grondwet van 1848 schreef", "p"),
    ("Samuel van Houten", "de politicus van het Kinderwetje tegen kinderarbeid", "p"),
    ("Willem I", "de eerste koning van het Koninkrijk der Nederlanden", "k"),
    ("Lodewijk Napoleon", "de broer van keizer Napoleon die koning van Holland werd", "k"),
]
TERM1 = [
    ("de Gouden Eeuw", "de zeventiende eeuw, toen handel, kunst en wetenschap in de Republiek bloeiden"),
    ("de VOC", "een handelscompagnie die handel dreef in Azië"),
    ("de WIC", "een handelscompagnie die handel dreef in Amerika en West-Afrika, ook in tot slaaf gemaakten"),
    ("de Republiek der Zeven Verenigde Nederlanden", "de staat die na de Opstand ontstond, zonder koning"),
    ("de Tachtigjarige Oorlog", "de oorlog van de Nederlanden tegen Spanje van 1568 tot 1648"),
    ("de stadhouder", "de hoogste bestuurder in een gewest van de Republiek, vaak een Oranje"),
    ("de Grondwet van 1848", "de Grondwet die de macht van de koning beperkte en ministers verantwoordelijk maakte"),
    ("de slavernij", "het systeem waarin mensen als eigendom werden verhandeld en gedwongen werkten"),
    ("Keti Koti", "de herdenking en viering van de afschaffing van de slavernij op 1 juli"),
    ("de Bataafse Republiek", "de staat onder Franse invloed van 1795 tot 1806"),
]
G1 = {
    "iets uit de Gouden Eeuw": ["De Nachtwacht van Rembrandt", "de bloei van de VOC", "de grachtengordel van Amsterdam", "de schilderijen van Vermeer",
                               "de zeeslagen van Michiel de Ruyter"],
    "iets uit de negentiende eeuw": ["de Grondwet van Thorbecke", "de afschaffing van de slavernij", "het Kinderwetje van Van Houten",
                                     "de Belgische opstand", "de eerste spoorlijn van Amsterdam naar Haarlem"],
    "iets uit de Tachtigjarige Oorlog": ["de moord op Willem van Oranje", "het Plakkaat van Verlatinghe", "het ontzet van Leiden", "de Vrede van Münster"],
}
GE1_QA = [
    ("Tegen welk land vochten de Nederlanden in de Tachtigjarige Oorlog?", "Spanje", ["Frankrijk", "Engeland", "Duitsland"],
     "De oorlog duurde van 1568 tot 1648."),
    ("Wie wordt de ‘Vader des Vaderlands’ genoemd?", "Willem van Oranje", ["Michiel de Ruyter", "Rembrandt van Rijn", "Willem I"],
     "Hij leidde de Opstand en werd in 1584 vermoord."),
    ("Wat was de VOC?", "Een handelsonderneming die handel dreef in Azië", ["Een leger dat tegen Spanje vocht", "Een kerk in Amsterdam", "Een school voor zeelieden"],
     "De VOC werd opgericht in 1602."),
    ("Wanneer werd de slavernij in Suriname en op de Antillen afgeschaft?", "In 1863", ["In 1648", "In 1945", "In 1795"],
     "Daarna moesten veel tot slaaf gemaakten nog tien jaar verplicht doorwerken."),
    ("Wie schreef de Grondwet van 1848?", "Thorbecke", ["Willem van Oranje", "Drees", "Van Oldenbarnevelt"], "Sinds 1848 zijn de ministers verantwoordelijk, niet de koning."),
    ("Wie werd in 1815 de eerste koning van Nederland?", "Willem I", ["Lodewijk Napoleon", "Willem van Oranje", "Willem-Alexander"],
     "Het Koninkrijk bestond toen ook uit België."),
    ("Welk land werd in 1830 onafhankelijk van Nederland?", "België", ["Suriname", "Indonesië", "Luxemburg"], "Nederland erkende dat in 1839."),
    ("Waarom heet de zeventiende eeuw de Gouden Eeuw?", "Handel, kunst en wetenschap bloeiden toen sterk", ["Er was toen veel goud in Nederland gevonden",
     "Er was toen geen armoede meer", "Nederland had toen een gouden kroon"], "Er was ook een schaduwkant: slavernij en geweld in de koloniën."),
    ("Op welke dag wordt de afschaffing van de slavernij herdacht en gevierd?", "1 juli (Keti Koti)", ["5 mei", "27 april", "5 december"],
     "Keti Koti betekent ‘de ketenen zijn gebroken’."),
    ("Waartegen was het Kinderwetje van 1874?", "Kinderarbeid", ["Kinderopvang", "Schoolgeld", "Speelgoed"], "Kinderen onder de 12 mochten niet meer in fabrieken werken."),
]
GE1_TF = [
    "de Tachtigjarige Oorlog was een oorlog tegen [Spanje|Frankrijk|Engeland|Duitsland]",
    "de VOC werd opgericht in [1602|1568|1648|1815]",
    "De Nachtwacht is geschilderd door [Rembrandt|Vermeer|Van Gogh|Mondriaan]",
    "de slavernij werd in Suriname afgeschaft in [1863|1795|1815|1919]",
    "de Grondwet van 1848 werd geschreven door [Thorbecke|Drees|Van Houten|De Ruyter]",
    "de eerste koning van het Koninkrijk der Nederlanden was [Willem I|Willem van Oranje|Lodewijk Napoleon|Willem-Alexander]",
    "België werd onafhankelijk na de opstand van [1830|1648|1795|1918]",
    ("De Gouden Eeuw had ook een donkere kant, zoals de slavenhandel.", "In de Gouden Eeuw speelde Nederland geen rol in de slavenhandel."),
    ("Na 1848 zijn de ministers verantwoordelijk en niet de koning.", "Sinds 1848 beslist de koning alleen over alle wetten."),
    ("Willem van Oranje werd in 1584 in Delft vermoord.", "Willem van Oranje werd de eerste koning van Nederland."),
    ("De Vrede van Münster maakte een einde aan de Tachtigjarige Oorlog.", "De Vrede van Münster was het begin van de Tachtigjarige Oorlog."),
]

# ================================================================ 2. Nederland in de twintigste en eenentwintigste eeuw
EV2 = [
    (1901, "de invoering van de Leerplichtwet"),
    (1914, "het begin van de Eerste Wereldoorlog, waarin Nederland neutraal blijft"),
    (1917, "algemeen kiesrecht voor mannen"),
    (1919, "het kiesrecht voor vrouwen"),
    (1932, "de voltooiing van de Afsluitdijk"),
    (1940, "de Duitse inval en het bombardement op Rotterdam"),
    (1941, "de Februaristaking tegen de jodenvervolging"),
    (1945, "de bevrijding van Nederland op 5 mei"),
    (1948, "Juliana wordt koningin"),
    (1949, "de soevereiniteitsoverdracht aan Indonesië"),
    (1953, "de Watersnoodramp in Zeeland en Zuid-Holland"),
    (1957, "de invoering van de AOW"),
    (1959, "de ontdekking van aardgas bij Slochteren"),
    (1964, "het wervingsverdrag met Turkije voor gastarbeiders"),
    (1969, "het wervingsverdrag met Marokko voor gastarbeiders"),
    (1975, "de onafhankelijkheid van Suriname"),
    (1980, "Beatrix wordt koningin"),
    (1986, "Flevoland wordt de twaalfde provincie"),
    (1992, "het Verdrag van Maastricht"),
    (1997, "de voltooiing van de Maeslantkering"),
    (2001, "het huwelijk wordt opengesteld voor paren van gelijk geslacht"),
    (2002, "de invoering van de euro als betaalmiddel"),
    (2010, "Curaçao en Sint Maarten worden landen binnen het Koninkrijk"),
    (2013, "Willem-Alexander wordt koning"),
]
PEOPLE2 = [
    ("Anne Frank", "een Joods meisje dat ondergedoken in Amsterdam een dagboek schreef", "o"),
    ("Hannie Schaft", "een verzetsstrijder die kort voor de bevrijding werd gefusilleerd", "o"),
    ("Anton de Kom", "een Surinaamse schrijver die ook in het verzet zat", "o"),
    ("Koningin Wilhelmina", "de koningin die in de oorlog vanuit Londen sprak via Radio Oranje", "k"),
    ("Koningin Juliana", "de koningin van 1948 tot 1980", "k"),
    ("Koningin Beatrix", "de koningin van 1980 tot 2013", "k"),
    ("Koning Willem-Alexander", "de koning sinds 2013", "k"),
    ("Willem Drees", "de minister-president die de AOW invoerde", "p"),
    ("Aletta Jacobs", "de eerste vrouw die in Nederland aan een universiteit studeerde", "p"),
    ("Cornelis Lely", "de ingenieur van het plan voor de Afsluitdijk", "p"),
]
TERM2 = [
    ("de Hongerwinter", "de winter van 1944–1945, toen in het westen van Nederland veel mensen stierven van honger"),
    ("de Februaristaking", "de grote staking in 1941 tegen de vervolging van Joden"),
    ("onderduiken", "je verstoppen voor de bezetter, zoals veel Joden en verzetsmensen deden"),
    ("de Watersnoodramp", "de overstroming van 1953 in Zeeland en Zuid-Holland met meer dan 1800 doden"),
    ("de Deltawerken", "dammen en keringen die het zuidwesten na 1953 beschermen tegen de zee"),
    ("de wederopbouw", "het herstel van het land na de Tweede Wereldoorlog"),
    ("de verzuiling", "de verdeling van de samenleving in katholieke, protestantse, socialistische en liberale groepen"),
    ("gastarbeiders", "werknemers uit landen als Turkije en Marokko die in de jaren zestig naar Nederland kwamen"),
    ("de dekolonisatie", "het onafhankelijk worden van voormalige koloniën zoals Indonesië en Suriname"),
    ("Dodenherdenking", "het herdenken van de oorlogsslachtoffers op 4 mei om 20.00 uur"),
    ("Bevrijdingsdag", "het vieren van de vrijheid op 5 mei"),
    ("de Holocaust", "de moord op zes miljoen Joden door de nazi’s"),
]
G2 = {
    "iets uit de Tweede Wereldoorlog": ["de Februaristaking", "de Hongerwinter", "het dagboek van Anne Frank", "het bombardement op Rotterdam", "Radio Oranje"],
    "iets uit de tweede helft van de twintigste eeuw": ["de Deltawerken", "de komst van gastarbeiders", "de onafhankelijkheid van Suriname",
                                                        "de invoering van de AOW", "de ontdekking van aardgas in Groningen"],
    "iets uit de eenentwintigste eeuw": ["de invoering van de euro", "het huwelijk voor paren van gelijk geslacht", "het koningschap van Willem-Alexander",
                                         "de nieuwe positie van Curaçao en Sint Maarten"],
}
GE2_QA = [
    ("Wanneer viel Duitsland Nederland binnen?", "Op 10 mei 1940", ["Op 5 mei 1945", "Op 4 mei 1940", "Op 1 september 1939"], "Na het bombardement op Rotterdam gaf Nederland zich over."),
    ("Wat herdenken we op 4 mei?", "Alle slachtoffers van oorlogen en vredesmissies sinds de Tweede Wereldoorlog",
     ["De verjaardag van de koning", "De afschaffing van de slavernij", "Het einde van de Gouden Eeuw"], "Om 20.00 uur is er twee minuten stilte."),
    ("Wat vieren we op 5 mei?", "De bevrijding en de vrijheid", ["De verjaardag van de koning", "Het begin van de zomer", "Het einde van de Watersnoodramp"],
     "In 1945 capituleerde het Duitse leger in Nederland."),
    ("Wat gebeurde er in 1953 in Zeeland en Zuid-Holland?", "Een grote overstroming, de Watersnoodramp", ["Een aardbeving", "Een grote bosbrand",
     "De bouw van de Afsluitdijk"], "Daarna kwamen de Deltawerken."),
    ("Waarom kwamen in de jaren zestig gastarbeiders naar Nederland?", "Omdat er te weinig arbeiders waren voor de fabrieken", ["Omdat er oorlog was in Nederland",
     "Omdat zij moesten studeren", "Omdat Nederland een kolonie zocht"], "Veel van hen bleven en lieten hun gezin overkomen."),
    ("Wanneer werd Suriname onafhankelijk?", "In 1975", ["In 1949", "In 1863", "In 2010"], "Veel Surinamers kwamen rond die tijd naar Nederland."),
    ("Wanneer werd Indonesië onafhankelijk van Nederland?", "In 1949 erkende Nederland de soevereiniteit", ["In 1975", "In 1602", "In 1863"],
     "Indonesië had zichzelf al in 1945 onafhankelijk verklaard."),
    ("Wat was de Februaristaking van 1941?", "Een staking tegen de vervolging van Joden", ["Een staking voor hogere lonen", "Een staking van boeren tegen de euro",
     "Een staking tegen de Afsluitdijk"], "Het was een van de eerste grote acties tegen de bezetter."),
    ("Sinds wanneer mogen vrouwen in Nederland stemmen?", "Sinds 1919", ["Sinds 1848", "Sinds 1945", "Sinds 1971"], "Gekozen worden mochten vrouwen al sinds 1917."),
    ("Welk land opende in 2001 als eerste het huwelijk voor paren van gelijk geslacht?", "Nederland", ["België", "Spanje", "Canada"],
     "Dat gebeurde op 1 april 2001 in Amsterdam."),
    ("Sinds wanneer betalen we in Nederland met de euro?", "Sinds 2002", ["Sinds 1992", "Sinds 1957", "Sinds 2010"], "Daarvoor betaalden we met de gulden."),
]
GE2_TF = [
    "Duitsland viel Nederland binnen in [1940|1945|1939|1914]",
    "Nederland werd bevrijd op [5 mei 1945|4 mei 1940|1 juli 1863|27 april 1945]",
    "de Watersnoodramp was in [1953|1940|1975|1997]",
    "vrouwen kregen kiesrecht in [1919|1848|1945|1971]",
    "Suriname werd onafhankelijk in [1975|1949|1863|2010]",
    "de euro werd betaalmiddel in [2002|1992|1957|2013]",
    "de Afsluitdijk werd voltooid in [1932|1953|1648|1986]",
    "in de Hongerwinter van [1944–1945|1953–1954|1918–1919|1939–1940] was er in het westen veel honger",
    ("Op 4 mei herdenken we de oorlogsslachtoffers.", "Op 4 mei vieren we de verjaardag van de koning."),
    ("In de Eerste Wereldoorlog bleef Nederland neutraal.", "In de Eerste Wereldoorlog werd Nederland bezet door Duitsland."),
    ("Anne Frank schreef haar dagboek terwijl ze ondergedoken zat.", "Anne Frank was een koningin in de Tweede Wereldoorlog."),
    ("De AOW werd ingevoerd door minister-president Drees.", "De AOW werd ingevoerd door Willem van Oranje."),
    ("Na de Watersnoodramp werden de Deltawerken gebouwd.", "De Deltawerken werden gebouwd in de Gouden Eeuw."),
]

# ================================================================ 3. Geografie, provincies en water
PROV = [("Groningen", "Groningen"), ("Friesland", "Leeuwarden"), ("Drenthe", "Assen"), ("Overijssel", "Zwolle"), ("Flevoland", "Lelystad"),
        ("Gelderland", "Arnhem"), ("Utrecht", "Utrecht"), ("Noord-Holland", "Haarlem"), ("Zuid-Holland", "Den Haag"), ("Zeeland", "Middelburg"),
        ("Noord-Brabant", "’s-Hertogenbosch"), ("Limburg", "Maastricht")]
PNAMES = [p for p, _ in PROV]
CITY = {
    "Noord-Brabant": ["Eindhoven", "Tilburg", "Breda", "Helmond"], "Gelderland": ["Nijmegen", "Apeldoorn", "Ede", "Doetinchem"],
    "Overijssel": ["Enschede", "Deventer", "Hengelo"], "Zuid-Holland": ["Rotterdam", "Leiden", "Delft", "Dordrecht", "Gouda"],
    "Noord-Holland": ["Amsterdam", "Alkmaar", "Hilversum", "Zaandam", "Den Helder"], "Utrecht": ["Amersfoort", "Zeist", "Veenendaal"],
    "Flevoland": ["Almere", "Emmeloord"], "Drenthe": ["Emmen", "Hoogeveen", "Meppel"], "Limburg": ["Venlo", "Heerlen", "Roermond", "Sittard"],
    "Zeeland": ["Vlissingen", "Goes", "Terneuzen"], "Friesland": ["Sneek", "Drachten", "Harlingen"],
}
TRAP = [("Amsterdam", "Noord-Holland", "Haarlem"), ("Rotterdam", "Zuid-Holland", "Den Haag"), ("Eindhoven", "Noord-Brabant", "’s-Hertogenbosch"),
        ("Nijmegen", "Gelderland", "Arnhem"), ("Almere", "Flevoland", "Lelystad"), ("Enschede", "Overijssel", "Zwolle"), ("Emmen", "Drenthe", "Assen"),
        ("Tilburg", "Noord-Brabant", "’s-Hertogenbosch")]
G_GEO = {
    "een provincie die aan Duitsland grenst": ["Groningen", "Drenthe", "Overijssel", "Gelderland", "Limburg"],
    "een provincie die aan België grenst": ["Zeeland", "Noord-Brabant", "Limburg"],
    "een provincie aan de Noordzee": ["Zeeland", "Zuid-Holland", "Noord-Holland"],
    "een provincie zonder grens met het buitenland en zonder Noordzeekust": ["Utrecht", "Flevoland"],
}
G_WATER = {
    "een rivier in Nederland": ["de Rijn", "de Maas", "de IJssel", "de Waal", "de Lek", "de Vecht"],
    "een Waddeneiland": ["Texel", "Vlieland", "Terschelling", "Ameland", "Schiermonnikoog"],
    "een groot meer of binnenwater": ["het IJsselmeer", "het Markermeer", "het Veluwemeer", "de Loosdrechtse Plassen"],
    "een waterbouwwerk": ["de Afsluitdijk", "de Oosterscheldekering", "de Maeslantkering", "het ir. D.F. Woudagemaal"],
}
GEO_QA = [
    ("Hoeveel provincies heeft Nederland?", "12", ["10", "11", "16"], "De jongste provincie is Flevoland (1986)."),
    ("Wat is het hoogste punt van Nederland in Europa?", "De Vaalserberg in Limburg", ["De Veluwe in Gelderland", "De Hondsrug in Drenthe", "De Utrechtse Heuvelrug"],
     "De Vaalserberg is ongeveer 322 meter hoog."),
    ("Ongeveer hoeveel mensen wonen er in Nederland?", "Ongeveer 18 miljoen", ["Ongeveer 8 miljoen", "Ongeveer 30 miljoen", "Ongeveer 50 miljoen"],
     "Nederland is een van de dichtstbevolkte landen van Europa."),
    ("Ongeveer welk deel van Nederland ligt onder de zeespiegel?", "Ongeveer een kwart", ["Bijna niets", "Ongeveer driekwart", "Het hele land"],
     "Dijken, duinen en gemalen houden het water buiten."),
    ("Wat is een polder?", "Een stuk land dat lager ligt dan het water eromheen en droog wordt gehouden", ["Een hoge heuvel aan de kust",
     "Een meer in de stad", "Een dorp op een eiland"], "Het water wordt weggepompt, vroeger met molens en nu met gemalen."),
    ("Wat is de Waddenzee?", "Een ondiepe zee tussen de Waddeneilanden en het vasteland", ["Een meer in Limburg", "Een rivier in Brabant",
     "Een zee bij Zeeland"], "De Waddenzee staat op de Werelderfgoedlijst van UNESCO."),
    ("Met welke landen grenst Nederland over land?", "Met Duitsland en België", ["Met Frankrijk en België", "Met Duitsland en Denemarken",
     "Met België en Luxemburg"], "In het westen en noorden ligt de Noordzee."),
    ("Welke delen horen bij het Koninkrijk der Nederlanden?", "Nederland, Aruba, Curaçao en Sint Maarten", ["Nederland, België en Luxemburg",
     "Nederland, Suriname en Indonesië", "Alleen Nederland en Aruba"], "Bonaire, Sint Eustatius en Saba zijn bijzondere gemeenten van Nederland."),
    ("Waar ligt de grootste haven van Europa?", "In Rotterdam", ["In Amsterdam", "In Vlissingen", "In Delfzijl"], "Via de haven gaan goederen naar heel Europa."),
    ("Wat is de grootste luchthaven van Nederland?", "Schiphol", ["Eindhoven Airport", "Rotterdam The Hague Airport", "Groningen Airport Eelde"],
     "Schiphol ligt bij Amsterdam."),
    ("Wat is het NAP?", "Het Normaal Amsterdams Peil: de maat voor hoogtes in Nederland", ["Een natuurpark in Drenthe", "Een dijk in Zeeland",
     "Een kanaal naar Amsterdam"], "Hoogtes worden gemeten boven of onder het NAP."),
]
GEO_TF = [
    "de hoofdstad van de provincie Noord-Holland is [Haarlem|Amsterdam|Alkmaar|Hilversum]",
    "de hoofdstad van de provincie Zuid-Holland is [Den Haag|Rotterdam|Leiden|Delft]",
    "de hoofdstad van de provincie Noord-Brabant is [’s-Hertogenbosch|Eindhoven|Tilburg|Breda]",
    "de hoofdstad van de provincie Gelderland is [Arnhem|Nijmegen|Apeldoorn|Ede]",
    "de hoofdstad van de provincie Limburg is [Maastricht|Venlo|Heerlen|Roermond]",
    "de hoofdstad van de provincie Friesland is [Leeuwarden|Sneek|Drachten|Harlingen]",
    "het hoogste punt van Nederland in Europa is [de Vaalserberg|de Veluwe|de Hondsrug|de Utrechtse Heuvelrug]",
    "de jongste provincie van Nederland is [Flevoland|Zeeland|Drenthe|Utrecht]",
    "Nederland heeft [12|10|11|16] provincies",
    ("Een groot deel van Nederland ligt onder de zeespiegel.", "Heel Nederland ligt hoger dan de zeespiegel."),
    ("Texel is het grootste Waddeneiland.", "Texel ligt in de provincie Zeeland."),
    ("Bonaire, Sint Eustatius en Saba zijn bijzondere gemeenten van Nederland.", "Bonaire is een apart land binnen de Europese Unie."),
    ("Nederland grenst aan België en Duitsland.", "Nederland grenst aan Frankrijk."),
    ("Rotterdam heeft de grootste haven van Europa.", "Amsterdam is de stad waar de regering zit."),
]


def cap_maker(R, lv):
    p, h = R.choice(PROV)
    if R.random() < 0.5:
        w = [x[1] for x in PROV if x[0] != p]
        R.shuffle(w)
        return item("Wat is de hoofdstad van de provincie %s?" % p, h, w[:3], "De hoofdstad van %s is %s." % (p, h))
    w = [x[0] for x in PROV if x[0] != p]
    R.shuffle(w)
    return item("%s is de hoofdstad van welke provincie?" % h, p, w[:3], "%s is de hoofdstad van %s." % (h, p))


def city_maker(R, lv):
    p = R.choice(sorted(CITY))
    c = R.choice(CITY[p])
    w = [x for x in PNAMES if x != p]
    R.shuffle(w)
    return item("In welke provincie ligt %s?" % c, p, w[:3], "%s ligt in %s." % (c, p))


def trap_maker(R, lv):
    c, p, h = R.choice(TRAP)
    o = [x[1] for x in PROV if x[0] != p]
    R.shuffle(o)
    return item("Wat is de hoofdstad van de provincie %s?" % p, h, [c] + o[:2],
                "De provinciehoofdstad is %s. %s is een grote stad in %s, maar niet de hoofdstad." % (h, c, p))


UNITS = [
    U("van-republiek-tot-koninkrijk", 1, "Van Republiek tot koninkrijk: KNM-examen", "Republiek en koninkrijk",
      "Oefenvragen voor het KNM-examen over de geschiedenis tot 1900: Tachtigjarige Oorlog, Gouden Eeuw, VOC en slavernij, Franse tijd, koninkrijk en de Grondwet van 1848.",
      "Opstand, Gouden Eeuw, 1848", "Willem van Oranje, de VOC en de WIC, slavernij en Keti Koti, Willem I, Thorbecke en de Grondwet van 1848.",
      "De geschiedenis van Nederland van de Opstand tot 1900",
      ["Vanaf <b>1568</b> vochten de Nederlanden tegen Spanje (de <b>Tachtigjarige Oorlog</b>). Leider was <b>Willem van Oranje</b>. Zo ontstond de Republiek.",
       "In de <b>Gouden Eeuw</b> (17e eeuw) bloeiden handel, kunst en wetenschap (VOC, Rembrandt). Er was ook <b>slavernij</b>; die werd pas in <b>1863</b> afgeschaft.",
       "In <b>1815</b> werd Nederland een koninkrijk met <b>Willem I</b>. Met de <b>Grondwet van 1848</b> (Thorbecke) werden de ministers verantwoordelijk."],
      [("Wat kwam eerst: de VOC of de Grondwet van Thorbecke?", ["De VOC: 1602", "De Grondwet van Thorbecke: 1848"], "De VOC")],
      ["De Gouden Eeuw (17e eeuw) verwarren met de negentiende eeuw.", "Denken dat Willem van Oranje de eerste koning was; dat was Willem I in 1815.",
       "Vergeten dat de slavernij pas in 1863 werd afgeschaft."],
      [("Waarom is 1848 zo belangrijk?", "Met de nieuwe Grondwet van Thorbecke werden de ministers verantwoordelijk voor het beleid en kreeg het parlement meer macht."),
       ("Wat is Keti Koti?", "Op 1 juli herdenken en vieren mensen de afschaffing van de slavernij in Suriname en op de Antillen in 1863.")],
      dict(qa=GE1_QA, tf=GE1_TF, topic="de geschiedenis tot 1900", w_roman=3, w_count=1),
      [(14, C.first_of(EV1)), (12, C.order3(EV1)), (12, C.when(EV1)), (10, C.between(EV1)),
       (14, C.people(PEOPLE1, "Wie wordt hier bedoeld: %s?", "Wie was %s?")), C.pr(TERM1, "Wat betekent ‘%s’?", "Hoe noem je dit: %s?", 14)]
      + C.grp(G1, 10, 6)),
    U("nederland-in-de-twintigste-eeuw", 2, "Nederland in de twintigste eeuw: KNM-examen", "De twintigste eeuw",
      "Oefenvragen voor het KNM-examen over de geschiedenis na 1900: kiesrecht, Tweede Wereldoorlog, 4 en 5 mei, Watersnoodramp, dekolonisatie, gastarbeiders en de euro.",
      "1940–1945: bezetting en bevrijding", "Kiesrecht voor vrouwen, de oorlog en de Holocaust, de Watersnoodramp, Indonesië en Suriname, gastarbeiders en Europa.",
      "De geschiedenis van Nederland sinds 1900",
      ["In <b>1917</b> kregen alle mannen kiesrecht, in <b>1919</b> ook vrouwen. In de Eerste Wereldoorlog bleef Nederland neutraal.",
       "Van <b>1940 tot 1945</b> was Nederland bezet. Op <b>4 mei</b> herdenken we de oorlogsslachtoffers, op <b>5 mei</b> vieren we de bevrijding.",
       "Na de oorlog: wederopbouw, de <b>Watersnoodramp</b> (1953) en de Deltawerken, onafhankelijkheid van <b>Indonesië</b> (1949) en <b>Suriname</b> (1975), en gastarbeiders."],
      [("Waarom zijn 4 en 5 mei verschillende dagen?", ["4 mei: herdenken van de slachtoffers", "5 mei: vieren van de vrijheid"], "Eerst herdenken, dan vieren")],
      ["4 mei en 5 mei door elkaar halen.", "Denken dat Nederland in de Eerste Wereldoorlog bezet was; het bleef neutraal.",
       "Denken dat vrouwen al in 1848 mochten stemmen; dat was pas in 1919."],
      [("Wat gebeurt er op 4 mei om 20.00 uur?", "Dan is er in heel Nederland twee minuten stilte om de oorlogsslachtoffers te herdenken."),
       ("Waarom wonen er veel mensen met een Turkse of Marokkaanse achtergrond in Nederland?", "In de jaren zestig werden gastarbeiders geworven; velen bleven en haalden hun gezin.")],
      dict(qa=GE2_QA, tf=GE2_TF, topic="de geschiedenis na 1900", w_roman=3, w_count=1),
      [(14, C.first_of(EV2)), (12, C.order3(EV2)), (12, C.when(EV2)), (10, C.between(EV2)),
       (10, C.people(PEOPLE2, "Wie wordt hier bedoeld: %s?", "Wie was %s?")), C.pr(TERM2, "Wat betekent ‘%s’?", "Hoe noem je dit: %s?", 14)]
      + C.grp(G2, 10, 6)),
    U("geografie-provincies-en-water", 3, "Geografie, provincies en water: KNM-examen", "Geografie en water",
      "Oefenvragen voor het KNM-examen over de geografie van Nederland: 12 provincies en hun hoofdsteden, steden, grenzen, rivieren, Waddeneilanden, polders en dijken.",
      "12 provincies, veel water", "Provinciehoofdsteden zoals Haarlem en Den Haag, grenzen met Duitsland en België, rivieren, Waddeneilanden, polders en het Koninkrijk.",
      "De geografie van Nederland en het Koninkrijk",
      ["Nederland heeft <b>12 provincies</b>. Let op: de grootste stad is niet altijd de hoofdstad, zoals Amsterdam (hoofdstad van Noord-Holland is <b>Haarlem</b>).",
       "Ongeveer een kwart van het land ligt <b>onder de zeespiegel</b>. Dijken, duinen, <b>polders</b> en gemalen beschermen het land. Grote rivieren: Rijn, Maas en IJssel.",
       "Het <b>Koninkrijk</b> bestaat uit Nederland, Aruba, Curaçao en Sint Maarten. Bonaire, Sint Eustatius en Saba zijn bijzondere gemeenten."],
      [("Wat is de hoofdstad van Zuid-Holland?", ["Rotterdam is de grootste stad", "Maar de hoofdstad is Den Haag"], "Den Haag")],
      ["Amsterdam als hoofdstad van Noord-Holland noemen; dat is Haarlem.", "Denken dat Nederland aan Frankrijk grenst; alleen aan België en Duitsland.",
       "Denken dat Suriname nog bij het Koninkrijk hoort; Suriname is sinds 1975 onafhankelijk."],
      [("Waarom heet het land ‘Nederland’?", "Omdat een groot deel van het land laag ligt, aan de monding van grote rivieren."),
       ("Wat is het verschil tussen Holland en Nederland?", "Noord-Holland en Zuid-Holland zijn twee van de twaalf provincies; Nederland is het hele land.")],
      dict(qa=GEO_QA, tf=GEO_TF, topic="de geografie van Nederland", w_roman=2, w_count=1),
      [(24, cap_maker), (22, city_maker), (12, trap_maker)] 
      + C.grp(G_GEO, 12, 6) + C.grp(G_WATER, 14, 8)),
]
