/* Free play with the figure of a unit (under the quiz): sliders, handles, live numbers. Words: "lab" in inc/fig/t/{language}.json.
   Uses the drawing helpers of fig.js. L.<lab> = {mode: {s: state, c: controls, d: svg, h: handles, o: live text}}.
   Controls: [key,"r",min,max,step,unit] slider, [key,"t"] switch, [key,"o",[values]] choice, [key,"b"] button. min/max may be functions of the state. */
(function(){"use strict";
var X=window.FIGLAB,F=window.FIGT,R=document.getElementById("lbx");if(!X||!F||!R)return;
var W=X.t,h=F.H,P=h.P,A=h.A,ln=h.ln,pg=h.pg,tx=h.tx,dot=h.dot,mark=h.mark,grid=h.grid,clamp=h.clamp,D=h.D,RED=h.RED,BLU=h.BLU,GRN=h.GRN,ORG=h.ORG,INK=h.INK,DB="#b5331b",DL="#1a5ca3",DASH='stroke-dasharray="6 5"',WOOD="#b97a34";
function m(k){var a=arguments;return h.loc(String(W[k]==null?"["+k+"]":W[k]).replace(/\{(\d)\}/g,function(_,i){return a[+i+1]}))}
/* letters of the formulas: area, perimeter, circumference */
var sA=W.sA||"A",sP=W.sP||"P",sC=W.sC||"C";
function f(v,n){var p=Math.pow(10,n==null?2:n);return String(Math.round(v*p+1e-9)/p).replace("-","−")}
function rd(v,s){return Math.round(v/s)*s}
function mv(p,x,y){return p.map(function(q){return[q[0]+x,q[1]+y]})}
function rot(p,c,a){var u=Math.cos(a*D),v=Math.sin(a*D);return p.map(function(q){var x=q[0]-c[0],y=q[1]-c[1];return[c[0]+x*u+y*v,c[1]-x*v+y*u]})}
function cen(p){return p.reduce(function(a,q){return[a[0]+q[0]/p.length,a[1]+q[1]/p.length]},[0,0])}
function row(a){return h.loc(a.map(function(l){return"<p>"+l+"</p>"}).join(""))}
function cel(O,S,w,ht,fl,st){var o=pg([O,[O[0]+w*S,O[1]],[O[0]+w*S,O[1]-ht*S],[O[0],O[1]-ht*S]],fl,st,3),i;for(i=1;i<w;i++)o+=ln([O[0]+i*S,O[1]-1.5],[O[0]+i*S,O[1]-ht*S+1.5],st,.8);for(i=1;i<ht;i++)o+=ln([O[0]+1.5,O[1]-i*S],[O[0]+w*S-1.5,O[1]-i*S],st,.8);return o}
var L={};

/* ---- area of rectangles (Grade 3) */
L.rect3={
 one:{s:{w:8,h:5,x:0},c:[["w","r",1,14,1],["h","r",1,9,1],["x","r",0,function(s){return s.w-1},1]],
  h:function(s){return[[34+s.w*22,214-s.h*22,function(p){s.w=clamp(Math.round((p[0]-34)/22),1,14);s.h=clamp(Math.round((214-p[1])/22),1,9);s.x=Math.min(s.x,s.w-1)}]]},
  d:function(s){var O=[34,214],S=22,o=grid(34,16,S,14,9),x=s.x;o+=cel(O,S,x||s.w,s.h,"#ffe9b0",ORG);if(x)o+=cel([34+x*S,214],S,s.w-x,s.h,"#cfe6ff",BLU);
   if(x)o+=tx([34+x*S/2,228],x,"#8a4500",16)+tx([34+(x+s.w)*S/2,228],s.w-x,DL,16);else o+=tx([34+s.w*S/2,228],s.w,INK,17);return o+tx([18,214-s.h*S/2],s.h,INK,17)},
  o:function(s){var a=s.w*s.h;return row([m("rows",s.h,s.w),"<b>"+s.h+" × "+s.w+" = "+a+" "+W.su+"</b>"].concat(s.x?[s.h+" × "+s.x+" + "+s.h+" × "+(s.w-s.x)+" = "+s.h*s.x+" + "+s.h*(s.w-s.x)+" = <b>"+a+"</b>"]:[]))}},
 two:{s:{a:10,b:3,c:4,e:4},c:[["a","r",2,14,1],["b","r",1,5,1],["c","r",1,function(s){return s.a},1],["e","r",1,function(s){return 9-s.b},1]],
  h:function(s){return[[34+s.a*22,214-s.b*22,function(p){s.a=clamp(Math.round((p[0]-34)/22),2,14);s.b=clamp(Math.round((214-p[1])/22),1,5);s.c=Math.min(s.c,s.a);s.e=Math.min(s.e,9-s.b)}],[34+s.c*22,214-(s.b+s.e)*22,function(p){s.c=clamp(Math.round((p[0]-34)/22),1,s.a);s.e=clamp(Math.round((214-p[1])/22)-s.b,1,9-s.b)}]]},
  d:function(s){var S=22,t=214-s.b*S;return grid(34,16,S,14,9)+cel([34,214],S,s.a,s.b,"#ffe9b0",ORG)+cel([34,t],S,s.c,s.e,"#cfe6ff",BLU)+tx([34+s.a*S/2,228],s.a,"#8a4500",17)+tx([18,214-s.b*S/2],s.b,"#8a4500",17)+tx([18,t-s.e*S/2],s.e,DL,17)+tx([34+s.c*S/2,t-s.e*S-(s.b+s.e>8?-11:11)],s.c,DL,17)},
  o:function(s){var u=s.a*s.b,v=s.c*s.e;return row([m("orange")+": "+s.b+" × "+s.a+" = "+u,m("blue")+": "+s.e+" × "+s.c+" = "+v,"<b>"+u+" + "+v+" = "+(u+v)+" "+W.su+"</b>"])}}};

/* ---- area and perimeter (Grade 4) */
function lwfig(l,w,S,g){var x=180-l*S/2,y=118+w*S/2,o=g||"";o+=cel([x,y],S,l,w,"#ffe9b0",S<12?"#f3b45f":ORG)+pg([[x,y],[x+l*S,y],[x+l*S,y-w*S],[x,y-w*S]],"none",GRN,5);return o+tx([180,y+16],l,"#1d6b40",16)+tx([Math.max(16,x-16),118],w,"#1d6b40",16)}
function lwout(l,w){return row([sA+" = "+(W.jp?w+" × "+l:l+" × "+w)+" = <b>"+l*w+" "+W.su+"</b>",sP+" = "+(W.jp?"("+l+" + "+w+") × 2":"2 × "+l+" + 2 × "+w)+" = <b>"+2*(l+w)+" "+W.un+"</b>"])}
function lwpairs(a){var o=[];for(var w=1;w*w<=a;w++)if(a%w===0)o.push([a/w,w]);return o}
L.rect4={
 free:{s:{l:9,w:5},c:[["l","r",1,14,1],["w","r",1,9,1]],h:function(s){return[[180+s.l*11,118-s.w*11,function(p){s.l=clamp(Math.round((p[0]-180)/11),1,14);s.w=clamp(Math.round((118-p[1])/11),1,9)}]]},d:function(s){return lwfig(s.l,s.w,22)},o:function(s){return lwout(s.l,s.w)}},
 peri:{s:{p:24,l:10},c:[["p","o",[16,20,24]],["l","r",1,function(s){return s.p/2-1},1]],h:function(s){return[[180+s.l*8.5,118-(s.p/2-s.l)*8.5,function(p){s.l=clamp(Math.round((p[0]-180)/8.5),1,s.p/2-1)}]]},d:function(s){return lwfig(s.l,s.p/2-s.l,17)},o:function(s){return lwout(s.l,s.p/2-s.l)}},
 area:{s:{a:24,i:0},c:[["a","o",[12,24,36]],["i","r",0,function(s){return lwpairs(s.a).length-1},1,"",function(s){var q=lwpairs(s.a)[s.i];return q[0]+" × "+q[1]}]],h:function(){return[]},d:function(s){var q=lwpairs(s.a)[s.i];return lwfig(q[0],q[1],304/s.a)},o:function(s){var q=lwpairs(s.a)[s.i];return lwout(q[0],q[1])}}};

/* ---- angles (Grade 4) */
function prot(C,r,t){var o='<g transform="rotate('+(-t)+" "+C+')"><path d="M'+(C[0]-r)+","+C[1]+"A"+r+","+r+" 0 0,1 "+(C[0]+r)+","+C[1]+'Z" fill="#fffdf0" fill-opacity=".9" stroke="#c9b98a" stroke-width="1.5"/>',i,q;function n(a,d,z,c,v){q=P(C,a,d);return'<text x="'+h.r2(q[0])+'" y="'+h.r2(q[1])+'" font-size="'+z+'" font-weight="700" fill="'+c+'" text-anchor="middle" dominant-baseline="central" transform="rotate('+(90-a)+" "+h.r2(q[0])+" "+h.r2(q[1])+')">'+v+"</text>"}
 for(i=0;i<=180;i+=5)o+=ln(P(C,i,r),P(C,i,r-(i%10?5:9)),"#8b7d57",i%30?1:1.8);for(i=0;i<=180;i+=10)o+=n(i,r-16,8,"#1d6b40",i)+(i%30?"":n(i,r-29,7.5,"#a89c78",180-i));return o+"</g>"}
function kind(a){return m(a===0?"k0":a<90?"kA":a===90?"kR":a<180?"kO":a===180?"kS":a<360?"kX":"kF")}
var AC=[180,132];
L.angle={
 one:{s:{a:50,t:0,g:100,p:1},c:[["a","r",0,180,1,"°"],["t","r",0,360,5,"°"],["g","r",40,105,5,"",function(){return""}],["p","t"]],
  h:function(s){var q=P(AC,s.a+s.t,s.g);return[[q[0],q[1],function(p){var a=(A(AC,p)-s.t+720)%360;s.a=Math.round(a>270?0:clamp(a,0,180))}],[P(AC,s.t,s.g)[0],P(AC,s.t,s.g)[1],function(p){s.t=rd(A(AC,p),5)%360},"b"]]},
  d:function(s){return(s.p?prot(AC,100,s.t):"")+mark(AC,30,s.t,s.t+s.a,RED)+ln(AC,P(AC,s.t,s.g),INK,4.5)+ln(AC,P(AC,s.t+s.a,s.g),WOOD,4.5)+dot(AC,5)+tx(P(AC,s.t+s.a/2,s.a<35?62:50),s.a+"°",DB,17)},
  o:function(s){return row(["<b>"+s.a+"°</b> "+kind(s.a),s.a&&s.a<180&&s.a!==90?m(s.a<90?"lessR":"moreR",Math.abs(90-s.a)):m("size")])}},
 turn:{s:{a:90},c:[["a","r",0,360,5,"°"]],h:function(s){var q=P([180,120],s.a,98);return[[q[0],q[1],function(p){var a=rd(A([180,120],p),5);if(s.a>=300&&a<60)a=360;if(s.a<=60&&a>300)a=0;s.a=a}]]},
  d:function(s){var C=[180,120],o='<circle cx="180" cy="120" r="98" fill="#fff" stroke="#b9cbbf" stroke-width="2"/>',i;for(i=0;i<360;i+=30)o+=ln(P(C,i,98),P(C,i,i%90?91:86),"#7a857d",i%90?1.5:3);o+=s.a>=360?'<circle cx="180" cy="120" r="70" fill="'+RED+'" fill-opacity=".4"/>':h.arc(C,70,0,s.a,RED);return o+ln(C,[278,120],INK,4.5)+ln(C,P(C,s.a,98),WOOD,4.5)+dot(C,5)+tx(s.a>40?P(C,s.a/2,42):[180,140],s.a+"°",DB,19)},
  o:function(s){var g=function(a,b){return b?g(b,a%b):a},k=g(s.a,360);return row(["<b>"+s.a+"°</b> "+kind(s.a),s.a?m("turnOf",s.a/k===1&&360/k===1?W.full:s.a/k+"/"+360/k,s.a):"0°"])}},
 add:{s:{a:35,b:60},c:[["a","r",5,120,1,"°"],["b","r",5,function(s){return 180-s.a},1,"°"]],h:function(s){var C=[180,205],q=P(C,s.a,150),r=P(C,s.a+s.b,115);return[[q[0],q[1],function(p){var a=A(C,p),t=s.a+s.b;s.a=clamp(Math.round(a>270?5:a),5,Math.min(120,t-5));s.b=t-s.a}],[r[0],r[1],function(p){var a=A(C,p);if(a>270)a=180;s.b=clamp(Math.round(a)-s.a,5,180-s.a)}]]},
  d:function(s){var C=[180,205],t=s.a+s.b;return h.arc(C,52,0,s.a,RED)+h.arc(C,52,s.a,t,BLU)+ln(C,[335,205],INK,4.5)+ln(C,P(C,s.a,150),WOOD,4.5)+ln(C,P(C,t,115),WOOD,4.5)+dot(C,5)+tx(P(C,s.a/2,78),s.a+"°",DB,17)+tx(P(C,s.a+s.b/2,72),s.b+"°",DL,17)},
  o:function(s){var t=s.a+s.b;return row([s.a+"° + "+s.b+"° = <b>"+t+"°</b>",t===90?m("kR"):t===180?m("kS"):m("whole")])}}};

/* ---- line symmetry */
function ngon(n,r){var p=[];for(var i=0;i<n;i++)p.push(P([0,0],90+i*360/n,r));return p}
var FG={tri3:[ngon(3,96),[30,90,150]],tri2:[[[0,-88],[52,62],[-52,62]],[90]],tri0:[[[-90,60],[92,60],[30,-70]],[]],square:[[[-68,-68],[68,-68],[68,68],[-68,68]],[0,45,90,135]],rect:[[[-96,-54],[96,-54],[96,54],[-96,54]],[0,90]],rhom:[[[0,-60],[98,0],[0,60],[-98,0]],[0,90]],para:[[[-50,-52],[110,-52],[50,52],[-110,52]],[]],trap:[[[-50,-55],[50,-55],[95,55],[-95,55]],[90]],kite:[[[0,-90],[60,-30],[0,92],[-60,-30]],[90]],pent:[ngon(5,92),[18,54,90,126,162]],hexa:[ngon(6,92),[0,30,60,90,120,150]],H:[[[-60,-75],[-28,-75],[-28,-16],[28,-16],[28,-75],[60,-75],[60,75],[28,75],[28,16],[-28,16],[-28,75],[-60,75]],[0,90]],T:[[[-62,-75],[62,-75],[62,-43],[16,-43],[16,75],[-16,75],[-16,-43],[-62,-43]],[90]],E:[[[-50,-75],[55,-75],[55,-45],[-18,-45],[-18,-15],[45,-15],[45,15],[-18,15],[-18,45],[55,45],[55,75],[-50,75]],[0]]};
function half(p,a,g){var n=[Math.sin(a*D),Math.cos(a*D)],o=[],v=function(q){return g*(q[0]*n[0]+q[1]*n[1])};p.forEach(function(q,i){var r=p[(i+1)%p.length],u=v(q),w=v(r);if(u>=0)o.push(q);if(u*w<0)o.push([q[0]+(r[0]-q[0])*u/(u-w),q[1]+(r[1]-q[1])*u/(u-w)])});return o}
function flip(p,a,k){var n=[Math.sin(a*D),Math.cos(a*D)],c=1-Math.cos(k*Math.PI);return p.map(function(q){var u=q[0]*n[0]+q[1]*n[1];return[q[0]-c*u*n[0],q[1]-c*u*n[1]]})}
var CC=[180,120],INKS=["#e4573d","#2f7fc6","#2f9a5f","#c77d00","#8a4fc0"];
L.sym={
 fold:{s:{f:"square",a:30,k:0,v:0},c:[["f","o",Object.keys(FG),1],["a","r",0,180,1,"°"],["k","r",0,100,1,"%"],["v","t"]],
  h:function(s){var q=P(CC,s.a,110);return[[q[0],q[1],function(p){s.a=h.snap(Math.round(A(CC,p)),[0,18,30,45,54,60,90,120,126,135,150,162,180,360],2)%180}]].concat(this.w(s))},
  w:function(s){var n=[Math.sin(s.a*D),Math.cos(s.a*D)],b=null,u=0;half(FG[s.f][0],s.a,-1).forEach(function(q){var v=q[0]*n[0]+q[1]*n[1];if(v<u-.5){u=v;b=q}});if(!b)return[];var z=flip([b],s.a,s.k/100)[0];return[[180+z[0],120+z[1],function(p){s.k=Math.round(Math.acos(clamp(((p[0]-180)*n[0]+(p[1]-120)*n[1])/u,-1,1))/Math.PI*100);if(s.k>96)s.k=100;if(s.k<4)s.k=0},"b"]]},
  d:function(s){var p=FG[s.f][0],o="",k=s.k/100;if(k)o+=pg(mv(p,180,120),"#eef4f0","#9fb3a7",2,DASH)+pg(mv(half(p,s.a,1),180,120),"#ffe9b0",ORG,2.5)+pg(mv(flip(half(p,s.a,-1),s.a,k),180,120),k>.5?BLU:"#ffdc86",k>.5?BLU:ORG,2.5,'fill-opacity="'+(k>.5?.5:.9)+'"');else o+=pg(mv(p,180,120),"#ffe9b0",ORG,3);
   if(s.v)FG[s.f][1].forEach(function(a){o+=ln(P(CC,a,112),P(CC,a+180,112),GRN,2.5)});return o+ln(P(CC,s.a,110),P(CC,s.a+180,110),RED,3,'stroke-dasharray="9 7"')},
  o:function(s){var x=FG[s.f][1],y=x.some(function(a){return h.dif(2*a,2*s.a)<1});return row(["<b>"+m(y?"yesL":"noL")+"</b>",s.v?m(x.length===1?"all1":"alln",x.length):m("foldIt")])}},
 draw:{s:{n:2,p:[]},c:[["n","o",[1,2,3,4,6]]] ,free:1,h:function(){return[]},
  pen:function(s,q,first){if(first){if(s.p.length>40)s.p.shift();s.p.push([])}var l=s.p[s.p.length-1],e=l[l.length-1];if(!e||Math.hypot(e[0]-q[0],e[1]-q[1])>2.5)l.push([h.r2(q[0]-180),h.r2(q[1]-120)])},
  d:function(s){var o="",i,ax=[],g=[];for(i=0;i<s.n;i++)ax.push(90+i*180/s.n);
   ax.forEach(function(a){o+=ln(P(CC,a,170),P(CC,a+180,170),"#f0a596",2,'stroke-dasharray="7 6"')});
   var pt=s.p.length?s.p:[[[24,-76],[46,-84],[62,-66],[54,-40],[26,-24]]];
   for(i=0;i<s.n;i++){g.push([0,i*360/s.n]);g.push([1,i*360/s.n])}
   pt.forEach(function(l,j){g.forEach(function(t){var q=t[0]?l.map(function(z){return[-z[0],z[1]]}):l;q=mv(rot(q,[0,0],t[1]),180,120);if(q.length===1)q=[q[0],[q[0][0]+.1,q[0][1]]];o+='<polyline points="'+q.map(function(z){return h.r2(z[0])+","+h.r2(z[1])}).join(" ")+'" fill="none" stroke="'+(s.p.length?INKS[j%5]:"#b9cbbf")+'" stroke-width="'+(t[0]||t[1]?4:5)+'" stroke-linecap="round" stroke-linejoin="round"/>'})});return o},
  o:function(s){return row([m(s.p.length?"drew":"drawHere"),"<b>"+m(s.n===1?"all1":"alln",s.n)+"</b>"])}}};

/* ---- area of polygons (Grade 6) */
var PO=[40,210],PS=20;
function px(x,y){return[PO[0]+x*PS,PO[1]-y*PS]}
function polyM(kd){
 function lim(s){return kd==="tri"?14:kd==="par"?s.b:14-s.c}
 function piece(s){var B=px(0,0),q=px(s.x,s.h),F0=px(s.x,0),k=s.k/100,v;
  if(kd==="par"){if(!s.x)return[];v=mv([B,F0,q],k*s.b*PS,0);var c=cen(v);return[[c[0],c[1],function(p){s.k=clamp(Math.round((p[0]-(B[0]+F0[0]+q[0])/3)/s.b/PS*100),0,100)},"b",v]]}
  var a=px(s.b,0),b=kd==="tri"?q:px(s.x+s.c,s.h),M=[(a[0]+b[0])/2,(a[1]+b[1])/2],T=kd==="tri"?[B,a,q]:[B,a,b,q];v=rot(T,M,-180*k);
  return[[v[0][0],v[0][1],function(p){var d=(A(M,B)-A(M,p)+720)%360;s.k=d>270?0:d>180?100:Math.round(d/1.8)},"b",k?v:0]]}
 return{s:kd==="tri"?{b:8,h:6,x:3,k:0}:kd==="par"?{b:8,h:5,x:3,k:0}:{b:8,c:4,h:5,x:2,k:0},
  c:[["b","r",2,kd==="tri"?10:8,1]].concat(kd==="trap"?[["c","r",1,5,1]]:[],[["h","r",1,9,1],["x","r",0,function(s){return kd==="tri"?s.b+2:kd==="par"?Math.min(s.b,6):s.b},1,"",function(){return""}],["k","r",0,100,1,"",function(){return""}]]),
  h:function(s){var q=px(s.x,s.h);return[[q[0],q[1],function(p){s.x=clamp(Math.round((p[0]-PO[0])/PS),0,kd==="tri"?s.b+2:kd==="par"?Math.min(s.b,6):s.b);s.h=clamp(Math.round((PO[1]-p[1])/PS),1,9)}]].concat(piece(s))},
  a:function(s){var z=piece(s)[0];return z&&z[4]?[{p:z[4],f:function(a,p,o){var g=piece(o)[0];z[2]([g[0]+p[0]-a[0],g[1]+p[1]-a[1]])}}]:[]},
  d:function(s){var B=px(0,0),E=px(s.b,0),q=px(s.x,s.h),T=kd==="tri"?[B,E,q]:[B,E,px(s.x+(kd==="par"?s.b:s.c),s.h),q],k=s.k/100,o=grid(PO[0],PO[1]-9*PS,PS,15,9),F0=px(s.x,0);
   if(kd==="par"){if(k&&s.x){o+=pg([F0,E,T[2],q],"#ffe9b0",ORG,3)+pg(mv([B,F0,q],k*s.b*PS,0),"#cfe6ff",BLU,2.5);o+=pg([B,F0,q],"none","#9fb3a7",1.5,DASH)}else o+=pg(T,"#ffe9b0",ORG,3)}
   else{if(k){var a=T[1],b=T[2],M=[(a[0]+b[0])/2,(a[1]+b[1])/2];o+=pg(rot(T,M,-180*k),"#cfe6ff",BLU,2.5,'fill-opacity=".85"')}o+=pg(T,"#ffe9b0",ORG,3,'fill-opacity=".9"')}
   if(s.x>s.b)o+=ln(E,F0,"#7a857d",1.5,DASH);
   o+=ln(q,F0,RED,2.5,DASH)+(s.x<s.b||kd!=="tri"?pg([F0,[F0[0]+9,F0[1]],[F0[0]+9,F0[1]-9],[F0[0],F0[1]-9]],"none",RED,1.5):"")+tx([F0[0]+15,(q[1]+PO[1])/2],s.h,DB,17)+tx([(B[0]+E[0])/2,PO[1]+15],s.b,INK,17);
   if(kd==="trap")o+=tx([q[0]+s.c*PS/2,q[1]+(s.h>8?14:-14)],s.c,INK,17);return o},
  o:function(s){var a=kd==="tri"?s.b*s.h/2:kd==="par"?s.b*s.h:(s.b+s.c)*s.h/2;return row([kd==="tri"?sA+" = "+(W.jp?s.b+" × "+s.h+" ÷ 2":"½ × "+s.b+" × "+s.h)+" = <b>"+f(a)+" "+W.su+"</b>":kd==="par"?sA+" = "+s.b+" × "+s.h+" = <b>"+a+" "+W.su+"</b>":sA+" = "+(W.jp?"("+s.c+" + "+s.b+") × "+s.h+" ÷ 2":"½ × ("+s.b+" + "+s.c+") × "+s.h)+" = <b>"+f(a)+" "+W.su+"</b>",s.k>99?(kd==="par"?m("whyPar",s.b,s.h):m("whyTwo",2*a,f(a))):m("same")])}}}
L.poly={tri:polyM("tri"),par:polyM("par"),trap:polyM("trap"),
 house:{s:{w:8,h:4,r:3,x:4},c:[["w","r",2,14,1],["h","r",1,5,1],["r","r",1,4,1]],h:function(s){var q=px(s.x,s.h+s.r);return[[q[0],q[1],function(p){s.x=clamp(Math.round((p[0]-PO[0])/PS),0,s.w);s.r=clamp(Math.round((PO[1]-p[1])/PS)-s.h,1,4)}]]},
  d:function(s){s.x=Math.min(s.x,s.w);var q=px(s.x,s.h+s.r),g=px(s.x,s.h);return grid(PO[0],PO[1]-9*PS,PS,15,9)+pg([px(0,0),px(s.w,0),px(s.w,s.h),px(0,s.h)],"#ffe9b0",ORG,3)+pg([px(0,s.h),px(s.w,s.h),q],"#cfe6ff",BLU,3)+ln(q,g,RED,2.5,DASH)+tx([g[0]+14,(q[1]+g[1])/2],s.r,DB,16)+tx([PO[0]+s.w*PS/2,PO[1]+15],s.w,INK,17)+tx([PO[0]-15,PO[1]-s.h*PS/2],s.h,INK,17)},
  o:function(s){var u=s.w*s.h,v=s.w*s.r/2;return row([m("rec")+": "+s.w+" × "+s.h+" = "+u,m("tr")+": "+(W.jp?s.w+" × "+s.r+" ÷ 2":"½ × "+s.w+" × "+s.r)+" = "+f(v),"<b>"+u+" + "+f(v)+" = "+f(u+v)+" "+W.su+"</b>"])}}};

/* ---- nets: flat faces with a hinge to the parent face; folding turns the face about the hinge */
function turn3(p,a,b,g){var l=Math.hypot(b[0]-a[0],b[1]-a[1]),u=(b[0]-a[0])/l,v=(b[1]-a[1])/l,c=Math.cos(g),s=Math.sin(g);return p.map(function(q){var x=q[0]-a[0],y=q[1]-a[1],z=q[2],d=u*x+v*y;/* axis (u,v,0) */return[a[0]+x*c+v*z*s+u*d*(1-c),a[1]+y*c-u*z*s+v*d*(1-c),z*c+(u*y-v*x)*s]})}
function solid(N,k){return N.map(function(n){var p=n.p.map(function(q){return[q[0],q[1],0]}),t=n;while(t.to!=null){p=turn3(p,t.a,t.b,t.g*k);t=N[t.to]}return p})}
function nbox(l,w,t){var q=Math.PI/2;return[{p:[[0,0],[l,0],[l,w],[0,w]],n:l+" × "+w,c:0},{p:[[l,0],[l+t,0],[l+t,w],[l,w]],to:0,a:[l,w],b:[l,0],g:q,n:t+" × "+w,c:1},{p:[[-t,0],[0,0],[0,w],[-t,w]],to:0,a:[0,0],b:[0,w],g:q,n:t+" × "+w,c:1},{p:[[0,-t],[l,-t],[l,0],[0,0]],to:0,a:[l,0],b:[0,0],g:q,n:l+" × "+t,c:2},{p:[[0,w],[l,w],[l,w+t],[0,w+t]],to:0,a:[0,w],b:[l,w],g:q,n:l+" × "+t,c:2},{p:[[l+t,0],[2*l+t,0],[2*l+t,w],[l+t,w]],to:1,a:[l+t,w],b:[l+t,0],g:q,n:l+" × "+w,c:0}]}
function npyr(b,l){var g=Math.PI-Math.acos(b/2/l),n=W.jp?b+" × "+l+" ÷ 2":"½ × "+b+" × "+l;return[{p:[[0,0],[b,0],[b,b],[0,b]],n:b+" × "+b,c:0},{p:[[b,0],[b+l,b/2],[b,b]],to:0,a:[b,b],b:[b,0],g:g,n:n,c:1},{p:[[0,b],[-l,b/2],[0,0]],to:0,a:[0,0],b:[0,b],g:g,n:n,c:1},{p:[[0,0],[b/2,-l],[b,0]],to:0,a:[b,0],b:[0,0],g:g,n:n,c:2},{p:[[b,b],[b/2,b+l],[0,b]],to:0,a:[0,b],b:[b,b],g:g,n:n,c:2}]}
function npri(L0){var q=Math.PI/2,e=Math.PI-Math.acos(.8);return[{p:[[0,0],[4,0],[4,L0],[0,L0]],n:"4 × "+L0,c:0},{p:[[-3,0],[0,0],[0,L0],[-3,L0]],to:0,a:[0,0],b:[0,L0],g:q,n:"3 × "+L0,c:1},{p:[[4,0],[9,0],[9,L0],[4,L0]],to:0,a:[4,L0],b:[4,0],g:e,n:"5 × "+L0,c:2},{p:[[0,0],[0,-3],[4,0]],to:0,a:[4,0],b:[0,0],g:q,n:"½ × 4 × 3",c:3},{p:[[0,L0],[4,L0],[0,L0+3]],to:0,a:[0,L0],b:[4,L0],g:q,n:"½ × 4 × 3",c:3}]}
function netdraw(N,s,mx){var k=s.k/100,V=solid(N,k),e=(90-56*Math.min(1,k*1.5))*D,az=(s.z-(k?30*Math.min(1,k*1.5):0))*D,col=["#ffe3a1","#cfe6ff","#cdeed9","#f6d2ea"],xs=[],ys=[];
 var Q=V.map(function(p,i){var v=p.map(function(a){var x=a[0]*Math.cos(az)-a[1]*Math.sin(az),y=a[0]*Math.sin(az)+a[1]*Math.cos(az),r=[x,y*Math.sin(e)-a[2]*Math.cos(e),y*Math.cos(e)+a[2]*Math.sin(e)];xs.push(r[0]);ys.push(r[1]);return r});return{i:i,v:v,z:v.reduce(function(a,b){return a+b[2]/v.length},0)}}).sort(function(a,b){return a.z-b.z});
 Q.slice(-(N.length>5?3:2)).forEach(function(q){q.top=1});
 var x0=Math.min.apply(0,xs),x1=Math.max.apply(0,xs),y0=Math.min.apply(0,ys),y1=Math.max.apply(0,ys),Z=Math.min(mx||26,(26+k*10),330/(x1-x0),216/(y1-y0));
 return Q.map(function(q){var p=q.v.map(function(a){return[180+(a[0]-(x0+x1)/2)*Z,120+(a[1]-(y0+y1)/2)*Z]});return pg(p,col[N[q.i].c],"#4d443b",2.2,k>.02?'fill-opacity=".84"':"")+(h.area(p)>650&&(k<.12||(k>.97&&q.top))?tx(cen(p),N[q.i].n,INK,N[q.i].n.length>8?10.5:14):"")}).join("")}
function netM(mk,st,ct,sa){return{s:st,c:ct.concat([["k","r",0,100,1,"%"],["z","r",-180,180,5,"",function(){return""}]]),spin:1,h:function(){return[]},d:function(s){return netdraw(mk(s),s)},o:sa}}
L.net={
 box:netM(function(s){return nbox(s.l,s.w,s.t)},{l:5,w:3,t:2,k:0,z:0},[["l","r",1,6,1],["w","r",1,5,1],["t","r",1,5,1]],function(s){var a=s.l*s.w,b=s.l*s.t,c=s.w*s.t;if(W.simple)return row([m("simple")].concat(s.l===s.w&&s.w===s.t?[m("cube",s.l)]:[]));return row([m("each")+": "+a+", "+b+", "+c,"2 × "+a+" + 2 × "+b+" + 2 × "+c+" = <b>"+2*(a+b+c)+" "+W.su+"</b>"].concat(s.l===s.w&&s.w===s.t?[m("cube",s.l)]:[]))}),
 pyr:netM(function(s){return npyr(s.b,s.l)},{b:4,l:4,k:0,z:0},[["b","r",2,6,1],["l","r",function(s){return Math.floor(s.b/2)+1},7,1]],function(s){var a=s.b*s.b,t=s.b*s.l/2;return row([m("sqf")+": "+s.b+" × "+s.b+" = "+a,m("tf")+": "+(W.jp?s.b+" × "+s.l+" ÷ 2":"½ × "+s.b+" × "+s.l)+" = "+f(t),a+" + 4 × "+f(t)+" = <b>"+f(a+4*t)+" "+W.su+"</b>"])}),
 pri:netM(function(s){return npri(s.n)},{n:5,k:0,z:0},[["n","r",1,8,1]],function(s){return row(["2 "+m("ts")+": 2 × (½ × 4 × 3) = 12","3 "+m("rs")+": 3 × "+s.n+" + 4 × "+s.n+" + 5 × "+s.n+" = "+12*s.n,"12 + "+12*s.n+" = <b>"+(12+12*s.n)+" "+W.su+"</b>"])})};

/* ---- angle pairs (Grade 7) */
function split(S){return{s:{a:S===90?35:60},c:[["a","r",5,S-5,1,"°"]],h:function(s){var C=S===90?[120,205]:[180,205],q=P(C,s.a,145);return[[q[0],q[1],function(p){var a=A(C,p);if(a>270)a=0;s.a=Math.round(clamp(a,5,S-5))}]]},
 d:function(s){var C=S===90?[120,205]:[180,205],a=s.a;return mark(C,44,0,a,RED)+mark(C,56,a,S,BLU)+ln(S===90?C:[30,205],[330,205],INK,4)+(S===90?ln(C,[120,40],INK,4):"")+ln(C,P(C,a,145),WOOD,4.5)+dot(C,5)+tx(P(C,a/2,a<24?104:78),a+"°",DB,18)+tx(P(C,(a+S)/2,S-a<24?122:90),(S-a)+"°",DL,18)},
 o:function(s){return row([s.a+"° + "+(S-s.a)+"° = <b>"+S+"°</b>",m(S===90?"comp":"supp")])}}}
L.pairs={
 cross:{s:{a:40,t:0,v:"vert"},c:[["v","o",["vert","adj"],1],["a","r",5,175,1,"°"],["t","r",0,360,5,"°"]],h:function(s){var q=P(CC,s.a+s.t,104);return[[q[0],q[1],function(p){s.a=clamp(Math.round((A(CC,p)-s.t+720)%360),5,175)}],[P(CC,s.t,108)[0],P(CC,s.t,108)[1],function(p){s.t=rd(A(CC,p),5)%360},"b"]]},
  d:function(s){var a=s.a,t=s.t,V=s.v==="vert",o=mark(CC,34,t,t+a,RED)+(V?mark(CC,34,t+180,t+180+a,RED):"")+mark(CC,V?24:34,t+a,t+180,BLU)+(V?mark(CC,24,t+180+a,t+360,BLU):"");o+=ln(P(CC,t,108),P(CC,t+180,108),INK,4)+ln(P(CC,t+a,104),P(CC,t+a+180,104),WOOD,4)+dot(CC,5);[[0,a],[a,180],[180,180+a],[180+a,360]].forEach(function(q,i){if(V||i<2)o+=tx(P(CC,t+(q[0]+q[1])/2,q[1]-q[0]<30?84:58),(q[1]-q[0])+"°",i%2?DL:DB,16)});return o},
  o:function(s){var b=180-s.a;return s.v==="vert"?row([s.a+"° = "+s.a+"°, "+b+"° = "+b+"°","<b>"+m("vertR")+"</b>"]):row([s.a+"° + "+b+"° = <b>180°</b>",m("adjR")])}},
 line:split(180),right:split(90),
 point:{s:{a:100,b:120},c:[["a","r",10,320,1,"°"],["b","r",10,function(s){return 350-s.a},1,"°"]],h:function(s){var q=P(CC,s.a,100),r=P(CC,s.a+s.b,100);return[[q[0],q[1],function(p){var a=Math.round(A(CC,p)),t=s.a+s.b;if(a>=10&&a<=t-10){s.a=a;s.b=t-a}}],[r[0],r[1],function(p){var a=Math.round(A(CC,p));if(a>=s.a+10&&a<=350)s.b=a-s.a}]]},
  d:function(s){var t=s.a+s.b,c=360-t;return h.arc(CC,40,0,s.a,RED)+h.arc(CC,40,s.a,t,BLU)+h.arc(CC,40,t,360,GRN)+ln(CC,[284,120],INK,4)+ln(CC,P(CC,s.a,100),WOOD,4)+ln(CC,P(CC,t,100),WOOD,4)+dot(CC,5)+tx(P(CC,s.a/2,66),s.a+"°",DB,17)+tx(P(CC,s.a+s.b/2,66),s.b+"°",DL,17)+tx(P(CC,t+c/2,66),c+"°","#1d6b40",17)},
  o:function(s){return row([s.a+"° + "+s.b+"° + "+(360-s.a-s.b)+"° = <b>360°</b>",m("pointR")])}}};

/* ---- circles (Grade 7) */
L.circle={
 size:{s:{r:3},c:[["r","r",.5,5,.5," "+W.un]],h:function(s){var q=P(CC,20,s.r*21);return[[q[0],q[1],function(p){s.r=clamp(rd(Math.hypot(p[0]-180,p[1]-120)/21,.5),.5,5)}]]},
  d:function(s){var q=s.r*21;return grid(12,15,21,16,10)+'<circle cx="180" cy="120" r="'+q+'" fill="#ffe9b0" fill-opacity=".8" stroke="'+GRN+'" stroke-width="4"/>'+ln([180-q,120],[180+q,120],BLU,3)+ln(CC,P(CC,20,q),RED,3)+dot(CC,4.5)+(s.r>1?tx(P(CC,s.r>2?32:62,q*.62),W.rS||"r","#b5331b",17)+tx([180-q*.55,134],W.dS||"d",DL,17):"")},
  o:function(s){return row(W.jp?[W.sD+" = "+s.r+" × 2 = <b>"+2*s.r+" "+W.un+"</b>",sC+" = "+2*s.r+" × 3.14 = <b>"+f(6.28*s.r)+" "+W.un+"</b>",sA+" = "+s.r+" × "+s.r+" × 3.14 = <b>"+f(3.14*s.r*s.r,3)+" "+W.su+"</b>"]:["d = 2 × "+s.r+" = <b>"+2*s.r+" "+W.un+"</b>",sC+" ≈ 3.14 × "+2*s.r+" = <b>"+f(6.28*s.r)+" "+W.un+"</b>",sA+" ≈ 3.14 × "+s.r+" × "+s.r+" = <b>"+f(3.14*s.r*s.r,3)+" "+W.su+"</b>"])}},
 roll:{s:{d:3,k:0},c:[["d","r",1,4,.5," "+W.un],["k","r",0,100,1,"%"]],h:function(s){var w=Math.PI*s.d*21;return[[50+s.k/100*w,185-s.d*10.5,function(p){s.k=clamp(Math.round((p[0]-50)/w*100),0,100)},"b"]]},
  d:function(s){var U=21,O=[50,185],R0=s.d*U/2,x=O[0]+s.k/100*Math.PI*s.d*U,cy=185-R0,o=ln([8,185],[354,185],INK,3),i;for(i=0;i<=14;i++)o+=ln([50+i*U,185],[50+i*U,185+(i%2?5:8)],INK,1.5)+(i%2?"":tx([50+i*U,203],i,INK,11));for(i=1;i<=3;i++)o+=ln([50+(i-1)*s.d*U+2,222],[50+i*s.d*U-2,222],BLU,4)+tx([50+(i-.5)*s.d*U,222],W.dS||"d",DL,13);
   if(s.k)o+=ln(O,[x,185],RED,7);var q=P([x,cy],-90-s.k*3.6,R0);return o+'<circle cx="'+h.r2(x)+'" cy="'+cy+'" r="'+R0+'" fill="#bcdcff" fill-opacity=".8" stroke="'+BLU+'" stroke-width="4"/>'+ln([x,cy],q,RED,3)+dot(q,5,RED)+dot([x,cy],4)},
  o:function(s){return row([m("rolled")+": <b>"+f(3.14*s.d*s.k/100)+" "+W.un+"</b>",s.k>99?(W.jp?s.d+" × 3.14":"3.14 × "+s.d)+" = <b>"+f(3.14*s.d)+" "+W.un+(/\.$/.test(W.un)?"</b> ":"</b>. ")+m("threeD"):m("rollIt")])}},
 cut:{s:{n:8,k:0},c:[["n","o",[4,8,16,32]],["k","r",0,100,1,"%"]],h:function(){return[]},
  d:function(s){var n=s.n,R0=82,k=s.k/100,H=180/n,ch=2*R0*Math.sin(H*D),o="",i;k=k*k*(3-2*k);
   for(i=0;i<n;i++){var t=90+(i+.5)*360/n,up=i%2===0,g=up?90:270,d=((g-t+540)%360)-180,a=t+d*k,X1=180+(i-(n-1)/2)*ch/2,Y1=up?160:160-R0*Math.cos(H*D),c=[180+(X1-180)*k,120+(Y1-120)*k],p=P(c,a-H,R0),q=P(c,a+H,R0);
    o+='<path d="M'+h.r2(c[0])+","+h.r2(c[1])+"L"+h.r2(p[0])+","+h.r2(p[1])+"A"+R0+","+R0+" 0 0,0 "+h.r2(q[0])+","+h.r2(q[1])+'Z" fill="'+(up?"#ffd98a":"#a9d3ff")+'" stroke="#4d443b" stroke-width="'+(n>16?.8:1.5)+'" stroke-linejoin="round"/>'}
   if(s.k>99){o+=ln([180-n*ch/4,176],[180+n*ch/4,176],GRN,3)+tx([180,194],m("halfC"),"#1d6b40",15)+ln([336,160],[336,160-R0*Math.cos(H*D)],RED,3)+tx([348,120],"r",DB,17)}return o},
  o:function(s){return row([s.k>99?m("cutEnd"):m("cutIt"),"<b>"+(W.cirA||sA+" = π × r × r = πr²")+"</b>"])}}};

/* ---- parallel lines, triangle angles (Grade 8) */
var U0=[200,72],PR={corr:[2,6],altin:[3,6],altex:[2,7],same:[3,5],vert:[1,4],lin:[1,2]};
L.para={
 two:{s:{v:"corr",t:65,d:0},c:[["v","o",Object.keys(PR),1],["t","r",35,145,1,"°"],["d","r",-25,25,1,"°"]],
  h:function(s){var l=low(s),q=P(U0,s.t,58),r=P(l,s.d,llen(s));return[[q[0],q[1],function(p){s.t=clamp(Math.round(A(U0,p)),35,145)}],[r[0],r[1],function(p){var a=A(l,p);if(a>180)a-=360;s.d=h.snap(Math.round(clamp(a,-25,25)),[0],1)}]]},
  d:function(s){var l=low(s),t=s.t,d=s.d,G=angs(s),o="",z=PR[s.v];z.forEach(function(n,i){var c=n<5?U0:l;o+=mark(c,30,G[n][0],G[n][1],i?BLU:RED)});
   o+=ln(P(U0,t,58),P(l,t+180,48),WOOD,4)+ln([24,72],[336,72],GRN,4)+ln(P(l,d+180,l[0]-26),P(l,d,llen(s)),GRN,4);
   z.forEach(function(n,i){var c=n<5?U0:l,w=G[n][1]-G[n][0];var e=P(c,(G[n][0]+G[n][1])/2,w<50?60:50);o+=tx([clamp(e[0],20,340),e[1]],f(w)+"°",i?DL:DB,16)});return o},
  o:function(s){var G=angs(s),z=PR[s.v],a=G[z[0]][1]-G[z[0]][0],b=G[z[1]][1]-G[z[1]][0],sum=s.v==="same"||s.v==="lin",loc=s.v==="vert"||s.v==="lin";
   return row([sum?a+"° + "+b+"° = <b>"+(a+b)+"°</b>":a+"° "+(a===b?"=":"≠")+" "+b+"°",loc?m("always"):m(s.d?"meet":sum?"parS":"parE")])}},
 tri:{s:{p:[[60,190],[300,190],[210,60]],k:0},c:[["k","r",0,100,1,"%"]],h:function(s){return s.p.map(function(q,i){return[q[0],q[1],function(z){if(s.k)return;var o=s.p[i];s.p[i]=[clamp(z[0],24,336),clamp(z[1],24,215)];if(h.area(s.p)<2500||tang(s.p).some(function(a){return a<12}))s.p[i]=o}]})},
  d:function(s){var p=s.p,G=tang(p),k=s.k/100,o=pg(p,"#fff8e6",INK,3),C=[180,196],c=cen(p),st=0,col=[RED,BLU,GRN],dk=[DB,DL,"#1d6b40"];
   var ord=[0,2,1],at={0:0};st=0;ord.forEach(function(i){at[i]=st;st+=G[i]});if(k)o=pg(p,"#f3f6f4","#9fb3a7",2,DASH)+ln([90,196],[270,196],INK,2.5*k);
   p.forEach(function(q,i){var u=A(q,p[(i+1)%3]),v=A(q,p[(i+2)%3]),b=(v-u+360)%360<180?u:v,d=((at[i]-b+540)%360)-180,w=b+d*k,x=[q[0]+(C[0]-q[0])*k,q[1]+(C[1]-q[1])*k];o+=h.arc(x,30+20*k,w,w+G[i],col[i])+tx(P(x,w+G[i]/2,46+24*k),G[i]+"°",dk[i],16)});return o},
  o:function(s){var G=tang(s.p);return row([G[0]+"° + "+G[1]+"° + "+G[2]+"° = <b>180°</b>",m(s.k>99?"lineUp":"triIt")])}}};
function low(s){return[200-104*Math.cos(s.t*D)/Math.sin(s.t*D)*.9,166]}
function llen(s){var l=324-low(s)[0];return s.d<0?Math.min(l,68/Math.sin(-s.d*D)):l}
function angs(s){var t=s.t,d=s.d;return{1:[t,180],2:[0,t],3:[180,180+t],4:[180+t,360],5:[t,180+d],6:[d,t],7:[180+d,180+t],8:[180+t,360+d]}}
function tang(p){var g=p.map(function(q,i){var a=h.dif(A(q,p[(i+1)%3]),A(q,p[(i+2)%3]));return a}),a=Math.round(g[0]),b=Math.round(g[1]);return[a,b,180-a-b]}

/* ---- transformations (Grade 8) */
var MS=17;
function mp(q){return[180+q[0]*MS,120-q[1]*MS]}
function co(q){return"("+f(q[0],1)+", "+f(q[1],1)+")"}
function sg(v){return v<0?"− "+-v:"+ "+v}
/* orange = the figure, blue = its image. Drag a corner or a whole triangle of either colour: the other one follows (inv undoes the transformation).
   Red points change the transformation itself: arrow, mirror line, centre and turn, scale factor */
function moveM(st,ct,im,rule,extra,inv,red){var s0={p:[[1,1],[5,2],[2,5]]};for(var k in st)s0[k]=st[k];
 function un(z){return[(z[0]-180)/MS,(120-z[1])/MS]}
 function cl(q){return[clamp(Math.round(q[0]),-9,9),clamp(Math.round(q[1]),-6,6)]}
 function inside(p,w){var i,c=0;for(i=0;i<3;i++){var a=mp(w[i]),b=mp(w[(i+1)%3]);c+=(b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0])>0?1:0}return c===0||c===3}
 return{s:s0,c:ct,h:function(s){var o=s.p.map(function(q,i){var c=mp(q);return[c[0],c[1],function(z){s.p[i]=cl(un(z))}]});s.p.forEach(function(q,i){var c=mp(im(s,q));if(c[0]>4&&c[0]<356&&c[1]>4&&c[1]<236)o.push([c[0],c[1],function(z){s.p[i]=cl(inv(s,un(z)))},"b"])});return o.concat(red?red(s):[])},
 /* grab a whole triangle */
 g:function(s,p){var q=s.p.map(function(z){return im(s,z)}),u=un(p),p0=JSON.parse(JSON.stringify(s.p)),org=inside(p,s.p);if(!org&&!inside(p,q))return null;var e0=inv(s,u);return function(z){var w=un(z),e=org?w:inv(s,w),f0=org?u:e0,dx=Math.round(e[0]-f0[0]),dy=Math.round(e[1]-f0[1]);p0.forEach(function(v){dx=clamp(dx,-9-v[0],9-v[0]);dy=clamp(dy,-6-v[1],6-v[1])});s.p=p0.map(function(v){return[v[0]+dx,v[1]+dy]})}},
 d:function(s){var o=grid(180-170,120-102,MS,20,12)+ln([8,120],[352,120],"#6b7a70",1.8)+ln([180,14],[180,226],"#6b7a70",1.8)+tx([348,108],"x","#6b7a70",12)+tx([190,16],"y","#6b7a70",12),i,q=s.p.map(function(z){return im(s,z)});for(i=-8;i<=8;i+=4)if(i){o+=tx([180+i*MS,130],f(i),"#6b7a70",10);if(Math.abs(i)<5)o+=tx([169,120-i*MS],f(i),"#6b7a70",10)}
  o+=extra?extra(s,q):"";o+=pg(s.p.map(mp),"#ffe9b0",ORG,2.5,'fill-opacity=".8" class="gr"')+pg(q.map(mp),"#bcdcff",BLU,2.5,'fill-opacity=".7" class="gr"');
  function lb(w,z,c){var g=mp(cen(w));w.forEach(function(e,j){var a=mp(e),l=Math.hypot(a[0]-g[0],a[1]-g[1])||1;o+=tx([clamp(a[0]+(a[0]-g[0])/l*19,12,346),clamp(a[1]+(a[1]-g[1])/l*19,11,230)],"ABC"[j]+z,c,13)})}lb(s.p,"","#8a4500");lb(q,"′",DL);return o},
 o:function(s){return row(["<b>"+rule(s)+"</b>"].concat(["A","B","C"].map(function(n,i){return n+" "+co(s.p[i])+" → "+n+"′ "+co(im(s,s.p[i]))})))}}}
function at0(o){return!o[0]&&!o[1]}
function cenH(s){var c=mp(s.o);return[[c[0],c[1],function(z){s.o=[clamp(Math.round((z[0]-180)/MS),-8,8),clamp(Math.round((120-z[1])/MS),-5,5)]},"r"]]}
function dsh(a,b){return ln(a,b,"#7a857d",1.5,'stroke-dasharray="4 4"')}
function u2(z){return[(z[0]-180)/MS,(120-z[1])/MS]}
function ar(a,b){var t=Math.atan2(b[1]-a[1],b[0]-a[0]);return ln(a,b,RED,3)+(Math.hypot(b[0]-a[0],b[1]-a[1])<24?"":pg([-14,-24,-24].map(function(l,i){var w=[0,.42,-.42][i];return[b[0]+l*Math.cos(t+w),b[1]+l*Math.sin(t+w)]}),RED,RED,1))}
L.move={
 trans:moveM({x:-6,y:-3},[["x","r",-10,10,1],["y","r",-8,8,1]],function(s,q){return[q[0]+s.x,q[1]+s.y]},function(s){return"(x, y) → (x "+sg(s.x)+", y "+sg(s.y)+")"},function(s){return s.p.map(function(q){return dsh(mp(q),mp([q[0]+s.x,q[1]+s.y]))}).join("")+ar(mp(cen(s.p)),mp([cen(s.p)[0]+s.x,cen(s.p)[1]+s.y]))},function(s,w){return[w[0]-s.x,w[1]-s.y]},function(s){var c=cen(s.p),e=mp([c[0]+s.x,c[1]+s.y]);return[[e[0],e[1],function(z){var w=u2(z);s.x=clamp(Math.round(w[0]-c[0]),-10,10);s.y=clamp(Math.round(w[1]-c[1]),-8,8)},"r"]]}),
 refl:moveM({v:"y",e:0},[["v","o",["x","y","y = x"],1]],function(s,q){return s.v==="x"?[q[0],2*s.e-q[1]]:s.v==="y"?[2*s.e-q[0],q[1]]:[q[1],q[0]]},function(s){var e=2*s.e;return s.v==="x"?(e?"y = "+f(s.e)+": ":"")+"(x, y) → (x, "+(e?f(e)+" ":"")+(e?"− y":"−y")+")":s.v==="y"?(e?"x = "+f(s.e)+": ":"")+"(x, y) → ("+(e?f(e)+" − x":"−x")+", y)":"(x, y) → (y, x)"},function(s,q){var i,o=s.p.map(function(z,i){return dsh(mp(z),mp(q[i]))}).join("");return o+(s.v==="x"?ln([10,120-s.e*MS],[350,120-s.e*MS],RED,3,'stroke-dasharray="8 6"'):s.v==="y"?ln([180+s.e*MS,14],[180+s.e*MS,226],RED,3,'stroke-dasharray="8 6"'):ln([78,222],[282,18],RED,3,'stroke-dasharray="8 6"'))},function(s,z){return s.v==="x"?[z[0],2*s.e-z[1]]:s.v==="y"?[2*s.e-z[0],z[1]]:[z[1],z[0]]},function(s){return s.v==="x"?[[26,120-s.e*MS,function(z){s.e=clamp(Math.round((120-z[1])/MS),-5,5)},"r"]]:s.v==="y"?[[180+s.e*MS,214,function(z){s.e=clamp(Math.round((z[0]-180)/MS),-8,8)},"r"]]:[]}),
 rot:moveM({g:90,o:[0,0]},[["g","r",0,360,15,"°"]],function(s,q){var c=Math.cos(s.g*D),n=Math.sin(s.g*D),x=q[0]-s.o[0],y=q[1]-s.o[1];return[s.o[0]+x*c-y*n,s.o[1]+x*n+y*c]},function(s){return at0(s.o)?{0:"(x, y) → (x, y)",90:"(x, y) → (−y, x)",180:"(x, y) → (−x, −y)",270:"(x, y) → (y, −x)",360:"(x, y) → (x, y)"}[s.g]||m("ccw",s.g):co(s.o)+", "+s.g+"°"},function(s,q){var c=mp(s.o),o=dot(c,5,RED),a=mp(s.p[0]),t=A(c,a),r=42;if(s.g&&s.g<360){var p=P(c,t,r),e=P(c,t+s.g,r);o+='<path d="M'+h.r2(p[0])+","+h.r2(p[1])+"A"+h.r2(r)+","+h.r2(r)+" 0 "+(s.g>180?1:0)+",0 "+h.r2(e[0])+","+h.r2(e[1])+'" fill="none" stroke="'+RED+'" stroke-width="3"/>'}return o+dsh(c,a)+dsh(c,mp(q[0]))},function(s,q){var c=Math.cos(s.g*D),n=Math.sin(s.g*D),x=q[0]-s.o[0],y=q[1]-s.o[1];return[s.o[0]+x*c+y*n,s.o[1]-x*n+y*c]},function(s){var c=mp(s.o),t=A(c,mp(s.p[0])),e=P(c,t+s.g,42);return cenH(s).concat([[e[0],e[1],function(z){s.g=Math.round(((A(c,z)-t+720)%360)/15)*15%360},"r"]])}),
 dil:moveM({k:2,o:[0,0],p:[[1,1],[4,1],[1,3]]},[["k","r",.5,3,.5]],function(s,q){return[s.o[0]+(q[0]-s.o[0])*s.k,s.o[1]+(q[1]-s.o[1])*s.k]},function(s){return!at0(s.o)?co(s.o)+", × "+f(s.k):s.k===1?"(x, y) → (x, y)":"(x, y) → ("+s.k+"x, "+s.k+"y)"},function(s,q){var c=mp(s.o);var g=cen(s.p);return dot(c,5,RED)+ar(c,mp([s.o[0]+(g[0]-s.o[0])*s.k,s.o[1]+(g[1]-s.o[1])*s.k]))+q.map(function(z,i){return dsh(c,mp(s.k<1?s.p[i]:z))}).join("")},function(s,q){return[s.o[0]+(q[0]-s.o[0])/s.k,s.o[1]+(q[1]-s.o[1])/s.k]},function(s){var g=cen(s.p),x=g[0]-s.o[0],y=g[1]-s.o[1],l=x*x+y*y,e=mp([s.o[0]+x*s.k,s.o[1]+y*s.k]);return cenH(s).concat(l<.3?[]:[[e[0],e[1],function(z){var w=u2(z);s.k=clamp(Math.round(((w[0]-s.o[0])*x+(w[1]-s.o[1])*y)/l*2)/2,.5,3)},"r"]])})};

/* ---- volume */
var VS=21,VC=[180,205];
function vb(k,mx){return{s:{a:4,b:3,r:2,h:5},c:(k==="pri"?[["a","r",2,6,1],["b","r",2,5,1]]:[["r","r",1,4,1]]).concat([["h","r",1,8,1]]),h:function(s){return[[VC[0],VC[1]-s.h*VS,function(p){s.h=clamp(Math.round((VC[1]-p[1])/VS),1,8)}],k==="pri"?[VC[0]+(s.a/2-s.b*.2)*VS,VC[1]+s.b*.12*VS,function(p){s.a=clamp(Math.round(((p[0]-VC[0])/VS+s.b*.2)*2),2,6)},"b"]:[VC[0]+s.r*VS,VC[1],function(p){s.r=clamp(Math.round((p[0]-VC[0])/VS),1,4)},"b"]]},
 d:function(s){return(k==="cone"?'<g opacity=".32">'+h.upr("cyl",s,VS,VC)+"</g>":"")+h.upr(k,s,VS,VC)},
 o:function(s){var n=k==="pri"?s.a*s.b/2:s.r*s.r,b=k==="pri"?f(n):h.pv(n),v=n*s.h/(k==="cone"?3:1);v=k==="pri"?f(v):W.pi&&n*s.h%3&&k==="cone"?"<sup>"+n*s.h+"</sup>⁄<sub>3</sub>π":h.pv(Math.round(v*1000)/1000);return row([m("base")+": "+(k==="pri"?s.a+" × "+s.b+" ÷ 2 = "+b:(W.pi?"π × "+s.r+"² = ":s.r+" × "+s.r+" × 3.14 = ")+b)+" "+W.su,m("vol")+": "+b+" × "+s.h+(k==="cone"?" ÷ 3":"")+" = <b>"+v+" "+W.cu+"</b>"].concat(k==="cone"?[m("third")]:[]))}}}
L.vol={
 box:{s:{l:5,w:3,h:4},c:[["w","r",1,5,1],["l","r",1,8,1],["h","r",1,7,1]],h:function(s){var q=h.boxv(s.l,s.w,s.h,VS,[48,206]).q,a=q(0,0,s.h),e=q(s.l,0,0),b=q(s.l,s.w,s.h);return[[a[0],a[1],function(p){s.h=clamp(Math.round((206-p[1])/VS),1,7)}],[e[0],e[1],function(p){s.l=clamp(Math.round((p[0]-48)/VS),1,8)}],[b[0],b[1],function(p){s.w=clamp(Math.round((p[0]-48-s.l*VS)/(.6*VS)),1,5)}]]},
  d:function(s){return h.boxv(s.l,s.w,s.h,VS,[48,206]).o},
  o:function(s){var b=s.l*s.w;return row([m("layer",b,s.h),s.w+" × "+s.l+" × "+s.h+" = <b>"+b*s.h+" "+W.cu+"</b>"])}},
 pri:vb("pri"),cyl:vb("cyl"),cone:vb("cone")};

/* ---- Pythagorean theorem */
L.pyth={
 sq:{s:{a:3,b:4},c:[["a","r",1,4,1],["b","r",1,4,1]],h:function(s){var q=h.psq(s.a,s.b,18);return[[q.A[0],q.A[1],function(p){s.a=clamp(Math.round((q.C[1]-p[1])/18),1,4)}],[q.B[0],q.B[1],function(p){s.b=clamp(Math.round((p[0]-q.C[0])/18),1,4)}]]},
  d:function(s){var q=h.psq(s.a,s.b,18);return q.o+tx(q.l[0],s.a*s.a,DB,18)+tx(q.l[1],s.b*s.b,DL,18)+tx(q.l[2],s.a*s.a+s.b*s.b,"#1d6b40",19)},
  o:function(s){var c=s.a*s.a+s.b*s.b;return row([s.a*s.a+" + "+s.b*s.b+" = <b>"+c+"</b>",m("hyp")+": <b>"+h.rt2(c)+"</b>"+(Math.sqrt(c)%1?" ≈ "+f(Math.sqrt(c)):"")])}},
 proof:{s:{k:0},c:[["k","r",0,100,1,"%"]],
  w:function(s){var k=s.k/100;k=k*k*(3-2*k);return[[[[7,7],[7,3],[4,7]],-4,-3],[[[7,0],[3,0],[7,3]],0,4],[[[0,7],[4,7],[0,4]],3,0]].map(function(t){var v=t[0].map(function(z){return[78+(z[0]+t[1]*k)*29,18+(z[1]+t[2]*k)*29]}),l=(t[1]*t[1]+t[2]*t[2])*29,c=cen(v),g=cen(t[0]);return{p:v,c:c,m:function(p){var u=clamp(((p[0]-78-g[0]*29)*t[1]+(p[1]-18-g[1]*29)*t[2])/l,0,1),a=0,b=1,i,e;for(i=0;i<12;i++){e=(a+b)/2;if(e*e*(3-2*e)<u)a=e;else b=e}s.k=Math.round(b*100)}}})},
  h:function(s){return this.w(s).map(function(q){return[q.c[0],q.c[1],q.m,"b"]})},
  a:function(s){return this.w(s).map(function(q,i){return{p:q.p,f:function(a,p,o){var c=M.w(o)[i].c;q.m([c[0]+p[0]-a[0],c[1]+p[1]-a[1]])}}})},
  d:function(s){var U=29,O=[78,18],k=s.k/100,a=3,b=4,S=7,o;k=k*k*(3-2*k);function q(x,y){return[O[0]+x*U,O[1]+y*U]}
   function tr(p,dx,dy){return pg(p.map(function(z){return q(z[0]+dx*k,z[1]+dy*k)}),"#ffd98a","#8a5a00",2)}
   o=pg([q(0,0),q(S,0),q(S,S),q(0,S)],"#d5f0de",INK,3)+tr([[0,0],[a,0],[0,b]],0,0)+tr([[S,S],[S,a],[b,S]],-b,-a)+tr([[S,0],[a,0],[S,a]],0,b)+tr([[0,S],[b,S],[0,b]],a,0);
   if(s.k<3)o+=tx(q(3.5,3.5),"c²","#1d6b40",26);if(s.k>97)o+=tx(q(5,2),"b²","#1d6b40",26)+tx(q(1.5,5.5),"a²","#1d6b40",24);return o},
  o:function(s){return row([m(s.k>97?"pr1":"pr0")].concat(s.k>97?["<b>a² + b² = c²</b>"]:[]))}},
 ang:{s:{g:90},c:[["g","r",40,140,1,"°"]],h:function(s){var q=P([170,205],s.g,105);return[[q[0],q[1],function(p){s.g=clamp(Math.round(A([170,205],p)),40,140)}]]},
  d:function(s){var C=[170,205],a=P(C,s.g,105),b=[310,205],c=Math.sqrt(25-24*Math.cos(s.g*D));return pg([C,a,b],"#fffaf0",INK,3.5)+mark(C,26,0,s.g,RED)+tx(P(C,s.g/2,48),s.g+"°",DB,17)+tx([(C[0]+a[0])/2-14,(C[1]+a[1])/2-4],"3",DB,18)+tx([240,223],"4",DL,18)+tx([(a[0]+b[0])/2+16,(a[1]+b[1])/2-14],f(c),"#1d6b40",18)},
  o:function(s){var c=25-24*Math.cos(s.g*D);return row(["3² + 4² = 25",m("long2")+": <b>"+f(c)+"</b>",m(s.g===90?"aR":s.g<90?"aA":"aO")])}}};

/* ---- similar figures */
L.sim={
 scale:{s:{k:2},c:[["k","r",.5,3,.5,W.tm||"×"]],h:function(s){return[[110+36*s.k*2,215,function(p){s.k=clamp(rd((p[0]-110)/72,.5),.5,3)}]]},
  d:function(s){function T3(O,U){return[O,[O[0]+4*U,O[1]],[O[0],O[1]-3*U]]}var a=[14,215],U=18,b=[110,215],V=18*s.k,l=function(O,U,n,c){return tx([O[0]+2*U,O[1]+14],f(4*n),c,15)+tx([O[0]+(U<12?-9:13),O[1]-1.5*U],f(3*n),c,U<12?12:15)+tx([O[0]+2*U+14,O[1]-1.5*U-12],f(5*n),c,15)};
   return pg(T3(a,U),"#bcdcff",BLU,3)+pg(T3(b,V),"#ffe1b8",ORG,3)+l(a,U,1,DL)+l(b,V,s.k,"#8a4500")},
  o:function(s){return row([m("len")+": × <b>"+s.k+"</b>",m("ar")+(W.jp?": 6 → "+f(6*s.k*s.k)+" = × <b>"+f(s.k*s.k)+"</b> ("+s.k+" × "+s.k+")":": 6 × <b>"+f(s.k*s.k)+"</b> = "+f(6*s.k*s.k)+" ("+f(s.k)+" × "+f(s.k)+" = "+f(s.k*s.k)+")"),m("sameA")])}},
 par:{s:{t:50},c:[["t","r",5,95,5,"%"]],h:function(s){var t=s.t/100;return[[150-80*t,22+183*t,function(p){s.t=clamp(rd((p[1]-22)/183*100,5),5,95)}]]},
  d:function(s){var t=s.t/100,q=[150-80*t,22+183*t],e=[150+160*t,22+183*t];return pg([[150,22],[70,205],[310,205]],"#fffaf0",INK,3)+pg([[150,22],q,e],"#d5f0de",GRN,3)+tx([150,10],"A",INK,16)+tx([55,208],"B",INK,16)+tx([325,208],"C",INK,16)+tx([q[0]-18,q[1]-6],"D","#8a4500",16)+tx([e[0]+16,e[1]-6],"E","#1d6b40",16)},
  o:function(s){var t=s.t/100;return row(["AD : AB = "+f(10*t)+" : 10","AE : AC = "+f(12*t)+" : 12","DE : BC = <b>"+f(14*t)+" : 14</b>",m(s.t===50?"midp":"sameR")])}}};

/* ---- angles in a circle */
var IC=[180,120],IR=92;
function ici(){return'<circle cx="180" cy="120" r="92" fill="#fffef8" stroke="'+INK+'" stroke-width="3"/>'}
function on(a){return P(IC,a,IR)}
function dg(a){return((a%360)+360)%360}
function hd1(s,k,g){var q=on(s[k]);return[q[0],q[1],function(p){s[k]=g(Math.round(A(IC,p)))}]}
function lbl(a,t){return tx(P(IC,a,IR+21),t,INK,15)}
L.insc={
 one:{s:{c:100,p:95},c:[["c","r",20,200,2,"°"],["p","r",40,150,1,"",function(){return""}]],h:function(s){var e=220,q=on(e+s.c),z=on(s.p);return[[q[0],q[1],function(p){var a=dg(A(IC,p)-e);if(a>290)a=0;s.c=clamp(rd(a,2),20,200);s.p=clamp(s.p,e+s.c-360+12,208)}],[z[0],z[1],function(p){var a=A(IC,p);if(a>270)a-=360;s.p=clamp(Math.round(a),Math.max(12,e+s.c-360+12),208)}]]},
  d:function(s){var e=220,a=on(e),b=on(e+s.c),p,u;s.p=clamp(s.p,Math.max(12,e+s.c-360+12),208);p=on(s.p);u=A(p,a);return ici()+'<path d="M'+a+"A92,92 0 "+(s.c>180?1:0)+",0 "+b+'" fill="none" stroke="'+ORG+'" stroke-width="7" stroke-linecap="round"/>'+h.arc(IC,24,e,e+s.c,BLU)+ln(IC,a,BLU,3)+ln(IC,b,BLU,3)+h.arc(p,34,u,u+s.c/2,RED)+ln(p,a,WOOD,3.5)+ln(p,b,WOOD,3.5)+dot(IC,4)+dot(a,5)+lbl(e,"A")+lbl(e+s.c,"B")+lbl(s.p,"P")+tx(P(IC,e+s.c/2,46),s.c+"°",DL,17)+tx(P(p,u+s.c/4,s.c<50?74:56),s.c/2+"°",DB,17)},
  o:function(s){return row(["∠AOB = "+s.c+"°","∠APB = <b>"+s.c/2+"°</b> = "+s.c+"° ÷ 2",m("stay")])}},
 dia:{s:{p:70},c:[["p","r",10,170,1,"",function(){return""}]],h:function(s){return[hd1(s,"p",function(a){return a>270?10:clamp(a,10,170)})]},
  d:function(s){var a=[88,120],b=[272,120],p=on(s.p),u=A(p,a),v=Math.round(90-s.p/2+0);return ici()+ln(a,b,BLU,4)+pg([a,b,p],"#fff3dc",WOOD,3)+mark(p,20,u,u+90,RED)+dot(IC,4)+lbl(180,"A")+lbl(0,"B")+lbl(s.p,"P")+h.arc(a,30,0,s.p/2,GRN)+h.arc(b,30,180-(90-s.p/2),180,GRN)+tx(P(a,s.p/4,s.p<40?70:52),f(s.p/2,1)+"°","#1d6b40",14)+tx(P(b,180-(90-s.p/2)/2,s.p>140?70:52),f(90-s.p/2,1)+"°","#1d6b40",14)},
  o:function(s){return row(["∠APB = <b>90°</b>",m("diaR")])}},
 quad:{s:{a:110,b:200,c:290,d:20},c:[],h:function(s){function g(k,lo,hi){return function(v){var L0=lo(),H0=hi();v=dg(v);while(v<L0-40)v+=360;while(v>H0+40)v-=360;return clamp(v,L0,H0)}}return[hd1(s,"a",g("a",function(){return s.d+15},function(){return s.b-15})),hd1(s,"b",g("b",function(){return s.a+15},function(){return s.c-15})),hd1(s,"c",g("c",function(){return s.b+15},function(){return s.d+345})),hd1(s,"d",g("d",function(){return s.c-345},function(){return s.a-15}))]},
  d:function(s){var p=[on(s.a),on(s.b),on(s.c),on(s.d)],q=this.g(s),o=ici()+pg(p,"#fff3dc",WOOD,3.5);["A","B","C","D"].forEach(function(n,i){var u=A(p[i],p[(i+1)%4]);o+=h.arc(p[i],24,u,u+q[i],i%2?BLU:RED)+tx(P(IC,[s.a,s.b,s.c,s.d][i],IR+21),n,INK,15)+tx(P(p[i],u+q[i]/2,q[i]<50?58:44),q[i]+"°",i%2?DL:DB,15)});return o},
  g:function(s){var A1=(s.d+360-s.b)/2,B1=(s.a+360-s.c)/2;A1=Math.round(A1);B1=Math.round(B1);return[A1,B1,180-A1,180-B1]},
  o:function(s){var q=this.g(s);return row(["∠A + ∠C = "+q[0]+"° + "+q[2]+"° = <b>180°</b>","∠B + ∠D = "+q[1]+"° + "+q[3]+"° = <b>180°</b>",m("opp180")])}}};

/* ---- coordinate plane */
function sx(v){return v===1?"x":v===-1?"−x":f(v)+"x"}
L.coord={
 pt:{s:{x:3,y:-2},c:[["x","r",-7,7,1],["y","r",-5,5,1]],h:function(s){var q=h.pp([s.x,s.y]);return[[q[0],q[1],function(p){var l=h.lat(p);s.x=l[0];s.y=l[1]}]].concat(!s.x||!s.y?[]:[[-1,1],[1,-1],[-1,-1]].map(function(g){var r=h.pp([g[0]*s.x,g[1]*s.y]);return[r[0],r[1],function(p){var l=h.lat(p);s.x=g[0]*l[0]||0;s.y=g[1]*l[1]||0},"b"]}))},
  d:function(s){var q=h.pp([s.x,s.y]),o=h.plane(),d='stroke-dasharray="5 5"';[[-1,1],[1,-1],[-1,-1]].forEach(function(g,i){if((g[0]<0&&!s.x&&g[1]>0)||(g[1]<0&&!s.y&&g[0]>0)||(!s.x&&!s.y))return;var r=h.pp([g[0]*s.x,g[1]*s.y]);o+=ln(q,r,"#b8c4bc",1.5,d)+dot(r,6,[BLU,GRN,"#8a63c9"][i])});return o+ln([q[0],120],q,RED,2.5)+ln([180,q[1]],q,RED,2.5)+dot(q,5,ORG)+tx([q[0]+(s.x>4?-36:36),q[1]+(s.y>3?18:-17)],h.co2([s.x,s.y]),"#8a4500",15)},
  o:function(s){return row(["<b>"+h.co2([s.x,s.y])+"</b>",m("ovY")+": "+h.co2([-s.x,s.y]),m("ovX")+": "+h.co2([s.x,-s.y]),m("ovO")+": "+h.co2([-s.x,-s.y])])}},
 line:{s:{a:1,b:1},c:[["a","r",-4,4,.5],["b","r",-4,4,1]],h:function(s){var q=h.pp([0,s.b]),z=s.b+s.a>5||s.b+s.a<-5?-1:1,r=h.pp([z,s.b+z*s.a]);return[[q[0],q[1],function(p){s.b=clamp(h.lat(p)[1],-4,4)}],[r[0],r[1],function(p){s.a=clamp(rd(((120-p[1])/21-s.b)*z,.5),-4,4)}]]},
  d:function(s){function y(x){return h.pp([x,s.a*x+s.b])}var a=h.pp([1,s.b]),b=h.pp([1,s.b+s.a]),c=h.pp([0,s.b]),ok=Math.abs(s.a+s.b)<=5;return h.plane()+'<svg x="12" y="15" width="336" height="210" viewBox="12 15 336 210">'+ln(y(-9),y(9),RED,3.5)+(ok&&s.a?ln(c,a,BLU,3)+ln(a,b,GRN,3):"")+"</svg>"+(ok&&s.a?tx([a[0]-10,a[1]+(s.a>0?12:-12)],"1",DL,14)+tx([b[0]+16,(a[1]+b[1])/2],f(s.a),"#1d6b40",14):"")},
  o:function(s){return row(["<b>y = "+(s.a?sx(s.a):"")+(s.b||!s.a?(s.a?(s.b<0?" − ":" + ")+Math.abs(s.b):f(s.b)):"")+"</b>",m(s.a>0?"up":s.a<0?"dn":"flat")])}}};

if(window.FIGLX)window.FIGLX(L,{m:m,row:row,W:W});if(window.FIGLY)window.FIGLY(L,{m:m,row:row,W:W});
/* ------------------------------------------------ the box */
var LB=L[X.name],MO=(X.modes||Object.keys(LB)).slice(),md,s,M,hs=[],used=0,idea=0,NS="http://www.w3.org/2000/svg";
R.innerHTML='<div class="lb-m" role="group"></div><div class="lb-g"><div class="lb-s"><svg viewBox="0 0 360 240" role="group" aria-labelledby="lbt"><g></g><g></g></svg></div><div class="lb-p"><div class="lb-o" aria-live="off"></div><div class="lb-c"></div></div></div><div class="lb-i"><p><b></b><span></span></p><button type="button"></button></div>';
var $=function(q){return R.querySelector(q)},svg=$("svg"),G=svg.children[0],H=svg.children[1],C=$(".lb-c");
function use(){if(!used){used=1;h.ev("fig_lab_start",{lab:X.name+":"+md})}}
function val(c){var v=s[c[0]];return h.loc(typeof c[6]==="function"?c[6](s):f(v)+(c[5]||""))}
function lim(c,i){return typeof c[i]==="function"?c[i](s):c[i]}
function draw(){
 M.c.forEach(function(c){if(c[1]==="r"){s[c[0]]=clamp(s[c[0]],lim(c,2),Math.max(lim(c,2),lim(c,3)))}});
 G.innerHTML=M.d(s);$(".lb-o").innerHTML=M.o(s);hs=M.h(s);
 while(H.children.length>hs.length)H.removeChild(H.lastChild);while(H.children.length<hs.length){var g=document.createElementNS(NS,"g");g.setAttribute("class","fg-k");g.setAttribute("tabindex","0");g.setAttribute("role","button");g.setAttribute("aria-label",W.handle);g.innerHTML='<circle r="26" fill="transparent"/><circle class="v" r="9.5"/>';H.appendChild(g)}
 hs.forEach(function(q,j){H.children[j].setAttribute("class","fg-k"+(q[3]?" "+q[3]:""));H.children[j].setAttribute("transform","translate("+h.r2(clamp(q[0],10,350))+","+h.r2(clamp(q[1],10,230))+")")});
 M.c.forEach(function(c,i){var e=C.children[i];if(c[1]==="r"){var n=e.querySelector("input");n.min=lim(c,2);n.max=Math.max(lim(c,2),lim(c,3));n.value=s[c[0]];e.querySelector("output").textContent=val(c);e.hidden=+n.min===+n.max;n.setAttribute("aria-valuetext",val(c)||n.value)}else if(c[1]==="t")e.querySelector("input").checked=!!s[c[0]];else if(c[1]==="o")[].forEach.call(e.querySelectorAll("button"),function(b){b.setAttribute("aria-pressed",b.getAttribute("data-v")===String(s[c[0]])&&!(c[0]==="v"&&s.e))})})}
function ctl(){C.innerHTML="";M.c.forEach(function(c){var k=md+"_"+c[0],t=W[k]||W["c_"+c[0]]||c[0],e=document.createElement("div");e.className="lb-r "+c[1];
 if(c[1]==="r"){e.innerHTML='<label><span>'+t+'</span><output></output></label><div><button type="button" aria-label="−">−</button><input type="range" step="'+c[4]+'" aria-label="'+t.replace(/<rt>.*?<\/rt>|<[^>]+>/g,"")+'"><button type="button" aria-label="+">+</button></div>';var n=e.querySelector("input"),b=e.querySelectorAll("button");n.oninput=function(){use();s[c[0]]=+n.value;draw()};[-1,1].forEach(function(g,i){b[i].onclick=function(){use();var st=c[0]==="k"&&c[3]===100?10:c[4];s[c[0]]=clamp(Math.round((s[c[0]]+g*st)*100)/100,lim(c,2),lim(c,3));draw()}})}
 else if(c[1]==="t"){e.innerHTML='<label><input type="checkbox"><span>'+t+"</span></label>";e.querySelector("input").onchange=function(){use();s[c[0]]=this.checked?1:0;draw()}}
 else if(c[1]==="o"){e.innerHTML="<span>"+t+'</span><div class="lb-v">'+c[2].map(function(v){return'<button type="button" data-v="'+v+'">'+(c[3]?W["v_"+v]||v:v)+"</button>"}).join("")+"</div>";e.onclick=function(z){var v=z.target.getAttribute("data-v");if(v==null)return;use();s[c[0]]=c[3]?v:+v;if(c[0]==="v"&&s.e)s.e=0;draw()}}
 else{e.innerHTML='<button type="button" class="fg-btn">'+t+"</button>";e.firstChild.onclick=function(){use();s.p=[];draw()}}
 C.appendChild(e)});
 var e=document.createElement("div");e.className="lb-r z";e.innerHTML='<button type="button">'+W.reset+"</button>";e.firstChild.onclick=function(){s=JSON.parse(JSON.stringify(M.s));draw()};C.appendChild(e)}
function tip(){var l=W["i_"+md]||[];$(".lb-i span").innerHTML=h.loc(l[idea%l.length]||"");$(".lb-i button").hidden=l.length<2}
function mode(k){md=k;M=LB[k];s=JSON.parse(JSON.stringify(M.s));idea=0;[].forEach.call($(".lb-m").children,function(b){b.setAttribute("aria-pressed",b.getAttribute("data-m")===k)});svg.setAttribute("class",M.free?"pen":M.spin?"spin":"");ctl();draw();tip()}
MO.forEach(function(k){var b=document.createElement("button");b.type="button";b.setAttribute("data-m",k);b.innerHTML=W["m_"+k]||"["+k+"]";b.onclick=function(){mode(k);h.ev("fig_lab_mode",{lab:X.name+":"+k})};$(".lb-m").appendChild(b)});if(MO.length<2)$(".lb-m").hidden=true;
$(".lb-i b").innerHTML=W.tryit+" ";$(".lb-i button").innerHTML=W.more;$(".lb-i button").onclick=function(){idea++;tip()};
/* moving by hand */
var dr=null;
/* a figure without handles: sliding a finger over it moves its first slider (k or i before the others) */
function sl(){var l=M.c.filter(function(c){return c[1]==="r"});return l.filter(function(c){return c[0]==="k"||c[0]==="i"||c[0]==="t"})[0]||l[0]}
/* whole pieces that can be taken: g(s, p) gives the mover, or a(s) lists the areas {p: outline, f(from, to, state at the start)} */
function within(p,z){for(var i=0,j=p.length-1,c=false;i<p.length;j=i++)if((p[i][1]>z[1])!==(p[j][1]>z[1])&&z[0]<(p[j][0]-p[i][0])*(z[1]-p[i][1])/(p[j][1]-p[i][1])+p[i][0])c=!c;return c}
function grab(p){if(M.g)return M.g(s,p);var a=M.a?M.a(s):[],o=JSON.parse(JSON.stringify(s)),i=0;for(;i<a.length&&!within(a[i].p,p);)i++;return i<a.length?function(z){var q=M.a(s)[i];if(q)q.f(p,z,o)}:null}
function pos(e){var r=svg.getBoundingClientRect();return[(e.clientX-r.left)*360/r.width,(e.clientY-r.top)*240/r.height]}
svg.addEventListener("pointerdown",function(e){var p=pos(e),b=-1,d=30;if(M.free){dr={pen:1};use();M.pen(s,p,1);draw();e.preventDefault()}
 else{hs.forEach(function(q,j){var v=Math.hypot(clamp(q[0],10,350)-p[0],clamp(q[1],10,230)-p[1]);if(v<d){d=v;b=j}});if(b>=0){dr={h:b,o:[hs[b][0]-p[0],hs[b][1]-p[1]]};use();e.preventDefault()}else if((b=grab(p))){dr={g:b};use();draw();e.preventDefault()}else if(M.spin){dr={z:s.z,x:p[0]};use()}else if(!hs.length&&(b=sl())){dr={c:b,v:s[b[0]],x:p[0]};use()}else return}
 svg.classList.add("on");try{svg.setPointerCapture(e.pointerId)}catch(x){}});
svg.addEventListener("pointermove",function(e){if(!dr)return;var p=pos(e);if(dr.pen)M.pen(s,p);else if(dr.g)dr.g(p);else if(dr.c)s[dr.c[0]]=clamp(Math.round((dr.v+(p[0]-dr.x)/240*(lim(dr.c,3)-lim(dr.c,2)))/dr.c[4])*dr.c[4],lim(dr.c,2),lim(dr.c,3));else if(dr.h!=null){if(hs[dr.h])hs[dr.h][2]([p[0]+dr.o[0],p[1]+dr.o[1]])}else s.z=((dr.z-(p[0]-dr.x)*.8+540)%360+360)%360-180;draw()});
["pointerup","pointercancel"].forEach(function(n){svg.addEventListener(n,function(){dr=null;svg.classList.remove("on")})});
svg.addEventListener("touchstart",function(e){if(dr&&(dr.pen||dr.g||dr.h!=null))e.preventDefault()},{passive:false});
H.addEventListener("keydown",function(e){var v={ArrowLeft:[-1,0],ArrowRight:[1,0],ArrowUp:[0,-1],ArrowDown:[0,1]}[e.key],j=[].indexOf.call(H.children,e.target);if(!v||j<0)return;e.preventDefault();use();var a=JSON.stringify(s),q=hs[j];for(var n=2;n<=24&&JSON.stringify(s)===a;n+=2)q[2]([q[0]+v[0]*n,q[1]+v[1]*n]);draw()});
mode(MO.indexOf(X.mode)>0?X.mode:MO[0]);
window.FIGLABT={modes:MO,mode:mode,get:function(){return{s:s,M:M}},draw:draw,solid:solid,nbox:nbox,npyr:npyr,npri:npri,W:W};
})();
