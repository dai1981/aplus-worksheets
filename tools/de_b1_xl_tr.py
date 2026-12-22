# -*- coding: utf-8 -*-
"""Turkish pack for de_b1_xl: frame rules for instructions (RQ), explanations (RE) and meta choices (CH).
In a pattern, Q is a quoted German part („…“, a text or a table) and stays as it is; W is unquoted German.
No Turkish suffix is attached to a German word or a quote: a Turkish word comes between („weil“ bağlacından sonra)."""
import re

T = r"(\u2060\d+\u2060)"


def R(rows):
    out = []
    for p, r in rows:
        p = re.sub(r"(?<![A-Za-zÄÖÜäöüß])Q(?![A-Za-zäöüß])", lambda m: T, p)
        p = re.sub(r"(?<![A-Za-zÄÖÜäöüß])W(?![A-Za-zäöüß])", lambda m: r"([^.;:→\u2060]+?)", p)
        out.append((re.compile(p), r))
    return out


GR = {"maskulin": "eril", "feminin": "dişil", "neutral": "nötr", "Plural": "çoğul"}
CASE = {"Nominativ": "Nominativ", "Akkusativ": "Akkusativ", "Dativ": "Dativ", "Genitiv": "Genitiv"}
TOPIC = {"Gesundheit": "sağlık", "Arbeit": "iş", "Einkaufen": "alışveriş", "Verkehr": "ulaşım", "Freizeit": "boş zaman",
         "Ämter und Behörden": "resmî daireler", "Schule und Kita": "okul ve kreş", "Wohnen": "konut"}
DAY = {"Montag": "pazartesi", "Dienstag": "salı", "Mittwoch": "çarşamba", "Donnerstag": "perşembe", "Freitag": "cuma",
       "Samstag": "cumartesi", "Sonntag": "pazar"}
G = "(maskulin|feminin|neutral|Plural)"
K = "(Nominativ|Akkusativ|Dativ|Genitiv)"
TOP = "(Gesundheit|Arbeit|Einkaufen|Verkehr|Freizeit|Ämter und Behörden|Schule und Kita|Wohnen)"
D_ = "(Montag|Dienstag|Mittwoch|Donnerstag|Freitag|Samstag|Sonntag)"

RE = R([
    # ---- reading
    (r"^Im Text steht nicht Q, sondern: Q", r"Metinde \1 değil, şu yazıyor: \2"),
    (r"Im Text steht nicht Q, sondern: (.+)$", r"Metinde \1 değil, şu yazıyor: „\2“"),
    (r"Im Text steht: Q$", r"Metinde şu yazıyor: \1"),
    (r"Im Text steht: (.+)$", r"Metinde şu yazıyor: „\1“"),
    (r"^Richtig ist: Q", r"Doğrusu: \1"),
    (r"^Richtig ist: (.+)$", r"Doğrusu: „\1“"),
    (r"^Richtig: Q\.? ?", r"Doğrusu: \1. "),
    (r"^Nur Anzeige ([A-E]) passt zu allen Wünschen\.", r"Bütün isteklere yalnızca \1 ilanı uyuyor."),
    (r"^Jede Anzeige passt in einem Punkt nicht\.", r"Her ilan bir noktada uymuyor."),
    (r"\b([A-E]): passt nicht zu Q\.", r"\1 ilanı şu isteğe uymuyor: \2."),
    (r"^Q Dafür gehen Sie zu Q: (.+?)\.$", r"\1 Bunun için gideceğin yer \2: „\3“."),
    (r"^Q Das geht in diesem Geschäft: (.+?)\.$", r"\1 Bunu şu mağazada yapabilirsin: „\2“."),
    (r"^Q Dafür ist das (.+?) zuständig: (.+?)\.$", r"\1 Bunun için yetkili birim „\2“: „\3“."),
    (r"Für diesen Wunsch ist der Bereich Q richtig\.", r"Bu istek için doğru bölüm: \1."),
    (r"^Er ist in (.+?)\.$", r"Yeri: „\1“."),
    (r"^Nur diese(?:r|s)? (.+?) ist am " + D_ + r"\.", lambda m: "Yalnızca bu „%s“ %s günü." % (m.group(1), DAY[m.group(2)])),
    (r"^Am " + D_ + r" steht Q\.", lambda m: "%s günü için şu yazıyor: %s." % (DAY[m.group(1)].capitalize(), m.group(2))),
    (r"^Am " + D_ + r" ist bis (\d+) Uhr geöffnet\.", lambda m: "%s günü saat %s.00’a kadar açık." % (DAY[m.group(1)].capitalize(), m.group(2))),
    (r"^Am " + D_ + r" ist bis (\d+):(\d+) Uhr geöffnet\.", lambda m: "%s günü saat %s.%s’e kadar açık." % (DAY[m.group(1)].capitalize(), m.group(2), m.group(3))),
    # ---- opinions
    (r"^([A-Z][a-z]+) ist klar dafür\.", r"\1 açıkça lehte."),
    (r"^([A-Z][a-z]+) ist klar dagegen\.", r"\1 açıkça aleyhte."),
    (r"^([A-Z][a-z]+) ist dafür\.", r"\1 lehte."),
    (r"^([A-Z][a-z]+) ist dagegen\.", r"\1 aleyhte."),
    (r"^([A-Z][a-z]+) nennt einen Vorteil und einen Nachteil und entscheidet sich nicht\.", r"\1 bir artı ve bir eksi sayıyor, karar vermiyor."),
    (r"^([A-Z][a-z]+) sagt, dass (?:er|sie) sich noch nicht entschieden hat\.", r"\1 henüz karar vermediğini söylüyor."),
    (r"^([A-Z][a-z]+) schreibt: Q", r"\1 şöyle yazıyor: \2"),
    (r"^Gegenargumente sind für (?:ihn|sie) nicht so wichtig\.", r"Karşı gerekçeler bu kişi için o kadar önemli değil."),
    (r"^Die Argumente dafür überzeugen (?:ihn|sie) nicht\.", r"Lehteki gerekçeler bu kişiyi ikna etmiyor."),
    (r"^Keine der drei Personen ist klar dagegen\.", r"Üç kişiden hiçbiri açıkça aleyhte değil."),
    (r"^Keine der drei Personen ist klar dafür\.", r"Üç kişiden hiçbiri açıkça lehte değil."),
    # ---- speaking and writing
    (r"^Passende Antwort: Q", r"Uygun bir cevap: \1"),
    (r"^Passend: Q \((.+?)\)\.", r"Uygun olan: \1 („\2“)."),
    (r"^Q → (.+?)\.$", r"\1 → „\2“."),
    (r"^Formell: Q \(Sie-Form, höflich, ohne Umgangssprache\)\.", r"Resmî: \1 (Sie hitabı, kibar, günlük konuşma dili yok)."),
    (r"^Q gehört zum Teil Q\.", r"\1 cümlesi şu bölüme aittir: \2."),
    (r"^Die Antwort Q passt zu Q\.", r"\1 cevabı şuna uyar: \2."),
    # ---- vocabulary
    (r"^Q, Q und Q gehören zum Thema " + TOP + r"\.", lambda m: "%s, %s ve %s kelimeleri „%s“ konusuna aittir." % (m.group(1), m.group(2), m.group(3), TOPIC[m.group(4)])),
    (r"^Q gehört zum Thema " + TOP + r"\.", lambda m: "%s kelimesi „%s“ konusuna aittir." % (m.group(1), TOPIC[m.group(2)])),
    (r"^Q \(= (.+?)\)\.", r"\1 (= „\2“)."),
    (r"^Die feste Verbindung ist Q\.", r"Sabit kalıp: \1."),
    # ---- grammar
    (r"^Das Partizip II von Q ist Q\.", r"\1 fiilinin Partizip II biçimi: \2."),
    (r"^Q bildet das Perfekt mit Q: (.+)$", r"\1 fiili Perfekt zamanını \2 ile kurar: „\3“"),
    (r"^Präteritum von Q: (.+?)\.$", r"\1 fiilinin Präteritum biçimi: „\2“."),
    (r"^Das Präteritum von Q in der (\d)\. Person heißt (.+?)\.", r"\1 fiilinin \2. şahısta Präteritum biçimi: „\3“."),
    (r"^Die Bedeutung ist Q: (.+)$", r"Anlam: \1: „\2“"),
    (r"^Im Hauptsatz steht das Verb an Position (\d)\.", r"Ana cümlede fiil \1. sıradadır."),
    (r"^Steht Q am Anfang, kommt das Subjekt nach dem Verb; das Präfix Q steht am Ende\.", r"\1 başa gelince özne fiilin arkasına geçer; \2 ön eki en sona gider."),
    (r"^Steht Q am Anfang, kommt das Subjekt nach dem Verb\.", r"\1 başa gelince özne fiilin arkasına geçer."),
    (r"^Im Nebensatz nach Q steht das konjugierte Verb am Ende: (.+)$", r"\1 ile başlayan yan cümlede çekimli fiil en sona gider: „\2“"),
    (r"^Q nennt einen Grund; das Verb steht am Ende des Nebensatzes\.", r"\1 bir sebep bildirir; fiil yan cümlenin sonuna gider."),
    (r"^Q nennt einen Grund; danach kommt die normale Wortstellung \(Subjekt – Verb\)\.", r"\1 bir sebep bildirir; ardından normal kelime sırası gelir (özne – fiil)."),
    (r"^Q nennt eine Folge; danach steht zuerst das Verb\.", r"\1 bir sonuç bildirir; hemen ardından fiil gelir."),
    (r"^Q zeigt einen Gegensatz; danach kommt die normale Wortstellung\.", r"\1 bir zıtlık gösterir; ardından normal kelime sırası gelir."),
    (r"^Q zeigt einen Gegensatz; danach steht zuerst das Verb\.", r"\1 bir zıtlık gösterir; hemen ardından fiil gelir."),
    (r"^Q nennt einen Gegengrund; das Verb steht am Ende\.", r"\1 bir karşı sebep bildirir (rağmen); fiil en sona gider."),
    (r"^Das Bezugswort ist Q \(" + G + r"\)\.", lambda m: "Bağlı olduğu isim: %s (%s)." % (m.group(1), GR[m.group(2)])),
    (r"^Subjekt im Relativsatz → Nominativ: (\w+)\.", r"İlgi cümlesinde özne → Nominativ: „\1“."),
    (r"^Akkusativ-Objekt im Relativsatz: (\w+)\.", r"İlgi cümlesinde Akkusativ nesnesi: „\1“."),
    (r"^Präposition Q \+ " + K + r": (\w+)\.", lambda m: "%s edatı + %s: „%s“." % (m.group(1), CASE[m.group(2)], m.group(3))),
    (r"^Dativ \(helfen, schreiben, geben, danken …\): (\w+)\.", r"Dativ (helfen, schreiben, geben, danken …): „\1“."),
    (r"^Besitz → Genitiv \(dessen/deren\): (\w+)\.", r"Sahiplik → Genitiv (dessen/deren): „\1“."),
    (r"^Q hat ein Akkusativ-Objekt\.", r"\1 fiili Akkusativ nesnesi alır."),
    (r"^Q gehört zur n-Deklination: im Akkusativ und Dativ Q\.", r"\1 ismi n-çekimine girer: Akkusativ ve Dativ halinde \2."),
    (r"^Nach Q steht der Infinitiv mit Q \(bei trennbaren Verben zwischen Präfix und Verb\)\.", r"\1 ifadesinden sonra mastar \2 ile gelir (ayrılabilen fiillerde ön ek ile fiilin arasına)."),
    (r"^Nach Q steht der Infinitiv mit Q\.", r"\1 ifadesinden sonra mastar \2 ile gelir."),
    (r"^Nach Modalverben \(und Q\) steht der Infinitiv ohne Q\.", r"Modal fiillerden (ve \1) sonra mastar \2 olmadan gelir."),
    (r"^Nach Q steht der Infinitiv am Ende\.", r"\1 fiilinden sonra mastar en sona gider."),
    (r"^Passiv mit Modalverb: Modalverb \+ Partizip II \+ Q\.", r"Modal fiilli edilgen yapı: modal fiil + Partizip II + \1."),
    (r"^Passiv Präteritum: (wurde|wurden) \+ Partizip II\.", r"Edilgen yapı, Präteritum: „\1“ + Partizip II."),
    (r"^Passiv Präsens: (wird|werden) \+ Partizip II\.", r"Edilgen yapı, şimdiki zaman: „\1“ + Partizip II."),
    (r"^Passiv Perfekt: sein \+ Partizip II \+ Q \(nicht Q\)\.", r"Edilgen yapı, Perfekt: sein + Partizip II + \1 (\2 değil)."),
    (r"^Q ist " + G + r" → (\w+)\.", lambda m: "%s ismi %s → „%s“." % (m.group(1), GR[m.group(2)], m.group(3))),
    (r"^Q ist " + G + r": (.+?)\.$", lambda m: "%s ismi %s: „%s“." % (m.group(1), GR[m.group(2)], m.group(3))),
    (r"^Q ist " + G + r" → (.+?)$", lambda m: "%s ismi %s → „%s“" % (m.group(1), GR[m.group(2)], m.group(3))),
    (r"^Q steht mit Dativ: (.+?)\.", r"\1 ifadesi Dativ ister: „\2“."),
    (r"^Reflexivpronomen im Akkusativ: (\w+)\.", r"Akkusativ halinde dönüşlü zamir: „\1“."),
    (r"^Reflexivpronomen im Dativ \(es gibt schon ein Akkusativ-Objekt\): (\w+)\.", r"Dativ halinde dönüşlü zamir (zaten bir Akkusativ nesnesi var): „\1“."),
    (r"^Frage nach einer Sache mit Q → Q\.", r"\1 ile bir nesne sorulur → \2."),
    (r"^Nach dem Komparativ steht Q\.", r"Karşılaştırma derecesinden sonra \1 gelir."),
    (r"^Q verweist auf den dass-Satz → Q\.", r"\1 kelimesi dass cümlesini gösterir → \2."),
    (r"^Das Verb steht am Ende → Nebensatz mit Q\.", r"Fiil sonda → \1 ile kurulan yan cümle."),
    (r"^Konjunktiv II von Q \+ Infinitiv", r"\1 fiilinin Konjunktiv II biçimi + mastar"),
    (r"^Q → Perfekt: (.+?)\.$", r"\1 → Perfekt: „\2“."),
    (r"^Q → Perfekt mit Q", r"\1 → Perfekt \2 ile"),
    (r"^(\w+) → Perfekt mit Q", r"„\1“ → Perfekt \2 ile"),
    (r"^Perfekt von (\w+)", r"„\1“ fiilinin Perfekt biçimi"),
    (r"^(\w+) ist trennbar: (.+)$", r"„\1“ ayrılabilen bir fiildir: „\2“"),
    (r"^(\w+) ist trennbar", r"„\1“ ayrılabilen bir fiildir"),
    (r"^Q ist Plural", r"\1 çoğuldur"),
])

FUN = {"Sie laden jemanden ein": "Birini davet ediyorsun", "Sie nehmen eine Einladung an": "Bir daveti kabul ediyorsun",
       "Sie sagen eine Einladung ab": "Bir daveti reddediyorsun", "Sie entschuldigen sich": "Özür diliyorsun",
       "Sie bitten jemanden um etwas": "Birinden bir şey rica ediyorsun", "Sie beschweren sich": "Şikâyet ediyorsun",
       "Sie möchten einen Termin verschieben": "Bir randevuyu ertelemek istiyorsun", "Sie machen einen Vorschlag": "Bir öneri yapıyorsun",
       "Sie sind derselben Meinung": "Aynı fikirdesin", "Sie sind anderer Meinung": "Farklı fikirdesin", "Sie sagen Ihre Meinung": "Görüşünü söylüyorsun",
       "Sie haben etwas nicht verstanden": "Bir şeyi anlamadın", "Sie bedanken sich": "Teşekkür ediyorsun",
       "Sie gratulieren": "Birini tebrik ediyorsun", "Sie möchten Informationen": "Bilgi almak istiyorsun"}
FUNP = "(" + "|".join(sorted(FUN, key=len, reverse=True)) + ")"
TIME = {"vormittags": "öğleden önce", "nachmittags": "öğleden sonra", "abends": "akşamları", "am Wochenende": "hafta sonu"}
RE[:0] = R([
    (r"^Passend: Q \(" + FUNP + r"\)\.", lambda m: "Uygun olan: %s (%s)." % (m.group(1), FUN[m.group(2)].lower())),
    (r"^Q → " + FUNP + r"\.", lambda m: "%s → %s." % (m.group(1), FUN[m.group(2)].lower())),
    (r"^Im Text fehlt: Q – zum Beispiel: Q", r"Metinde eksik olan: \1 – örneğin: \2"),
    (r"^An (.+?) schreibt man (formell|informell): Q\.", lambda m: "„%s“ kişisine %s yazılır: %s." % (m.group(1), "resmî" if m.group(2) == "formell" else "samimi", m.group(3))),
    (r"^(Formeller|Informeller) Brief → Q\.", lambda m: "%s mektup → %s." % ("Resmî" if m.group(1) == "Formeller" else "Samimi", m.group(2))),
    (r"^Q steht hier mit " + K + r": (.+?)\.$", lambda m: "%s burada %s ister: „%s“." % (m.group(1), CASE[m.group(2)], m.group(3))),
    (r"^Q steht mit " + K + r": (.+?)\.$", lambda m: "%s ifadesi %s ister: „%s“." % (m.group(1), CASE[m.group(2)], m.group(3))),
    (r"^Q steht hier mit " + K + r"$", lambda m: "%s burada %s ister" % (m.group(1), CASE[m.group(2)])),
    (r"^(der|die|das) ([^:\u2060]+): Q$", r"„\1 \2“ anlamı: \3"),
    (r"^(der|die|das) ([^:\u2060]+): ([^\u2060]+?)\.?$", r"„\1 \2“ anlamı: „\3“."),
    (r"^Nur diese(?:r|s)? (.+?) findet (vormittags|nachmittags|abends|am Wochenende) statt\.",
     lambda m: "Yalnızca bu „%s“ %s yapılıyor." % (m.group(1), TIME[m.group(2)])),
])

MODAL = {"Pflicht / Notwendigkeit": "zorunluluk / gereklilik", "Fähigkeit / Möglichkeit": "yetenek / olanak",
         "Erlaubnis oder Verbot (mit nicht)": "izin veya (nicht ile) yasak", "Wunsch / Plan": "istek / plan",
         "Auftrag von einer anderen Person": "başka bir kişiden gelen görev"}
RE[:0] = R([
    (r"^Die Bedeutung ist „(" + "|".join(re.escape(k) for k in MODAL) + r")“: (.+)$", lambda m: "Anlam: %s: „%s“" % (MODAL[m.group(1)], m.group(2))),
    (r"^Q bedeutet: (.+?)\.$", r"\1 anlamı: „\2“."),
    (r"^Die feste Verbindung heißt Q \(= (.+?)\)\.$", r"Sabit kalıp: \1 (= „\2“)."),
    (r"^Vergleich mit Q → Komparativ: (\S+?)\.$", r"\1 ile karşılaştırma → Komparativ: „\2“."),
    (r"^Q Das ist ein(?:e)? (.+?)\.$", r"\1 Bu bir „\2“."),
    (r"^Q (Ich .+?)\.$", r"\1 „\2.“"),
    (r"^([^=↔.\u2060]+?) = ([^=↔.\u2060]+?)\.$", r"„\1“ = „\2“."),
    (r"^([^=↔.\u2060]+?) ↔ ([^=↔.\u2060]+?)\.$", r"„\1“ ↔ „\2“ (zıt anlamlı)."),
])

PRAES = {"Einleitung": "giriş", "Gliederung": "plan", "eigene Erfahrung": "kendi deneyimin",
         "Situation im Heimatland": "ülkendeki durum", "Vor- und Nachteile": "artılar ve eksiler", "Schluss": "sonuç"}
PRE = [("„Erlaubnis oder (mit „nicht“) Verbot“", "„Erlaubnis oder Verbot (mit nicht)“"), ("“.“", "“")]
PRE_RE = [(re.compile(r": (Erdgeschoss|Untergeschoss|\d\. Stock)\."), r": „\1“."),
          (re.compile(r"Die Bedeutung ist „(" + "|".join(re.escape(k) for k in MODAL) + r")“: "), lambda m: "Die Bedeutung ist " + MODAL[m.group(1)] + ": ")]
ALLOW = re.compile(r"(?<=\()(?:Einleitung|Gliederung|eigene Erfahrung|Situation im Heimatland|Vor- und Nachteile|Schluss)(?=\))|\b(Präteritum|Perfekt|Partizip II|Partizip|Konjunktiv II|Sie|du|ihr|Futur|Imperativ|sein|haben|werden)\b")
RE[:0] = R([
    (r"^(Sie|du)-Imperativ: (.+)$", None),
    (r"^Sie-Imperativ: Infinitiv \+ Sie: (.+)$", r"Sie hitabıyla emir kipi: mastar + Sie: „\1“"),
    (r"^du-Imperativ: ohne Q und ohne Endung -st: Q", r"du hitabıyla emir kipi: \1 olmadan ve -st eki olmadan: \2"),
    (r"^Q steht (immer |hier )?mit " + K + r": Q", lambda m: "%s %s%s ister: %s" % (m.group(1), {"immer ": "her zaman ", "hier ": "burada ", None: ""}[m.group(2)], CASE[m.group(3)], m.group(4))),
    (r"^Q steht (immer |hier )?mit " + K + r": (.+?)\.?$", lambda m: "%s %s%s ister: „%s“." % (m.group(1), {"immer ": "her zaman ", "hier ": "burada ", None: ""}[m.group(2)], CASE[m.group(3)], m.group(4))),
    (r"^Konjunktiv II: (.+?): Q", r"Konjunktiv II: „\1“: \2"),
    (r"^Richtig: ([^\u2060]+)$", r"Doğrusu: „\1“"),
    (r"^(" + "|".join(re.escape(k) for k in PRAES) + r"): Q\.?$", lambda m: "%s: %s" % (PRAES[m.group(1)].capitalize(), m.group(2))),
    (r"^Q gehört zum Teil „(" + "|".join(re.escape(k) for k in PRAES) + r")“\.", lambda m: "%s cümlesi „%s“ bölümüne aittir (%s)." % (m.group(1), m.group(2), PRAES[m.group(2)])),
    (r"^Im Text steht: Über (.+?) steht im Text: Q$", r"Metinde „\1“ hakkında şu yazıyor: \2"),
    (r"^Im Text steht: ([^\u2060]+?): Q$", r"Metinde şu yazıyor: „\1:“ \2"),
    (r"^Im Nominativ: (.+?)\.$", r"Nominativ halinde: „\1“."),
    (r"^Genitiv: (.+?)\.$", r"Genitiv: „\1“."),
    (r"^Mit Q: ([^→.]+?) → ([^→.]+?)\.$", r"\1 ile: „\2“ → „\3“."),
    (r"^Bei zusammengesetzten Nomen bestimmt das letzte Wort den Artikel: (.+?)\.$", r"Birleşik isimlerde artikeli son kelime belirler: „\1“."),
    (r"^(der|die|das) ([^:\u2060]+): (.+?)\.?$", r"„\1 \2“ anlamı: „\3“."),
])
RE[:] = [r for r in RE if r[1] is not None]
RE += R([(r"^([^→.\u2060]+?) → ([^→.\u2060]+?)\.$", r"„\1“ → „\2“.")])

NOTES = [(a, b) for a, b in [
    ("Das Verb steht am Ende → Nebensatz mit „weil“", "Fiil sonda → „weil“ ile kurulan yan cümle"),
    ("Nach „möchte“ steht der Infinitiv am Ende.", "„möchte“ fiilinden sonra mastar en sona gider."),
    ("Nebensatz, Subjekt „die Heizung“ → 3. Person Singular", "Yan cümle, özne „die Heizung“ → 3. tekil şahıs"),
    ("Konjunktiv II Vergangenheit: hätte … geschafft", "Geçmiş zamanda Konjunktiv II: „hätte … geschafft“"),
    ("Konjunktiv II von „können“ + Infinitiv", "„können“ fiilinin Konjunktiv II biçimi + mastar"),
    ("Infinitiv mit „zu“ nach „Lust haben“", "„Lust haben“ ifadesinden sonra „zu“ ile mastar"),
    ("Modalverb im Konjunktiv II + Infinitiv", "Konjunktiv II halinde modal fiil + mastar"),
    ("anrufen ist trennbar: Ich rufe dich an.", "„anrufen“ ayrılabilen bir fiildir: „Ich rufe dich an.“"),
    ("Sie-Form: Bitte geben Sie …", "Sie hitabı: „Bitte geben Sie …“"),
    ("Sie-Form: Entschuldigen Sie …", "Sie hitabı: „Entschuldigen Sie …“"),
    ("Relativpronomen, Plural, Nominativ", "İlgi zamiri, çoğul, Nominativ"),
    ("Modalverb + Infinitiv ohne „zu“", "Modal fiil + „zu“ olmadan mastar"),
    ("Inhalt einer Mitteilung → dass", "Bir bildirimin içeriği → „dass“"),
    ("indirekte Ja/Nein-Frage → „ob“", "Dolaylı evet/hayır sorusu → „ob“"),
    ("Vergleich: lauter als sonst", "Karşılaştırma: „lauter als sonst“"),
    ("Zukunft → sich freuen auf", "Gelecek → „sich freuen auf“"),
    ("sich interessieren für → dafür", "„sich interessieren für“ → „dafür“"),
    ("höfliche Bitte → Könnten Sie …", "Kibar rica → „Könnten Sie …“"),
    ("höfliche Bitte: würde + Infinitiv", "Kibar rica: „würde“ + mastar"),
    ("prädikatives Adjektiv ohne Endung", "Fiilden sonra gelen sıfat ek almaz"),
    ("in + Dativ, „Klasse“ ist feminin", "„in“ + Dativ, „Klasse“ ismi dişildir"),
    ("„in“ + Dativ: in meiner Wohnung", "„in“ + Dativ: „in meiner Wohnung“"),
    ("Futur: ich werde + Infinitiv", "Gelecek zaman: „ich werde“ + mastar"),
    ("„Monat“ ist maskulin → letzten Monat", "„Monat“ ismi erildir → „letzten Monat“"),
    ("eine Anzeige für + Akkusativ", "„eine Anzeige für“ + Akkusativ"),
    ("sich bedanken für + Akkusativ", "„sich bedanken für“ + Akkusativ"),
    ("Perfekt: haben + Partizip II", "Perfekt: „haben“ + Partizip II"),
    ("ab + Uhrzeit = von … an", "„ab“ + saat = o saatten itibaren"),
    ("bei + dem = beim Arzt", "„bei“ + „dem“ = „beim Arzt“"),
    ("Grund + Verb am Ende", "Sebep + fiil sonda"),
    ("Nebensatz, Verb am Ende", "Yan cümle, fiil sonda"),
    ("Modalverb + Infinitiv", "Modal fiil + mastar"),
    ("Vergleich → Komparativ", "Karşılaştırma → Komparativ"),
    ("danke für + Akkusativ", "„danke für“ + Akkusativ"),
    ("etwas = ein kleines Geschenk", "„etwas“ = „ein kleines Geschenk“"),
    ("Frage nach der Art → wie", "Nasıl olduğunu sorma → „wie“"),
    ("Sie-Form, Präsens", "Sie hitabı, şimdiki zaman"),
    ("Inhalt → dass", "İçerik → „dass“"),
    ("Bedingung → wenn", "Koşul → „wenn“"),
    ("Gegensatz → obwohl", "Zıtlık → „obwohl“"),
    ("Grund → weil", "Sebep → „weil“"),
    ("Preis → wie viel", "Fiyat → „wie viel“"),
    ("Uhrzeit → „um“", "Saat → „um“"),
    ("Uhrzeit → um", "Saat → „um“"),
    ("Verb am Ende → weil", "Fiil sonda → „weil“"),
    ("Zukunft → morgen", "Gelecek → „morgen“"),
    ("gern = mit Freude", "„gern“ = „mit Freude“"),
    ("bei + dem → beim", "„bei“ + „dem“ → „beim“"),
    ("besuchen → Perfekt mit „haben“", "„besuchen“ → Perfekt „haben“ ile"),
    ("helfen → Perfekt mit „haben“", "„helfen“ → Perfekt „haben“ ile"),
    ("umziehen → Perfekt mit „sein“", "„umziehen“ → Perfekt „sein“ ile"),
    ("Perfekt von ankommen", "„ankommen“ fiilinin Perfekt biçimi"),
    ("Perfekt von bekommen", "„bekommen“ fiilinin Perfekt biçimi"),
    ("mitbringen ist trennbar", "„mitbringen“ ayrılabilen bir fiildir"),
    ("Adverb: besonders", "Zarf: „besonders“"),
    ("„die Kurse“ ist Plural", "„die Kurse“ çoğuldur"),
    ("„ich“ + Modalverb", "„ich“ + modal fiil"),
    ("„ich“ + bitte", "„ich“ + „bitte“"),
    ("„in der nächsten Woche“", "„in der nächsten Woche“"),
    ("„würde“ + Infinitiv", "„würde“ + mastar"),
    ("im dritten Stock", "„im dritten Stock“"),
    ("Vielen Dank", "„Vielen Dank“"),
    ("am Ende", "„am Ende“ = sonunda"),
]]

RQ = R([
    (r"Was passt in Lücke \((\d+)\)\?", r"(\1) numaralı boşluğa ne gelir?"),
    (r"Was passt in die Lücke\?", r"Boşluğa ne gelir?"),
    (r"Welche Wörter passen in die Lücken\?", r"Boşluklara hangi kelimeler gelir?"),
    (r"Welche Anzeige passt\?", r"Hangi ilan uyar?"),
    (r"Was steht im Text\?", r"Metinde ne yazıyor?"),
    (r"Was steht <b>nicht</b> im Text\?", r"Metinde ne <b>yazmıyor</b>?"),
    (r"Was steht nicht im Text\?", r"Metinde ne yazmıyor?"),
    (r"Welches Wort passt nicht zu den anderen\?", r"Hangi kelime diğerlerine uymaz?"),
    (r"Zu welchem Thema passt das Wort (<b>.+?</b>)\?", r"\1 kelimesi hangi konuya aittir?"),
    (r"Zu welchem Teil einer Präsentation passt der Satz (<b>.+?</b>)\?", r"\1 cümlesi bir sunumun hangi bölümüne uyar?"),
    (r"Welcher Satz passt zum Teil <b>(.+?)</b>\?", lambda m: "Hangi cümle <b>%s</b> (%s) bölümüne uyar?" % (m.group(1), PRAES.get(m.group(1), m.group(1)))),
    (r"Was meint ([A-Z][a-z]+) zu[mr]? [^?]+\?", r"\1 bu konuda ne düşünüyor?"),
    (r"Welches Argument nennt ([A-Z][a-z]+)\?", r"\1 hangi gerekçeyi söylüyor?"),
    (r"Wer ist dagegen\?", r"Kim aleyhte?"),
    (r"Wer ist dafür\?", r"Kim lehte?"),
    (r"Wozu benutzt man diesen Satz\?", r"Bu cümle ne için kullanılır?"),
    (r"Was sagen oder schreiben Sie\?", r"Ne söylersin veya yazarsın?"),
    (r"Was antworten Sie\?", r"Ne cevap verirsin?"),
    (r"Welcher Satz ist richtig\?", r"Hangi cümle doğrudur?"),
    (r"Welcher Satz passt\?", r"Hangi cümle uyar?"),
    (r"Welcher Gruß passt am Ende\?", r"Sona hangi kapanış uyar?"),
    (r"Welcher Satz passt in einen <b>formellen</b> Brief\?", r"Hangi cümle <b>resmî</b> bir mektuba uyar?"),
    (r"Welcher Satz passt in eine <b>informelle</b> E-Mail an (.+?)\?", r"„\1“ kişisine yazılan <b>samimi</b> bir e-postaya hangi cümle uyar?"),
    (r"Welche Anrede passt\?", r"Hangi hitap uyar?"),
    (r"Welcher Inhaltspunkt fehlt noch\?", r"Hangi içerik maddesi hâlâ eksik?"),
    (r"^Aufgabe:", r"Görev:"),
    (r"Wohin gehen Sie\?", r"Nereye gidersin?"),
    (r"In welchen Raum gehen Sie\?", r"Hangi odaya gidersin?"),
    (r"Ergänzen Sie das Perfekt:", r"Perfekt ile tamamla:"),
    (r"Ergänzen Sie das Präteritum:", r"Präteritum ile tamamla:"),
    (r"Ergänzen Sie das Passiv:", r"Edilgen yapı ile tamamla:"),
    (r"Ergänzen Sie den Genitiv \(Besitzer: ", r"Genitiv ile tamamla (sahibi: "),
    (r"Ergänzen Sie den Konjunktiv II \((Bedingung|Wunsch|Folge|Vergangenheit|Bitte|Rat|Pflicht)\):",
     lambda m: "Konjunktiv II ile tamamla (%s):" % {"Bedingung": "koşul", "Wunsch": "dilek", "Folge": "sonuç", "Vergangenheit": "geçmiş", "Bitte": "kibar rica", "Rat": "tavsiye", "Pflicht": "görev"}[m.group(1)]),
    (r"Welches Partizip passt\?", r"Hangi Partizip II biçimi uyar?"),
    (r"Welches Relativpronomen passt\?", r"Hangi ilgi zamiri uyar?"),
    (r"Welches Reflexivpronomen passt\?", r"Hangi dönüşlü zamir uyar?"),
    (r"Welches Modalverb passt\?", r"Hangi modal fiil uyar?"),
    (r"Welches Fragewort passt\?", r"Hangi soru kelimesi uyar?"),
    (r"Welche Präposition passt\?", r"Hangi edat uyar?"),
    (r"Welcher Artikel passt\?", r"Hangi artikel uyar?"),
    (r"Welche Endung ist richtig\?", r"Hangi ek doğrudur?"),
    (r"Welche Form passt\?", r"Hangi biçim uyar?"),
    (r"Welches Verb passt\?", r"Hangi fiil uyar?"),
    (r"Welches Wort hat \(fast\) die gleiche Bedeutung wie (<b>.+?</b>)\?", r"Hangi kelime \1 ile (neredeyse) aynı anlama gelir?"),
    (r"Welches Wort passt\?", r"Hangi kelime uyar?"),
    (r"Was passt\?", r"Ne uyar?"),
])
for i, (p_, r_) in enumerate(RQ):
    RQ[i] = (re.compile(p_.pattern.replace("^", "(?:^|(?<=\\u2060)|(?<=> ))", 1) if p_.pattern.startswith("^") else p_.pattern), r_)
QLEFT = re.compile(r"gleiche Bedeutung|Was passt|passt\?|Ergänzen Sie|ist richtig\?|Welche[rs]? [A-ZÄÖÜ]\w+ (passt|ist)|Wer ist dafür|Wer ist dagegen|Was meint|Wozu |antworten Sie")
CH = {"Anzeige A": "A ilanı", "Anzeige B": "B ilanı", "Anzeige C": "C ilanı", "Anzeige D": "D ilanı", "Keine Anzeige passt.": "Hiçbir ilan uymuyor.",
      "niemand": "hiç kimse", "Er ist dafür.": "Lehte.", "Er ist dagegen.": "Aleyhte.", "Er ist noch unentschieden.": "Henüz karar vermedi.",
      "Er sieht Vor- und Nachteile.": "Artıları ve eksileri görüyor.", "Sie ist dafür.": "Lehte.", "Sie ist dagegen.": "Aleyhte.",
      "Sie ist noch unentschieden.": "Henüz karar vermedi.", "Sie sieht Vor- und Nachteile.": "Artıları ve eksileri görüyor."}
CH.update(FUN)
CH.update({k: "%s (%s)" % (v, k) for k, v in TOPIC.items()})
CH.update({k: "%s (%s)" % (v, k) for k, v in PRAES.items()})


def choice(x):
    return CH.get(x, x)


ART = {"bestimmter": "belirli", "unbestimmter": "belirsiz"}
RE[:0] = R([
    (r"^Am " + D_ + r": (.+?) Uhr\.$", lambda m: "%s: saat %s." % (DAY[m.group(1)].capitalize(), m.group(2))),
    (r"^(bestimmter|unbestimmter) Artikel, " + K + ", " + G + r": Q\.$",
     lambda m: "%s artikel, %s, %s: %s." % (ART[m.group(1)].capitalize(), CASE[m.group(2)], GR[m.group(3)], m.group(4))),
    (r"^Gleiches Subjekt in beiden Teilen → Q\.$", r"İki kısımda da aynı özne → \1."),
    (r"^Verschiedene Subjekte → Q \+ Nebensatz\.$", r"Farklı özneler → \1 + yan cümle."),
    (r"^Q / Q zeigt Gleichheit\.$", r"\1 / \2 iki şeyin aynı olduğunu gösterir."),
    (r"^Die Bedeutung ist (" + "|".join(re.escape(v) for v in MODAL.values()) + r"): (.+)$", r"Anlam: \1: „\2“"),
])

# "„X“ → Perfekt: …" before the general "Q → …" rule
RE[:0] = R([(r"^Q → Perfekt: (.+?)\.$", r"\1 → Perfekt: „\2“.")])
