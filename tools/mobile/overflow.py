# ov.py width listfile [shot]: horizontal overflow of real pages
import sys,json,collections
from playwright.sync_api import sync_playwright
W=int(sys.argv[1]); L=[x.strip() for x in open(sys.argv[2]) if x.strip()]; out=sys.argv[3]
JS='''()=>{const W=innerWidth_,r=[];const sc=e=>{for(e=e.parentElement;e&&e!==document.body;e=e.parentElement){const o=getComputedStyle(e).overflowX;if(o!=='visible')return true}return false};
const all=document.body.querySelectorAll('*');let n=0;
for(const e of all){if(e.closest('svg')&&e.tagName.toLowerCase()!=='svg')continue;const b=e.getBoundingClientRect();if(b.width&&(b.right>W+1||b.left<-1)&&!sc(e)){const s=getComputedStyle(e);if(s.visibility==='hidden'||s.position==='fixed'||s.position==='absolute'||e.closest('#ap-top'))continue;r.push([e.tagName+'.'+(e.className.baseVal??e.className),Math.round(b.right),e.textContent.trim().slice(0,50)]);if(++n>6)break}}
const w=document.createTreeWalker(document.body,4);let q;while(q=w.nextNode()){if(r.length>8)break;const P=q.parentElement;if(P.closest('svg')||!q.data.trim())continue;const a=document.createRange();a.selectNodeContents(q);for(const b of a.getClientRects())if(b.width&&b.right>W-2&&!sc(P)){r.push(['#'+P.tagName+'.'+P.className,Math.round(b.right),q.data.trim().slice(0,50)]);break}}
const t=[...document.querySelectorAll('.sn-tw,.sn-q table,.code,.g-cd')].filter(e=>e.scrollWidth>e.clientWidth+2).map(e=>[e.className||e.tagName,e.scrollWidth-e.clientWidth,e.textContent.trim().slice(0,40)]);
return [document.documentElement.scrollWidth,r,t.slice(0,5)]}'''.replace('innerWidth_',str(W))
f=open(out,'w')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    c=b.new_context(viewport={'width':W,'height':740},is_mobile=True,has_touch=True,device_scale_factor=1)
    c.route('**/*',lambda r:r.continue_() if '127.0.0.1' in r.request.url else r.abort())
    g=c.new_page(); err=0
    for i,u in enumerate(L):
        try:
            g.goto('http://127.0.0.1:8123'+u,wait_until='load',timeout=20000); g.wait_for_timeout(80)
            x=g.evaluate(JS)
            if x[0]>W or x[1] or x[2]: f.write(json.dumps([u]+x,ensure_ascii=False)+'\n'); f.flush()
        except Exception as e: f.write(json.dumps([u,'ERR',str(e)[:150]])+'\n')
    b.close()
