import json,re,glob
D=json.load(open('/tmp/cand.json'))
D={k:v.lstrip('*#') for k,v in D.items()}
try: D.update({k:v.lstrip('*#') for k,v in json.load(open('/tmp/cand2.json')).items() if k not in D})
except Exception: pass
bad=[]
for p in sorted(glob.glob('/tmp/da/fix*.txt')):
    for x in open(p).read().split():
        a,b=x.split('>',1);b=b.replace('_',' ')
        if a.endswith('_'): continue
        D[a]=b
for k in('au','cu','al'): D.pop(k,None)
json.dump(D,open('/home/claude/aplus-worksheets/tools/nordic_no_da.json','w'),ensure_ascii=False,indent=0,sort_keys=True)
print(len(D))
