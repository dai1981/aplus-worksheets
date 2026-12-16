# -*- coding: utf-8 -*-
"""
Extra question forms for calculation drills (written multiplication, division, addition, subtraction).
Every maker returns (question, answer, [wrong answers], explanation) or None; the caller wraps it with its own mcq.

  mk = calc_var.maker(R, "tw", "mul", gen, num)    gen(R) -> (a, b) operands for the drill
  kinds: "digit" (missing digit □), "operand" (missing number □), "right" (which calculation is right),
         "estimate" (closest round number), "check" (which calculation checks the answer)

Languages: tw (also used for cn after conversion), kr, fr, de, se.
"""

SYM = {
    "tw": {"mul": "×", "div": "÷", "add": "＋", "sub": "－", "eq": "＝"},
    "kr": {"mul": "×", "div": "÷", "add": "+", "sub": "−", "eq": "="},
    "fr": {"mul": "×", "div": "÷", "add": "+", "sub": "−", "eq": "="},
    "de": {"mul": "·", "div": ":", "add": "+", "sub": "−", "eq": "="},
    "se": {"mul": "×", "div": ":", "add": "+", "sub": "−", "eq": "="},
    "th": {"mul": "×", "div": "÷", "add": "+", "sub": "−", "eq": "="},
    "vi": {"mul": "×", "div": ":", "add": "+", "sub": "−", "eq": "="},
    "id": {"mul": "×", "div": ":", "add": "+", "sub": "−", "eq": "="},
    "nl": {"mul": "×", "div": ":", "add": "+", "sub": "−", "eq": "="},
    "it": {"mul": "×", "div": ":", "add": "+", "sub": "−", "eq": "="},
}

DSEP = {"tw": ".", "kr": ".", "th": ".", "fr": ",", "de": ",", "se": ",", "vi": ",", "id": ",", "nl": ",", "it": ","}

T = {
    "tw": {
        "digit": "□ 裡應該填哪一個數字？ {e}",
        "digit_e": "把數字放回去算算看：{full}。",
        "operand": "□ 是多少？ {e}",
        "operand_e": "用相反的算法找 □：{inv}。",
        "right": "下面哪一個算式算對了？",
        "right_e": "正確的是 {good}。其他算式有常見的錯誤（忘了進位、位數對錯等）。",
        "estimate": "用估算，{e} 大約是多少？",
        "estimate_e": "先取概數再算：{est}。實際答案是 {exact}，和 {ans} 差不多。",
        "check": "下面哪一個算式可以用來驗算 {e}？",
        "check_e": "用相反的算法驗算：{good}。",
        "rem": "……",
    },
    "kr": {
        "digit": "□ 안에 알맞은 숫자는? {e}",
        "digit_e": "숫자를 넣어 계산해 보면 {full}입니다.",
        "operand": "□ 안에 알맞은 수는? {e}",
        "operand_e": "거꾸로 계산하여 □를 구합니다: {inv}.",
        "right": "다음 중 계산이 바른 것은?",
        "right_e": "바르게 계산한 것은 {good}입니다. 나머지는 받아올림을 빠뜨리는 등 자주 하는 실수입니다.",
        "estimate": "{e}의 값을 어림한 것으로 가장 알맞은 것은?",
        "estimate_e": "어림셈: {est}. 실제 값은 {exact}으로 {ans}에 가깝습니다.",
        "check": "다음 중 {e}의 계산이 맞는지 확인하는 식은?",
        "check_e": "거꾸로 계산하여 확인합니다: {good}.",
        "rem": " … ",
    },
    "fr": {
        "digit": "Quel chiffre manque à la place de □ ? {e}",
        "digit_e": "On remet le chiffre et on vérifie : {full}.",
        "operand": "Quel nombre manque à la place de □ ? {e}",
        "operand_e": "On utilise l’opération inverse : {inv}.",
        "right": "Quel calcul est juste ?",
        "right_e": "Le calcul juste est {good}. Les autres contiennent des erreurs fréquentes (retenue oubliée, décalage oublié…).",
        "estimate": "Quel est le meilleur ordre de grandeur du résultat de {e} ?",
        "estimate_e": "On calcule avec des nombres ronds : {est}. Le résultat exact, {exact}, est proche de {ans}.",
        "check": "Quel calcul permet de vérifier {e} ?",
        "check_e": "On vérifie avec l’opération inverse : {good}.",
        "rem": " reste ",
    },
    "de": {
        "digit": "Welche Ziffer gehört in das Kästchen □? {e}",
        "digit_e": "Setze die Ziffer ein und rechne nach: {full}.",
        "operand": "Welche Zahl gehört in das Kästchen □? {e}",
        "operand_e": "Rechne mit der Umkehraufgabe: {inv}.",
        "right": "Welche Rechnung ist richtig?",
        "right_e": "Richtig ist {good}. Die anderen enthalten typische Fehler (Übertrag vergessen, falsch gestellt …).",
        "estimate": "Mache einen Überschlag: Welches Ergebnis passt ungefähr zu {e}?",
        "estimate_e": "Überschlag mit runden Zahlen: {est}. Das genaue Ergebnis {exact} liegt in der Nähe von {ans}.",
        "check": "Mit welcher Rechnung kannst du {e} überprüfen?",
        "check_e": "Mit der Umkehraufgabe: {good}.",
        "rem": " Rest ",
    },
    "se": {
        "digit": "Vilken siffra ska stå i rutan □? {e}",
        "digit_e": "Sätt in siffran och räkna: {full}.",
        "operand": "Vilket tal ska stå i rutan □? {e}",
        "operand_e": "Räkna baklänges: {inv}.",
        "right": "Vilken uträkning är rätt?",
        "right_e": "Rätt är {good}. De andra innehåller vanliga fel (glömd minnessiffra, fel uppställning …).",
        "estimate": "Gör ett överslag: Vilket svar passar ungefär till {e}?",
        "estimate_e": "Överslag med runda tal: {est}. Det exakta svaret {exact} ligger nära {ans}.",
        "check": "Vilken uträkning kan du använda för att kontrollera {e}?",
        "check_e": "Kontrollera med motsatt räknesätt: {good}.",
        "rem": " rest ",
    },
}

T["th"] = {
    "digit": "ตัวเลขใน □ คือเลขใด {e}",
    "digit_e": "ใส่ตัวเลขแล้วคำนวณดู: {full}",
    "operand": "จำนวนใน □ คือจำนวนใด {e}",
    "operand_e": "ใช้การดำเนินการตรงข้ามหา □: {inv}",
    "right": "ข้อใดคำนวณถูกต้อง",
    "right_e": "ข้อที่ถูกคือ {good} ข้ออื่นมีข้อผิดพลาดที่พบบ่อย เช่น ลืมทด หรือใส่จุดผิดตำแหน่ง",
    "estimate": "ประมาณผลลัพธ์ของ {e} ได้ใกล้เคียงกับข้อใดมากที่สุด",
    "estimate_e": "ใช้ค่าประมาณ: {est} ผลลัพธ์จริงคือ {exact} ใกล้เคียงกับ {ans}",
    "check": "ข้อใดใช้ตรวจคำตอบของ {e} ได้",
    "check_e": "ตรวจด้วยการดำเนินการตรงข้าม: {good}",
    "point": "ถ้า {base} แล้ว {e} เท่ากับเท่าใด",
    "point_e": "ทศนิยมรวมกัน {k} ตำแหน่ง จึงได้ {e2}",
    "rem": " เศษ {r}",
}
T["vi"] = {
    "digit": "Chữ số thích hợp điền vào ô □ là: {e}",
    "digit_e": "Điền chữ số vào rồi tính lại: {full}.",
    "operand": "Số thích hợp điền vào ô □ là: {e}",
    "operand_e": "Dùng phép tính ngược để tìm □: {inv}.",
    "right": "Phép tính nào sau đây đúng?",
    "right_e": "Phép tính đúng là {good}. Các phép tính khác mắc lỗi thường gặp (quên nhớ, đặt sai dấu phẩy…).",
    "estimate": "Ước lượng kết quả của {e}, số nào gần nhất?",
    "estimate_e": "Làm tròn rồi tính: {est}. Kết quả đúng là {exact}, gần với {ans}.",
    "check": "Phép tính nào dùng để thử lại {e}?",
    "check_e": "Thử lại bằng phép tính ngược: {good}.",
    "point": "Biết {base}. Vậy {e} bằng bao nhiêu?",
    "point_e": "Hai thừa số có tất cả {k} chữ số ở phần thập phân nên {e2}.",
    "rem": " (dư {r})",
}
T["id"] = {
    "digit": "Perhatikan: {e}. Angka berapa yang hilang di kotak □?",
    "digit_e": "Masukkan angkanya lalu hitung: {full}.",
    "operand": "Perhatikan: {e}. Berapakah nilai □?",
    "operand_e": "Gunakan operasi kebalikannya: {inv}.",
    "right": "Perhitungan manakah yang benar?",
    "right_e": "Yang benar adalah {good}. Yang lain memuat kesalahan yang sering terjadi (lupa menyimpan, salah meletakkan koma, …).",
    "estimate": "Taksiran yang paling tepat untuk hasil {e} adalah …",
    "estimate_e": "Bulatkan dulu lalu hitung: {est}. Hasil sebenarnya {exact}, dekat dengan {ans}.",
    "check": "Perhitungan manakah yang dapat dipakai untuk memeriksa {e}?",
    "check_e": "Periksa dengan operasi kebalikannya: {good}.",
    "point": "Jika {base}, maka {e} = …",
    "point_e": "Jumlah angka di belakang koma ada {k}, jadi {e2}.",
    "rem": " sisa {r}",
}
T["nl"] = {
    "digit": "Welk cijfer hoort op de plaats van □? {e}",
    "digit_e": "Vul het cijfer in en reken na: {full}.",
    "operand": "Welk getal hoort op de plaats van □? {e}",
    "operand_e": "Reken terug met de omgekeerde som: {inv}.",
    "right": "Welke som is goed uitgerekend?",
    "right_e": "Goed is {good}. In de andere zitten veelgemaakte fouten (onthouden vergeten, komma verkeerd …).",
    "estimate": "Schat de uitkomst van {e}. Welk antwoord ligt het dichtst bij?",
    "estimate_e": "Rond eerst af: {est}. De echte uitkomst {exact} ligt dicht bij {ans}.",
    "check": "Met welke som kun je {e} controleren?",
    "check_e": "Controleer met de omgekeerde som: {good}.",
    "point": "Je weet: {base}. Hoeveel is dan {e}?",
    "point_e": "Samen staan er {k} cijfers achter de komma, dus {e2}.",
    "rem": " rest {r}",
}
T["it"] = {
    "digit": "Quale cifra va al posto di □? {e}",
    "digit_e": "Inserisci la cifra e controlla: {full}.",
    "operand": "Quale numero va al posto di □? {e}",
    "operand_e": "Usa l’operazione inversa: {inv}.",
    "right": "Quale calcolo è giusto?",
    "right_e": "È giusto {good}. Negli altri ci sono errori frequenti (prestito dimenticato, virgola al posto sbagliato…).",
    "estimate": "Fai una stima: quale risultato è più vicino a {e}?",
    "estimate_e": "Arrotonda e calcola: {est}. Il risultato esatto, {exact}, è vicino a {ans}.",
    "check": "Quale calcolo serve per fare la prova di {e}?",
    "check_e": "Si fa la prova con l’operazione inversa: {good}.",
    "point": "Sapendo che {base}, quanto fa {e}?",
    "point_e": "In tutto ci sono {k} cifre dopo la virgola, quindi {e2}.",
    "rem": " con resto {r}",
}
T["tw"]["point"] = "已知 {base}，那麼 {e} 是多少？"
T["tw"]["point_e"] = "被乘數和乘數一共有 {k} 位小數，所以 {e2}。"
T["kr"]["point"] = "{base}입니다. {e}의 값은?"
T["kr"]["point_e"] = "곱하는 두 수의 소수점 아래 자리 수의 합이 {k}이므로 {e2}입니다."
T["fr"]["point"] = "On sait que {base}. Combien fait {e} ?"
T["fr"]["point_e"] = "Il y a en tout {k} chiffres après la virgule, donc {e2}."
T["de"]["point"] = "Es gilt {base}. Wie viel ist dann {e}?"
T["de"]["point_e"] = "Zusammen gibt es {k} Nachkommastellen, also {e2}."
T["se"]["point"] = "Du vet att {base}. Hur mycket är då {e}?"
T["se"]["point_e"] = "Tillsammans finns {k} decimaler, alltså {e2}."


def _calc(op, a, b):
    return {"mul": a * b, "add": a + b, "sub": a - b, "div": a // b}[op]


def _no_carry_add(a, b):
    s, c, out = "", 0, 0
    A, B = str(a)[::-1], str(b)[::-1]
    for i in range(max(len(A), len(B))):
        d = (int(A[i]) if i < len(A) else 0) + (int(B[i]) if i < len(B) else 0)
        s = str(d % 10) + s
    return int(s)


def _abs_sub(a, b):
    A, B = str(a)[::-1], str(b)[::-1]
    s = ""
    for i in range(len(A)):
        x, y = int(A[i]), int(B[i]) if i < len(B) else 0
        s = str(abs(x - y)) + s
    return int(s)


def _no_carry_mul(a, m):
    s = str(a)
    return int(str(int(s[0]) * m) + "".join(str(int(d) * m % 10) for d in s[1:]))


def _mistakes(op, a, b):
    v = _calc(op, a, b)
    if op == "mul":
        out = [_no_carry_mul(a, b) if b < 10 else None, a * (b - 1), v + 10, v - 10, v + 100]
        if b >= 10:
            t, u = divmod(b, 10)
            out += [a * u + a * t, a * u + a * t * 10 // 10 * 10 // 10]
    elif op == "add":
        out = [_no_carry_add(a, b), v + 10, v - 10, v + 100, v - 1]
    elif op == "sub":
        out = [_abs_sub(a, b), v + 10, v - 10, v + 100, v + 1]
    else:
        out = [v + 1, v - 1, v * 10, v + 10, v // 10]
    return [x for x in out if x is not None and x > 0 and x != v]


class Maker:
    def __init__(self, R, lang, op, gen, num, kinds=("digit", "operand", "right", "estimate", "check")):
        self.R, self.L, self.op, self.gen, self.num, self.kinds = R, lang, op, gen, num, kinds
        self.s = SYM[lang]
        self.t = T[lang]

    def expr(self, a, b, res=None, r=0):
        s = self.s
        e = "%s %s %s" % (a if isinstance(a, str) else self.num(a), s[self.op], b if isinstance(b, str) else self.num(b))
        if res is not None:
            e += " %s %s" % (s["eq"], res if isinstance(res, str) else self.num(res))
            if r:
                rm = self.t["rem"]
                if "{r}" in rm:
                    e += rm.format(r=self.num(r))
                else:
                    e += (rm.strip() if self.L == "tw" else rm) + self.num(r)
        return e

    def __call__(self):
        R = self.R
        ab = self.gen(R)
        if not ab:
            return None
        a, b = ab
        k = R.choice(self.kinds)
        return getattr(self, "k_" + k)(a, b)

    def _res(self, a, b):
        if self.op == "div":
            return a // b, a % b
        return _calc(self.op, a, b), 0

    def _full(self, a, b):
        v, r = self._res(a, b)
        return self.expr(a, b, v, r)

    # missing digit in the result (or the first operand)
    def k_digit(self, a, b):
        R = self.R
        v, r = self._res(a, b)
        tgt = R.choice(["res", "a"]) if v >= 10 else "a"
        x = v if tgt == "res" else a
        f = self.num(x)
        pos = [k for k, ch in enumerate(f) if ch.isdigit()]
        if len(pos) < 2:
            return None
        k = R.choice(pos)
        d = int(f[k])
        shown = f[:k] + "□" + f[k + 1:]
        if tgt == "res":
            e = self.expr(a, b, shown, r)
        else:
            e = self.expr(shown, b, v, r)
        wr = [(d + j) % 10 for j in (1, 9, 2, 8, 3, 5)]
        if k == pos[0]:
            wr = [y for y in wr if y != 0]
        return (self.t["digit"].format(e=e), str(d), [str(y) for y in wr if y != d], self.t["digit_e"].format(full=self._full(a, b)))

    # missing operand
    def k_operand(self, a, b):
        R = self.R
        v, r = self._res(a, b)
        op = self.op
        s = self.s
        if op == "div" and r:
            return None
        if R.random() < 0.5:
            ans, e = a, self.expr("□", b, v)
            inv = {"mul": (v, "div", b), "add": (v, "sub", b), "sub": (v, "add", b), "div": (v, "mul", b)}[op]
        else:
            ans, e = b, self.expr(a, "□", v)
            inv = {"mul": (v, "div", a), "add": (v, "sub", a), "sub": (a, "sub", v), "div": (a, "div", v)}[op]
        inv_s = "%s %s %s %s %s" % (self.num(inv[0]), s[inv[2 - 1]] if False else s[inv[1]], self.num(inv[2]), s["eq"], self.num(ans))
        wr = [ans + 1, ans - 1, ans + 10, ans * 10, ans - 10, v]
        return (self.t["operand"].format(e=e), self.num(ans), [self.num(x) for x in wr if x > 0 and x != ans], self.t["operand_e"].format(inv=inv_s))

    # which calculation is right
    def k_right(self, a, b):
        R = self.R
        v, r = self._res(a, b)
        good = self.expr(a, b, v, r)
        bad = []
        for x in _mistakes(self.op, a, b):
            bad.append(self.expr(a, b, x, r))
        if self.op == "div":
            if r:
                bad.append(self.expr(a, b, v, r + b if r + b < 10 else r - 1 if r > 1 else r + 1))
            bad.append(self.expr(a, b, v - 1, r + b) if v > 1 else None)
        bad = [x for x in bad if x and x != good]
        R.shuffle(bad)
        return (self.t["right"], good, bad, self.t["right_e"].format(good=good))

    # reasonable estimate
    def k_estimate(self, a, b):
        op = self.op

        def rd1(x):
            p = 10 ** (len(str(x)) - 1)
            return int(round(x / p)) * p
        if op == "mul":
            ea, eb = rd1(a), (b if b < 10 else rd1(b))
            est = ea * eb
        elif op == "div":
            if a < b * 10:
                return None
            q = a // b
            p = 10 ** (len(str(q)) - 1)
            eq_ = int(round(q / p)) * p
            ea, eb = eq_ * b, b
            est = eq_
        else:
            st = max(10, 10 ** (len(str(max(a, b))) - 2))
            ea, eb = int(round(a / st)) * st, int(round(b / st)) * st
            est = _calc(op, ea, eb)
            if est <= 0:
                return None
        if est < 10 or est == _calc(op, a, b):
            return None
        e1 = "%s %s %s %s %s" % (self.num(ea), self.s[op], self.num(eb), self.s["eq"], self.num(est))
        v, r = self._res(a, b)
        wr = [est * 10, est // 10 if est >= 100 else est * 100, est * 2]
        return (self.t["estimate"].format(e=self.expr(a, b)), self.num(est), [self.num(x) for x in wr if x != est],
                self.t["estimate_e"].format(est=e1, exact=self.num(v), ans=self.num(est)))

    # which calculation checks it
    def k_check(self, a, b):
        R = self.R
        v, r = self._res(a, b)
        s = self.s
        n = self.num
        e = self.expr(a, b, v, r)
        if self.op == "mul":
            good = "%s %s %s %s %s" % (n(v), s["div"], n(b), s["eq"], n(a))
            bad = ["%s %s %s %s %s" % (n(v), s["mul"], n(b), s["eq"], n(v * b)), "%s %s %s %s %s" % (n(v), s["sub"], n(b), s["eq"], n(v - b)),
                   "%s %s %s %s %s" % (n(a), s["add"], n(b), s["eq"], n(a + b))]
        elif self.op == "div":
            good = "%s %s %s %s %s %s %s" % (n(b), s["mul"], n(v), s["add"], n(r), s["eq"], n(a)) if r else "%s %s %s %s %s" % (n(b), s["mul"], n(v), s["eq"], n(a))
            bad = ["%s %s %s %s %s" % (n(a), s["mul"], n(b), s["eq"], n(a * b)), "%s %s %s %s %s" % (n(v), s["add"], n(b), s["eq"], n(v + b)),
                   ("%s %s %s %s %s %s %s" % (n(b), s["mul"], n(v), s["sub"], n(r), s["eq"], n(b * v - r))) if r else "%s %s %s %s %s" % (n(a), s["sub"], n(b), s["eq"], n(a - b))]
        elif self.op == "add":
            good = "%s %s %s %s %s" % (n(v), s["sub"], n(b), s["eq"], n(a))
            bad = ["%s %s %s %s %s" % (n(v), s["add"], n(b), s["eq"], n(v + b)), "%s %s %s %s %s" % (n(v), s["add"], n(a), s["eq"], n(v + a)),
                   "%s %s %s %s %s" % (n(max(a, b)), s["sub"], n(min(a, b)), s["eq"], n(abs(a - b)))]
        else:
            good = "%s %s %s %s %s" % (n(v), s["add"], n(b), s["eq"], n(a))
            bad = ["%s %s %s %s %s" % (n(a), s["add"], n(b), s["eq"], n(a + b)), "%s %s %s %s %s" % (n(v), s["sub"], n(b), s["eq"], n(v - b)) if v > b else "%s %s %s %s %s" % (n(b), s["sub"], n(v), s["eq"], n(b - v)),
                   "%s %s %s %s %s" % (n(a), s["sub"], n(v), s["eq"], n(b)) + " " + s["add"] + " 1"]
            bad[2] = "%s %s %s %s %s" % (n(a), s["add"], n(v), s["eq"], n(a + v))
        return (self.t["check"].format(e=e), good, bad, self.t["check_e"].format(good=good))


def maker(R, lang, op, gen, num, kinds=("digit", "operand", "right", "estimate", "check")):
    return Maker(R, lang, op, gen, num, kinds)


def wrap(mcq, mk):
    """calc_var maker -> item maker for an engine whose mcq(q, correct, wrongs, e)"""
    def f():
        x = mk()
        if not x:
            return None
        return mcq(*x)
    f.__name__ = "calc_var"
    return f


# ------------------------------------------------------------ decimals
from fractions import Fraction as _F


def _places(x):
    x = _F(x)
    for p in range(9):
        if (x * 10 ** p).denominator == 1:
            return p
    return None


class DecMaker:
    """Decimal drills: gen(R) -> (A, B) as Fractions (A × B, or A ÷ B with an exact result).
    kinds: digit, right, point, estimate, check"""

    def __init__(self, R, lang, op, gen, num, kinds=("digit", "right", "point", "estimate", "check")):
        self.R, self.L, self.op, self.gen, self.num, self.kinds = R, lang, op, gen, num, kinds
        self.s, self.t, self.sep = SYM[lang], T[lang], DSEP[lang]

    def d(self, x):
        x = _F(x)
        p = _places(x)
        if p is None or x < 0:
            return None
        n = int(x * 10 ** p)
        q, r = divmod(n, 10 ** p)
        out = self.num(q)
        if p:
            out += self.sep + str(r).zfill(p)
        return out

    def e(self, a, b, op=None, res=None):
        op = op or self.op
        A = a if isinstance(a, str) else self.d(a)
        B = b if isinstance(b, str) else self.d(b)
        out = "%s %s %s" % (A, self.s[op], B)
        if res is not None:
            out += " %s %s" % (self.s["eq"], res if isinstance(res, str) else self.d(res))
        return out

    def val(self, a, b, op=None):
        op = op or self.op
        return {"mul": a * b, "div": a / b, "add": a + b, "sub": a - b}[op]

    def __call__(self):
        ab = self.gen(self.R)
        if not ab:
            return None
        a, b = _F(ab[0]), _F(ab[1])
        v = self.val(a, b)
        if _places(v) is None or v <= 0:
            return None
        k = self.R.choice(self.kinds)
        try:
            return getattr(self, "k_" + k)(a, b, v)
        except (TypeError, ZeroDivisionError):
            return None

    def _uniq(self, good, cands):
        out = []
        for c in cands:
            if c is None or c <= 0 or c == good or _places(c) is None or _places(c) > 6:
                continue
            if c not in out:
                out.append(c)
        return out

    def k_digit(self, a, b, v):
        R = self.R
        tgt = R.choice(["res", "a"])
        x = v if tgt == "res" else a
        f = self.d(x)
        pos = [i for i, ch in enumerate(f) if ch.isdigit()]
        if len(pos) < 2:
            return None
        i = R.choice(pos)
        dg = int(f[i])
        shown = f[:i] + "□" + f[i + 1:]
        e = self.e(a, b, res=shown) if tgt == "res" else self.e(shown, b, res=v)
        wr = [(dg + j) % 10 for j in (1, 9, 2, 8, 3, 5)]
        if i == pos[0] and len(pos) > 1 and f[pos[0] + 1:pos[0] + 2] != self.sep:
            wr = [y for y in wr if y != 0]
        return (self.t["digit"].format(e=e), str(dg), [str(y) for y in wr if y != dg],
                self.t["digit_e"].format(full=self.e(a, b, res=v)))

    def _shifts(self, a, b, v):
        pa, pb = _places(a), _places(b)
        out = [v * 10, v / 10, v / 100, v * 100]
        if self.op == "mul":
            n = v * 10 ** (pa + pb)            # the whole-number product
            out.append(n / 10 ** max(pa, pb))  # counted places like in addition
        return out

    def k_right(self, a, b, v):
        R = self.R
        good = self.e(a, b, res=v)
        c = self._uniq(v, self._shifts(a, b, v) + [v + _F(1, 10 ** max(1, _places(v) or 1))])
        R.shuffle(c)
        bad = [self.e(a, b, res=x) for x in c[:4]]
        return (self.t["right"], good, bad, self.t["right_e"].format(good=good))

    def k_point(self, a, b, v):
        pa, pb = _places(a), _places(b)
        if self.op == "mul":
            if pa + pb == 0:
                return None
            A, B = int(a * 10 ** pa), int(b * 10 ** pb)
            k = pa + pb
        else:
            if pa == 0 or _places(b):
                return None
            A, B = int(a * 10 ** pa), int(b)
            if A % B:
                return None
            k = pa
        base = self.e(A, B, res=self.val(_F(A), _F(B)))
        e = self.e(a, b)
        c = self._uniq(v, self._shifts(a, b, v))
        return (self.t["point"].format(base=base, e=e), self.d(v), [self.d(x) for x in c],
                self.t["point_e"].format(k=k, e2=self.e(a, b, res=v)))

    def k_estimate(self, a, b, v):
        def rd(x):
            if x >= 10:
                p = 10 ** (len(str(int(x))) - 1)
                return int(round(x / p)) * p
            return int(round(x))
        if self.op == "mul":
            ea, eb = rd(a), rd(b)
            if not ea or not eb:
                return None
            est = ea * eb
        else:
            eb = b if _places(b) == 0 else rd(b)
            if not eb:
                return None
            q = int(round(v))
            if q < 2:
                return None
            ea, est = q * eb, q
        if est == v or est < 2:
            return None
        e1 = "%s %s %s %s %s" % (self.num(int(ea)), self.s[self.op], self.d(eb), self.s["eq"], self.num(int(est)))
        wr = [est * 10, est * 100, _F(est, 10)]
        return (self.t["estimate"].format(e=self.e(a, b)), self.d(est), [self.d(x) for x in self._uniq(_F(est), wr)],
                self.t["estimate_e"].format(est=e1, exact=self.d(v), ans=self.d(est)))

    def k_check(self, a, b, v):
        if self.op == "mul":
            good = self.e(v, b, "div", a)
            bad = [self.e(v, b, "mul", v * b), self.e(a, b, "add", a + b), self.e(v, b, "add", v + b)]
        else:
            good = self.e(v, b, "mul", a)
            bad = [self.e(a, b, "mul", a * b), self.e(v, b, "add", v + b), self.e(a, b, "add", a + b)]
        bad = [x for x in bad if x and "None" not in x and x != good]
        return (self.t["check"].format(e=self.e(a, b, res=v)), good, bad, self.t["check_e"].format(good=good))


def dmaker(R, lang, op, gen, num, kinds=("digit", "right", "point", "estimate", "check")):
    return DecMaker(R, lang, op, gen, num, kinds)


class LiveR:
    """Random proxy for engines that replace module.R on each unit (seed())"""

    def __init__(self, mod, attr="R"):
        self._m, self._a = mod, attr

    def __getattr__(self, n):
        return getattr(getattr(self._m, self._a), n)
