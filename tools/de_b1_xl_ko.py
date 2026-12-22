# -*- coding: utf-8 -*-
"""Korean pack for de_b1_xl: frame rules for instructions (RQ), explanations (RE) and meta choices (CH).
In a pattern, Q is a quoted German part („…“, a text or a table) and stays as it is; W is unquoted German.
No Korean particle comes right after a German part: a Korean noun follows it („helfen“ 동사), or a colon.
Never write "Uhr" (write "18시")."""
import re

T = r"(\u2060\d+\u2060)"


def R(rows):
    out = []
    for p, r in rows:
        p = re.sub(r"(?<![A-Za-zÄÖÜäöüß])Q(?![A-Za-zäöüß])", lambda m: T, p)
        p = re.sub(r"(?<![A-Za-zÄÖÜäöüß])W(?![A-Za-zäöüß])", lambda m: r"([^.;:→\u2060]+?)", p)
        out.append((re.compile(p), r))
    return out


GR = {"maskulin": "남성", "feminin": "여성", "neutral": "중성", "Plural": "복수"}
CASE = {"Nominativ": "1격(Nominativ)", "Akkusativ": "4격(Akkusativ)", "Dativ": "3격(Dativ)", "Genitiv": "2격(Genitiv)"}
TOPIC = {"Gesundheit": "건강", "Arbeit": "일", "Einkaufen": "쇼핑", "Verkehr": "교통", "Freizeit": "여가",
         "Ämter und Behörden": "관공서", "Schule und Kita": "학교와 어린이집", "Wohnen": "집"}
DAY = {"Montag": "월요일", "Dienstag": "화요일", "Mittwoch": "수요일", "Donnerstag": "목요일", "Freitag": "금요일",
       "Samstag": "토요일", "Sonntag": "일요일"}
DAYN = {k: v + "에" for k, v in DAY.items()}
G = "(maskulin|feminin|neutral|Plural)"
K = "(Nominativ|Akkusativ|Dativ|Genitiv)"
TOP = "(Gesundheit|Arbeit|Einkaufen|Verkehr|Freizeit|Ämter und Behörden|Schule und Kita|Wohnen)"
D_ = "(Montag|Dienstag|Mittwoch|Donnerstag|Freitag|Samstag|Sonntag)"


def cap(s):
    return s[:1].upper() + s[1:]




RE = R([
    # ---- reading
    (r"^Im Text steht nicht Q, sondern: Q", r"글에는 \1 대신 이렇게 쓰여 있다: \2"),
    (r"Im Text steht nicht Q, sondern: (.+)$", r"글에는 \1 대신 이렇게 쓰여 있다: „\2“"),
    (r"Im Text steht: Q$", r"글에 쓰인 내용: \1"),
    (r"Im Text steht: (.+)$", r"글에 쓰인 내용: „\1“"),
    (r"^Richtig ist: Q", r"정답: \1"),
    (r"^Richtig ist: (.+)$", r"정답: „\1“"),
    (r"^Richtig: Q\.? ?", r"정답: \1. "),
    (r"^Nur Anzeige ([A-E]) passt zu allen Wünschen\.", r"모든 조건에 맞는 것은 광고 \1뿐이다."),
    (r"^Jede Anzeige passt in einem Punkt nicht\.", r"광고마다 맞지 않는 점이 하나씩 있다."),
    (r"\b([A-E]): passt nicht zu Q\.", r"광고 \1: 다음 조건에 맞지 않는다: \2."),
    (r"^Q Dafür gehen Sie zu Q: (.+?)\.$", r"\1 그래서 가는 곳: \2 („\3“)."),
    (r"^Q Das geht in diesem Geschäft: (.+?)\.$", r"\1 이 가게에서 할 수 있는 일: „\2“."),
    (r"^Q Dafür ist das (.+?) zuständig: (.+?)\.$", r"\1 담당 부서: „\2“: „\3“."),
    (r"Für diesen Wunsch ist der Bereich Q richtig\.", r"이 조건에 맞는 구역: \1."),
    (r"^Er ist in (.+?)\.$", r"위치: „\1“."),
    (r"^Nur diese(?:r|s)? (.+?) ist am " + D_ + r"\.", lambda m: "%s 여는 곳: „%s“ 하나뿐이다." % (DAYN[m.group(2)], m.group(1))),
    (r"^Am " + D_ + r" steht Q\.", lambda m: "%s 쓰인 내용: %s." % (DAYN[m.group(1)], m.group(2))),
    (r"^Am " + D_ + r" ist bis (\d+) Uhr geöffnet\.", lambda m: "%s %s시까지 연다." % (DAYN[m.group(1)], m.group(2))),
    (r"^Am " + D_ + r" ist bis (\d+):(\d+) Uhr geöffnet\.", lambda m: "%s %s시 %s분까지 연다." % (DAYN[m.group(1)], m.group(2), m.group(3))),
    # ---- opinions
    (r"^([A-Z][a-z]+) ist klar dafür\.", r"\1 씨는 분명히 찬성한다."),
    (r"^([A-Z][a-z]+) ist klar dagegen\.", r"\1 씨는 분명히 반대한다."),
    (r"^([A-Z][a-z]+) ist dafür\.", r"\1 씨는 찬성한다."),
    (r"^([A-Z][a-z]+) ist dagegen\.", r"\1 씨는 반대한다."),
    (r"^([A-Z][a-z]+) nennt einen Vorteil und einen Nachteil und entscheidet sich nicht\.", r"\1 씨는 장점과 단점을 하나씩 말하고 결정하지 않는다."),
    (r"^([A-Z][a-z]+) sagt, dass (?:er|sie) sich noch nicht entschieden hat\.", r"\1 씨는 아직 결정하지 못했다고 말한다."),
    (r"^([A-Z][a-z]+) schreibt: Q", r"\1 씨가 쓴 글: \2"),
    (r"^Gegenargumente sind für (?:ihn|sie) nicht so wichtig\.", r"이 사람에게 반대 근거는 그다지 중요하지 않다."),
    (r"^Die Argumente dafür überzeugen (?:ihn|sie) nicht\.", r"찬성 근거는 이 사람을 설득하지 못한다."),
    (r"^Keine der drei Personen ist klar dagegen\.", r"세 사람 가운데 분명히 반대하는 사람은 없다."),
    (r"^Keine der drei Personen ist klar dafür\.", r"세 사람 가운데 분명히 찬성하는 사람은 없다."),
    # ---- speaking and writing
    (r"^Passende Antwort: Q", r"알맞은 대답: \1"),
    (r"^Passend: Q \((.+?)\)\.", r"알맞은 것: \1 („\2“)."),
    (r"^Q → (.+?)\.$", r"\1 → „\2“."),
    (r"^Formell: Q \(Sie-Form, höflich, ohne Umgangssprache\)\.", r"격식: \1 (Sie 호칭, 공손하게, 구어 없이)."),
    (r"^Q gehört zum Teil Q\.", r"\1 문장이 속하는 부분: \2."),
    (r"^Die Antwort Q passt zu Q\.", r"\1 대답이 맞는 상황: \2."),
    # ---- vocabulary
    (r"^Q, Q und Q gehören zum Thema " + TOP + r"\.", lambda m: "%s, %s, %s 낱말의 주제: „%s“." % (m.group(1), m.group(2), m.group(3), TOPIC[m.group(4)])),
    (r"^Q gehört zum Thema " + TOP + r"\.", lambda m: "%s 낱말의 주제: „%s“." % (m.group(1), TOPIC[m.group(2)])),
    (r"^Q \(= (.+?)\)\.", r"\1 (= „\2“)."),
    (r"^Die feste Verbindung ist Q\.", r"고정 표현: \1."),
    # ---- grammar
    (r"^Das Partizip II von Q ist Q\.", r"\1 동사의 과거분사: \2."),
    (r"^Q bildet das Perfekt mit Q: (.+)$", r"\1 동사의 Perfekt 시제 조동사: \2: „\3“"),
    (r"^Präteritum von Q: (.+?)\.$", r"\1 동사의 과거형: „\2“."),
    (r"^Das Präteritum von Q in der (\d)\. Person heißt (.+?)\.", r"\1 동사의 \2인칭 과거형: „\3“."),
    (r"^Die Bedeutung ist Q: (.+)$", r"뜻: \1: „\2“"),
    (r"^Im Hauptsatz steht das Verb an Position (\d)\.", r"주문장에서 인칭변화한 동사는 \1번째 자리에 온다."),
    (r"^Steht Q am Anfang, kommt das Subjekt nach dem Verb; das Präfix Q steht am Ende\.", r"\1 낱말이 문장 처음에 오면 주어는 동사 뒤에 오고, \2 전철은 문장 끝으로 간다."),
    (r"^Steht Q am Anfang, kommt das Subjekt nach dem Verb\.", r"\1 낱말이 문장 처음에 오면 주어는 동사 뒤에 온다."),
    (r"^Im Nebensatz nach Q steht das konjugierte Verb am Ende: (.+)$", r"\1 부문장에서는 인칭변화한 동사가 끝에 온다: „\2“"),
    (r"^Q nennt einen Grund; das Verb steht am Ende des Nebensatzes\.", r"\1 낱말은 이유를 나타내며, 동사는 부문장 끝으로 간다."),
    (r"^Q nennt einen Grund; danach kommt die normale Wortstellung \(Subjekt – Verb\)\.", r"\1 낱말은 이유를 나타내며, 그 뒤에는 보통 어순(주어 – 동사)이 온다."),
    (r"^Q nennt eine Folge; danach steht zuerst das Verb\.", r"\1 낱말은 결과를 나타내며, 바로 뒤에 동사가 온다."),
    (r"^Q zeigt einen Gegensatz; danach kommt die normale Wortstellung\.", r"\1 낱말은 대립을 나타내며, 그 뒤에는 보통 어순이 온다."),
    (r"^Q zeigt einen Gegensatz; danach steht zuerst das Verb\.", r"\1 낱말은 대립을 나타내며, 바로 뒤에 동사가 온다."),
    (r"^Q nennt einen Gegengrund; das Verb steht am Ende\.", r"\1 낱말은 양보(~인데도)를 나타내며, 동사는 끝으로 간다."),
    (r"^Das Bezugswort ist Q \(" + G + r"\)\.", lambda m: "가리키는 명사: %s (%s)." % (m.group(1), GR[m.group(2)])),
    (r"^Subjekt im Relativsatz → Nominativ: (\w+)\.", r"관계문의 주어 → 1격: „\1“."),
    (r"^Akkusativ-Objekt im Relativsatz: (\w+)\.", r"관계문의 4격 목적어: „\1“."),
    (r"^Präposition Q \+ " + K + r": (\w+)\.", lambda m: "%s 전치사 + %s: „%s“." % (m.group(1), CASE[m.group(2)], m.group(3))),
    (r"^Dativ \(helfen, schreiben, geben, danken …\): (\w+)\.", r"3격(helfen, schreiben, geben, danken …): „\1“."),
    (r"^Besitz → Genitiv \(dessen/deren\): (\w+)\.", r"소유 → 2격(dessen/deren): „\1“."),
    (r"^Q hat ein Akkusativ-Objekt\.", r"\1 동사는 4격 목적어를 가진다."),
    (r"^Q gehört zur n-Deklination: im Akkusativ und Dativ Q\.", r"\1 명사는 n변화(약변화) 명사이다. 4격과 3격 형태: \2."),
    (r"^Nach Q steht der Infinitiv mit Q \(bei trennbaren Verben zwischen Präfix und Verb\)\.", r"\1 표현 뒤에는 \2 낱말과 함께 부정형이 온다(분리동사는 전철과 동사 사이에 넣는다)."),
    (r"^Nach Q steht der Infinitiv mit Q\.", r"\1 표현 뒤에는 \2 낱말과 함께 부정형이 온다."),
    (r"^Nach Modalverben \(und Q\) steht der Infinitiv ohne Q\.", r"화법조동사(와 \1) 뒤에는 \2 낱말 없이 부정형이 온다."),
    (r"^Nach Q steht der Infinitiv am Ende\.", r"\1 동사 뒤에서 부정형은 문장 끝으로 간다."),
    (r"^Passiv mit Modalverb: Modalverb \+ Partizip II \+ Q\.", r"화법조동사가 있는 수동태: 화법조동사 + 과거분사 + \1."),
    (r"^Passiv Präteritum: (wurde|wurden) \+ Partizip II\.", r"과거형 수동태: „\1“ + 과거분사."),
    (r"^Passiv Präsens: (wird|werden) \+ Partizip II\.", r"현재형 수동태: „\1“ + 과거분사."),
    (r"^Passiv Perfekt: sein \+ Partizip II \+ Q \(nicht Q\)\.", r"Perfekt 시제 수동태: sein + 과거분사 + \1 (\2 형태는 틀림)."),
    (r"^Q ist " + G + r" → (\w+)\.", lambda m: "%s 명사는 %s → „%s“." % (m.group(1), GR[m.group(2)], m.group(3))),
    (r"^Q ist " + G + r": (.+?)\.$", lambda m: "%s 명사는 %s: „%s“." % (m.group(1), GR[m.group(2)], m.group(3))),
    (r"^Q ist " + G + r" → (.+?)$", lambda m: "%s 명사는 %s → „%s“" % (m.group(1), GR[m.group(2)], m.group(3))),
    (r"^Q steht mit Dativ: (.+?)\.", r"\1 뒤에는 3격: „\2“."),
    (r"^Reflexivpronomen im Akkusativ: (\w+)\.", r"4격 재귀대명사: „\1“."),
    (r"^Reflexivpronomen im Dativ \(es gibt schon ein Akkusativ-Objekt\): (\w+)\.", r"4격 목적어가 이미 있으므로 3격 재귀대명사: „\1“."),
    (r"^Frage nach einer Sache mit Q → Q\.", r"\1 전치사로 사물을 물을 때 → \2."),
    (r"^Nach dem Komparativ steht Q\.", r"비교급 뒤에 쓰는 낱말: \1."),
    (r"^Q verweist auf den dass-Satz → Q\.", r"\1 낱말은 dass 문장을 가리킨다 → \2."),
    (r"^Das Verb steht am Ende → Nebensatz mit Q\.", r"동사가 끝에 있음 → \1 부문장."),
    (r"^Konjunktiv II von Q \+ Infinitiv", r"\1 동사의 접속법 2식 + 부정형"),
    (r"^Q → Perfekt: (.+?)\.$", r"\1 → Perfekt: „\2“."),
    (r"^Q → Perfekt mit Q", r"\1 → Perfekt 시제 조동사: \2"),
    (r"^(\w+) → Perfekt mit Q", r"„\1“ → Perfekt 시제 조동사: \2"),
    (r"^Perfekt von (\w+)", r"„\1“ 동사의 Perfekt 형태"),
    (r"^(\w+) ist trennbar: (.+)$", r"„\1“ 동사는 분리동사: „\2“"),
    (r"^(\w+) ist trennbar", r"„\1“ 동사는 분리동사"),
    (r"^Q ist Plural", r"\1: 복수"),
])

FUN = {"Sie laden jemanden ein": "누군가를 초대한다", "Sie nehmen eine Einladung an": "초대를 받아들인다",
       "Sie sagen eine Einladung ab": "초대를 거절한다", "Sie entschuldigen sich": "사과한다",
       "Sie bitten jemanden um etwas": "누군가에게 부탁한다", "Sie beschweren sich": "항의한다",
       "Sie möchten einen Termin verschieben": "약속을 미루고 싶다", "Sie machen einen Vorschlag": "제안한다",
       "Sie sind derselben Meinung": "같은 의견이다", "Sie sind anderer Meinung": "다른 의견이다", "Sie sagen Ihre Meinung": "의견을 말한다",
       "Sie haben etwas nicht verstanden": "무언가를 알아듣지 못했다", "Sie bedanken sich": "감사 인사를 한다",
       "Sie gratulieren": "축하한다", "Sie möchten Informationen": "정보를 얻고 싶다"}
FUNP = "(" + "|".join(sorted(FUN, key=len, reverse=True)) + ")"
TIME = {"vormittags": "오전에", "nachmittags": "오후에", "abends": "저녁에", "am Wochenende": "주말에"}
RE[:0] = R([
    (r"^Passend: Q \(" + FUNP + r"\)\.", lambda m: "알맞은 것: %s (%s)." % (m.group(1), FUN[m.group(2)])),
    (r"^Q → " + FUNP + r"\.", lambda m: "%s → %s." % (m.group(1), FUN[m.group(2)])),
    (r"^Im Text fehlt: Q – zum Beispiel: Q", r"글에 빠진 항목: \1 – 예: \2"),
    (r"^An (.+?) schreibt man (formell|informell): Q\.", lambda m: "„%s“ 상대에게는 %s 쓴다: %s." % (m.group(1), "격식 있게" if m.group(2) == "formell" else "친근하게", m.group(3))),
    (r"^(Formeller|Informeller) Brief → Q\.", lambda m: "%s → %s." % ("격식 있는 편지" if m.group(1) == "Formeller" else "친근한 편지", m.group(2))),
    (r"^Q steht hier mit " + K + r": (.+?)\.$", lambda m: "%s 뒤에는 여기서 %s: „%s“." % (m.group(1), CASE[m.group(2)], m.group(3))),
    (r"^Q steht mit " + K + r": (.+?)\.$", lambda m: "%s 뒤에는 %s: „%s“." % (m.group(1), CASE[m.group(2)], m.group(3))),
    (r"^Q steht hier mit " + K + r"$", lambda m: "%s 뒤에는 여기서 %s" % (m.group(1), CASE[m.group(2)])),
    (r"^(der|die|das) ([^:\u2060]+): Q$", r"„\1 \2“ 뜻: \3"),
    (r"^(der|die|das) ([^:\u2060]+): ([^\u2060]+?)\.?$", r"„\1 \2“ 뜻: „\3“."),
    (r"^Nur diese(?:r|s)? (.+?) findet (vormittags|nachmittags|abends|am Wochenende) statt\.",
     lambda m: "%s 열리는 것: „%s“ 하나뿐이다." % (TIME[m.group(2)], m.group(1))),
])

MODAL = {"Pflicht / Notwendigkeit": "의무 / 필요", "Fähigkeit / Möglichkeit": "능력 / 가능성",
         "Erlaubnis oder Verbot (mit nicht)": "허락 또는 („nicht“와 함께) 금지", "Wunsch / Plan": "바람 / 계획",
         "Auftrag von einer anderen Person": "다른 사람의 지시"}
RE[:0] = R([
    (r"^Die Bedeutung ist „(" + "|".join(re.escape(k) for k in MODAL) + r")“: (.+)$", lambda m: "뜻: %s: „%s“" % (MODAL[m.group(1)], m.group(2))),
    (r"^Q bedeutet: (.+?)\.$", r"\1 뜻: „\2“."),
    (r"^Die feste Verbindung heißt Q \(= (.+?)\)\.$", r"고정 표현: \1 (= „\2“)."),
    (r"^Vergleich mit Q → Komparativ: (\S+?)\.$", r"\1 낱말이 있는 비교 → 비교급: „\2“."),
    (r"^Q Das ist ein(?:e)? (.+?)\.$", r"\1 해당하는 것: „\2“."),
    (r"^Q (Ich .+?)\.$", r"\1 „\2.“"),
    (r"^([^=↔.\u2060]+?) = ([^=↔.\u2060]+?)\.$", r"„\1“ = „\2“."),
    (r"^([^=↔.\u2060]+?) ↔ ([^=↔.\u2060]+?)\.$", r"„\1“ ↔ „\2“ (반대말)."),
])

PRAES = {"Einleitung": "도입", "Gliederung": "구성", "eigene Erfahrung": "자기 경험",
         "Situation im Heimatland": "자기 나라의 상황", "Vor- und Nachteile": "장점과 단점", "Schluss": "마무리"}
PRE = [("„Erlaubnis oder (mit „nicht“) Verbot“", "„Erlaubnis oder Verbot (mit nicht)“"), ("“.“", "“")]
PRE_RE = [(re.compile(r": (Erdgeschoss|Untergeschoss|\d\. Stock)\."), r": „\1“."),
          (re.compile(r"Die Bedeutung ist „(" + "|".join(re.escape(k) for k in MODAL) + r")“: "), lambda m: "Die Bedeutung ist " + MODAL[m.group(1)] + ": ")]
ALLOW = re.compile(r"(?<=\()(?:Einleitung|Gliederung|eigene Erfahrung|Situation im Heimatland|Vor- und Nachteile|Schluss)(?=\))|"
                   r"\b(Präteritum|Perfekt|Partizip II|Partizip|Konjunktiv II|Nominativ|Akkusativ|Dativ|Genitiv|Sie|du|ihr|Futur|Imperativ|sein|haben|werden|dass)\b")
KONJ = {"Bedingung": "조건", "Wunsch": "바람", "Folge": "결과", "Vergangenheit": "과거", "Bitte": "공손한 부탁", "Rat": "조언", "Pflicht": "의무"}
RE[:0] = R([
    (r"^(Sie|du)-Imperativ: (.+)$", None),
    (r"^Sie-Imperativ: Infinitiv \+ Sie: (.+)$", r"Sie 명령형: 부정형 + Sie: „\1“"),
    (r"^du-Imperativ: ohne Q und ohne Endung -st: Q", r"du 명령형: \1 없이, 어미 -st 없이: \2"),
    (r"^Q steht (immer |hier )?mit " + K + r": Q", lambda m: "%s 뒤에는 %s%s: %s" % (m.group(1), {"immer ": "언제나 ", "hier ": "여기서 ", None: ""}[m.group(2)], CASE[m.group(3)], m.group(4))),
    (r"^Q steht (immer |hier )?mit " + K + r": (.+?)\.?$", lambda m: "%s 뒤에는 %s%s: „%s“." % (m.group(1), {"immer ": "언제나 ", "hier ": "여기서 ", None: ""}[m.group(2)], CASE[m.group(3)], m.group(4))),
    (r"^Konjunktiv II: (.+?): Q", r"접속법 2식: „\1“: \2"),
    (r"^Richtig: ([^\u2060]+)$", r"정답: „\1“"),
    (r"^(" + "|".join(re.escape(k) for k in PRAES) + r"): Q\.?$", lambda m: "%s: %s" % (PRAES[m.group(1)], m.group(2))),
    (r"^Q gehört zum Teil „(" + "|".join(re.escape(k) for k in PRAES) + r")“\.", lambda m: "%s 문장이 속하는 부분: „%s“ (%s)." % (m.group(1), m.group(2), PRAES[m.group(2)])),
    (r"^Im Text steht: Über (.+?) steht im Text: Q$", r"„\1“ 관련 내용: \2"),
    (r"^Im Text steht: ([^\u2060]+?): Q$", r"글에 쓰인 내용: „\1:“ \2"),
    (r"^Im Nominativ: (.+?)\.$", r"1격 형태: „\1“."),
    (r"^Genitiv: (.+?)\.$", r"2격: „\1“."),
    (r"^Mit Q: ([^→.]+?) → ([^→.]+?)\.$", r"\1 낱말이 있으면: „\2“ → „\3“."),
    (r"^Bei zusammengesetzten Nomen bestimmt das letzte Wort den Artikel: (.+?)\.$", r"합성어의 관사는 마지막 낱말이 정한다: „\1“."),
    (r"^(der|die|das) ([^:\u2060]+): (.+?)\.?$", r"„\1 \2“ 뜻: „\3“."),
])
RE[:] = [r for r in RE if r[1] is not None]
RE += R([(r"^([^→.\u2060]+?) → ([^→.\u2060]+?)\.$", r"„\1“ → „\2“.")])

NOTES = [(a, b) for a, b in [
    ("Das Verb steht am Ende → Nebensatz mit „weil“", "동사가 끝에 있음 → „weil“ 부문장"),
    ("Nach „möchte“ steht der Infinitiv am Ende.", "„möchte“ 뒤에서 부정형은 끝에 온다."),
    ("Nebensatz, Subjekt „die Heizung“ → 3. Person Singular", "부문장, 주어 „die Heizung“ → 3인칭 단수"),
    ("Konjunktiv II Vergangenheit: hätte … geschafft", "과거의 접속법 2식: „hätte … geschafft“"),
    ("Konjunktiv II von „können“ + Infinitiv", "„können“ 동사의 접속법 2식 + 부정형"),
    ("Infinitiv mit „zu“ nach „Lust haben“", "„Lust haben“ 뒤에는 „zu“ 부정형"),
    ("Modalverb im Konjunktiv II + Infinitiv", "접속법 2식의 화법조동사 + 부정형"),
    ("anrufen ist trennbar: Ich rufe dich an.", "„anrufen“ 동사는 분리동사: „Ich rufe dich an.“"),
    ("Sie-Form: Bitte geben Sie …", "Sie 호칭: „Bitte geben Sie …“"),
    ("Sie-Form: Entschuldigen Sie …", "Sie 호칭: „Entschuldigen Sie …“"),
    ("Relativpronomen, Plural, Nominativ", "관계대명사, 복수, 1격"),
    ("Modalverb + Infinitiv ohne „zu“", "화법조동사 + „zu“ 없는 부정형"),
    ("Inhalt einer Mitteilung → dass", "전하는 내용 → „dass“"),
    ("indirekte Ja/Nein-Frage → „ob“", "간접 예/아니요 의문문 → „ob“"),
    ("Vergleich: lauter als sonst", "비교: „lauter als sonst“"),
    ("Zukunft → sich freuen auf", "미래 → „sich freuen auf“"),
    ("sich interessieren für → dafür", "„sich interessieren für“ → „dafür“"),
    ("höfliche Bitte → Könnten Sie …", "공손한 부탁 → „Könnten Sie …“"),
    ("höfliche Bitte: würde + Infinitiv", "공손한 부탁: „würde“ + 부정형"),
    ("prädikatives Adjektiv ohne Endung", "서술적으로 쓴 형용사는 어미 없음"),
    ("in + Dativ, „Klasse“ ist feminin", "„in“ + 3격, „Klasse“ 명사는 여성"),
    ("„in“ + Dativ: in meiner Wohnung", "„in“ + 3격: „in meiner Wohnung“"),
    ("Futur: ich werde + Infinitiv", "미래형: „ich werde“ + 부정형"),
    ("„Monat“ ist maskulin → letzten Monat", "„Monat“ 명사는 남성 → „letzten Monat“"),
    ("eine Anzeige für + Akkusativ", "„eine Anzeige für“ + 4격"),
    ("sich bedanken für + Akkusativ", "„sich bedanken für“ + 4격"),
    ("Perfekt: haben + Partizip II", "Perfekt 시제: „haben“ + 과거분사"),
    ("ab + Uhrzeit = von … an", "„ab“ + 시각 = 그 시각부터"),
    ("bei + dem = beim Arzt", "„bei“ + „dem“ = „beim Arzt“"),
    ("Grund + Verb am Ende", "이유 + 동사는 끝"),
    ("Nebensatz, Verb am Ende", "부문장, 동사는 끝"),
    ("Modalverb + Infinitiv", "화법조동사 + 부정형"),
    ("Vergleich → Komparativ", "비교 → 비교급"),
    ("danke für + Akkusativ", "„danke für“ + 4격"),
    ("etwas = ein kleines Geschenk", "„etwas“ = „ein kleines Geschenk“"),
    ("Frage nach der Art → wie", "방법을 묻기 → „wie“"),
    ("Sie-Form, Präsens", "Sie 호칭, 현재형"),
    ("Inhalt → dass", "내용 → „dass“"),
    ("Bedingung → wenn", "조건 → „wenn“"),
    ("Gegensatz → obwohl", "대립 → „obwohl“"),
    ("Grund → weil", "이유 → „weil“"),
    ("Preis → wie viel", "가격 → „wie viel“"),
    ("Uhrzeit → „um“", "시각 → „um“"),
    ("Uhrzeit → um", "시각 → „um“"),
    ("Verb am Ende → weil", "동사가 끝 → „weil“"),
    ("Zukunft → morgen", "미래 → „morgen“"),
    ("gern = mit Freude", "„gern“ = „mit Freude“"),
    ("bei + dem → beim", "„bei“ + „dem“ → „beim“"),
    ("besuchen → Perfekt mit „haben“", "„besuchen“ → Perfekt 시제 조동사 „haben“"),
    ("helfen → Perfekt mit „haben“", "„helfen“ → Perfekt 시제 조동사 „haben“"),
    ("umziehen → Perfekt mit „sein“", "„umziehen“ → Perfekt 시제 조동사 „sein“"),
    ("Perfekt von ankommen", "„ankommen“ 동사의 Perfekt 형태"),
    ("Perfekt von bekommen", "„bekommen“ 동사의 Perfekt 형태"),
    ("mitbringen ist trennbar", "„mitbringen“ 동사는 분리동사"),
    ("Adverb: besonders", "부사: „besonders“"),
    ("„die Kurse“ ist Plural", "„die Kurse“: 복수"),
    ("„ich“ + Modalverb", "„ich“ + 화법조동사"),
    ("„ich“ + bitte", "„ich“ + „bitte“"),
    ("„in der nächsten Woche“", "„in der nächsten Woche“"),
    ("„würde“ + Infinitiv", "„würde“ + 부정형"),
    ("im dritten Stock", "„im dritten Stock“"),
    ("Vielen Dank", "„Vielen Dank“"),
    ("am Ende", "„am Ende“ = 끝에"),
]]

RQ = R([
    (r"Was passt in Lücke \((\d+)\)\?", r"빈칸 (\1)에 알맞은 것은?"),
    (r"Was passt in die Lücke\?", r"빈칸에 알맞은 것은?"),
    (r"Welche Wörter passen in die Lücken\?", r"빈칸들에 알맞은 낱말은?"),
    (r"Welche Anzeige passt\?", r"알맞은 광고는?"),
    (r"Was steht im Text\?", r"글의 내용과 맞는 것은?"),
    (r"Was steht <b>nicht</b> im Text\?", r"글에 <b>없는</b> 내용은?"),
    (r"Was steht nicht im Text\?", r"글에 없는 내용은?"),
    (r"Welches Wort passt nicht zu den anderen\?", r"나머지와 어울리지 않는 낱말은?"),
    (r"Zu welchem Thema passt das Wort (<b>.+?</b>)\?", r"다음 낱말의 주제는? \1"),
    (r"Zu welchem Teil einer Präsentation passt der Satz (<b>.+?</b>)\?", r"다음 문장은 발표의 어느 부분에 알맞은가? \1"),
    (r"Welcher Satz passt zum Teil <b>(.+?)</b>\?", lambda m: "<b>%s</b>(%s) 부분에 알맞은 문장은?" % (m.group(1), PRAES.get(m.group(1), m.group(1)))),
    (r"Was meint ([A-Z][a-z]+) zu[mr]? [^?]+\?", r"\1 씨는 이에 대해 어떻게 생각하는가?"),
    (r"Welches Argument nennt ([A-Z][a-z]+)\?", r"\1 씨가 드는 근거는?"),
    (r"Wer ist dagegen\?", r"반대하는 사람은?"),
    (r"Wer ist dafür\?", r"찬성하는 사람은?"),
    (r"Wozu benutzt man diesen Satz\?", r"이 문장은 무엇을 할 때 쓰는가?"),
    (r"Was sagen oder schreiben Sie\?", r"무엇이라고 말하거나 쓰는가?"),
    (r"Was antworten Sie\?", r"어떻게 대답하는가?"),
    (r"Welcher Satz ist richtig\?", r"바른 문장은?"),
    (r"Welcher Satz passt\?", r"알맞은 문장은?"),
    (r"Welcher Gruß passt am Ende\?", r"끝인사로 알맞은 것은?"),
    (r"Welcher Satz passt in einen <b>formellen</b> Brief\?", r"<b>격식 있는</b> 편지에 알맞은 문장은?"),
    (r"Welcher Satz passt in eine <b>informelle</b> E-Mail an (.+?)\?", r"„\1“ 상대에게 보내는 <b>친근한</b> 이메일에 알맞은 문장은?"),
    (r"Welche Anrede passt\?", r"알맞은 첫인사는?"),
    (r"Welcher Inhaltspunkt fehlt noch\?", r"아직 빠진 항목은?"),
    (r"^Aufgabe:", r"과제:"),
    (r"Wohin gehen Sie\?", r"어디로 가는가?"),
    (r"In welchen Raum gehen Sie\?", r"어느 방으로 가는가?"),
    (r"Ergänzen Sie das Perfekt:", r"Perfekt 형태를 넣으시오:"),
    (r"Ergänzen Sie das Präteritum:", r"과거형(Präteritum)을 넣으시오:"),
    (r"Ergänzen Sie das Passiv:", r"수동태를 넣으시오:"),
    (r"Ergänzen Sie den Genitiv \(Besitzer: ", r"2격(Genitiv) 형태를 넣으시오(소유자: "),
    (r"Ergänzen Sie den Konjunktiv II \((Bedingung|Wunsch|Folge|Vergangenheit|Bitte|Rat|Pflicht)\):",
     lambda m: "접속법 2식을 넣으시오(%s):" % KONJ[m.group(1)]),
    (r"Welches Partizip passt\?", r"알맞은 과거분사는?"),
    (r"Welches Relativpronomen passt\?", r"알맞은 관계대명사는?"),
    (r"Welches Reflexivpronomen passt\?", r"알맞은 재귀대명사는?"),
    (r"Welches Modalverb passt\?", r"알맞은 화법조동사는?"),
    (r"Welches Fragewort passt\?", r"알맞은 의문사는?"),
    (r"Welche Präposition passt\?", r"알맞은 전치사는?"),
    (r"Welcher Artikel passt\?", r"알맞은 관사는?"),
    (r"Welche Endung ist richtig\?", r"바른 어미는?"),
    (r"Welche Form passt\?", r"알맞은 형태는?"),
    (r"Welches Verb passt\?", r"알맞은 동사는?"),
    (r"Welches Wort hat \(fast\) die gleiche Bedeutung wie (<b>.+?</b>)\?", r"다음 낱말과 뜻이 (거의) 같은 것은? \1"),
    (r"Welches Wort passt\?", r"알맞은 낱말은?"),
    (r"Was passt\?", r"알맞은 것은?"),
])
for i, (p_, r_) in enumerate(RQ):
    RQ[i] = (re.compile(p_.pattern.replace("^", "(?:^|(?<=\\u2060)|(?<=> ))", 1) if p_.pattern.startswith("^") else p_.pattern), r_)
QLEFT = re.compile(r"gleiche Bedeutung|Was passt|passt\?|Ergänzen Sie|ist richtig\?|Welche[rs]? [A-ZÄÖÜ]\w+ (passt|ist)|Wer ist dafür|Wer ist dagegen|Was meint|Wozu |antworten Sie")
CH = {"Anzeige A": "광고 A", "Anzeige B": "광고 B", "Anzeige C": "광고 C", "Anzeige D": "광고 D", "Keine Anzeige passt.": "알맞은 광고 없음",
      "niemand": "아무도 없음", "Er ist dafür.": "찬성한다.", "Er ist dagegen.": "반대한다.", "Er ist noch unentschieden.": "아직 정하지 못했다.",
      "Er sieht Vor- und Nachteile.": "장단점을 다 본다.", "Sie ist dafür.": "찬성한다.", "Sie ist dagegen.": "반대한다.",
      "Sie ist noch unentschieden.": "아직 정하지 못했다.", "Sie sieht Vor- und Nachteile.": "장단점을 다 본다."}
CH.update(FUN)
CH.update({k: "%s (%s)" % (v, k) for k, v in TOPIC.items()})
CH.update({k: "%s (%s)" % (v, k) for k, v in PRAES.items()})


def choice(x):
    return CH.get(x, x)


ART = {"bestimmter": "정관사", "unbestimmter": "부정관사"}
RE[:0] = R([
    (r"^Am " + D_ + r": (.+?) Uhr\.$", lambda m: "%s: %s%s." % (DAY[m.group(1)], m.group(2), "" if ":" in m.group(2) else "시")),
    (r"^(bestimmter|unbestimmter) Artikel, " + K + ", " + G + r": Q\.$",
     lambda m: "%s, %s, %s: %s." % (ART[m.group(1)], CASE[m.group(2)], GR[m.group(3)], m.group(4))),
    (r"^Gleiches Subjekt in beiden Teilen → Q\.$", r"두 부분의 주어가 같음 → \1."),
    (r"^Verschiedene Subjekte → Q \+ Nebensatz\.$", r"주어가 다름 → \1 + 부문장."),
    (r"^Q / Q zeigt Gleichheit\.$", r"\1 / \2: 같은 정도를 나타낸다."),
    (r"^Die Bedeutung ist (" + "|".join(re.escape(v) for v in MODAL.values()) + r"): (.+)$", r"뜻: \1: „\2“"),
])

# "„X“ → Perfekt: …" before the general "Q → …" rule
RE[:0] = R([(r"^Q → Perfekt: (.+?)\.$", r"\1 → Perfekt: „\2“.")])
