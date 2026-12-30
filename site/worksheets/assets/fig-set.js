/* Figure questions made from content sets, for any subject (science, social studies, computing). Needs fig.js and fig-num.js.
   A question type "s:<set>" reads FIGN.d.<set> (written in tools/fig/sets/, only the sets of this unit are on the page). No words here.
   k: pick (tap all the ...), sort (drag cards left or right), order (drag cards up and down), ud (tap up / same / down), spot (tap a part of a picture),
      zone (a ball on a strip of zones), cv (a ball on a curve), fm (a value on a scale, from a formula), web (tap in a food web), map (tap a place) */
(function(){"use strict";
var F=window.FIGT,N=window.FIGN,X=window.FIGNT;if(!F||!N||!X)return;
var H=F.H,U=X.U,T=X.T,m=U.m,n=U.n,rnd=U.rnd,pick=U.pick,shuf=U.shuf,rc=U.rc,ci=U.ci,tag=U.tag,path=U.path,arr=U.arr,ln=H.ln,tx=H.tx,pg=H.pg,clamp=H.clamp,r2=H.r2,RED=H.RED,BLU=H.BLU,GRN=H.GRN,ORG=H.ORG,INK=H.INK,GRY=U.GRY,D=N.d||{};
function es(s){return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;")}
/* words on several lines */
/* Hangul is wider than Latin letters */
/* Thai: no spaces between words, and the marks above and below take no room */
var TH=/[ก-๛]/,SEG=null;try{SEG=new Intl.Segmenter("th",{granularity:"word"})}catch(x){}
function wd(t){return t.length+.72*(t.match(/[가-힣]/g)||[]).length+(TH.test(t)?.1*(t.match(/[ก-ฮ]/g)||[]).length-(t.match(/[ัิ-ฺ็-๎]/g)||[]).length:0)}
function words(s){var o=[];String(s).split(" ").forEach(function(t,i){var f=i>0;if(!SEG||!TH.test(t)){o.push([t,f]);return}var c="";(t.match(/[ก-๎]+|[^ก-๎]+/g)||[""]).forEach(function(r){var g=TH.test(r)?Array.from(SEG.segment(r),function(x){return x.segment}):[r];g.forEach(function(w,j){if(j&&c){o.push([c,f]);f=false;c=w}else c+=w})});o.push([c,f])});return o}
function lines(s,w,z){var k=w/((z||14)*.56),o=[""];words(s).forEach(function(q){var t=q[0],l=o[o.length-1],g=q[1]?" ":"";if(l&&wd(l+g+t)>k)o.push(t);else o[o.length-1]=l?l+g+t:t});return o}
function fit(s,w,h,z){z=z||16;for(;z>10;z--){var l=lines(s,w,z);if(l.length*z*(TH.test(s)?1.32:1.12)<=h+(TH.test(s)?z*.2:0)&&Math.max.apply(null,l.map(wd))*z*.56<=w+2)break}return[lines(s,w,z),z]}
function wt(x,y,s,w,h,c,z){var f=fit(s,w,h,z),L=f[1]*(TH.test(s)?1.32:1.12);return f[0].map(function(t,i){return'<text x="'+r2(x)+'" y="'+r2(y+(i-(f[0].length-1)/2)*L)+'" text-anchor="middle" dominant-baseline="central" font-size="'+f[1]+'" font-weight="700" fill="'+(c||INK)+'">'+es(t)+"</text>"}).join("")}
function wl(x,y,s,w,h,c,z){return wt(x,y,s,w,h,c,z).replace(/text-anchor="middle"/g,'text-anchor="start"')}
function tap(k,o,l,on){return'<g class="tap" data-f="'+k+'" tabindex="0" role="button" aria-label="'+es(l)+'"'+(on==null?"":' aria-pressed="'+(on?"true":"false")+'"')+">"+o+"</g>"}
function ic(s,x,y,z){return'<g transform="translate('+r2(x)+" "+r2(y)+") scale("+(z||1)+')">'+s+"</g>"}
function tick(x,y,ok){return ci([x,y],9,ok?GRN:RED,"#fff",2)+(ok?path([[x-4,y],[x-1,y+4],[x+5,y-4]],"#fff",2.6):path([[x-3.5,y-3.5],[x+3.5,y+3.5]],"#fff",2.6)+path([[x+3.5,y-3.5],[x-3.5,y+3.5]],"#fff",2.6))}
/* an item is "word" or ["word", picture] */
function nm(i){return Array.isArray(i)?i[0]:i}
function low(s){return s}
var B={};

/* ---- tap all the ...: 6 tiles, 2 to 4 of them right */
B.pick=function(d){var g=Object.keys(d.g),t=pick(d.ask||g),k=rnd(2,Math.min(4,d.g[t].length)),on=shuf(d.g[t]).slice(0,k),no=[],seen={},i;on.forEach(function(x){seen[nm(x)]=1});
 g.filter(function(x){return x!==t}).forEach(function(x){d.g[x].forEach(function(v){if(!seen[nm(v)]&&!d.g[t].some(function(z){return nm(z)===nm(v)})){seen[nm(v)]=1;no.push(v)}})});
 var a=shuf(on.concat(shuf(no).slice(0,6-k))),c=a.length,ans=a.map(function(x){return on.indexOf(x)>=0?1:0}),W=112,Hh=106;
 return{q:(d.q||m("sPick")).replace("{g}","<b>"+t+"</b>"),a:"✓",s:{v:a.map(function(){return 0})},ans:{v:ans},ok:function(s){return s.v.join()===ans.join()},ex:(d.e&&d.e[t])||m("sPickEx","<b>"+t+"</b>",a.filter(function(x,i){return ans[i]}).map(nm).join(", ")),h:function(){return[]},
  tap:function(s,k){s.v[+k]=1-s.v[+k]},sol:ans.map(function(v,i){return v?i:-1}).filter(function(v){return v>=0}),hint:d.h||m("hiPick"),
  draw:function(s,e){return a.map(function(x,i){var X0=6+(i%3)*118,Y0=8+Math.floor(i/3)*116,p=Array.isArray(x)&&x[1],v=s.v[i];return tap(i,rc(X0,Y0,W,Hh,v?(e?"#dff3e4":"#fff1d9"):"#fff",v?(e?GRN:ORG):"#c9c2b4",v?4:2,12)+(p?ic(p,X0+W/2,Y0+43,.92)+wt(X0+W/2,Y0+90,nm(x),W-8,24,INK,14):wt(X0+W/2,Y0+Hh/2,nm(x),W-12,Hh-14,INK,16))+(v?tick(X0+W-13,Y0+13,1):""),nm(x),v)}).join("")}}};

/* ---- two sides: drag each card */
B.sort=function(d){var L=shuf(d.l[1]),R=shuf(d.r[1]),k=rnd(1,3),a=shuf(L.slice(0,k).map(function(x){return[x,-1]}).concat(R.slice(0,4-k).map(function(x){return[x,1]}))),ans=a.map(function(x){return x[1]});
 function Y(i){return 70+i*47}
 return{q:d.q||m("sSort"),a:"✓",s:{v:a.map(function(){return 0})},ans:{v:ans},ok:function(s){return s.v.join()===ans.join()},ex:d.e||m("sSortEx",d.l[0],a.filter(function(x){return x[1]<0}).map(function(x){return nm(x[0])}).join(", "),d.r[0],a.filter(function(x){return x[1]>0}).map(function(x){return nm(x[0])}).join(", ")),hint:d.h||m("hiSort"),
  h:function(s){return a.map(function(x,i){return[180+s.v[i]*86-68,Y(i),function(p){var c=p[0]+68;s.v[i]=c<150?-1:c>210?1:0}]})},
  draw:function(s,e){var o=rc(4,4,176,232,"#e9f3fb","none",0,12)+rc(180,4,176,232,"#fdf0dc","none",0,12)+wt(92,24,d.l[0],168,34,"#1a5ca3",17)+wt(268,24,d.r[0],168,34,"#8a4500",17)+ln([180,8],[180,232],"#c9c2b4",2,U.DASH);
   a.forEach(function(x,i){var c=180+s.v[i]*86,y=Y(i),p=Array.isArray(x[0])&&x[0][1];o+=rc(c-85,y-20,170,40,"#fff",e?GRN:s.v[i]?INK:"#8d867a",e?3:2,10)+wl(c-52+(p?34:0),y,nm(x[0]),p?98:134,36,INK,16)+(p?ic(p,c-36,y,.36):"")});return o}}};

/* ---- put in order: drag the cards up and down */
B.order=function(d){var a=d.i.slice(),k=Math.min(d.n||5,a.length),i;if(a.length>k){if(d.c){i=rnd(0,a.length-k);a=a.slice(i,i+k)}else{while(a.length>k)a.splice(rnd(0,a.length-1),1)}}
 var st;do{st=shuf(a.map(function(_,i){return i}))}while(st.filter(function(v,i){return v===i}).length>1);var hh=Math.min(44,(d.top?204:226)/k),y0=d.top?28:7;
 function Y(r){return y0+hh*r+hh/2}
 return{q:d.q,a:"✓",s:{r:st},ans:{r:a.map(function(_,i){return i})},ok:function(s){return s.r.every(function(v,i){return v===i})},ex:d.e||m("sOrdEx",a.map(nm).join(" → ").replace(/\.$/,"")),hint:d.h||m("hiOrd"),
  h:function(s){return a.map(function(x,i){return[40,Y(s.r[i]),function(p){var t=clamp(Math.floor((p[1]-y0)/hh),0,k-1),f=s.r[i];if(t===f)return;s.r=s.r.map(function(v){return v===f?t:f<t&&v>f&&v<=t?v-1:f>t&&v<f&&v>=t?v+1:v})}]})},
  draw:function(s,e){var o=d.top?tx([180,14],d.top,GRY,14):"";for(i=0;i<k;i++)o+=tx([12,Y(i)],i+1,GRY,15);a.forEach(function(x,i){var y=Y(s.r[i]),p=Array.isArray(x)&&x[1];o+=rc(24,y-hh/2+2,330,hh-4,e?"#dff3e4":"#fff",e?GRN:"#8d867a",2,9)+wl(60+(p?hh-2:0),y,nm(x),p?244:284,hh-6,INK,16)+(p?ic(p,60+hh/2-6,y,hh/118):"")});return o}}};

/* ---- what happens: up, the same or down */
B.ud=function(d){var c=pick(d.c),r=c[1],k=r.length,v={u:1,s:0,d:-1},ans=r.map(function(x){return v[x[1]]});
 function Y(i){return 240/k*(i+.5)}
 return{q:c[0]+(/[.?!:>\u0e00-\u0e7f]$/.test(c[0])?" ":". ")+(d.q||m("sUd")),a:"✓",s:{v:r.map(function(){return 9})},ans:{v:ans},ok:function(s){return s.v.join()===ans.join()},ex:c[2],h:function(){return[]},hint:d.h||m("hiUd"),
  tap:function(s,k){k=k.split("_");s.v[+k[0]]=+k[1]},sol:ans.map(function(x,i){return i+"_"+x}),
  draw:function(s,e){return r.map(function(x,i){var y=Y(i),o=rc(4,y-240/k/2+4,352,240/k-8,"#fff","#d8d0c0",2,12)+wl(16,y,x[0],186,240/k-14,INK,17);[1,0,-1].forEach(function(z,j){var on=s.v[i]===z,c=on?(e?GRN:ORG):"#eee9df",f=on?"#fff":"#5b5249",X0=212+j*48;o+=tap(i+"_"+z,rc(X0,y-21,42,42,c,on?c:"#c9c2b4",2,10)+(z?pg([[X0+21,y-11*z],[X0+10,y+8*z],[X0+32,y+8*z]],f,f,1):ln([X0+11,y-5],[X0+31,y-5],f,4)+ln([X0+11,y+5],[X0+31,y+5],f,4)),x[0]+" "+(z>0?"↑":z<0?"↓":"="),on)});return o}).join("")}}};

/* ---- a picture with parts: tap one. d.p: [key, name, what it does, shape (svg), label x, label y]; d.b: background */
function pic(d,s,e,only){var o=d.b||"";d.p.forEach(function(p){var on=s.v===p[0];o+=tap(p[0],'<g class="pt'+(on?" on":"")+'"'+(on?' style="filter:drop-shadow(0 0 2px '+(e?GRN:ORG)+") drop-shadow(0 0 3px "+(e?GRN:ORG)+") drop-shadow(0 0 1px "+(e?GRN:ORG)+')"':"")+">"+p[3]+"</g>",m("part"),on)});return o+(d.f||"")}
function plab(p,c){return tag(p[4],p[5],p[1],c||GRN)}
B.spot=function(d){var p=pick(d.p.filter(function(x){return x[1]&&!(d.no&&d.no.indexOf(x[0])>=0)})),job=p[2]&&Math.random()<(d.job==null?.6:d.job);
 return{q:job?m("sJob",p[2]):m("sPart",p[1]),a:"✓",s:{v:""},ans:{v:p[0]},ok:function(s){return s.v===p[0]},ex:p[2]?m("sPartEx",p[1],p[2]):m("sPart0",p[1]),h:function(){return[]},tap:function(s,k){s.v=k},sol:[p[0]],hint:d.h||m("hiSpot"),
  draw:function(s,e){return pic(d,s,e)+(e?plab(p):"")}}};

/* ---- a strip of zones: drag the ball to the right one. d.z: [name, width, colour] */
B.zone=function(d){var c=pick(d.c),z=d.z,tot=z.reduce(function(a,x){return a+x[1]},0),x=12,b=z.map(function(q){var w=q[1]/tot*336,r=[x,w];x+=w;return r}),t=z.map(function(q){return q[0]}).indexOf(c[1]),y=112,i0;
 do{i0=rnd(0,z.length-1)}while(i0===t);
 function at(v){for(var i=0;i<b.length;i++)if(v<=b[i][0]+b[i][1]+.01)return i;return b.length-1}
 return{q:c[0],a:c[1],s:{x:b[i0][0]+b[i0][1]/2},ans:{x:b[t][0]+b[t][1]/2},ok:function(s){return at(s.x)===t},ex:c[2]||"",keep:1,hint:d.h||m("hiZone"),
  nud:function(s,g){s.x=(function(q){return q[0]+q[1]/2})(b[clamp(at(s.x)+g,0,z.length-1)])},
  h:function(s){return[[s.x,y+46,function(p){s.x=clamp(p[0],14,346)}]]},
  draw:function(s,e){var k=at(s.x),o="",u=z.map(function(q){return q[0]}),up;z.forEach(function(q,i){o+=rc(b[i][0],y-24,b[i][1],48,q[2]||["#cfe5f7","#fde3bf","#d5efd9","#f6d5cf","#e3d9f3","#fbf2c0","#d9eef0"][i%7],i===k?INK:"#fff",i===k?3.5:1.5,3)});
   z.forEach(function(q,i){var cx=b[i][0]+b[i][1]/2;if(b[i][1]>=q[0].length*7.4+4||(b[i][1]>=48&&lines(q[0],b[i][1]-4,12).length<=3))o+=wt(cx,y,q[0],b[i][1]-4,44,INK,14);else o+='<g transform="translate('+r2(cx)+" "+(y-30)+') rotate(-38)"><text font-size="13" font-weight="700" fill="'+INK+'">'+es(q[0])+"</text></g>"});
   if(d.ends)o+='<text x="12" y="'+(y+106)+'" font-size="14" font-weight="700" fill="'+GRY+'">← '+es(d.ends[0])+'</text><text x="348" y="'+(y+106)+'" text-anchor="end" font-size="14" font-weight="700" fill="'+GRY+'">'+es(d.ends[1])+" →</text>";
   return o+ln([s.x,y+22],[s.x,y+46],e?GRN:ORG,4)+tag(s.x,y+72+(d.ends?-2:0),u[k],e?GRN:ORG)}}};

/* ---- a curve: move the ball along it. d.p: points 0-100, d.c: [question, from, to, explanation] */
function curve(p){var g=[],i,k=p.length,h=[],e=[];/* p.sm: a smooth curve through the points that never overshoots */
 if(p.sm){for(i=0;i<k-1;i++){h[i]=p[i+1][0]-p[i][0];e[i]=(p[i+1][1]-p[i][1])/h[i]}for(i=0;i<k;i++)g[i]=i===0?e[0]:i===k-1?e[k-2]:e[i-1]*e[i]<=0?0:3*(h[i-1]+h[i])/((2*h[i]+h[i-1])/e[i-1]+(h[i]+2*h[i-1])/e[i])}
 return function(x){if(x<=p[0][0])return p[0][1];for(i=1;i<k;i++)if(x<=p[i][0]+1e-9){var a=p[i-1],b=p[i],w=b[0]-a[0]||1,t=(x-a[0])/w;if(p.sm){var u=1-t;return a[1]*(1+2*t)*u*u+g[i-1]*w*t*u*u+b[1]*t*t*(3-2*t)-g[i]*w*t*t*u}return a[1]+(b[1]-a[1])*t}return p[k-1][1]}}
function CX(x){return 40+x*3.06}function CY(y){return 204-y*1.86}
function cbase(d,f){var o=rc(40,14,310,190,"#fff","none",0),i,l=[],g;for(i=0;i<(d.sm?d.end||100:0);i+=2)l.push([CX(i),CY(f(i))]);if(d.sm)l.push([CX(d.end||100),CY(f(d.end||100))]);if(!d.sm)l=d.p.map(function(q){return[CX(q[0]),CY(q[1])]});
 (d.bands||[]).forEach(function(b){o+=rc(CX(b[0]),14,(b[1]-b[0])*3.06,190,b[2],"none",0)+(b[3]?wt(CX((b[0]+b[1])/2),24,b[3],(b[1]-b[0])*3.06-2,20,"#4a5a50",12):"")});
 o+=ln([40,204],[352,204],INK,2.5)+ln([40,204],[40,12],INK,2.5);if(d.p2){g=d.p2.slice();g.sm=d.sm;var f2=curve(g),l2=[];for(i=0;i<=100;i+=2)l2.push([CX(i),CY(f2(i))]);o+=path(l2,RED,3)}
 (d.xt||[]).forEach(function(t){o+=ln([CX(t[0]),200],[CX(t[0]),208],INK,2)+tx([CX(t[0]),216],t[1],INK,12)});(d.yt||[]).forEach(function(t){o+=ln([36,CY(t[0])],[44,CY(t[0])],INK,2)+(d.yg?ln([44,CY(t[0])],[350,CY(t[0])],"#dcd6ca",1.2):"")+tx([22,CY(t[0])],t[1],INK,12)});
 o+=path(l,BLU,4);(d.t||[]).forEach(function(t){o+=wt(CX(t[0]),CY(t[1]),t[2],t[3]||80,30,t[4]||"#4a5a50",13)});
 return o+'<text x="196" y="'+(d.xt?233:224)+'" text-anchor="middle" font-size="14" font-weight="700" fill="'+GRY+'">'+es(d.x)+'</text>'+(d.yt?'<text x="48" y="24" font-size="13"':'<text transform="translate(20 109) rotate(-90)" text-anchor="middle" dominant-baseline="hanging" font-size="14"')+' font-weight="700" fill="'+GRY+'">'+es(d.y)+"</text>"}
B.cv=function(d){var c=pick(d.c),p=d.p.slice();p.sm=d.sm;var f=curve(p),mid=(c[1]+c[2])/2,x0=mid>50?rnd(3,20):rnd(80,97);if(x0>=c[1]&&x0<=c[2])x0=c[1]>50?2:98;
 return{q:c[0],a:"✓",s:{x:x0},ans:{x:mid},ok:function(s){return s.x>=c[1]-.01&&s.x<=c[2]+.01},ex:c[3],keep:1,hint:d.h||m("hiCv"),
  h:function(s){return[[CX(s.x),CY(f(s.x)),function(q){s.x=clamp((q[0]-40)/3.06,0,100)}]]},nud:function(s,g){s.x=clamp(s.x+g*3,0,100)},
  draw:function(s,e){return cbase(d,f)+(e?rc(CX(c[1]),14,(c[2]-c[1])*3.06,190,"#2f8f5b33","none",0):"")+ln([CX(s.x),CY(f(s.x))],[CX(s.x),204],ORG,2,U.DASH)+H.dot([CX(s.x),CY(f(s.x))],8,ORG)}}};

/* ---- a value on a scale, found with a formula. d.v: {letter: values or [from, to, step]}, d.x: [name, from, to, step, unit], d.f: formula, d.q / d.e with {letter} and {x} */
function fval(d){var v={},k;for(k in d.v){var a=d.v[k];v[k]=typeof a[0]==="string"||a.length!==3||a[2]>=a[1]?pick(a):a[0]+rnd(0,Math.round((a[1]-a[0])/a[2]))*a[2];if(typeof v[k]==="number")v[k]=Math.round(v[k]*1e6)/1e6}return v}
function ev(f,v){var k=Object.keys(v);return Function.apply(null,k.concat("return "+f)).apply(null,k.map(function(q){return v[q]}))}
function fill(s,v,x){s=fil0(s,v,x);return N.t.pl3?H.pl3(s).replace(/ × /g," · ").replace(/ ÷ /g," : "):s}
function fil0(s,v,x){return s.replace(/\{([^{}]+)\}/g,function(_,k){var z=v[k],w,q;if(k==="x")z=x;else if(!/^\w+$/.test(k)){/* a small formula like {2*a} */w={x:x};for(q in v)w[q]=v[q];try{z=ev(k,w)}catch(e){return _}if(typeof z==="number")z=Math.round(z*1e6)/1e6}return typeof z==="number"?n(z):z})}
/* number and unit; Turkish writes the per cent sign first */
function fu(v,u){return!u?v:u==="%"&&N.t.pctl?"%"+v:v+(/^(:|p$|°$|[가-힣])/.test(u)||N.t.pl3&&u==="%"?"":" ")+u}
B.fm=function(d){var v,t,x=d.x,g=0;do{v=fval(d);t=ev(d.f,v);if(g++>300)return null}while(!(t>=x[1]&&t<=x[2])||Math.abs(t/x[3]-Math.round(t/x[3]))>1e-6||(d.no&&ev(d.no,v)));t=Math.round(t/x[3])*x[3];
 var L=x[2]-x[1],c=Math.round(L/x[3]),X=function(z){return 26+(z-x[1])/L*308},s0=t-x[1]>L/2?x[1]+Math.round(c*.1)*x[3]:x[1]+Math.round(c*.9)*x[3],ks=(d.k2||[]).map(function(z){return fill(z,v,t)}),mj=d.mj||[1,2,5,10,20,25,50,100].map(function(z){return z*x[3]}).filter(function(z){return L/z<=6&&Math.abs(L/z-Math.round(L/z))<1e-6})[0]||[1,2,5,10,20,25,50,100].map(function(z){return z*x[3]}).filter(function(z){return L/z<=6})[0]||L;
 return{q:fill(d.q,v,t),a:fu(n(t),x[4]),s:{v:s0},ans:{v:t},ok:function(s){return Math.abs(s.v-t)<x[3]*.4},ex:fill(d.e,v,t),hint:d.h?fill(d.h,v,"?"):m("hiFm"),
  h:function(s){return[[X(s.v),166,function(p){s.v=clamp(x[1]+Math.round((p[0]-26)/308*c)*x[3],x[1],x[2]);s.v=Math.round(s.v*1e6)/1e6}]]},
  draw:function(s,e){var o="",i,w=ks.length?Math.min(170,(348-(ks.length-1)*8)/ks.length):0,x0=180-(ks.length*w+(ks.length-1)*8)/2;ks.forEach(function(k,j){o+=rc(x0+j*(w+8),12,w,62,"#e9f3fb","#9cc3e6",2,12)+wt(x0+j*(w+8)+w/2,43,k,w-10,54,"#1a5ca3",17)});
   o+=wt(180,104,x[0],340,24,INK,17)+rc(26,161,308,10,"#e6e0d4","none",0,5)+rc(26,161,X(s.v)-26,10,e?GRN:ORG,"none",0,5);if(c<=60)for(i=0;i<=c;i++)o+=ln([X(x[1]+i*x[3]),174],[X(x[1]+i*x[3]),178],GRY,1);for(i=x[1];i<=x[2]+1e-9;i+=mj)o+=ln([X(i),174],[X(i),183],INK,2)+tx([X(i),196],n(i),INK,13);
   return o+tag(X(s.v),134,fu(n(Math.round(s.v/x[3])*x[3]),x[4]),e?GRN:ORG)}}};

/* ---- food web: d.n {key: [name, x, y, picture]}, d.e "a>b c>d" (from the food to the eater) */
function web(d,s,e){var o="",N0=d.n;d.e.split(" ").forEach(function(l){var a=N0[l.split(">")[0]],b=N0[l.split(">")[1]],x=b[1]-a[1],y=b[2]-a[2],q=Math.hypot(x,y),u=x/q,v=y/q,c1=Math.min(34/Math.max(.01,Math.abs(u)),24/Math.max(.01,Math.abs(v))),hi=e&&e.indexOf(l)>=0;o+=arr([a[1]+u*c1,a[2]+v*c1],[b[1]-u*(c1+3),b[2]-v*(c1+3)],hi?GRN:"#9aa39c",hi?4:2.6)});
 Object.keys(N0).forEach(function(k){var a=N0[k],on=s.v.indexOf(k)>=0;o+=tap(k,rc(a[1]-38,a[2]-22,76,44,on?(e?"#dff3e4":"#fff1d9"):"#fff",on?(e?GRN:ORG):"#8d867a",on?3.5:2,10)+(a[3]?ic(a[3],a[1],a[2]-7,.26)+wt(a[1],a[2]+13,a[0],72,16,INK,12):wt(a[1],a[2],a[0],70,38,INK,13)),a[0],on)});return o}
B.web=function(d){var E=d.e.split(" ").map(function(l){return l.split(">")}),K=Object.keys(d.n),eat=function(k){return E.filter(function(l){return l[0]===k}).map(function(l){return l[1]})},prey=function(k){return E.filter(function(l){return l[1]===k}).map(function(l){return l[0]})},w=pick(["eats","food","prod","eats","food","top"]),k,t,q,ex;
 if(w==="eats"){do k=pick(K);while(!eat(k).length);t=eat(k);q=m("wEats",d.n[k][0]);ex=m("wEatsEx",d.n[k][0])}else if(w==="food"){do k=pick(K);while(!prey(k).length);t=prey(k);q=m("wFood",d.n[k][0]);ex=m("wFoodEx",d.n[k][0])}
 else if(w==="prod"){t=K.filter(function(z){return!prey(z).length});q=m("wProd");ex=m("wProdEx")}else{t=K.filter(function(z){return!eat(z).length});q=m("wTop");ex=m("wTopEx")}
 t.sort();var nmz=t.map(function(z){return d.n[z][0]}).join(", "),hl=E.filter(function(l){return w==="eats"?l[0]===k:w==="food"?l[1]===k:0}).map(function(l){return l.join(">")});
 return{q:q,a:"✓",s:{v:[]},ans:{v:t},ok:function(s){return s.v.slice().sort().join()===t.join()},ex:ex+" "+nmz+(/[\u0e00-\u0e7f]/.test(nmz)?"":"."),h:function(){return[]},hint:m("hiWeb"),tap:function(s,z){var i=s.v.indexOf(z);if(i<0)s.v.push(z);else s.v.splice(i,1)},sol:t,draw:function(s,e){return web(d,s,e?hl.concat(["-"]):0)}}};

/* pictures used by more than one unit are stored once: d.p_ is the name */
Object.keys(D).forEach(function(k){var d=D[k],p=d.p_&&(N.p||{})[d.p_];if(p)for(var i in p)if(d[i]==null)d[i]=p[i]});
T.s=function(a){var d=D[a[0]],r=B[d.k](d,a);if(r&&H.ko&&/[가-힣]/.test(r.q))["q","ex","hint"].forEach(function(k){if(r[k])r[k]=H.ko(String(r[k]))});return r};
X.S={B:B,D:D,wt:wt,wl:wl,tap:tap,ic:ic,es:es,web:web,curve:curve,cbase:cbase,CX:CX,CY:CY,tick:tick,pic:pic,lines:lines};

/* ---- free play: pictures whose parts explain themselves, curves with notes */
var P0=window.FIGLY;
window.FIGLY=function(L,Q){if(P0)P0(L,Q);var W=Q.W,row=Q.row,seen={};L.parts={};
 Object.keys(D).forEach(function(k){var d=D[k];if(d.k!=="cv"||!d.p)return;var p=d.p.slice(),f,z=d.c.filter(function(c,i){return d.c.map(function(q){return q[1]+"-"+q[2]}).indexOf(c[1]+"-"+c[2])===i});p.sm=d.sm;f=curve(p);W["m_"+k]=d.n||es(d.y);W[k+"_x"]=es(d.x);W["i_"+k]=d.c.map(function(c){return c[0]});
  function at(s){return z.filter(function(c){return s.x>=c[1]&&s.x<=c[2]})[0]}
  L.parts[k]={s:{x:(z[0][1]+z[0][2])/2},c:[["x","r",0,d.end||100,1,"",function(){return""}]],h:function(s){return[[CX(s.x),CY(f(s.x)),function(q){s.x=clamp(Math.round((q[0]-40)/3.06),0,d.end||100)}]]},d:function(s){var c=at(s);return cbase(d,f)+(c?rc(CX(c[1]),14,(c[2]-c[1])*3.06,190,"#ec6a1b22","none",0):"")+ln([CX(s.x),CY(f(s.x))],[CX(s.x),204],ORG,2,U.DASH)},o:function(s){var c=at(s);return row([c?c[3]:Q.m("hiCv")])}}});
 Object.keys(D).forEach(function(k){var d=D[k];if(!d.p||d.b==null||seen[d.p_||k]||["spot","map","mapg"].indexOf(d.k)<0)return;seen[d.p_||k]=1;var P=d.p.filter(function(p){return p[1]});W["m_"+k]=d.t||k;P.forEach(function(p){W["v_"+k+"_"+p[0]]=p[1]});W[k+"_v"]=Q.m("c_v");W["i_"+k]=d.i||W.i_all||[];
  L.parts[k]={s:{v:k+"_"+P[0][0]},c:P.length>13?[]:[["v","o",P.map(function(p){return k+"_"+p[0]}),1]],h:function(){return[]},g:function(s,z){function at(q){var e=document.elementFromPoint(q[0],q[1]),t=e&&e.closest&&e.closest("#figlab [data-f]");return t&&t.getAttribute("data-f")}var sv=document.querySelector("#figlab svg[viewBox='0 0 360 240']"),r=sv.getBoundingClientRect(),f=function(p){var i=at([r.left+p[0]*r.width/360,r.top+p[1]*r.height/240]);if(i&&P.some(function(x){return x[0]===i}))s.v=k+"_"+i};f(z);return f},
   d:function(s){var i=s.v.slice(k.length+1),p=P.filter(function(x){return x[0]===i})[0];return pic(d,{v:i},0)+plab(p,ORG)},o:function(s){var i=s.v.slice(k.length+1),p=P.filter(function(x){return x[0]===i})[0];return row(["<b>"+es(p[1].charAt(0).toUpperCase()+p[1].slice(1))+"</b>",p[2]?p[2].charAt(0).toUpperCase()+p[2].slice(1)+".":""])}}});
};
})();
