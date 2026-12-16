# -*- coding: utf-8 -*-
"""
Small programs for computing worksheets: one tree, four ways to write it, and a runner that gives the output.
  Dialects: "py" (Python), "erl" (OCR Exam Reference Language, GCSE J277), "csp" (AP CSP exam reference sheet),
            "java" (AP Computer Science A).
  Statements: ("set", v, e) ("print", e) ("if", c, then, [(c, body)], else) ("for", v, a, b, body)   a..b inclusive
              ("while", c, body) ("until", body, c) (ERL do ... until) ("repeat", n, body) ("foreach", v, listname, body)
              ("func", name, [params], body) ("return", e) ("append", listname, e)
  Expressions: int, ("s", text), ("b", bool), ("v", name), ("op", op, a, b) op in + - * / DIV MOD == != < > <= >= AND OR,
               ("not", e), ("idx", listname, e) (index counted from 0; AP CSP shows it +1), ("len", name),
               ("call", f, [args]), ("list", [values])
  html(prog, d) -> "<span class='code'>…</span>"     run(prog, d) -> list of printed strings
"""
NB = " "
IND = NB * 4

PREC = {"OR": 1, "AND": 2, "==": 4, "!=": 4, "<": 4, ">": 4, "<=": 4, ">=": 4, "+": 5, "-": 5, "*": 6, "/": 6, "DIV": 6, "MOD": 6}
SYM = {
    "py": {"==": "==", "!=": "!=", "<=": "<=", ">=": ">=", "DIV": "//", "MOD": "%", "AND": "and", "OR": "or"},
    "erl": {"==": "==", "!=": "!=", "<=": "<=", ">=": ">=", "DIV": "DIV", "MOD": "MOD", "AND": "AND", "OR": "OR"},
    "csp": {"==": "=", "!=": "≠", "<=": "≤", ">=": "≥", "DIV": "DIV", "MOD": "MOD", "AND": "AND", "OR": "OR"},
    "java": {"==": "==", "!=": "!=", "<=": "<=", ">=": ">=", "DIV": "/", "MOD": "%", "AND": "&&", "OR": "||"},
    "blk": {"==": "=", "!=": "≠", "<=": "≤", ">=": "≥", "DIV": "÷", "MOD": "mod", "AND": "and", "OR": "or"},
}
LANG = {"py": "Python", "erl": "pseudocode", "csp": "pseudocode", "java": "Java"}


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def lit(x, d):
    if isinstance(x, bool):
        return ("True" if x else "False") if d == "py" else ("true" if x else "false")
    return str(x)


def ex(e, d, p=0):
    """expression -> text"""
    if isinstance(e, bool):
        return lit(e, d)
    if isinstance(e, int):
        return str(e) if e >= 0 else "-" + str(-e)
    if isinstance(e, float):
        return repr(e)
    k = e[0]
    if k == "blank":
        return "____"
    if k == "s":
        return '"%s"' % e[1]
    if k == "b":
        return lit(e[1], d)
    if k == "v":
        return e[1]
    if k == "list":
        vs = ", ".join(ex(x, d) for x in e[1])
        return "{" + vs + "}" if d == "java" else "[" + vs + "]"
    if k == "not":
        inner = ex(e[1], d, 9)
        return ("not " if d in ("py", "blk") else "!" if d == "java" else "NOT ") + inner
    if k == "idx":
        i = e[2]
        if d == "csp":
            i = i + 1 if isinstance(i, int) else ("op", "+", i, 1)
        return "%s[%s]" % (e[1], ex(i, d))
    if k == "len":
        return {"py": "len(%s)", "erl": "%s.length", "csp": "LENGTH(%s)", "java": "%s.length"}[d] % e[1]
    if k == "call":
        return "%s(%s)" % (e[1], ", ".join(ex(a, d) for a in e[2]))
    if k == "op":
        op, a, b = e[1], e[2], e[3]
        q = PREC[op]
        s = "%s %s %s" % (ex(a, d, q), SYM[d].get(op, op), ex(b, d, q + 1))
        return "(" + s + ")" if q < p else s
    raise ValueError(e)


def cond(c, d):
    s = ex(c, d)
    return "(" + s + ")" if d in ("csp", "java") else s


def jtype(v):
    return "boolean" if isinstance(v, bool) else "int" if isinstance(v, int) else "double" if isinstance(v, float) else "String" if isinstance(v, str) else "int[]"


def blk(prog, lv=0):
    """block-based (Scratch-like) text: set / change / say / repeat / if then else / repeat until"""
    out = []
    for s in prog:
        k = s[0]
        if k == "set":
            v, e = s[1], s[2]
            if isinstance(e, tuple) and e[0] == "op" and e[1] in "+-" and e[2] == ("v", v) and isinstance(e[3], int):
                out.append((lv, "change %s by %d" % (v, e[3] if e[1] == "+" else -e[3])))
            else:
                out.append((lv, "set %s to %s" % (v, ex(e, "blk"))))
        elif k == "print":
            out.append((lv, "say %s" % ex(s[1], "blk")))
        elif k == "repeat":
            out.append((lv, "repeat %s" % ex(s[1], "blk")))
            out += blk(s[2], lv + 1)
            out.append((lv, "end"))
        elif k == "while":
            out.append((lv, "repeat until %s" % ex(neg(s[1]), "blk")))
            out += blk(s[2], lv + 1)
            out.append((lv, "end"))
        elif k == "if":
            assert not s[3]
            out.append((lv, "if %s then" % ex(s[1], "blk")))
            out += blk(s[2], lv + 1)
            if s[4]:
                out.append((lv, "else"))
                out += blk(s[4], lv + 1)
            out.append((lv, "end"))
        else:
            out.append((lv, s[1]))                        # ("do", "move 10 steps")
    return out


def lines(prog, d, lv=0, decl=None, types=None):
    """statements -> [(indent, text)]"""
    if d == "blk":
        return blk(prog, lv)
    out = []
    decl = set() if decl is None else decl
    for s in prog:
        k = s[0]
        if k == "set":
            v, e = s[1], s[2]
            if d == "csp":
                out.append((lv, "%s ← %s" % (v, ex(e, d))))
            elif d == "java":
                t = ""
                if v not in decl:
                    decl.add(v)
                    t = (types or {}).get(v) or jtype(guess(e))
                    t += " "
                out.append((lv, "%s%s = %s;" % (t, v, ex(e, d))))
            elif d == "erl" and isinstance(e, tuple) and e[0] == "list" and v not in decl:
                decl.add(v)
                out.append((lv, "array %s = %s" % (v, ex(e, d))))
            else:
                out.append((lv, "%s = %s" % (v, ex(e, d))))
        elif k == "print":
            f = {"py": "print(%s)", "erl": "print(%s)", "csp": "DISPLAY(%s)", "java": "System.out.println(%s);"}[d]
            out.append((lv, f % ex(s[1], d)))
        elif k == "append":
            f = {"py": "%s.append(%s)", "erl": "%s.append(%s)", "csp": "APPEND(%s, %s)", "java": "%s.add(%s);"}[d]
            out.append((lv, f % (s[1], ex(s[2], d))))
        elif k == "return":
            f = {"py": "return %s", "erl": "return %s", "csp": "RETURN(%s)", "java": "return %s;"}[d]
            out.append((lv, f % ex(s[1], d)))
        elif k == "if":
            c, then, elifs, els = s[1], s[2], s[3], s[4]
            if d == "py":
                out.append((lv, "if %s:" % ex(c, d)))
                out += lines(then, d, lv + 1, decl, types)
                for c2, b2 in elifs:
                    out.append((lv, "elif %s:" % ex(c2, d)))
                    out += lines(b2, d, lv + 1, decl, types)
                if els:
                    out.append((lv, "else:"))
                    out += lines(els, d, lv + 1, decl, types)
            elif d == "erl":
                out.append((lv, "if %s then" % ex(c, d)))
                out += lines(then, d, lv + 1, decl, types)
                for c2, b2 in elifs:
                    out.append((lv, "elseif %s then" % ex(c2, d)))
                    out += lines(b2, d, lv + 1, decl, types)
                if els:
                    out.append((lv, "else"))
                    out += lines(els, d, lv + 1, decl, types)
                out.append((lv, "endif"))
            else:
                kw = "IF" if d == "csp" else "if"
                ew = "ELSE" if d == "csp" else "else"
                if d == "csp":
                    out.append((lv, "IF %s" % cond(c, d)))
                    out.append((lv, "{"))
                else:
                    out.append((lv, "%s %s" % (kw, cond(c, d)) + " {"))
                out += lines(then, d, lv + 1, decl, types)
                rest = list(elifs)
                tail = els
                while rest:
                    c2, b2 = rest.pop(0)
                    if d == "java":
                        out.append((lv, "} else if %s {" % cond(c2, d)))
                        out += lines(b2, d, lv + 1, decl, types)
                    else:                                  # AP CSP has no ELSE IF: nest it
                        out.append((lv, "}"))
                        out.append((lv, "ELSE"))
                        out.append((lv, "{"))
                        out += lines([("if", c2, b2, rest, tail)], d, lv + 1, decl, types)
                        rest, tail = [], None
                if tail:
                    if d == "csp":
                        out.append((lv, "}"))
                        out.append((lv, ew))
                        out.append((lv, "{"))
                    else:
                        out.append((lv, "} else {"))
                    out += lines(tail, d, lv + 1, decl, types)
                out.append((lv, "}"))
        elif k == "for":
            v, a, b, body = s[1], s[2], s[3], s[4]
            step = s[5] if len(s) > 5 else 1
            if d == "py":
                end = ex(("op", "+", b, 1), d) if not isinstance(b, int) else str(b + (1 if step > 0 else -1))
                args = ex(a, d) if a != 0 or step != 1 else ""
                if step != 1:
                    out.append((lv, "for %s in range(%s, %s, %s):" % (v, ex(a, d), end, step)))
                elif args:
                    out.append((lv, "for %s in range(%s, %s):" % (v, args, end)))
                else:
                    out.append((lv, "for %s in range(%s):" % (v, end)))
                out += lines(body, d, lv + 1, decl, types)
            elif d == "erl":
                out.append((lv, "for %s = %s to %s" % (v, ex(a, d), ex(b, d)) + (" step %d" % step if step != 1 else "")))
                out += lines(body, d, lv + 1, decl, types)
                out.append((lv, "next %s" % v))
            elif d == "java":
                inc = "%s++" % v if step == 1 else "%s--" % v if step == -1 else "%s += %d" % (v, step) if step > 0 else "%s -= %d" % (v, -step)
                cmp_ = "<=" if step > 0 else ">="
                out.append((lv, "for (int %s = %s; %s %s %s; %s) {" % (v, ex(a, d), v, cmp_, ex(b, d), inc)))
                out += lines(body, d, lv + 1, decl | {v}, types)
                out.append((lv, "}"))
            else:                                          # AP CSP has no counting loop: a counter and REPEAT
                assert step == 1 and isinstance(a, int) and isinstance(b, int)
                out.append((lv, "%s ← %s" % (v, a)))
                out.append((lv, "REPEAT %d TIMES" % (b - a + 1)))
                out.append((lv, "{"))
                out += lines(body + [("set", v, ("op", "+", ("v", v), 1))], d, lv + 1, decl, types)
                out.append((lv, "}"))
        elif k == "repeat":
            n, body = s[1], s[2]
            if d == "py":
                out.append((lv, "for _ in range(%s):" % ex(n, d)))
                out += lines(body, d, lv + 1, decl, types)
            elif d == "erl":
                out.append((lv, "for i = 1 to %s" % ex(n, d)))
                out += lines(body, d, lv + 1, decl, types)
                out.append((lv, "next i"))
            elif d == "java":
                out.append((lv, "for (int i = 0; i < %s; i++) {" % ex(n, d)))
                out += lines(body, d, lv + 1, decl, types)
                out.append((lv, "}"))
            else:
                out.append((lv, "REPEAT %s TIMES" % ex(n, d)))
                out.append((lv, "{"))
                out += lines(body, d, lv + 1, decl, types)
                out.append((lv, "}"))
        elif k == "while":
            c, body = s[1], s[2]
            if d == "py":
                out.append((lv, "while %s:" % ex(c, d)))
                out += lines(body, d, lv + 1, decl, types)
            elif d == "erl":
                out.append((lv, "while %s" % ex(c, d)))
                out += lines(body, d, lv + 1, decl, types)
                out.append((lv, "endwhile"))
            elif d == "java":
                out.append((lv, "while %s {" % cond(c, d)))
                out += lines(body, d, lv + 1, decl, types)
                out.append((lv, "}"))
            else:                                          # REPEAT UNTIL (the opposite test)
                out.append((lv, "REPEAT UNTIL %s" % cond(neg(c), d)))
                out.append((lv, "{"))
                out += lines(body, d, lv + 1, decl, types)
                out.append((lv, "}"))
        elif k == "until":
            body, c = s[1], s[2]
            assert d == "erl"
            out.append((lv, "do"))
            out += lines(body, d, lv + 1, decl, types)
            out.append((lv, "until %s" % ex(c, d)))
        elif k == "foreach":
            v, ln, body = s[1], s[2], s[3]
            if d == "py":
                out.append((lv, "for %s in %s:" % (v, ln)))
                out += lines(body, d, lv + 1, decl, types)
            elif d == "csp":
                out.append((lv, "FOR EACH %s IN %s" % (v, ln)))
                out.append((lv, "{"))
                out += lines(body, d, lv + 1, decl, types)
                out.append((lv, "}"))
            elif d == "java":
                out.append((lv, "for (int %s : %s) {" % (v, ln)))
                out += lines(body, d, lv + 1, decl | {v}, types)
                out.append((lv, "}"))
            else:                                          # ERL: by index
                out.append((lv, "for i = 0 to %s.length - 1" % ln))
                out += lines([("set", v, ("idx", ln, ("v", "i")))] + body, d, lv + 1, decl, types)
                out.append((lv, "next i"))
        elif k == "func":
            name, ps, body = s[1], s[2], s[3]
            if d == "py":
                out.append((lv, "def %s(%s):" % (name, ", ".join(ps))))
                out += lines(body, d, lv + 1, set(), types)
            elif d == "erl":
                out.append((lv, "function %s(%s)" % (name, ", ".join(ps))))
                out += lines(body, d, lv + 1, set(), types)
                out.append((lv, "endfunction"))
            elif d == "java":
                out.append((lv, "public static int %s(%s) {" % (name, ", ".join("int " + p for p in ps))))
                out += lines(body, d, lv + 1, set(ps), types)
                out.append((lv, "}"))
            else:
                out.append((lv, "PROCEDURE %s(%s)" % (name, ", ".join(ps))))
                out.append((lv, "{"))
                out += lines(body, d, lv + 1, set(), types)
                out.append((lv, "}"))
        else:
            raise ValueError(s)
    return out


def neg(c):
    flip = {"<": ">=", ">": "<=", "<=": ">", ">=": "<", "==": "!=", "!=": "=="}
    if isinstance(c, tuple) and c[0] == "op" and c[1] in flip:
        return ("op", flip[c[1]], c[2], c[3])
    return ("not", c)


def guess(e):
    if isinstance(e, bool) or (isinstance(e, tuple) and e[0] == "b"):
        return True
    if isinstance(e, int):
        return 1
    if isinstance(e, tuple) and e[0] == "s":
        return "x"
    if isinstance(e, tuple) and e[0] == "list":
        return [1]
    if isinstance(e, tuple) and e[0] == "op" and e[1] in ("==", "!=", "<", ">", "<=", ">=", "AND", "OR"):
        return True
    if isinstance(e, tuple) and e[0] == "op" and e[1] == "/":
        return 1.0
    return 1


def html(prog, d, numbered=False):
    L = lines(prog, d)
    rows = []
    for i, (lv, t) in enumerate(L):
        rows.append(("%02d%s" % (i + 1, NB * 2) if numbered else "") + IND * lv + esc(t).replace(" ", NB))
    return "<span class='code'>" + "<br>".join(rows) + "</span>"


def nlines(prog, d):
    return len(lines(prog, d))


# ------------------------------------------------------------ running
class Stop(Exception):
    pass


class Ret(Exception):
    def __init__(self, v):
        self.v = v


def show(v, d):
    if isinstance(v, bool):
        return ("True" if v else "False") if d == "py" else ("true" if v else "false")
    if isinstance(v, float):
        return repr(v) if d in ("py", "java") else (str(int(v)) if v.is_integer() else repr(v))
    if isinstance(v, list):
        return "[" + ", ".join(show(x, d) for x in v) + "]"
    return str(v)


def run(prog, d, limit=2000):
    env, out, fn, steps = {}, [], {}, [0]

    def ev(e):
        if isinstance(e, (bool, int, float)):
            return e
        k = e[0]
        if k in ("s", "b"):
            return e[1]
        if k == "v":
            return env[e[1]]
        if k == "list":
            return [ev(x) for x in e[1]]
        if k == "not":
            return not ev(e[1])
        if k == "idx":
            return env[e[1]][ev(e[2])]
        if k == "len":
            return len(env[e[1]])
        if k == "call":
            f = fn[e[1]]
            save = dict(env)
            for p, a in zip(f[2], e[2]):
                env[p] = ev(a)
            try:
                block(f[3])
                r = None
            except Ret as R:
                r = R.v
            env.clear()
            env.update(save)
            return r
        op, a, b = e[1], ev(e[2]), ev(e[3])
        if op == "+":
            if isinstance(a, str) or isinstance(b, str):
                return str(show(a, d)) + str(show(b, d))
            return a + b
        if op == "-":
            return a - b
        if op == "*":
            return a * b
        if op == "/":
            if d == "java" and isinstance(a, int) and isinstance(b, int):
                return int(a / b)
            return a / b
        if op == "DIV":
            return int(a / b) if d == "java" else a // b
        if op == "MOD":
            return a % b
        return {"==": a == b, "!=": a != b, "<": a < b, ">": a > b, "<=": a <= b, ">=": a >= b,
                "AND": a and b, "OR": a or b}[op]

    def block(b):
        for s in b:
            steps[0] += 1
            if steps[0] > limit:
                raise Stop()
            k = s[0]
            if k == "set":
                env[s[1]] = ev(s[2])
            elif k == "print":
                out.append(show(ev(s[1]), d))
            elif k == "append":
                env[s[1]].append(ev(s[2]))
            elif k == "return":
                raise Ret(ev(s[1]))
            elif k == "if":
                if ev(s[1]):
                    block(s[2])
                else:
                    for c2, b2 in s[3]:
                        if ev(c2):
                            block(b2)
                            break
                    else:
                        if s[4]:
                            block(s[4])
            elif k == "for":
                step = s[5] if len(s) > 5 else 1
                i, b = ev(s[2]), ev(s[3])
                while (i <= b) if step > 0 else (i >= b):
                    env[s[1]] = i
                    block(s[4])
                    i += step
                if d == "csp":
                    env[s[1]] = i
            elif k == "repeat":
                for _ in range(ev(s[1])):
                    block(s[2])
            elif k == "while":
                while ev(s[1]):
                    block(s[2])
                    steps[0] += 1
                    if steps[0] > limit:
                        raise Stop()
            elif k == "until":
                while True:
                    block(s[1])
                    if ev(s[2]):
                        break
            elif k == "foreach":
                for x in list(env[s[2]]):
                    env[s[1]] = x
                    block(s[3])
            elif k == "func":
                fn[s[1]] = s
            elif k == "do":
                out.append("do:" + s[1])
    block(prog)
    return out


def V(n):
    return ("v", n)


def O(op, a, b):
    return ("op", op, a, b)
