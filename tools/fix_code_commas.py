#!/usr/bin/env python3
"""A program prints 5040, never 5,040: take the thousands separator out of the choices of
questions about code (print/return). Run after the computing units are built again.
  python3 tools/fix_code_commas.py [--dry]"""
import glob, json, re, sys
DRY = '--dry' in sys.argv
CS = re.compile(r'/(comput|informat|digital|bilisim|tin-hoc|programm|tecnolog|cultura-d|educacion-d|coding|gcse/comp|a-level/comp|ap/|o-level/comp|nauki|matura|vce|thpt)')
PAT = re.compile(r'-?\d{1,3}(?:[,\u00a0 ]\d{3})+')
DOT = re.compile(r'-?\d{1,3}(?:\.\d{3})+')
tot = 0
for f in sorted(glob.glob('content/*/*/*/*.json')):
    if not CS.search(f): continue
    s = open(f, encoding='utf-8').read()
    if "'code'" not in s: continue
    cc = f.split('/')[1]; n = 0
    for st in json.loads(s)['sets']:
        for i in st['items']:
            if "'code'" not in i['q']: continue
            c2 = []
            for c in i['c']:
                t = re.sub('<[^>]+>', '', c)
                ok = PAT.fullmatch(t) or (cc in ('de','at','it','nl','be-vl','es','ar','br','tr','id','dk') and DOT.fullmatch(t) and not t.endswith('0.000'))
                c2.append(c.replace(t, re.sub(r'[,\u00a0 .]', '', t)) if ok else c)
            if c2 != i['c'] and len(set(c2)) == 4:
                old = json.dumps(i['c'], ensure_ascii=False); 
                sep = old if old in s else json.dumps(i['c'], ensure_ascii=False, separators=(',', ':'))
                if sep not in s:
                    # indented file
                    m = re.search(r'\[\s*' + r',\s*'.join(re.escape(json.dumps(c, ensure_ascii=False)) for c in i['c']) + r'\s*\]', s)
                    if not m: print('?', f, i['c']); continue
                    sep = m.group(0)
                new = sep
                for a, b in zip(i['c'], c2):
                    new = new.replace(json.dumps(a, ensure_ascii=False), json.dumps(b, ensure_ascii=False))
                # the same four choices belong to the same kind of question
                k = s.index(json.dumps(i['q'], ensure_ascii=False)); j = s.index(sep, k)
                s = s[:j] + new + s[j+len(sep):]; n += 1
                if DRY: print(f, i['c'], '->', c2)
    if n and not DRY: open(f, 'w', encoding='utf-8').write(s)
    tot += n
print(tot, 'questions')
