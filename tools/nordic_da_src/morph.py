import json,re,subprocess
L=json.load(open('/home/claude/aplus-worksheets/tools/nordic_no_da.json'))
W=set()
for v in L.values():
    for x in re.findall(r"[a-zæøåé]+",v.lower()): W.add(x)
C=set(W)
for x in W:
    for s in('er','e','r','t','ter','s','ner','ler','ser','ger','ker','rer','mer','per'):C.add(x+s)
    if x.endswith('el'):C.add(x[:-2]+'ler');C.add(x[:-2]+'ele')
    if x.endswith('en'):C.add(x[:-2]+'ner')
C=sorted(C)
def an(ws):
    o=subprocess.run(['lt-proc','/usr/share/apertium/apertium-dan-nor/dan-nob.automorf.bin'],input='\n'.join(ws)+'\n',capture_output=True,text=True).stdout
    r={}
    for l in o.split('\n'):
        m=re.fullmatch(r"\^([^/]+)/(.*)\$",l.strip())
        if m: r[m.group(1)]=[x for x in m.group(2).split('/') if '<cmp>' not in x and '+' not in x.split('<')[0] and ('compound-R' not in x)]
    return r
A=an(C);noun={};adjt={};pl={};verb={};adj=[]
for w in W:
    ns=[re.fullmatch(r"(.+?)<n><(ut|nt|un)>(?:<acr>)?<(sg|pl|sp)><(ind|def)>",a) for a in A.get(w,[]) ]
    ns=[m for m in ns if m]
    if ns:
        noun[w]=sorted({(m.group(2)+m.group(3)+m.group(4)) for m in ns})
        if any(m.group(3)=='sg' and m.group(4)=='ind' for m in ns) and not any(m.group(3)!='sg' for m in ns):
            le={m.group(1) for m in ns}
            for c in C:
                if len(c)-len(w)<=3 and c[:max(2,len(w)-2)]==w[:max(2,len(w)-2)] and c!=w:
                    if any(re.fullmatch(r"(.+?)<n><(ut|nt)><pl><ind>",a) and a.split('<')[0] in le for a in A.get(c,[])): pl[w]=c;break
    ad=[a for a in A.get(w,[]) if '<adj>' in a]
    if any('<ut><sg><ind>' in a and '<comp>' not in a and '<sup>' not in a for a in ad):
        adj.append(w)
        if any('<nt><sg><ind>' in a for a in ad): adjt[w]=w
        elif any('<adj>' in a and '<nt><sg><ind>' in a for a in A.get(w+'t',[])): adjt[w]=w+'t'
    if any('<vblex>' in a or '<vbser>' in a or '<vbmod>' in a or '<vbhaver>' in a for a in A.get(w,[])): verb[w]=sorted({re.sub('^[^<]*<v\w+>','',a) for a in A[w] if '<v' in a})
json.dump({'noun':noun,'adjt':adjt,'pl':pl,'verb':sorted(verb)},open('/home/claude/aplus-worksheets/tools/nordic_genus_da.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(W),len(noun),len(adjt),len(pl),len(verb));print([w for w in W if w not in A or not A[w]][:300]);print(list(pl.items())[:40]);print(list(adjt.items())[:40])
