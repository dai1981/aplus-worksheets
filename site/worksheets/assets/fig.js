/* Figure quiz: 3 questions answered by moving the figure (top of geometry units, first tab).
   No words and no country in this file: the text and the list of units are in inc/fig/{country}.json (see inc/fig.php).
   Types: angle, pairs, para, rect, tri, line, mirror, move, net, circle, roll. Plain SVG, also for the folding nets. */
(function(){"use strict";
var R=document.getElementById("fig");if(!R||!window.FIG)return;
var X=window.FIG,W=X.t,D=Math.PI/180,RED="#e4573d",BLU="#2f7fc6",GRN="#2f9a5f",YEL="#f2c14e",ORG="#f08a24",INK="#2b3a31",still=window.matchMedia&&matchMedia("(prefers-reduced-motion:reduce)").matches;
function rnd(a,b){return a+Math.floor(Math.random()*(b-a+1))}
function pick(a){return a[rnd(0,a.length-1)]}
function clamp(v,a,b){return Math.max(a,Math.min(b,v))}
function r2(v){return Math.round(v*100)/100}
/* numbers in the way of the country: W.dec (decimal sign), W.mul (times), W.div (divided by), W.pt (between the two coordinates) */
function loc(s){s=String(s);if(W.dec===","){s=s.replace(/\(([^(),;]*\d\.\d[^(),;]*), ([^(),;]*)\)|\(([^(),;]*), ([^(),;]*\d\.\d[^(),;]*)\)/g,function(_,a,b,c,d){return"("+(a||c)+(W.pt||"; ")+(b||d)+")"}).replace(/(\d)\.(?=\d)/g,"$1,")}
 if(W.pt)s=s.replace(/\(((?:[xy−\d][^(),;]*)), ([^(),;]*)\)/g,"($1"+W.pt+"$2)");if(W.mul)s=s.replace(/ × /g," "+W.mul+" ");if(W.div)s=s.replace(/ ÷ /g," "+W.div+" ");if(W.col)s=s.replace(/([^\s\u00a0;]): /g,"$1\u00a0: ").replace(/ ([:;?!»])/g,"\u00a0$1").replace(/« /g,"«\u00a0");return s}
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
 function sg(v){return v<0?"− "+-v:"+ "+v}
 var a0=A([0,0],[p[0][0],-p[0][1]]);
 return{q:k==="trans"?m("qTrans",sg(dx),sg(dy)):k==="refl"?m("qRefl",ax):m("qRot"+g),s:s0,ans:an,ok:function(s){return k==="trans"?s.x===dx&&s.y===dy:k==="rot"?dif(s.g,g)<=3:s.p.every(function(q,i){return q[0]===an.p[i][0]&&q[1]===an.p[i][1]})},
  no:function(s){return k==="trans"?m("noTrans",sg(s.x),sg(s.y)):k==="rot"?m("noRot"):m("noRefl",ax)},ex:k==="trans"?m("exTrans",co(p[0]),co([p[0][0]+dx,p[0][1]+dy])):k==="refl"?m("exRefl"+ax,co(p[0]),co(an.p[0])):m("exRot"+g,co(p[0]),co(im(an)[0].map(Math.round))),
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
 var U=21,C=[180,120],r,b=0,t,q,ex;
 if(k==="circ"){r=rnd(3,10)/2;t=(6.28*r).toFixed(1);q=m("qCirc",t);ex=m("exCirc",r,t)}
 if(k==="area"){r=rnd(3,10)/2;t=(3.14*r*r).toFixed(1);q=m("qCArea",t);ex=m("exCArea",r,t)}
 if(k==="diam"){r=pick([1.5,2.5,3.5,4.5,2,3]);q=m("qDiam",2*r);ex=m("exDiam",2*r,r)}
 if(k==="times"){t=pick([[2,4,2],[1,9,3],[1.5,9,3],[2.5,4,2],[1.5,4,2],[1,16,4],[1,25,5]]);b=t[0];r=b*t[2];q=m("qTimes",t[1]);ex=m("exTimes",t[2],t[1],b,r)}
 return{q:q,s:{r:r>3?1.5:4.5,g:25},ans:{r:r,g:25},ok:function(s){return Math.abs(s.r-r)<.01},no:function(s){return k==="circ"?m("noCirc",s.r,(6.28*s.r).toFixed(1)):k==="area"?m("noCArea",s.r,(3.14*s.r*s.r).toFixed(1)):k==="diam"?m("noDiam",s.r,2*s.r):m("noTimes",s.r,r2(s.r*s.r/b/b).toString().replace(/(\.\d)\d$/,"$1"))},ex:ex,
  h:function(s){var p=P(C,s.g,s.r*U);return[[p[0],p[1],function(z){s.r=clamp(Math.round(Math.hypot(z[0]-C[0],z[1]-C[1])/U*2)/2,.5,5);s.g=A(C,z)}]]},
  draw:function(s,d){var p=P(C,s.g,s.r*U),o='<circle cx="180" cy="120" r="'+s.r*U+'" fill="#ffe9b0" stroke="'+ORG+'" stroke-width="3.5"/>';if(b)o+='<circle cx="180" cy="120" r="'+b*U+'" fill="#bcdcff" stroke="'+BLU+'" stroke-width="3"/>';
   if(k==="diam"&&d)o+=ln(P(C,s.g+180,s.r*U),C,BLU,3);o+=ln(C,p,RED,3.5)+dot(C,5);return o+tx([180,s.r*U+134>228?226:s.r*U+136],"r = "+s.r+" "+(W.un||"cm"),"#b5331b",17)+(b?tx([58,20],"r = "+b+" "+(W.un||"cm"),"#1a5ca3",17):"")}}};
T.roll=function(){
 var d=pick([2,3,4]),U=21,O=[50,172],c=3.14*d;
 return{q:m("qRoll",d),s:{x:d*2,k:0},ans:{x:r2(c),k:0},anim:"k",ok:function(s){return Math.abs(s.x-c)<=.45},no:function(s){return m("noRoll",r2(s.x))},ex:m("exRoll",d,c.toFixed(2)),
  h:function(s){return[[O[0]+s.x*U,O[1]+34,function(p){s.k=0;s.x=r2(clamp(Math.round((p[0]-O[0])/U*10)/10,0,14))}]]},
  draw:function(s){var i,o=ln([8,O[1]],[354,O[1]],INK,3),x=O[0]+s.k*Math.PI*d*U,R0=d*U/2,cy=O[1]-R0,a=-90-s.k*360;for(i=0;i<=14;i++)o+=ln([O[0]+i*U,O[1]],[O[0]+i*U,O[1]+(i%2?5:8)],INK,1.5)+(i%2?"":tx([O[0]+i*U,O[1]+17],i,INK,11));
   if(s.k)o+=ln(O,[x,O[1]],RED,7);var fx=O[0]+s.x*U;o+=ln([fx,O[1]+34],[fx,O[1]-46],"#8a4500",2.5)+pg([[fx,O[1]-46],[fx+24,O[1]-37],[fx,O[1]-28]],GRN,GRN,1);
   o+='<circle cx="'+r2(x)+'" cy="'+cy+'" r="'+R0+'" fill="#bcdcff" fill-opacity=".8" stroke="'+BLU+'" stroke-width="4"/>';var g=P([x,cy],a,R0);return o+ln([x,cy],g,RED,3)+dot(g,5,RED)+dot([x,cy],4)}}};

/* ------------------------------------------------ player */
var i=0,right=0,cur,wrong,done,tr=0,started=0,B={},hs=[];
R.innerHTML='<div class="fg-h"><b>'+m("title")+'</b><span class="fg-d" id="fgd"></span></div><div class="fg-b"><p class="fg-q" id="fgq"></p><div class="fg-s"><svg id="fgs" viewBox="0 0 360 240" role="group" aria-labelledby="fgq"><g id="fgg"></g><g id="fgh"></g></svg></div><p class="fg-m" id="fgm" aria-live="polite"></p><div class="fg-c" id="fgc"></div></div>';
function $(x){return document.getElementById(x)}
var svg=$("fgs"),G=$("fgg"),H=$("fgh");
function ev(n,p){p=p||{};p.fig_unit=X.key;try{if(window.gtag)window.gtag("event",n,p)}catch(e){}}
function fx(){return window.WS&&window.WS.fx}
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
function btns(l){var c=$("fgc");c.innerHTML="";l.forEach(function(b){var e=document.createElement("button");e.type="button";e.textContent=b[0];e.className="fg-btn"+(b[2]?" "+b[2]:"");e.onclick=b[1];c.appendChild(e)})}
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
window.FIGT={H:{loc:loc,P:P,A:A,ln:ln,pg:pg,tx:tx,dot:dot,arc:arc,mark:mark,grid:grid,snap:snap,clamp:clamp,r2:r2,dif:dif,area:area,ev:ev,D:D,RED:RED,BLU:BLU,GRN:GRN,ORG:ORG,INK:INK,still:still},T:T,NETS:NETS,BAD:BAD,cells:cells,isCube:isCube,opp:opp,boxnet:boxnet,cur:function(){return cur},draw:draw,check:check,next:next,set:function(u){i=0;done=0;wrong=0;tr=0;u=u.split(":");cur=T[u[0]](u[1]);$("fgq").innerHTML=cur.q;msg("");draw();ready()},state:function(){return{i:i,done:done,tr:tr,right:right}}};
})();
