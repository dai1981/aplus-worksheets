# -*- coding: utf-8 -*-
"""Vietnamese pack for de_b1_xl: frame rules for instructions (RQ), explanations (RE) and meta choices (CH).
In a pattern, Q is a quoted German part („…“, a text or a table) and stays as it is; W is unquoted German.
A Vietnamese noun comes before a German word (động từ „helfen“, liên từ „weil“). The reader is "bạn".
Never write "Uhr" (write "18 giờ")."""
import re

T = r"(\u2060\d+\u2060)"


def R(rows):
    out = []
    for p, r in rows:
        p = re.sub(r"(?<![A-Za-zÄÖÜäöüß])Q(?![A-Za-zäöüß])", lambda m: T, p)
        p = re.sub(r"(?<![A-Za-zÄÖÜäöüß])W(?![A-Za-zäöüß])", lambda m: r"([^.;:→\u2060]+?)", p)
        out.append((re.compile(p), r))
    return out


GR = {"maskulin": "giống đực", "feminin": "giống cái", "neutral": "giống trung", "Plural": "số nhiều"}
CASE = {"Nominativ": "Nominativ", "Akkusativ": "Akkusativ", "Dativ": "Dativ", "Genitiv": "Genitiv"}
TOPIC = {"Gesundheit": "sức khỏe", "Arbeit": "công việc", "Einkaufen": "mua sắm", "Verkehr": "giao thông", "Freizeit": "giải trí",
         "Ämter und Behörden": "cơ quan nhà nước", "Schule und Kita": "trường học và nhà trẻ", "Wohnen": "nhà ở"}
DAY = {"Montag": "thứ Hai", "Dienstag": "thứ Ba", "Mittwoch": "thứ Tư", "Donnerstag": "thứ Năm", "Freitag": "thứ Sáu",
       "Samstag": "thứ Bảy", "Sonntag": "Chủ nhật"}
DAYN = {k: "vào " + v for k, v in DAY.items()}
G = "(maskulin|feminin|neutral|Plural)"
K = "(Nominativ|Akkusativ|Dativ|Genitiv)"
TOP = "(Gesundheit|Arbeit|Einkaufen|Verkehr|Freizeit|Ämter und Behörden|Schule und Kita|Wohnen)"
D_ = "(Montag|Dienstag|Mittwoch|Donnerstag|Freitag|Samstag|Sonntag)"


def cap(s):
    return s[:1].upper() + s[1:]


RE = R([
    # ---- reading
    (r"^Im Text steht nicht Q, sondern: Q", r"Bài không viết \1 mà viết: \2"),
    (r"Im Text steht nicht Q, sondern: (.+)$", r"Bài không viết \1 mà viết: „\2“"),
    (r"Im Text steht: Q$", r"Trong bài viết: \1"),
    (r"Im Text steht: (.+)$", r"Trong bài viết: „\1“"),
    (r"^Richtig ist: Q", r"Đáp án đúng: \1"),
    (r"^Richtig ist: (.+)$", r"Đáp án đúng: „\1“"),
    (r"^Richtig: Q\.? ?", r"Đáp án đúng: \1. "),
    (r"^Nur Anzeige ([A-E]) passt zu allen Wünschen\.", r"Chỉ quảng cáo \1 khớp với mọi mong muốn."),
    (r"^Jede Anzeige passt in einem Punkt nicht\.", r"Mỗi quảng cáo đều không khớp ở một điểm."),
    (r"\b([A-E]): passt nicht zu Q\.", r"Quảng cáo \1 không khớp với mong muốn này: \2."),
    (r"^Q Dafür gehen Sie zu Q: (.+?)\.$", r"\1 Vì vậy bạn đến: \2 („\3“)."),
    (r"^Q Das geht in diesem Geschäft: (.+?)\.$", r"\1 Cửa hàng này có: „\2“."),
    (r"^Q Dafür ist das (.+?) zuständig: (.+?)\.$", r"\1 Bộ phận phụ trách là „\2“: „\3“."),
    (r"Für diesen Wunsch ist der Bereich Q richtig\.", r"Với mong muốn này, khu \1 là đúng."),
    (r"^Er ist in (.+?)\.$", r"Nằm ở: „\1“."),
    (r"^Nur diese(?:r|s)? (.+?) ist am " + D_ + r"\.", lambda m: "Chỉ có „%s“ %s." % (m.group(1), DAYN[m.group(2)])),
    (r"^Am " + D_ + r" steht Q\.", lambda m: "%s ghi: %s." % (cap(DAYN[m.group(1)]), m.group(2))),
    (r"^Am " + D_ + r" ist bis (\d+) Uhr geöffnet\.", lambda m: "%s mở cửa đến %s giờ." % (cap(DAYN[m.group(1)]), m.group(2))),
    (r"^Am " + D_ + r" ist bis (\d+):(\d+) Uhr geöffnet\.", lambda m: "%s mở cửa đến %s giờ %s." % (cap(DAYN[m.group(1)]), m.group(2), m.group(3))),
    # ---- opinions
    (r"^([A-Z][a-z]+) ist klar dafür\.", r"\1 rõ ràng ủng hộ."),
    (r"^([A-Z][a-z]+) ist klar dagegen\.", r"\1 rõ ràng phản đối."),
    (r"^([A-Z][a-z]+) ist dafür\.", r"\1 ủng hộ."),
    (r"^([A-Z][a-z]+) ist dagegen\.", r"\1 phản đối."),
    (r"^([A-Z][a-z]+) nennt einen Vorteil und einen Nachteil und entscheidet sich nicht\.", r"\1 nêu một ưu điểm và một nhược điểm và không quyết định."),
    (r"^([A-Z][a-z]+) sagt, dass (?:er|sie) sich noch nicht entschieden hat\.", r"\1 nói là chưa quyết định."),
    (r"^([A-Z][a-z]+) schreibt: Q", r"\1 viết: \2"),
    (r"^Gegenargumente sind für (?:ihn|sie) nicht so wichtig\.", r"Với người này, các lý lẽ phản đối không quan trọng lắm."),
    (r"^Die Argumente dafür überzeugen (?:ihn|sie) nicht\.", r"Các lý lẽ ủng hộ không thuyết phục được người này."),
    (r"^Keine der drei Personen ist klar dagegen\.", r"Không ai trong ba người rõ ràng phản đối."),
    (r"^Keine der drei Personen ist klar dafür\.", r"Không ai trong ba người rõ ràng ủng hộ."),
    # ---- speaking and writing
    (r"^Passende Antwort: Q", r"Câu trả lời phù hợp: \1"),
    (r"^Passend: Q \((.+?)\)\.", r"Phù hợp: \1 („\2“)."),
    (r"^Q → (.+?)\.$", r"\1 → „\2“."),
    (r"^Formell: Q \(Sie-Form, höflich, ohne Umgangssprache\)\.", r"Trang trọng: \1 (xưng Sie, lịch sự, không dùng khẩu ngữ)."),
    (r"^Q gehört zum Teil Q\.", r"Câu \1 thuộc phần \2."),
    (r"^Die Antwort Q passt zu Q\.", r"Câu trả lời \1 hợp với: \2."),
    # ---- vocabulary
    (r"^Q, Q und Q gehören zum Thema " + TOP + r"\.", lambda m: "Các từ %s, %s và %s thuộc chủ đề „%s“." % (m.group(1), m.group(2), m.group(3), TOPIC[m.group(4)])),
    (r"^Q gehört zum Thema " + TOP + r"\.", lambda m: "Từ %s thuộc chủ đề „%s“." % (m.group(1), TOPIC[m.group(2)])),
    (r"^Q \(= (.+?)\)\.", r"\1 (= „\2“)."),
    (r"^Die feste Verbindung ist Q\.", r"Cụm từ cố định: \1."),
    # ---- grammar
    (r"^Das Partizip II von Q ist Q\.", r"Partizip II của động từ \1: \2."),
    (r"^Q bildet das Perfekt mit Q: (.+)$", r"Động từ \1 chia Perfekt với trợ động từ \2: „\3“"),
    (r"^Präteritum von Q: (.+?)\.$", r"Präteritum của động từ \1: „\2“."),
    (r"^Das Präteritum von Q in der (\d)\. Person heißt (.+?)\.", r"Präteritum của động từ \1 ở ngôi thứ \2: „\3“."),
    (r"^Die Bedeutung ist Q: (.+)$", r"Nghĩa: \1: „\2“"),
    (r"^Im Hauptsatz steht das Verb an Position (\d)\.", r"Trong câu chính, động từ đã chia đứng ở vị trí \1."),
    (r"^Steht Q am Anfang, kommt das Subjekt nach dem Verb; das Präfix Q steht am Ende\.", r"Khi \1 đứng đầu câu, chủ ngữ đứng sau động từ; tiền tố \2 chuyển xuống cuối."),
    (r"^Steht Q am Anfang, kommt das Subjekt nach dem Verb\.", r"Khi \1 đứng đầu câu, chủ ngữ đứng sau động từ."),
    (r"^Im Nebensatz nach Q steht das konjugierte Verb am Ende: (.+)$", r"Trong mệnh đề phụ với \1, động từ đã chia đứng cuối: „\2“"),
    (r"^Q nennt einen Grund; das Verb steht am Ende des Nebensatzes\.", r"Từ \1 chỉ lý do; động từ chuyển xuống cuối mệnh đề phụ."),
    (r"^Q nennt einen Grund; danach kommt die normale Wortstellung \(Subjekt – Verb\)\.", r"Từ \1 chỉ lý do; sau đó là trật tự bình thường (chủ ngữ – động từ)."),
    (r"^Q nennt eine Folge; danach steht zuerst das Verb\.", r"Từ \1 chỉ kết quả; ngay sau đó là động từ."),
    (r"^Q zeigt einen Gegensatz; danach kommt die normale Wortstellung\.", r"Từ \1 chỉ sự đối lập; sau đó là trật tự bình thường."),
    (r"^Q zeigt einen Gegensatz; danach steht zuerst das Verb\.", r"Từ \1 chỉ sự đối lập; ngay sau đó là động từ."),
    (r"^Q nennt einen Gegengrund; das Verb steht am Ende\.", r"Từ \1 chỉ sự nhượng bộ (mặc dù); động từ chuyển xuống cuối."),
    (r"^Das Bezugswort ist Q \(" + G + r"\)\.", lambda m: "Từ được thay thế: %s (%s)." % (m.group(1), GR[m.group(2)])),
    (r"^Subjekt im Relativsatz → Nominativ: (\w+)\.", r"Chủ ngữ của mệnh đề quan hệ → Nominativ: „\1“."),
    (r"^Akkusativ-Objekt im Relativsatz: (\w+)\.", r"Tân ngữ ở cách Akkusativ trong mệnh đề quan hệ: „\1“."),
    (r"^Präposition Q \+ " + K + r": (\w+)\.", lambda m: "Giới từ %s + %s: „%s“." % (m.group(1), CASE[m.group(2)], m.group(3))),
    (r"^Dativ \(helfen, schreiben, geben, danken …\): (\w+)\.", r"Dativ (helfen, schreiben, geben, danken …): „\1“."),
    (r"^Besitz → Genitiv \(dessen/deren\): (\w+)\.", r"Sở hữu → Genitiv (dessen/deren): „\1“."),
    (r"^Q hat ein Akkusativ-Objekt\.", r"Động từ \1 có tân ngữ ở cách Akkusativ."),
    (r"^Q gehört zur n-Deklination: im Akkusativ und Dativ Q\.", r"Danh từ \1 thuộc biến cách yếu (-n): ở Akkusativ và Dativ là \2."),
    (r"^Nach Q steht der Infinitiv mit Q \(bei trennbaren Verben zwischen Präfix und Verb\)\.", r"Sau \1 là động từ nguyên mẫu có \2 (với động từ tách được thì đặt giữa tiền tố và động từ)."),
    (r"^Nach Q steht der Infinitiv mit Q\.", r"Sau \1 là động từ nguyên mẫu có \2."),
    (r"^Nach Modalverben \(und Q\) steht der Infinitiv ohne Q\.", r"Sau động từ khuyết thiếu (và sau \1) là động từ nguyên mẫu không có \2."),
    (r"^Nach Q steht der Infinitiv am Ende\.", r"Sau động từ \1, động từ nguyên mẫu chuyển xuống cuối."),
    (r"^Passiv mit Modalverb: Modalverb \+ Partizip II \+ Q\.", r"Bị động với động từ khuyết thiếu: động từ khuyết thiếu + Partizip II + \1."),
    (r"^Passiv Präteritum: (wurde|wurden) \+ Partizip II\.", r"Bị động ở Präteritum: „\1“ + Partizip II."),
    (r"^Passiv Präsens: (wird|werden) \+ Partizip II\.", r"Bị động ở thì hiện tại: „\1“ + Partizip II."),
    (r"^Passiv Perfekt: sein \+ Partizip II \+ Q \(nicht Q\)\.", r"Bị động ở Perfekt: sein + Partizip II + \1 (không phải \2)."),
    (r"^Q ist " + G + r" → (\w+)\.", lambda m: "Danh từ %s là %s → „%s“." % (m.group(1), GR[m.group(2)], m.group(3))),
    (r"^Q ist " + G + r": (.+?)\.$", lambda m: "Danh từ %s là %s: „%s“." % (m.group(1), GR[m.group(2)], m.group(3))),
    (r"^Q ist " + G + r" → (.+?)$", lambda m: "Danh từ %s là %s → „%s“" % (m.group(1), GR[m.group(2)], m.group(3))),
    (r"^Q steht mit Dativ: (.+?)\.", r"\1 đi với cách Dativ: „\2“."),
    (r"^Reflexivpronomen im Akkusativ: (\w+)\.", r"Đại từ phản thân ở cách Akkusativ: „\1“."),
    (r"^Reflexivpronomen im Dativ \(es gibt schon ein Akkusativ-Objekt\): (\w+)\.", r"Đại từ phản thân ở cách Dativ, vì đã có tân ngữ ở cách Akkusativ: „\1“."),
    (r"^Frage nach einer Sache mit Q → Q\.", r"Hỏi về đồ vật với giới từ \1 → \2."),
    (r"^Nach dem Komparativ steht Q\.", r"Sau so sánh hơn (Komparativ) bạn dùng \1."),
    (r"^Q verweist auf den dass-Satz → Q\.", r"Từ \1 chỉ tới câu với „dass“ → \2."),
    (r"^Das Verb steht am Ende → Nebensatz mit Q\.", r"Động từ đứng cuối → mệnh đề phụ với \1."),
    (r"^Konjunktiv II von Q \+ Infinitiv", r"Konjunktiv II của động từ \1 + nguyên mẫu"),
    (r"^Q → Perfekt: (.+?)\.$", r"\1 → Perfekt: „\2“."),
    (r"^Q → Perfekt mit Q", r"\1 → Perfekt với \2"),
    (r"^(\w+) → Perfekt mit Q", r"„\1“ → Perfekt với \2"),
    (r"^Perfekt von (\w+)", r"Perfekt của động từ „\1“"),
    (r"^(\w+) ist trennbar: (.+)$", r"„\1“ là động từ tách được: „\2“"),
    (r"^(\w+) ist trennbar", r"„\1“ là động từ tách được"),
    (r"^Q ist Plural", r"\1 ở số nhiều"),
])

FUN = {"Sie laden jemanden ein": "Bạn mời ai đó", "Sie nehmen eine Einladung an": "Bạn nhận lời mời",
       "Sie sagen eine Einladung ab": "Bạn từ chối lời mời", "Sie entschuldigen sich": "Bạn xin lỗi",
       "Sie bitten jemanden um etwas": "Bạn nhờ ai đó việc gì", "Sie beschweren sich": "Bạn khiếu nại",
       "Sie möchten einen Termin verschieben": "Bạn muốn dời cuộc hẹn", "Sie machen einen Vorschlag": "Bạn đưa ra đề xuất",
       "Sie sind derselben Meinung": "Bạn đồng ý", "Sie sind anderer Meinung": "Bạn không đồng ý", "Sie sagen Ihre Meinung": "Bạn nêu ý kiến",
       "Sie haben etwas nicht verstanden": "Bạn không hiểu điều gì đó", "Sie bedanken sich": "Bạn cảm ơn",
       "Sie gratulieren": "Bạn chúc mừng", "Sie möchten Informationen": "Bạn muốn hỏi thông tin"}
FUNP = "(" + "|".join(sorted(FUN, key=len, reverse=True)) + ")"
TIME = {"vormittags": "vào buổi sáng", "nachmittags": "vào buổi chiều", "abends": "vào buổi tối", "am Wochenende": "vào cuối tuần"}
RE[:0] = R([
    (r"^Passend: Q \(" + FUNP + r"\)\.", lambda m: "Phù hợp: %s (%s)." % (m.group(1), FUN[m.group(2)].lower())),
    (r"^Q → " + FUNP + r"\.", lambda m: "%s → %s." % (m.group(1), FUN[m.group(2)].lower())),
    (r"^Im Text fehlt: Q – zum Beispiel: Q", r"Bài còn thiếu: \1 – ví dụ: \2"),
    (r"^An (.+?) schreibt man (formell|informell): Q\.", lambda m: "Khi viết cho „%s“, bạn viết %s: %s." % (m.group(1), "trang trọng" if m.group(2) == "formell" else "thân mật", m.group(3))),
    (r"^(Formeller|Informeller) Brief → Q\.", lambda m: "%s → %s." % ("Thư trang trọng" if m.group(1) == "Formeller" else "Thư thân mật", m.group(2))),
    (r"^Q steht hier mit " + K + r": (.+?)\.$", lambda m: "%s ở đây đi với cách %s: „%s“." % (m.group(1), CASE[m.group(2)], m.group(3))),
    (r"^Q steht mit " + K + r": (.+?)\.$", lambda m: "%s đi với cách %s: „%s“." % (m.group(1), CASE[m.group(2)], m.group(3))),
    (r"^Q steht hier mit " + K + r"$", lambda m: "%s ở đây đi với cách %s" % (m.group(1), CASE[m.group(2)])),
    (r"^(der|die|das) ([^:\u2060]+): Q$", r"„\1 \2“ nghĩa là: \3"),
    (r"^(der|die|das) ([^:\u2060]+): ([^\u2060]+?)\.?$", r"„\1 \2“ nghĩa là: „\3“."),
    (r"^Nur diese(?:r|s)? (.+?) findet (vormittags|nachmittags|abends|am Wochenende) statt\.",
     lambda m: "Chỉ „%s“ diễn ra %s." % (m.group(1), TIME[m.group(2)])),
])

MODAL = {"Pflicht / Notwendigkeit": "nghĩa vụ / sự cần thiết", "Fähigkeit / Möglichkeit": "khả năng / sự có thể",
         "Erlaubnis oder Verbot (mit nicht)": "sự cho phép hoặc (với „nicht“) sự cấm đoán", "Wunsch / Plan": "mong muốn / dự định",
         "Auftrag von einer anderen Person": "việc người khác giao"}
RE[:0] = R([
    (r"^Die Bedeutung ist „(" + "|".join(re.escape(k) for k in MODAL) + r")“: (.+)$", lambda m: "Nghĩa: %s: „%s“" % (MODAL[m.group(1)], m.group(2))),
    (r"^Q bedeutet: (.+?)\.$", r"\1 nghĩa là: „\2“."),
    (r"^Die feste Verbindung heißt Q \(= (.+?)\)\.$", r"Cụm từ cố định: \1 (= „\2“)."),
    (r"^Vergleich mit Q → Komparativ: (\S+?)\.$", r"So sánh với \1 → Komparativ: „\2“."),
    (r"^Q Das ist ein(?:e)? (.+?)\.$", r"\1 Đó là „\2“."),
    (r"^Q (Ich .+?)\.$", r"\1 „\2.“"),
    (r"^([^=↔.\u2060]+?) = ([^=↔.\u2060]+?)\.$", r"„\1“ = „\2“."),
    (r"^([^=↔.\u2060]+?) ↔ ([^=↔.\u2060]+?)\.$", r"„\1“ ↔ „\2“ (trái nghĩa)."),
])

PRAES = {"Einleitung": "mở đầu", "Gliederung": "bố cục", "eigene Erfahrung": "trải nghiệm bản thân",
         "Situation im Heimatland": "tình hình ở nước bạn", "Vor- und Nachteile": "ưu và nhược điểm", "Schluss": "kết luận"}
PRE = [("„Erlaubnis oder (mit „nicht“) Verbot“", "„Erlaubnis oder Verbot (mit nicht)“"), ("“.“", "“")]
PRE_RE = [(re.compile(r": (Erdgeschoss|Untergeschoss|\d\. Stock)\."), r": „\1“."),
          (re.compile(r"Die Bedeutung ist „(" + "|".join(re.escape(k) for k in MODAL) + r")“: "), lambda m: "Die Bedeutung ist " + MODAL[m.group(1)] + ": ")]
ALLOW = re.compile(r"(?<=\()(?:Einleitung|Gliederung|eigene Erfahrung|Situation im Heimatland|Vor- und Nachteile|Schluss)(?=\))|"
                   r"\b(Präteritum|Perfekt|Partizip II|Partizip|Konjunktiv II|Sie|du|ihr|Futur|Imperativ|sein|haben|werden)\b")
KONJ = {"Bedingung": "điều kiện", "Wunsch": "mong muốn", "Folge": "kết quả", "Vergangenheit": "quá khứ", "Bitte": "đề nghị lịch sự", "Rat": "lời khuyên", "Pflicht": "nghĩa vụ"}
RE[:0] = R([
    (r"^(Sie|du)-Imperativ: (.+)$", None),
    (r"^Sie-Imperativ: Infinitiv \+ Sie: (.+)$", r"Mệnh lệnh với Sie: nguyên mẫu + Sie: „\1“"),
    (r"^du-Imperativ: ohne Q und ohne Endung -st: Q", r"Mệnh lệnh với du: không có \1 và không có đuôi -st: \2"),
    (r"^Q steht (immer |hier )?mit " + K + r": Q", lambda m: "%s %sđi với cách %s: %s" % (m.group(1), {"immer ": "luôn ", "hier ": "ở đây ", None: ""}[m.group(2)], CASE[m.group(3)], m.group(4))),
    (r"^Q steht (immer |hier )?mit " + K + r": (.+?)\.?$", lambda m: "%s %sđi với cách %s: „%s“." % (m.group(1), {"immer ": "luôn ", "hier ": "ở đây ", None: ""}[m.group(2)], CASE[m.group(3)], m.group(4))),
    (r"^Konjunktiv II: (.+?): Q", r"Konjunktiv II: „\1“: \2"),
    (r"^Richtig: ([^\u2060]+)$", r"Đáp án đúng: „\1“"),
    (r"^(" + "|".join(re.escape(k) for k in PRAES) + r"): Q\.?$", lambda m: "%s: %s" % (cap(PRAES[m.group(1)]), m.group(2))),
    (r"^Q gehört zum Teil „(" + "|".join(re.escape(k) for k in PRAES) + r")“\.", lambda m: "Câu %s thuộc phần „%s“ (%s)." % (m.group(1), m.group(2), PRAES[m.group(2)])),
    (r"^Im Text steht: Über (.+?) steht im Text: Q$", r"Về „\1“, bài viết: \2"),
    (r"^Im Text steht: ([^\u2060]+?): Q$", r"Trong bài viết: „\1:“ \2"),
    (r"^Im Nominativ: (.+?)\.$", r"Ở cách Nominativ: „\1“."),
    (r"^Genitiv: (.+?)\.$", r"Genitiv: „\1“."),
    (r"^Mit Q: ([^→.]+?) → ([^→.]+?)\.$", r"Với \1: „\2“ → „\3“."),
    (r"^Bei zusammengesetzten Nomen bestimmt das letzte Wort den Artikel: (.+?)\.$", r"Ở từ ghép, từ cuối cùng quyết định mạo từ: „\1“."),
    (r"^(der|die|das) ([^:\u2060]+): (.+?)\.?$", r"„\1 \2“ nghĩa là: „\3“."),
])
RE[:] = [r for r in RE if r[1] is not None]
RE += R([(r"^([^→.\u2060]+?) → ([^→.\u2060]+?)\.$", r"„\1“ → „\2“.")])

NOTES = [(a, b) for a, b in [
    ("Das Verb steht am Ende → Nebensatz mit „weil“", "Động từ đứng cuối → mệnh đề phụ với liên từ „weil“"),
    ("Nach „möchte“ steht der Infinitiv am Ende.", "Sau động từ „möchte“, động từ nguyên mẫu đứng cuối."),
    ("Nebensatz, Subjekt „die Heizung“ → 3. Person Singular", "Mệnh đề phụ, chủ ngữ „die Heizung“ → ngôi thứ ba số ít"),
    ("Konjunktiv II Vergangenheit: hätte … geschafft", "Konjunktiv II cho quá khứ: „hätte … geschafft“"),
    ("Konjunktiv II von „können“ + Infinitiv", "Konjunktiv II của động từ „können“ + nguyên mẫu"),
    ("Infinitiv mit „zu“ nach „Lust haben“", "Sau „Lust haben“ là động từ nguyên mẫu có „zu“"),
    ("Modalverb im Konjunktiv II + Infinitiv", "Động từ khuyết thiếu ở Konjunktiv II + nguyên mẫu"),
    ("anrufen ist trennbar: Ich rufe dich an.", "„anrufen“ là động từ tách được: „Ich rufe dich an.“"),
    ("Sie-Form: Bitte geben Sie …", "Xưng Sie: „Bitte geben Sie …“"),
    ("Sie-Form: Entschuldigen Sie …", "Xưng Sie: „Entschuldigen Sie …“"),
    ("Relativpronomen, Plural, Nominativ", "Đại từ quan hệ, số nhiều, Nominativ"),
    ("Modalverb + Infinitiv ohne „zu“", "Động từ khuyết thiếu + nguyên mẫu không có „zu“"),
    ("Inhalt einer Mitteilung → dass", "Nội dung một lời nhắn → „dass“"),
    ("indirekte Ja/Nein-Frage → „ob“", "Câu hỏi có/không gián tiếp → „ob“"),
    ("Vergleich: lauter als sonst", "So sánh: „lauter als sonst“"),
    ("Zukunft → sich freuen auf", "Tương lai → „sich freuen auf“"),
    ("sich interessieren für → dafür", "„sich interessieren für“ → „dafür“"),
    ("höfliche Bitte → Könnten Sie …", "Đề nghị lịch sự → „Könnten Sie …“"),
    ("höfliche Bitte: würde + Infinitiv", "Đề nghị lịch sự: „würde“ + nguyên mẫu"),
    ("prädikatives Adjektiv ohne Endung", "Tính từ đứng sau động từ (vị ngữ) không có đuôi"),
    ("in + Dativ, „Klasse“ ist feminin", "„in“ + Dativ, danh từ „Klasse“ là giống cái"),
    ("„in“ + Dativ: in meiner Wohnung", "„in“ + Dativ: „in meiner Wohnung“"),
    ("Futur: ich werde + Infinitiv", "Futur: „ich werde“ + nguyên mẫu"),
    ("„Monat“ ist maskulin → letzten Monat", "Danh từ „Monat“ là giống đực → „letzten Monat“"),
    ("eine Anzeige für + Akkusativ", "„eine Anzeige für“ + Akkusativ"),
    ("sich bedanken für + Akkusativ", "„sich bedanken für“ + Akkusativ"),
    ("Perfekt: haben + Partizip II", "Perfekt: „haben“ + Partizip II"),
    ("ab + Uhrzeit = von … an", "„ab“ + giờ = từ giờ đó trở đi"),
    ("bei + dem = beim Arzt", "„bei“ + „dem“ = „beim Arzt“"),
    ("Grund + Verb am Ende", "Lý do + động từ ở cuối"),
    ("Nebensatz, Verb am Ende", "Mệnh đề phụ, động từ ở cuối"),
    ("Modalverb + Infinitiv", "Động từ khuyết thiếu + nguyên mẫu"),
    ("Vergleich → Komparativ", "So sánh → Komparativ"),
    ("danke für + Akkusativ", "„danke für“ + Akkusativ"),
    ("etwas = ein kleines Geschenk", "„etwas“ = „ein kleines Geschenk“"),
    ("Frage nach der Art → wie", "Hỏi về cách thức → „wie“"),
    ("Sie-Form, Präsens", "Xưng Sie, thì hiện tại"),
    ("Inhalt → dass", "Nội dung → „dass“"),
    ("Bedingung → wenn", "Điều kiện → „wenn“"),
    ("Gegensatz → obwohl", "Đối lập → „obwohl“"),
    ("Grund → weil", "Lý do → „weil“"),
    ("Preis → wie viel", "Giá → „wie viel“"),
    ("Uhrzeit → „um“", "Giờ → „um“"),
    ("Uhrzeit → um", "Giờ → „um“"),
    ("Verb am Ende → weil", "Động từ ở cuối → „weil“"),
    ("Zukunft → morgen", "Tương lai → „morgen“"),
    ("gern = mit Freude", "„gern“ = „mit Freude“"),
    ("bei + dem → beim", "„bei“ + „dem“ → „beim“"),
    ("besuchen → Perfekt mit „haben“", "„besuchen“ → Perfekt với „haben“"),
    ("helfen → Perfekt mit „haben“", "„helfen“ → Perfekt với „haben“"),
    ("umziehen → Perfekt mit „sein“", "„umziehen“ → Perfekt với „sein“"),
    ("Perfekt von ankommen", "Perfekt của động từ „ankommen“"),
    ("Perfekt von bekommen", "Perfekt của động từ „bekommen“"),
    ("mitbringen ist trennbar", "„mitbringen“ là động từ tách được"),
    ("Adverb: besonders", "Trạng từ: „besonders“"),
    ("„die Kurse“ ist Plural", "„die Kurse“ ở số nhiều"),
    ("„ich“ + Modalverb", "„ich“ + động từ khuyết thiếu"),
    ("„ich“ + bitte", "„ich“ + „bitte“"),
    ("„in der nächsten Woche“", "„in der nächsten Woche“"),
    ("„würde“ + Infinitiv", "„würde“ + nguyên mẫu"),
    ("im dritten Stock", "„im dritten Stock“"),
    ("Vielen Dank", "„Vielen Dank“"),
    ("am Ende", "„am Ende“ = ở cuối"),
]]

RQ = R([
    (r"Was passt in Lücke \((\d+)\)\?", r"Từ nào hợp với chỗ trống (\1)?"),
    (r"Was passt in die Lücke\?", r"Từ nào hợp với chỗ trống?"),
    (r"Welche Wörter passen in die Lücken\?", r"Những từ nào hợp với các chỗ trống?"),
    (r"Welche Anzeige passt\?", r"Quảng cáo nào phù hợp?"),
    (r"Was steht im Text\?", r"Bài đọc viết gì?"),
    (r"Was steht <b>nicht</b> im Text\?", r"Điều gì <b>không</b> có trong bài?"),
    (r"Was steht nicht im Text\?", r"Điều gì không có trong bài?"),
    (r"Welches Wort passt nicht zu den anderen\?", r"Từ nào không cùng nhóm với các từ còn lại?"),
    (r"Zu welchem Thema passt das Wort (<b>.+?</b>)\?", r"Từ \1 thuộc chủ đề nào?"),
    (r"Zu welchem Teil einer Präsentation passt der Satz (<b>.+?</b>)\?", r"Câu \1 thuộc phần nào của bài thuyết trình?"),
    (r"Welcher Satz passt zum Teil <b>(.+?)</b>\?", lambda m: "Câu nào hợp với phần <b>%s</b> (%s)?" % (m.group(1), PRAES.get(m.group(1), m.group(1)))),
    (r"Was meint ([A-Z][a-z]+) zu[mr]? [^?]+\?", r"\1 nghĩ gì về điều này?"),
    (r"Welches Argument nennt ([A-Z][a-z]+)\?", r"\1 đưa ra lý lẽ nào?"),
    (r"Wer ist dagegen\?", r"Ai phản đối?"),
    (r"Wer ist dafür\?", r"Ai ủng hộ?"),
    (r"Wozu benutzt man diesen Satz\?", r"Câu này dùng để làm gì?"),
    (r"Was sagen oder schreiben Sie\?", r"Bạn nói hoặc viết gì?"),
    (r"Was antworten Sie\?", r"Bạn trả lời thế nào?"),
    (r"Welcher Satz ist richtig\?", r"Câu nào đúng?"),
    (r"Welcher Satz passt\?", r"Câu nào phù hợp?"),
    (r"Welcher Gruß passt am Ende\?", r"Lời chào cuối thư nào phù hợp?"),
    (r"Welcher Satz passt in einen <b>formellen</b> Brief\?", r"Câu nào hợp với thư <b>trang trọng</b>?"),
    (r"Welcher Satz passt in eine <b>informelle</b> E-Mail an (.+?)\?", r"Câu nào hợp với e-mail <b>thân mật</b> gửi „\1“?"),
    (r"Welche Anrede passt\?", r"Lời chào đầu thư nào phù hợp?"),
    (r"Welcher Inhaltspunkt fehlt noch\?", r"Ý nào còn thiếu?"),
    (r"^Aufgabe:", r"Đề bài:"),
    (r"Wohin gehen Sie\?", r"Bạn đi đâu?"),
    (r"In welchen Raum gehen Sie\?", r"Bạn vào phòng nào?"),
    (r"Ergänzen Sie das Perfekt:", r"Điền dạng Perfekt:"),
    (r"Ergänzen Sie das Präteritum:", r"Điền dạng Präteritum:"),
    (r"Ergänzen Sie das Passiv:", r"Điền dạng bị động:"),
    (r"Ergänzen Sie den Genitiv \(Besitzer: ", r"Điền dạng Genitiv (người sở hữu: "),
    (r"Ergänzen Sie den Konjunktiv II \((Bedingung|Wunsch|Folge|Vergangenheit|Bitte|Rat|Pflicht)\):",
     lambda m: "Điền dạng Konjunktiv II (%s):" % KONJ[m.group(1)]),
    (r"Welches Partizip passt\?", r"Partizip II nào phù hợp?"),
    (r"Welches Relativpronomen passt\?", r"Đại từ quan hệ nào phù hợp?"),
    (r"Welches Reflexivpronomen passt\?", r"Đại từ phản thân nào phù hợp?"),
    (r"Welches Modalverb passt\?", r"Động từ khuyết thiếu nào phù hợp?"),
    (r"Welches Fragewort passt\?", r"Từ để hỏi nào phù hợp?"),
    (r"Welche Präposition passt\?", r"Giới từ nào phù hợp?"),
    (r"Welcher Artikel passt\?", r"Mạo từ nào phù hợp?"),
    (r"Welche Endung ist richtig\?", r"Đuôi nào đúng?"),
    (r"Welche Form passt\?", r"Dạng nào phù hợp?"),
    (r"Welches Verb passt\?", r"Động từ nào phù hợp?"),
    (r"Welches Wort hat \(fast\) die gleiche Bedeutung wie (<b>.+?</b>)\?", r"Từ nào (gần như) cùng nghĩa với \1?"),
    (r"Welches Wort passt\?", r"Từ nào phù hợp?"),
    (r"Was passt\?", r"Đáp án nào phù hợp?"),
])
for i, (p_, r_) in enumerate(RQ):
    RQ[i] = (re.compile(p_.pattern.replace("^", "(?:^|(?<=\\u2060)|(?<=> ))", 1) if p_.pattern.startswith("^") else p_.pattern), r_)
QLEFT = re.compile(r"gleiche Bedeutung|Was passt|passt\?|Ergänzen Sie|ist richtig\?|Welche[rs]? [A-ZÄÖÜ]\w+ (passt|ist)|Wer ist dafür|Wer ist dagegen|Was meint|Wozu |antworten Sie")
CH = {"Anzeige A": "Quảng cáo A", "Anzeige B": "Quảng cáo B", "Anzeige C": "Quảng cáo C", "Anzeige D": "Quảng cáo D", "Keine Anzeige passt.": "Không cái nào hợp.",
      "niemand": "không ai", "Er ist dafür.": "Anh ấy ủng hộ.", "Er ist dagegen.": "Anh ấy phản đối.", "Er ist noch unentschieden.": "Anh ấy chưa quyết định.",
      "Er sieht Vor- und Nachteile.": "Anh ấy thấy cả lợi lẫn hại.", "Sie ist dafür.": "Chị ấy ủng hộ.", "Sie ist dagegen.": "Chị ấy phản đối.",
      "Sie ist noch unentschieden.": "Chị ấy chưa quyết định.", "Sie sieht Vor- und Nachteile.": "Chị ấy thấy cả lợi lẫn hại."}
CH.update(FUN)
CH.update({k: "%s (%s)" % (cap(v), k) for k, v in TOPIC.items()})
CH.update({k: "%s (%s)" % (cap(v), k) for k, v in PRAES.items()})


def choice(x):
    return CH.get(x, x)


ART = {"bestimmter": "Mạo từ xác định", "unbestimmter": "Mạo từ không xác định"}
RE[:0] = R([
    (r"^Am " + D_ + r": (.+?) Uhr\.$", lambda m: "%s: %s giờ." % (cap(DAYN[m.group(1)]), m.group(2))),
    (r"^(bestimmter|unbestimmter) Artikel, " + K + ", " + G + r": Q\.$",
     lambda m: "%s, %s, %s: %s." % (ART[m.group(1)], CASE[m.group(2)], GR[m.group(3)], m.group(4))),
    (r"^Gleiches Subjekt in beiden Teilen → Q\.$", r"Cùng chủ ngữ ở hai vế → \1."),
    (r"^Verschiedene Subjekte → Q \+ Nebensatz\.$", r"Khác chủ ngữ → \1 + mệnh đề phụ."),
    (r"^Q / Q zeigt Gleichheit\.$", r"\1 / \2 chỉ sự ngang bằng."),
    (r"^Die Bedeutung ist (" + "|".join(re.escape(v) for v in MODAL.values()) + r"): (.+)$", r"Nghĩa: \1: „\2“"),
])

# "„X“ → Perfekt: …" before the general "Q → …" rule
RE[:0] = R([(r"^Q → Perfekt: (.+?)\.$", r"\1 → Perfekt: „\2“.")])
