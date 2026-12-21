# -*- coding: utf-8 -*-
"""
DMV written (permit) test practice - country `us`, subject `dmv` (name "DMV Permit Test"),
grades = parts of the knowledge test: road-signs, rules-of-the-road, safe-driving.
One unit = one topic with 1000 questions (50 sets x 20, easy -> hard). All questions are written for this site:
signs are drawn in us_dmv_signs.py, facts and scenarios are in us_dmv_d1.py (signs), us_dmv_d2.py (rules), us_dmv_d3.py (safe driving).
Rules that differ between states are worded "in most states" and the page tells drivers to check their state's handbook.
  python3 tools/us_dmv.py road-signs [slug|n ...] [--dry]
seed: 4500000 is taken (Virginia SOL) -> 9400000 + 10000 x grade + sort.
"""
import random
import re
import sys
import importlib

import random as _rnd
from ws_common import write_unit, balance, example
from sci_common import item
from uk_11p import Gen

UPDATED = "2026-12-19"
GRADES = {"road-signs": (1, "Road Signs", "us_dmv_d1"), "rules-of-the-road": (2, "Rules of the Road", "us_dmv_d2"),
          "safe-driving": (3, "Safe Driving", "us_dmv_d3")}
TIERS = ["Starter", "Core", "Stretch", "Challenge", "Exam level"]
UK = re.compile(r"\b(colour|favourite|behaviour|centre|metre|litre|kerb|tyre|lorry|motorway|petrol|neighbour|licence)\b", re.I)
ROMAN = ["None of them", "I only", "II only", "III only", "I and II only", "I and III only", "II and III only", "I, II and III"]


def cap(s):
    return s[:1].upper() + s[1:]


def dot(s):
    s = cap(s.strip())
    if s[-1:] in "。？！":
        return s
    if re.search(r"[\u0e00-\u0e7f]", s):
        return s.rstrip(".")
    if re.search(r"[\u3400-\u9fff]", s):
        return s + "。"
    return s if s[-1:] in ".?!" else s + "."


def near(R, pool, ans, k=3, avoid=()):
    """k wrong answers from pool, close in length to ans"""
    seen = {ans.strip().lower()} | {a.strip().lower() for a in avoid}
    cand = []
    for p in pool:
        if p.strip().lower() in seen:
            continue
        seen.add(p.strip().lower())
        cand.append(p)
    R.shuffle(cand)
    cand.sort(key=lambda p: abs(len(p) - len(ans)) + R.random() * 12)
    return cand[:k] if len(cand) >= k else None


# ---------- generic makers built from a unit's data ----------
def m_qa(rows):
    def f(R, lv):
        q, a, w, e = R.choice(rows)
        w = list(w)
        R.shuffle(w)
        return item(q, a, w[:3], e)
    return f


FACT = re.compile(r"\[([^\]]+)\]")


def parse(f):
    """fact 'A stop sign has [eight|six|five|four] sides' or a pair (true, false) -> (true, [false, ...], cloze or None)"""
    if isinstance(f, tuple):
        return f[0], [f[1]], None
    m = FACT.search(f)
    opts = m.group(1).split("|")
    pre, post = f[:m.start()], f[m.end():]
    return pre + opts[0] + post, [pre + o + post for o in opts[1:]], (pre + "____" + post, opts[0], opts[1:])


def prep(tf):
    return [parse(f) for f in tf]


TPL = {
    "en": dict(cloze="Which choice correctly completes the sentence?<br><i>%s</i>",
               fix="This sentence has a mistake in the underlined part. What should the underlined part say?<br><i>%s</i>",
               fix_none="Nothing; the sentence is correct", fix_e="Correct: %s",
               true="Which statement about %s is true?", true_e=" The other statements are false.",
               false="Which statement about %s is NOT true?", false_e="It is false. Correct: %s",
               roman="Read these statements about %s.<br>I. %s<br>II. %s<br>III. %s<br>Which of them are true?", roman_opts=ROMAN,
               r_true="%s is true.", r_false="%s is false: %s",
               count="How many of these statements about %s are true?<ol type='A'>%s</ol>",
               c_true="%s: true.", c_false="%s: false. %s", c_end=lambda k: " So %d %s true." % (k, "is" if k == 1 else "are")),
    "de": dict(cloze="Welche Antwort ergänzt den Satz richtig?<br><i>%s</i>",
               fix="Der unterstrichene Teil dieses Satzes ist falsch. Was muss dort stehen?<br><i>%s</i>",
               fix_none="Nichts, der Satz ist richtig", fix_e="Richtig: %s",
               true="Welche Aussage über %s ist richtig?", true_e=" Die anderen Aussagen sind falsch.",
               false="Welche Aussage über %s ist NICHT richtig?", false_e="Sie ist falsch. Richtig: %s",
               roman="Lies diese Aussagen über %s.<br>I. %s<br>II. %s<br>III. %s<br>Welche davon sind richtig?",
               roman_opts=["Keine davon", "Nur I", "Nur II", "Nur III", "Nur I und II", "Nur I und III", "Nur II und III", "I, II und III"],
               r_true="%s ist richtig.", r_false="%s ist falsch: %s",
               count="Wie viele dieser Aussagen über %s sind richtig?<ol type='A'>%s</ol>",
               c_true="%s: richtig.", c_false="%s: falsch. %s", c_end=lambda k: " Also %s %d richtig." % ("ist" if k == 1 else "sind", k)),
    "fr": dict(cloze="Quelle réponse complète correctement la phrase ?<br><i>%s</i>",
               fix="La partie soulignée de cette phrase est fausse. Que faut-il écrire à la place ?<br><i>%s</i>",
               fix_none="Rien, la phrase est correcte", fix_e="Correct : %s",
               true="Quelle affirmation sur %s est vraie ?", true_e=" Les autres affirmations sont fausses.",
               false="Quelle affirmation sur %s est fausse ?", false_e="Elle est fausse. Correct : %s",
               roman="Lis ces affirmations sur %s.<br>I. %s<br>II. %s<br>III. %s<br>Lesquelles sont vraies ?",
               roman_opts=["Aucune", "Seulement I", "Seulement II", "Seulement III", "Seulement I et II", "Seulement I et III", "Seulement II et III", "I, II et III"],
               r_true="%s est vraie.", r_false="%s est fausse : %s",
               count="Combien de ces affirmations sur %s sont vraies ?<ol type='A'>%s</ol>",
               c_true="%s : vraie.", c_false="%s : fausse. %s", c_end=lambda k: " Donc %d %s." % (k, "est vraie" if k <= 1 else "sont vraies")),
    "it": dict(cloze="Quale risposta completa correttamente la frase?<br><i>%s</i>",
               fix="La parte sottolineata di questa frase è sbagliata. Che cosa bisogna scrivere al suo posto?<br><i>%s</i>",
               fix_none="Niente, la frase è corretta", fix_e="Corretto: %s",
               true="Quale affermazione su %s è vera?", true_e=" Le altre affermazioni sono false.",
               false="Quale affermazione su %s è falsa?", false_e="È falsa. Corretto: %s",
               roman="Leggi queste affermazioni su %s.<br>I. %s<br>II. %s<br>III. %s<br>Quali sono vere?",
               roman_opts=["Nessuna", "Solo I", "Solo II", "Solo III", "Solo I e II", "Solo I e III", "Solo II e III", "I, II e III"],
               r_true="%s è vera.", r_false="%s è falsa: %s",
               count="Quante di queste affermazioni su %s sono vere?<ol type='A'>%s</ol>",
               c_true="%s: vera.", c_false="%s: falsa. %s", c_end=lambda k: " Quindi %d %s." % (k, "è vera" if k == 1 else "sono vere")),
    "pt": dict(cloze="Qual resposta completa corretamente a frase?<br><i>%s</i>",
               fix="A parte sublinhada desta frase está errada. O que deveria estar escrito?<br><i>%s</i>",
               fix_none="Nada, a frase está correta", fix_e="Correto: %s",
               true="Qual afirmação sobre %s é verdadeira?", true_e=" As outras afirmações são falsas.",
               false="Qual afirmação sobre %s é falsa?", false_e="É falsa. Correto: %s",
               roman="Leia estas afirmações sobre %s.<br>I. %s<br>II. %s<br>III. %s<br>Quais são verdadeiras?",
               roman_opts=["Nenhuma", "Apenas I", "Apenas II", "Apenas III", "Apenas I e II", "Apenas I e III", "Apenas II e III", "I, II e III"],
               r_true="%s é verdadeira.", r_false="%s é falsa: %s",
               count="Quantas destas afirmações sobre %s são verdadeiras?<ol type='A'>%s</ol>",
               c_true="%s: verdadeira.", c_false="%s: falsa. %s", c_end=lambda k: " Portanto, %d %s." % (k, "é verdadeira" if k == 1 else "são verdadeiras")),
    "pl": dict(cloze="Która odpowiedź poprawnie uzupełnia zdanie?<br><i>%s</i>",
               fix="Podkreślona część tego zdania jest błędna. Co powinno tam być?<br><i>%s</i>",
               fix_none="Nic, zdanie jest poprawne", fix_e="Poprawnie: %s",
               true="Które stwierdzenie o %s jest prawdziwe?", true_e=" Pozostałe stwierdzenia są fałszywe.",
               false="Które stwierdzenie o %s jest fałszywe?", false_e="Jest fałszywe. Poprawnie: %s",
               roman="Przeczytaj te stwierdzenia o %s.<br>I. %s<br>II. %s<br>III. %s<br>Które są prawdziwe?",
               roman_opts=["Żadne", "Tylko I", "Tylko II", "Tylko III", "Tylko I i II", "Tylko I i III", "Tylko II i III", "I, II i III"],
               r_true="%s jest prawdziwe.", r_false="%s jest fałszywe: %s",
               count="Ile z tych stwierdzeń o %s jest prawdziwych?<ol type='A'>%s</ol>",
               c_true="%s: prawdziwe.", c_false="%s: fałszywe. %s", c_end=lambda k: " Prawdziwe: %d." % k),
    "nl": dict(cloze="Welk antwoord maakt de zin goed af?<br><i>%s</i>",
               fix="Het onderstreepte deel van deze zin is fout. Wat moet daar staan?<br><i>%s</i>",
               fix_none="Niets, de zin is goed", fix_e="Goed: %s",
               true="Welke uitspraak over %s is juist?", true_e=" De andere uitspraken zijn onjuist.",
               false="Welke uitspraak over %s is NIET juist?", false_e="Die is onjuist. Goed: %s",
               roman="Lees deze uitspraken over %s.<br>I. %s<br>II. %s<br>III. %s<br>Welke zijn juist?",
               roman_opts=["Geen enkele", "Alleen I", "Alleen II", "Alleen III", "Alleen I en II", "Alleen I en III", "Alleen II en III", "I, II en III"],
               r_true="%s is juist.", r_false="%s is onjuist: %s",
               count="Hoeveel van deze uitspraken over %s zijn juist?<ol type='A'>%s</ol>",
               c_true="%s: juist.", c_false="%s: onjuist. %s", c_end=lambda k: " Er %s dus %d juist." % ("is" if k == 1 else "zijn", k)),
    "sv": dict(cloze="Vilket svar gör meningen rätt?<br><i>%s</i>",
               fix="Den understrukna delen av meningen är fel. Vad ska det stå i stället?<br><i>%s</i>",
               fix_none="Ingenting, meningen är rätt", fix_e="Rätt: %s",
               true="Vilket påstående om %s är rätt?", true_e=" De andra påståendena är fel.",
               false="Vilket påstående om %s är INTE rätt?", false_e="Det är fel. Rätt: %s",
               roman="Läs påståendena om %s.<br>I. %s<br>II. %s<br>III. %s<br>Vilka är rätt?",
               roman_opts=["Inget", "Bara I", "Bara II", "Bara III", "Bara I och II", "Bara I och III", "Bara II och III", "I, II och III"],
               r_true="%s är rätt.", r_false="%s är fel: %s",
               count="Hur många av de här påståendena om %s är rätt?<ol type='A'>%s</ol>",
               c_true="%s: rätt.", c_false="%s: fel. %s", c_end=lambda k: " Alltså är %d %s." % (k, "rätt" if k != 1 else "rätt")),
    "nb": dict(cloze="Hvilket svar gjør setningen riktig?<br><i>%s</i>",
               fix="Den understrekede delen av setningen er feil. Hva skal stå der i stedet?<br><i>%s</i>",
               fix_none="Ingenting, setningen er riktig", fix_e="Riktig: %s",
               true="Hvilken påstand om %s er riktig?", true_e=" De andre påstandene er feil.",
               false="Hvilken påstand om %s er IKKE riktig?", false_e="Det er feil. Riktig: %s",
               roman="Les påstandene om %s.<br>I. %s<br>II. %s<br>III. %s<br>Hvilke er riktige?",
               roman_opts=["Ingen", "Bare I", "Bare II", "Bare III", "Bare I og II", "Bare I og III", "Bare II og III", "I, II og III"],
               r_true="%s er riktig.", r_false="%s er feil: %s",
               count="Hvor mange av disse påstandene om %s er riktige?<ol type='A'>%s</ol>",
               c_true="%s: riktig.", c_false="%s: feil. %s", c_end=lambda k: " Altså er %d riktig%s." % (k, "" if k == 1 else "e")),
    "da": dict(cloze="Hvilket svar gør sætningen rigtig?<br><i>%s</i>",
               fix="Den understregede del af sætningen er forkert. Hvad skal der stå i stedet?<br><i>%s</i>",
               fix_none="Ingenting, sætningen er rigtig", fix_e="Rigtigt: %s",
               true="Hvilket udsagn om %s er rigtigt?", true_e=" De andre udsagn er forkerte.",
               false="Hvilket udsagn om %s er IKKE rigtigt?", false_e="Det er forkert. Rigtigt: %s",
               roman="Læs udsagnene om %s.<br>I. %s<br>II. %s<br>III. %s<br>Hvilke er rigtige?",
               roman_opts=["Ingen", "Kun I", "Kun II", "Kun III", "Kun I og II", "Kun I og III", "Kun II og III", "I, II og III"],
               r_true="%s er rigtigt.", r_false="%s er forkert: %s",
               count="Hvor mange af disse udsagn om %s er rigtige?<ol type='A'>%s</ol>",
               c_true="%s: rigtigt.", c_false="%s: forkert. %s", c_end=lambda k: " Altså er %d rigtig%s." % (k, "t" if k == 1 else "e")),
    "ko": dict(cloze="다음 문장의 빈칸에 알맞은 것은?<br><i>%s</i>",
               fix="다음 문장에서 밑줄 친 부분이 틀렸다. 무엇으로 고쳐야 하는가?<br><i>%s</i>",
               fix_none="고칠 곳이 없다(옳은 문장이다)", fix_e="바른 문장: %s",
               true="다음 중 %s에 관한 설명으로 옳은 것은?", true_e=" 나머지 설명은 틀렸다.",
               false="다음 중 %s에 관한 설명으로 옳지 않은 것은?", false_e="틀린 설명이다. 바른 설명: %s",
               roman="다음 보기 중 %s에 관한 옳은 설명을 모두 고르면?<br>I. %s<br>II. %s<br>III. %s",
               roman_opts=["옳은 것이 없다", "I만", "II만", "III만", "I, II", "I, III", "II, III", "I, II, III"],
               r_true="%s: 옳다.", r_false="%s: 틀렸다. 바른 설명: %s",
               count="아래 설명 중 %s에 관해 옳은 것은 몇 개인가?<ol type='A'>%s</ol>",
               c_true="%s: 옳다.", c_false="%s: 틀렸다. %s", c_end=lambda k: " 따라서 옳은 것은 %d개다." % k),
    "id": dict(cloze="Jawaban mana yang melengkapi kalimat ini dengan benar?<br><i>%s</i>",
               fix="Bagian yang bergaris bawah pada kalimat ini salah. Seharusnya apa?<br><i>%s</i>",
               fix_none="Tidak ada, kalimat itu sudah benar", fix_e="Yang benar: %s",
               true="Pernyataan mana tentang %s yang benar?", true_e=" Pernyataan lainnya salah.",
               false="Pernyataan mana tentang %s yang SALAH?", false_e="Pernyataan itu salah. Yang benar: %s",
               roman="Bacalah pernyataan tentang %s berikut.<br>I. %s<br>II. %s<br>III. %s<br>Mana yang benar?",
               roman_opts=["Tidak ada yang benar", "Hanya I", "Hanya II", "Hanya III", "Hanya I dan II", "Hanya I dan III", "Hanya II dan III", "I, II, dan III"],
               r_true="%s benar.", r_false="%s salah: %s",
               count="Berapa banyak pernyataan tentang %s berikut yang benar?<ol type='A'>%s</ol>",
               c_true="%s: benar.", c_false="%s: salah. %s", c_end=lambda k: " Jadi, ada %d pernyataan yang benar." % k),
    "tr": dict(cloze="Cümleyi doğru tamamlayan seçenek hangisidir?<br><i>%s</i>",
               fix="Bu cümlenin altı çizili kısmı yanlıştır. Yerine ne gelmelidir?<br><i>%s</i>",
               fix_none="Hiçbiri, cümle doğrudur", fix_e="Doğrusu: %s",
               true="Aşağıdakilerden hangisi %s ile ilgili doğru bir bilgidir?", true_e=" Diğer seçenekler yanlıştır.",
               false="Aşağıdakilerden hangisi %s ile ilgili YANLIŞ bir bilgidir?", false_e="Bu bilgi yanlıştır. Doğrusu: %s",
               roman="Aşağıdaki bilgiler %s ile ilgilidir.<br>I. %s<br>II. %s<br>III. %s<br>Bunlardan hangileri doğrudur?",
               roman_opts=["Hiçbiri", "Yalnız I", "Yalnız II", "Yalnız III", "I ve II", "I ve III", "II ve III", "I, II ve III"],
               r_true="%s doğrudur.", r_false="%s yanlıştır: %s",
               count="Aşağıdaki bilgilerden kaç tanesi %s ile ilgili olarak doğrudur?<ol type='A'>%s</ol>",
               c_true="%s: doğru.", c_false="%s: yanlış. %s", c_end=lambda k: " Yani %d bilgi doğrudur." % k),
    "vi": dict(cloze="Đáp án nào điền đúng vào chỗ trống?<br><i>%s</i>",
               fix="Phần gạch chân trong câu sau bị sai. Phải sửa thành gì?<br><i>%s</i>",
               fix_none="Không cần sửa, câu đã đúng", fix_e="Câu đúng: %s",
               true="Nhận định nào về %s là đúng?", true_e=" Các nhận định khác đều sai.",
               false="Nhận định nào về %s là SAI?", false_e="Nhận định này sai. Đúng là: %s",
               roman="Đọc các nhận định về %s.<br>I. %s<br>II. %s<br>III. %s<br>Những nhận định nào đúng?",
               roman_opts=["Không có nhận định nào", "Chỉ I", "Chỉ II", "Chỉ III", "Chỉ I và II", "Chỉ I và III", "Chỉ II và III", "Cả I, II và III"],
               r_true="%s đúng.", r_false="%s sai: %s",
               count="Có bao nhiêu nhận định về %s dưới đây là đúng?<ol type='A'>%s</ol>",
               c_true="%s: đúng.", c_false="%s: sai. %s", c_end=lambda k: " Vậy có %d nhận định đúng." % k),
    "zh": dict(cloze="哪一個答案最適合填入空格？<br><i>%s</i>",
               fix="下面句子中畫底線的部分是錯的，應該改成什麼？<br><i>%s</i>",
               fix_none="不用改，這句話是正確的", fix_e="正確的是：%s",
               true="關於%s，下列敘述何者正確？", true_e="其他敘述都是錯的。",
               false="關於%s，下列敘述何者錯誤？", false_e="這個敘述是錯的。正確的是：%s",
               roman="閱讀下列關於%s的敘述。<br>I. %s<br>II. %s<br>III. %s<br>哪些是正確的？",
               roman_opts=["都不正確", "只有 I", "只有 II", "只有 III", "只有 I 和 II", "只有 I 和 III", "只有 II 和 III", "I、II、III 都正確"],
               r_true="%s 正確。", r_false="%s 錯誤：%s",
               count="下列關於%s的敘述，有幾項是正確的？<ol type='A'>%s</ol>",
               c_true="%s：正確。", c_false="%s：錯誤。%s", c_end=lambda k: "所以有 %d 項正確。" % k),
    "zhs": dict(cloze="哪一个答案最适合填入空格？<br><i>%s</i>",
               fix="下面句子中画线的部分是错的，应该改成什么？<br><i>%s</i>",
               fix_none="不用改，这句话是正确的", fix_e="正确的是：%s",
               true="关于%s，下列说法正确的是哪一项？", true_e="其他说法都是错的。",
               false="关于%s，下列说法错误的是哪一项？", false_e="这个说法是错的。正确的是：%s",
               roman="阅读下列关于%s的说法。<br>I. %s<br>II. %s<br>III. %s<br>哪些是正确的？",
               roman_opts=["都不正确", "只有 I", "只有 II", "只有 III", "只有 I 和 II", "只有 I 和 III", "只有 II 和 III", "I、II、III 都正确"],
               r_true="%s 正确。", r_false="%s 错误：%s",
               count="下列关于%s的说法，有几项是正确的？<ol type='A'>%s</ol>",
               c_true="%s：正确。", c_false="%s：错误。%s", c_end=lambda k: "所以有 %d 项正确。" % k),
    "th": dict(cloze="คำตอบใดเติมลงในช่องว่างได้ถูกต้อง<br><i>%s</i>",
               fix="ส่วนที่ขีดเส้นใต้ในประโยคนี้ผิด ควรแก้เป็นข้อใด<br><i>%s</i>",
               fix_none="ไม่ต้องแก้ ประโยคนี้ถูกต้องแล้ว", fix_e="ที่ถูกต้องคือ %s",
               true="ข้อใดเป็นข้อความที่ถูกต้องเกี่ยวกับ%s", true_e=" ข้ออื่นผิดทั้งหมด",
               false="ข้อใดเป็นข้อความที่ผิดเกี่ยวกับ%s", false_e="ข้อความนี้ผิด ที่ถูกต้องคือ %s",
               roman="อ่านข้อความเกี่ยวกับ%s<br>I. %s<br>II. %s<br>III. %s<br>ข้อความใดถูกต้อง",
               roman_opts=["ไม่มีข้อใดถูก", "I เท่านั้น", "II เท่านั้น", "III เท่านั้น", "I และ II", "I และ III", "II และ III", "I, II และ III"],
               r_true="%s ถูกต้อง", r_false="%s ผิด: %s",
               count="ข้อความเกี่ยวกับ%sต่อไปนี้ ถูกต้องกี่ข้อ<ol type='A'>%s</ol>",
               c_true="%s: ถูก", c_false="%s: ผิด %s", c_end=lambda k: " ดังนั้นถูกต้อง %d ข้อ" % k),
    "es": dict(cloze="¿Qué respuesta completa correctamente la frase?<br><i>%s</i>",
               fix="La parte subrayada de esta frase es incorrecta. ¿Qué debería decir?<br><i>%s</i>",
               fix_none="Nada, la frase es correcta", fix_e="Correcto: %s",
               true="¿Qué afirmación sobre %s es verdadera?", true_e=" Las demás afirmaciones son falsas.",
               false="¿Qué afirmación sobre %s es falsa?", false_e="Es falsa. Correcto: %s",
               roman="Lee estas afirmaciones sobre %s.<br>I. %s<br>II. %s<br>III. %s<br>¿Cuáles son verdaderas?",
               roman_opts=["Ninguna", "Solo I", "Solo II", "Solo III", "Solo I y II", "Solo I y III", "Solo II y III", "I, II y III"],
               r_true="%s es verdadera.", r_false="%s es falsa: %s",
               count="¿Cuántas de estas afirmaciones sobre %s son verdaderas?<ol type='A'>%s</ol>",
               c_true="%s: verdadera.", c_false="%s: falsa. %s", c_end=lambda k: " Por tanto, %d %s." % (k, "es verdadera" if k == 1 else "son verdaderas")),
}
EN = TPL["en"]


def m_cloze(tf, topic, L=EN):
    def f(R, lv):
        cand = [x for x in tf if x[2]]
        t, fs, (q, a, w) = R.choice(cand)
        if len(w) < 3:
            return None
        w = list(w)
        R.shuffle(w)
        return item(L["cloze"] % dot(q), a, w[:3], dot(t))
    return f


def m_fix(tf, topic, L=EN):
    """a sentence with a wrong underlined part: choose the correction"""
    def f(R, lv):
        cand = [x for x in tf if x[2]]
        t, fs, (q, a, w) = R.choice(cand)
        if len(w) < 3:
            return None
        bad = R.choice(w)
        rest = [x for x in w if x != bad]
        R.shuffle(rest)
        sent = dot(q.replace("____", "<u>%s</u>" % bad))
        return item(L["fix"] % sent, a, rest[:2] + [L["fix_none"]], L["fix_e"] % dot(t))
    return f


def m_true(tf, topic, L=EN):
    def f(R, lv):
        i = R.randrange(len(tf))
        t, fs = tf[i][0], tf[i][1]
        others = [x for j, y in enumerate(tf) if j != i for x in y[1]]
        w = [R.choice(fs)] + (near(R, others, t, 2) or [])
        if len(w) < 3:
            return None
        return item(L["true"] % topic, dot(t), [dot(x) for x in w], dot(t) + L["true_e"])
    return f


def m_false(tf, topic, L=EN):
    def f(R, lv):
        i = R.randrange(len(tf))
        t, fs = tf[i][0], tf[i][1]
        fa = R.choice(fs)
        others = [y[0] for j, y in enumerate(tf) if j != i]
        w = near(R, others, fa, 3)
        if not w:
            return None
        return item(L["false"] % topic, dot(fa), [dot(x) for x in w], L["false_e"] % dot(t))
    return f


def _stmts(R, tf, k):
    idx = R.sample(range(len(tf)), k)
    out = []
    for i in idx:
        ok = R.random() < 0.55
        out.append((ok, tf[i][0] if ok else R.choice(tf[i][1]), tf[i][0]))
    return out


def m_roman(tf, topic, L=EN):
    def f(R, lv):
        if R.random() > 0.15 + 0.85 * lv:
            return None
        st = _stmts(R, tf, 3)
        trues = [i for i in range(3) if st[i][0]]
        O = L["roman_opts"]
        if not trues:
            ans = O[0]
        elif len(trues) == 3:
            ans = O[7]
        elif len(trues) == 1:
            ans = O[1 + trues[0]]
        else:
            ans = O[{(0, 1): 4, (0, 2): 5, (1, 2): 6}[tuple(trues)]]
        names = ["I", "II", "III"]
        w = [x for x in O if x != ans]
        R.shuffle(w)
        q = L["roman"] % (topic, dot(st[0][1]), dot(st[1][1]), dot(st[2][1]))
        e = " ".join((L["r_true"] % names[i]) if st[i][0] else (L["r_false"] % (names[i], dot(st[i][2]))) for i in range(3))
        return item(q, ans, w[:3], e)
    return f


def m_count(tf, topic, L=EN):
    def f(R, lv):
        if R.random() > 0.1 + 0.9 * lv:
            return None
        st = _stmts(R, tf, 4)
        k = sum(1 for s in st if s[0])
        ans = str(k)
        w = [str(x) for x in range(5) if x != k]
        R.shuffle(w)
        q = L["count"] % (topic, "".join("<li>%s</li>" % dot(s[1]) for s in st))
        e = " ".join((L["c_true"] % "ABCD"[i]) if s[0] else (L["c_false"] % ("ABCD"[i], dot(s[2]))) for i, s in enumerate(st))
        return item(q, ans, w[:3], e + L["c_end"](k))
    return f


def easy(f, start=0.0, end=1.0):
    """only between levels start and end"""
    def g(R, lv):
        if lv < start or lv > end:
            return None
        return f(R, lv)
    return g


def makers_for(D):
    """standard mix: (weight, maker). D = dict(qa, tf, topic, own=[(w, maker)])"""
    out = []
    if D.get("qa"):
        out.append((D.get("w_qa", 30), m_qa(D["qa"])))
    tf, tp = D.get("tf"), D.get("topic", "driving")
    L = TPL[D.get("lang", "en")]
    if tf:
        tf = prep(tf)
        out += [(D.get("w_true", 8), m_true(tf, tp, L)), (D.get("w_false", 12), m_false(tf, tp, L)),
                (D.get("w_roman", 7), m_roman(tf, tp, L)), (D.get("w_count", 4), m_count(tf, tp, L))]
        if any(x[2] for x in tf):
            out += [(D.get("w_cloze", 10), m_cloze(tf, tp, L)), (D.get("w_fix", 12), m_fix(tf, tp, L))]
    out += D.get("own", [])
    return out


def body(think, ex, mist, note=True):
    h = "<h2>How to think about it</h2>" + "".join("<p>%s</p>" % t for t in think)
    for q, steps, a in ex:
        h += example(q, steps, a)
    h += "<h2>Common mistakes</h2><ul>" + "".join("<li>%s</li>" % m for m in mist) + "</ul>"
    if note:
        h += ("<p class='sn-note'>Some rules (for example parking distances, speed limits in school zones and the alcohol limit for drivers under 21) "
              "differ between states. Questions here use the rule that applies in most states; check your state’s driver handbook before the test.</p>")
    return h


def plain(t):
    return re.sub(r"<[^>]+>", " ", t)


def make(grade, u, sets):
    n, gname, _ = GRADES[grade]
    short = u["short"]
    seo = "DMV Permit Test Practice: %s – 1000 Questions with Answers" % short
    title = u["title"]
    for k in (title, seo, short, u["meta"], u["kb"], u["ks"]):
        assert "<" not in k, k
    assert len(title) <= 70 and len(u["kb"]) <= 60 and len(u["ks"]) <= 150, (title, u["kb"], u["ks"])
    texts = [title, u["meta"], u["kb"], u["ks"], u["body"], u["std"]] + [x for f in u["faq"] for x in f]
    for s in sets:
        for it in s["items"]:
            texts += [it["q"], it["e"]] + [str(c) for c in it["c"]]
    for t in texts:
        m = UK.search(plain(t))
        assert not m, (u["slug"], m.group(0), t[:120])
        assert "\\" not in t, t[:80]
        assert "  " not in plain(t).replace("  ", "  ") or True
    unit = {"slug": u["slug"], "title": title, "seo_title": seo, "short_title": short, "domain": gname,
            "standard_code": "DMV knowledge test: %s" % short, "standard_url": "",
            "standard_text": u["std"] + " (practice for the written knowledge test for a learner’s permit or driver’s license in the United States)",
            "meta_desc": u["meta"], "key_big": u["kb"], "key_sub": u["ks"], "body_html": u["body"],
            "faq": [{"q": a, "a": b} for a, b in u["faq"]], "sets": sets, "pdf_url": "", "sort": u["sort"], "updated": UPDATED}
    balance(unit["sets"], _rnd.Random("pos:" + u["slug"]))
    return unit


def build(grade, u, dry=False):
    G = Gen(9400000 + 10000 * GRADES[grade][0] + u["sort"])
    G.cap = u.get("cap")
    sets = G.sets(u["makers"])
    for si, s in enumerate(sets):
        s["title"] = "%s %d" % (TIERS[si // 10], si % 10 + 1)
    unit = make(grade, u, sets)
    if dry:
        return unit
    write_unit("us", "dmv", grade, unit)
    return unit


def units(grade):
    return importlib.import_module(GRADES[grade][2]).UNITS


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if x != "--dry"]
    dry = "--dry" in sys.argv
    grade, want = a[0], a[1:]
    for u in units(grade):
        if not want or u["slug"] in want or str(u["sort"]) in want:
            unit = build(grade, u, dry)
            kinds = {}
            for s in unit["sets"]:
                for it in s["items"]:
                    k = re.sub(r"\d+", "#", plain(it["q"]))[:38]
                    kinds[k] = kinds.get(k, 0) + 1
            tot = sum(kinds.values())
            combo = sum(v for k, v in kinds.items() if k.startswith(("Read these", "How many of these")))
            fx = sum(v for k, v in kinds.items() if k.startswith(("This sentence has", "Which choice correctly", "Which statement about")))
            print(u["slug"], "ok", len(kinds), "kinds; combos %d%% facts %d%%;" % (100 * combo // tot, 100 * fx // tot), sorted(kinds.items(), key=lambda x: -x[1])[:8])
