# -*- coding: utf-8 -*-
"""Translate the Swedish string literals of a Python source file (English parts protected). Used to make en_nb.py etc. from en_sv.py."""
import ast
import io
import json
import re
import tokenize
import nordic as T


def is_swedish(s):
    toks = T._W.findall(s)
    return any(T._lab(t) == "S" for t in toks if len(t) > 1 or t.lower() in ("i", "å"))


def _skip(tok):
    return tok.startswith(('"""', "'''")) or re.match(r"^[rbuRBU]*[fF]", tok)


def strings(code):
    toks = list(tokenize.generate_tokens(io.StringIO(code).readline))
    res = []
    for t in toks:
        if t.type != tokenize.STRING or _skip(t.string):
            continue
        try:
            v = ast.literal_eval(t.string)
        except Exception:
            continue
        if isinstance(v, str):
            res.append((t, v))
    return res


_ID = re.compile(r"^(?:[a-z0-9_*]+|[a-z0-9]+(?:-[a-z0-9]+)+|[A-Z])$")


def translate_source(src, dst, tr, rename=(), keep=lambda v: False):
    code = open(src).read()
    ss = [(t, v) for t, v in strings(code) if not _ID.match(v) and is_swedish(v) and not keep(v)]
    m = tr.translate([v for _t, v in ss])
    lines = code.splitlines(True)
    offs = [0]
    for ln in lines:
        offs.append(offs[-1] + len(ln))
    out, last = [], 0
    for t, v in ss:
        if m.get(v, v) == v:
            continue
        a = offs[t.start[0] - 1] + t.start[1]
        b = offs[t.end[0] - 1] + t.end[1]
        out.append(code[last:a])
        out.append(json.dumps(m[v], ensure_ascii=False))
        last = b
    out.append(code[last:])
    res = "".join(out)
    for a, b in rename:
        res = res.replace(a, b)
    open(dst, "w").write(res)
    return len(ss)
