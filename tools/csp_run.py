# -*- coding: utf-8 -*-
"""Runs AP CSP exam pseudocode (reference sheet) by turning it into Python; used by guide_cs.py verify."""
import re

LIB = '''
import random, sys
class L(list):
    def _i(s, i):
        if isinstance(i, bool) or not isinstance(i, int) or not 1 <= i <= len(s): raise IndexError("index %s, length %d" % (i, len(s)))
        return i - 1
    def __getitem__(s, i): return list.__getitem__(s, s._i(i))
    def __setitem__(s, i, v): list.__setitem__(s, s._i(i), v)
    def __str__(s): return "[" + ", ".join(_t(x) if not isinstance(x, str) else '"%s"' % x for x in list(s)) + "]"
def _t(v):
    if isinstance(v, bool): return "true" if v else "false"
    if isinstance(v, float): return "%g" % v if v != int(v) else str(int(v))
    return str(v)
def _v(v): return L(list(v)) if isinstance(v, L) else v
_o = []
def DISPLAY(v): _o.append(_t(v))
def APPEND(a, v): list.append(a, v)
def INSERT(a, i, v):
    if i != len(a) + 1: a._i(i)
    list.insert(a, i - 1, v)
def REMOVE(a, i): list.__delitem__(a, a._i(i))
def LENGTH(a): return len(a)
def RANDOM(a, b): return random.randint(a, b)
def INPUT():
    x = input()
    try: return int(x)
    except ValueError: return x
true, false = True, False
'''


def expr(e):
    parts = re.split(r'("[^"]*")', e)
    for k in range(0, len(parts), 2):
        p = parts[k]
        p = re.sub(r"(?<![<>=!])=(?!=)", "==", p).replace("≠", "!=").replace("≥", ">=").replace("≤", "<=").replace("−", "-")
        p = re.sub(r"\bMOD\b", "%", p); p = re.sub(r"\bAND\b", " and ", p); p = re.sub(r"\bOR\b", " or ", p); parts[k] = re.sub(r"\bNOT\b", " not ", p)
    s = "".join(parts); out, st, q = "", [], False
    for i, c in enumerate(s):
        if c == '"': q = not q
        if not q and c == "[":
            idx = bool(re.search(r"[\w\])]\s?$", out)) and not re.search(r"\b(and|or|not|in)\s*$", out); st.append(idx); out += "[" if idx else "L(["
        elif not q and c == "]": out += "]" if st.pop() else "])"
        else: out += c
    return out.strip()


def to_py(code):
    out, d, last = [], 0, False
    def put(x): out.append("    " * d + x)
    for ln in code.split("\n"):
        s = re.sub(r"\s*//.*", "", ln).strip()
        while s.startswith("}"):
            if last: put("pass")
            d -= 1; s = s[1:].strip(); last = False
        if not s or s == "{": continue
        end = 0
        op = s.endswith("{")
        m = re.match(r"^(.*?)\{(.*)\}$", s)
        body = None
        if m: s, body = m.group(1).strip(), m.group(2).strip()
        elif op: s = s[:-1].strip()
        if re.match(r"IF\b", s): t = "if %s:" % expr(s[2:])
        elif s == "ELSE": t = "else:"
        elif re.match(r"REPEAT .* TIMES$", s): t = "for _k%d in range(%s):" % (len(out), expr(s[7:-6]))
        elif s.startswith("REPEAT UNTIL"): t = "while not (%s):" % expr(s[12:])
        elif s.startswith("FOR EACH"): a = re.match(r"FOR EACH (\w+) IN (.+)$", s); t = "for %s in list(%s):" % (a.group(1), expr(a.group(2)))
        elif s.startswith("PROCEDURE"): t = "def %s:" % s[10:]
        else: t = None
        if t:
            put(t); d += 1; last = True
            if body is not None: put(stmt(body)); d -= 1; last = False
        else: put(stmt(s)); last = False
    return LIB + "\n".join(out) + "\nprint(' '.join(_o))\n"


def stmt(s):
    if "←" in s: a, b = s.split("←", 1); return "%s = _v(%s)" % (expr(a), expr(b))
    if s.startswith("RETURN"): return "return " + expr(s[6:])
    return expr(s)
