# -*- coding: utf-8 -*-
"""
Driving theory (knowledge) test practice outside the US: one engine, one config per country.
Questions come from the makers in us_dmv.py (facts, cloze, fix the mistake, I/II/III, how many) plus each unit's own makers.
One unit = 1000 questions (50 sets x 20, easy -> hard).
  python3 tools/drv.py uk road-and-traffic-signs [slug|n ...] [--dry]
"""
import importlib
import random as _rnd
import re
import sys

import us_dmv as D
from uk_11p import Gen
from ws_common import write_unit, balance, example

UPDATED = "2026-12-19"
TIERS = ["Starter", "Core", "Stretch", "Challenge", "Exam level"]

US_WORDS = re.compile(r"\b(color|colors|colored|center|centered|favorite|behavior|tire|tires|curb|curbs|sidewalk|sidewalks|freeway|gasoline|"
                      r"crosswalk|crosswalks|license|licenses|labeled|traveling|traveled|meters|kilometers|liter|liters|defense|gray|"
                      r"trunk|hood|windshield|parking lot|turn signal|turn signals|stick shift)\b", re.I)

CA_WORDS = re.compile(r"\b(color|colors|colored|center|centered|centers|favorite|behavior|meter|meters|kilometer|kilometers|liter|liters|"
                      r"mph|miles?|feet|foot|inches|license|licenses|railroad|gray|traveling|traveled|neighbor|defense|DMV|your state|"
                      r"lorry|motorway|kerb|tyre|tyres|petrol|carriageway|give way)\b", re.I)
CA_CIT_WORDS = re.compile(CA_WORDS.pattern.replace("railroad|", ""), re.I)
CA_GRADES = {"road-signs": (1, "Road Signs", "ca_drv_d1"), "rules-of-the-road": (2, "Rules of the Road", "ca_drv_d2"),
             "safe-driving": (3, "Safe Driving", "ca_drv_d3")}

AU_WORDS = re.compile(r"\b(color|colors|colored|center|centered|centers|favorite|behavior|meter|meters|kilometer|kilometers|liter|liters|"
                      r"mph|miles?|feet|foot|inches|license|licenses|railroad|gray|traveling|traveled|neighbor|defense|DMV|province|"
                      r"curb|curbs|tire|tires|gasoline|gas station|sidewalk|sidewalks|crosswalk|crosswalks|yield|yields|yielding|"
                      r"parking lot|hood|trunk|windshield|turn signals?|lorry|recognize|recognized|counterclockwise|traffic control person)\b", re.I)

IN_WORDS = re.compile(r"\b(color|colors|colored|center|centered|centers|favorite|behavior|meter|meters|kilometer|kilometers|liter|liters|"
                      r"mph|miles?|feet|foot|inches|license|licenses|railroad|gray|traveling|traveled|neighbor|defense|DMV|"
                      r"curb|curbs|tire|tires|gasoline|gas station|sidewalk|sidewalks|crosswalk|crosswalks|yield|yields|yielding|freeway|"
                      r"parking lot|hood|trunk|windshield|turn signals?|recognize|recognized|counterclockwise|kangaroos?|P-plates?|demerit)\b", re.I)

PH_WORDS = re.compile(r"\b(colour|colours|coloured|centre|centred|favourite|behaviour|metre|metres|kilometre|kilometres|litre|litres|tyre|tyres|kerb|kerbs|"
                      r"licence|licences|recognise|recognised|travelling|travelled|neighbour|defence|grey|petrol|lorry|motorway|carriageway|"
                      r"mph|miles?|feet|foot|inches|DMV|anticlockwise|signalling|signalled|kangaroos?|demerit|province of Ontario|L-plates?)\b", re.I)

NZ_WORDS = re.compile(r"\b(color|colors|colored|center|centered|centers|favorite|behavior|meter|meters|kilometer|kilometers|liter|liters|"
                      r"mph|miles?|feet|foot|inches|license|licenses|railroad|gray|traveling|traveled|neighbor|defense|DMV|province|NSW|Australian?|"
                      r"curb|curbs|tire|tires|gasoline|gas station|sidewalk|sidewalks|crosswalk|crosswalks|yield|yields|yielding|freeway|"
                      r"parking lot|hood|trunk|windshield|turn signals?|recognize|recognized|counterclockwise|kangaroos?|wombats?|P-plates?|"
                      r"traffic controller|roadwork|bat|000|lorry)\b", re.I)

IE_WORDS = re.compile(r"\b(color|colors|colored|center|centered|centers|favorite|behavior|meter|meters|kilometer|kilometers|liter|liters|"
                      r"mph|miles?|feet|foot|inches|license|licenses|railroad|gray|traveling|traveled|neighbor|defense|DMV|province|NSW|Australian?|"
                      r"curb|curbs|tire|tires|gasoline|gas station|sidewalk|sidewalks|crosswalk|crosswalks|freeway|give way|giving way|"
                      r"parking lot|hood|trunk|windshield|recognize|recognized|counterclockwise|kangaroos?|kiwi|P-plates?|state highway|"
                      r"roadwork|ute|911|lorry|zip merge|police officer)\b", re.I)

NG_WORDS = re.compile(r"\b(color|colors|colored|center|centered|centers|favorite|behavior|meter|meters|kilometer|kilometers|liter|liters|"
                      r"mph|miles?|inches|license|licenses|railroad|gray|traveling|traveled|neighbor|defense|DMV|NSW|Australian?|"
                      r"curb|curbs|tire|tires|gasoline|gas station|crosswalk|crosswalks|freeway|motorway|motorways|robot|robots|hooter|bakkie|K53|"
                      r"parking lot|hood|trunk|windshield|recognize|recognized|counterclockwise|kangaroos?|kiwi|P-plates?|N-plates?|state highway|"
                      r"roadwork|ute|911|999|lorry|lorries|Garda|Gardaí|rand|Code 8|Singapore|province|provinces)\b", re.I)

ZA_WORDS =re.compile(r"\b(color|colors|colored|center|centered|centers|favorite|behavior|meter|meters|kilometer|kilometers|liter|liters|"
                      r"mph|miles?|inches|license|licenses|railroad|gray|traveling|traveled|neighbor|defense|DMV|NSW|Australian?|"
                      r"curb|curbs|tire|tires|gasoline|gas station|crosswalk|crosswalks|give way|giving way|motorway|motorways|hard shoulder|"
                      r"parking lot|hood|trunk|windshield|recognize|recognized|counterclockwise|kangaroos?|kiwi|P-plates?|N-plates?|L-plates?|state highway|"
                      r"roadwork|ute|911|999|lorry|lorries|Garda|Gardaí|footpath|turn signal|zip merge|demerit)\b", re.I)

SG_WORDS = re.compile(r"\b(color|colors|colored|center|centered|centers|favorite|behavior|meter|meters|kilometer|kilometers|liter|liters|"
                      r"mph|miles?|feet|inches|license|licenses|railroad|gray|traveling|traveled|neighbor|defense|DMV|NSW|Australian?|province|"
                      r"curb|curbs|tire|tires|gasoline|gas station|crosswalk|crosswalks|yield|yields|yielding|freeway|motorway|motorways|"
                      r"hood|trunk|windshield|recognize|recognized|counterclockwise|kangaroos?|kiwi|P-plates?|N-plates?|state highway|"
                      r"roadwork|ute|bakkie|robots?|Garda|Gardaí|turn signal|national speed limit)\b", re.I)

MY_WORDS = re.compile(r"\b(color|colors|colored|center|centered|centers|favorite|behavior|meter|meters|kilometer|kilometers|liter|liters|"
                      r"mph|miles?|feet|inches|license|licenses|railroad|gray|traveling|traveled|neighbor|defense|DMV|NSW|Australian?|province|"
                      r"curb|curbs|tire|tires|gasoline|gas station|crosswalk|crosswalks|yield|yields|yielding|freeway|"
                      r"hood|trunk|windshield|recognize|recognized|counterclockwise|kangaroos?|kiwi|P-plates?|N-plates?|state highway|"
                      r"roadwork|ute|bakkie|robots?|Garda|Gardaí|turn signal|Singapore|ERP|EMAS|LTA|silver zones?|BTT|FTT|DIPS|995|"
                      r"PIE|AYE|CTE|ECP|KPE|TPE|SLE|BKE|KJE|MCE|HDB|MRT|Traffic Police)\b", re.I)

DE_WORDS = re.compile(r"\b(the|and|you|your|sign|road|which|what|driver|driving|licence|license|true|false|only|ahead|"
                      r"Strasse\w*|Fussg\w*|grösser\w*|Grösse|ausser\w*|Massnahme\w*|draussen|schliessen)\b")

FR_CIV_WORDS = re.compile(r"\b(the|and|you|your|which|what|true|false|only|und|oder|nicht|vous|votre|vos)\b")
ES_CCSE_WORDS = re.compile(r"\b(the|and|you|your|which|what|true|false|only|und|oder|nicht|celular|carro|manejar|computadora|ustedes|vosotros|vuestro|vuestra)\b")
NL_KNM_WORDS = re.compile(r"\b(the|and|you|your|which|what|true|false|only|gsm|kasticket|Januar|Bundestag)\b")
AT_CIT_WORDS = re.compile(r"\b(the|and|you|your|which|what|true|false|only|Januar|Strasse\w*|ausser\w*|Massnahme\w*|Bundestag\w*)\b")
DE_CIT_WORDS = re.compile(r"\b(the|and|you|your|which|what|true|false|only|Strasse\w*|ausser\w*|Massnahme\w*|gross|grösser\w*)\b")

CH_WORDS = re.compile(r"(ß|\b(the|and|you|your|sign|road|which|what|driver|driving|licence|license|true|false|only|ahead|"
                      r"Vorfahrt\w*|Bußgeld\w*|Bussgeld\w*|Flensburg|Euro|Pkw|Lkw|StVO|Gehweg\w*|Bürgersteig\w*|Zebrastreifen|Ampel\w*|"
                      r"Probezeit von zwei|Richtgeschwindigkeit von 130|Fahrerlaubnis\w*|Führerschein\w*|Deutschland)\b)|€")

AT_WORDS = re.compile(r"\b(the|and|you|your|sign|road|which|what|driver|driving|licence|license|true|false|only|ahead|"
                      r"Vorfahrt\w*|Bußgeld\w*|Bussgeld\w*|Flensburg|Punkte in|Fahrerlaubnis\w*|Zebrastreifen|Bürgersteig\w*|Deutschland|"
                      r"Trottoir\w*|Velo\w*|parkier\w*|Franken|Vortritt\w*|Kreisel\w*|Führerausweis\w*|Lernfahr\w*|Personenwagen|Lastwagen|"
                      r"Sicherheitslinie\w*|Strasse\w*|Fussg\w*|ausserorts|innerorts|Ordnungsbusse\w*|Signal\w*|SVG|VRV|Schweiz\w*)\b|CHF")

FR_WORDS = re.compile(r"\b(the|and|you|your|sign|road|which|what|driver|driving|licence|license|true|false|only|ahead|"
                      r"und|oder|nicht|Straße|Fahrer|Zeichen|Autobahn|Führerschein)\b")

IT_WORDS = re.compile(r"\b(the|and|you|your|sign|road|which|what|driver|driving|licence|license|only|ahead|"
                      r"und|oder|nicht|Straße|Fahrer|Zeichen|Autobahn|Führerschein|panneau|chaussée|voiture|conducteur|permis)\b")

ES_WORDS = re.compile(r"\b(the|and|you|your|sign|road|which|what|driver|driving|licence|license|only|ahead|"
                      r"und|oder|nicht|Straße|Fahrer|Autobahn|panneau|chaussée|voiture|conducteur|permis|patente|strada|segnale|autostrada|"
                      r"carné|aparcar|aparcamiento|manejar|celular|cuadra|carro|vereda|banqueta|kilómetros por hora)\b")

BR_WORDS = re.compile(r"\b(the|and|you|your|sign|road|which|what|driver|driving|licence|license|only|ahead|"
                      r"señal|calzada|glorieta|coche|carné|conductor|conducir|autopista|"
                      r"telemóvel|comboio|passadeira|rotunda|autoestrada|peão|peões|carta de condução|travão|travar|camião|autocarro|"
                      r"und|oder|nicht|Straße|panneau|voiture|patente|strada)\b")

PL_WORDS = re.compile(r"\b(the|and|you|your|sign|road|which|what|driver|driving|licence|license|only|ahead|"
                      r"und|oder|nicht|Straße|panneau|voiture|patente|strada|señal|coche|conductor|"
                      r"semafor)\b")

NL_WORDS = re.compile(r"\b(the|and|you|your|sign|road|which|what|driver|driving|licence|license|only|ahead|"
                      r"und|oder|nicht|Straße|panneau|voiture|strada|señal|coche|conductor|kierowca|"
                      r"Führerschein|Fahrer|gsm|kasticket|stilstaan verboden 1 minuut)\b")

BEVL_WORDS = re.compile(r"\b(the|and|you|your|sign|road|which|what|driver|driving|licence|license|only|ahead|"
                        r"und|oder|nicht|Straße|panneau|voiture|strada|señal|coche|conductor|kierowca|"
                        r"Führerschein|Fahrer|CBR|APK|Nederland\w*|RVV|BABW|vluchtstrook|gelijkwaardig\w*|erf|km/h|stilstaan verboden 1 minuut)\b")

BEFR_WORDS = re.compile(r"\b(the|and|you|your|sign|road|which|what|driver|driving|licence|license|true|false|only|ahead|"
                        r"und|oder|nicht|Straße|Fahrer|Zeichen|Autobahn|Führerschein|France|probatoire|retrait de points|km/u)\b")

SE_WORDS = re.compile(r"\b(the|and|you|your|sign|road|which|what|driver|driving|licence|license|only|ahead|"
                      r"und|oder|nicht|Straße|panneau|voiture|strada|señal|coche|conductor|kierowca|verkeer|rijbewijs|"
                      r"Führerschein|Fahrer|kørekort|bilist|førerkort|vegen|kjøre|ikkje)\b")

NO_WORDS = re.compile(r"\b(the|and|you|your|sign|road|which|what|driver|driving|licence|license|only|ahead|"
                      r"und|oder|nicht|Straße|panneau|voiture|strada|señal|coche|conductor|kierowca|verkeer|rijbewijs|"
                      r"Führerschein|Fahrer|kørekort|bilist|körkort|vägen|köra|inte|och|väjningsplikt|Sverige|km/h|Trafikverket)\b|[äöÄÖ]")

DK_WORDS = re.compile(r"\b(the|and|you|your|sign|road|which|what|driver|driving|licence|license|only|ahead|"
                      r"und|oder|nicht|Straße|panneau|voiture|strada|señal|coche|conductor|kierowca|verkeer|rijbewijs|"
                      r"Führerschein|Fahrer|körkort|vägen|köra|inte|och|förare|førerkort|vegen|kjøre|ikke å|ikkje|skilt|trafikkskilt|"
                      r"fartsgrense|forkjørsvei|vikeplikt for|Norge|norsk|tettbygd|bilen din|hjort|elg|veg|Statens vegvesen)\b|[äöÄÖ]")

KO_WORDS = re.compile(r"\b(the|and|you|your|sign|road|which|what|driver|driving|licence|license|only|ahead|"
                      r"und|oder|nicht|panneau|voiture|señal|coche|kierowca|vägmärke)\b|[ぁ-んァ-ヶ]|[一-龥]")

ID_WORDS = re.compile(r"\b(the|and|you|your|sign|road|which|what|driver|driving|licence|license|only|ahead|"
                      r"und|oder|nicht|señal|coche|kierowca|vägmärke|verkeer|polis|kenderaan|lesen|memandu|kerana)\b|[ぁ-んァ-ヶ가-힣]|[一-龥]")

NL_B1_WORDS = re.compile(r"\b(the|you|your|which|what|only|meaning|answer|text says|bir|için|cümle|jest|oraz|zdanie|encaja|hueco|oración|también|vous|texte|réponse|risposta|parola|significato|della|nella|resposta|lacuna|frase|você)\b|[ąęłńśźżćĄĘŁŃŚŹŻĆñ¿¡ãõç]|[ぁ-んァ-ヶ가-힣]|[一-龥]")
ID_B1_WORDS = re.compile(r"\b(the|you|your|which|what|only|meaning|answer|text says|kerana|jawapan|ayat|bir|için|cümle|jest|oraz|zdanie|encaja|hueco|oración|también|vous|texte|réponse|risposta|parola|significato|resposta|lacuna|você|antwoord|zin)\b|[ąęłńśźżćĄĘŁŃŚŹŻĆñ¿¡ãõç]|[ぁ-んァ-ヶ가-힣]|[一-龥]")
KO_B1_WORDS = re.compile(r"\b(the|you|your|which|what|only|meaning|answer|text says|kamu|yang|dengan|bạn|của|và|bir|için|cümle|jest|oraz|zdanie|encaja|hueco|oración|también|vous|texte|réponse|risposta|parola|significato|resposta|lacuna|você|antwoord)\b|[ąęłńśźżćĄĘŁŃŚŹŻĆñ¿¡ơưạảấầẩẫậắằẳẵặẹẻẽếềểễệỉịọỏốồổỗộớờởỡợụủứừửữựỳỵỷỹđ]|[ぁ-んァ-ヶ]|[一-龥]")
VI_B1_WORDS = re.compile(r"\b(the|you|your|which|what|only|meaning|answer|text says|kamu|yang|dengan|bir|için|cümle|jest|oraz|zdanie|encaja|hueco|oración|también|vous|texte|réponse|risposta|parola|significato|resposta|lacuna|você|antwoord)\b|[ąęłńśźżćĄĘŁŃŚŹŻĆñ¿¡]|[ぁ-んァ-ヶ가-힣]|[一-龥]")
SV_B1_WORDS = re.compile(r"\b(the|you|your|which|what|only|meaning|answer|text says|het|een|niet|antwoord|ikke|hvad|hvilket|bir|için|cümle|jest|oraz|zdanie|encaja|hueco|oración|también|vous|texte|réponse|risposta|parola|significato|resposta|lacuna|você)\b|[æøÆØąęłńśźżćĄĘŁŃŚŹŻĆñ¿¡]|[ぁ-んァ-ヶ가-힣]|[一-龥]")
NB_B1_WORDS = re.compile(r"\b(the|you|your|which|what|only|meaning|answer|text says|het|een|niet|antwoord|och|inte|vad|också|mycket|frågan|hvad|bir|için|cümle|jest|oraz|zdanie|encaja|hueco|oración|también|vous|texte|réponse|risposta|parola|significato|resposta|lacuna|você)\b|[ąęłńśźżćĄĘŁŃŚŹŻĆñ¿¡]|[ぁ-んァ-ヶ가-힣]|[一-龥]")
PT_B1_WORDS = re.compile(r"\b(the|you|your|which|what|only|meaning|answer|text says|bir|için|cümle|jest|oraz|zdanie|encaja|hueco|oración|también|vous|texte|réponse|risposta|parola|significato|della|nella)\b|[ąęłńśźżćĄĘŁŃŚŹŻĆñ¿¡]|[ぁ-んァ-ヶ가-힣]|[一-龥]")
IT_B1_WORDS = re.compile(r"\b(the|you|your|which|what|only|meaning|answer|text says|bir|için|cümle|jest|oraz|zdanie|encaja|hueco|oración|también|vous|texte|réponse|phrase)\b|[ąęłńśźżćĄĘŁŃŚŹŻĆñ¿¡]|[ぁ-んァ-ヶ가-힣]|[一-龥]")
FR_B1_WORDS = re.compile(r"\b(the|you|your|which|what|only|meaning|answer|text says|bir|için|cümle|jest|oraz|zdanie|encaja|hueco|pone|frase|oración|también)\b|[ąęłńśźżćĄĘŁŃŚŹŻĆñ¿¡]|[ぁ-んァ-ヶ가-힣]|[一-龥]")
ES_B1_WORDS = re.compile(r"\b(the|you|your|which|what|only|meaning|answer|correct|sentence|text says|bir|için|cümle|jest|oraz|zdanie)\b|[ąęłńśźżćĄĘŁŃŚŹŻĆ]|[ぁ-んァ-ヶ가-힣]|[一-龥]")
PL_B1_WORDS = re.compile(r"\b(the|you|your|which|what|only|meaning|answer|correct|sentence|text says|bir|ve|için|cümle)\b|[ぁ-んァ-ヶ가-힣]|[一-龥]")
TR_B1_WORDS = re.compile(r"\b(the|you|your|which|what|only|meaning|answer|correct|sentence|text says|"
                         r"I(?:leri|ki|lk|şaret|nsan|ç|çin|zin|lgili|yi|htiyaç|ndir|stanbul|zmir)\w*)\b|[ぁ-んァ-ヶ가-힣]|[一-龥]")
TR_WORDS = re.compile(r"\b(the|and|you|your|sign|road|which|what|driver|driving|licence|license|only|ahead|"
                      r"und|oder|nicht|señal|coche|kierowca|vägmärke|verkeer|lesen|memandu|rambu|jalan|"
                      r"I(?:leri|ki|lk|şaret|nsan|ç|çin|zin|lgili|yi|htiyaç|ndir|stanbul|zmir)\w*)\b|[ぁ-んァ-ヶ가-힣]|[一-龥]")

MX_WORDS = re.compile(r"\b(the|and|you|your|sign|road|which|what|driver|driving|licence|license|only|ahead|"
                      r"und|oder|nicht|Straße|panneau|voiture|patente|strada|"
                      r"carné|aparcar|aparcamiento|aparcado|turismo|autovía|arcén|móvil|ordenador|coche|autoescuela|DGT|vosotros|conducís|"
                      r"vuestro|vuestra|permiso B)\b|€")

AR_WORDS = re.compile(r"\b(the|and|you|your|sign|road|which|what|driver|driving|licence|license|only|ahead|"
                      r"und|oder|nicht|Straße|panneau|voiture|strada|"
                      r"carné|aparcar|aparcamiento|aparcado|autovía|arcén|móvil|ordenador|coche|autoescuela|DGT|vosotros|vuestro|vuestra|"
                      r"camellón|banqueta|acotamiento|rebasar|rebasa|rebasó|glorieta|llanta|llantas|tope|topes|claxon|tarjeta de circulación|"
                      r"INE|NOM|tenencia|verificación vehicular|refacción|balatas|cajuela|cofre|carretera|carreteras|manejas|puedes|debes|tienes|"
                      r"oríllate|detente|ponte|cámbiate|federal|federales|neblina|Ángeles Verdes|pirámide de movilidad|uno y uno)\b|€", re.I)

VN_WORDS = re.compile(r"\b(the|and|you|your|sign|road|which|what|driver|driving|licence|license|only|ahead|"
                      r"und|oder|nicht|señal|coche|kierowca|verkeer|rambu|jalan|mph)\b|[ぁ-んァ-ヶ가-힣]|[一-龥]")

class _TWBad:
    """English words, mainland words and simplified characters must not appear in the Taiwan pages"""
    EN = re.compile(r"\b(the|and|you|your|sign|road|which|what|driver|driving|licence|license|only|ahead|km/h|mph)\b|[ぁ-んァ-ヶ가-힣]|"
                    r"司機|視頻|信息|質量|軟件|出租車|摩托車|高速路|斑馬線|紅綠燈|(?<!學習)駕駛證|交警|公里/小時")
    OK = set("台干里占布只才祕著於後裡准")

    def __init__(self):
        import opencc
        self.cc = opencc.OpenCC("s2tw")

    def search(self, t):
        m = self.EN.search(t)
        if m:
            return m
        for ch in t:
            if "\u3400" <= ch <= "\u9fff" and ch not in self.OK and self.cc.convert(ch) != ch:
                return re.search(re.escape(ch), t)
        return None


TW_WORDS = _TWBad()

class _CNBad:
    """English words, Taiwan words and traditional characters must not appear in the China pages"""
    EN = re.compile(r"\b(the|and|you|your|sign|road|which|what|driver|driving|licence|license|only|ahead|mph)\b|[ぁ-んァ-ヶ가-힣]|"
                    r"监理|公路局|记点|罚锾|新台币|新臺幣|机车|台湾|臺|公尺|回车|驾照|号志|停车再开|平交道|栅门|速限")
    OK = set("著")

    def __init__(self):
        import opencc
        self.cc = opencc.OpenCC("t2s")

    def search(self, t):
        m = self.EN.search(t)
        if m:
            return m
        for ch in t:
            if "\u3400" <= ch <= "\u9fff" and ch not in self.OK and self.cc.convert(ch) != ch:
                return re.search(re.escape(ch), t)
        return None


CN_WORDS = _CNBad()

TH_WORDS = re.compile(r"\b(the|and|you|your|sign|road|which|what|driver|driving|licence|license|only|ahead|"
                      r"und|oder|nicht|señal|coche|rambu|jalan|biển|xe)\b|[ぁ-んァ-ヶ가-힣]|[一-龥]")

CONF = {
    "th": dict(
        country="th", subject="driving-test", seed=11500000, bad=TH_WORDS, lang="th",
        seo="ข้อสอบใบขับขี่รถยนต์ %s: 1000 ข้อพร้อมเฉลย",
        code="ข้อสอบใบขับขี่รถยนต์ (ภาคทฤษฎี): %s",
        tail=" (แนวข้อสอบใบขับขี่รถยนต์ตามพระราชบัญญัติจราจรทางบก พ.ศ. 2522 และกฎกระทรวงที่เกี่ยวข้อง)",
        note=("ข้อสอบในหน้านี้เป็นแบบฝึกที่เว็บไซต์นี้เขียนขึ้นเองตามพระราชบัญญัติจราจรทางบก พ.ศ. 2522 ที่แก้ไขเพิ่มเติม และกฎกระทรวงที่เกี่ยวข้อง "
              "ไม่ใช่ข้อสอบจริงของกรมการขนส่งทางบก ข้อสอบภาคทฤษฎีจริงมี 50 ข้อ ต้องตอบถูกอย่างน้อย 45 ข้อจึงจะผ่าน "
              "กฎหมาย อัตราโทษ และระบบตัดแต้มอาจเปลี่ยนแปลงได้ ก่อนสอบควรตรวจสอบข้อมูลล่าสุดจากกรมการขนส่งทางบก"),
        grades={"road-signs": (1, "ป้ายจราจร สัญญาณไฟ และเครื่องหมาย", "th_drv_d1"), "traffic-rules": (2, "กฎจราจร", "th_drv_d2"),
                "safe-driving": (3, "การขับขี่อย่างปลอดภัยและผู้ขับขี่", "th_drv_d3")}),
    "cn": dict(
        country="cn", subject="driving-test", seed=12100000, bad=CN_WORDS, lang="zhs",
        seo="科目一 %s：1000 题练习（附答案）",
        code="机动车驾驶人科目一（小型汽车）：%s",
        tail="（依据《道路交通安全法》《道路交通安全法实施条例》和 GB 5768《道路交通标志和标线》编写的科目一练习）",
        note=("本页题目依据《道路交通安全法》《道路交通安全法实施条例》《机动车驾驶证申领和使用规定》《道路交通安全违法行为记分管理办法》"
              "和 GB 5768《道路交通标志和标线》，由本站编写供练习使用，并不是公安机关交通管理部门的考试题库。"
              "科目一考试共 100 题，满分 100 分，90 分及格。法规、罚款和记分规定可能修改，各地也有不同的规定，考试前请通过「交管 12123」或当地车管所确认最新的规定。"),
        grades={"road-signs": (1, "交通标志、信号灯与标线", "cn_drv_d1"), "traffic-rules": (2, "道路通行规定", "cn_drv_d2"),
                "safe-driving": (3, "安全驾驶与驾驶人的责任", "cn_drv_d3")}),
    "tw": dict(
        country="tw", subject="driving-test", seed=11000000, bad=TW_WORDS, lang="zh",
        seo="汽車駕照筆試 %s：1000 題練習附解答",
        code="汽車駕照筆試（普通小型車）：%s",
        tail="（依《道路交通管理處罰條例》《道路交通安全規則》與《道路交通標誌標線號誌設置規則》編寫的汽車駕照筆試練習）",
        note=("本頁題目依《道路交通管理處罰條例》《道路交通安全規則》《道路交通標誌標線號誌設置規則》等規定，由本站編寫供練習使用，並不是公路局的筆試題庫。"
              "自 2026 年 6 月 30 日起，汽車筆試取消是非題，改為 50 題選擇題，並加入危險感知影片題。法規、罰鍰與記點規定可能修正，考試前請到公路局監理服務網確認最新題庫與規定。"),
        grades={"road-signs": (1, "標誌、標線與號誌", "tw_drv_d1"), "traffic-rules": (2, "行車規則", "tw_drv_d2"),
                "safe-driving": (3, "安全駕駛與駕駛人責任", "tw_drv_d3")}),
    "vn": dict(
        country="vn", subject="thi-lai-xe", seed=10900000, bad=VN_WORDS, lang="vi",
        seo="Thi lý thuyết lái xe hạng B – %s: 1000 câu hỏi có đáp án",
        code="Thi lý thuyết sát hạch giấy phép lái xe hạng B: %s",
        tail=" (luyện thi lý thuyết lái xe hạng B theo Luật Trật tự, an toàn giao thông đường bộ năm 2024 và Quy chuẩn kỹ thuật quốc gia về báo hiệu đường bộ)",
        note=("Câu hỏi do trang web này biên soạn để luyện tập, dựa trên Luật Trật tự, an toàn giao thông đường bộ năm 2024, các văn bản hướng dẫn "
              "và Quy chuẩn kỹ thuật quốc gia về báo hiệu đường bộ; đây không phải bộ câu hỏi sát hạch chính thức. Đề thi lý thuyết thật có câu hỏi điểm liệt: "
              "trả lời sai câu điểm liệt là không đạt. Quy định, mức phạt và tốc độ có thể thay đổi, vì vậy hãy kiểm tra văn bản mới nhất trước khi thi."),
        grades={"bien-bao-hieu": (1, "Biển báo hiệu và tín hiệu", "vn_drv_d1"), "quy-tac-giao-thong": (2, "Quy tắc giao thông", "vn_drv_d2"),
                "lai-xe-an-toan": (3, "Lái xe an toàn và người lái xe", "vn_drv_d3")}),
    "mx": dict(
        country="mx", subject="examen-de-manejo", seed=10800000, bad=MX_WORDS, lang="es",
        seo="Examen de manejo – %s: 1000 preguntas con respuestas",
        code="Examen teórico para la licencia de manejo (automovilista): %s",
        tail=" (práctica para el examen teórico de la licencia de manejo de automovilista en México, según la Ley General de Movilidad y Seguridad Vial y la NOM-034-SCT2-2011 de señalamiento vial)",
        note=("Las preguntas siguen la Ley General de Movilidad y Seguridad Vial (2022) y la NOM-034-SCT2-2011 de señalamiento vial. "
              "Cada estado y cada municipio tiene su propio reglamento de tránsito, con multas, trámites y algunos límites distintos: "
              "son preguntas de práctica escritas para este sitio, no las del examen oficial de tu estado, así que revisa el reglamento vigente donde vas a tramitar tu licencia."),
        grades={"senales-de-transito": (1, "Señales de tránsito", "mx_drv_d1"), "reglas-de-transito": (2, "Reglas de tránsito", "mx_drv_d2"),
                "manejo-seguro": (3, "Manejo seguro y responsabilidad", "mx_drv_d3")}),
    "ar": dict(
        country="ar", subject="examen-de-manejo", seed=11600000, bad=AR_WORDS, lang="es",
        seo="Examen de manejo – %s: 1000 preguntas con respuestas",
        code="Examen teórico para la Licencia Nacional de Conducir (clase B): %s",
        tail=" (práctica para el examen teórico de la Licencia Nacional de Conducir clase B, según la Ley Nacional de Tránsito 24.449, su reglamentación y el Sistema de Señalización Vial Uniforme)",
        note=("Las preguntas siguen la Ley Nacional de Tránsito 24.449, su reglamentación (Decreto 779/95), la Ley 27.714 de alcohol cero y el Sistema de Señalización Vial Uniforme. "
              "Son preguntas de práctica escritas para este sitio, no las del examen oficial: cada municipio toma su propio examen y algunas provincias tienen normas propias. "
              "Revisá la normativa vigente en el centro emisor donde vas a tramitar tu licencia."),
        grades={"senales-de-transito": (1, "Señales de tránsito", "ar_drv_d1"), "reglas-de-transito": (2, "Reglas de tránsito", "ar_drv_d2"),
                "manejo-seguro": (3, "Manejo seguro y responsabilidad", "ar_drv_d3")}),
    "tr": dict(
        country="tr", subject="ehliyet-sinavi", seed=10700000, bad=TR_WORDS, lang="tr",
        seo="Ehliyet Sınavı Soruları – %s: 1000 Soru ve Cevap",
        code="Ehliyet sınavı (B sınıfı sürücü adayı e-sınavı): %s",
        tail=" (2918 sayılı Karayolları Trafik Kanunu ve Karayolları Trafik Yönetmeliği’ne göre B sınıfı ehliyet sınavı alıştırması)",
        note=("Bu sorular 2918 sayılı Karayolları Trafik Kanunu, Karayolları Trafik Yönetmeliği ve sürücü kurslarında okutulan konulara göre bu site için hazırlanmış "
              "alıştırma sorularıdır; MEB’in resmî sınav soruları değildir. Sürücü adayı e-sınavı 50 sorudan oluşur, süresi 45 dakikadır ve 70 puan alan başarılı sayılır. "
              "Kurallar, cezalar ve hız sınırları değişebileceği için sınavdan önce sürücü kursundan veya resmî kaynaklardan güncel bilgileri kontrol et."),
        grades={"trafik-isaretleri": (1, "Trafik İşaretleri", "tr_drv_d1"), "trafik-ve-cevre-bilgisi": (2, "Trafik ve Çevre Bilgisi", "tr_drv_d2"),
                "ilk-yardim-motor-ve-trafik-adabi": (3, "İlk Yardım, Motor ve Trafik Adabı", "tr_drv_d3")}),
    "id": dict(
        country="id", subject="ujian-sim", seed=10600000, bad=ID_WORDS, lang="id",
        seo="Latihan Ujian Teori SIM A – %s: 1000 Soal dan Pembahasan",
        code="Ujian teori SIM A: %s",
        tail=" (latihan ujian teori SIM A berdasarkan UU No. 22 Tahun 2009 tentang Lalu Lintas dan Angkutan Jalan serta PM 13 Tahun 2014 tentang Rambu Lalu Lintas)",
        note=("Soal ini adalah latihan buatan situs ini berdasarkan UU No. 22 Tahun 2009 tentang Lalu Lintas dan Angkutan Jalan, peraturan pelaksanaannya, "
              "dan PM 13 Tahun 2014 tentang Rambu Lalu Lintas; bukan soal resmi Korlantas Polri. Ujian teori SIM dikerjakan di komputer. "
              "Aturan, denda, dan batas kecepatan bisa berubah, jadi periksa ketentuan terbaru di Satpas atau situs resmi Korlantas Polri sebelum ujian."),
        grades={"rambu-dan-marka": (1, "Rambu, Marka, dan Lampu Lalu Lintas", "id_drv_d1"), "aturan-berlalu-lintas": (2, "Aturan Berlalu Lintas", "id_drv_d2"),
                "keselamatan-dan-pengemudi": (3, "Keselamatan dan Pengemudi", "id_drv_d3")}),
    "kr": dict(
        country="kr", subject="driving-test", seed=10500000, bad=KO_WORDS, lang="ko",
        seo="운전면허 학과시험 – %s: 1000문제와 정답·해설",
        code="운전면허 학과시험(필기): %s",
        tail=" (도로교통법·도로교통법 시행령·시행규칙에 따른 운전면허 학과시험 연습문제)",
        note=("이 문제는 도로교통법과 도로교통법 시행령·시행규칙을 바탕으로 이 사이트에서 직접 만든 연습문제이며, 도로교통공단이 공개한 문제은행의 문항이 아닙니다. "
              "실제 학과시험은 40문항이며, 1종 면허는 70점 이상, 2종 면허는 60점 이상이면 합격입니다. "
              "법령·범칙금·벌점은 바뀔 수 있으므로 시험 전에 도로교통공단(안전운전 통합민원) 등에서 최신 내용을 확인하세요."),
        grades={"road-signs": (1, "안전표지와 신호", "kr_drv_d1"), "traffic-laws": (2, "교통법규", "kr_drv_d2"),
                "safe-driving": (3, "안전운전과 운전자", "kr_drv_d3")}),
    "se": dict(
        country="se", subject="korkortsteori", seed=10400000, bad=SE_WORDS, lang="sv",
        seo="Körkortsteori B – %s: 1000 frågor med svar",
        code="Kunskapsprov för körkort B: %s",
        tail=" (övningsfrågor inför kunskapsprovet för körkort B, enligt trafikförordningen och vägmärkesförordningen)",
        note=("Frågorna bygger på trafikförordningen (1998:1276), vägmärkesförordningen (2007:90) och reglerna för körkort B. "
              "Det är övningsfrågor som har skrivits för den här webbplatsen, inte Trafikverkets egna provfrågor. Kunskapsprovet har 70 frågor, "
              "varav 65 räknas, och du behöver minst 52 rätt för att bli godkänd. Regler, böter och hastighetsgränser ändras ibland, "
              "så kontrollera de regler som gäller före provet, till exempel hos din trafikskola eller på Trafikverkets och Transportstyrelsens webbplatser."),
        grades={"vagmarken-och-signaler": (1, "Vägmärken och signaler", "se_drv_d1"), "trafikregler": (2, "Trafikregler", "se_drv_d2"),
                "foraren-och-sakerhet": (3, "Föraren och säkerheten", "se_drv_d3")}),
    "no": dict(
        country="no", subject="teoriprove", seed=11800000, bad=NO_WORDS, lang="nb",
        seo="Teoriprøven klasse B – %s: 1000 spørsmål med svar",
        code="Teoriprøven for førerkort klasse B: %s",
        tail=" (øvingsspørsmål til teoriprøven for førerkort klasse B, etter trafikkreglene og skiltforskriften)",
        note=("Spørsmålene bygger på vegtrafikkloven, trafikkreglene, skiltforskriften og reglene for førerkort klasse B. "
              "Det er øvingsspørsmål som er skrevet for dette nettstedet, ikke Statens vegvesens egne prøvespørsmål. Teoriprøven har 45 spørsmål, "
              "og du kan ha høyst 7 feil. Regler, bøter og fartsgrenser endres av og til, "
              "så sjekk reglene som gjelder før prøven, for eksempel hos trafikkskolen din eller på Statens vegvesens nettsider."),
        grades={"trafikkskilt-og-oppmerking": (1, "Trafikkskilt og oppmerking", "no_drv_d1"), "trafikkregler": (2, "Trafikkregler", "no_drv_d2"),
                "foreren-og-sikkerhet": (3, "Føreren og sikkerheten", "no_drv_d3")}),
    "dk": dict(
        country="dk", subject="teoriproeve", seed=11900000, bad=DK_WORDS, lang="da",
        seo="Teoriprøve kategori B – %s: 1000 spørgsmål med svar",
        code="Teoriprøven til kørekort kategori B: %s",
        tail=" (øvespørgsmål til teoriprøven til kørekort kategori B efter færdselsloven og bekendtgørelsen om vejafmærkning)",
        note=("Spørgsmålene bygger på færdselsloven, bekendtgørelsen om vejafmærkning og reglerne for kørekort til kategori B. "
              "Det er øvespørgsmål, som er skrevet til dette websted, ikke Færdselsstyrelsens egne prøvespørgsmål. Teoriprøven har 25 billeder, "
              "og du må højst have 5 fejl. Regler, bøder og hastighedsgrænser ændres af og til, "
              "så tjek de regler, der gælder før prøven, for eksempel hos din køreskole eller på Færdselsstyrelsens og Rådet for Sikker Trafiks hjemmesider."),
        grades={"faerdselstavler-og-afmaerkning": (1, "Færdselstavler og afmærkning", "dk_drv_d1"), "faerdselsregler": (2, "Færdselsregler", "dk_drv_d2"),
                "foereren-og-sikkerhed": (3, "Føreren og sikkerheden", "dk_drv_d3")}),
    "nl": dict(
        country="nl", subject="theorie-examen", seed=10300000, bad=NL_WORDS, lang="nl",
        seo="Theorie-examen auto oefenen – %s: 1000 vragen met antwoorden",
        code="CBR theorie-examen auto (rijbewijs B): %s",
        tail=" (oefenvragen voor het CBR theorie-examen auto, gebaseerd op het RVV 1990 en het BABW)",
        note=("De vragen volgen het Reglement verkeersregels en verkeerstekens 1990 (RVV 1990), het Besluit administratieve bepalingen inzake het wegverkeer (BABW) "
              "en de regels voor het rijbewijs B. Het zijn oefenvragen die voor deze site zijn geschreven, geen officiële CBR-vragen. Het echte theorie-examen auto "
              "heeft 65 vragen in drie delen: gevaarherkenning (25 vragen, 13 goed nodig), verkeerskennis (12 vragen, 10 goed) en verkeersinzicht (28 vragen, 25 goed). "
              "Regels, boetes en maximumsnelheden veranderen soms. Controleer daarom voor je examen de actuele regels, bijvoorbeeld bij je rijschool of op cbr.nl."),
        grades={"verkeersborden": (1, "Verkeersborden en verkeerstekens", "nl_drv_d1"), "verkeersregels": (2, "Verkeersregels", "nl_drv_d2"),
                "bestuurder-en-veiligheid": (3, "Bestuurder en veiligheid", "nl_drv_d3")}),
    "pl": dict(
        country="pl", subject="prawo-jazdy", seed=10200000, bad=PL_WORDS, lang="pl",
        seo="Testy na prawo jazdy – %s: 1000 pytań z odpowiedziami",
        code="Egzamin teoretyczny na prawo jazdy (kategoria B): %s",
        tail=" (ćwiczenia do egzaminu teoretycznego na prawo jazdy kategorii B, zgodne z ustawą Prawo o ruchu drogowym i rozporządzeniem w sprawie znaków i sygnałów drogowych)",
        note=("Pytania opierają się na ustawie Prawo o ruchu drogowym, rozporządzeniu w sprawie znaków i sygnałów drogowych oraz taryfikatorze mandatów i punktów karnych. "
              "To pytania ćwiczeniowe napisane dla tej strony, a nie oficjalne pytania egzaminacyjne. Na egzaminie w WORD jest 32 pytania "
              "(20 podstawowych „tak/nie” i 12 specjalistycznych z trzema odpowiedziami), można zdobyć 74 punkty, a do zaliczenia trzeba 68. "
              "Przepisy, mandaty i punkty karne czasem się zmieniają, dlatego przed egzaminem sprawdź aktualne zasady, na przykład w szkole jazdy."),
        grades={"znaki-i-sygnaly": (1, "Znaki i sygnały drogowe", "pl_drv_d1"), "przepisy-ruchu-drogowego": (2, "Przepisy ruchu drogowego", "pl_drv_d2"),
                "kierowca-i-bezpieczenstwo": (3, "Kierowca i bezpieczeństwo", "pl_drv_d3")}),
    "br": dict(
        country="br", subject="simulado-detran", seed=10100000, bad=BR_WORDS, lang="pt",
        seo="Simulado Detran – %s: 1000 questões com respostas",
        code="Prova teórica do Detran (categoria B): %s",
        tail=" (prática para a prova teórica de legislação do Detran, segundo o Código de Trânsito Brasileiro e as resoluções do CONTRAN)",
        note=("As questões seguem o Código de Trânsito Brasileiro (Lei 9.503/1997, com as mudanças da Lei 14.071/2020), as resoluções do CONTRAN "
              "e o Manual Brasileiro de Sinalização de Trânsito. São questões de prática escritas para este site, não as questões oficiais do Detran, "
              "que na prova são 30 questões de múltipla escolha (é preciso acertar 21). Leis, multas e pontos mudam de vez em quando: "
              "confira as regras em vigor antes da prova, por exemplo com a sua autoescola ou no site do Detran do seu estado."),
        grades={"sinalizacao": (1, "Sinalização", "br_drv_d1"), "legislacao-de-transito": (2, "Legislação de trânsito", "br_drv_d2"),
                "direcao-defensiva-e-cidadania": (3, "Direção defensiva e cidadania", "br_drv_d3")}),
    "ca-cit": dict(
        country="ca-on", subject="canadian-citizenship-test", seed=12300000, bad=CA_CIT_WORDS,
        seo="Canadian Citizenship Test Practice: %s – 1000 Questions with Answers",
        code="Canadian citizenship test: %s",
        tail=" (practice for the Canadian citizenship test, based on the topics of the official study guide Discover Canada: The Rights and Responsibilities of Citizenship)",
        note=("These practice questions are written by this site from the topics in the official study guide <i>Discover Canada: The Rights and Responsibilities of Citizenship</i>. "
              "They are not the real test questions. The real test has 20 questions in 30 minutes, and you need at least 15 correct (75%) to pass. "
              "Where a fact has changed since the guide was printed (for example, the monarch is now King Charles III and there are now 343 seats in the House of Commons), the questions use the current fact."),
        grades={"canadas-history": (1, "Canada’s History", "ca_cit_d1"),
                "government-and-rights": (2, "Government and Rights", "ca_cit_d2"),
                "canada-today": (3, "Canada Today", "ca_cit_d3")}),
    "au-cit": dict(
        country="au", subject="australian-citizenship-test", seed=12400000, bad=AU_WORDS,
        seo="Australian Citizenship Test Practice: %s – 1000 Questions with Answers",
        code="Australian citizenship test: %s",
        tail=" (practice for the Australian citizenship test, based on the topics of the official resource book Australian Citizenship: Our Common Bond)",
        note=("These practice questions are written by this site from the topics in the official resource book <i>Australian Citizenship: Our Common Bond</i>. "
              "They are not the real test questions. The real test has 20 questions in 45 minutes. To pass you need at least 75%, and you must answer all five questions about Australian values correctly."),
        grades={"australia-and-its-people": (1, "Australia and Its People", "au_cit_d1"),
                "democracy-rights-and-values": (2, "Democracy, Rights and Values", "au_cit_d2"),
                "government-and-the-law": (3, "Government and the Law", "au_cit_d3")}),
    "uk-life": dict(
        country="uk", subject="life-in-the-uk-test", seed=12200000, bad=US_WORDS,
        seo="Life in the UK Test Practice: %s – 1000 Questions with Answers",
        code="Life in the UK test: %s",
        tail=" (practice for the Life in the UK test, based on the topics of the official handbook Life in the United Kingdom: A Guide for New Residents)",
        note=("These practice questions are written by this site from the topics in the official handbook <i>Life in the United Kingdom: A Guide for New Residents</i>. "
              "They are not the real test questions. The real test has 24 questions in 45 minutes, and you need at least 18 correct (75%) to pass. "
              "Where a fact has changed since the handbook was printed (for example, the monarch is now King Charles III), the questions use the current fact."),
        grades={"british-history": (1, "British History", "uk_life_d1"),
                "society-and-culture": (2, "Society and Culture", "uk_life_d2"),
                "government-and-law": (3, "Government and Law", "uk_life_d3")}),
    "uk": dict(
        country="uk", subject="theory-test", seed=9500000, bad=US_WORDS,
        seo="Driving Theory Test Practice: %s – 1000 Questions with Answers",
        code="Theory test: %s",
        tail=" (practice for the car driving theory test in Great Britain, based on The Highway Code)",
        note=("Questions follow The Highway Code for England, Scotland and Wales. Some limits differ in places "
              "(for example many 20 mph roads in Wales and Scotland, and the lower drink-drive limit in Scotland). "
              "Northern Ireland has its own theory test and some different rules."),
        grades={"road-and-traffic-signs": (1, "Road and Traffic Signs", "uk_drv_d1"),
                "rules-of-the-road": (2, "Rules of the Road", "uk_drv_d2"),
                "safe-driving": (3, "Safe Driving", "uk_drv_d3")}),
    "ca-on": dict(
        country="ca-on", subject="g1-test", seed=9600000, bad=CA_WORDS,
        seo="G1 Practice Test: %s – 1000 Questions with Answers",
        code="G1 knowledge test: %s",
        tail=" (practice for the Ontario G1 knowledge test, based on the Official MTO Driver’s Handbook)",
        note=("Questions follow the rules in Ontario’s Highway Traffic Act and the Official MTO Driver’s Handbook. "
              "Laws, fines and fees change from time to time, so check the current handbook before your test."),
        grades=CA_GRADES),
    "ca-bc": dict(
        country="ca-bc", subject="knowledge-test", seed=9700000, bad=CA_WORDS,
        seo="ICBC Practice Test: %s – 1000 Questions with Answers",
        code="ICBC knowledge test: %s",
        tail=" (practice for the ICBC Class 7L knowledge test in British Columbia, based on Learn to Drive Smart)",
        note=("Questions follow B.C.’s Motor Vehicle Act and ICBC’s Learn to Drive Smart guide. "
              "Laws, fines and fees change from time to time, so check the current guide before your test."),
        grades=CA_GRADES),
    "au": dict(
        country="au", subject="dkt", seed=9800000, bad=AU_WORDS,
        seo="DKT Practice Test: %s – 1000 Questions with Answers",
        code="Driver Knowledge Test: %s",
        tail=" (practice for the NSW Driver Knowledge Test (DKT) for a learner licence, based on the NSW Road User Handbook and the Australian Road Rules)",
        note=("Questions follow the Australian Road Rules and the NSW Road User Handbook. Most road rules are the same in every state and territory, "
              "but some limits and licence conditions differ (for example school zone times, P-plate rules and demerit points). "
              "Check the current handbook for your state before your test."),
        grades={"road-signs": (1, "Road Signs", "au_drv_d1"), "road-rules": (2, "Road Rules", "au_drv_d2"),
                "safe-driving": (3, "Safe Driving", "au_drv_d3")}),
    "in": dict(
        country="in", subject="ll-test", seed=9900000, bad=IN_WORDS,
        seo="LL Test Practice: %s – 1000 Questions with Answers",
        code="Learner’s licence test: %s",
        tail=" (practice for the learner’s licence (LL) test in India, based on the Motor Vehicles Act, 1988, the road signs in its First Schedule and the Motor Vehicles (Driving) Regulations, 2017)",
        note=("Questions follow the Motor Vehicles Act, 1988 (as amended in 2019), the Central Motor Vehicles Rules and the Motor Vehicles (Driving) Regulations, 2017. "
              "Speed limits, fines and some rules are set or changed by each state, so check your state transport department before your test."),
        grades={"road-signs": (1, "Road Signs", "in_drv_d1"), "rules-of-the-road": (2, "Rules of the Road", "in_drv_d2"),
                "safe-driving": (3, "Safe Driving", "in_drv_d3")}),
    "ph": dict(
        country="ph", subject="lto-exam", seed=9950000, bad=PH_WORDS,
        seo="LTO Exam Reviewer: %s – 1000 Questions with Answers",
        code="LTO written exam: %s",
        tail=" (practice for the LTO written (theoretical) exam for a driver's license in the Philippines, based on RA 4136, the Land Transportation and Traffic Code, and the road signs in the DPWH manual)",
        note=("Questions follow RA 4136 (the Land Transportation and Traffic Code), the road safety laws on seat belts, helmets, child safety, drunk and distracted driving, "
              "and the DPWH road signs manual. Fines, fees and LTO procedures change from time to time, and cities may add their own traffic rules, so check the latest LTO guidelines before your exam."),
        grades={"road-signs": (1, "Road Signs", "ph_drv_d1"), "rules-of-the-road": (2, "Rules of the Road", "ph_drv_d2"),
                "safe-driving": (3, "Safe Driving", "ph_drv_d3")}),
    "nz": dict(
        country="nz", subject="road-code-test", seed=9960000, bad=NZ_WORDS,
        seo="NZ Road Code Test Practice: %s – 1000 Questions with Answers",
        code="Learner licence theory test: %s",
        tail=" (practice for the car learner licence theory test in New Zealand, based on the official New Zealand Road Code)",
        note=("Questions follow the official New Zealand Road Code for car drivers. Rules, fines and licence conditions change from time to time "
              "(for example the graduated licence changes from 25 January 2027), so check the current Road Code before your test."),
        grades={"road-signs": (1, "Road Signs", "nz_drv_d1"), "road-rules": (2, "Road Rules", "nz_drv_d2"),
                "safe-driving": (3, "Safe Driving", "nz_drv_d3")}),
    "ng": dict(
        country="ng", subject="frsc-driving-test", seed=12000000, bad=NG_WORDS,
        seo="FRSC Driving Test Practice: %s – 1000 Questions with Answers",
        code="FRSC driver’s licence test: %s",
        tail=" (practice for the computer-based driving test for a Nigerian driver’s licence (Class B, private car), based on the Nigeria Highway Code and the National Road Traffic Regulations of the Federal Road Safety Corps)",
        note=("Questions are our own, based on the Nigeria Highway Code and the National Road Traffic Regulations (FRSC); they are not the official test questions. "
              "The computer-based test usually has 35 questions in 30 minutes, and you need about 21 correct answers to pass. Fines, fees and procedures change "
              "from time to time and can differ between states, so check with the FRSC or your driving school before your test."),
        grades={"road-signs": (1, "Road Signs, Signals and Markings", "ng_drv_d1"), "rules-of-the-road": (2, "Rules of the Road", "ng_drv_d2"),
                "safe-driving": (3, "Safe Driving and the Driver", "ng_drv_d3")}),
    "za": dict(
        country="za", subject="learners-licence-test", seed=9980000, bad=ZA_WORDS,
        seo="K53 Learner’s Licence Test Practice: %s – 1000 Questions with Answers",
        code="K53 learner’s licence test: %s",
        tail=" (practice for the K53 learner’s licence test for a light motor vehicle (Code B, often called Code 8) in South Africa, based on the National Road Traffic Act and Regulations)",
        note=("Questions follow the National Road Traffic Act, 1996, the National Road Traffic Regulations and the road traffic signs used in South Africa (SADC Road Traffic Signs Manual). "
              "Fees, fines and some procedures change from time to time and can differ between provinces and municipalities, so check with your driving licence testing centre before your test."),
        grades={"road-signs": (1, "Road Signs, Signals and Markings", "za_drv_d1"), "rules-of-the-road": (2, "Rules of the Road", "za_drv_d2"),
                "vehicle-controls-and-safe-driving": (3, "Vehicle Controls and Safe Driving", "za_drv_d3")}),
    "sg": dict(
        country="sg", subject="btt", seed=9990000, bad=SG_WORDS,
        seo="BTT Practice Test Singapore: %s – 1000 Questions with Answers",
        code="Basic Theory Test (BTT): %s",
        tail=" (practice for the Basic Theory Test (BTT) for a Class 3 or 3A driving licence in Singapore, based on The Highway Code and the official BTT handbook of the Singapore Traffic Police)",
        note=("Questions follow The Highway Code and the Basic Theory Test handbook of the Singapore Traffic Police. Fines, demerit points and licence rules change from time to time "
              "(for example the stricter demerit point thresholds from 1 January 2027), so check the latest handbook before your test."),
        grades={"road-signs": (1, "Road Signs, Signals and Markings", "sg_drv_d1"), "rules-of-the-road": (2, "Rules of the Road", "sg_drv_d2"),
                "safe-driving": (3, "Safe Driving and Licences", "sg_drv_d3")}),
    "my": dict(
        country="my", subject="kpp-theory-test", seed=11700000, bad=MY_WORDS,
        seo="KPP Theory Test Malaysia (JPJ): %s – 1000 Questions with Answers",
        code="KPP computerised theory test (JPJ): %s",
        tail=" (practice for the computerised theory test of the Kurikulum Pendidikan Pemandu (KPP) for a Class D car licence in Malaysia, based on the Road Transport Act 1987 and the road rules of the Road Transport Department (JPJ))",
        note=("Questions follow the Road Transport Act 1987, the KPP driver education curriculum of the Road Transport Department (JPJ) and the road signs used in Malaysia. "
              "They are our own practice questions, not the official test questions. Fines, KEJARA points and licence rules change from time to time, so check with your driving institute before your test."),
        grades={"road-signs": (1, "Road Signs, Signals and Markings", "my_drv_d1"), "rules-of-the-road": (2, "Rules of the Road", "my_drv_d2"),
                "safe-driving": (3, "Safe Driving and Licences", "my_drv_d3")}),
    "fr-civ": dict(
        country="fr", subject="examen-civique", seed=12800000, bad=FR_CIV_WORDS, lang="fr",
        seo="Examen civique – %s : 1000 questions corrigées",
        code="Examen civique (titre de séjour et naturalisation) : %s",
        tail=" (entraînement à l’examen civique obligatoire depuis le 1er janvier 2026 pour la carte de séjour pluriannuelle, la carte de résident et la naturalisation : 40 questions, 32 bonnes réponses pour réussir)",
        note=("Les questions suivent les cinq thématiques de l’examen civique : principes et valeurs de la République, système institutionnel et politique, droits et devoirs, "
              "histoire, géographie et culture, et vivre dans la société française. Ce sont des questions d’entraînement rédigées pour ce site, pas les questions officielles. "
              "Les règles changent parfois : consulte avant l’examen le site officiel de la formation civique du ministère de l’Intérieur."),
        grades={"principes-et-valeurs-de-la-republique": (1, "Principes et valeurs de la République", "fr_civ_d1"),
                "systeme-institutionnel-et-politique": (2, "Système institutionnel et politique", "fr_civ_d2"),
                "droits-et-devoirs": (3, "Droits et devoirs", "fr_civ_d3"),
                "histoire-geographie-et-culture": (4, "Histoire, géographie et culture", "fr_civ_d4"),
                "vivre-dans-la-societe-francaise": (5, "Vivre dans la société française", "fr_civ_d5")}),
    "es-ccse": dict(
        country="es", subject="ccse", seed=12900000, bad=ES_CCSE_WORDS, lang="es",
        seo="Prueba CCSE (nacionalidad española) – %s: 1000 preguntas con respuestas",
        code="Prueba CCSE (Conocimientos constitucionales y socioculturales de España): %s",
        tail=" (práctica para la prueba CCSE del Instituto Cervantes, necesaria para obtener la nacionalidad española por residencia: 25 preguntas en cinco tareas, 15 aciertos para aprobar)",
        note=("Las preguntas siguen las cinco tareas de la prueba CCSE: gobierno, legislación y participación ciudadana; derechos y deberes fundamentales; organización territorial y geografía; "
              "cultura e historia de España; y sociedad española. Son preguntas de práctica escritas para este sitio, no las preguntas oficiales del Instituto Cervantes, "
              "que publica cada año un manual con las preguntas de la prueba. Algunas normas y datos cambian: consulta el manual del año antes del examen."),
        grades={"gobierno-legislacion-y-participacion": (1, "Gobierno, legislación y participación ciudadana", "es_ccse_d1"),
                "derechos-y-deberes": (2, "Derechos y deberes fundamentales", "es_ccse_d2"),
                "organizacion-territorial-y-geografia": (3, "Organización territorial y geografía", "es_ccse_d3"),
                "cultura-e-historia": (4, "Cultura e historia de España", "es_ccse_d4"),
                "sociedad-espanola": (5, "Sociedad española", "es_ccse_d5")}),
    "nl-knm": dict(
        country="nl", subject="knm", seed=12600000, bad=NL_KNM_WORDS, lang="nl",
        seo="KNM-examen oefenen (inburgering) – %s: 1000 vragen met antwoorden",
        code="Kennis van de Nederlandse Maatschappij (KNM): %s",
        tail=" (oefenvragen voor het examen Kennis van de Nederlandse Maatschappij (KNM) van het inburgeringsexamen, volgens de onderwerpen van de eindtermen KNM)",
        note=("De vragen gaan over de onderwerpen van het examen KNM: staat en samenleving, geschiedenis en geografie, werk, inkomen en wonen, en gezondheid, onderwijs en omgangsvormen. "
              "Het zijn oefenvragen die voor deze site zijn geschreven, geen officiële examenvragen van DUO. "
              "Regels en bedragen veranderen soms; controleer voor het examen de actuele informatie, bijvoorbeeld op de website van DUO."),
        grades={"staat-en-samenleving": (1, "Staat en samenleving", "nl_knm_d1"),
                "geschiedenis-en-geografie": (2, "Geschiedenis en geografie", "nl_knm_d2"),
                "werk-inkomen-en-wonen": (3, "Werk, inkomen en wonen", "nl_knm_d3"),
                "gezondheid-onderwijs-en-omgangsvormen": (4, "Gezondheid, onderwijs en omgangsvormen", "nl_knm_d4")}),
    "at-cit": dict(
        country="at", subject="staatsbuergerschaftstest", seed=12700000, bad=AT_CIT_WORDS, lang="de",
        seo="Staatsbürgerschaftstest Österreich – %s: 1000 Übungsfragen mit Lösungen",
        code="Staatsbürgerschaftsprüfung (Österreich): %s",
        tail=" (Übung für die Staatsbürgerschaftsprüfung in Österreich: Grundkenntnisse der demokratischen Ordnung, der Geschichte Österreichs und des eigenen Bundeslandes)",
        note=("Die Fragen behandeln die Themen der Staatsbürgerschaftsprüfung: die demokratische Ordnung, die Geschichte Österreichs und das eigene Bundesland. "
              "Es sind eigene Übungsfragen dieser Seite, nicht die amtlichen Prüfungsfragen. Zur Vorbereitung gibt es die amtlichen Lernunterlagen des Bundes und der Länder. "
              "Gesetze und Zahlen ändern sich manchmal; die Fragen nutzen den aktuellen Stand (zum Beispiel 183 Abgeordnete im Nationalrat)."),
        grades={"demokratie-und-rechtsstaat": (1, "Demokratie und Rechtsstaat", "at_cit_d1"),
                "geschichte-oesterreichs": (2, "Geschichte Österreichs", "at_cit_d2"),
                "bundeslaender": (3, "Die Bundesländer", "at_cit_d3")}),
    "de-cit": dict(
        country="de", subject="einbuergerungstest", seed=12500000, bad=DE_CIT_WORDS, lang="de",
        seo="Einbürgerungstest „Leben in Deutschland“ – %s: 1000 Übungsfragen mit Lösungen",
        code="Einbürgerungstest (Leben in Deutschland): %s",
        tail=" (Übung für den Einbürgerungstest und den Test „Leben in Deutschland“, nach den Themen des Rahmencurriculums für den Orientierungskurs)",
        note=("Die Fragen behandeln die Themen des Einbürgerungstests: Leben in der Demokratie, Geschichte und Verantwortung, Mensch und Gesellschaft und das eigene Bundesland. "
              "Es sind eigene Übungsfragen dieser Seite, nicht die amtlichen Fragen aus dem Fragenkatalog des BAMF. "
              "Im echten Test gibt es 33 Fragen in 60 Minuten: 30 allgemeine Fragen und 3 Fragen zum Bundesland. Bestanden hat man mit mindestens 17 richtigen Antworten. "
              "Gesetze und Zahlen ändern sich manchmal; die Fragen nutzen den aktuellen Stand (zum Beispiel höchstens 630 Sitze im Bundestag)."),
        grades={"leben-in-der-demokratie": (1, "Leben in der Demokratie", "de_cit_d1"),
                "geschichte-und-verantwortung": (2, "Geschichte und Verantwortung", "de_cit_d2"),
                "mensch-und-gesellschaft": (3, "Mensch und Gesellschaft", "de_cit_d3"),
                "bundeslaender": (4, "Die Bundesländer", "de_cit_d4")}),
    "de-dtz": dict(
        country="de", subject="dtz", seed=13000000, bad=DE_CIT_WORDS, lang="de",
        seo="DTZ üben – %s: 1000 Aufgaben mit Lösungen (Deutsch-Test für Zuwanderer)",
        code="Deutsch-Test für Zuwanderer (DTZ, A2–B1): %s",
        tail=" (Übung für den Deutsch-Test für Zuwanderer (DTZ), Niveau A2 bis B1, nach dem Rahmencurriculum für Integrationskurse)",
        note=("Das sind eigene Übungsaufgaben dieser Seite im Stil des DTZ, keine echten Prüfungsaufgaben. Hören und die mündliche Prüfung kann man hier nicht üben; "
              "die Aufgaben zu Schreiben und Sprechen trainieren passende Sätze und Redemittel. Modelltests gibt es beim Prüfungsanbieter telc und beim BAMF."),
        grades={"lesen": (1, "Lesen", "de_dtz_d1"), "sprachbausteine-grammatik-und-wortschatz": (2, "Sprachbausteine, Grammatik und Wortschatz", "de_dtz_d2"),
                "schreiben-und-sprechen": (3, "Schreiben und Sprechen", "de_dtz_d3")}),
    "de-b1": dict(
        country="de", subject="goethe-zertifikat-b1", seed=13100000, bad=DE_CIT_WORDS, lang="de",
        seo="Goethe-Zertifikat B1 üben – %s: 1000 Aufgaben mit Lösungen",
        code="Goethe-Zertifikat B1: %s",
        tail=" (Übung für das Goethe-Zertifikat B1 nach dem Gemeinsamen europäischen Referenzrahmen (GER), Module Lesen, Schreiben und Sprechen mit Grammatik und Wortschatz)",
        note=("Das sind eigene Übungsaufgaben dieser Seite im Stil des Goethe-Zertifikats B1, keine echten Prüfungsaufgaben. Hören kann man hier nicht üben; "
              "die Aufgaben zu Schreiben und Sprechen trainieren Redemittel, Textaufbau und passende Sätze. Modellsätze gibt es auf der Seite des Goethe-Instituts."),
        grades={"lesen": (1, "Lesen", "de_gb1_d1"), "grammatik": (2, "Grammatik", "de_gb1_d2"), "wortschatz": (3, "Wortschatz", "de_gb1_d3"),
                "schreiben-und-sprechen": (4, "Schreiben und Sprechen", "de_gb1_d4")}),
    "en-dtz": dict(
        country="uk", subject="dtz", seed=14000000, bad=US_WORDS, lang="en",
        seo="DTZ German Test Practice – %s: 1000 Questions with Answers in English",
        code="Deutsch-Test für Zuwanderer (DTZ, A2–B1): %s",
        tail=" (practice for the Deutsch-Test für Zuwanderer (DTZ, German test for immigrants, levels A2 to B1), following the framework curriculum for integration courses; instructions and explanations in English)",
        note=("These are original practice questions in the style of the DTZ, not real exam questions. The exercises stay in German as in the test; "
              "instructions and explanations are in English. Listening and the oral exam cannot be practised here; the writing and speaking units train "
              "useful sentences and phrases. Model tests are available from telc and the BAMF."),
        grades={"reading": (1, "Reading", "de_dtz_d1"), "language-elements-grammar-and-vocabulary": (2, "Language Elements, Grammar and Vocabulary", "de_dtz_d2"),
                "writing-and-speaking": (3, "Writing and Speaking", "de_dtz_d3")}),
    "en-b1": dict(
        country="uk", subject="goethe-zertifikat-b1", seed=14100000, bad=US_WORDS, lang="en",
        seo="Goethe-Zertifikat B1 Practice – %s: 1000 Questions with Answers in English",
        code="Goethe-Zertifikat B1: %s",
        tail=" (practice for the Goethe-Zertifikat B1 German exam at level B1 of the Common European Framework of Reference (CEFR): reading, writing and speaking with grammar and vocabulary; instructions and explanations in English)",
        note=("These are original practice questions in the style of the Goethe-Zertifikat B1, not real exam questions. The exercises stay in German as in the exam; "
              "instructions and explanations are in English. Listening cannot be practised here; the writing and speaking units train phrases, text structure "
              "and suitable sentences. Model papers are on the Goethe-Institut website."),
        grades={"reading": (1, "Reading", "de_gb1_d1"), "grammar": (2, "Grammar", "de_gb1_d2"), "vocabulary": (3, "Vocabulary", "de_gb1_d3"),
                "writing-and-speaking": (4, "Writing and Speaking", "de_gb1_d4")}),
    "tr-dtz": dict(
        country="tr", subject="dtz", seed=14600000, bad=TR_B1_WORDS, lang="tr",
        seo="DTZ Almanca Sınavı – %s: Türkçe Açıklamalı 1000 Soru",
        code="Deutsch-Test für Zuwanderer (DTZ, A2–B1): %s",
        tail=" (Deutsch-Test für Zuwanderer (DTZ, göçmenler için A2–B1 seviyesinde Almanca sınavı) için alıştırma; uyum kursları çerçeve programına göre; açıklamalar Türkçe)",
        note=("Bunlar DTZ tarzında yazılmış özgün alıştırma sorularıdır, gerçek sınav soruları değildir. Sınavdaki gibi alıştırmalar Almanca kalır; "
              "talimatlar ve açıklamalar Türkçedir. Dinleme ve sözlü sınav burada çalışılamaz; yazma ve konuşma üniteleri işe yarar cümleleri ve "
              "kalıp ifadeleri çalıştırır. Örnek sınavları telc ve BAMF yayımlar."),
        grades={"okuma": (1, "Okuma", "de_dtz_d1"), "dil-yapilari-dil-bilgisi-ve-kelime": (2, "Dil Yapıları, Dil Bilgisi ve Kelime", "de_dtz_d2"),
                "yazma-ve-konusma": (3, "Yazma ve Konuşma", "de_dtz_d3")}),
    "tr-b1": dict(
        country="tr", subject="goethe-zertifikat-b1", seed=14700000, bad=TR_B1_WORDS, lang="tr",
        seo="Goethe-Zertifikat B1 Almanca – %s: Türkçe Açıklamalı 1000 Soru",
        code="Goethe-Zertifikat B1: %s",
        tail=" (Avrupa Ortak Dil Referans Çerçevesi B1 seviyesindeki Goethe-Zertifikat B1 Almanca sınavı için alıştırma: dil bilgisi ve kelimeyle okuma, yazma ve konuşma; açıklamalar Türkçe)",
        note=("Bunlar Goethe-Zertifikat B1 tarzında yazılmış özgün alıştırma sorularıdır, gerçek sınav soruları değildir. Sınavdaki gibi alıştırmalar Almanca kalır; "
              "talimatlar ve açıklamalar Türkçedir. Dinleme burada çalışılamaz; yazma ve konuşma üniteleri kalıp ifadeleri, metin yapısını ve uygun "
              "cümleleri çalıştırır. Örnek sınavlar Goethe-Institut sitesindedir."),
        grades={"okuma": (1, "Okuma", "de_gb1_d1"), "dil-bilgisi": (2, "Dil Bilgisi", "de_gb1_d2"), "kelime": (3, "Kelime", "de_gb1_d3"),
                "yazma-ve-konusma": (4, "Yazma ve Konuşma", "de_gb1_d4")}),
    "pl-dtz": dict(
        country="pl", subject="dtz", seed=14800000, bad=PL_B1_WORDS, lang="pl",
        seo="Egzamin DTZ z niemieckiego – %s: 1000 pytań z objaśnieniami po polsku",
        code="Deutsch-Test für Zuwanderer (DTZ, A2–B1): %s",
        tail=" (ćwiczenia do egzaminu Deutsch-Test für Zuwanderer, DTZ, czyli egzaminu z niemieckiego na poziomie A2–B1 dla imigrantów w Niemczech, według programu kursów integracyjnych; objaśnienia po polsku)",
        note=("To własne ćwiczenia w stylu DTZ, a nie prawdziwe pytania egzaminacyjne. Zadania są po niemiecku, tak jak na egzaminie; "
              "polecenia i objaśnienia są po polsku. Słuchania i egzaminu ustnego nie da się tu przećwiczyć; działy pisania i mówienia uczą "
              "przydatnych zdań i gotowych zwrotów. Testy modelowe publikują telc i BAMF."),
        grades={"czytanie": (1, "Czytanie", "de_dtz_d1"), "sprachbausteine-gramatyka-i-slownictwo": (2, "Sprachbausteine, gramatyka i słownictwo", "de_dtz_d2"),
                "pisanie-i-mowienie": (3, "Pisanie i mówienie", "de_dtz_d3")}),
    "pl-b1": dict(
        country="pl", subject="goethe-zertifikat-b1", seed=14900000, bad=PL_B1_WORDS, lang="pl",
        seo="Goethe-Zertifikat B1 z niemieckiego – %s: 1000 pytań z objaśnieniami po polsku",
        code="Goethe-Zertifikat B1: %s",
        tail=" (ćwiczenia do egzaminu Goethe-Zertifikat B1 z języka niemieckiego na poziomie B1 Europejskiego systemu opisu kształcenia językowego: czytanie, pisanie i mówienie z gramatyką i słownictwem; objaśnienia po polsku)",
        note=("To własne ćwiczenia w stylu Goethe-Zertifikat B1, a nie prawdziwe pytania egzaminacyjne. Zadania są po niemiecku, tak jak na egzaminie; "
              "polecenia i objaśnienia są po polsku. Słuchania nie da się tu przećwiczyć; działy pisania i mówienia uczą gotowych zwrotów, "
              "budowy tekstu i odpowiednich zdań. Testy modelowe są na stronie Goethe-Institut."),
        grades={"czytanie": (1, "Czytanie", "de_gb1_d1"), "gramatyka": (2, "Gramatyka", "de_gb1_d2"), "slownictwo": (3, "Słownictwo", "de_gb1_d3"),
                "pisanie-i-mowienie": (4, "Pisanie i mówienie", "de_gb1_d4")}),
    "id-dtz": dict(
        country="id", subject="dtz", seed=16000000, bad=ID_B1_WORDS, lang="id",
        seo="DTZ bahasa Jerman – %s: 1000 soal dengan penjelasan dalam bahasa Indonesia",
        code="Deutsch-Test für Zuwanderer (DTZ, A2–B1): %s",
        tail=" (latihan untuk Deutsch-Test für Zuwanderer, DTZ, ujian bahasa Jerman tingkat A2–B1 bagi orang yang pindah ke Jerman, sesuai program kursus integrasi; penjelasan dalam bahasa Indonesia)",
        note=("Ini latihan buatan situs ini dengan gaya DTZ, bukan soal ujian asli. Tugasnya dalam bahasa Jerman, seperti di ujian; "
              "petunjuk dan penjelasannya dalam bahasa Indonesia. Di sini kamu tidak berlatih mendengar dan berbicara langsung; "
              "bagian menulis dan berbicara mengajarkan kalimat yang berguna dan ungkapan tetap. Contoh ujian diterbitkan oleh telc dan BAMF."),
        grades={"membaca": (1, "Membaca", "de_dtz_d1"), "sprachbausteine-tata-bahasa-dan-kosakata": (2, "Sprachbausteine, tata bahasa dan kosakata", "de_dtz_d2"),
                "menulis-dan-berbicara": (3, "Menulis dan berbicara", "de_dtz_d3")}),
    "id-b1": dict(
        country="id", subject="goethe-zertifikat-b1", seed=16100000, bad=ID_B1_WORDS, lang="id",
        seo="Goethe-Zertifikat B1 bahasa Jerman – %s: 1000 soal dengan penjelasan dalam bahasa Indonesia",
        code="Goethe-Zertifikat B1: %s",
        tail=" (latihan untuk Goethe-Zertifikat B1 bahasa Jerman, tingkat B1 Kerangka Acuan Umum Eropa untuk Bahasa: membaca, menulis dan berbicara dengan tata bahasa dan kosakata; penjelasan dalam bahasa Indonesia)",
        note=("Ini latihan buatan situs ini dengan gaya Goethe-Zertifikat B1, bukan soal ujian asli. Tugasnya dalam bahasa Jerman, seperti di ujian; "
              "petunjuk dan penjelasannya dalam bahasa Indonesia. Di sini kamu tidak berlatih mendengar; bagian menulis dan berbicara mengajarkan ungkapan tetap, "
              "susunan teks dan kalimat yang tepat. Contoh ujian ada di situs Goethe-Institut."),
        grades={"membaca": (1, "Membaca", "de_gb1_d1"), "tata-bahasa": (2, "Tata bahasa", "de_gb1_d2"), "kosakata": (3, "Kosakata", "de_gb1_d3"),
                "menulis-dan-berbicara": (4, "Menulis dan berbicara", "de_gb1_d4")}),
    "ko-dtz": dict(
        country="kr", subject="dtz", seed=16400000, bad=KO_B1_WORDS, lang="ko",
        seo="독일어 DTZ %s: 한국어 해설이 있는 연습 문제 1000개",
        code="Deutsch-Test für Zuwanderer (DTZ, A2–B1): %s",
        tail=" (독일 이민자를 위한 A2–B1 수준 독일어 시험 Deutsch-Test für Zuwanderer(DTZ) 대비 연습 문제, 통합 과정 기본 교육과정에 따름, 한국어 해설)",
        note=("이 사이트가 DTZ 형식에 맞추어 만든 연습 문제이며 실제 시험 문제가 아닙니다. 과제는 시험처럼 독일어로 되어 있고, "
              "안내와 해설은 한국어입니다. 듣기와 실제 말하기는 여기서 연습하지 않으며, 쓰기와 말하기 문제로는 쓸모 있는 문장과 "
              "정해진 표현을 익힙니다. 공식 모의 문제는 telc와 BAMF가 공개합니다."),
        grades={"reading": (1, "읽기", "de_dtz_d1"), "sprachbausteine-grammar-and-vocabulary": (2, "Sprachbausteine, 문법, 어휘", "de_dtz_d2"),
                "writing-and-speaking": (3, "쓰기와 말하기", "de_dtz_d3")}),
    "ko-b1": dict(
        country="kr", subject="goethe-zertifikat-b1", seed=16500000, bad=KO_B1_WORDS, lang="ko",
        seo="독일어 Goethe-Zertifikat B1 %s: 한국어 해설이 있는 연습 문제 1000개",
        code="Goethe-Zertifikat B1: %s",
        tail=" (유럽 언어 공통 기준 B1 수준의 독일어 시험 Goethe-Zertifikat B1 대비 연습 문제: 읽기, 쓰기, 말하기와 문법, 어휘, 한국어 해설)",
        note=("이 사이트가 Goethe-Zertifikat B1 형식에 맞추어 만든 연습 문제이며 실제 시험 문제가 아닙니다. 과제는 시험처럼 독일어로 되어 있고, "
              "안내와 해설은 한국어입니다. 듣기는 여기서 연습하지 않으며, 쓰기와 말하기 문제로는 정해진 표현, 글의 구성, "
              "알맞은 문장을 익힙니다. 모의 문제는 괴테 인스티투트 누리집에 있습니다."),
        grades={"reading": (1, "읽기", "de_gb1_d1"), "grammar": (2, "문법", "de_gb1_d2"), "vocabulary": (3, "어휘", "de_gb1_d3"),
                "writing-and-speaking": (4, "쓰기와 말하기", "de_gb1_d4")}),
    "vi-dtz": dict(
        country="vn", subject="dtz", seed=16200000, bad=VI_B1_WORDS, lang="vi",
        seo="DTZ tiếng Đức – %s: 1000 câu hỏi có giải thích bằng tiếng Việt",
        code="Deutsch-Test für Zuwanderer (DTZ, A2–B1): %s",
        tail=" (bài luyện cho Deutsch-Test für Zuwanderer, DTZ, kỳ thi tiếng Đức trình độ A2–B1 dành cho người nhập cư vào Đức, theo chương trình các khóa hội nhập; giải thích bằng tiếng Việt)",
        note=("Đây là bài luyện do trang này soạn theo phong cách DTZ, không phải đề thi thật. Đề bài bằng tiếng Đức, như trong kỳ thi; "
              "hướng dẫn và giải thích bằng tiếng Việt. Ở đây không luyện nghe và nói trực tiếp; "
              "phần viết và nói giúp bạn học những câu hữu ích và cách diễn đạt cố định. Đề mẫu do telc và BAMF công bố."),
        grades={"doc": (1, "Đọc", "de_dtz_d1"), "sprachbausteine-ngu-phap-va-tu-vung": (2, "Sprachbausteine, ngữ pháp và từ vựng", "de_dtz_d2"),
                "viet-va-noi": (3, "Viết và nói", "de_dtz_d3")}),
    "vi-b1": dict(
        country="vn", subject="goethe-zertifikat-b1", seed=16300000, bad=VI_B1_WORDS, lang="vi",
        seo="Goethe-Zertifikat B1 tiếng Đức – %s: 1000 câu hỏi có giải thích bằng tiếng Việt",
        code="Goethe-Zertifikat B1: %s",
        tail=" (bài luyện cho Goethe-Zertifikat B1 tiếng Đức, trình độ B1 theo Khung tham chiếu chung châu Âu về ngôn ngữ: đọc, viết và nói cùng ngữ pháp và từ vựng; giải thích bằng tiếng Việt)",
        note=("Đây là bài luyện do trang này soạn theo phong cách Goethe-Zertifikat B1, không phải đề thi thật. Đề bài bằng tiếng Đức, như trong kỳ thi; "
              "hướng dẫn và giải thích bằng tiếng Việt. Ở đây không luyện nghe; phần viết và nói giúp bạn học cách diễn đạt cố định, "
              "bố cục bài viết và những câu phù hợp. Đề mẫu có trên trang của Goethe-Institut."),
        grades={"doc": (1, "Đọc", "de_gb1_d1"), "ngu-phap": (2, "Ngữ pháp", "de_gb1_d2"), "tu-vung": (3, "Từ vựng", "de_gb1_d3"),
                "viet-va-noi": (4, "Viết và nói", "de_gb1_d4")}),
    "nl-dtz": dict(
        country="nl", subject="dtz", seed=15800000, bad=NL_B1_WORDS, lang="nl",
        seo="DTZ Duits – %s: 1000 vragen met uitleg in het Nederlands",
        code="Deutsch-Test für Zuwanderer (DTZ, A2–B1): %s",
        tail=" (oefeningen voor de Deutsch-Test für Zuwanderer, DTZ, het Duitse examen op niveau A2–B1 voor mensen die naar Duitsland verhuizen, volgens het programma van de integratiecursussen; uitleg in het Nederlands)",
        note=("Dit zijn eigen oefeningen van deze site in de stijl van de DTZ, geen echte examenvragen. De opdrachten zijn in het Duits, zoals in het examen; "
              "instructies en uitleg zijn in het Nederlands. Luisteren en live spreken oefen je hier niet; "
              "de delen schrijven en spreken leren je bruikbare zinnen en vaste formules. Modeltoetsen worden gepubliceerd door telc en het BAMF."),
        grades={"lezen": (1, "Lezen", "de_dtz_d1"), "sprachbausteine-grammatica-en-woordenschat": (2, "Sprachbausteine, grammatica en woordenschat", "de_dtz_d2"),
                "schrijven-en-spreken": (3, "Schrijven en spreken", "de_dtz_d3")}),
    "nl-b1": dict(
        country="nl", subject="goethe-zertifikat-b1", seed=15900000, bad=NL_B1_WORDS, lang="nl",
        seo="Goethe-Zertifikat B1 Duits – %s: 1000 vragen met uitleg in het Nederlands",
        code="Goethe-Zertifikat B1: %s",
        tail=" (oefeningen voor het Goethe-Zertifikat B1 Duits, niveau B1 van het Europees Referentiekader: lezen, schrijven en spreken met grammatica en woordenschat; uitleg in het Nederlands)",
        note=("Dit zijn eigen oefeningen van deze site in de stijl van het Goethe-Zertifikat B1, geen echte examenvragen. De opdrachten zijn in het Duits, zoals in het examen; "
              "instructies en uitleg zijn in het Nederlands. Luisteren oefen je hier niet; de delen schrijven en spreken leren je vaste formules, "
              "de opbouw van een tekst en passende zinnen. Modeltoetsen staan op de site van het Goethe-Institut."),
        grades={"lezen": (1, "Lezen", "de_gb1_d1"), "grammatica": (2, "Grammatica", "de_gb1_d2"), "woordenschat": (3, "Woordenschat", "de_gb1_d3"),
                "schrijven-en-spreken": (4, "Schrijven en spreken", "de_gb1_d4")}),
    "sv-dtz": dict(
        country="se", subject="dtz", seed=16600000, bad=SV_B1_WORDS, lang="sv",
        seo="DTZ i tyska – %s: 1000 frågor med förklaringar på svenska",
        code="Deutsch-Test für Zuwanderer (DTZ, A2–B1): %s",
        tail=" (övningar till Deutsch-Test für Zuwanderer, DTZ, det tyska provet på nivå A2–B1 för den som flyttar till Tyskland, enligt programmet för integrationskurserna; förklaringar på svenska)",
        note=("Det här är egna övningar på den här sajten i DTZ:s stil, inte riktiga provfrågor. Uppgifterna är på tyska, som på provet; "
              "instruktioner och förklaringar är på svenska. Hörförståelse och muntligt samtal övar du inte här; "
              "delarna om att skriva och tala lär dig användbara meningar och fasta fraser. Modellprov publiceras av telc och BAMF."),
        grades={"lasa": (1, "Läsa", "de_dtz_d1"), "sprachbausteine-grammatik-och-ordforrad": (2, "Sprachbausteine, grammatik och ordförråd", "de_dtz_d2"),
                "skriva-och-tala": (3, "Skriva och tala", "de_dtz_d3")}),
    "sv-b1": dict(
        country="se", subject="goethe-zertifikat-b1", seed=16700000, bad=SV_B1_WORDS, lang="sv",
        seo="Goethe-Zertifikat B1 i tyska – %s: 1000 frågor med förklaringar på svenska",
        code="Goethe-Zertifikat B1: %s",
        tail=" (övningar till Goethe-Zertifikat B1 i tyska, nivå B1 i den gemensamma europeiska referensramen för språk: läsa, skriva och tala med grammatik och ordförråd; förklaringar på svenska)",
        note=("Det här är egna övningar på den här sajten i stil med Goethe-Zertifikat B1, inte riktiga provfrågor. Uppgifterna är på tyska, som på provet; "
              "instruktioner och förklaringar är på svenska. Hörförståelse övar du inte här; delarna om att skriva och tala lär dig fasta fraser, "
              "hur en text byggs upp och passande meningar. Modellprov finns på Goethe-Institutets webbplats."),
        grades={"lasa": (1, "Läsa", "de_gb1_d1"), "grammatik": (2, "Grammatik", "de_gb1_d2"), "ordforrad": (3, "Ordförråd", "de_gb1_d3"),
                "skriva-och-tala": (4, "Skriva och tala", "de_gb1_d4")}),
    "nb-dtz": dict(
        country="no", subject="dtz", seed=16800000, bad=NB_B1_WORDS, lang="nb",
        seo="DTZ i tysk – %s: 1000 oppgaver med forklaringer på norsk",
        code="Deutsch-Test für Zuwanderer (DTZ, A2–B1): %s",
        tail=" (øvelser til Deutsch-Test für Zuwanderer, DTZ, den tyske prøven på nivå A2–B1 for dem som flytter til Tyskland, etter programmet for integreringskursene; forklaringer på norsk)",
        note=("Dette er egne øvelser på dette nettstedet i samme stil som DTZ, ikke ekte eksamensoppgaver. Oppgavene er på tysk, som på prøven; "
              "instruksjoner og forklaringer er på norsk. Lytteforståelse og muntlig samtale øver du ikke på her; "
              "delene om å skrive og snakke lærer deg nyttige setninger og faste fraser. Modellprøver publiseres av telc og BAMF."),
        grades={"lese": (1, "Lese", "de_dtz_d1"), "sprachbausteine-grammatikk-og-ordforrad": (2, "Sprachbausteine, grammatikk og ordforråd", "de_dtz_d2"),
                "skrive-og-snakke": (3, "Skrive og snakke", "de_dtz_d3")}),
    "nb-b1": dict(
        country="no", subject="goethe-zertifikat-b1", seed=16900000, bad=NB_B1_WORDS, lang="nb",
        seo="Goethe-Zertifikat B1 i tysk – %s: 1000 oppgaver med forklaringer på norsk",
        code="Goethe-Zertifikat B1: %s",
        tail=" (øvelser til Goethe-Zertifikat B1 i tysk, nivå B1 i Det felles europeiske rammeverket for språk: lese, skrive og snakke med grammatikk og ordforråd; forklaringer på norsk)",
        note=("Dette er egne øvelser på dette nettstedet i samme stil som Goethe-Zertifikat B1, ikke ekte eksamensoppgaver. Oppgavene er på tysk, som på prøven; "
              "instruksjoner og forklaringer er på norsk. Lytteforståelse øver du ikke på her; delene om å skrive og snakke lærer deg faste fraser, "
              "hvordan en tekst bygges opp, og passende setninger. Modellprøver finnes på nettstedet til Goethe-Institut."),
        grades={"lese": (1, "Lese", "de_gb1_d1"), "grammatikk": (2, "Grammatikk", "de_gb1_d2"), "ordforrad": (3, "Ordforråd", "de_gb1_d3"),
                "skrive-og-snakke": (4, "Skrive og snakke", "de_gb1_d4")}),
    "pt-dtz": dict(
        country="br", subject="dtz", seed=15600000, bad=PT_B1_WORDS, lang="pt",
        seo="DTZ de alemão – %s: 1000 questões com explicações em português",
        code="Deutsch-Test für Zuwanderer (DTZ, A2–B1): %s",
        tail=" (exercícios para o Deutsch-Test für Zuwanderer, DTZ, a prova de alemão de nível A2–B1 para imigrantes na Alemanha, segundo o programa dos cursos de integração; explicações em português)",
        note=("São exercícios próprios deste site, no estilo do DTZ, e não questões reais da prova. As tarefas estão em alemão, como na prova; "
              "os enunciados e as explicações estão em português. Aqui não se treinam a compreensão auditiva nem a fala ao vivo; "
              "as partes de produção escrita e oral ensinam frases úteis e fórmulas prontas. Os modelos de prova são publicados pela telc e pelo BAMF."),
        grades={"leitura": (1, "Leitura", "de_dtz_d1"), "sprachbausteine-gramatica-e-vocabulario": (2, "Sprachbausteine, gramática e vocabulário", "de_dtz_d2"),
                "producao-escrita-e-oral": (3, "Produção escrita e oral", "de_dtz_d3")}),
    "pt-b1": dict(
        country="br", subject="goethe-zertifikat-b1", seed=15700000, bad=PT_B1_WORDS, lang="pt",
        seo="Goethe-Zertifikat B1 de alemão – %s: 1000 questões com explicações em português",
        code="Goethe-Zertifikat B1: %s",
        tail=" (exercícios para o Goethe-Zertifikat B1 de alemão, nível B1 do Quadro Europeu Comum de Referência: leitura, produção escrita e oral com gramática e vocabulário; explicações em português)",
        note=("São exercícios próprios deste site, no estilo do Goethe-Zertifikat B1, e não questões reais da prova. As tarefas estão em alemão, como na prova; "
              "os enunciados e as explicações estão em português. Aqui não se treina a compreensão auditiva; as partes de produção escrita e oral "
              "ensinam fórmulas prontas, a estrutura do texto e frases adequadas. Os modelos de prova estão no site do Goethe-Institut."),
        grades={"leitura": (1, "Leitura", "de_gb1_d1"), "gramatica": (2, "Gramática", "de_gb1_d2"), "vocabulario": (3, "Vocabulário", "de_gb1_d3"),
                "producao-escrita-e-oral": (4, "Produção escrita e oral", "de_gb1_d4")}),
    "it-dtz": dict(
        country="it", subject="dtz", seed=15400000, bad=IT_B1_WORDS, lang="it",
        seo="DTZ di tedesco – %s: 1000 domande con spiegazioni in italiano",
        code="Deutsch-Test für Zuwanderer (DTZ, A2–B1): %s",
        tail=" (esercizi per il Deutsch-Test für Zuwanderer, DTZ, l’esame di tedesco di livello A2–B1 per le persone immigrate in Germania, secondo il programma dei corsi di integrazione; spiegazioni in italiano)",
        note=("Sono esercizi propri di questo sito, nello stile del DTZ, e non vere domande d’esame. I compiti sono in tedesco, come all’esame; "
              "consegne e spiegazioni sono in italiano. Qui non si esercitano l’ascolto né l’orale dal vivo; "
              "le parti di produzione scritta e orale insegnano frasi utili e formule fisse. I modelli d’esame sono pubblicati da telc e dal BAMF."),
        grades={"lettura": (1, "Lettura", "de_dtz_d1"), "sprachbausteine-grammatica-e-lessico": (2, "Sprachbausteine, grammatica e lessico", "de_dtz_d2"),
                "produzione-scritta-e-orale": (3, "Produzione scritta e orale", "de_dtz_d3")}),
    "it-b1": dict(
        country="it", subject="goethe-zertifikat-b1", seed=15500000, bad=IT_B1_WORDS, lang="it",
        seo="Goethe-Zertifikat B1 di tedesco – %s: 1000 domande con spiegazioni in italiano",
        code="Goethe-Zertifikat B1: %s",
        tail=" (esercizi per il Goethe-Zertifikat B1 di tedesco, livello B1 del Quadro comune europeo di riferimento: lettura, produzione scritta e orale con grammatica e lessico; spiegazioni in italiano)",
        note=("Sono esercizi propri di questo sito, nello stile del Goethe-Zertifikat B1, e non vere domande d’esame. I compiti sono in tedesco, come all’esame; "
              "consegne e spiegazioni sono in italiano. Qui non si esercita l’ascolto; le parti di produzione scritta e orale "
              "insegnano formule fisse, la struttura del testo e frasi adatte. I modelli d’esame sono sul sito del Goethe-Institut."),
        grades={"lettura": (1, "Lettura", "de_gb1_d1"), "grammatica": (2, "Grammatica", "de_gb1_d2"), "lessico": (3, "Lessico", "de_gb1_d3"),
                "produzione-scritta-e-orale": (4, "Produzione scritta e orale", "de_gb1_d4")}),
    "fr-dtz": dict(
        country="fr", subject="dtz", seed=15200000, bad=FR_B1_WORDS, lang="fr",
        seo="DTZ d’allemand – %s : 1000 questions expliquées en français",
        code="Deutsch-Test für Zuwanderer (DTZ, A2–B1) : %s",
        tail=" (exercices pour le Deutsch-Test für Zuwanderer, DTZ, l’examen d’allemand de niveau A2–B1 pour les personnes immigrées en Allemagne, selon le programme des cours d’intégration ; explications en français)",
        note=("Ce sont des exercices propres à ce site, dans le style du DTZ, et non de vraies questions d’examen. Les tâches sont en allemand, comme à l’examen ; "
              "les consignes et les explications sont en français. On ne travaille ici ni la compréhension orale ni l’oral en direct ; "
              "les parties d’expression écrite et orale apprennent des phrases utiles et des formules toutes faites. Les modèles d’examen sont publiés par telc et le BAMF."),
        grades={"lecture": (1, "Lecture", "de_dtz_d1"), "sprachbausteine-grammaire-et-vocabulaire": (2, "Sprachbausteine, grammaire et vocabulaire", "de_dtz_d2"),
                "expression-ecrite-et-orale": (3, "Expression écrite et orale", "de_dtz_d3")}),
    "fr-b1": dict(
        country="fr", subject="goethe-zertifikat-b1", seed=15300000, bad=FR_B1_WORDS, lang="fr",
        seo="Goethe-Zertifikat B1 d’allemand – %s : 1000 questions expliquées en français",
        code="Goethe-Zertifikat B1 : %s",
        tail=" (exercices pour le Goethe-Zertifikat B1 d’allemand, niveau B1 du Cadre européen commun de référence : lecture, expression écrite et orale avec grammaire et vocabulaire ; explications en français)",
        note=("Ce sont des exercices propres à ce site, dans le style du Goethe-Zertifikat B1, et non de vraies questions d’examen. Les tâches sont en allemand, comme à l’examen ; "
              "les consignes et les explications sont en français. On ne travaille pas ici la compréhension orale ; les parties d’expression écrite et orale "
              "apprennent des formules toutes faites, la structure du texte et des phrases adaptées. Les modèles d’examen sont sur le site du Goethe-Institut."),
        grades={"lecture": (1, "Lecture", "de_gb1_d1"), "grammaire": (2, "Grammaire", "de_gb1_d2"), "vocabulaire": (3, "Vocabulaire", "de_gb1_d3"),
                "expression-ecrite-et-orale": (4, "Expression écrite et orale", "de_gb1_d4")}),
    "es-dtz": dict(
        country="es", subject="dtz", seed=15000000, bad=ES_B1_WORDS, lang="es",
        seo="DTZ de alemán – %s: 1000 preguntas con explicaciones en español",
        code="Deutsch-Test für Zuwanderer (DTZ, A2–B1): %s",
        tail=" (ejercicios para el Deutsch-Test für Zuwanderer, DTZ, el examen de alemán de nivel A2–B1 para inmigrantes en Alemania, según el programa de los cursos de integración; explicaciones en español)",
        note=("Son ejercicios propios al estilo del DTZ, no preguntas reales del examen. Las tareas están en alemán, como en el examen; "
              "las instrucciones y las explicaciones están en español. Aquí no se practica la comprensión auditiva ni el examen oral en vivo; "
              "las partes de expresión escrita y oral enseñan frases útiles y expresiones hechas. Los modelos de examen los publican telc y el BAMF."),
        grades={"lectura": (1, "Lectura", "de_dtz_d1"), "sprachbausteine-gramatica-y-vocabulario": (2, "Sprachbausteine, gramática y vocabulario", "de_dtz_d2"),
                "expresion-escrita-y-oral": (3, "Expresión escrita y oral", "de_dtz_d3")}),
    "es-b1": dict(
        country="es", subject="goethe-zertifikat-b1", seed=15100000, bad=ES_B1_WORDS, lang="es",
        seo="Goethe-Zertifikat B1 de alemán – %s: 1000 preguntas con explicaciones en español",
        code="Goethe-Zertifikat B1: %s",
        tail=" (ejercicios para el Goethe-Zertifikat B1 de alemán, nivel B1 del Marco común europeo de referencia: lectura, expresión escrita y oral con gramática y vocabulario; explicaciones en español)",
        note=("Son ejercicios propios al estilo del Goethe-Zertifikat B1, no preguntas reales del examen. Las tareas están en alemán, como en el examen; "
              "las instrucciones y las explicaciones están en español. Aquí no se practica la comprensión auditiva; las partes de expresión escrita y oral "
              "enseñan expresiones hechas, la estructura del texto y frases adecuadas. Los modelos de examen están en la web del Goethe-Institut."),
        grades={"lectura": (1, "Lectura", "de_gb1_d1"), "gramatica": (2, "Gramática", "de_gb1_d2"), "vocabulario": (3, "Vocabulario", "de_gb1_d3"),
                "expresion-escrita-y-oral": (4, "Expresión escrita y oral", "de_gb1_d4")}),
    "de": dict(
        country="de", subject="fuehrerschein", seed=9930000, bad=DE_WORDS, lang="de",
        seo="Führerschein-Theorie %s: 1000 Übungsfragen mit Lösungen",
        code="Theoretische Fahrerlaubnisprüfung Klasse B: %s",
        tail=" (Übung für die theoretische Führerscheinprüfung Klasse B in Deutschland, nach der Straßenverkehrs-Ordnung (StVO) und der Fahrerlaubnis-Verordnung (FeV))",
        note=("Die Fragen folgen der Straßenverkehrs-Ordnung (StVO), der Fahrerlaubnis-Verordnung (FeV) und dem Bußgeldkatalog. "
              "Es sind eigene Übungsfragen, nicht die amtlichen Prüfungsfragen. Regeln, Bußgelder und Punkte ändern sich von Zeit zu Zeit; "
              "prüfe vor der Prüfung den aktuellen Stand, zum Beispiel bei deiner Fahrschule."),
        grades={"verkehrszeichen": (1, "Verkehrszeichen", "de_drv_d1"), "verkehrsregeln": (2, "Verkehrsregeln", "de_drv_d2"),
                "sicheres-fahren": (3, "Sicheres Fahren", "de_drv_d3")}),
    "be-vl": dict(
        country="be-vl", subject="rijbewijs", seed=11300000, bad=BEVL_WORDS, lang="nl",
        seo="Theorie-examen rijbewijs B oefenen – %s: 1000 vragen met antwoorden",
        code="Theorie-examen rijbewijs B (België): %s",
        tail=" (oefenvragen voor het theorie-examen rijbewijs B in België, volgens de wegcode (KB 1 december 1975) en de regels voor het rijbewijs)",
        note=("De vragen volgen de wegcode (koninklijk besluit van 1 december 1975) en de regels voor het rijbewijs B in België. "
              "Het zijn oefenvragen die voor deze site zijn geschreven, geen officiële examenvragen. Het echte theorie-examen heeft 50 vragen; "
              "je slaagt met minstens 41 op 50. Een gewone fout kost 1 punt, een zware fout 5 punten. "
              "Regels, boetes en snelheden veranderen soms en verschillen soms per gewest. Controleer daarom voor je examen de actuele regels, bijvoorbeeld bij je rijschool."),
        grades={"verkeersborden": (1, "Verkeersborden en verkeerstekens", "be_drv_d1"), "verkeersregels": (2, "Verkeersregels", "be_drv_d2"),
                "bestuurder-en-veiligheid": (3, "Bestuurder en veiligheid", "be_drv_d3")}),
    "be-fr": dict(
        country="be-fr", subject="permis-de-conduire", seed=11400000, bad=BEFR_WORDS, lang="fr",
        seo="Examen théorique permis B (Belgique) – %s : 1000 questions corrigées",
        code="Examen théorique du permis B (Belgique) : %s",
        tail=" (entraînement à l’examen théorique du permis B en Belgique, d’après le Code de la route (arrêté royal du 1er décembre 1975) et les règles du permis de conduire)",
        note=("Les questions suivent le Code de la route (arrêté royal du 1er décembre 1975) et les règles du permis B en Belgique. "
              "Ce sont des questions d’entraînement rédigées pour ce site, pas les questions officielles de l’examen. L’examen théorique compte 50 questions ; "
              "il faut au moins 41 sur 50. Une faute ordinaire coûte 1 point, une faute grave 5 points. "
              "Les règles, les amendes et les vitesses changent de temps en temps et diffèrent parfois selon la Région : vérifie les règles en vigueur avant l’examen, par exemple auprès de ton auto-école."),
        grades={"signalisation": (1, "Signalisation", "be_drv_d1"), "regles-de-circulation": (2, "Règles de circulation", "be_drv_d2"),
                "conducteur-et-securite": (3, "Conducteur et sécurité", "be_drv_d3")}),
    "at": dict(
        country="at", subject="fuehrerscheintest", seed=11200000, bad=AT_WORDS, lang="de",
        seo="Führerschein-Theorie Klasse B (Österreich) – %s: 1000 Übungsfragen mit Lösungen",
        code="Theorieprüfung Klasse B: %s",
        tail=" (Übung für die theoretische Führerscheinprüfung der Klasse B in Österreich, nach der Straßenverkehrsordnung (StVO 1960), dem Kraftfahrgesetz (KFG 1967) und dem Führerscheingesetz (FSG))",
        note=("Die Fragen folgen der Straßenverkehrsordnung (StVO 1960), dem Kraftfahrgesetz (KFG 1967) und dem Führerscheingesetz (FSG). "
              "Es sind eigene Übungsfragen, nicht die amtlichen Prüfungsfragen. Regeln, Strafen und Fristen ändern sich von Zeit zu Zeit; "
              "prüfe vor der Prüfung den aktuellen Stand, zum Beispiel bei deiner Fahrschule."),
        grades={"verkehrszeichen": (1, "Verkehrszeichen und Bodenmarkierungen", "at_drv_d1"), "verkehrsregeln": (2, "Verkehrsregeln", "at_drv_d2"),
                "sicheres-fahren": (3, "Sicheres Fahren", "at_drv_d3")}),
    "ch": dict(
        country="ch", subject="theoriepruefung", seed=11100000, bad=CH_WORDS, lang="de",
        seo="Theorieprüfung Kategorie B (Schweiz) – %s: 1000 Übungsfragen mit Lösungen",
        code="Theorieprüfung Kategorie B: %s",
        tail=" (Übung für die Basistheorieprüfung für den Lernfahrausweis Kategorie B in der Schweiz, nach dem Strassenverkehrsgesetz (SVG), der Verkehrsregelnverordnung (VRV) und der Signalisationsverordnung (SSV))",
        note=("Die Fragen folgen dem Strassenverkehrsgesetz (SVG), der Verkehrsregelnverordnung (VRV), der Signalisationsverordnung (SSV) und der Ordnungsbussenverordnung. "
              "Es sind eigene Übungsfragen, nicht die amtlichen Prüfungsfragen der Strassenverkehrsämter. Regeln, Bussen und Massnahmen ändern sich von Zeit zu Zeit; "
              "prüfe vor der Prüfung den aktuellen Stand, zum Beispiel bei deiner Fahrschule oder beim Strassenverkehrsamt deines Kantons."),
        grades={"signale-und-markierungen": (1, "Signale und Markierungen", "ch_drv_d1"), "verkehrsregeln": (2, "Verkehrsregeln", "ch_drv_d2"),
                "sicher-fahren": (3, "Sicher fahren", "ch_drv_d3")}),
    "fr": dict(
        country="fr", subject="code-de-la-route", seed=9940000, bad=FR_WORDS, lang="fr",
        seo="Code de la route – %s : 1000 questions corrigées",
        code="Code de la route (ETG, permis B) : %s",
        tail=" (entraînement à l’épreuve théorique générale du permis B en France, d’après le Code de la route et l’instruction interministérielle sur la signalisation routière)",
        note=("Les questions suivent le Code de la route, l’instruction interministérielle sur la signalisation routière et le barème des amendes et des retraits de points. "
              "Ce sont des questions d’entraînement rédigées pour ce site, pas les questions officielles de l’examen. Les règles, les amendes et les points changent de temps en temps : "
              "vérifie les règles en vigueur avant ton examen, par exemple auprès de ton auto-école."),
        grades={"signalisation": (1, "Signalisation", "fr_drv_d1"), "regles-de-circulation": (2, "Règles de circulation", "fr_drv_d2"),
                "conducteur-et-securite": (3, "Conducteur et sécurité", "fr_drv_d3")}),
    "it": dict(
        country="it", subject="quiz-patente", seed=9920000, bad=IT_WORDS, lang="it",
        seo="Quiz patente B – %s: 1000 domande con risposte",
        code="Esame di teoria per la patente B: %s",
        tail=" (esercitazione per l’esame di teoria della patente B in Italia, secondo il Codice della strada e il suo Regolamento di esecuzione)",
        note=("Le domande seguono il Codice della strada (D.Lgs. 285/1992, con le modifiche della legge 177/2024) e il suo Regolamento di esecuzione. "
              "Sono domande di esercitazione scritte per questo sito, non i quiz ministeriali ufficiali, che all’esame sono nella forma vero o falso. "
              "Regole, sanzioni e punti cambiano di tanto in tanto: controlla le norme in vigore prima dell’esame, per esempio con la tua autoscuola."),
        grades={"segnaletica": (1, "Segnaletica", "it_drv_d1"), "norme-di-comportamento": (2, "Norme di comportamento", "it_drv_d2"),
                "conducente-e-sicurezza": (3, "Conducente e sicurezza", "it_drv_d3")}),
    "es": dict(
        country="es", subject="test-dgt", seed=9910000, bad=ES_WORDS, lang="es",
        seo="Test DGT permiso B – %s: 1000 preguntas con respuestas",
        code="Examen teórico del permiso B (DGT): %s",
        tail=" (práctica para el examen teórico del permiso de conducir B en España, según el Reglamento General de Circulación, el Catálogo oficial de señales y la Ley sobre Tráfico)",
        note=("Las preguntas siguen el Reglamento General de Circulación, el Catálogo oficial de señales de circulación y la Ley sobre Tráfico (con los cambios de la Ley 18/2021). "
              "Son preguntas de práctica escritas para este sitio, no las preguntas oficiales de la DGT, que en el examen son 30 preguntas tipo test con tres respuestas. "
              "Las normas, las multas y los puntos cambian de vez en cuando: comprueba la normativa vigente antes del examen, por ejemplo con tu autoescuela."),
        grades={"senales": (1, "Señales", "es_drv_d1"), "normas-de-circulacion": (2, "Normas de circulación", "es_drv_d2"),
                "conductor-y-seguridad": (3, "Conductor y seguridad", "es_drv_d3")}),
    "ie": dict(
        country="ie", subject="driver-theory-test", seed=9970000, bad=IE_WORDS,
        seo="Irish Driver Theory Test Practice: %s – 1000 Questions with Answers",
        code="Driver Theory Test (car): %s",
        tail=" (practice for the car (BW) Driver Theory Test in Ireland, based on the Rules of the Road from the Road Safety Authority)",
        note=("Questions follow the Rules of the Road from the Road Safety Authority (RSA) for car drivers. Speed limits, penalty points and learner permit rules change "
              "from time to time (for example the new default speed limits from February 2025 and the learner permit changes from 1 November 2026), "
              "so check the current Rules of the Road before your test."),
        grades={"road-signs": (1, "Road Signs", "ie_drv_d1"), "rules-of-the-road": (2, "Rules of the Road", "ie_drv_d2"),
                "safe-driving": (3, "Safe Driving", "ie_drv_d3")}),
}

# The English DTZ and Goethe B1 practice in every English-speaking country site (same units, own seed and spelling).
EN_B1_CC = ["us", "au", "ca-on", "ie", "nz", "sg", "in", "za", "ng", "ph", "my", "us-tx", "ca-bc", "ca-ab"]
EN_SPELL = {"us": "us", "ph": "us", "us-tx": "us", "ca-on": "ca", "ca-bc": "ca", "ca-ab": "ca"}
_GB_US = [(r"\bfavour", "favor"), (r"\bFavour", "Favor"), (r"\bapologis", "apologiz"), (r"\brecognis", "recogniz"),
          (r"\bneighbour", "neighbor"), (r"\bpractised\b", "practiced"), (r"\bpractise\b", "practice"), (r"\bcolour", "color"),
          (r"\bcentre", "center"), (r"\bprogramme", "program"), (r"\bbehaviour", "behavior"), (r"\borganis", "organiz")]
_GB_CA = [(r"\bapologis", "apologiz"), (r"\brecognis", "recogniz"), (r"\borganis", "organiz")]
GB_WORDS = re.compile(r"\b(favour\w*|apologis\w*|recognis\w*|neighbour\w*|practised|colour\w*|centre|behaviour|organis\w*)\b", re.I)
for _i, _cc in enumerate(EN_B1_CC):
    _sp = EN_SPELL.get(_cc, "gb")
    for _k in ("en-dtz", "en-b1"):
        CONF[_k + "-" + _cc] = dict(CONF[_k], country=_cc, seed=CONF[_k]["seed"] + 200000 * (_i + 1), spell=_sp,
                                    bad=GB_WORDS if _sp == "us" else US_WORDS)


# The DTZ and Goethe B1 practice with Spanish, French and Dutch explanations in the other countries that speak the language
# (same units, own seed; "region" adapts a few words, and Argentina gets voseo).
L_B1_CC = {"es": [("mx", "mx"), ("ar", "ar")], "fr": [("be-fr", "befr")], "nl": [("be-vl", "vl")]}
for _lg, _ccs in L_B1_CC.items():
    for _i, (_cc, _rg) in enumerate(_ccs):
        for _k in (_lg + "-dtz", _lg + "-b1"):
            CONF[_k + "-" + _cc] = dict(CONF[_k], country=_cc, seed=CONF[_k]["seed"] + 30000 * (_i + 1), region=_rg)
_RG_ES = [(r"\bpisos\b", "departamentos"), (r"\bpiso\b", "departamento"), (r"\bfianza\b", "depósito"), (r"\btique\b", "ticket")]
_VOS = {"Lee": "Leé", "Fíjate": "Fijate", "fíjate": "fijate", "Aprende": "Aprendé", "Comprueba": "Comprobá", 
        "Completa": "Completá", "Compara": "Compará", "Busca": "Buscá", "Usa": "Usá", 
        "Subraya": "Subrayá", "Elige": "Elegí", "Mira": "Mirá", "Piensa": "Pensá", 
        "Recuerda": "Recordá", "Escribe": "Escribí", "Anota": "Anotá", "Relaciona": "Relacioná",
        "Ordena": "Ordená", "Marca": "Marcá", "Presta": "Prestá", 
        "Empieza": "Empezá", "Aprende": "Aprendé", "Repasa": "Repasá", "Practica": "Practicá", 
        "Une": "Uní", "Tradúcelo": "Traducilo", "Pon": "Poné", "pon": "poné", "Haz": "Hacé", "haz": "hacé", "Ten": "Tené", "ten": "tené",
        "Pregúntate": "Preguntate", "pregúntate": "preguntate", "Date": "Date", "Identifica": "Identificá", "Lee:": "Leé:",
        "sabes": "sabés", "Sabes": "Sabés", "tienes": "tenés", "Tienes": "Tenés", "respondes": "respondés", "lees": "leés", "haces": "hacés", "hablas": "hablás",
        "escribes": "escribís", "entiendes": "entendés", "eliges": "elegís", "buscas": "buscás", "dices": "decís", "puedes": "podés", "Puedes": "Podés",
        "quieres": "querés", "Quieres": "Querés", "necesitas": "necesitás", "debes": "debés", "Debes": "Debés", "eres": "sos", "estás": "estás",
        "tú": "vos", "Tú": "Vos", "contigo": "con vos", "ves": "ves", "encuentras": "encontrás", "piensas": "pensás", "olvidas": "olvidás", "confundes": "confundís",
        "usas": "usás", "pones": "ponés", "marcas": "marcás", "comparas": "comparás", "compruebas": "comprobás", "empiezas": "empezás", "terminas": "terminás"}
_VOS_RE = re.compile(r"(?<![\wáéíóúñÁÉÍÓÚÑ])(" + "|".join(sorted(map(re.escape, _VOS), key=len, reverse=True)) + r")(?![\wáéíóúñ])")
_RG_VL = [(r"\bbonnetjes\b", "kastickets"), (r"\bbonnetje\b", "kasticket"), (r"\bBonnetjes\b", "Kastickets"), (r"\bBonnetje\b", "Kasticket")]


def regional(t, rg):
    if not isinstance(t, str) or not rg:
        return t
    if rg in ("mx", "ar"):
        for a, b in _RG_ES:
            t = re.sub(a, b, t)
            t = re.sub(a.replace("\\b", "\\b", 1).replace(r"\b" + a[2], r"\b" + a[2].upper(), 1), b[0].upper() + b[1:], t)
    if rg == "ar":
        parts = re.split(r"(„[^“]*“|<span class='pas'>.*?</span>)", t, flags=re.S)
        t = "".join(p if i % 2 else _VOS_RE.sub(lambda m: _VOS[m.group(1)], p) for i, p in enumerate(parts))
    if rg == "vl":
        for a, b in _RG_VL:
            t = re.sub(a, b, t)
    return t


def respell(t, sp):
    for a, b in (_GB_US if sp == "us" else _GB_CA if sp == "ca" else []):
        t = re.sub(a, b, t)
    return t


HEAD = {"en": ("How to think about it", "Common mistakes"), "de": ("So gehst du vor", "Typische Fehler"), "fr": ("Comment faire", "Erreurs fréquentes"),
        "it": ("Come si fa", "Errori frequenti"), "es": ("Cómo se hace", "Errores frecuentes"),
        "pt": ("Como pensar", "Erros comuns"), "pl": ("Jak myśleć", "Częste błędy"),
        "nl": ("Zo pak je het aan", "Veelgemaakte fouten"), "sv": ("Så tänker du", "Vanliga fel"), "nb": ("Slik tenker du", "Vanlige feil"), "da": ("Sådan tænker du", "Typiske fejl"),
        "ko": ("생각하는 방법", "자주 하는 실수"), "id": ("Cara berpikir", "Kesalahan yang sering terjadi"),
        "tr": ("Nasıl düşünürüz?", "Sık yapılan hatalar"), "vi": ("Cách làm", "Lỗi thường gặp"),
        "zh": ("怎麼想", "常見錯誤"), "zhs": ("怎么想", "常见错误"), "th": ("วิธีคิด", "ข้อผิดพลาดที่พบบ่อย")}


def body(cc, think, ex, mist):
    lang = CONF[cc].get("lang", "en")
    ex_f = example
    if lang == "de":
        from de_common import example as ex_f
    if lang == "fr":
        from fr_common import example as ex_f
    if lang == "it":
        from it_common import example as ex_f
    if lang == "es":
        from es_common import example as ex_f
    if lang == "pt":
        from br_common import example as ex_f
    if lang == "pl":
        from pl_common import example as ex_f
    if lang == "nl":
        from nl_common import example as ex_f
    if lang in ("sv", "nb", "da"):
        from se_common import example as ex_f
    if lang == "ko":
        from kr_common import example as ex_f
    if lang == "id":
        from id_common import example as ex_f
    if lang == "tr":
        from tr_common import example as ex_f
    if lang == "vi":
        from vn_common import example as ex_f
    if lang == "zh":
        from tw_common import example as ex_f
    if lang == "th":
        from th_common import example as ex_f
    if lang == "zhs":
        from cn_common import example as ex_f
    h = "<h2>%s</h2>" % HEAD[lang][0] + "".join("<p>%s</p>" % t for t in think)
    for q, steps, a in ex:
        h += ex_f(q, steps, a)
    h += "<h2>%s</h2><ul>" % HEAD[lang][1] + "".join("<li>%s</li>" % m for m in mist) + "</ul>"
    h += "<p class='sn-note'>%s</p>" % CONF[cc]["note"]
    if lang == "fr":
        h = fp(h)
    return h


def U(cc, slug, sort, title, short, meta, kb, ks, std, think, ex, mist, faq, data, own, cap=None):
    data = dict(data)
    data["own"] = own
    data.setdefault("lang", CONF[cc].get("lang", "en"))
    return dict(slug=slug, sort=sort, title=title, short=short, meta=meta, kb=kb, ks=ks, std=std,
                body=body(cc, think, ex, mist), faq=faq, makers=D.makers_for(data), cap=cap)


def fp(t):
    from fr_common import fp as f
    t = re.sub(r"(?<![\d,])1 (point|seconde|minute|heure|an|verre|jour|trait)s\b", r"1 \1", t)
    return f(t)


def itfix(t):
    for a, b in (("su i ", "sui "), ("su il ", "sul "), ("su la ", "sulla "), ("su l’", "sull’"), ("su gli ", "sugli "), ("su le ", "sulle "), ("su lo ", "sullo ")):
        t = t.replace(a, b)
    return re.sub(r"(?<![\d,])1 (punti|secondi|minuti|ore|anni|bicchieri|giorni|metri)\b",
                  lambda m: "1 " + {"punti": "punto", "secondi": "secondo", "minuti": "minuto", "ore": "ora", "anni": "anno",
                                    "bicchieri": "bicchiere", "giorni": "giorno", "metri": "metro"}[m.group(1)], t)


def esfix(t):
    t = re.sub(r"\b([Aa]) el\b", r"\1l", t)
    t = re.sub(r"\b([Dd])e el\b", r"\1el", t)
    return re.sub(r"(?<![\d,])1 (puntos|segundos|minutos|horas|años|copas|días|metros|meses)\b",
                  lambda m: "1 " + {"puntos": "punto", "segundos": "segundo", "minutos": "minuto", "horas": "hora", "años": "año",
                                    "copas": "copa", "días": "día", "metros": "metro", "meses": "mes"}[m.group(1)], t)


def ptfix(t):
    for a, b in ((" de o ", " do "), (" de a ", " da "), (" em o ", " no "), (" em a ", " na "), (" a o ", " ao "), (" por o ", " pelo "), (" por a ", " pela ")):
        t = t.replace(a, b)
    return re.sub(r"(?<![\d,])1 (pontos|segundos|minutos|horas|anos|meses|dias|metros|infrações|copos)\b",
                  lambda m: "1 " + {"pontos": "ponto", "segundos": "segundo", "minutos": "minuto", "horas": "hora", "anos": "ano", "meses": "mês",
                                    "dias": "dia", "metros": "metro", "infrações": "infração", "copos": "copo"}[m.group(1)], t)


def trfix(t):
    return re.sub(r"(?<=[A-Za-zÇĞİÖŞÜçğıöşü0-9])'(?=[a-zçğıöşü])", "’", t)


def kofix(t):
    import kr_common
    import kr_sci
    return kr_common.tidy(kr_sci.fix_josa(t))


def plain(t):
    return re.sub(r"<[^>]+>", " ", t)


AN = re.compile(r"\b([Aa]) (auto-rickshaw|SUV|ambulance|electric|old|oncoming|empty|amber|orange|ISI|LMV|MCWG|MCWOG|RC|L plate)\b")


def make(cc, grade, u, sets):
    C = CONF[cc]
    if cc == "in":
        for s_ in sets:
            for it in s_["items"]:
                it["q"] = AN.sub(lambda m: m.group(1) + "n " + m.group(2), it["q"])
                it["e"] = AN.sub(lambda m: m.group(1) + "n " + m.group(2), it["e"])
                it["c"] = [AN.sub(lambda m: m.group(1) + "n " + m.group(2), c) if isinstance(c, str) else c for c in it["c"]]
    if C.get("lang") == "it":
        for s_ in sets:
            for it in s_["items"]:
                it["q"], it["e"] = itfix(it["q"]), itfix(it["e"])
                it["c"] = [itfix(c) if isinstance(c, str) else c for c in it["c"]]
        u = dict(u, faq=[(itfix(a), itfix(b)) for a, b in u["faq"]])
    if C.get("lang") == "es":
        for s_ in sets:
            for it in s_["items"]:
                it["q"], it["e"] = esfix(it["q"]), esfix(it["e"])
                it["c"] = [esfix(c) if isinstance(c, str) else c for c in it["c"]]
        u = dict(u, faq=[(esfix(a), esfix(b)) for a, b in u["faq"]])
    if C.get("lang") == "pt":
        for s_ in sets:
            for it in s_["items"]:
                it["q"], it["e"] = ptfix(it["q"]), ptfix(it["e"])
                it["c"] = [ptfix(c) if isinstance(c, str) else c for c in it["c"]]
        u = dict(u, faq=[(ptfix(a), ptfix(b)) for a, b in u["faq"]])
    if C.get("lang") == "fr":
        for s_ in sets:
            for it in s_["items"]:
                it["q"], it["e"] = fp(it["q"]), fp(it["e"])
                it["c"] = [fp(c) if isinstance(c, str) else c for c in it["c"]]
        u = dict(u, faq=[(fp(a), fp(b)) for a, b in u["faq"]])
    if C.get("lang") == "tr":
        for s_ in sets:
            for it in s_["items"]:
                it["q"], it["e"] = trfix(it["q"]), trfix(it["e"])
                it["c"] = [trfix(c) if isinstance(c, str) else c for c in it["c"]]
        u = dict(u, faq=[(trfix(a), trfix(b)) for a, b in u["faq"]], body=trfix(u["body"]),
                 std=trfix(u["std"]), meta=trfix(u["meta"]), kb=trfix(u["kb"]), ks=trfix(u["ks"]), title=trfix(u["title"]))
    if C.get("lang") == "ko":
        for s_ in sets:
            for it in s_["items"]:
                it["q"], it["e"] = kofix(it["q"]), kofix(it["e"])
                it["c"] = [kofix(c) if isinstance(c, str) else c for c in it["c"]]
        u = dict(u, faq=[(kofix(a), kofix(b)) for a, b in u["faq"]], body=kofix(u["body"]))
    rg = C.get("region")
    if rg:
        f_ = lambda t: regional(t, rg)
        for s_ in sets:
            for it in s_["items"]:
                it["q"], it["e"] = f_(it["q"]), f_(it["e"])
                it["c"] = [f_(c) if isinstance(c, str) else c for c in it["c"]]
        u = dict(u, faq=[(f_(a), f_(b)) for a, b in u["faq"]], body=f_(u["body"]), std=f_(u["std"]),
                 meta=f_(u["meta"]), kb=f_(u["kb"]), ks=f_(u["ks"]), title=f_(u["title"]), short=f_(u["short"]))
    sp = C.get("spell")
    if sp in ("us", "ca"):
        f_ = lambda t: respell(t, sp)
        for s_ in sets:
            for it in s_["items"]:
                it["q"], it["e"] = f_(it["q"]), f_(it["e"])
                it["c"] = [f_(c) if isinstance(c, str) else c for c in it["c"]]
        u = dict(u, faq=[(f_(a), f_(b)) for a, b in u["faq"]], body=f_(u["body"]), std=f_(u["std"]),
                 meta=f_(u["meta"]), kb=f_(u["kb"]), ks=f_(u["ks"]), title=f_(u["title"]), short=f_(u["short"]))
    n, gname, _ = C["grades"][grade]
    short = u["short"]
    seo = C["seo"] % short
    title = u["title"]
    for k in (title, seo, short, u["meta"], u["kb"], u["ks"]):
        assert "<" not in k, k
    assert len(title) <= 70 and len(u["kb"]) <= 60 and len(u["ks"]) <= 150, (title, u["kb"], u["ks"])
    texts = [title, u["meta"], u["kb"], u["ks"], u["body"], u["std"]] + [x for f in u["faq"] for x in f]
    for s in sets:
        for it in s["items"]:
            texts += [it["q"], it["e"]] + [str(c) for c in it["c"]]
    for t in texts:
        m = C["bad"].search(plain(t))
        assert not m, (u["slug"], m.group(0), plain(t)[:140])
        assert "\\" not in t, t[:80]
        if C.get("lang") in ("fr", "it", "es", "pt", "pl", "nl", "sv", "nb", "da"):
            assert not re.search(r"\w'\w", plain(t)), (u["slug"], plain(t)[:140])
    unit = {"slug": u["slug"], "title": title, "seo_title": seo, "short_title": short, "domain": gname,
            "standard_code": C["code"] % short, "standard_url": "",
            "standard_text": u["std"] + C["tail"],
            "meta_desc": u["meta"], "key_big": u["kb"], "key_sub": u["ks"], "body_html": u["body"],
            "faq": [{"q": a, "a": b} for a, b in u["faq"]], "sets": sets, "pdf_url": "", "sort": u["sort"], "updated": UPDATED}
    balance(unit["sets"], _rnd.Random("pos:%s:%s" % (cc, u["slug"])))
    return unit


def build(cc, grade, u, dry=False):
    C = CONF[cc]
    G = Gen(C["seed"] + 10000 * C["grades"][grade][0] + u["sort"])
    G.cap = u.get("cap")
    sets = G.sets(u["makers"])
    for si, s in enumerate(sets):
        s["title"] = "%s %d" % (TIERS[si // 10], si % 10 + 1)
    unit = make(cc, grade, u, sets)
    if not dry:
        write_unit(C["country"], C["subject"], grade, unit)
    return unit


def units(cc, grade):
    m = importlib.import_module(CONF[cc]["grades"][grade][2])
    return m.units(cc) if hasattr(m, "units") else m.UNITS


def report(u, unit):
    kinds = {}
    for s in unit["sets"]:
        for it in s["items"]:
            k = re.sub(r"\d+", "#", plain(it["q"]))[:38]
            kinds[k] = kinds.get(k, 0) + 1
    tot = sum(kinds.values())
    combo = sum(v for k, v in kinds.items() if k.startswith(("Read these", "How many of these", "Lies diese", "Wie viele dieser", "Lis ces", "Combien de ces", "Leggi queste", "Quante di queste", "Lee estas", "¿Cuántas de estas", "Leia estas", "Quantas destas", "Przeczytaj te", "Lees deze", "Hoeveel van deze", "Läs påståendena", "Hur många av de här", "다음 보기 중", "아래 설명 중", "Bacalah pernyataan", "Berapa banyak pernyataan", "Aşağıdaki bilgiler ", "Aşağıdaki bilgilerden kaç", "Đọc các nhận định", "Có bao nhiêu nhận định", "閱讀下列關於", "下列關於", "อ่านข้อความเกี่ยวกับ", "ข้อความเกี่ยวกับ")))
    fx = sum(v for k, v in kinds.items() if k.startswith(("This sentence has", "Which choice correctly", "Which statement about",
                                                          "Der unterstrichene", "Welche Antwort ergänzt", "Welche Aussage über",
                                                          "La partie soulignée", "Quelle réponse complète", "Quelle affirmation sur",
                                                          "La parte sottolineata", "Quale risposta completa", "Quale affermazione su",
                                                          "La parte subrayada", "¿Qué respuesta completa", "¿Qué afirmación sobre",
                                                          "A parte sublinhada", "Qual resposta completa", "Qual afirmação sobre",
                                                          "Podkreślona część", "Która odpowiedź poprawnie", "Które stwierdzenie o",
                                                          "Het onderstreepte", "Welk antwoord maakt", "Welke uitspraak over",
                                                          "Den understrukna", "Vilket svar gör", "Vilket påstående om", "다음 문장", "다음 중 ", "Bagian yang bergaris", "Jawaban mana yang", "Pernyataan mana", "Bu cümlenin altı", "Cümleyi doğru tamamlayan", "Aşağıdakilerden hangisi ", "Phần gạch chân", "Đáp án nào điền", "Nhận định nào", "下面句子中", "哪一個答案最適合", "關於", "ส่วนที่ขีดเส้นใต้", "คำตอบใดเติมลงใน", "ข้อใดเป็นข้อความที่")))
    print(u["slug"], "ok", len(kinds), "kinds; combos %d%% facts %d%%;" % (100 * combo // tot, 100 * fx // tot),
          sorted(kinds.items(), key=lambda x: -x[1])[:6])


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if x != "--dry"]
    dry = "--dry" in sys.argv
    cc, grade, want = a[0], a[1], a[2:]
    for u in units(cc, grade):
        if not want or u["slug"] in want or str(u["sort"]) in want:
            report(u, build(cc, grade, u, dry))
