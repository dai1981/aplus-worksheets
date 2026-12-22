# -*- coding: utf-8 -*-
"""Indonesian pack for de_b1_xl: frame rules for instructions (RQ), explanations (RE) and meta choices (CH).
In a pattern, Q is a quoted German part („…“, a text or a table) and stays as it is; W is unquoted German.
An Indonesian noun comes before a German word (kata kerja „helfen“, konjungsi „weil“). The reader is "kamu".
Never write "Uhr" (write "pukul 18.00")."""
import re

T = r"(\u2060\d+\u2060)"


def R(rows):
    out = []
    for p, r in rows:
        p = re.sub(r"(?<![A-Za-zÄÖÜäöüß])Q(?![A-Za-zäöüß])", lambda m: T, p)
        p = re.sub(r"(?<![A-Za-zÄÖÜäöüß])W(?![A-Za-zäöüß])", lambda m: r"([^.;:→\u2060]+?)", p)
        out.append((re.compile(p), r))
    return out


GR = {"maskulin": "maskulin", "feminin": "feminin", "neutral": "netral", "Plural": "jamak"}
CASE = {"Nominativ": "Nominativ", "Akkusativ": "Akkusativ", "Dativ": "Dativ", "Genitiv": "Genitiv"}
TOPIC = {"Gesundheit": "kesehatan", "Arbeit": "pekerjaan", "Einkaufen": "belanja", "Verkehr": "transportasi", "Freizeit": "waktu luang",
         "Ämter und Behörden": "instansi", "Schule und Kita": "sekolah dan TK", "Wohnen": "tempat tinggal"}
DAY = {"Montag": "Senin", "Dienstag": "Selasa", "Mittwoch": "Rabu", "Donnerstag": "Kamis", "Freitag": "Jumat",
       "Samstag": "Sabtu", "Sonntag": "Minggu"}
DAYN = {k: "pada hari " + v for k, v in DAY.items()}
G = "(maskulin|feminin|neutral|Plural)"
K = "(Nominativ|Akkusativ|Dativ|Genitiv)"
TOP = "(Gesundheit|Arbeit|Einkaufen|Verkehr|Freizeit|Ämter und Behörden|Schule und Kita|Wohnen)"
D_ = "(Montag|Dienstag|Mittwoch|Donnerstag|Freitag|Samstag|Sonntag)"


def cap(s):
    return s[:1].upper() + s[1:]


RE = R([
    # ---- reading
    (r"^Im Text steht nicht Q, sondern: Q", r"Di teks tidak tertulis \1, tetapi: \2"),
    (r"Im Text steht nicht Q, sondern: (.+)$", r"Di teks tidak tertulis \1, tetapi: „\2“"),
    (r"Im Text steht: Q$", r"Di teks tertulis: \1"),
    (r"Im Text steht: (.+)$", r"Di teks tertulis: „\1“"),
    (r"^Richtig ist: Q", r"Jawaban yang benar: \1"),
    (r"^Richtig ist: (.+)$", r"Jawaban yang benar: „\1“"),
    (r"^Richtig: Q\.? ?", r"Jawaban yang benar: \1. "),
    (r"^Nur Anzeige ([A-E]) passt zu allen Wünschen\.", r"Hanya iklan \1 yang cocok dengan semua keinginan."),
    (r"^Jede Anzeige passt in einem Punkt nicht\.", r"Setiap iklan tidak cocok pada satu hal."),
    (r"\b([A-E]): passt nicht zu Q\.", r"Iklan \1 tidak cocok dengan keinginan ini: \2."),
    (r"^Q Dafür gehen Sie zu Q: (.+?)\.$", r"\1 Untuk itu kamu pergi ke: \2 („\3“)."),
    (r"^Q Das geht in diesem Geschäft: (.+?)\.$", r"\1 Itu bisa di toko ini: „\2“."),
    (r"^Q Dafür ist das (.+?) zuständig: (.+?)\.$", r"\1 Bagian „\2“ yang bertanggung jawab: „\3“."),
    (r"Für diesen Wunsch ist der Bereich Q richtig\.", r"Untuk keinginan ini bagian \1 yang tepat."),
    (r"^Er ist in (.+?)\.$", r"Tempatnya di: „\1“."),
    (r"^Nur diese(?:r|s)? (.+?) ist am " + D_ + r"\.", lambda m: "Hanya „%s“ yang ada %s." % (m.group(1), DAYN[m.group(2)])),
    (r"^Am " + D_ + r" steht Q\.", lambda m: "%s tertulis: %s." % (cap(DAYN[m.group(1)]), m.group(2))),
    (r"^Am " + D_ + r" ist bis (\d+) Uhr geöffnet\.", lambda m: "%s buka sampai pukul %s.00." % (cap(DAYN[m.group(1)]), m.group(2))),
    (r"^Am " + D_ + r" ist bis (\d+):(\d+) Uhr geöffnet\.", lambda m: "%s buka sampai pukul %s.%s." % (cap(DAYN[m.group(1)]), m.group(2), m.group(3))),
    # ---- opinions
    (r"^([A-Z][a-z]+) ist klar dafür\.", r"\1 jelas setuju."),
    (r"^([A-Z][a-z]+) ist klar dagegen\.", r"\1 jelas tidak setuju."),
    (r"^([A-Z][a-z]+) ist dafür\.", r"\1 setuju."),
    (r"^([A-Z][a-z]+) ist dagegen\.", r"\1 tidak setuju."),
    (r"^([A-Z][a-z]+) nennt einen Vorteil und einen Nachteil und entscheidet sich nicht\.", r"\1 menyebut satu kelebihan dan satu kekurangan dan tidak memutuskan."),
    (r"^([A-Z][a-z]+) sagt, dass (?:er|sie) sich noch nicht entschieden hat\.", r"\1 mengatakan belum memutuskan."),
    (r"^([A-Z][a-z]+) schreibt: Q", r"\1 menulis: \2"),
    (r"^Gegenargumente sind für (?:ihn|sie) nicht so wichtig\.", r"Alasan yang menentang tidak terlalu penting bagi orang ini."),
    (r"^Die Argumente dafür überzeugen (?:ihn|sie) nicht\.", r"Alasan yang mendukung tidak meyakinkan orang ini."),
    (r"^Keine der drei Personen ist klar dagegen\.", r"Tidak ada dari ketiga orang itu yang jelas tidak setuju."),
    (r"^Keine der drei Personen ist klar dafür\.", r"Tidak ada dari ketiga orang itu yang jelas setuju."),
    # ---- speaking and writing
    (r"^Passende Antwort: Q", r"Jawaban yang cocok: \1"),
    (r"^Passend: Q \((.+?)\)\.", r"Yang cocok: \1 („\2“)."),
    (r"^Q → (.+?)\.$", r"\1 → „\2“."),
    (r"^Formell: Q \(Sie-Form, höflich, ohne Umgangssprache\)\.", r"Resmi: \1 (bentuk Sie, sopan, tanpa bahasa sehari-hari)."),
    (r"^Q gehört zum Teil Q\.", r"Kalimat \1 termasuk bagian \2."),
    (r"^Die Antwort Q passt zu Q\.", r"Jawaban \1 cocok dengan: \2."),
    # ---- vocabulary
    (r"^Q, Q und Q gehören zum Thema " + TOP + r"\.", lambda m: "Kata %s, %s dan %s termasuk tema „%s“." % (m.group(1), m.group(2), m.group(3), TOPIC[m.group(4)])),
    (r"^Q gehört zum Thema " + TOP + r"\.", lambda m: "Kata %s termasuk tema „%s“." % (m.group(1), TOPIC[m.group(2)])),
    (r"^Q \(= (.+?)\)\.", r"\1 (= „\2“)."),
    (r"^Die feste Verbindung ist Q\.", r"Gabungan tetapnya: \1."),
    # ---- grammar
    (r"^Das Partizip II von Q ist Q\.", r"Partizip II dari kata kerja \1: \2."),
    (r"^Q bildet das Perfekt mit Q: (.+)$", r"Kata kerja \1 membentuk Perfekt dengan kata kerja bantu \2: „\3“"),
    (r"^Präteritum von Q: (.+?)\.$", r"Präteritum dari kata kerja \1: „\2“."),
    (r"^Das Präteritum von Q in der (\d)\. Person heißt (.+?)\.", r"Präteritum dari kata kerja \1 untuk orang ke-\2: „\3“."),
    (r"^Die Bedeutung ist Q: (.+)$", r"Artinya: \1: „\2“"),
    (r"^Im Hauptsatz steht das Verb an Position (\d)\.", r"Dalam kalimat utama, kata kerja yang dikonjugasi ada di posisi \1."),
    (r"^Steht Q am Anfang, kommt das Subjekt nach dem Verb; das Präfix Q steht am Ende\.", r"Jika \1 ada di awal, subjek datang setelah kata kerja; awalan \2 pindah ke akhir."),
    (r"^Steht Q am Anfang, kommt das Subjekt nach dem Verb\.", r"Jika \1 ada di awal, subjek datang setelah kata kerja."),
    (r"^Im Nebensatz nach Q steht das konjugierte Verb am Ende: (.+)$", r"Dalam anak kalimat dengan \1, kata kerja yang dikonjugasi ada di akhir: „\2“"),
    (r"^Q nennt einen Grund; das Verb steht am Ende des Nebensatzes\.", r"Kata \1 menyatakan alasan; kata kerja pindah ke akhir anak kalimat."),
    (r"^Q nennt einen Grund; danach kommt die normale Wortstellung \(Subjekt – Verb\)\.", r"Kata \1 menyatakan alasan; sesudahnya urutan biasa (subjek – kata kerja)."),
    (r"^Q nennt eine Folge; danach steht zuerst das Verb\.", r"Kata \1 menyatakan akibat; tepat sesudahnya datang kata kerja."),
    (r"^Q zeigt einen Gegensatz; danach kommt die normale Wortstellung\.", r"Kata \1 menyatakan pertentangan; sesudahnya urutan biasa."),
    (r"^Q zeigt einen Gegensatz; danach steht zuerst das Verb\.", r"Kata \1 menyatakan pertentangan; tepat sesudahnya datang kata kerja."),
    (r"^Q nennt einen Gegengrund; das Verb steht am Ende\.", r"Kata \1 menyatakan pengakuan (meskipun); kata kerja pindah ke akhir."),
    (r"^Das Bezugswort ist Q \(" + G + r"\)\.", lambda m: "Kata yang dirujuk: %s (%s)." % (m.group(1), GR[m.group(2)])),
    (r"^Subjekt im Relativsatz → Nominativ: (\w+)\.", r"Subjek kalimat relatif → Nominativ: „\1“."),
    (r"^Akkusativ-Objekt im Relativsatz: (\w+)\.", r"Objek dalam kasus Akkusativ di kalimat relatif: „\1“."),
    (r"^Präposition Q \+ " + K + r": (\w+)\.", lambda m: "Kata depan %s + %s: „%s“." % (m.group(1), CASE[m.group(2)], m.group(3))),
    (r"^Dativ \(helfen, schreiben, geben, danken …\): (\w+)\.", r"Dativ (helfen, schreiben, geben, danken …): „\1“."),
    (r"^Besitz → Genitiv \(dessen/deren\): (\w+)\.", r"Kepemilikan → Genitiv (dessen/deren): „\1“."),
    (r"^Q hat ein Akkusativ-Objekt\.", r"Kata kerja \1 punya objek dalam kasus Akkusativ."),
    (r"^Q gehört zur n-Deklination: im Akkusativ und Dativ Q\.", r"Kata benda \1 termasuk deklinasi lemah (-n): dalam Akkusativ dan Dativ \2."),
    (r"^Nach Q steht der Infinitiv mit Q \(bei trennbaren Verben zwischen Präfix und Verb\)\.", r"Setelah \1 datang infinitif dengan \2 (pada kata kerja terpisah di antara awalan dan kata kerja)."),
    (r"^Nach Q steht der Infinitiv mit Q\.", r"Setelah \1 datang infinitif dengan \2."),
    (r"^Nach Modalverben \(und Q\) steht der Infinitiv ohne Q\.", r"Setelah kata kerja modal (dan setelah \1) datang infinitif tanpa \2."),
    (r"^Nach Q steht der Infinitiv am Ende\.", r"Setelah kata kerja \1, infinitif pindah ke akhir."),
    (r"^Passiv mit Modalverb: Modalverb \+ Partizip II \+ Q\.", r"Pasif dengan kata kerja modal: kata kerja modal + Partizip II + \1."),
    (r"^Passiv Präteritum: (wurde|wurden) \+ Partizip II\.", r"Pasif dalam Präteritum: „\1“ + Partizip II."),
    (r"^Passiv Präsens: (wird|werden) \+ Partizip II\.", r"Pasif dalam bentuk kini: „\1“ + Partizip II."),
    (r"^Passiv Perfekt: sein \+ Partizip II \+ Q \(nicht Q\)\.", r"Pasif dalam Perfekt: sein + Partizip II + \1 (bukan \2)."),
    (r"^Q ist " + G + r" → (\w+)\.", lambda m: "Kata benda %s itu %s → „%s“." % (m.group(1), GR[m.group(2)], m.group(3))),
    (r"^Q ist " + G + r": (.+?)\.$", lambda m: "Kata benda %s itu %s: „%s“." % (m.group(1), GR[m.group(2)], m.group(3))),
    (r"^Q ist " + G + r" → (.+?)$", lambda m: "Kata benda %s itu %s → „%s“" % (m.group(1), GR[m.group(2)], m.group(3))),
    (r"^Q steht mit Dativ: (.+?)\.", r"\1 memakai kasus Dativ: „\2“."),
    (r"^Reflexivpronomen im Akkusativ: (\w+)\.", r"Kata ganti refleksif dalam kasus Akkusativ: „\1“."),
    (r"^Reflexivpronomen im Dativ \(es gibt schon ein Akkusativ-Objekt\): (\w+)\.", r"Kata ganti refleksif dalam kasus Dativ, karena sudah ada objek dalam kasus Akkusativ: „\1“."),
    (r"^Frage nach einer Sache mit Q → Q\.", r"Pertanyaan tentang benda dengan kata depan \1 → \2."),
    (r"^Nach dem Komparativ steht Q\.", r"Setelah komparatif (Komparativ) kamu memakai \1."),
    (r"^Q verweist auf den dass-Satz → Q\.", r"Kata \1 merujuk ke kalimat dengan „dass“ → \2."),
    (r"^Das Verb steht am Ende → Nebensatz mit Q\.", r"Kata kerja ada di akhir → anak kalimat dengan \1."),
    (r"^Konjunktiv II von Q \+ Infinitiv", r"Konjunktiv II dari kata kerja \1 + infinitif"),
    (r"^Q → Perfekt: (.+?)\.$", r"\1 → Perfekt: „\2“."),
    (r"^Q → Perfekt mit Q", r"\1 → Perfekt dengan \2"),
    (r"^(\w+) → Perfekt mit Q", r"„\1“ → Perfekt dengan \2"),
    (r"^Perfekt von (\w+)", r"Perfekt dari kata kerja „\1“"),
    (r"^(\w+) ist trennbar: (.+)$", r"„\1“ adalah kata kerja terpisah: „\2“"),
    (r"^(\w+) ist trennbar", r"„\1“ adalah kata kerja terpisah"),
    (r"^Q ist Plural", r"\1 berbentuk jamak"),
])

FUN = {"Sie laden jemanden ein": "Kamu mengundang seseorang", "Sie nehmen eine Einladung an": "Kamu menerima undangan",
       "Sie sagen eine Einladung ab": "Kamu menolak undangan", "Sie entschuldigen sich": "Kamu minta maaf",
       "Sie bitten jemanden um etwas": "Kamu meminta sesuatu kepada seseorang", "Sie beschweren sich": "Kamu mengeluh",
       "Sie möchten einen Termin verschieben": "Kamu ingin memindahkan janji", "Sie machen einen Vorschlag": "Kamu memberi usul",
       "Sie sind derselben Meinung": "Kamu setuju", "Sie sind anderer Meinung": "Kamu tidak setuju", "Sie sagen Ihre Meinung": "Kamu menyampaikan pendapat",
       "Sie haben etwas nicht verstanden": "Kamu tidak mengerti sesuatu", "Sie bedanken sich": "Kamu berterima kasih",
       "Sie gratulieren": "Kamu mengucapkan selamat", "Sie möchten Informationen": "Kamu ingin informasi"}
FUNP = "(" + "|".join(sorted(FUN, key=len, reverse=True)) + ")"
TIME = {"vormittags": "pada pagi hari", "nachmittags": "pada sore hari", "abends": "pada malam hari", "am Wochenende": "pada akhir pekan"}
RE[:0] = R([
    (r"^Passend: Q \(" + FUNP + r"\)\.", lambda m: "Yang cocok: %s (%s)." % (m.group(1), FUN[m.group(2)].lower())),
    (r"^Q → " + FUNP + r"\.", lambda m: "%s → %s." % (m.group(1), FUN[m.group(2)].lower())),
    (r"^Im Text fehlt: Q – zum Beispiel: Q", r"Di teks belum ada: \1 – misalnya: \2"),
    (r"^An (.+?) schreibt man (formell|informell): Q\.", lambda m: "Kepada „%s“ kamu menulis secara %s: %s." % (m.group(1), "resmi" if m.group(2) == "formell" else "tidak resmi", m.group(3))),
    (r"^(Formeller|Informeller) Brief → Q\.", lambda m: "%s → %s." % ("Surat resmi" if m.group(1) == "Formeller" else "Surat tidak resmi", m.group(2))),
    (r"^Q steht hier mit " + K + r": (.+?)\.$", lambda m: "%s di sini memakai kasus %s: „%s“." % (m.group(1), CASE[m.group(2)], m.group(3))),
    (r"^Q steht mit " + K + r": (.+?)\.$", lambda m: "%s memakai kasus %s: „%s“." % (m.group(1), CASE[m.group(2)], m.group(3))),
    (r"^Q steht hier mit " + K + r"$", lambda m: "%s di sini memakai kasus %s" % (m.group(1), CASE[m.group(2)])),
    (r"^(der|die|das) ([^:\u2060]+): Q$", r"„\1 \2“ artinya: \3"),
    (r"^(der|die|das) ([^:\u2060]+): ([^\u2060]+?)\.?$", r"„\1 \2“ artinya: „\3“."),
    (r"^Nur diese(?:r|s)? (.+?) findet (vormittags|nachmittags|abends|am Wochenende) statt\.",
     lambda m: "Hanya „%s“ yang diadakan %s." % (m.group(1), TIME[m.group(2)])),
])

MODAL = {"Pflicht / Notwendigkeit": "kewajiban / keharusan", "Fähigkeit / Möglichkeit": "kemampuan / kemungkinan",
         "Erlaubnis oder Verbot (mit nicht)": "izin atau (dengan „nicht“) larangan", "Wunsch / Plan": "keinginan / rencana",
         "Auftrag von einer anderen Person": "tugas dari orang lain"}
RE[:0] = R([
    (r"^Die Bedeutung ist „(" + "|".join(re.escape(k) for k in MODAL) + r")“: (.+)$", lambda m: "Artinya: %s: „%s“" % (MODAL[m.group(1)], m.group(2))),
    (r"^Q bedeutet: (.+?)\.$", r"\1 artinya: „\2“."),
    (r"^Die feste Verbindung heißt Q \(= (.+?)\)\.$", r"Gabungan tetapnya: \1 (= „\2“)."),
    (r"^Vergleich mit Q → Komparativ: (\S+?)\.$", r"Perbandingan dengan \1 → Komparativ: „\2“."),
    (r"^Q Das ist ein(?:e)? (.+?)\.$", r"\1 Ini tentang „\2“."),
    (r"^Q (Ich .+?)\.$", r"\1 „\2.“"),
    (r"^([^=↔.\u2060]+?) = ([^=↔.\u2060]+?)\.$", r"„\1“ = „\2“."),
    (r"^([^=↔.\u2060]+?) ↔ ([^=↔.\u2060]+?)\.$", r"„\1“ ↔ „\2“ (lawan kata)."),
])

PRAES = {"Einleitung": "pendahuluan", "Gliederung": "susunan", "eigene Erfahrung": "pengalaman sendiri",
         "Situation im Heimatland": "situasi di negaramu", "Vor- und Nachteile": "kelebihan dan kekurangan", "Schluss": "penutup"}
PRE = [("„Erlaubnis oder (mit „nicht“) Verbot“", "„Erlaubnis oder Verbot (mit nicht)“"), ("“.“", "“")]
PRE_RE = [(re.compile(r": (Erdgeschoss|Untergeschoss|\d\. Stock)\."), r": „\1“."),
          (re.compile(r"Die Bedeutung ist „(" + "|".join(re.escape(k) for k in MODAL) + r")“: "), lambda m: "Die Bedeutung ist " + MODAL[m.group(1)] + ": ")]
ALLOW = re.compile(r"(?<=\()(?:Einleitung|Gliederung|eigene Erfahrung|Situation im Heimatland|Vor- und Nachteile|Schluss)(?=\))|"
                   r"\b(Präteritum|Perfekt|Partizip II|Partizip|Konjunktiv II|Sie|du|ihr|Futur|Imperativ|sein|haben|werden)\b")
KONJ = {"Bedingung": "syarat", "Wunsch": "keinginan", "Folge": "akibat", "Vergangenheit": "masa lampau", "Bitte": "permintaan sopan", "Rat": "saran", "Pflicht": "kewajiban"}
RE[:0] = R([
    (r"^(Sie|du)-Imperativ: (.+)$", None),
    (r"^Sie-Imperativ: Infinitiv \+ Sie: (.+)$", r"Bentuk perintah dengan Sie: infinitif + Sie: „\1“"),
    (r"^du-Imperativ: ohne Q und ohne Endung -st: Q", r"Bentuk perintah dengan du: tanpa \1 dan tanpa akhiran -st: \2"),
    (r"^Q steht (immer |hier )?mit " + K + r": Q", lambda m: "%s %smemakai kasus %s: %s" % (m.group(1), {"immer ": "selalu ", "hier ": "di sini ", None: ""}[m.group(2)], CASE[m.group(3)], m.group(4))),
    (r"^Q steht (immer |hier )?mit " + K + r": (.+?)\.?$", lambda m: "%s %smemakai kasus %s: „%s“." % (m.group(1), {"immer ": "selalu ", "hier ": "di sini ", None: ""}[m.group(2)], CASE[m.group(3)], m.group(4))),
    (r"^Konjunktiv II: (.+?): Q", r"Konjunktiv II: „\1“: \2"),
    (r"^Richtig: ([^\u2060]+)$", r"Jawaban yang benar: „\1“"),
    (r"^(" + "|".join(re.escape(k) for k in PRAES) + r"): Q\.?$", lambda m: "%s: %s" % (cap(PRAES[m.group(1)]), m.group(2))),
    (r"^Q gehört zum Teil „(" + "|".join(re.escape(k) for k in PRAES) + r")“\.", lambda m: "Kalimat %s termasuk bagian „%s“ (%s)." % (m.group(1), m.group(2), PRAES[m.group(2)])),
    (r"^Im Text steht: Über (.+?) steht im Text: Q$", r"Tentang „\1“ di teks tertulis: \2"),
    (r"^Im Text steht: ([^\u2060]+?): Q$", r"Di teks tertulis: „\1:“ \2"),
    (r"^Im Nominativ: (.+?)\.$", r"Dalam kasus Nominativ: „\1“."),
    (r"^Genitiv: (.+?)\.$", r"Genitiv: „\1“."),
    (r"^Mit Q: ([^→.]+?) → ([^→.]+?)\.$", r"Dengan \1: „\2“ → „\3“."),
    (r"^Bei zusammengesetzten Nomen bestimmt das letzte Wort den Artikel: (.+?)\.$", r"Pada kata majemuk, kata terakhir menentukan kata sandangnya: „\1“."),
    (r"^(der|die|das) ([^:\u2060]+): (.+?)\.?$", r"„\1 \2“ artinya: „\3“."),
])
RE[:] = [r for r in RE if r[1] is not None]
RE += R([(r"^([^→.\u2060]+?) → ([^→.\u2060]+?)\.$", r"„\1“ → „\2“.")])

NOTES = [(a, b) for a, b in [
    ("Das Verb steht am Ende → Nebensatz mit „weil“", "Kata kerja ada di akhir → anak kalimat dengan konjungsi „weil“"),
    ("Nach „möchte“ steht der Infinitiv am Ende.", "Setelah kata kerja „möchte“, infinitif pindah ke akhir."),
    ("Nebensatz, Subjekt „die Heizung“ → 3. Person Singular", "Anak kalimat, subjek „die Heizung“ → orang ketiga tunggal"),
    ("Konjunktiv II Vergangenheit: hätte … geschafft", "Konjunktiv II untuk masa lampau: „hätte … geschafft“"),
    ("Konjunktiv II von „können“ + Infinitiv", "Konjunktiv II dari kata kerja „können“ + infinitif"),
    ("Infinitiv mit „zu“ nach „Lust haben“", "Setelah „Lust haben“ datang infinitif dengan „zu“"),
    ("Modalverb im Konjunktiv II + Infinitiv", "Kata kerja modal dalam Konjunktiv II + infinitif"),
    ("anrufen ist trennbar: Ich rufe dich an.", "„anrufen“ adalah kata kerja terpisah: „Ich rufe dich an.“"),
    ("Sie-Form: Bitte geben Sie …", "Bentuk Sie: „Bitte geben Sie …“"),
    ("Sie-Form: Entschuldigen Sie …", "Bentuk Sie: „Entschuldigen Sie …“"),
    ("Relativpronomen, Plural, Nominativ", "Kata ganti relatif, jamak, Nominativ"),
    ("Modalverb + Infinitiv ohne „zu“", "Kata kerja modal + infinitif tanpa „zu“"),
    ("Inhalt einer Mitteilung → dass", "Isi sebuah pesan → „dass“"),
    ("indirekte Ja/Nein-Frage → „ob“", "Pertanyaan ya/tidak yang tidak langsung → „ob“"),
    ("Vergleich: lauter als sonst", "Perbandingan: „lauter als sonst“"),
    ("Zukunft → sich freuen auf", "Masa depan → „sich freuen auf“"),
    ("sich interessieren für → dafür", "„sich interessieren für“ → „dafür“"),
    ("höfliche Bitte → Könnten Sie …", "Permintaan sopan → „Könnten Sie …“"),
    ("höfliche Bitte: würde + Infinitiv", "Permintaan sopan: „würde“ + infinitif"),
    ("prädikatives Adjektiv ohne Endung", "Kata sifat setelah kata kerja (predikatif) tidak mendapat akhiran"),
    ("in + Dativ, „Klasse“ ist feminin", "„in“ + Dativ, kata benda „Klasse“ itu feminin"),
    ("„in“ + Dativ: in meiner Wohnung", "„in“ + Dativ: „in meiner Wohnung“"),
    ("Futur: ich werde + Infinitiv", "Futur: „ich werde“ + infinitif"),
    ("„Monat“ ist maskulin → letzten Monat", "Kata benda „Monat“ itu maskulin → „letzten Monat“"),
    ("eine Anzeige für + Akkusativ", "„eine Anzeige für“ + Akkusativ"),
    ("sich bedanken für + Akkusativ", "„sich bedanken für“ + Akkusativ"),
    ("Perfekt: haben + Partizip II", "Perfekt: „haben“ + Partizip II"),
    ("ab + Uhrzeit = von … an", "„ab“ + jam = mulai jam itu"),
    ("bei + dem = beim Arzt", "„bei“ + „dem“ = „beim Arzt“"),
    ("Grund + Verb am Ende", "Alasan + kata kerja di akhir"),
    ("Nebensatz, Verb am Ende", "Anak kalimat, kata kerja di akhir"),
    ("Modalverb + Infinitiv", "Kata kerja modal + infinitif"),
    ("Vergleich → Komparativ", "Perbandingan → Komparativ"),
    ("danke für + Akkusativ", "„danke für“ + Akkusativ"),
    ("etwas = ein kleines Geschenk", "„etwas“ = „ein kleines Geschenk“"),
    ("Frage nach der Art → wie", "Pertanyaan tentang cara → „wie“"),
    ("Sie-Form, Präsens", "Bentuk Sie, bentuk kini"),
    ("Inhalt → dass", "Isi → „dass“"),
    ("Bedingung → wenn", "Syarat → „wenn“"),
    ("Gegensatz → obwohl", "Pertentangan → „obwohl“"),
    ("Grund → weil", "Alasan → „weil“"),
    ("Preis → wie viel", "Harga → „wie viel“"),
    ("Uhrzeit → „um“", "Jam → „um“"),
    ("Uhrzeit → um", "Jam → „um“"),
    ("Verb am Ende → weil", "Kata kerja di akhir → „weil“"),
    ("Zukunft → morgen", "Masa depan → „morgen“"),
    ("gern = mit Freude", "„gern“ = „mit Freude“"),
    ("bei + dem → beim", "„bei“ + „dem“ → „beim“"),
    ("besuchen → Perfekt mit „haben“", "„besuchen“ → Perfekt dengan „haben“"),
    ("helfen → Perfekt mit „haben“", "„helfen“ → Perfekt dengan „haben“"),
    ("umziehen → Perfekt mit „sein“", "„umziehen“ → Perfekt dengan „sein“"),
    ("Perfekt von ankommen", "Perfekt dari kata kerja „ankommen“"),
    ("Perfekt von bekommen", "Perfekt dari kata kerja „bekommen“"),
    ("mitbringen ist trennbar", "„mitbringen“ adalah kata kerja terpisah"),
    ("Adverb: besonders", "Kata keterangan: „besonders“"),
    ("„die Kurse“ ist Plural", "„die Kurse“ berbentuk jamak"),
    ("„ich“ + Modalverb", "„ich“ + kata kerja modal"),
    ("„ich“ + bitte", "„ich“ + „bitte“"),
    ("„in der nächsten Woche“", "„in der nächsten Woche“"),
    ("„würde“ + Infinitiv", "„würde“ + infinitif"),
    ("im dritten Stock", "„im dritten Stock“"),
    ("Vielen Dank", "„Vielen Dank“"),
    ("am Ende", "„am Ende“ = di akhir"),
]]

RQ = R([
    (r"Was passt in Lücke \((\d+)\)\?", r"Apa yang cocok untuk rumpang (\1)?"),
    (r"Was passt in die Lücke\?", r"Apa yang cocok untuk rumpang ini?"),
    (r"Welche Wörter passen in die Lücken\?", r"Kata-kata mana yang cocok untuk rumpang-rumpang ini?"),
    (r"Welche Anzeige passt\?", r"Iklan mana yang cocok?"),
    (r"Was steht im Text\?", r"Apa yang tertulis di teks?"),
    (r"Was steht <b>nicht</b> im Text\?", r"Apa yang <b>tidak</b> tertulis di teks?"),
    (r"Was steht nicht im Text\?", r"Apa yang tidak tertulis di teks?"),
    (r"Welches Wort passt nicht zu den anderen\?", r"Kata mana yang tidak cocok dengan yang lain?"),
    (r"Zu welchem Thema passt das Wort (<b>.+?</b>)\?", r"Kata \1 termasuk tema apa?"),
    (r"Zu welchem Teil einer Präsentation passt der Satz (<b>.+?</b>)\?", r"Kalimat \1 termasuk bagian presentasi yang mana?"),
    (r"Welcher Satz passt zum Teil <b>(.+?)</b>\?", lambda m: "Kalimat mana yang cocok untuk bagian <b>%s</b> (%s)?" % (m.group(1), PRAES.get(m.group(1), m.group(1)))),
    (r"Was meint ([A-Z][a-z]+) zu[mr]? [^?]+\?", r"Apa pendapat \1 tentang hal itu?"),
    (r"Welches Argument nennt ([A-Z][a-z]+)\?", r"Alasan apa yang disebut \1?"),
    (r"Wer ist dagegen\?", r"Siapa yang tidak setuju?"),
    (r"Wer ist dafür\?", r"Siapa yang setuju?"),
    (r"Wozu benutzt man diesen Satz\?", r"Untuk apa kalimat ini dipakai?"),
    (r"Was sagen oder schreiben Sie\?", r"Apa yang kamu katakan atau tulis?"),
    (r"Was antworten Sie\?", r"Apa jawabanmu?"),
    (r"Welcher Satz ist richtig\?", r"Kalimat mana yang benar?"),
    (r"Welcher Satz passt\?", r"Kalimat mana yang cocok?"),
    (r"Welcher Gruß passt am Ende\?", r"Salam penutup mana yang cocok?"),
    (r"Welcher Satz passt in einen <b>formellen</b> Brief\?", r"Kalimat mana yang cocok untuk surat <b>resmi</b>?"),
    (r"Welcher Satz passt in eine <b>informelle</b> E-Mail an (.+?)\?", r"Kalimat mana yang cocok untuk e-mail <b>tidak resmi</b> kepada „\1“?"),
    (r"Welche Anrede passt\?", r"Salam pembuka mana yang cocok?"),
    (r"Welcher Inhaltspunkt fehlt noch\?", r"Poin isi mana yang masih kurang?"),
    (r"^Aufgabe:", r"Tugas:"),
    (r"Wohin gehen Sie\?", r"Ke mana kamu pergi?"),
    (r"In welchen Raum gehen Sie\?", r"Ke ruangan mana kamu pergi?"),
    (r"Ergänzen Sie das Perfekt:", r"Lengkapi dengan Perfekt:"),
    (r"Ergänzen Sie das Präteritum:", r"Lengkapi dengan Präteritum:"),
    (r"Ergänzen Sie das Passiv:", r"Lengkapi dengan bentuk pasif:"),
    (r"Ergänzen Sie den Genitiv \(Besitzer: ", r"Lengkapi dengan Genitiv (pemilik: "),
    (r"Ergänzen Sie den Konjunktiv II \((Bedingung|Wunsch|Folge|Vergangenheit|Bitte|Rat|Pflicht)\):",
     lambda m: "Lengkapi dengan Konjunktiv II (%s):" % KONJ[m.group(1)]),
    (r"Welches Partizip passt\?", r"Partizip II mana yang cocok?"),
    (r"Welches Relativpronomen passt\?", r"Kata ganti relatif mana yang cocok?"),
    (r"Welches Reflexivpronomen passt\?", r"Kata ganti refleksif mana yang cocok?"),
    (r"Welches Modalverb passt\?", r"Kata kerja modal mana yang cocok?"),
    (r"Welches Fragewort passt\?", r"Kata tanya mana yang cocok?"),
    (r"Welche Präposition passt\?", r"Kata depan mana yang cocok?"),
    (r"Welcher Artikel passt\?", r"Kata sandang mana yang cocok?"),
    (r"Welche Endung ist richtig\?", r"Akhiran mana yang benar?"),
    (r"Welche Form passt\?", r"Bentuk mana yang cocok?"),
    (r"Welches Verb passt\?", r"Kata kerja mana yang cocok?"),
    (r"Welches Wort hat \(fast\) die gleiche Bedeutung wie (<b>.+?</b>)\?", r"Kata mana yang artinya (hampir) sama dengan \1?"),
    (r"Welches Wort passt\?", r"Kata mana yang cocok?"),
    (r"Was passt\?", r"Apa yang cocok?"),
])
for i, (p_, r_) in enumerate(RQ):
    RQ[i] = (re.compile(p_.pattern.replace("^", "(?:^|(?<=\\u2060)|(?<=> ))", 1) if p_.pattern.startswith("^") else p_.pattern), r_)
QLEFT = re.compile(r"gleiche Bedeutung|Was passt|passt\?|Ergänzen Sie|ist richtig\?|Welche[rs]? [A-ZÄÖÜ]\w+ (passt|ist)|Wer ist dafür|Wer ist dagegen|Was meint|Wozu |antworten Sie")
CH = {"Anzeige A": "Iklan A", "Anzeige B": "Iklan B", "Anzeige C": "Iklan C", "Anzeige D": "Iklan D", "Keine Anzeige passt.": "Tidak ada yang cocok.",
      "niemand": "tidak ada", "Er ist dafür.": "Dia setuju.", "Er ist dagegen.": "Dia tidak setuju.", "Er ist noch unentschieden.": "Dia belum memutuskan.",
      "Er sieht Vor- und Nachteile.": "Dia menimbang untung-ruginya.", "Sie ist dafür.": "Dia setuju.", "Sie ist dagegen.": "Dia tidak setuju.",
      "Sie ist noch unentschieden.": "Dia belum memutuskan.", "Sie sieht Vor- und Nachteile.": "Dia menimbang untung-ruginya."}
CH.update(FUN)
CH.update({k: "%s (%s)" % (cap(v), k) for k, v in TOPIC.items()})
CH.update({k: "%s (%s)" % (cap(v), k) for k, v in PRAES.items()})


def choice(x):
    return CH.get(x, x)


ART = {"bestimmter": "Kata sandang tentu", "unbestimmter": "Kata sandang tak tentu"}
RE[:0] = R([
    (r"^Am " + D_ + r": (.+?) Uhr\.$", lambda m: "%s: pukul %s." % (cap(DAYN[m.group(1)]), m.group(2))),
    (r"^(bestimmter|unbestimmter) Artikel, " + K + ", " + G + r": Q\.$",
     lambda m: "%s, %s, %s: %s." % (ART[m.group(1)], CASE[m.group(2)], GR[m.group(3)], m.group(4))),
    (r"^Gleiches Subjekt in beiden Teilen → Q\.$", r"Subjek yang sama di kedua bagian → \1."),
    (r"^Verschiedene Subjekte → Q \+ Nebensatz\.$", r"Subjek berbeda → \1 + anak kalimat."),
    (r"^Q / Q zeigt Gleichheit\.$", r"\1 / \2 menyatakan kesamaan."),
    (r"^Die Bedeutung ist (" + "|".join(re.escape(v) for v in MODAL.values()) + r"): (.+)$", r"Artinya: \1: „\2“"),
])

# "„X“ → Perfekt: …" before the general "Q → …" rule
RE[:0] = R([(r"^Q → Perfekt: (.+?)\.$", r"\1 → Perfekt: „\2“.")])
