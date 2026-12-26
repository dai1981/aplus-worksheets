import sys,json,sqlite3,glob,os,random
sys.path.insert(0,'tools'); import guide
full='all' in sys.argv
p='/tmp/site.db'
if os.path.exists(p): os.remove(p)
db=sqlite3.connect(p)
C={'ws_country':'code name lang hreflang paper standard intro sort','ws_subject':'country slug name intro sort','ws_grade':'country subject slug name intro sort','ws_unit':'country subject grade slug title seo_title short_title domain standard_code standard_url standard_text meta_desc key_big key_sub body_html faq_json sets_json pdf_url sort updated'}
K={'ws_country':1,'ws_subject':2,'ws_grade':3,'ws_unit':4}
for t,c in C.items():
    c=c.split(); db.execute('create table %s (%s, primary key(%s))'%(t,','.join(x+(' int' if x=='sort' else '') for x in c),','.join(c[:K[t]])))
def put(t,r):
    c=C[t].split(); db.execute('insert or replace into %s values(%s)'%(t,','.join('?'*len(c))),[json.dumps(v,ensure_ascii=False) if isinstance(v,(dict,list)) else v for v in (r.get(x) for x in c)])
cat=json.load(open('content/catalog.json'))
for k,t in (('countries','ws_country'),('subjects','ws_subject'),('grades','ws_grade')):
    for r in cat[k]: put(t,r)
n=0
R=0
for f in glob.glob('content/*/*/*/*.json'):
    u=json.load(open(f)); u=guide.apply(u,f)
    s=u.pop('sets'); u.pop('more',None)
    for k,v in u.items():
        if isinstance(v,dict): print('DICT',f,k)
    u['sets_json']=json.dumps(s if full or hash(f)%1==0 else [],ensure_ascii=False); u['faq_json']=json.dumps(u.get('faq',[]),ensure_ascii=False); put('ws_unit',u); n+=1
db.commit(); print(n)
