/* Figure quiz: 3 questions answered by moving the figure (top of geometry units, first tab).
   No words and no country in this file: the text and the list of units are in inc/fig/{country}.json (see inc/fig.php).
   Types: angle, pairs, para, rect, tri, line, mirror, move, net, circle, roll, vol, pyth, coord, sim, insc, sides, quad. Plain SVG, also for the folding nets. */
(function(){"use strict";
var R=document.getElementById("fig");if((!R||!window.FIG)&&!window.FIGN&&!window.FIGLAB)return;   /* the drawing helpers are also used by fig-num.js and fig-lab.js */
var X=window.FIG||{},W=X.t||(window.FIGN||window.FIGLAB).t,D=Math.PI/180,RED="#e4573d",BLU="#2f7fc6",GRN="#2f9a5f",YEL="#f2c14e",ORG="#f08a24",INK="#2b3a31",still=window.matchMedia&&matchMedia("(prefers-reduced-motion:reduce)").matches;
function rnd(a,b){return a+Math.floor(Math.random()*(b-a+1))}
function pick(a){return a[rnd(0,a.length-1)]}
function clamp(v,a,b){return Math.max(a,Math.min(b,v))}
function r2(v){return Math.round(v*100)/100}
/* numbers in the way of the country: W.dec (decimal sign), W.mul (times), W.div (divided by), W.pt (between the two coordinates) */
function loc(s){s=String(s);if(W.dec===","){s=s.replace(/\(([^(),;]*\d\.\d[^(),;]*), ([^(),;]*)\)|\(([^(),;]*), ([^(),;]*\d\.\d[^(),;]*)\)/g,function(_,a,b,c,d){return"("+(a||c)+(W.pt&&W.pt!==", "?W.pt:"; ")+(b||d)+")"}).replace(/(\d)\.(?=\d)/g,"$1,")}
 if(W.pt)s=s.replace(/\(((?:[xy−\d][^(),;]*)), ([^(),;]*)\)/g,"($1"+W.pt+"$2)");if(W.sin)s=s.replace(/(^|[>\d=−+] ?)sin (?=[θ½\dx−(])/g,"$1"+W.sin+" ");if(W.mul)s=s.replace(/ × /g," "+W.mul+" ");if(W.div)s=s.replace(/ ÷ /g," "+W.div+" ");if(W.pctl)s=s.replace(/(\d[\d.,\u2060]*)(?:<\/b>)?%/g,function(x,v){return"%"+v+(x.indexOf("</b>")>0?"</b>":"")});if(W.pct)s=s.replace(/(\d)(%|°C)/g,"$1\u00a0$2").replace(/(\d)[ \u00a0]°(?!C)/g,"$1°");if(W.col)s=s.replace(/([^\s\u00a0;]): /g,"$1\u00a0: ").replace(/ ([:;?!»])/g,"\u00a0$1").replace(/« /g,"«\u00a0");return/[가-힣]/.test(s)?ko(s):W.pl3?pl3(s):s}
/* Polish: [krok/kroki/kroków] takes the form that fits the number before it: 1, 2-4 (22-24 ...), 5 and more; 1,5 kroku has no form of its own here */
function pl3(s){return s.replace(/\[([^\[\]\/]+)\/([^\[\]\/]+)\/([^\[\]\/]+)\]/g,function(x,a,b,c,i){var t=/(\d[\d\u00a0.,]*)[\s\u00a0]*$/.exec(s.slice(0,i).replace(/<[^>]*>/g,"")),v;if(!t)return x;v=t[1].replace(/[\u00a0]/g,"").replace(/[.,]$/,"");if(/[.,]/.test(v))return b;v=+v;return v===1?a:v%10>1&&v%10<5&&(v%100<12||v%100>14)?b:c})}
/* Korean: [은/는] [이/가] [을/를] [과/와] [으로/로] and 이에요 / 예요 follow the sound of the word, number or unit before them */
function snd(h){var f=/<span class="fn">([^<]*)<\/span><span class="fd">[^<]*<\/span><\/span>(?:<[^>]*>)*$/.exec(h),t,c,k;if(/<\/sup>(?:<[^>]*>)*$|[²³]$/.test(h))return 1;t=(f?f[1]:h.replace(/<[^>]*>/g,"")).replace(/&[lg]t;/g,"").replace(/[\s\u00a0)\]}’”'"′.,!?|]+$/,"");t=t.replace(/([\dπ√]+)\/\d+$/,"$1");c=t.slice(-1);k=c.charCodeAt(0);
 if(k>=0xac00&&k<=0xd7a3){k=(k-0xac00)%28;return k===8?2:k?1:0}if(/\d/.test(c))return/[178]/.test(c)?2:/[036]/.test(c)?1:0;if(/\d[\s\u00a0]*[A-Za-z\/]+$/.test(t)&&!/\d[a-z]$/.test(t))return/(^|[^A-Za-z])(g|kg|mg|t|N)$/.test(t)?1:0;return/[lrLR]/.test(c)?2:/[mnMN]/.test(c)?1:0}
function ko(s){return s.replace(/\[(은\/는|이\/가|을\/를|과\/와|으로\/로)\]|(?:이에요|예요)(?![가-힣])/g,function(x,p,i){var b=snd(s.slice(0,i));if(!p)return b?"이에요":"예요";p=p.split("/");return p[0]==="으로"?p[b===1?0:1]:p[b?0:1]}).replace(/(\d) (?=시간|분(?![수모자의]))/g,"$1")}
function m(k){var a=arguments;return loc(String(W[k]==null?"["+k+"]":W[k]).replace(/\{(\d)\}/g,function(_,i){return a[+i+1]}))}
function P(c,a,r){return[c[0]+r*Math.cos(a*D),c[1]-r*Math.sin(a*D)]}
function A(c,p){return(Math.atan2(c[1]-p[1],p[0]-c[0])/D+360)%360}
function dif(a,b){return Math.abs((a-b+540)%360-180)}
function snap(v,l,g){for(var i=0;i<l.length;i++)if(Math.abs(v-l[i])<=g)return l[i];return v}
/* svg pieces */
function ln(a,b,c,w,x){return'<line x1="'+r2(a[0])+'" y1="'+r2(a[1])+'" x2="'+r2(b[0])+'" y2="'+r2(b[1])+'" stroke="'+(c||INK)+'" stroke-width="'+(w||3)+'" stroke-linecap="round" '+(x||"")+"/>"}
function pg(p,f,s,w,x){return'<polygon points="'+p.map(function(q){return r2(q[0])+","+r2(q[1])}).join(" ")+'" fill="'+(f||"none")+'" stroke="'+(s||INK)+'" stroke-width="'+(w==null?2.5:w)+'" stroke-linejoin="round" '+(x||"")+"/>"}
function tx(p,s,c,z,x){return'<text x="'+r2(p[0])+'" y="'+r2(p[1])+'" text-anchor="middle" dominant-baseline="central" font-size="'+(z||16)+'" font-weight="800" fill="'+(c||INK)+'" stroke="#fff" stroke-width="4" paint-order="stroke" stroke-linejoin="round" '+(x||"")+">"+loc(s)+"</text>"}
function dot(p,r,c){return'<circle cx="'+r2(p[0])+'" cy="'+r2(p[1])+'" r="'+r+'" fill="'+(c||INK)+'"/>'}
function arc(c,r,a,b,f){if(b-a<.5)return"";var p=P(c,a,r),q=P(c,b,r);return'<path d="M'+c+"L"+r2(p[0])+","+r2(p[1])+"A"+r+","+r+" 0 "+(b-a>180?1:0)+",0 "+r2(q[0])+","+r2(q[1])+'Z" fill="'+f+'" fill-opacity=".5" stroke="'+f+'" stroke-width="1.5"/>'}
function sq(c,a){return pg([c,P(c,a,14),[P(c,a,14)[0]+P(c,a+90,14)[0]-c[0],P(c,a,14)[1]+P(c,a+90,14)[1]-c[1]],P(c,a+90,14)],"none",RED,2)}
function mark(c,r,a,b,f){return Math.abs(b-a-90)<.01?sq(c,a):arc(c,r,a,b,f)}
function grid(x0,y0,s,nx,ny){var o='<g stroke="#d5e4da" stroke-width="1">',i;for(i=0;i<=nx;i++)o+='<path d="M'+(x0+i*s)+","+y0+"v"+ny*s+'"/>';for(i=0;i<=ny;i++)o+='<path d="M'+x0+","+(y0+i*s)+"h"+nx*s+'"/>';return o+"</g>"}
function area(p){var a=0;p.forEach(function(q,i){var n=p[(i+1)%p.length];a+=q[0]*n[1]-n[0]*q[1]});return Math.abs(a)/2}

/* ------------------------------------------------ the question types. Each returns
   {q, s (state), ans (state), draw(s,done), h(s) -> handles [[x,y,function(p){}]], ok(s), no(s) -> what went wrong, ex} */
var T={};
T.angle=function(k){
 var C=[180,205],t=k==="make"?pick([25,35,40,55,65,70,80,100,110,125,130,145,155]):k==="est"?pick([30,45,60,120,135,150]):pick([45,90,130]),st=k==="type"&&t===45?120:t>90?35:140;
 return{q:k==="type"?m(t===45?"qAcute":t===90?"qRight":"qObtuse"):m(k==="make"?"qMake":"qEst",t),s:{a:st},ans:{a:t},
  ok:function(s){return k==="make"?Math.abs(s.a-t)<=2:k==="est"?Math.abs(s.a-t)<=8:t===90?Math.abs(s.a-90)<=2:t===45?s.a>0&&s.a<90:s.a>90&&s.a<180},
  keep:k!=="make",
  no:function(s){return m("yours",Math.round(s.a)+"°")+" "+m(s.a<t?"openMore":"openLess")},ex:k==="type"?m(t===45?"exAcute":t===90?"exRight":"exObtuse"):m(k==="make"?"exMake":"exEst",t),
  h:function(s){var q=P(C,s.a,138);return[[q[0],q[1],function(p){var a=A(C,p);if(a>270)a=0;s.a=snap(Math.round(clamp(a,0,180)),[90],k==="make"?0:2)}]]},
  draw:function(s,d){var o="",i,q;
   if(k==="make"){o+='<path d="M52,205A128,128 0 0,1 308,205Z" fill="#fffdf0" stroke="#c9b98a" stroke-width="1.5"/>';
    for(i=0;i<=180;i+=5)o+=ln(P(C,i,128),P(C,i,i%10?122:117),"#8b7d57",i%30?1:1.8);
    for(i=0;i<=180;i+=10){q=P(C,i,108);o+='<text x="'+r2(q[0])+'" y="'+r2(q[1])+'" font-size="9.5" font-weight="700" fill="#4a4230" text-anchor="middle" dominant-baseline="central" transform="rotate('+(90-i)+" "+r2(q[0])+" "+r2(q[1])+')">'+i+"</text>";q=P(C,i,93);o+='<text x="'+r2(q[0])+'" y="'+r2(q[1])+'" font-size="7.5" font-weight="600" fill="#a89c78" text-anchor="middle" dominant-baseline="central" transform="rotate('+(90-i)+" "+r2(q[0])+" "+r2(q[1])+')">'+(180-i)+"</text>"}}
   o+=mark(C,42,0,s.a,RED)+ln(C,[330,205],INK,5)+ln(C,P(C,s.a,138),"#b97a34",5)+dot(C,6);
   if(d)o+=tx(P(C,s.a/2,s.a<40?86:64),Math.round(s.a)+"°",RED,20);return o}}};

T.pairs=function(k){
 var C=[180,k==="vert"?120:200],S=k==="comp"?90:180,c=k==="vert"?pick([100,120,130,140,160,230,250]):pick(k==="comp"?[["x2",30],["x4",18],["eq",45],["p20",35],["x5",15]]:[["x2",60],["x3",45],["x5",30],["p40",70],["eq",90],["p100",40]]),t=k==="vert"?c/2:c[1];
 return{q:k==="vert"?m("qVert",c):m(k==="comp"?"qComp":"qSupp")+" "+m(c[0]),s:{a:t>80?38:k==="comp"?(t>30?20:62):118},ans:{a:t},ok:function(s){return Math.abs(s.a-t)<=1},
  no:function(s){return k==="vert"?m("noVert",s.a,2*s.a):m("noPair",s.a,S-s.a)},ex:k==="vert"?m("exVert",c,t,180-t):m("exPair",S,t,S-t),
  h:function(s){var q=P(C,s.a,k==="vert"?98:145);return[[q[0],q[1],function(p){var a=A(C,p);if(a>270)a=0;s.a=Math.round(clamp(a,5,S-5))}]]},
  draw:function(s){var a=s.a,o="";
   if(k==="vert")return mark(C,34,0,a,RED)+mark(C,34,180,180+a,RED)+ln([40,120],[320,120],INK,4)+ln(P(C,a,98),P(C,a+180,98),"#b97a34",4)+dot(C,5)+tx(P(C,a/2,62),a+"°",RED,18)+tx(P(C,180+a/2,62),a+"°",RED,18);
   o+=mark(C,44,0,a,RED)+mark(C,56,a,S,BLU)+ln(k==="comp"?C:[30,200],[330,200],INK,4)+(k==="comp"?ln(C,[180,45],INK,4):"")+ln(C,P(C,a,145),"#b97a34",5)+dot(C,5);
   return o+tx(P(C,a/2,a<24?104:76),"a = "+a+"°","#b5331b",16)+tx(P(C,(a+S)/2,S-a<24?126:92),"b = "+(S-a)+"°","#1a5ca3",16)}}};

T.para=function(k){
 var t=pick([55,60,65,70,110,115,120,125]),d0=pick([-18,-13,12,17]),co=Math.cos(t*D)/Math.sin(t*D),U=[180+55*co,68],L=[180-52*co,175],v=k==="same"?180-t:t;
 return{q:m("qPara",m("n_"+k)),s:{d:d0},ans:{d:0},ok:function(s){return Math.abs(s.d)<=1},no:function(s){return m("noPara",m("N_"+k),v,t-s.d)},ex:m("ex_"+k,v,t),
  h:function(s){var q=P(L,s.d,318-L[0]);return[[q[0],q[1],function(p){var a=A(L,p);if(a>180)a-=360;s.d=Math.round(clamp(a,-24,24))}]]},
  draw:function(s){var a=t-s.d,o=ln(P(U,t,46),P(L,t+180,46),"#b97a34",4)+ln([30,U[1]],[330,U[1]],GRN,4)+ln(P(L,s.d+180,L[0]-32),P(L,s.d,318-L[0]),GRN,4),r=k==="corr"?[0,t]:k==="alt"?[180,180+t]:[180+t,360];
   o=mark(U,28,r[0],r[1],RED)+mark(L,28,s.d,s.d+a,BLU)+o;return o+tx(P(U,(r[0]+r[1])/2,54),v+"°","#b5331b",18)+tx(P(L,s.d+a/2,54),a+"°","#1a5ca3",18)}}};

T.tsum=function(k){
 var B=[80,205],E=[280,205],a,b,t;
 if(k==="iso"){t=pick([60,70,80,90,100,110,120]);a=b=(180-t)/2}else{t=k==="right"?pick([[30,60],[60,30],[35,55],[55,35],[45,45]]):pick([[50,60],[40,70],[70,50],[40,80],[60,60],[30,100],[55,65],[65,45],[35,75],[45,75]]);a=t[0];b=t[1]}
 function top(a,b){var y=200/(1/Math.tan(a*D)+1/Math.tan(b*D));return[B[0]+y/Math.tan(a*D),B[1]-y]}
 function g(s){var u=Math.round(dif(A(B,[s.x,s.y]),0)),v=Math.round(dif(A(E,[s.x,s.y]),180));return[u,v,180-u-v]}
 var q=top(a,b);
 return{q:k==="iso"?m("qTiso",t):m("qTsum",a,b),s:{x:a>55?235:115,y:a+b>115?150:95},ans:{x:q[0],y:q[1]},ok:function(s){var w=g(s);return Math.abs(w[0]-a)<=2&&Math.abs(w[1]-b)<=2},no:function(s){var w=g(s);return k==="iso"?m("noTiso",w[2],w[0],w[1]):m("noTsum",w[0],w[1])},ex:k==="iso"?m("exTiso",t,a):m("exTsum",a,b,180-a-b),
  h:function(s){return[[s.x,s.y,function(p){s.x=clamp(p[0],24,336);s.y=clamp(p[1],20,180)}]]},
  draw:function(s,d){var p=[s.x,s.y],w=g(s),u=A(p,B);return pg([B,E,p],"#fffaf0",INK,3)+arc(B,30,0,w[0],RED)+arc(E,30,180-w[1],180,BLU)+(d?mark(p,28,u,u+w[2],GRN)+tx(P(p,u+w[2]/2,w[2]<45?56:44),w[2]+"°","#1d6b40",18):"")+tx(P(B,w[0]/2,w[0]<30?66:52),w[0]+"°","#b5331b",17)+tx(P(E,180-w[1]/2,w[1]<30?66:52),w[1]+"°","#1a5ca3",17)}}};

T.rect=function(k){
 var S=22,O=[34,214],N=14,H=9,c,a,b,t,ok,q,ex;
 function find(f){for(var y=2;y<=H;y++)for(var x=y;x<=N;x++)if(f(x,y))return[x,y]}
 if(k==="area"){t=pick([12,18,20,24,28,30,32,35,36,40,42,48]);ok=function(x,y){return x*y===t};q=m("qArea",t);ex=function(x,y){return m("exArea",y,x,t)}}
 if(k==="side"){a=rnd(3,8);b=pick([3,4,5,6,7,8].filter(function(v){return v!==a}));t=a*b;ok=function(x,y){return x*y===t&&(x===a||y===a)};q=m("qSide",t,a);ex=function(){return m("exSide",a,b,t)}}
 if(k==="square"){a=rnd(3,8);t=a*a;ok=function(x,y){return x===a&&y===a};q=m("qSquare",t);ex=function(){return m("exArea",a,a,t)}}
 if(k==="peri"){a=rnd(3,8);b=rnd(2,7);if(a===b)b++;t=2*(a+b);ok=function(x,y){return x+y===a+b&&(x===a||y===a)};q=m("qPeri",t,a);ex=function(){return m("exPeri",a,b,t)}}
 if(k==="both"){a=rnd(4,9);b=rnd(2,a-1);t=a*b;ok=function(x,y){return x*y===t&&x+y===a+b};q=m("qBoth",t,2*(a+b));ex=function(){return m("exBoth",a,b,t,2*(a+b))}}
 if(k==="most"){a=rnd(3,7);ok=function(x,y){return x===a&&y===a};q=m("qMost",4*a);ex=function(){return m("exMost",a,a*a)}}
 c=find(ok)||(function(){for(var y=1;y<=H;y++)for(var x=1;x<=N;x++)if(ok(x,y))return[x,y]})();
 return{q:q,s:ok(3,2)?{w:2,h:1}:{w:3,h:2},ans:{w:c[0],h:c[1]},keep:1,ok:function(s){return ok(s.w,s.h)},no:function(s){var x=s.w,y=s.h;return k==="area"||k==="side"||k==="square"?m("noArea",y,x,x*y):m("noBoth",y,x,x*y,2*(x+y))},exf:function(s){return ex(s.w,s.h)},
  h:function(s){return[[O[0]+s.w*S,O[1]-s.h*S,function(p){s.w=clamp(Math.round((p[0]-O[0])/S),1,N);s.h=clamp(Math.round((O[1]-p[1])/S),1,H)}]]},
  draw:function(s){var o=grid(O[0],O[1]-H*S,S,N,H),x=s.w*S,y=s.h*S,i,j;o+=pg([O,[O[0]+x,O[1]],[O[0]+x,O[1]-y],[O[0],O[1]-y]],"#ffe9b0",ORG,3);
   for(i=1;i<s.w;i++)o+=ln([O[0]+i*S,O[1]-1],[O[0]+i*S,O[1]-y+1],"#e9b95a",1);for(j=1;j<s.h;j++)o+=ln([O[0]+1,O[1]-j*S],[O[0]+x-1,O[1]-j*S],"#e9b95a",1);
   return o+tx([O[0]+x/2,O[1]+14],s.w,INK,17)+tx([O[0]-15,O[1]-y/2],s.h,INK,17)}}};

T.tri=function(k){
 var S=20,O=[30,214],NX=15,NY=9,b,h,c=0,t,x0;
 do{b=rnd(4,k==="par"?7:8);h=rnd(3,8);c=k==="trap"?rnd(2,b-1):0;t=k==="par"?b*h:(b+c)*h/2}while(t%1||t<8);x0=k==="par"?3:Math.floor((NX-b)/2);
 var B=[O[0]+x0*S,O[1]],E=[B[0]+b*S,O[1]];
 function pts(s){var p=[O[0]+s.x*S,O[1]-s.y*S];return k==="par"?[B,E,[p[0]+b*S,p[1]],p]:k==="trap"?[B,E,[p[0]+c*S,p[1]],p]:[B,E,p]}
 return{q:m({tri:"qTri",right:"qTriR",par:"qPar",trap:"qTrap"}[k],t),s:{x:x0+1,y:h>5?3:7},ans:{x:k==="right"?x0:x0+(k==="tri"?2:1),y:h},keep:1,ok:function(s){return s.y===h&&(k!=="right"||s.x===x0||s.x===x0+b)},
  no:function(s){var a=k==="par"?b*s.y:(b+c)*s.y/2;return k==="right"&&s.y===h?m("noRight"):m("noTri",a)},ex:m({tri:"exTri",right:"exTri",par:"exPar",trap:"exTrap"}[k],b,h,t,c),
  h:function(s){return[[O[0]+s.x*S,O[1]-s.y*S,function(p){s.x=clamp(Math.round((p[0]-O[0])/S),0,NX-(k==="par"?b:c));s.y=clamp(Math.round((O[1]-p[1])/S),1,NY)}]]},
  draw:function(s,d){var p=pts(s),q=[O[0]+s.x*S,O[1]-s.y*S],o=grid(O[0],O[1]-NY*S,S,NX,NY),dash='stroke-dasharray="6 5"';
   if(d&&k==="par")o+=pg([[B[0],B[1]],E,[E[0],q[1]],[B[0],q[1]]],"#dcecff",BLU,2,dash);
   if(d&&k!=="par"){var e=p[2],f=[E[0]+(c?0:0)+(p[p.length-1][0]-B[0]),q[1]];if(k==="trap")o+=pg([E,[E[0]+c*S,E[1]],[p[2][0]+b*S,q[1]],p[2]],"#dcecff",BLU,2,dash);else o+=pg([E,[E[0]+q[0]-B[0],q[1]],e],"#dcecff",BLU,2,dash)}
   o+=pg(p,"#ffe9b0",ORG,3,'fill-opacity=".85"');var hx=clamp(q[0],B[0],E[0])===q[0]?q[0]:q[0];if(q[0]<B[0]||q[0]>E[0])o+=ln([hx,O[1]],q[0]<B[0]?B:E,"#7a857d",1.5,dash);
   o+=ln(q,[hx,O[1]],RED,2.5,dash)+tx([hx+(hx>300?-14:14),(q[1]+O[1])/2],s.y,"#b5331b",17)+tx([(B[0]+E[0])/2,O[1]+14],b,INK,17);if(k==="trap")o+=tx([q[0]+c*S/2,q[1]-13],c,INK,17);return o}}};

function reg(n,r,a){var p=[];for(var i=0;i<n;i++)p.push(P([0,0],(a||90)+i*360/n,r));return p}
T.line=function(){
 var C=[180,120],F=pick([["rect",[[-88,-50],[88,-50],[88,50],[-88,50]],[0,90]],["iso",[[0,-80],[62,62],[-62,62]],[90]],["square",[[-66,-66],[66,-66],[66,66],[-66,66]],[0,45,90,135]],["rhombus",[[0,-52],[90,0],[0,52],[-90,0]],[0,90]],["arrow",[[90,0],[24,-66],[24,-28],[-80,-28],[-80,28],[24,28],[24,66]],[0]],["hexagon",reg(6,82),[0,30,60,90,120,150]],["kite",[[0,-84],[58,-24],[0,84],[-58,-24]],[90]],["pentagon",reg(5,84),[18,54,90,126,162]],["para",null,[]]].slice(0,8)),p=F[1],ax=F[2],a0=pick([20,38,70,110,140].filter(function(a){return ax.every(function(b){return dif(2*a,2*b)>14})})),an=pick(ax);
 function clip(p,a,sg){var n=[Math.sin(a*D),Math.cos(a*D)],o=[],f=function(q){return sg*(q[0]*n[0]+q[1]*n[1])};p.forEach(function(q,i){var r=p[(i+1)%p.length],u=f(q),v=f(r);if(u>=0)o.push(q);if(u*v<0)o.push([q[0]+(r[0]-q[0])*u/(u-v),q[1]+(r[1]-q[1])*u/(u-v)])});return o}
 function fold(p,a,k){var n=[Math.sin(a*D),Math.cos(a*D)],c=1-Math.cos(k*Math.PI);return p.map(function(q){var u=q[0]*n[0]+q[1]*n[1];return[q[0]-c*u*n[0],q[1]-c*u*n[1]]})}
 function at(p){return p.map(function(q){return[q[0]+C[0],q[1]+C[1]]})}
 return{q:m("qLine"),s:{a:a0,k:0},ans:{a:an,k:0},anim:"k",ok:function(s){return ax.some(function(b){return dif(2*s.a,2*b)<=5})},fix:function(s){ax.forEach(function(b){if(dif(2*s.a,2*b)<=5)s.a=b})},no:function(){return m("noLine")},ex:m(ax.length===1?"exLine1":"exLine",ax.length),
  h:function(s){var q=P(C,s.a,108);return[[q[0],q[1],function(p){s.k=0;s.a=snap(Math.round(A(C,p)),[0,15,30,45,54,60,75,90,105,120,126,135,150,165,180,210,225,240,270,300,315,330,360],2)}]]},
  draw:function(s){var o="",k=s.k||0;if(k){o+=pg(at(p),"#eef4f0","#9fb3a7",2,'stroke-dasharray="5 5"')+pg(at(clip(p,s.a,1)),"#ffe9b0",ORG,2.5)+pg(at(fold(clip(p,s.a,-1),s.a,k)),k>.5?BLU:"#ffdc86",k>.5?BLU:ORG,2.5,'fill-opacity="'+(k>.5?.55:.9)+'"')}else o+=pg(at(p),"#ffe9b0",ORG,3);
   return o+ln(P(C,s.a,108),P(C,s.a+180,108),RED,3,'stroke-dasharray="9 7"')}}};

T.mirror=function(){
 var S=20,O=[180,120],a=[[rnd(3,6),rnd(2,4)],[rnd(2,6),-rnd(1,4)]],t=5,b=-5;
 function pt(x,y){return[O[0]+x*S,O[1]-y*S]}
 function near(i){var x=a[i][0],y=a[i][1];return[clamp(x+(x>4?-2:2),1,8),clamp(y+(i?1:-1),-5,5)]}
 return{q:m("qMirror"),s:{p:[near(0),near(1)]},ans:{p:a},ok:function(s){return s.p.every(function(q,i){return q[0]===a[i][0]&&q[1]===a[i][1]})},no:function(){return m("noMirror")},ex:m("exMirror"),
  h:function(s){return s.p.map(function(q,i){var c=pt(q[0],q[1]);return[c[0],c[1],function(p){s.p[i]=[clamp(Math.round((p[0]-O[0])/S),0,8),clamp(Math.round((O[1]-p[1])/S),-5,5)]}]})},
  draw:function(s,d){var o=grid(20,20,S,16,10),l=[pt(0,t),pt(-a[0][0],a[0][1]),pt(-a[1][0],a[1][1]),pt(0,b)],r=[pt(0,t),pt(s.p[0][0],s.p[0][1]),pt(s.p[1][0],s.p[1][1]),pt(0,b)];
   o+=pg(l,"#ffe9b0",ORG,3)+pg(r,"#dcecff",BLU,3)+ln([180,12],[180,228],RED,3,'stroke-dasharray="9 7"');l.slice(1,3).forEach(function(q){o+=dot(q,5,"#8a4500")});if(d)[0,1].forEach(function(i){o+=ln(l[i+1],r[i+1],"#7a857d",1.5,'stroke-dasharray="4 4"')});return o}}};

T.move=function(k){
 var S=17,O=[180,120],B=pick([[[2,1],[5,1],[2,4]],[[1,2],[4,2],[4,5]],[[2,1],[6,2],[3,4]],[[1,1],[4,2],[2,5]]]),sx=k==="trans"?-1:pick([1,-1]),sy=pick([1,-1]),p=B.map(function(q){return[q[0]*sx,q[1]*sy]}),dx,dy,g,ax,s0,an,L=["A","B","C"];
 if(k==="trans"){dx=rnd(3,8);dy=-sy*rnd(1,5);s0={x:0,y:0};an={x:dx,y:dy}}
 if(k==="rot"){g=pick([90,180,270]);s0={g:0};an={g:g}}
 if(k==="refl"){ax=pick(["x","y"]);an={p:p.map(function(q){return ax==="x"?[q[0],-q[1]]:[-q[0],q[1]]})};s0={p:an.p.map(function(q,i){return[clamp(q[0]+[1,-1,2][i],-10,10),clamp(q[1]+[-1,1,1][i],-6,6)]})}}
 function pt(q){return[O[0]+q[0]*S,O[1]-q[1]*S]}
 function im(s){return k==="trans"?p.map(function(q){return[q[0]+s.x,q[1]+s.y]}):k==="refl"?s.p:p.map(function(q){var c=Math.cos(s.g*D),n=Math.sin(s.g*D);return[q[0]*c-q[1]*n,q[0]*n+q[1]*c]})}
 function co(q){return"("+(q[0]+", "+q[1]).replace(/-/g,"−")+")"}
 function sj(v){return W.jp?sg(v).replace(" ",""):sg(v)}
function sg(v){return v<0?"− "+-v:"+ "+v}
 var a0=A([0,0],[p[0][0],-p[0][1]]);
 return{q:k==="trans"?m("qTrans",sj(dx),sj(dy)):k==="refl"?m("qRefl",ax):m("qRot"+g),s:s0,ans:an,ok:function(s){return k==="trans"?s.x===dx&&s.y===dy:k==="rot"?dif(s.g,g)<=3:s.p.every(function(q,i){return q[0]===an.p[i][0]&&q[1]===an.p[i][1]})},
  no:function(s){return k==="trans"?m("noTrans",sj(s.x),sj(s.y)):k==="rot"?m("noRot"):m("noRefl",ax)},ex:k==="trans"?m("exTrans",co(p[0]),co([p[0][0]+dx,p[0][1]+dy])):k==="refl"?m("exRefl"+ax,co(p[0]),co(an.p[0])):m("exRot"+g,co(p[0]),co(im(an)[0].map(Math.round))),
  h:function(s){if(k==="refl")return s.p.map(function(q,i){var c=pt(q);return[c[0],c[1],function(z){s.p[i]=[clamp(Math.round((z[0]-O[0])/S),-10,10),clamp(Math.round((O[1]-z[1])/S),-6,6)]}]});
   var c=pt(im(s)[0]);return[[c[0],c[1],k==="trans"?function(z){s.x=clamp(Math.round((z[0]-O[0])/S)-p[0][0],-9,12);s.y=clamp(Math.round((O[1]-z[1])/S)-p[0][1],-9,9)}:function(z){s.g=snap(Math.round((A(O,z)-a0+720)%360),[0,90,180,270,360],7)%360}]]},
  draw:function(s,d){var o=grid(O[0]-10*S,O[1]-6*S,S,20,12),i,q=im(s);o+=ln([8,120],[352,120],"#6b7a70",1.8)+ln([180,14],[180,226],"#6b7a70",1.8);for(i=-8;i<=8;i+=4)if(i){o+=tx([O[0]+i*S,O[1]+10],(""+i).replace("-","−"),"#6b7a70",10);if(Math.abs(i)<5)o+=tx([O[0]-11,O[1]-i*S],(""+i).replace("-","−"),"#6b7a70",10)}
   o+=tx([348,108],"x","#6b7a70",12)+tx([190,16],"y","#6b7a70",12);
   if(k==="refl")o+=ax==="x"?ln([10,120],[350,120],RED,3,'stroke-dasharray="8 6"'):ln([180,14],[180,226],RED,3,'stroke-dasharray="8 6"');
   if(d&&k==="rot"){var u=pt(p[0]),v=pt(q[0]);o+=ln(O,u,"#7a857d",1.5,'stroke-dasharray="4 4"')+ln(O,v,"#7a857d",1.5,'stroke-dasharray="4 4"')}
   if(k==="rot")o+=dot(O,5,RED);
   var g0=p.reduce(function(a,b){return[a[0]+b[0]/3,a[1]+b[1]/3]},[0,0]),g1=q.reduce(function(a,b){return[a[0]+b[0]/3,a[1]+b[1]/3]},[0,0]);
   function lb(z,c){return function(w,i){var a=pt(w),b=pt(c),l=Math.hypot(a[0]-b[0],a[1]-b[1])||1;return tx([a[0]+(a[0]-b[0])/l*15,a[1]+(a[1]-b[1])/l*15],L[i]+z,z?"#1a5ca3":"#8a4500",12)}}
   return o+pg(p.map(pt),"#ffe9b0",ORG,2.5,'fill-opacity=".85"')+pg(q.map(pt),"#bcdcff",BLU,2.5,'fill-opacity=".75"')+p.map(lb("",g0)).join("")+q.map(lb("′",g1)).join("")}}};

/* nets: faces are rectangles in the flat net; folding turns each face about the edges it hangs on, up to the base */
var NETS=["#...|####|#...","#...|####|.#..","#...|####|..#.","#...|####|...#",".#..|####|.#..",".#..|####|..#.","##..|.###|.#..","##..|.###|..#.","##..|.###|...#","##..|.##.|..##","###..|..###"],BAD=["#..#|####","#.#.|####","#####|#....","#####|.#...","#####|..#..","######","#.##|###.","##..|.#..|.###"];
function cells(s,z){var c=[],i,j,g=s.split("|");for(j=0;j<g.length;j++)for(i=0;i<g[j].length;i++)if(g[j][i]==="#")c.push({x:i*z,y:j*z,w:z,h:z,p:-1});
 var mx=c.reduce(function(a,q){return a+q.x},0)/c.length,my=c.reduce(function(a,q){return a+q.y},0)/c.length,b=0,best=1e9;c.forEach(function(q,i){var v=Math.hypot(q.x-mx,q.y-my);if(v<best){best=v;b=i}});
 var Q=[b],sn={};sn[b]=1;while(Q.length){var u=Q.shift();c.forEach(function(q,i){if(sn[i])return;var a=c[u];if(Math.abs(q.x-a.x)+Math.abs(q.y-a.y)===z){sn[i]=1;q.p=u;q.s=q.x>a.x?"r":q.x<a.x?"l":q.y>a.y?"d":"u";Q.push(i)}})}return c}
function boxnet(a,b,c){return[{x:0,y:0,w:a,h:b,p:-1},{x:a,y:0,w:c,h:b,p:0,s:"r"},{x:-c,y:0,w:c,h:b,p:0,s:"l"},{x:0,y:-c,w:a,h:c,p:0,s:"u"},{x:0,y:b,w:a,h:c,p:0,s:"d"},{x:a+c,y:0,w:a,h:b,p:1,s:"r"}]}
function face3(F,i,k){var f=F[i],p=[[f.x,f.y,0],[f.x+f.w,f.y,0],[f.x+f.w,f.y+f.h,0],[f.x,f.y+f.h,0]],c=Math.cos(k*Math.PI/2),n=Math.sin(k*Math.PI/2);
 while(f.p>=0){var e={r:[0,f.x,1],l:[0,f.x+f.w,-1],d:[1,f.y,1],u:[1,f.y+f.h,-1]}[f.s];p=p.map(function(q){var o=q.slice(),d=(q[e[0]]-e[1])*e[2],z=q[2];o[e[0]]=e[1]+e[2]*(d*c-z*n);o[2]=d*n+z*c;return o});f=F[f.p]}return p}
function mid(p){return[0,1,2].map(function(i){return(p[0][i]+p[2][i])/2})}
function opp(F,i){var a=mid(face3(F,i,1)),b=-1,d=-1;F.forEach(function(f,j){var c=mid(face3(F,j,1)),v=[0,1,2].map(function(t){return Math.abs(a[t]-c[t])}),z=v.filter(function(t){return t>.01});if(z.length===1&&z[0]>d){d=z[0];b=j}});return b}
function isCube(F){var s={};F.forEach(function(f,i){s[mid(face3(F,i,1)).map(function(v){return Math.round(v*10)}).join()]=1});return Object.keys(s).length===6}
T.net=function(k){
 var F,red=-1,an,dim=null,good=true,col=["#ffe3a1","#cfe6ff","#cdeed9","#f6d2ea","#e2d6fb","#ffd9bf"];
 if(k==="yn"){good=Math.random()<.5;F=cells(good?pick(NETS):pick(BAD),1)}
 else if(k==="opp"){F=cells(pick(NETS),1);red=rnd(0,5);an=opp(F,red)}
 else{dim=pick([[4,3,2],[5,3,2],[5,4,2],[4,2,3],[5,2,3],[4,3,1]]);F=boxnet(dim[0],dim[1],dim[2]);red=rnd(0,5);an=opp(F,red)}
 var f=red>=0?F[red]:null,SA=dim?2*(dim[0]*dim[1]+dim[1]*dim[2]+dim[0]*dim[2]):0;
 return{q:k==="yn"?m("qNet"):k==="opp"?m("qOpp"):m("qBox",f.w,f.h),mode:k==="yn"?"yn":"tap",good:good,s:{k:0,az:0,t:-1},ans:{},anim:"k",fold:1,an:an,red:red,ok:function(s){return s.t===an},no:function(){return m(k==="yn"?(good?"noNetY":"noNetN"):"noOpp")},
  ex:k==="yn"?m(good?"exNetY":"exNetN"):k==="opp"?m("exOpp"):m("exBox",f.w*f.h,dim[0]*dim[1],dim[1]*dim[2],dim[0]*dim[2],SA),h:function(){return[]},
  draw:function(s,d){var el=(90-52*Math.min(1,s.k*1.6))*D,az=(s.az-32*Math.min(1,s.k*1.6))*D,L=F.map(function(q,i){var p=face3(F,i,s.k),v=p.map(function(a){var x=a[0]*Math.cos(az)-a[1]*Math.sin(az),y=a[0]*Math.sin(az)+a[1]*Math.cos(az);return[x,y*Math.sin(el)-a[2]*Math.cos(el),y*Math.cos(el)+a[2]*Math.sin(el)]});return{i:i,v:v,z:v.reduce(function(a,b){return a+b[2]},0)}}).sort(function(a,b){return a.z-b.z});
   var xs=[],ys=[];L.forEach(function(q){q.v.forEach(function(p){xs.push(p[0]);ys.push(p[1])})});var x0=Math.min.apply(0,xs),x1=Math.max.apply(0,xs),y0=Math.min.apply(0,ys),y1=Math.max.apply(0,ys),w0=0,h0=0,fx=[],fy=[];F.forEach(function(q){fx.push(q.x,q.x+q.w);fy.push(q.y,q.y+q.h)});w0=Math.max.apply(0,fx)-Math.min.apply(0,fx);h0=Math.max.apply(0,fy)-Math.min.apply(0,fy);
   var z0=Math.min(310/w0,204/h0),z1=dim?150/Math.max(dim[0],dim[1]):96,Z=z0+(z1-z0)*s.k;Z=Math.min(Z,320/(x1-x0),212/(y1-y0));
   return L.map(function(q){var p=q.v.map(function(a){return[180+(a[0]-(x0+x1)/2)*Z,120+(a[1]-(y0+y1)/2)*Z]}),c=q.i===red?RED:d&&q.i===an?BLU:col[q.i],g=q.i===red||(d&&q.i===an),o=pg(p,c,"#4d443b",2.2,'fill-opacity="'+(s.k>0?.86:1)+'" data-f="'+q.i+'"'+(d?"":' class="tap" tabindex="0" role="button" aria-label="'+m("face",q.i+1)+'"'));
    if(area(p)>500){var e=[(p[0][0]+p[2][0])/2,(p[0][1]+p[2][1])/2];if(dim)o+=tx(e,F[q.i].w+" × "+F[q.i].h,INK,14,'pointer-events="none"')}return o}).join("")}}};

T.circle=function(k){
 var U=21,C=[180,120],r,b=0,t,q,ex,rl=W.rl||"r = ";
 function cc(v){return W.pi?r2(v)+"π":(3.14*v).toFixed(W.hun?3:1).replace(W.hun?/\.?0+$/:/^$/,"")}
 if(k==="rad"){r=pick([1.5,2,2.5,3,3.5,4,4.5]);q=m("qRad",r);ex=m("exRad",r,2*r)}
 if(k==="circ"){r=rnd(3,10)/2;t=cc(2*r);q=m("qCirc",t);ex=m("exCirc",r,t)}
 if(k==="area"){r=W.hun?pick([1,2,3,4,5]):rnd(3,10)/2;t=cc(r*r);q=m("qCArea",t);ex=m("exCArea",r,t)}
 if(k==="diam"){r=pick([1.5,2.5,3.5,4.5,2,3]);q=m("qDiam",2*r);ex=m("exDiam",2*r,r)}
 if(k==="times"){t=pick([[2,4,2],[1,9,3],[1.5,9,3],[2.5,4,2],[1.5,4,2],[1,16,4],[1,25,5]]);b=t[0];r=b*t[2];q=m("qTimes",t[1]);ex=m("exTimes",t[2],t[1],b,r)}
 return{q:q,s:{r:r>3?1.5:4.5,g:25},ans:{r:r,g:25},ok:function(s){return Math.abs(s.r-r)<.01},no:function(s){return k==="circ"?m("noCirc",s.r,cc(2*s.r)):k==="area"?m("noCArea",s.r,cc(s.r*s.r)):k==="diam"||k==="rad"?m("noDiam",s.r,2*s.r):m("noTimes",s.r,r2(s.r*s.r/b/b).toString().replace(/(\.\d)\d$/,"$1"))},ex:ex,
  h:function(s){var p=P(C,s.g,s.r*U);return[[p[0],p[1],function(z){s.r=clamp(Math.round(Math.hypot(z[0]-C[0],z[1]-C[1])/U*2)/2,.5,5);s.g=A(C,z)}]]},
  draw:function(s,d){var p=P(C,s.g,s.r*U),o='<circle cx="180" cy="120" r="'+s.r*U+'" fill="#ffe9b0" stroke="'+ORG+'" stroke-width="3.5"/>';if(b)o+='<circle cx="180" cy="120" r="'+b*U+'" fill="#bcdcff" stroke="'+BLU+'" stroke-width="3"/>';
   if((k==="diam"&&d)||k==="rad")o+=ln(P(C,s.g+180,s.r*U),C,BLU,3);o+=ln(C,p,RED,3.5)+dot(C,5);return o+tx([180,s.r*U+134>228?226:s.r*U+136],(k==="rad"?W.dl||"d = ":rl)+(k==="rad"?2*s.r:s.r)+" "+(W.un||"cm"),"#b5331b",17)+(b?tx([58,20],rl+b+" "+(W.un||"cm"),"#1a5ca3",17):"")}}};
T.roll=function(){
 var d=pick([2,3,4]),U=21,O=[50,172],c=3.14*d;
 return{q:m("qRoll",d),s:{x:d*2,k:0},ans:{x:r2(c),k:0},anim:"k",ok:function(s){return Math.abs(s.x-c)<=.45},no:function(s){return m("noRoll",r2(s.x))},ex:m("exRoll",d,c.toFixed(2)),
  h:function(s){return[[O[0]+s.x*U,O[1]+34,function(p){s.k=0;s.x=r2(clamp(Math.round((p[0]-O[0])/U*10)/10,0,14))}]]},
  draw:function(s){var i,o=ln([8,O[1]],[354,O[1]],INK,3),x=O[0]+s.k*Math.PI*d*U,R0=d*U/2,cy=O[1]-R0,a=-90-s.k*360;for(i=0;i<=14;i++)o+=ln([O[0]+i*U,O[1]],[O[0]+i*U,O[1]+(i%2?5:8)],INK,1.5)+(i%2?"":tx([O[0]+i*U,O[1]+17],i,INK,11));
   if(s.k)o+=ln(O,[x,O[1]],RED,7);var fx=O[0]+s.x*U;o+=ln([fx,O[1]+34],[fx,O[1]-46],"#8a4500",2.5)+pg([[fx,O[1]-46],[fx+24,O[1]-37],[fx,O[1]-28]],GRN,GRN,1);
   o+='<circle cx="'+r2(x)+'" cy="'+cy+'" r="'+R0+'" fill="#bcdcff" fill-opacity=".8" stroke="'+BLU+'" stroke-width="4"/>';var g=P([x,cy],a,R0);return o+ln([x,cy],g,RED,3)+dot(g,5,RED)+dot([x,cy],4)}}};

/* ---- solids: a box of unit cubes, upright prism, cylinder, cone (also used by the free play) */
function pv(v){return W.pi?(v===1?"":r2(v))+"π":String(r2(3.14*v))}
function boxv(l,w,t,S,O,sh){var Y=[.6*S,-.42*S],o="",i;function q(x,y,z){return[O[0]+x*S+y*Y[0],O[1]-z*S+y*Y[1]]}
 o=pg([q(0,0,0),q(l,0,0),q(l,0,t),q(0,0,t)],"#ffd98a","#8a5a00",2.5)+pg([q(0,0,t),q(l,0,t),q(l,w,t),q(0,w,t)],"#fff1cf","#8a5a00",2.5)+pg([q(l,0,0),q(l,w,0),q(l,w,t),q(l,0,t)],"#f2b95c","#8a5a00",2.5);
 for(i=1;i<l;i++)o+=ln(q(i,0,0),q(i,0,t),"#8a5a00",1)+ln(q(i,0,t),q(i,w,t),"#8a5a00",1);for(i=1;i<w;i++)o+=ln(q(0,i,t),q(l,i,t),"#8a5a00",1)+ln(q(l,i,0),q(l,i,t),"#8a5a00",1);for(i=1;i<t;i++)o+=ln(q(0,0,i),q(l,0,i),"#8a5a00",1)+ln(q(l,0,i),q(l,w,i),"#8a5a00",1);
 return{o:o,q:q}}
function ell(c,r,f,x){return'<ellipse cx="'+c[0]+'" cy="'+r2(c[1])+'" rx="'+r+'" ry="'+r2(r*.28)+'" fill="'+f+'" stroke="#8a5a00" stroke-width="2.5" '+(x||"")+"/>"}
function upr(k,s,S,c){var t=s.h*S,r=s.r*S,o="",T0=[c[0],c[1]-t];
 if(k==="pri"){var a=s.a*S,b=s.b*S,B=[[c[0]-a/2-b*.2,c[1]+b*.12],[c[0]+a/2-b*.2,c[1]+b*.12],[c[0]-a/2+b*.35,c[1]-b*.3]],U=B.map(function(q){return[q[0],q[1]-t]});
  return pg([B[0],B[1],U[1],U[0]],"#ffd98a","#8a5a00",2.5)+ln(B[2],B[0],"#8a5a00",1.5,'stroke-dasharray="4 4"')+ln(B[2],B[1],"#8a5a00",1.5,'stroke-dasharray="4 4"')+ln(B[2],U[2],"#8a5a00",1.5,'stroke-dasharray="4 4"')+pg(U,"#fff1cf","#8a5a00",2.5)}
 if(k==="cone")return ell(c,r,"#fff1cf",'stroke-dasharray="5 4"')+'<path d="M'+r2(c[0]-r)+","+c[1]+"L"+T0+"L"+r2(c[0]+r)+","+c[1]+"A"+r+","+r2(r*.28)+" 0 0,1 "+r2(c[0]-r)+","+c[1]+'Z" fill="#ffd98a" fill-opacity=".8" stroke="#8a5a00" stroke-width="2.5" stroke-linejoin="round"/>';
 return'<path d="M'+r2(c[0]-r)+","+T0[1]+"V"+c[1]+"A"+r+","+r2(r*.28)+" 0 0,0 "+r2(c[0]+r)+","+c[1]+"V"+T0[1]+'Z" fill="#ffd98a" stroke="#8a5a00" stroke-width="2.5"/>'+ell(T0,r,"#fff1cf")}
function mo(a,b){return W[a]==null?b:a}
T.vol=function(k){
 var S=21,O=[48,206],t,d,fx3=k==="side";
 if(k==="box"||k==="cube"||fx3){
  t=k==="cube"?pick([[2,2,2],[3,3,3],[4,4,4]]):fx3?pick([[5,3,4],[4,2,5],[6,2,3],[5,4,3],[6,3,2],[4,3,5]]):pick([[4,3,2],[5,3,2],[4,2,3],[5,4,2],[6,2,3],[5,2,4]]);var V=t[0]*t[1]*t[2];
  return{q:k==="cube"?m("qCube",V):fx3?m("qVolH",t[1],t[0],V):m("qVol",V),s:fx3?{l:t[0],w:t[1],h:1}:{l:2,w:1,h:2},ans:{l:t[0],w:t[1],h:t[2]},keep:true,ok:function(s){return s.l*s.w*s.h===V&&(k!=="cube"||(s.l===s.w&&s.w===s.h))},
   no:function(s){return m("noVol",s.w*s.l,s.h,s.l*s.w*s.h)},ex:"",exf:function(s){return m(k==="cube"?mo("exCube","exVol"):"exVol",s.w,s.l,s.h,s.l*s.w*s.h)},
   h:function(s){var q=boxv(s.l,s.w,s.h,S,O).q,a=[[q(0,0,s.h)[0],q(0,0,s.h)[1],function(p){s.h=clamp(Math.round((O[1]-p[1])/S),1,7)}]];if(fx3)return a;var e=q(s.l,0,0),b=q(s.l,s.w,s.h);
    return a.concat([[e[0],e[1],function(p){s.l=clamp(Math.round((p[0]-O[0])/S),1,8)}],[b[0],b[1],function(p){s.w=clamp(Math.round((p[0]-O[0]-s.l*S)/(.6*S)),1,5)}]])},
   draw:function(s){var b=boxv(s.l,s.w,s.h,S,O),q=b.q;return b.o+tx([q(s.l/2,0,0)[0],O[1]+15],s.l,"#1a5ca3",17)+tx([O[0]-16,q(0,0,s.h/2)[1]],s.h,"#b5331b",17)+tx([q(s.l,s.w/2,0)[0]+14,q(s.l,s.w/2,0)[1]+8],s.w,"#1d6b40",17)}}}
 d=k==="pri"?pick([[4,3,5],[4,4,3],[6,3,4],[5,4,6],[4,5,5],[6,4,3]]):k==="cone"?pick([[2,0,3],[3,0,4],[3,0,5],[2,0,6],[3,0,6]]):pick([[2,0,5],[3,0,4],[1,0,7],[2,0,3],[3,0,6]]);
 var bn=k==="pri"?d[0]*d[1]/2:d[0]*d[0],bs=k==="pri"?String(bn):pv(bn),C=[180,205];
 function vol(h){var v=bn*h/(k==="cone"?3:1);return k==="pri"?String(v):pv(Math.round(v*1000)/1000)}
 return{q:m("qV",bs,vol(d[2])),s:{a:d[0],b:d[1],r:d[0],h:d[2]===2?5:2},ans:{h:d[2]},ok:function(s){return s.h===d[2]},no:function(s){return m("noVolB",s.h,vol(s.h))},ex:m(k==="cone"?"exVolC":"exVolB",bs,d[2],vol(d[2])),
  h:function(s){return[[C[0],C[1]-s.h*S,function(p){s.h=clamp(Math.round((C[1]-p[1])/S),1,8)}]]},
  draw:function(s,dn){return(k==="cone"&&dn?'<g opacity=".35">'+upr("cyl",s,S,C)+"</g>":"")+upr(k,s,S,C)+ln([300,C[1]],[300,C[1]-s.h*S],"#b5331b",3)+ln([293,C[1]],[307,C[1]],"#b5331b",3)+ln([293,C[1]-s.h*S],[307,C[1]-s.h*S],"#b5331b",3)+tx([324,C[1]-s.h*S/2],s.h+" "+(W.ul||"cm"),"#b5331b",16)}}};

/* ---- Pythagorean theorem */
function rt2(v){var q=1,i;for(i=2;i*i<=v;i++)if(v%(i*i)===0)q=i;v=v/q/q;return v===1?String(q):(q===1?"":q)+"√"+v}
function psq(a,b,U){var x0=180-(a+b+a)*U/2+a*U,y0=120+(a+b+b)*U/2-b*U,C=[x0,y0],A0=[x0,y0-a*U],B0=[x0+b*U,y0];return{C:C,A:A0,B:B0,o:pg([C,A0,[x0-a*U,A0[1]],[x0-a*U,y0]],"#ffd0c4",RED,2.5)+pg([C,B0,[B0[0],y0+b*U],[x0,y0+b*U]],"#c3defa",BLU,2.5)+pg([A0,B0,[B0[0]+a*U,B0[1]-b*U],[A0[0]+a*U,A0[1]-b*U]],"#cdeed8",GRN,2.5)+pg([C,A0,B0],"#fffaf0",INK,3)+pg([C,[x0,y0-9],[x0+9,y0-9],[x0+9,y0]],"none",INK,1.5),
 l:[[x0-a*U/2,y0-a*U/2],[x0+b*U/2,y0+b*U/2],[(A0[0]+B0[0]+a*U)/2,(A0[1]+B0[1]-b*U)/2]]}}
T.pyth=function(k){
 var U=18,t,O;
 if(k==="sq"){t=pick([[2,1],[3,1],[2,2],[3,2],[3,3],[4,2],[4,3],[4,1]]);var c=t[0]*t[0]+t[1]*t[1];
  return{q:m("qPsq",c),s:{a:c===2?2:1,b:c===5||c===8?3:2},ans:{a:t[0],b:t[1]},keep:true,ok:function(s){return s.a*s.a+s.b*s.b===c},no:function(s){return m("noPsq",s.a*s.a,s.b*s.b,s.a*s.a+s.b*s.b)},ex:"",exf:function(s){return m("exPsq",s.a*s.a,s.b*s.b,c,rt2(c))},
   h:function(s){var q=psq(s.a,s.b,U);return[[q.A[0],q.A[1],function(p){s.a=clamp(Math.round((q.C[1]-p[1])/U),1,4)}],[q.B[0],q.B[1],function(p){s.b=clamp(Math.round((p[0]-q.C[0])/U),1,4)}]]},
   draw:function(s,d){var q=psq(s.a,s.b,U);return q.o+tx(q.l[0],s.a*s.a,"#b5331b",18)+tx(q.l[1],s.b*s.b,"#1a5ca3",18)+tx(q.l[2],d?c:"?","#1d6b40",20)}}}
 if(k==="leg"){t=pick([[6,8,10],[8,6,10],[5,12,13],[4,3,5],[8,15,17],[9,12,15],[3,4,5]]);var S=t[1]>12?15:17,Q=[180-t[1]*S/2-6,205];
  return{q:m("qPleg",t[0],t[2]),s:{b:t[1]>6?3:9},ans:{b:t[1]},ok:function(s){return s.b===t[1]},no:function(s){return m("noPleg",t[0]*t[0],s.b*s.b,t[0]*t[0]+s.b*s.b,t[2]*t[2])},ex:m("exPleg",t[2]*t[2],t[0]*t[0],t[1]*t[1],t[1]),
   h:function(s){return[[Q[0]+s.b*S,Q[1],function(p){s.b=clamp(Math.round((p[0]-Q[0])/S),1,16)}]]},
   draw:function(s,d){var a=[Q[0],Q[1]-t[0]*S],b=[Q[0]+s.b*S,Q[1]];return pg([Q,a,b],"#fffaf0",INK,3.5)+pg([Q,[Q[0],Q[1]-12],[Q[0]+12,Q[1]-12],[Q[0]+12,Q[1]]],"none",RED,2)+tx([Q[0]-16,(a[1]+Q[1])/2],t[0],"#b5331b",18)+tx([Q[0]+s.b*S/2,Q[1]+18],s.b,"#1a5ca3",18)+tx([(a[0]+b[0])/2+16,(a[1]+b[1])/2-12],d?t[2]:"?","#1d6b40",20)}}}
 t=pick([[3,4],[4,3],[1,2],[2,3],[3,1],[2,2],[1,4],[4,2],[3,3]]);O=[pick([-4,-3,-2,-1]),pick([-3,-2,-1])];c=t[0]*t[0]+t[1]*t[1];
 return{q:m("qPdist",co2(O),rt2(c)),s:{p:[O[0]+(t[0]>2?1:4),O[1]]},ans:{p:[O[0]+t[0],O[1]+t[1]]},keep:true,ok:function(s){var x=s.p[0]-O[0],y=s.p[1]-O[1];return x*x+y*y===c},no:function(s){var x=Math.abs(s.p[0]-O[0]),y=Math.abs(s.p[1]-O[1]);return m("noPdist",x,y,x*x+y*y,c)},ex:"",exf:function(s){var x=Math.abs(s.p[0]-O[0]),y=Math.abs(s.p[1]-O[1]);return m("exPdist",x,y,c,rt2(c))},
  h:function(s){var q=pp(s.p);return[[q[0],q[1],function(p){s.p=lat(p)}]]},
  draw:function(s){var a=pp(O),b=pp(s.p),e=[b[0],a[1]],x=Math.abs(s.p[0]-O[0]),y=Math.abs(s.p[1]-O[1]);return plane()+ln(a,e,BLU,3,'stroke-dasharray="5 5"')+ln(e,b,RED,3,'stroke-dasharray="5 5"')+ln(a,b,GRN,4)+dot(a,5.5)+tx([a[0]-13,a[1]+(s.p[1]<O[1]?-12:13)],"A",INK,16)+tx([b[0]+15,b[1]-15],"B","#8a4500",16)+(x?tx([(a[0]+b[0])/2,a[1]+(s.p[1]<O[1]?-12:13)],x,"#1a5ca3",15):"")+(y?tx([b[0]+(s.p[0]<O[0]?-13:13),(a[1]+b[1])/2],y,"#b5331b",15):"")}}};

/* ---- coordinate plane */
var PU=21;
function pp(p){return[180+p[0]*PU,120-p[1]*PU]}
function lat(p){return[clamp(Math.round((p[0]-180)/PU),-7,7),clamp(Math.round((120-p[1])/PU),-5,5)]}
function nn(v){return String(v).replace("-","−")}
function co2(p){return"("+nn(p[0])+", "+nn(p[1])+")"}
function plane(){var o=grid(180-8*PU,120-5*PU,PU,16,10),i;o+=ln([6,120],[350,120],INK,2)+ln([180,234],[180,8],INK,2)+tx([350,133],"x",INK,14)+tx([192,11],"y",INK,14);for(i=-6;i<=6;i+=2)if(i)o+=tx([180+i*PU,131],nn(i),"#5d6b62",10);for(i=-4;i<=4;i+=2)if(i)o+=tx([170,120-i*PU],nn(i),"#5d6b62",10);return o}
function kx(a){return(a===1?"":a===-1?"−":a===.5?"½":a===-.5?"−½":nn(a))+"x"}
T.coord=function(k){
 var t,a,z;
 if(k==="slope"){a=pick([2,-1,.5,-2,1,-.5,3]);return{q:m("qSlope",kx(a)),s:{p:[3,a>0?-2:1]},ans:{p:a===.5||a===-.5?[4,4*a]:a===3?[1,3]:[2,2*a]},keep:true,ok:function(s){return s.p[0]!==0&&s.p[1]===a*s.p[0]},no:function(s){return m("noSlope",co2(s.p),nn(s.p[0]),nn(r2(a*s.p[0])))},ex:"",exf:function(s){return m("exSlope",nn(s.p[0]),nn(s.p[1]),nn(a===.5?"½":a===-.5?"-½":a))},
  h:function(s){var q=pp(s.p);return[[q[0],q[1],function(p){var l=lat(p);if(l[0]||l[1])s.p=l}]]},
  draw:function(s){var p=s.p,L=Math.hypot(p[0],p[1])||1,f=20/L;return plane()+'<svg x="12" y="15" width="336" height="210" viewBox="12 15 336 210">'+(p[0]||p[1]?ln(pp([-p[0]*f,-p[1]*f]),pp([p[0]*f,p[1]*f]),RED,3.5):"")+"</svg>"+tx([pp(p)[0]+(p[0]>3?-34:34),pp(p)[1]+(p[1]>3?20:-18)],co2(p),"#8a4500",15)}}}
 t=[pick([-6,-5,-4,-3,-2,2,3,4,5,6]),pick([-4,-3,-2,2,3,4])];z=k==="sym"?pick(["x","y","o"]):"";a=z==="x"?[t[0],-t[1]]:z==="y"?[-t[0],t[1]]:z==="o"?[-t[0],-t[1]]:t;
 return{q:z?m("qSym"+z,co2(t)):m("qPt",co2(t)),s:{p:[0,0]},ans:{p:a},ok:function(s){return s.p[0]===a[0]&&s.p[1]===a[1]},no:function(s){return m("noPt",co2(s.p))},ex:z?(W["exSym"+z]?m("exSym"+z,co2(t),co2(a)):co2(t)+" → "+co2(a)):m("exPt",co2(t)),
  h:function(s){var q=pp(s.p);return[[q[0],q[1],function(p){s.p=lat(p)}]]},
  draw:function(s,d){var q=pp(s.p),o=plane();if(z){var b=pp(t);if(d)o+=ln(b,q,"#7a857d",2,'stroke-dasharray="5 5"');o+=dot(b,7,BLU)+tx([b[0]+(t[0]>4?-34:34),b[1]-15],co2(t),"#1a5ca3",15)}else o+=ln([q[0],120],q,"#7a857d",2,'stroke-dasharray="5 5"')+ln([180,q[1]],q,"#7a857d",2,'stroke-dasharray="5 5"');return d?o+dot(q,8,ORG)+tx([q[0]+(s.p[0]>4?-34:34),q[1]+(s.p[1]<-3?-16:17)],co2(s.p),"#8a4500",15):o}}};

/* ---- similar figures */
T.sim=function(k){
 var t,U=15;
 if(k==="scale"){t=pick([[3,2,1,2],[2,2,2,3],[4,3,1,2],[3,3,0,2],[2,3,1,2],[3,2,2,3],[8,6,2,.5],[6,4,4,.5],[4,2,2,1.5],[2,4,2,1.5]]);var O=[27,225],E=[27+(t[0]+3)*U,225],n=t[3];
  return{q:m(n===.5?mo("qShrink","qScale"):"qScale",n===.5?"½":n),s:{b:t[0],p:[t[2],t[1]]},ans:{b:t[0]*n,p:[t[2]*n,t[1]*n]},ok:function(s){return s.b===t[0]*n&&s.p[0]===t[2]*n&&s.p[1]===t[1]*n},no:function(s){return m("noScale",t[0],t[1],s.b,s.p[1])},ex:m("exScale",t[0],t[0]*n,t[1],t[1]*n),
   h:function(s){return[[E[0]+s.p[0]*U,E[1]-s.p[1]*U,function(p){s.p=[clamp(Math.round((p[0]-E[0])/U),0,14),clamp(Math.round((E[1]-p[1])/U),1,13)]}],[E[0]+s.b*U,E[1],function(p){s.b=clamp(Math.round((p[0]-E[0])/U),1,Math.floor((345-E[0])/U))}]]},
   draw:function(s){return grid(12,0,U,22,15)+pg([O,[O[0]+t[0]*U,O[1]],[O[0]+t[2]*U,O[1]-t[1]*U]],"#bcdcff",BLU,3)+pg([E,[E[0]+s.b*U,E[1]],[E[0]+s.p[0]*U,E[1]-s.p[1]*U]],"#ffe1b8",ORG,3)}}}
 if(k==="area"){n=pick([2,3]);var Z=[70,218];
  return{q:m("qSimA",n*n),s:{k:n===2?3:1.5},ans:{k:n},ok:function(s){return s.k===n},no:function(s){return m("noSimA",s.k,r2(s.k*s.k))},ex:m("exSimA",n,n*n),
   h:function(s){return[[Z[0]+72*s.k,Z[1],function(p){s.k=clamp(Math.round((p[0]-Z[0])/72*2)/2,1,3.5)}]]},
   draw:function(s,d){function q(x,y){return[Z[0]+72*x+22*y,Z[1]-58*y]}var o=pg([q(0,0),q(s.k,0),q(0,s.k)],"#ffe1b8",ORG,3),i;if(d)for(i=1;i<n;i++)o+=ln(q(i,0),q(i,n-i),INK,1.5)+ln(q(0,i),q(n-i,i),INK,1.5)+ln(q(i,0),q(0,i),INK,1.5);return o+pg([q(0,0),q(1,0),q(0,1)],"#bcdcff",BLU,3)}}}
 t=k==="mid"?pick([[8,10,5,4],[6,8,4,3],[10,14,7,5],[12,16,8,6]]):pick([[6,12,4,2],[6,12,8,4],[8,12,3,2],[8,12,9,6],[10,15,6,4],[10,15,9,6],[12,9,6,8],[12,9,3,4],[9,12,8,6],[9,15,5,3]]);
 var A0=[150,22],B0=[70,205],C0=[310,205];function on(P1,v){v/=t[0];return[A0[0]+(P1[0]-A0[0])*v,A0[1]+(P1[1]-A0[1])*v]}
 return{q:m("qPar2",t[2]),s:{d:t[3]>t[0]/2?1:t[0]-1},ans:{d:t[3]},ok:function(s){return s.d===t[3]},no:function(s){return m("noPar2",s.d,t[0],r2(t[1]*s.d/t[0]))},ex:m(k==="mid"?mo("exMid","exPar2"):"exPar2",t[3],t[0],t[2],t[1]),
  h:function(s){var q=on(B0,s.d);return[[q[0],q[1],function(p){s.d=clamp(Math.round((p[1]-A0[1])/(B0[1]-A0[1])*t[0]),1,t[0]-1)}]]},
  draw:function(s,d){var q=on(B0,s.d),e=on(C0,s.d);return pg([A0,B0,C0],"#fffaf0",INK,3)+pg([A0,q,e],"#d5f0de",GRN,3)+ln(q,e,GRN,4)+tx([A0[0],10],"A",INK,16)+tx([B0[0]-14,B0[1]+4],"B",INK,16)+tx([C0[0]+14,C0[1]+4],"C",INK,16)+tx([q[0]-18,q[1]-8],"D","#8a4500",16)+tx([e[0]+15,e[1]-6],"E","#1d6b40",16)+tx([(q[0]+e[0])/2,q[1]+(s.d>t[0]*.75?-14:15)],d?t[2]:"DE = ?","#1d6b40",16)+tx([190,223],"BC = "+t[1],INK,16)+tx([48,22],"AB = "+t[0],INK,15)+tx([48,44],"AD = "+s.d,"#8a4500",15)}}};

/* ---- angles in a circle */
var QC0=[180,120],QR=92;
T.insc=function(k){
 var a0=215,p0=k==="dia"?75:100,t=k==="dia"?90:k==="cen"?pick([35,40,50,55,65,70]):k==="quad"?pick([100,110,115,120,125,105]):pick([30,35,40,50,60,65,70,75]),c=k==="quad"?2*(180-t):2*t,R1=P(QC0,a0,QR),P1=P(QC0,p0,QR);
 return{q:m(mo("qI_"+k,"qI_insc"),k==="cen"?c:t),s:{c:c>110?70:150},ans:{c:c},ok:function(s){return Math.abs(s.c-c)<=2},no:function(s){return m("noI_"+(k==="quad"?"quad":"insc"),k==="quad"?s.c/2:s.c,k==="quad"?180-s.c/2:s.c/2)},ex:m(mo("exI_"+k,"exI_insc"),c,k==="quad"?180-t:t,t),
  h:function(s){var q=P(QC0,a0+s.c,QR);return[[q[0],q[1],function(p){var a=(A(QC0,p)-a0+360)%360;if(a>300)a=0;s.c=clamp(Math.round(a/2)*2,20,212)}]]},
  draw:function(s,d){var b=a0+s.c,B1=P(QC0,b,QR),u=A(P1,R1),o='<circle cx="180" cy="120" r="'+QR+'" fill="#fffef8" stroke="'+INK+'" stroke-width="3"/>';
   o+='<path d="M'+R1+"A"+QR+","+QR+" 0 "+(s.c>180?1:0)+',0 '+r2(B1[0])+","+r2(B1[1])+'" fill="none" stroke="'+ORG+'" stroke-width="7" stroke-linecap="round"/>';
   if(k!=="quad"&&(k!=="dia"||d||true))o+=arc(QC0,24,a0,b,BLU)+ln(QC0,R1,BLU,3)+ln(QC0,B1,BLU,3);
   o+=arc(P1,34,u,u+s.c/2,RED)+ln(P1,R1,"#b97a34",3.5)+ln(P1,B1,"#b97a34",3.5)+dot(QC0,4)+dot(P1,5)+dot(R1,5);
   if(k==="quad"){var Q1=P(QC0,a0+s.c/2,QR),w=A(Q1,B1);o+=ln(Q1,R1,"#b97a34",3.5)+ln(Q1,B1,"#b97a34",3.5)+arc(Q1,26,w,w+180-s.c/2,GRN)+dot(Q1,5)+tx(P(QC0,a0+s.c/2,QR+15),"C",INK,15)+tx(P(QC0,b,QR+21),"D",INK,15)+tx(P(QC0,a0,QR+15),"B",INK,15)+tx(P(QC0,p0,QR+15),"A",INK,15)+tx(P(P1,u+s.c/4,56),s.c/2+"°","#b5331b",17)+tx(P(Q1,w+90-s.c/4,46),d?180-s.c/2+"°":"?","#1d6b40",18);return o}
   return o+tx(P(QC0,p0,QR+15),"P",INK,15)+tx(P(QC0,a0,QR+15),"A",INK,15)+tx(P(QC0,b,QR+21),"B",INK,15)+tx(P(QC0,a0+s.c/2,46),k==="cen"&&!d?"?":s.c+"°","#1a5ca3",17)+tx(P(P1,u+s.c/4,s.c<50?74:56),k==="cen"||d?s.c/2+"°":"?","#b5331b",17)}}};

/* ---- triangles by their sides, quadrilaterals */
T.sides=function(k){
 var B=[90,210],E=[270,210],I=k==="eq"?[180,210-90*Math.sqrt(3)]:[180,90];
 function L(s){return[Math.hypot(s.x-B[0],s.y-B[1])/30,Math.hypot(s.x-E[0],s.y-E[1])/30].map(function(v){return Math.round(v*10)/10})}
 return{q:m("qS_"+k),s:{x:120,y:k==="eq"?130:70},ans:{x:I[0],y:I[1]},keep:true,ok:function(s){var w=L(s);return k==="eq"?w[0]===6&&w[1]===6:w[0]===w[1]},no:function(s){var w=L(s);return m("noS",w[0],w[1])},ex:"",exf:function(s){return m("exS_"+k,L(s)[0])},
  h:function(s){return[[s.x,s.y,function(p){s.x=snap(clamp(p[0],24,336),[180],7);s.y=clamp(p[1],20,185);if(k==="eq"&&s.x===180)s.y=snap(s.y,[I[1]],8)}]]},
  draw:function(s){var p=[s.x,s.y],w=L(s);function out(q,p,g){var x=p[0]-q[0],y=p[1]-q[1],l=Math.hypot(x,y)||1;return[clamp((p[0]+q[0])/2+g*y/l*32,30,330),(p[1]+q[1])/2-g*x/l*20]}return pg([B,E,p],"#fffaf0",INK,3.5)+tx(out(B,p,1),w[0]+" cm","#b5331b",16)+tx(out(E,p,-1),w[1]+" cm","#1a5ca3",16)+tx([180,227],"6 cm",INK,16)}}};
T.quad=function(k){
 var A0=[100,190],U=20,g=pick([[1,4],[2,5],[2,3],[-1,4]]),w=pick([6,7]),D0=[A0[0]+g[0]*U,A0[1]-g[1]*U],B0=[A0[0]+w*U,A0[1]],I=k==="para"?[B0[0]+g[0]*U,D0[1]]:null,t=k==="rhom"?pick([[3,4],[4,3]]):null;
 if(k==="para")return{q:m("qQ_para"),s:{p:[B0[0]+20,60]},ans:{p:I},ok:function(s){return Math.hypot(s.p[0]-I[0],s.p[1]-I[1])<2},no:function(){return m("noQ_para")},ex:m("exQ_para"),h:function(s){return[[s.p[0],s.p[1],function(p){s.p=[clamp(Math.round((p[0]-A0[0])/U)*U+A0[0],35,335),clamp(A0[1]-Math.round((A0[1]-p[1])/U)*U,30,170)]}]]},
  draw:function(s,d){return grid(15,10,U,17,11)+pg([A0,B0,s.p,D0],"#fffaf0",INK,3.5)+(d?ln(A0,s.p,BLU,2,'stroke-dasharray="6 5"')+ln(B0,D0,BLU,2,'stroke-dasharray="6 5"'):"")+tx([A0[0]-14,A0[1]+10],"A",INK,16)+tx([B0[0]+14,B0[1]+10],"B",INK,16)+tx([D0[0]-12,D0[1]-12],"D",INK,16)+tx([s.p[0]+18,s.p[1]-12],"C","#8a4500",16)}};
 B0=[A0[0]+5*28,A0[1]];
 function M(s){return[Math.round(Math.hypot(s.p[0]-A0[0],s.p[1]-A0[1])/2.8)/10,Math.round(A(A0,s.p))]}
 var ax=k==="rhom"?P(A0,65,140):[A0[0],80];
 return{q:m("qQ_"+k),s:{p:P(A0,k==="rhom"?80:60,95)},ans:{p:ax},keep:true,ok:function(s){var v=M(s);return k==="rhom"?v[0]===5&&v[1]!==90:v[1]===90},no:function(s){var v=M(s);return m("noQ_"+k,v[0],v[1])},ex:m("exQ_"+k),
  h:function(s){return[[s.p[0],s.p[1],function(p){var a=clamp(A(A0,p)>270?20:A(A0,p),20,130),r=clamp(Math.hypot(p[0]-A0[0],p[1]-A0[1]),40,165);if(k==="rhom")r=snap(r,[140],8);if(k==="rect")a=snap(a,[90],3);s.p=P(A0,a,Math.min(r,170/Math.sin(a*D)))}]]},
  draw:function(s,d){var v=M(s),c=[B0[0]+s.p[0]-A0[0],s.p[1]];return pg([A0,B0,c,s.p],"#fffaf0",INK,3.5)+mark(A0,28,0,v[1],RED)+(d?ln(A0,c,BLU,2,'stroke-dasharray="6 5"')+ln(B0,s.p,BLU,2,'stroke-dasharray="6 5"'):"")+tx(P(A0,v[1]/2,50),v[1]+"°","#b5331b",16)+tx([(A0[0]+B0[0])/2,A0[1]+17],"AB = 5 cm",INK,15)+tx([(A0[0]+s.p[0])/2-49,(A0[1]+s.p[1])/2-6],"AD = "+v[0]+" cm","#8a4500",14)}}};

window.FIGT={H:{loc:loc,ko:ko,pl3:pl3,P:P,A:A,ln:ln,pg:pg,tx:tx,dot:dot,arc:arc,mark:mark,grid:grid,snap:snap,clamp:clamp,r2:r2,dif:dif,area:area,ev:ev,D:D,pv:pv,boxv:boxv,upr:upr,psq:psq,rt2:rt2,pp:pp,lat:lat,plane:plane,co2:co2,RED:RED,BLU:BLU,GRN:GRN,ORG:ORG,INK:INK,still:still},T:T,NETS:NETS,BAD:BAD,cells:cells,isCube:isCube,opp:opp,boxnet:boxnet};
if(!R||!window.FIG)return;
/* ------------------------------------------------ player */
var i=0,right=0,cur,wrong,done,tr=0,started=0,B={},hs=[];
R.innerHTML='<div class="fg-h"><b>'+m("title")+'</b><span class="fg-d" id="fgd"></span></div><div class="fg-b"><p class="fg-q" id="fgq"></p><div class="fg-s"><svg id="fgs" viewBox="0 0 360 240" role="group" aria-labelledby="fgq"><g id="fgg"></g><g id="fgh"></g></svg></div><p class="fg-m" id="fgm" aria-live="polite"></p><div class="fg-c" id="fgc"></div></div>';
function $(x){return document.getElementById(x)}
var svg=$("fgs"),G=$("fgg"),H=$("fgh");
function ev(n,p){p=p||{};p.fig_unit=X.key;try{if(window.gtag)window.gtag("event",n,p)}catch(e){}}
function fx(){return(window.WS&&window.WS.fx)||window.FIGFX}
function pos(e){var r=svg.getBoundingClientRect();return[(e.clientX-r.left)*360/r.width,(e.clientY-r.top)*240/r.height]}
function hd(){hs=done?[]:cur.h(cur.s);while(H.children.length>hs.length)H.removeChild(H.lastChild);while(H.children.length<hs.length){var g=document.createElementNS("http://www.w3.org/2000/svg","g");g.setAttribute("class","fg-k");g.setAttribute("tabindex","0");g.setAttribute("role","button");g.setAttribute("aria-label",m("handle"));g.innerHTML='<circle r="26" fill="transparent"/><circle class="v" r="10"/>';H.appendChild(g)}
 hs.forEach(function(h,j){H.children[j].setAttribute("transform","translate("+r2(clamp(h[0],10,350))+","+r2(clamp(h[1],10,230))+")")})}
function draw(){var f=document.activeElement&&document.activeElement.getAttribute&&document.activeElement.getAttribute("data-f");G.innerHTML=cur.draw(cur.s,done);hd();if(f){var e=G.querySelector('[data-f="'+f+'"]');if(e&&e.focus)e.focus()}}
function begin(){if(!started){started=1;ev("fig_start")}}
var drag=null;
svg.addEventListener("pointerdown",function(e){if(tr)return;var p=pos(e),b=-1,d=30;hs.forEach(function(h,j){var v=Math.hypot(h[0]-p[0],h[1]-p[1]);if(v<d){d=v;b=j}});
 if(b>=0){drag={h:b,o:[hs[b][0]-p[0],hs[b][1]-p[1]]};begin();svg.classList.add("on");msg("");e.preventDefault()}else if(cur.fold&&done)drag={az:cur.s.az,x:p[0]};else return;try{svg.setPointerCapture(e.pointerId)}catch(x){}});
svg.addEventListener("pointermove",function(e){if(!drag)return;var p=pos(e);if(drag.h!=null)hs[drag.h][2]([p[0]+drag.o[0],p[1]+drag.o[1]]);else cur.s.az=drag.az-(p[0]-drag.x)*.8;draw()});
["pointerup","pointercancel"].forEach(function(n){svg.addEventListener(n,function(){drag=null;svg.classList.remove("on")})});
svg.addEventListener("touchstart",function(e){if(drag&&drag.h!=null)e.preventDefault()},{passive:false});
H.addEventListener("keydown",function(e){var v={ArrowLeft:[-1,0],ArrowRight:[1,0],ArrowUp:[0,-1],ArrowDown:[0,1]}[e.key],j=[].indexOf.call(H.children,e.target);if(!v||j<0||done||tr)return;e.preventDefault();begin();var s0=JSON.stringify(cur.s),h=hs[j];for(var n=2;n<=24&&JSON.stringify(cur.s)===s0;n+=2)h[2]([h[0]+v[0]*n,h[1]+v[1]*n]);draw()});
function tap(e){var f=e.target.getAttribute&&e.target.getAttribute("data-f");if(f==null||cur.mode!=="tap"||done||tr)return;if(+f===cur.red)return;begin();cur.s.t=+f;judge(cur.ok(cur.s))}
G.addEventListener("click",tap);G.addEventListener("keydown",function(e){if(e.key==="Enter"||e.key===" "){e.preventDefault();tap(e)}});
function msg(h,c){var e=$("fgm");e.innerHTML=h;e.className="fg-m"+(c?" "+c:"")}
function btns(l){var c=$("fgc");c.innerHTML="";l.forEach(function(b){var e=document.createElement("button");e.type="button";e.innerHTML=b[0];e.className="fg-btn"+(b[2]?" "+b[2]:"");e.onclick=b[1];c.appendChild(e)})}
function run(to,ms,f){var a=JSON.parse(JSON.stringify(cur.s)),t0=null;if(still)ms=1;tr=1;function mix(x,y,k){return typeof y==="number"?x+(y-x)*k:Array.isArray(y)?y.map(function(v,j){return mix(x[j],v,k)}):y}
 requestAnimationFrame(function st(t){if(t0===null)t0=t;var k=Math.min(1,(t-t0)/ms),e=k<.5?2*k*k:1-2*(1-k)*(1-k);for(var n in to)cur.s[n]=k<1?mix(a[n],to[n],e):to[n];draw();if(k<1)requestAnimationFrame(st);else{tr=0;if(f)f()}})}
function ready(){btns(cur.mode==="yn"?[[m("yes"),function(){begin();judge(cur.good)},"pri"],[m("no"),function(){begin();judge(!cur.good)},"pri"]]:cur.mode==="tap"?[]:[[m("check"),check,"pri"]].concat(wrong?[[m("show"),show]]:[]))}
function check(){if(tr)return;begin();var ok=cur.ok(cur.s);
 if(cur.anim&&!cur.fold){if(ok&&cur.fix)cur.fix(cur.s);btns([]);cur.s.k=0;run({k:1},cur.anim&&ok?1300:1100,function(){if(ok)judge(true);else{judge(false);setTimeout(function(){if(!done&&!tr)run({k:0},500,ready)},900)}});return}
 judge(ok)}
function cheer(ok){var f=fx();if(f)f.answer(svg.parentNode,ok,R.querySelector(".fg-b"),0,false,ok&&!wrong&&i===0)}
function judge(ok){
 ev("fig_answer",{fig_no:i+1,fig_right:ok?1:0,fig_try:wrong+1});
 if(ok){if(!wrong)right++;if(!cur.keep&&!cur.anim&&!cur.fold)for(var n in cur.ans)cur.s[n]=cur.ans[n];cheer(true);finish("ok")}
 else{wrong++;cheer(false);if(cur.fold){finish("ng",cur.no(cur.s)+" ")}else{msg(cur.no(cur.s),"ng");ready()}}}
function finish(c,pre){done=1;draw();msg((pre||"")+(cur.exf?cur.exf(cur.s):cur.ex),c);var nx=[[i<2?m("next"):m("result"),next,"pri"]];btns(nx);
 if(cur.fold)run({k:1},1700,function(){var r=document.createElement("label");r.className="fg-r";r.innerHTML="<span>"+m("fold")+'</span><input type="range" min="0" max="100" value="100">';r.lastChild.oninput=function(){cur.s.k=this.value/100;draw()};$("fgc").insertBefore(r,$("fgc").firstChild)})}
function show(){if(tr)return;btns([]);msg("");run(JSON.parse(JSON.stringify(cur.ans)),900,function(){if(cur.anim)run({k:1},1300,function(){finish("")});else finish("")})}
function next(){i++;if(i<3)ask();else end()}
function ask(){done=0;wrong=0;var u=X.list[(X.at=(X.at||0)+1,X.at-1)%X.list.length].split(":");cur=T[u[0]](u[1]);$("fgq").innerHTML=cur.q;$("fgd").innerHTML=[0,1,2].map(function(k){return'<i class="'+(k<i?"on":k===i?"now":"")+'"></i>'}).join("")+" "+(i+1)+" / 3";R.classList.remove("end");msg(m(cur.mode==="yn"?"tipYn":cur.mode==="tap"?"tipTap":"tip")+(W.sq&&(u[0]==="rect"||u[0]==="tri")?" "+W.sq:""),"tip");draw();ready()}
function end(){var f=fx();ev("fig_complete",{fig_right:right});try{var k="fig:"+X.key,o=+localStorage.getItem(k)||0;if(right>o)localStorage.setItem(k,right)}catch(e){}
 R.classList.add("end");$("fgd").textContent="";$("fgq").innerHTML="";G.innerHTML="";H.innerHTML="";hs=[];
 $("fgm").className="fg-m";$("fgm").innerHTML=(f?f.starRow(right).split("</i>").slice(0,3).join("</i>")+"</i></div>":"")+'<span class="sn-score">'+m("score","<b>"+right+"</b>",3)+"</span><br>"+m(right===3?"end3":"end0");
 btns([[m("toQuiz"),function(){tab("quiz",1);ev("fig_to_quiz",{fig_right:right})},"pri"],[m("again"),function(){i=0;right=0;ask()}]]);if(f)f.finish(R,right,3)}
/* tabs */
var tb=document.querySelectorAll(".fg-tab"),qz=$("figquiz");
function tab(n,go){[].forEach.call(tb,function(b){var on=b.getAttribute("data-tab")===n;b.setAttribute("aria-selected",on);b.tabIndex=on?0:-1});R.hidden=n!=="fig";qz.hidden=n==="fig";if(go){var t=document.querySelector(".fg-tabs").getBoundingClientRect().top;if(t<0)window.scrollBy(0,t-8)}}
[].forEach.call(tb,function(b,j){b.onclick=function(){tab(b.getAttribute("data-tab"));ev("fig_tab",{fig_tab:b.getAttribute("data-tab")})};b.onkeydown=function(e){if(e.key==="ArrowRight"||e.key==="ArrowLeft"){var o=tb[1-j];o.click();o.focus()}}});
var half=null;try{half=localStorage.getItem("wsr:"+X.key+"-mix")}catch(e){}
if(half||/[?&](mq|room)=/.test(location.search))tab("quiz");
ask();
Object.assign(window.FIGT,{cur:function(){return cur},draw:draw,check:check,next:next,set:function(u){i=0;done=0;wrong=0;tr=0;u=u.split(":");cur=T[u[0]](u[1]);$("fgq").innerHTML=cur.q;msg("");draw();ready()},state:function(){return{i:i,done:done,tr:tr,right:right}}});
})();
