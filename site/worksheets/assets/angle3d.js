/* Angles in 3D (/worksheets/{country}/{math}/angles-3d/). One engine for every country.
   The words, the list of scenes and the country options (protractor, right-angle mark, decimal sign) are in window.A3,
   made by tools/angle3d/build.py -> inc/angle3d/{country}.json. three.js r128 is loaded from a CDN. */
(function(){
"use strict";
var A3D=window.A3;if(!A3D||!document.getElementById("a3"))return;
var T,ren,scn,cam,grp,cv,wrap,labBox,ray,S={},cur=null,cid="",handles=[],labels=[],tws=[],need=false,touched=false,O=A3D.opt,U=A3D.ui,X3=A3D.s;
var D=Math.PI/180,OR=0xf08a24,RED=0xe4573d,BLU=0x2f7fd1,YEL=0xf0b429,GRN=0x1f8f5a,PAP=0xffe7ae,WOOD=0xd9a86c;
function $(s){return document.querySelector(s)}
/* text of the scene on screen: {0} {1} … are numbers */
function m(k){var a=arguments,x=X3[cid][k];if(x===undefined){if(window.console)console.error("a3 text",cid,k);return ""}return x.replace(/\{(\d)\}/g,function(_,i){return a[+i+1]===undefined?"":typeof a[+i+1]==="number"?F(a[+i+1]):a[+i+1]})}
function F(v){v=typeof v==="number"?String(Math.round(v*100)/100):String(v);return O.dec===","?v.replace(".",","):v}
function F1(v){return F(Math.round(v*10)/10)}
function V(x,y,z){return new T.Vector3(x,y,z)}
function P(a,r,y,c){return V((c?c.x:0)+r*Math.cos(a*D),y||0,(c?c.z:0)-r*Math.sin(a*D))}
function clamp(v,a,b){return Math.max(a,Math.min(b,v))}
function ang(p,c){var a=Math.atan2(-(p.z-(c?c.z:0)),p.x-(c?c.x:0))/D;return (a+360)%360}
function store(k,v){try{if(v===undefined)return localStorage.getItem(k);localStorage.setItem(k,v)}catch(e){return null}}

/* ---------- parts ---------- */
function lin(c){return new T.Color(c).convertSRGBToLinear()}
function mat(c,o){o=o||{};var m=new T.MeshStandardMaterial({color:lin(c),roughness:.62,metalness:o.metal||0,side:T.DoubleSide});if(o.a!==undefined&&o.a<1){m.transparent=true;m.opacity=o.a;m.depthWrite=o.a>.6}return m}
function put(g,m,o){var x=new T.Mesh(g,m);o=o||{};x.castShadow=!o.ns&&!(m.transparent&&m.opacity<.5);x.receiveShadow=!o.nr;grp.add(x);return x}
function box(w,h,d,c,p,o){var x=put(new T.BoxGeometry(w,h,d),mat(c,o),o);x.position.copy(p);return x}
function ball(p,r,c,o){var x=put(new T.SphereGeometry(r,28,18),mat(c,o),o);x.position.copy(p);return x}
function rod(p,q,r,c,o){var d=q.clone().sub(p),L=d.length()||.001,x=put(new T.CylinderGeometry(r,r,L,16),mat(c,o),o);x.position.copy(p).addScaledVector(d,.5);x.quaternion.setFromUnitVectors(V(0,1,0),d.normalize());return x}
function bar(p,q,w,h,c,o){var d=q.clone().sub(p),x=put(new T.BoxGeometry(d.length(),h,w),mat(c,o),o);x.position.copy(p).addScaledVector(d,.5);x.rotation.y=-Math.atan2(d.z,d.x);return x}
function shp(a){var s=new T.Shape();a.forEach(function(p,i){i?s.lineTo(p[0],-p[1]):s.moveTo(p[0],-p[1])});s.closePath();return s}
function poly(a,y,h,c,o){var s=a.isShape?a:shp(a),g=new T.ExtrudeGeometry(s,{depth:h,bevelEnabled:false,curveSegments:32});g.rotateX(-Math.PI/2);g.translate(0,y,0);return put(g,mat(c,o),o)}
function tris(v,c,o){o=o||{};var g=new T.BufferGeometry();g.setAttribute("position",new T.Float32BufferAttribute(v,3));var m=new T.MeshBasicMaterial({color:lin(c),side:T.DoubleSide,transparent:true,opacity:o.a||.88,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2});var x=new T.Mesh(g,m);x.renderOrder=o.ro||2;grp.add(x);return x}
/* angle mark in the plane u,v. A right angle gets the mark used in the country: a square, or an arc with a dot (O.ra) */
function sector(c,r,a0,a1,col,o){
  o=o||{};var u=o.u||V(1,0,0),v=o.v||V(0,0,-1),f=o.map||function(p){return p};
  function pt(a,q){return f(c.clone().addScaledVector(u,q*Math.cos(a*D)).addScaledVector(v,q*Math.sin(a*D)))}
  var t=[],e=[],w=.05;function tri(k,A,B,C){k.push(A.x,A.y,A.z,B.x,B.y,B.z,C.x,C.y,C.z)}
  function quad(k,A,B,C,E){tri(k,A,B,C);tri(k,A,C,E)}
  var ra=Math.abs(a1-a0-90)<.5&&!o.round;
  if(ra&&O.ra!=="dot"){
    var s=r*.62,dg=Math.SQRT2;
    quad(t,pt(0,0),pt(a0,s),pt(a0+45,s*dg),pt(a1,s));
    quad(e,pt(a0,s),pt(a0,s+w),pt(a0+45,(s+w)*dg),pt(a0+45,s*dg));
    quad(e,pt(a0+45,s*dg),pt(a0+45,(s+w)*dg),pt(a1,s+w),pt(a1,s));
  }else{
    var n=Math.max(2,Math.ceil(Math.abs(a1-a0)/4));
    for(var i=0;i<n;i++){var x=a0+(a1-a0)*i/n,y=a0+(a1-a0)*(i+1)/n;tri(t,pt(0,0),pt(x,r),pt(y,r));quad(e,pt(x,r),pt(x,r+w),pt(y,r+w),pt(y,r))}
  }
  if(ra&&O.ra==="dot"){var dc=pt((a0+a1)/2,r*.55),d1=[];for(i=0;i<16;i++){var w1=i*22.5*D,w2=(i+1)*22.5*D,A1=c.clone().addScaledVector(u,r*.55*Math.cos((a0+a1)/2*D)+.075*Math.cos(w1)).addScaledVector(v,r*.55*Math.sin((a0+a1)/2*D)+.075*Math.sin(w1)),A2=c.clone().addScaledVector(u,r*.55*Math.cos((a0+a1)/2*D)+.075*Math.cos(w2)).addScaledVector(v,r*.55*Math.sin((a0+a1)/2*D)+.075*Math.sin(w2));tri(d1,dc,f(A1),f(A2))}tris(d1,0x1f2a24,{a:1,ro:4})}
  tris(t,col,{a:o.a||.8});tris(e,new T.Color(col).multiplyScalar(.62),{a:o.a&&o.a<.5?o.a:.95,ro:3});
}
function lab(p,h,c){labels.push({p:p,h:String(h),c:c||""})}
function handle(p,fn,o){o=o||{};if(!o.hide)ball(p,o.r||.2,o.c||OR);handles.push({p:p,drag:fn,pl:o.pl,tap:o.tap})}
function arm(a,L,o){o=o||{};var q=P(a,L,.16);bar(P(a,-.12,.16),q,.2,.14,o.c||WOOD,o);return q}
var protTex=null;
function protractor(flip){
  if(!protTex){var c=document.createElement("canvas"),n=1024,k=n/2,geo=O.prot==="geo",R0=geo?k*.66:k-8;c.width=c.height=n;var x=c.getContext("2d");
    x.beginPath();if(geo){x.moveTo(6,k+4);x.lineTo(n-6,k+4);x.lineTo(k,10);x.closePath();x.fillStyle="rgba(206,238,222,.74)"}else{x.arc(k,k,k-8,Math.PI,0);x.lineTo(n-8,k+34);x.lineTo(8,k+34);x.closePath();x.fillStyle="rgba(214,238,250,.72)"}
    x.fill();x.lineWidth=5;x.strokeStyle=geo?"#1f7a55":"#2d5f86";x.stroke();x.lineWidth=3;x.beginPath();x.moveTo(12,k);x.lineTo(n-12,k);x.stroke();
    if(geo){x.lineWidth=2;for(var u=-7;u<=7;u++){x.beginPath();x.moveTo(k+u*66,k);x.lineTo(k+u*66,k-(u%5?14:22));x.stroke();if(u){x.fillStyle="#1f5a41";x.font="bold 22px sans-serif";x.textAlign="center";x.fillText(Math.abs(u),k+u*66,k-28)}}x.beginPath();x.moveTo(k,k);x.lineTo(k,14);x.stroke()}
    x.textAlign="center";x.textBaseline="middle";x.beginPath();x.arc(k,k,R0*(geo?.99:.5),Math.PI,0);x.lineWidth=2;x.stroke();
    for(var a=0;a<=180;a++){var l=a%10===0?40:a%5===0?28:15,ca=Math.cos(a*D),sa=Math.sin(a*D);x.strokeStyle=geo?"#1f7a55":"#2d5f86";x.beginPath();x.moveTo(k+(R0-4)*ca,k-(R0-4)*sa);x.lineTo(k+(R0-4-l)*ca,k-(R0-4-l)*sa);x.lineWidth=a%10===0?4:2;x.stroke();
      if(a%10===0&&a>0&&a<180){[[a,R0-(geo?98:112),"#b5331b"],[180-a,R0-(geo?62:68),"#33506a"]].forEach(function(q){x.save();x.translate(k+q[1]*ca,k-q[1]*sa);x.rotate((90-a)*D);x.fillStyle=q[2];x.font="bold "+(geo?25:30)+"px sans-serif";x.fillText(q[0],0,0);x.restore()})}}
    protTex=new T.CanvasTexture(c);protTex.anisotropy=4;protTex.encoding=T.sRGBEncoding}
  var w=O.prot==="geo"?5.6:4.6,g=new T.PlaneGeometry(w,w);g.rotateX(-Math.PI/2);var q=new T.Mesh(g,new T.MeshBasicMaterial({map:protTex,transparent:true,depthWrite:false}));q.position.y=.045;q.renderOrder=1;if(flip)q.rotation.y=Math.PI;grp.add(q)
}
/* whole numbers that still add up to t */
function roundSum(a,t){var f=a.map(Math.floor),d=t-f.reduce(function(x,y){return x+y},0);a.map(function(v,i){return[v-f[i],i]}).sort(function(x,y){return y[0]-x[0]}).slice(0,d).forEach(function(q){f[q[1]]++});return f}
function near(a,list,w){for(var i=0;i<list.length;i++)if(Math.abs(a-list[i])<=w)return list[i];return a}
/* angle from the drag, without a jump at 0/360 */
function turn(prev,a,mn,mx,snap){a=Math.round(a);if(mx-mn>=359){if(prev>270&&a<90)a=mx;else if(prev<90&&a>270)a=mn}else if(a>mx||a<mn){a=(a>mx&&a<(mx+mn+360)/2)?mx:mn}return clamp(snap?near(a,snap,2):a,mn,mx)}
var SP=[0,90,180,270,360];

function rnd(a,b,s){s=s||1;return a+s*Math.floor(Math.random()*((b-a)/s+1))}
function q3(a){return V(a[0],.12,a[1])}
function xz(p){return{x:p[0],z:p[1]}}
function ln(a,b,c,r){rod(q3(a),q3(b),r||.035,c||0x33443a,{ns:1})}
function A3(v,p,q,ref){var a=ang(xz(p),xz(v)),d=(ang(xz(q),xz(v))-a+360)%360;if((d>180)!==!!ref){a=ang(xz(q),xz(v));d=360-d}return{a:a,d:d}}

function mk(v,p,q,col,txt,o){o=o||{};var w=A3(v,p,q,o.ref),r=o.r||.6,L=o.l||r+(w.d<30?.75:w.d<60?.45:.32);sector(V(v[0],o.y||.11,v[1]),r,w.a,w.a+w.d,col,{round:o.round||txt==="?"});if(txt)lab(P(w.a+w.d/2,L,.2,V(v[0],0,v[1])),txt,o.c||(col===RED?"r":col===BLU?"b":col===YEL?"y":col===GRN?"g":""));return w.d}
function bary(p,a,b,c){function k(u,v,w){return(v[0]-u[0])*(w[1]-u[1])-(v[1]-u[1])*(w[0]-u[0])}var t=k(a,b,c);return Math.min(k(p,b,c)/t,k(p,c,a)/t,k(p,a,b)/t)}
function tri3(a,b,c){return Math.min(A3(a,b,c).d,A3(b,c,a).d,A3(c,a,b).d)}
function cross(a,b,c,d){var x=b[0]-a[0],y=b[1]-a[1],u=d[0]-c[0],v=d[1]-c[1],k=x*v-y*u;if(Math.abs(k)<.01)return null;var t=((c[0]-a[0])*v-(c[1]-a[1])*u)/k,s=((c[0]-a[0])*y-(c[1]-a[1])*x)/k;return t>.1&&t<.9&&s>.1&&s<.9?[a[0]+x*t,a[1]+y*t]:null}
function mv(k,i,ok){return function(w){var c=S[k].map(function(v){return v.slice()});c[i]=[clamp(w.x,-3,3),clamp(w.z,-2.7,2.5)];if(ok(c))set(k,c)}}
function angles(p){var n=p.length;return p.map(function(v,i){var b=p[(i+1)%n],a=p[(i+n-1)%n],x=ang({x:b[0],z:b[1]},{x:v[0],z:v[1]}),y=ang({x:a[0],z:a[1]},{x:v[0],z:v[1]});return{a0:x,in:(y-x+360)%360}})}
function spread(p){var n=p.length,s=0;for(var i=0;i<n;i++){if(Math.hypot(p[i][0]-p[(i+1)%n][0],p[i][1]-p[(i+1)%n][1])<.9)return false}angles(p).forEach(function(a){s+=a.in});return Math.abs(s-(n-2)*180)<1}
function okB(p){return bary(p[3],p[0],p[1],p[2])>.1&&A3(p[3],p[1],p[2]).d<165&&A3(p[1],p[0],p[3]).d>10&&A3(p[2],p[0],p[3]).d>10&&A3(p[0],p[1],p[2]).d>15}
function okC(p){var O=cross(p[0],p[3],p[1],p[2]);return!!O&&tri3(p[0],p[1],O)>17&&tri3(p[2],p[3],O)>17}
function okS(p){for(var i=0;i<5;i++){if(!cross(p[i],p[(i+2)%5],p[(i+1)%5],p[(i+4)%5]))return false}var t=0;p.forEach(function(v,i){var d=A3(v,p[(i+2)%5],p[(i+3)%5]).d;t+=d<14?999:d});return Math.abs(t-180)<1}
/* ---------- scenes: numbers and pictures only. Every word comes from window.A3 (inc/angle3d/{country}.json) ---------- */
var VW={az:0,el:66,d:9},EQ=1.6*Math.sqrt(3);
function XU(more,hl,rand){return(more||[]).concat([{t:"btns",i:(rand?[[U.next,null,function(){var o=rand();tws=[];for(var k in o)S[k]=o[k];S.an=0;refresh()}]]:[]).concat(hl?[[U.hint,null,function(){set("hl",S.hl?0:1)},0,"hl"]]:[]).concat([[U.ans,null,function(){set("an",S.an?0:1)},1,"an"]])}])}
function UN(s,v){return s.an?F(v)+"°":"?"}
function BG(s,v){return s.an?"? = "+F(v)+"°":U.ask}
function MS(s,a){return s.an?m.apply(null,["a"].concat(a||[])):s.hl?m("h"):m("q")}
function sum(d){return d.map(function(x){return x+"°"}).join(" + ")}
function seg(k,ids,o){o=o||{};return{t:"seg",k:k,re:o.re,set:o.set,tw:o.tw,label:o.label,i:ids.map(function(v){return[v,m(k+v)]})}}
var SC={
/* fold a sheet twice: a right angle */
fold2:{s0:{t:0},view:{az:-18,el:48,d:9.6},
 ui:function(){return[{t:"slider",k:"t",label:m("fold"),min:0,max:2,step:.01},{t:"btns",i:[[m("b0"),{t:0}],[m("b1"),{t:1}],[m("b2"),{t:2}]]}]},
 draw:function(s){
  var f1=clamp(s.t,0,1)*180*D,f2=clamp(s.t-1,0,1)*180*D;
  function fold(p,back,right){var x=p.x,y=p.y,z=p.z;
    if(back){var z0=-z,yy=y;y=z0*Math.sin(f1)+yy*Math.cos(f1)+.03*(1-Math.cos(f1))/2;z=-z0*Math.cos(f1)+yy*Math.sin(f1)}
    if(right){var x0=x,y0=y;x=x0*Math.cos(f2)-y0*Math.sin(f2);y=x0*Math.sin(f2)+y0*Math.cos(f2)+.075*(1-Math.cos(f2))/2}
    return V(x,y+.06,z)}
  for(var b=0;b<2;b++)for(var r=0;r<2;r++){var sx=r?1:-1,sz=b?-1:1,v=[],prev=null;
    for(var i=0;i<=18;i++){var a=i*5*D,rr=2.25+.22*Math.sin(a*3+b*2+r*1.3)*Math.sin(a*2),p=fold(V(sx*rr*Math.cos(a),0,sz*rr*Math.sin(a)),b,r),o=fold(V(0,0,0),b,r);if(prev)v.push(o.x,o.y,o.z,prev.x,prev.y,prev.z,p.x,p.y,p.z);prev=p}
    var g=new T.BufferGeometry();g.setAttribute("position",new T.Float32BufferAttribute(v,3));g.computeVertexNormals();put(g,mat([0xfff1cf,0xffe3b0,0xfbe7bd,0xffeecb][b*2+r]))}
  if(s.t<.02)[[0,90],[90,180],[180,270],[270,360]].forEach(function(q,i){sector(V(0,.075,0),.8,q[0],q[1],[RED,BLU,YEL,GRN][i])});
  else if(s.t>1.98)sector(V(0,.18,0),.95,180,270,RED);
  return s.t>1.98?{b:m("t2"),m:m("m2")}:s.t<.02?{b:m("t0"),m:m("m0")}:{b:m("t1"),m:m("m1")}}},
/* corners of a box */
box:{s0:{v:6,cube:0},view:{az:-32,el:28,d:9.4,ty:1},
 ui:function(){return[seg("cube",[0,1]),{t:"btns",i:[[U.front,null,function(){look(0,2)}],[U.side,null,function(){look(90,2)}],[U.top,null,function(){look(0,90)}]]}]},
 draw:function(s){var w=s.cube?1.15:1.7,h=s.cube?2.3:1.7,d=1.15,y0=.03,C=[],i;
  for(i=0;i<8;i++)C.push(V(i&1?w:-w,i&2?h+y0:y0,i&4?d:-d));
  var g=new T.Mesh(new T.BoxGeometry(w*2,h,d*2),mat(0x9fd3b6,{a:.34}));g.position.set(0,h/2+y0,0);grp.add(g);
  for(i=0;i<8;i++)[1,2,4].forEach(function(b){if(!(i&b))rod(C[i],C[i|b],.035,0x2f6b4a)});
  C.forEach(function(c,i){var on=i===s.v;handle(c,null,{r:on?.17:.13,c:on?OR:0xffffff,tap:function(){touch();set("v",i)}})});
  var c=C[s.v],X=V(s.v&1?-1:1,0,0),Y=V(0,s.v&2?-1:1,0),Z=V(0,0,s.v&4?-1:1);sector(c,.95,0,90,RED,{u:X,v:Y});sector(c,.95,0,90,BLU,{u:Y,v:Z});sector(c,.95,0,90,YEL,{u:X,v:Z});
  return{b:m("t"),m:m("m")}}},
/* whole-number turns, clockwise */
turns:{s0:{q:90,d:0},view:{az:0,el:58,d:9},
 ui:function(){return[{t:"btns",i:[1,2,3,4].map(function(k){return[m("b"+k),{q:90*k}]}).concat([[m("b0"),{q:0}]])},seg("d",[0,1])]},
 tap:function(p){var a=(90-ang(p)+360)%360;if(S.d)a=(360-a)%360;tw("q",near(Math.round(a/90)*90,[0,90,180,270,360],1))},
 draw:function(s){var q=s.q,sg=s.d?1:-1,h=90+sg*q;put(new T.CylinderGeometry(2.7,2.7,.06,64),mat(0xffffff)).position.y=.03;
  [0,90,180,270].forEach(function(a){bar(P(a,2.25,.08),P(a,2.6,.08),.09,.03,0x33443a,{ns:1})});
  if(q>1){var a0=sg<0?h:90,a1=sg<0?90:h,k=Math.floor(q/90+.001);for(var i=0;i<4;i++){var f=Math.min(90,q-i*90);if(f<=.5)break;var x=90+sg*(i*90+f),y=90+sg*i*90;sector(V(0,.075,0),2.1,Math.min(x,y),Math.max(x,y),[RED,BLU,YEL,GRN][i],{round:1})}}
  var c=Math.cos((h-90)*D),n=Math.sin((h-90)*D),pt=[[-.17,.55],[.17,.55],[.17,-1.1],[.45,-1.1],[0,-1.9],[-.45,-1.1],[-.17,-1.1]].map(function(v){return[v[0]*c+v[1]*n,-v[0]*n+v[1]*c]});poly(pt,.12,.2,OR);ball(V(0,.42,0),.2,0x7a5a34);
  handle(P(h,2.05,.3),function(p){var a=(90-ang(p)+360)%360;if(s.d)a=(360-a)%360;set("q",turn(s.q,a,0,360,SP))},{r:.18});
  var r=Math.round(s.q);return{b:r%90===0?m("t"+r/90):m("t"),m:r%90===0?m("m"+r/90):m("m")}}},
/* isosceles triangle, folded */
iso:{s0:{h:3.6,t:0},view:{az:-14,el:56,d:9.2},
 ui:function(){return[{t:"slider",k:"t",label:m("fold"),min:0,max:1,step:.01},{t:"btns",i:[[m("b1"),{t:1}],[m("b0"),{t:0}],[m("b2"),{h:EQ,t:0}],[m("b3"),{h:3.6,t:0}]]}]},
 draw:function(s){var B=1.6,z1=1.6,z0=z1-s.h,f=s.t*180*D,eq=Math.abs(s.h-EQ)<.02,ba=Math.atan2(s.h,B)/D,y=.07,d=roundSum([ba,ba,180-2*ba],180);if(d[0]!==d[1]){d[0]=d[1]=Math.round(ba);d[2]=180-2*d[0]}
  function fo(p){return V(p.x*Math.cos(f)-(p.y-y)*Math.sin(f),y+p.x*Math.sin(f)+(p.y-y)*Math.cos(f)+.05*(1-Math.cos(f))/2,p.z)}
  function half(fn,sg,c){var a=fn(V(0,y,z0)),b=fn(V(0,y,z1)),q=fn(V(sg*B,y,z1)),g=new T.BufferGeometry();g.setAttribute("position",new T.Float32BufferAttribute([a.x,a.y,a.z,b.x,b.y,b.z,q.x,q.y,q.z],3));g.computeVertexNormals();put(g,mat(c));rod(a,q,.028,0x8a7440);rod(b,q,.028,0x8a7440)}
  half(function(p){return p},-1,0xffeec6);half(fo,1,0xffe0a6);sector(V(-B,y+.012,z1),.72,0,ba,RED);sector(V(B,y+.012,z1),.72,180-ba,180,RED,{map:fo});if(s.t>.5)sector(V(B,y-.03,z1),.72,180-ba,180,RED,{map:fo});
  if(s.t<.02){sector(V(0,y+.012,z0),.72,270-(90-ba),270+(90-ba),eq?RED:BLU);rod(V(0,y+.01,z0),V(0,y+.01,z1),.012,0xb59a63,{ns:1});
   lab(P(ba/2,1.2,y,V(-B,0,z1)),d[0]+"°","r");lab(P(180-ba/2,1.2,y,V(B,0,z1)),d[1]+"°","r");lab(V(0,y,z0+1.25),d[2]+"°",eq?"r":"b");
   handle(V(0,y+.05,z0),function(p){var h=clamp(z1-p.z,1.2,4.2);if(Math.abs(h-EQ)<.09)h=EQ;set("h",h)})}
  return s.t>.98?{b:m("t1"),m:m("m1")}:eq?{b:m("t2"),m:m("m2")}:{b:m("t0"),m:m("m0",d[0],d[2])}}},
/* one angle, 0 to 360 degrees */
open:{s0:{a:60,pro:1,L:2.75},view:{az:0,el:58,d:9.4},
 ui:function(){return[{t:"slider",k:"a",label:U.angle,min:0,max:360,step:1,pm:1},{t:"btns",i:[30,45,60,90,120,180,270,360].map(function(a){return[a+"°",{a:a}]})},{t:"tog",k:"pro",label:m("pro")},{t:"seg",k:"L",i:[[2.75,m("long")],[1.7,m("short")]]}]},
 tap:function(p){if(Math.hypot(p.x,p.z)>.5)tw("a",Math.round(ang(p)))},
 draw:function(s){var a=Math.round(s.a);if(s.pro)protractor(a>180);arm(0,s.L);var q=arm(a,s.L,{c:0xe7b877});ball(V(0,.2,0),.17,0x7a5a34);
  if(a>0)sector(V(0,.07,0),.95,0,a,a>180?BLU:RED);lab(P(a<25?a+16:a/2,a<25?1.7:1.32,.25),a+"°","n");
  handle(V(q.x,.22,q.z),function(p){set("a",turn(s.a,ang(p),0,360,SP))},{r:.23});
  var k=a===0?"0":a<90?"1":a===90?"2":a<180?"3":a===180?"4":a<360?"5":"6";
  return{b:a+"° · "+m("k"+k),m:m("m"+k,a,a<90?90-a:a<180?a-90:a-180,360-a)}}},
/* things around us */
real:{s0:{o:"door",a:60,h:3},view:{az:56,el:44,d:9,ty:.8},vw:function(o){return{door:[56,44,9,.8],clock:[0,64,8,0],scissors:[0,62,8,0],laptop:[30,26,10,1.1],ramp:[-18,26,9,.7],ladder:[-24,16,9.6,1.5]}[o]},
 ui:function(s){var R0={door:[0,180,[30,60,90,180]],scissors:[0,100,[20,45,60,90]],laptop:[0,180,[45,90,120,180]],ramp:[0,60,O.ramp],ladder:[40,88,[60,75,85]]}[s.o];
  return[{t:"seg",k:"o",re:1,set:function(v){return{a:{door:60,scissors:45,laptop:110,ramp:30,ladder:60,clock:0}[v]}},i:O.real.map(function(v){return[v,m(v)]})}].concat(s.o==="clock"?[{t:"slider",k:"h",label:m("hour"),min:1,max:12,step:1,pm:1},{t:"btns",i:[1,2,3,4,6,9].map(function(h){return[m("oc",h),{h:h}]})}]:[{t:"slider",k:"a",label:U.angle,min:R0[0],max:R0[1],step:1,pm:1},{t:"btns",i:R0[2].map(function(a){return[a+"°",{a:a}]})}])},
 draw:function(s){var a=Math.round(s.a),q,vz=V(0,0,1),up=V(0,1,0);
  if(s.o==="door"){var H=2.5,W=1.9;box(1.3,H+.35,.16,0xe9e2d2,V(-.75,(H+.35)/2,0));box(1,H+.35,.16,0xe9e2d2,V(W+.5,(H+.35)/2,0));box(W,.35,.16,0xe9e2d2,V(W/2,H+.17,0));
   var d=function(r,y){return V(r*Math.cos(a*D),y,.1+r*Math.sin(a*D))},x=put(new T.BoxGeometry(W,H,.1),mat(0xc98f56));x.position.copy(d(W/2,H/2+.02));x.rotation.y=-a*D;
   if(a>0)sector(V(0,.05,.1),1.15,0,a,RED,{v:vz});rod(V(0,.05,.1),V(W,.05,.1),.03,0x7a5a34);lab(V(.72*Math.cos(a/2*D),.1,.1+.72*Math.sin(a/2*D)),a+"°","n");
   handle(d(W+.1,1.15),function(p){set("a",turn(s.a,(Math.atan2(p.z-.1,p.x)/D+360)%360,0,180,SP))},{pl:"y",r:.2});return{b:a+"°",m:m(a===90?"door90":"doorm")}}
  if(s.o==="clock"){var h=s.h,k=h%12*30;put(new T.CylinderGeometry(2.45,2.45,.2,64),mat(0x2f6b4a)).position.y=.1;put(new T.CylinderGeometry(2.28,2.28,.05,64),mat(0xffffff)).position.y=.215;
   for(var i=1;i<=12;i++){bar(P(90-i*30,2.05,.25),P(90-i*30,2.22,.25),.06,.03,0x33443a,{ns:1});lab(P(90-i*30,1.78,.25),""+i,"c")}
   if(k)sector(V(0,.255,0),.95,90-k,90,k>180?BLU:RED);bar(V(0,.33,0),P(90,1.55,.33),.09,.06,0x222222);q=P(90-k,1.2,.38);bar(V(0,.38,0),q,.15,.06,0x222222);ball(V(0,.4,0),.12,0x222222);
   if(k)lab(P(90-k/2,k<40?1.36:.62,.4),k+"°","n");handle(q,function(p){var g=Math.round(((90-ang(p)+720)%360)/30)%12;set("h",g||12)});
   return{b:m("oc",h)+" · "+k+"°",m:k===0?m("clock0"):k>180?m("clock2",h,k,360-k):m("clockm",h,k)}}
  if(s.o==="scissors"){var hf=a/2;[1,-1].forEach(function(g){var A=g*hf,y=g>0?.34:.22;function L(x,z){var r=A*D;return[x*Math.cos(r)+z*Math.sin(r),-x*Math.sin(r)+z*Math.cos(r)]}
     poly([L(-.3,-.12),L(-.3,.12),L(2.5,g>0?0:.06),L(2.5,g>0?-.06:0)],y,.08,0xb9c4cc,{metal:.35});bar(P(A+180,.1,y+.04),P(A+180,1.35,y+.04),.2,.1,g>0?0xe4573d:0xcf4630);
     var t=put(new T.TorusGeometry(.42,.11,12,32),mat(g>0?0xe4573d:0xcf4630));t.rotation.x=Math.PI/2;t.position.copy(P(A+180,1.72,y+.04))});
   put(new T.CylinderGeometry(.11,.11,.4,20),mat(0x5c666d)).position.y=.32;if(a>0){sector(V(0,.45,0),.95,-hf,hf,RED,{round:1});sector(V(0,.45,0),.8,180-hf,180+hf,RED,{round:1})}
   lab(V(1.4,.5,0),a+"°","n");if(a>14)lab(V(-1.15,.5,0),a+"°","n");handle(P(hf,2.45,.42),function(p){var g=ang(p);if(g>180)g=0;set("a",clamp(Math.round(g*2),0,100))});return{b:a+"°",m:m("scissorsm",a)}}
  if(s.o==="laptop"){box(2.5,.12,3.1,0xc3cbd1,V(1.25,.1,0));for(var r=0;r<4;r++)for(var e=0;e<9;e++)box(.24,.03,.25,0x4b565e,V(.45+r*.31,.175,-1.2+e*.3),{ns:1});
   var o0=V(0,.17,0),dir=V(Math.cos(a*D),Math.sin(a*D),0),nn=V(-Math.sin(a*D),Math.cos(a*D),0),sc=put(new T.BoxGeometry(2.4,.09,3.1),mat(0xaab4bb));sc.position.copy(o0).addScaledVector(dir,1.2).addScaledVector(nn,.05);sc.rotation.z=a*D;
   var g=put(new T.BoxGeometry(2.1,.02,2.8),mat(0x2f7fd1),{ns:1});g.position.copy(o0).addScaledVector(dir,1.22).addScaledVector(nn,-.005);g.rotation.z=a*D;if(a>0)sector(V(0,.17,1.6),.95,0,a,RED,{v:up});
   lab(V(1.35*Math.cos(a/2*D),.17+1.35*Math.sin(a/2*D),1.6),a+"°","n");handle(V(2.4*dir.x,.17+2.4*dir.y,1.6),function(p){set("a",turn(s.a,(Math.atan2(p.y-.17,p.x)/D+360)%360,0,180,SP))},{pl:"z1.6"});return{b:a+"°",m:m("laptopm")}}
  if(s.o==="ladder"){box(.3,4.4,3,0xd9b8a0,V(1.75,2.2,0));var Ls=3.9,wx=1.58,fx=wx-Ls*Math.cos(a*D),ty=Ls*Math.sin(a*D);[-.4,.4].forEach(function(z){rod(V(fx,.04,z),V(wx,ty,z),.06,0xb97a34)});for(i=1;i<10;i++){var u=i/10;rod(V(fx+(wx-fx)*u,ty*u,-.4),V(fx+(wx-fx)*u,ty*u,.4),.04,0xd9a86c)}
   sector(V(fx,.04,.47),1.1,0,a,RED,{v:up});rod(V(fx,.04,.47),V(wx,.04,.47),.025,0x33443a);lab(V(fx+.62*Math.cos(a/2*D),.62*Math.sin(a/2*D),.5),a+"°","n");
   handle(V(fx,.12,.47),function(p){set("a",clamp(near(Math.round(Math.acos(clamp((wx-p.x)/Ls,0,1))/D),[75],1),40,88))},{r:.18});return{b:a+"°",m:m(a>=73&&a<=77?"ladderok":a<73?"ladderlow":"ladderhigh")}}
  var L=3.6,x0=-1.9,ex=x0+L*Math.cos(a*D),ey=.05+L*Math.sin(a*D),sh=new T.Shape();sh.moveTo(x0,.04);sh.lineTo(ex,.04);sh.lineTo(ex,ey+.02);sh.closePath();
  if(a>0){var gg=new T.ExtrudeGeometry(sh,{depth:1.8,bevelEnabled:false});gg.translate(0,0,-.9);put(gg,mat(0x9ccfb1))}else box(L,.04,1.8,0x9ccfb1,V(x0+L/2,.04,0));
  var cg=V(x0+1.9*Math.cos(a*D),.05+1.9*Math.sin(a*D),0),u2=V(-Math.sin(a*D),Math.cos(a*D),0),al=V(Math.cos(a*D),Math.sin(a*D),0);function pc(x,y,z){return cg.clone().addScaledVector(al,x).addScaledVector(u2,y).add(V(0,0,z))}
  var b1=put(new T.BoxGeometry(1,.28,.6),mat(RED));b1.position.copy(pc(0,.33,0));b1.rotation.z=a*D;b1=put(new T.BoxGeometry(.55,.24,.52),mat(0xffffff));b1.position.copy(pc(.02,.58,0));b1.rotation.z=a*D;
  [[-.3,-.32],[.3,-.32],[-.3,.32],[.3,.32]].forEach(function(w){var t=put(new T.CylinderGeometry(.15,.15,.1,20),mat(0x222222));t.rotation.x=Math.PI/2;t.position.copy(pc(w[0],.15,w[1]))});
  if(a>0)sector(V(x0,.05,.93),1.25,0,a,RED,{v:up});rod(V(x0,.05,.93),V(x0+L,.05,.93),.025,0x33443a);lab(V(x0+1.7*Math.cos(a/2*D),.05+1.7*Math.sin(a/2*D)+(a<12?-.32:0),.95),a+"°","n");
  handle(V(ex,ey,.93),function(p){set("a",turn(s.a,(Math.atan2(p.y-.05,p.x-x0)/D+360)%360,0,60))},{pl:"z.93"});return{b:a+"°",m:m(a<=O.ramp[0]?"ramp0":a<25?"ramp1":a<=40?"ramp2":"ramp3",a)}}},
/* fraction of a circle */
frac:{s0:{n:8,k:1},view:{az:0,el:56,d:9},
 ui:function(s){return[{t:"seg",k:"n",re:1,set:function(v){return{k:1}},label:m("cut"),i:(O.frac||[2,3,4,6,8,10,12]).map(function(n){return[n,""+n]})},{t:"slider",k:"k",label:m("take"),min:1,max:s.n,step:1,pm:1}]},
 draw:function(s){var n=s.n,k=Math.round(s.k),c=360/n;put(new T.CylinderGeometry(2.75,2.75,.06,64),mat(0xffffff)).position.y=.03;
  for(var i=0;i<n;i++){var on=i<k,q=P(i*c+c/2,on?.32:0),pts=[[q.x,q.z]],top=[[q.x,q.z]];for(var j=0;j<=16;j++){var e=P(i*c+c*j/16,2.3);pts.push([e.x+q.x,e.z+q.z]);e=P(i*c+c*j/16,2.02);top.push([e.x+q.x,e.z+q.z])}
   poly(pts,.07+(on?.05:0),.16,0xd9964e);poly(top,.235+(on?.05:0),.02,on?0xf6c342:0xf3dcb2);
   if(on)sector(V(q.x,.32,q.z),.8,i*c,(i+1)*c,RED,{round:n!==4});if(n>1){var u=P(i*c,2.3);rod(V(q.x,.3,q.z),V(u.x+q.x,.3,u.z+q.z),.015,0x8a5a1c,{ns:1})}}
  lab(P(k*c/2,1.35,.4),c*k+"°","n");handle(P(k*c,2.62,.3),function(p){var a=ang(p),g=Math.round(a/c);if(g===0&&s.k>n/2)g=n;set("k",clamp(g,1,n))},{r:.18});
  return{b:k+"/"+n+" = "+c*k+"°",m:k===n?m("m1"):m("m",n,c,k,c*k)}}},
/* adding angles that share a side */
add:{s0:{an:0,t:110,a:45},view:{az:0,el:62,d:9},
 ui:function(){return XU([],0,function(){var t=rnd(70,170);return{t:t,a:rnd(20,t-20)}})},
 draw:function(s){var a=Math.round(s.a),t=Math.round(s.t);arm(0,2.7);var q=arm(a,2.7,{c:0xcfa06a}),r=arm(t,2.7,{c:0xe7b877});ball(V(0,.2,0),.17,0x7a5a34);
  sector(V(0,.07,0),.95,0,a,RED,{round:1});sector(V(0,.07,0),.95,a,t,YEL,{round:1});sector(V(0,.05,0),1.75,0,t,BLU,{a:.22,round:1});lab(P(a/2,1.35,.2),a+"°","r");lab(P((a+t)/2,1.35,.2),UN(s,t-a),"n");lab(P(t*.5,2.15,.2),t+"°","b");
  handle(V(q.x,.22,q.z),function(p){set("a",turn(s.a,ang(p),15,t-15))},{r:.18});handle(V(r.x,.22,r.z),function(p){set("t",turn(s.t,ang(p),a+15,180,[90,180]))},{r:.18});
  return{b:BG(s,t-a),m:s.an?m("a",t,a,t-a):m("q",t,a)}}},
/* angle pairs, point, line */
pairs:{s0:{an:0,w:1,a:35,b:120},view:{az:0,el:64,d:9},
 ui:function(){return XU([seg("w",O.pairs,{set:function(v){return{an:0,a:v===1?35:v===4?110:55}}})],0,function(){return S.w===4?{a:rnd(70,140),b:rnd(70,140)}:{a:rnd(15,S.w===1?75:165)}})},
 draw:function(s){var w=s.w,a=Math.round(s.a),b=Math.round(s.b),q,X;
  if(w===4){X=360-a-b;[0,a,a+b].forEach(function(t,i){q=arm(t,2.6,{c:[WOOD,0xe7b877,0xcfa06a][i]});if(i)handle(V(q.x,.22,q.z),function(p){if(i===1)set("a",turn(s.a,ang(p),30,160));else set("b",clamp(Math.round((ang(p)-a+360)%360),30,Math.min(170,330-a)))},{r:.18})});
   sector(V(0,.07,0),.9,0,a,RED,{round:1});sector(V(0,.07,0),.9,a,a+b,BLU,{round:1});sector(V(0,.07,0),.9,a+b,360,YEL,{round:1});lab(P(a/2,1.3,.2),a+"°","r");lab(P(a+b/2,1.3,.2),b+"°","b");lab(P((a+b+360)/2,1.3,.2),UN(s,X),"n");ball(V(0,.2,0),.17,0x7a5a34);return{b:BG(s,X),m:s.an?m("a4",a,b,X):m("q4")}}
  if(w===3){X=a;arm(0,2.7);arm(180,2.7);q=arm(a,2.7,{c:0xe7b877});arm(a+180,2.7,{c:0xe7b877});sector(V(0,.28,0),.8,0,a,RED,{round:1});sector(V(0,.28,0),.8,180,180+a,YEL,{round:1});sector(V(0,.27,0),.6,a,180,BLU,{a:.3,round:1});sector(V(0,.27,0),.6,180+a,360,BLU,{a:.3,round:1});
   lab(P(a/2,1.25,.3),a+"°","r");lab(P(180+a/2,1.25,.3),UN(s,X),"n");if(s.an){lab(P(90+a/2,1.05,.3),180-a+"°","b");lab(P(270+a/2,1.05,.3),180-a+"°","b")}}
  else{var t=w===1?90:180;X=t-a;arm(0,2.7);arm(t,2.7);q=arm(a,2.7,{c:0xe7b877});ball(V(0,.2,0),.17,0x7a5a34);sector(V(0,.07,0),.95,0,a,RED,{round:1});sector(V(0,.07,0),.95,a,t,YEL,{round:1});if(w===1)sector(V(0,.05,0),.6,0,90,GRN,{a:.35});lab(P(a/2,1.4,.2),a+"°","r");lab(P((a+t)/2,1.4,.2),UN(s,X),"n")}
  handle(V(q.x,.22,q.z),function(p){set("a",turn(s.a,ang(p),10,w===1?80:170,w===1?[45]:[90]))});return{b:BG(s,X),m:s.an?m("a"+w,a,X,180-a):m("q"+w)}}},
/* set squares */
setsq:{jump:1,s0:{p:45,q:30,op:1,gap:0},view:{az:0,el:64,d:8.9},
 ui:function(){function j(p,q,op){return{p:p,q:q,op:op,gap:0}}return[{t:"btns",anim:"gap",i:[["75°",j(45,30,1)],["105°",j(45,60,1)],["120°",j(90,30,1)],["135°",j(45,90,1)],["150°",j(90,60,1)],["15°",j(45,30,-1)]]},{t:"seg",k:"p",label:m("g"),i:[[45,"45°"],[90,"90°"]]},{t:"seg",k:"q",label:m("b"),i:[[30,"30°"],[60,"60°"],[90,"90°"]]},{t:"seg",k:"op",i:[[1,m("side")],[-1,m("over")]]}]},
 draw:function(s){
  function sq(at,rot,flip,A,y,col,off){var o=A.filter(function(v,i){return i!==A.indexOf(at)}),k=A[0]===45?2.83:3.27,b=o[0],c=o[1];if(flip){b=o[1];c=o[0]}
   var q=[k*Math.sin(c*D),k*Math.sin(b*D)],p1=P(rot,q[0]),p2=P(rot+at,q[1]),sh=shp([[off.x,off.z],[p1.x+off.x,p1.z+off.z],[p2.x+off.x,p2.z+off.z]]),a1=q[1],a2=q[0],a3=p1.distanceTo(p2),sm=a1+a2+a3,ix=(a1*p1.x+a2*p2.x)/sm,iz=(a1*p1.z+a2*p2.z)/sm,h=new T.Path();h.absarc(ix+off.x,-(iz+off.z),.24,0,Math.PI*2,true);sh.holes.push(h);sh.isShape=true;poly(sh,y,.07,col,{a:.72});
   [[V(0,0,0),p1],[p1,p2],[p2,V(0,0,0)]].forEach(function(e){rod(e[0].clone().add(off).setY(y+.07),e[1].clone().add(off).setY(y+.07),.018,new T.Color(col).multiplyScalar(.55),{ns:1})})}
  var A=[45,45,90],B=[30,60,90],p=s.p,q=s.q,g=s.gap,f=V(s.op>0&&p+q>100?.55:-1,0,1.2);
  if(s.op>0){sq(p,0,false,A,.05,0x3fa873,f);sq(q,p,q!==90,B,.05,0x4b93dd,P(p+q/2,g*1.8).add(f));if(g<.02){sector(V(f.x,.135,f.z),.75,0,p,GRN);sector(V(f.x,.135,f.z),.75,p,p+q,BLU);lab(P(p/2,1.15,.2,f),p+"°","g");lab(P(p+q/2,1.15,.2,f),q+"°","b")}return{b:(p+q)+"°",m:p+q===180?m("m180"):m("add",p,q,p+q)}}
  var hi=Math.max(p,q),lo=Math.min(p,q);sq(p,0,false,A,.05,0x3fa873,f);sq(q,0,false,B,.13,0x4b93dd,P(p>q?q/2:p+30,g*1.8).add(f));if(g<.02&&hi>lo){sector(V(f.x,.215,f.z),1.25,lo,hi,RED);lab(P((lo+hi)/2,1.75,.25,f),(hi-lo)+"°","n")}
  return{b:(hi-lo)+"°",m:hi===lo?m("m0"):m("sub",hi,lo,hi-lo)}}},
/* two lines and a transversal */
parallel:{s0:{a:60,k:0,w:0},view:{az:0,el:60,d:9.6},
 ui:function(){return[seg("w",[0,1,2,3]),{t:"slider",k:"a",label:U.angle,min:35,max:145,step:1,pm:1},{t:"slider",k:"k",label:m("tilt"),min:-20,max:20,step:1},{t:"btns",i:[[m("b1"),{k:0}],["60°",{a:60}],["90°",{a:90}],["120°",{a:120}]]}]},
 draw:function(s){var a=Math.round(s.a),k=Math.round(s.k),Z=1.15,X=Z/Math.tan(a*D),c1=V(X,0,-Z),c2=V(-X,0,Z),y=.12,w=s.w;bar(V(-3.1,y,-Z),V(3.1,y,-Z),.13,.1,0x2f6b4a);bar(P(180+k,3.1-X,y,c2),P(k,3.1+X,y,c2),.13,.1,0x2f6b4a);bar(P(a+180,2.5,.2),P(a,2.5,.2),.13,.1,WOOD);
  /* w: 1 corresponding, 2 alternate, 3 co-interior */
  function four(c,b,top){var A=[[b,a,a-b],[a,180+b,180-a+b],[180+b,180+a,a-b],[180+a,360+b,180-a+b]],on=w===0?[0,1,2,3]:w===1?[0]:w===2?(top?[2]:[0]):(top?[3]:[0]);A.forEach(function(q,i){var hot=on.indexOf(i)>=0,col=w===3&&top?BLU:i%2?BLU:RED;sector(V(c.x,.27,c.z),hot&&w?.7:.52,q[0],q[1],col,{a:hot?.85:.16,round:1});if(hot&&(w||i<2))lab(P((q[0]+q[1])/2,w?1.12:.98,.3,c),q[2]+"°",col===RED?"r":"b")})}
  four(c1,0,1);four(c2,k,0);handle(P(a,2.5,.26),function(p){set("a",turn(s.a,ang(p),35,145,[90]))});
  return k?{b:m("t1"),m:m("m1",a,a-k)}:{b:w===3?(180-a)+"° + "+a+"° = 180°":w?a+"° = "+a+"°":a+"° · "+(180-a)+"°",m:m("w"+w+"m",a,180-a)}}},
/* tear off the corners */
tear:{s0:{n:3,t:0,p:[[-1.7,.35],[1.9,.35],[.5,-2.2]]},view:{az:0,el:64,d:8.8},
 ui:function(){return[seg("n",[3,4],{re:1,set:function(v){return{t:0,p:v===3?[[-1.7,.35],[1.9,.35],[.5,-2.2]]:[[-1.6,.2],[1.5,.4],[1.9,-1.7],[-.9,-2.3]]}}}),{t:"btns",i:[[m("b1"),{t:1}],[m("b0"),{t:0}]]},{t:"slider",k:"t",label:m("move"),min:0,max:1,step:.01}]},
 draw:function(s){var p=s.p,n=p.length,I=angles(p),tot=n===3?180:360,d=roundSum(I.map(function(x){return x.in}),tot),C=[RED,BLU,YEL,GRN],e=s.t*s.t*(3-2*s.t),body=[],dest=V(0,0,n===3?1.75:1.55),cum=0,R0=1e9;
  for(var i=0;i<n;i++)R0=Math.min(R0,Math.hypot(p[i][0]-p[(i+1)%n][0],p[i][1]-p[(i+1)%n][1]));R0=Math.min(1.1,R0*.45);if(e>0&&n===3)bar(V(-2,.05,dest.z+.09),V(2,.05,dest.z+.09),.05,.05,0x33443a,{ns:1});
  var pcs=I.map(function(q,i){var arc=[];for(var j=0;j<=10;j++){var w=q.a0+q.in*j/10,r=R0*(1+(j>0&&j<10?.07*Math.sin(j*2.6+i):0));arc.push([r*Math.cos(w*D),-r*Math.sin(w*D)])}for(j=10;j>=0;j--)body.push([p[i][0]+arc[j][0],p[i][1]+arc[j][1]]);return{a0:q.a0,A:q.in,arc:arc}});poly(body,.05,.05,PAP,{a:1-.72*e});
  pcs.forEach(function(q,i){var dr=((cum-q.a0)%360+540)%360-180,ro=dr*e,x=p[i][0]+(dest.x-p[i][0])*e,z=p[i][1]+(dest.z-p[i][1])*e,y=.05+Math.sin(Math.PI*e)*(.8+i*.25)+(e>0?.004*i:0),pts=[[0,0]].concat(q.arc).map(function(v){var c=Math.cos(ro*D),sn=Math.sin(ro*D);return[x+v[0]*c+v[1]*sn,z-v[0]*sn+v[1]*c]});
    poly(pts,y,.055,PAP);sector(V(x,y+.062,z),R0*.86,q.a0+ro,q.a0+ro+q.A,C[i],{round:1});var ma=q.a0+ro+q.A/2;lab(e<.02?P(ma+180,.48,y+.1,V(x,0,z)):P(ma,e>.98?R0*1.3:R0*.6,y+.1,V(x,0,z)),d[i]+"°",["r","b","y","g"][i]+" n");cum+=q.A;
    if(s.t<.01)handle(V(p[i][0],.14,p[i][1]),function(w){var c=S.p.map(function(v){return v.slice()});c[i]=[clamp(w.x,-2.7,2.7),clamp(w.z,-2.6,1.5)];if(angles(c).every(function(v){return v.in>18&&v.in<165})&&spread(c))set("p",c)},{r:.18})});
  return{b:sum(d)+" = "+tot+"°",m:m((s.t>.98?"m1":"m0")+n)}}},
/* regular polygons */
poly:{jump:1,s0:{n:6,x:0},view:{az:-12,el:54,d:9.4},
 ui:function(){return[{t:"slider",k:"n",label:m("sides"),min:3,max:12,step:1,pm:1},{t:"btns",i:[3,4,5,6,8,9,10,12].map(function(n){return[m("p"+n),{n:n}]})},{t:"btns",i:[[m("b1"),{x:1}],[m("b0"),{x:0}]]}]},
 draw:function(s){var n=Math.round(s.n),c=360/n,r=2.25,ex=s.x*.42,ap=360%n?"≈ ":"",o=-90-c/2;
  for(var i=0;i<n;i++){var a=o+i*c,q=P(a+c/2,ex),A=P(a,r),B=P(a+c,r);poly([[q.x,q.z],[A.x+q.x,A.z+q.z],[B.x+q.x,B.z+q.z]],.04,.3,[0x7cc7a0,0xa9dcbf,0x93d2b0][n%2&&i===n-1?2:i%2]);if(i===0){sector(V(q.x,.36,q.z),.8,a,a+c,RED,{round:n!==4});lab(P(a+c/2,n>8?1.35:1.12,.42,q),F1(c)+"°","r")}
   if(s.x>.5){sector(V(A.x+q.x,.36,A.z+q.z),.42,a+180-(180-c)/2,a+180,BLU);sector(V(B.x+q.x,.36,B.z+q.z),.42,a+c+180,a+c+180+(180-c)/2,BLU)}rod(V(A.x+q.x,.35,A.z+q.z),V(B.x+q.x,.35,B.z+q.z),.02,0x2f6b4a,{ns:1})}
  if(s.x<.02){var v=o+c*Math.ceil(n/2),W=P(v,r,.36);sector(W,.6,v+180-(180-c)/2,v+180+(180-c)/2,BLU);lab(P(v,r+.55,.4),F1(180-c)+"°","b")}return{b:m("p"+n),m:m("m",n,ap+F1(c),ap+F1(180-c),n-2,180*(n-2))}}},
/* outside angle of a triangle */
exttri:{s0:{an:0,hl:0,p:[[-.6,-2.1],[-2.4,1.3],[1,1.3]]},view:VW,
 ui:function(){return XU([],1,function(){var p;do{p=[[rnd(-22,10)/10,-rnd(8,22)/10],[-2.4,1.3],[1,1.3]]}while(tri3(p[0],p[1],p[2])<22);return{p:p}})},
 draw:function(s){var p=s.p,x=A3(p[2],p[0],[9,1.3]).d,X=Math.round(x),d=roundSum([A3(p[0],p[1],p[2]).d,A3(p[1],p[0],p[2]).d],X);poly([p[0],p[1],p[2]],.04,.05,PAP);ln(p[0],p[1]);ln(p[1],[3.1,1.3]);ln(p[2],p[0]);
  mk(p[0],p[1],p[2],RED,d[0]+"°",{r:.65});mk(p[1],p[0],p[2],BLU,d[1]+"°",{r:.65});if(s.hl){var u=[p[0][0]-p[1][0],p[0][1]-p[1][1]],l=Math.hypot(u[0],u[1]),e=[p[2][0]+u[0]/l*2.4,p[2][1]+u[1]/l*2.4];ln(p[2],e,OR,.03);mk(p[2],p[0],e,RED,"",{r:.62});mk(p[2],e,[9,1.3],BLU,"",{r:.62});lab(P(x/2,1.25,.2,V(p[2][0],0,p[2][1])),UN(s,X),"n")}else mk(p[2],p[0],[9,1.3],YEL,UN(s,X),{r:.62,c:"n"});
  handle(q3(p[0]),mv("p",0,function(c){return tri3(c[0],c[1],c[2])>18&&c[0][1]<.6}));return{b:BG(s,X),m:MS(s,[d[0],d[1],X])}}},
/* turning a shape onto itself */
sym:{s0:{f:"hei",a:40},view:{az:0,el:60,d:9.2},
 ui:function(){return[{t:"seg",k:"f",set:function(){return{a:0}},i:["hei","z","tri","sq","five","six"].map(function(f){return[f,m(f)]})},{t:"slider",k:"a",label:m("turn"),min:0,max:360,step:1,pm:1},{t:"btns",i:[["180°",{a:180}],["90°",{a:90}],[m("back"),{a:0}]]}]},
 tap:function(p){if(Math.hypot(p.x,p.z)>.5)tw("a",Math.round((ang(p)-hang(S.f)+360)%360))},
 draw:function(s){function reg(n,o){var r=[];for(var i=0;i<n;i++){var q=P(o+i*360/n,2.05);r.push([q.x,q.z])}return r}
  var Fg={hei:[[-2.1,1.05],[1.1,1.05],[2.1,-1.05],[-1.1,-1.05]],z:[[-1.6,-1.5],[1.6,-1.5],[1.6,-.8],[-.3,.8],[1.6,.8],[1.6,1.5],[-1.6,1.5],[-1.6,.8],[.3,-.8],[-1.6,-.8]],tri:reg(3,90),sq:reg(4,45),six:reg(6,90),five:reg(5,90)}[s.f],a=Math.round(s.a),per={hei:180,z:180,tri:120,sq:90,six:60,five:72}[s.f],ok=a%per===0,c=Math.cos(a*D),n=Math.sin(a*D),G=Fg.map(function(v){return[v[0]*c+v[1]*n,-v[0]*n+v[1]*c]}),h0=hang(s.f);
  Fg.forEach(function(v,i){var w=Fg[(i+1)%Fg.length];rod(V(v[0],.06,v[1]),V(w[0],.06,w[1]),.035,0x33443a,{ns:1})});poly(G,.08,.1,ok?0x5fc08c:0xf5b56b,{a:.72});ball(V(0,.22,0),.11,0x33443a);if(a>0)sector(V(0,.2,0),.75,h0,h0+a,a>180?BLU:RED,{round:1});lab(P(h0+a/2,a<30?1.45:1.1,.3),a+"°","n");
  var q=P(h0+a,2.75,.2);rod(P(h0+a,.1,.2),q,.03,OR);if(a>0)rod(P(h0,.1,.2),P(h0,2.3,.2),.015,0x33443a,{ns:1});handle(q,function(p){set("a",turn(s.a,(ang(p)-h0+360)%360,0,360,SP.concat([60,120,240,300,72,144,216,288])))});
  return{b:a+"°",m:a===180?m(180%per===0?"yes":"no"):ok&&a>0?m("fit",a,360/per,per):m("m",per,360/per)}}},
/* cross-sections of a cube */
section:{s0:{w:3,t:.33},view:{az:-32,el:26,d:9.6,ty:1.2},
 ui:function(){return[seg("w",[1,2,3],{set:function(v){return{t:v===3?.33:.5}}}),{t:"slider",k:"t",label:m("move"),min:0,max:1,step:.01}]},
 draw:function(s){var w=1.25,C=[],i,N=[null,V(0,1,0),V(1,1.1,0),V(1,1,1)][s.w].clone().normalize();for(i=0;i<8;i++)C.push(V(i&1?w:-w,i&2?w:-w,i&4?w:-w));var mx=Math.max.apply(null,C.map(function(c){return c.dot(N)})),of=mx*(.94-1.88*s.t),pt=[],ce=V(0,0,0),up=V(0,w+.03,0);
  if(s.w===3){if(Math.abs(s.t-.5)<.02)of=0;[1,-1].forEach(function(g){if(Math.abs(of/mx-g/3)<.035)of=g*mx*(1/3+1e-5)})}   // snap to the largest triangle and to the regular hexagon
  for(i=0;i<8;i++)[1,2,4].forEach(function(b){if(i&b)return;var A=C[i],B=C[i|b],da=A.dot(N)-of,db=B.dot(N)-of;if(da*db<=0&&da!==db)pt.push(A.clone().lerp(B,da/(da-db)))});pt.forEach(function(p){ce.addScaledVector(p,1/pt.length)});
  var u=pt[0].clone().sub(ce).normalize(),v=N.clone().cross(u);pt.sort(function(a,b){return Math.atan2(a.clone().sub(ce).dot(v),a.clone().sub(ce).dot(u))-Math.atan2(b.clone().sub(ce).dot(v),b.clone().sub(ce).dot(u))});pt=pt.filter(function(p,i){return p.distanceTo(pt[(i+1)%pt.length])>.02});
  var g=new T.Mesh(new T.BoxGeometry(2*w,2*w,2*w),mat(0x9fd3b6,{a:.24}));g.position.copy(up);grp.add(g);for(i=0;i<8;i++)[1,2,4].forEach(function(b){if(!(i&b))rod(C[i].clone().add(up),C[i|b].clone().add(up),.03,0x2f6b4a)});
  var tr=[],n=pt.length;pt.forEach(function(p,i){var a=p.clone().add(up),b=pt[(i+1)%n].clone().add(up),c=ce.clone().add(up);tr.push(c.x,c.y,c.z,a.x,a.y,a.z,b.x,b.y,b.z);rod(a,b,.045,OR)});tris(tr,0xffc25e,{a:.8,ro:1});
  pt.forEach(function(p,i){var a=pt[(i+n-1)%n].clone().sub(p).normalize(),b=pt[(i+1)%n].clone().sub(p),L=b.length();b.normalize();var th=a.angleTo(b)/D,v=b.clone().addScaledVector(a,-b.dot(a)).normalize();if(L>.35){[.02,-.02].forEach(function(o){sector(p.clone().add(up).addScaledVector(N,o),.34,0,th,RED,{u:a,v:v})})}});
  return{b:m("s"+(s.w===3?n:s.w)),m:m("m"+(s.w===3?n:s.w))}}},
/* right angle in a semicircle */
semi:{s0:{an:0,hl:0,c:70},view:VW,
 ui:function(){return XU([],1,function(){return{c:rnd(30,150,2)}})},
 draw:function(s){var r=2.4,z=.9,c=2*Math.round(s.c/2),q=function(t){return[r*Math.cos(t*D),z-r*Math.sin(t*D)]},A=q(180),B=q(0),Cc=q(c),M=[0,z],a=c/2,b=90-a;for(var i=0;i<60;i++)rod(q3(q(i*3)),q3(q(i*3+3)),.035,0x33443a,{ns:1});ln(A,B);
  if(s.hl){poly([M,Cc,A],.02,.04,0xffe7ae);poly([M,B,Cc],.02,.04,0xcfe9d8);ln(M,Cc,OR,.04);mk(Cc,A,M,RED,s.an?a+"°":"",{r:.6,y:.13});mk(Cc,M,B,BLU,s.an?b+"°":"",{r:.6,y:.13})}else{poly([A,B,Cc],.03,.04,PAP);mk(Cc,A,B,YEL,UN(s,90),{r:.62,c:"n",y:.13,round:!s.an})}
  ln(A,Cc);ln(B,Cc);mk(A,B,Cc,RED,a+"°",{r:.7});mk(B,A,Cc,BLU,b+"°",{r:.7});ball(q3(M),.08,0x33443a);handle(q3(Cc),function(w){var g=ang(w,xz(M));if(g>270)g=0;set("c",clamp(2*Math.round(g/2),20,160))});return{b:BG(s,90),m:MS(s,[a,b])}}},
/* angle at the centre */
centre:{s0:{an:0,hl:0,A:100,B:215,C:315},view:VW,
 ui:function(){return XU([],1,function(){var b=rnd(195,225),c=b+rnd(50,130,2);return{A:rnd(70,115),B:b,C:c}})},
 draw:function(s){var r=2.3,q=function(t){return[r*Math.cos(t*D),-r*Math.sin(t*D)]},O0=[0,0],A=q(s.A),B=q(s.B),Cc=q(s.C),x=s.C-s.B,X=x/2,t=put(new T.TorusGeometry(r,.035,10,90),mat(0x33443a),{ns:1});t.rotation.x=Math.PI/2;t.position.y=.12;ln(A,B);ln(A,Cc);ln(O0,B,BLU);ln(O0,Cc,BLU);ball(V(0,.12,0),.08,0x33443a);
  if(s.hl){poly([O0,A,B],.02,.04,0xffe7ae);poly([O0,Cc,A],.02,.04,0xcfe9d8);ln(A,[-A[0],-A[1]],OR,.03)}mk(A,B,Cc,RED,X+"°",{r:.75});mk(O0,B,Cc,YEL,UN(s,x),{r:.55,c:"n"});
  handle(q3(A),function(w){var g=Math.round(ang(w));if(g>=s.C-342&&g<=s.B-18)set("A",g)});handle(q3(Cc),function(w){var g=ang(w);if(g<90)g+=360;g=s.B+2*Math.round((g-s.B)/2);if(g-s.B>=40&&g-s.B<=160&&s.A>=g-342)set("C",g)});return{b:BG(s,x),m:MS(s,[X,x])}}},
/* cyclic quadrilateral */
cyclic:{s0:{an:0,hl:0,p:[60,146,220,330]},view:VW,
 ui:function(){return XU([],1,function(){var a=rnd(40,70,2),b=a+rnd(60,100,2),c=b+rnd(50,90,2);return{p:[a,b,c,Math.min(a+320,c+rnd(60,100,2))]}})},
 draw:function(s){var r=2.3,p=s.p,q=p.map(function(t){return[r*Math.cos(t*D),-r*Math.sin(t*D)]}),t=put(new T.TorusGeometry(r,.035,10,90),mat(0x33443a),{ns:1});t.rotation.x=Math.PI/2;t.position.y=.12;poly(q,.03,.05,PAP);
  /* angle at i = half the arc that does not hold i */
  var A=[(p[3]-p[1])/2,(360-(p[2]-p[0]))/2,(360-(p[3]-p[1]))/2,(p[2]-p[0])/2],C=[RED,BLU,YEL,GRN];q.forEach(function(v,i){ln(v,q[(i+1)%4]);mk(v,q[(i+3)%4],q[(i+1)%4],C[i],i===2?UN(s,A[2]):i===0||s.hl||s.an?A[i]+"°":"",{r:.62,c:i===2?"n":0,round:1})});if(s.hl){ln([0,0],q[1],OR,.03);ln([0,0],q[3],OR,.03)}
  q.forEach(function(v,i){handle(q3(v),function(w){var g=2*Math.round(ang(w)/2),c=p.slice(),lo=i?p[i-1]+30:p[3]-330,hi=i<3?p[i+1]-30:p[0]+330;while(g<lo-60)g+=360;while(g>hi+60)g-=360;c[i]=clamp(g,lo,hi);set("p",c)},{r:.15})});return{b:BG(s,A[2]),m:MS(s,[A[0],A[2],A[1],A[3]])}}},
/* three-figure bearings */
bearing:{s0:{an:0,b:70},view:{az:0,el:68,d:9.6},
 ui:function(){return[{t:"slider",k:"b",label:m("lab"),min:0,max:359,step:1,pm:1},{t:"btns",i:[45,90,135,225,270,310].map(function(b){return[z3(b)+"°",{b:b}]})}].concat(XU([],0,function(){return{b:rnd(1,35)*10-rnd(0,9)}}))},
 draw:function(s){var b=Math.round(s.b),A=V(0,0,0),e=P(90-b,2.35,.12),bk=(b+180)%360;put(new T.CylinderGeometry(2.95,2.95,.05,64),mat(0xfdfcf4)).position.y=.03;for(var i=0;i<36;i++)bar(P(i*10,i%9?2.78:2.62,.07),P(i*10,2.92,.07),i%9?.025:.06,.02,0x33443a,{ns:1});
  rod(V(0,.12,0),V(0,.12,-2.3),.04,0x33443a);poly([[0,-2.6],[-.16,-2.25],[.16,-2.25]],.08,.08,0x33443a);lab(V(0,.15,-2.85),m("N"),"");rod(V(0,.14,0),e,.045,WOOD);
  if(b>0)sector(V(0,.1,0),.9,90-b,90,b>180?BLU:RED,{round:1});lab(P(90-b/2,1.3,.2),z3(b)+"°","n");ball(V(0,.16,0),.14,0x7a5a34);lab(V(-.3,.2,.32),"A","t");lab(P(90-b,2.72,.2),"B","t");
  var L=.95;rod(e,V(e.x,.12,e.z-L),.03,0x33443a);sector(V(e.x,.13,e.z),.42,90-bk,90,YEL,{round:1});lab(P(90-bk/2,.78,.25,e),UN(s,z3(bk)).replace(/^0*(?=\?)/,""),"n");
  handle(V(e.x,.2,e.z),function(p){set("b",Math.round((90-ang(p)+360)%360)%360)});return{b:s.an?m("bk",z3(bk)):z3(b)+"°",m:s.an?m(b<180?"a":"a2",z3(b),z3(bk)):m("q",z3(b))}}},
arrow:{s0:{an:0,hl:0,p:[[-.3,-2.2],[-2.3,1.5],[2.1,1.5],[0,.1]]},view:VW,
 ui:function(){return XU([],1,function(){var p;do{p=[[rnd(-10,10)/10,-2.2],[-2.3,rnd(8,18)/10],[2.2,rnd(8,18)/10],[rnd(-8,8)/10,rnd(-6,6)/10]]}while(!okB(p));return{p:p}})},
 draw:function(s){var p=s.p,X=Math.round(A3(p[3],p[1],p[2]).d),d=roundSum([A3(p[0],p[1],p[2]).d,A3(p[1],p[0],p[3]).d,A3(p[2],p[0],p[3]).d],X);poly([p[0],p[1],p[3],p[2]],.04,.05,PAP);[[0,1],[1,3],[3,2],[2,0]].forEach(function(e){ln(p[e[0]],p[e[1]])});
  mk(p[0],p[1],p[2],RED,d[0]+"°");mk(p[1],p[0],p[3],BLU,d[1]+"°");mk(p[2],p[0],p[3],GRN,d[2]+"°");mk(p[3],p[1],p[2],YEL,UN(s,X),{r:.55,c:"n"});if(s.hl){var u=[p[3][0]-p[0][0],p[3][1]-p[0][1]];ln(p[0],[p[3][0]+u[0]*.6,p[3][1]+u[1]*.6],OR,.03)}
  [0,1,2,3].forEach(function(i){handle(q3(p[i]),mv("p",i,okB),{r:.15})});return{b:BG(s,X),m:MS(s,[sum(d),X])}}},
bow:{s0:{an:0,hl:0,p:[[-2.4,-1.6],[-2.1,1.7],[2.2,-1.1],[2.5,1.6]]},view:VW,
 ui:function(){return XU([],1,function(){var p;do{p=[[-2.4,-rnd(8,20)/10],[-2.2,rnd(8,20)/10],[2.2,-rnd(8,20)/10],[2.5,rnd(8,20)/10]]}while(!okC(p));return{p:p}})},
 draw:function(s){var p=s.p,I=cross(p[0],p[3],p[1],p[2]),t=180-Math.round(A3(I,p[0],p[1]).d),a=roundSum([A3(p[0],p[1],I).d,A3(p[1],p[0],I).d],t),c=roundSum([A3(p[2],p[3],I).d,A3(p[3],p[2],I).d],t);poly([p[0],p[1],I],.04,.05,PAP);poly([p[2],p[3],I],.04,.05,0xcfe9d8);[[0,3],[1,2],[0,1],[2,3]].forEach(function(e){ln(p[e[0]],p[e[1]])});
  mk(p[0],p[1],I,RED,a[0]+"°");mk(p[1],p[0],I,BLU,a[1]+"°");mk(p[2],p[3],I,GRN,c[0]+"°");mk(p[3],p[2],I,YEL,UN(s,c[1]),{c:"n"});if(s.hl){mk(I,p[0],p[1],OR,"=",{r:.45,c:"t"});mk(I,p[2],p[3],OR,"=",{r:.45,c:"t"})}
  [0,1,2,3].forEach(function(i){handle(q3(p[i]),mv("p",i,okC),{r:.15})});return{b:BG(s,c[1]),m:MS(s,[a[0],a[1],c[0],c[1]])}}},
star:{s0:{t:0,p:[0,1,2,3,4].map(function(i){return[2.25*Math.cos((90+72*i)*D),-2.25*Math.sin((90+72*i)*D)-.3]})},view:{az:0,el:66,d:9.4},
 ui:function(){return[{t:"slider",k:"t",label:m("move"),min:0,max:1,step:.01},{t:"btns",i:[[U.next,null,function(){tws=[];S.t=0;S.p=[0,1,2,3,4].map(function(i){var a=90+72*i+rnd(-13,13),r=rnd(19,25)/10;return[r*Math.cos(a*D),-r*Math.sin(a*D)-.3]});refresh()}],[m("b0"),{t:0}],[m("b1"),null,function(){tw("t",1,1400)},1]]}]},
 draw:function(s){var p=s.p,I=p.map(function(v,i){return A3(v,p[(i+2)%5],p[(i+3)%5])}),d=roundSum(I.map(function(x){return x.d}),180),e=s.t*s.t*(3-2*s.t),C=[RED,BLU,YEL,GRN,0x8a5cc2],cum=0;if(s.t<.02)mk(p[4],p[1],p[2],C[4],"?",{c:"n",r:.7});
  p.forEach(function(v,i){ln(v,p[(i+2)%5])});if(e>0)bar(V(-2.2,.16,2.5),V(2.2,.16,2.5),.05,.04,0x33443a,{ns:1});
  p.forEach(function(v,i){var dr=((cum-I[i].a)%360+540)%360-180,a=I[i].a+dr*e,c=V(v[0]*(1-e),.13+Math.sin(Math.PI*e)*(.7+.2*i),v[1]+(2.42-v[1])*e),r=.7+.4*e;if(!(i===4&&s.t<.02)){sector(c,r,a,a+I[i].d,C[i]);lab(P(a+I[i].d/2,r+.4,c.y+.1,c),d[i]+"°",["r","b","y","g",""][i])}cum+=I[i].d;if(s.t<.01)handle(q3(v),mv("p",i,okS),{r:.15})});
  return s.t>.98?{b:sum(d)+" = 180°",m:m("a")}:{b:U.ask,m:m("q")}}},
bent:{s0:{an:0,hl:0,k:[-1.7,.3],T:[1.3,-1.8],B:[.9,1.8]},view:VW,
 ui:function(){return XU([],1,function(){return{k:[-rnd(8,22)/10,rnd(-9,9)/10],T:[rnd(6,22)/10,-1.8],B:[rnd(6,22)/10,1.8]}})},
 draw:function(s){var K=s.k,T1=s.T,B1=s.B,a=A3(T1,[-9,-1.8],K).d,b=A3(B1,[-9,1.8],K).d,X=Math.round(a+b),d=roundSum([a,b],X);[-1.8,1.8].forEach(function(z){bar(V(-3.2,.12,z),V(3.2,.12,z),.1,.08,0x2f6b4a);[2.35,2.6].forEach(function(x){bar(V(x-.12,.18,z-.16),V(x,.18,z),.05,.03,0xffffff,{ns:1});bar(V(x-.12,.18,z+.16),V(x,.18,z),.05,.03,0x2f6b4a,{ns:1})})});ln(T1,K,WOOD,.05);ln(K,B1,WOOD,.05);
  if(s.hl){ln([K[0]-1,K[1]],[K[0]+3.2,K[1]],OR,.03);mk(K,T1,[9,K[1]],RED,"",{r:.55});mk(K,B1,[9,K[1]],BLU,"",{r:.55});lab(V(K[0]+1.35,.2,K[1]),UN(s,X),"n")}else mk(K,T1,B1,YEL,UN(s,X),{r:.55,c:"n"});
  mk(T1,[-9,-1.8],K,RED,d[0]+"°",{y:.18});mk(B1,[-9,1.8],K,BLU,d[1]+"°",{y:.18});handle(q3(K),function(w){set("k",[clamp(w.x,-2.6,.1),clamp(w.z,-1.2,1.2)])});return{b:BG(s,X),m:MS(s,[d[0],d[1],X])}}},
fold:{s0:{an:0,t:0,f:65},view:{az:-12,el:56,d:9.4},
 ui:function(){return[{t:"slider",k:"t",label:m("fold"),min:0,max:1,step:.01},{t:"slider",k:"f",label:m("line"),min:50,max:80,step:1,pm:1}].concat(XU([],0,function(){return{f:rnd(50,80),t:S.t>.5?1:0}}))},
 draw:function(s){var f=Math.round(s.f),z=1.4,A=[.2,z],E=[.2+2.8/Math.tan(f*D),-z],ax=V(E[0]-A[0],0,E[1]-A[1]).normalize(),o=V(A[0],.1,A[1]),th=s.t*Math.PI,X=180-2*f;function mp(p){var q=p.clone().sub(o).applyAxisAngle(ax,-th).add(o);q.y+=.05*(1-Math.cos(th))/2;return q}
  poly([A,E,[-2.9,-z],[-2.9,z]],.04,.05,PAP);var a=[A,[2.9,z],[2.9,-z],E].map(function(p){return mp(V(p[0],.1,p[1]))}),g=new T.BufferGeometry(),v=[];[[0,1,2],[0,2,3]].forEach(function(t){t.forEach(function(i){v.push(a[i].x,a[i].y,a[i].z)})});g.setAttribute("position",new T.Float32BufferAttribute(v,3));g.computeVertexNormals();put(g,mat(0xf6b95c));a.forEach(function(p,i){rod(p,a[(i+1)%4],.02,0x8a7440,{ns:1})});ln(A,E,OR,.03);
  if(s.t>.02)[[A,[2.9,z]],[[2.9,z],[2.9,-z]],[[2.9,-z],E]].forEach(function(e){rod(V(e[0][0],.04,e[0][1]),V(e[1][0],.04,e[1][1]),.012,0x33443a,{ns:1})});sector(V(A[0],.115,A[1]),.8,0,f,RED,{map:mp});if(s.t>.02)sector(V(A[0],.05,A[1]),.8,0,f,RED);if(s.t<.02||s.t>.98)lab(P(f/2,1.2,.2,V(A[0],0,A[1])),f+"°","r");
  if(s.t>.98){sector(V(A[0],.16,A[1]),.8,f,2*f,RED);lab(P(f*1.5,1.2,.3,V(A[0],0,A[1])),s.an?f+"°":"=","r");sector(V(A[0],.13,A[1]),.95,2*f,180,YEL);lab(P(90+f,1.45,.3,V(A[0],0,A[1])),UN(s,X),"n")}if(s.t<.02)handle(q3(E),function(w){set("f",clamp(Math.round(Math.atan2(2.8,w.x-.2)/D),50,80))});
  return s.t>.98?{b:BG(s,X),m:MS(s,[f,X])}:{b:m("t0"),m:m("m0")}}},
clock:{s0:{an:0,m:220},view:{az:0,el:68,d:8.6},
 ui:function(){return[{t:"slider",k:"m",label:m("time"),min:0,max:719,step:1,pm:1}].concat(XU([],0,function(){return{m:rnd(1,11)*60+rnd(2,28)*2}}))},
 draw:function(s){var M=Math.round(s.m),h=Math.floor(M/60),mi=M%60,H=M*.5,L=mi*6,df=Math.abs(H-L),X=Math.min(df,360-df),cw=((L-H)%360+360)%360<=180?[H,L]:[L,H],a0=90-cw[0]-X;put(new T.CylinderGeometry(2.6,2.6,.2,64),mat(0x2f6b4a)).position.y=.1;put(new T.CylinderGeometry(2.45,2.45,.05,64),mat(0xffffff)).position.y=.215;
  for(var i=0;i<60;i++)bar(P(90-i*6,i%5?2.32:2.22,.25),P(90-i*6,2.4,.25),i%5?.025:.06,.02,0x33443a,{ns:1});for(i=1;i<=12;i++)lab(P(90-i*30,1.98,.25),""+i,"c");if(X>0){sector(V(0,.255,0),.85,a0,a0+X,YEL);lab(P(a0+X/2,X<40?1.5:1.2,.45),UN(s,X),"n")}
  bar(V(0,.33,0),P(90-H,1.25,.33),.16,.06,0x222222);var q=P(90-L,1.8,.38);bar(V(0,.38,0),q,.09,.06,0x222222);ball(V(0,.4,0),.12,0x222222);handle(q,function(p){var g=Math.round(((90-ang(p)+720)%360)/6)%60,dd=((g-mi+90)%60)-30;set("m",((M+dd)%720+720)%720)});
  return{b:m("at",h||12,(mi<10?"0":"")+mi)+" · "+UN(s,X),m:s.an?m(df>180?"a2":"a",h,mi,F(H),F(L),F(df),F(X)):m("q")}}},
bisect:{s0:{an:0,b:60,c:50},view:VW,
 ui:function(){return XU([],0,function(){return{b:rnd(36,76,2),c:rnd(36,76,2)}})},
 draw:function(s){var b=s.b,c=s.c,a=180-b-c,k=4.6,z=1.7,sc=Math.min(1,4/(k*Math.sin(b*D)*Math.sin(c*D)/Math.sin(a*D))),B=[-k*sc/2,z],Cc=[k*sc/2,z],l=k*sc*Math.sin(c*D)/Math.sin(a*D),A=[B[0]+l*Math.cos(b*D),z-l*Math.sin(b*D)],X=90+a/2,q=k*sc*Math.sin(c/2*D)/Math.sin(X*D),I=[B[0]+q*Math.cos(b/2*D),z-q*Math.sin(b/2*D)];poly([B,Cc,A],.04,.05,PAP);ln(A,B);ln(B,Cc);ln(Cc,A);ln(B,I,OR);ln(Cc,I,OR);mk(A,B,Cc,RED,a+"°");
  mk(B,Cc,I,BLU,s.an?b/2+"°":"x",{r:.75});mk(B,I,A,BLU,s.an?b/2+"°":"x",{r:.65});mk(Cc,B,I,GRN,s.an?c/2+"°":"y",{r:.75});mk(Cc,I,A,GRN,s.an?c/2+"°":"y",{r:.65});mk(I,B,Cc,YEL,UN(s,X),{r:.4,c:"n"});
  handle(q3(A),function(w){var nb=2*Math.round(Math.atan2(z-w.z,w.x-B[0])/D/2),nc=2*Math.round(Math.atan2(z-w.z,Cc[0]-w.x)/D/2);if(nb>=30&&nc>=30&&nb<=84&&nc<=84&&nb+nc<=152&&nb+nc>=70){tws=[];S.b=nb;S.c=nc;refresh()}});return{b:BG(s,X),m:s.an?m("a",a,180-a,(180-a)/2,X):m("q")}}},
chain:{s0:{an:0,a:18},view:VW,
 ui:function(){return[{t:"slider",k:"a",label:m("first"),min:12,max:22,step:1,pm:1}].concat(XU([],0,function(){return{a:rnd(12,22)}}))},
 draw:function(s){var a=Math.round(s.a),z=1.3,x0=-2.9,L=5/(Math.sin(4*a*D)/Math.sin(a*D)),N=[[x0,z]];for(var i=1;i<5;i++){var r=L*Math.sin(i*a*D)/Math.sin(a*D),t=i%2?0:a;N.push([x0+r*Math.cos(t*D),z-r*Math.sin(t*D)])}var e0=[x0+6,z],e1=[x0+6*Math.cos(a*D),z-6*Math.sin(a*D)];
  poly([N[0],N[1],N[2]],.03,.04,0xffe7ae);poly([N[1],N[2],N[3]].reverse(),.03,.04,0xcfe9d8);poly([N[2],N[3],N[4]],.03,.04,0xcfe0f5);ln(N[0],e0);ln(N[0],e1);for(i=1;i<4;i++)ln(N[i],N[i+1],OR);[0,1,2,3].forEach(function(i){var A=N[i],B=N[i+1],mx=(A[0]+B[0])/2,mz=(A[1]+B[1])/2,dx=B[1]-A[1],dz=A[0]-B[0],l=Math.hypot(dx,dz);ln([mx-dx/l*.12,mz-dz/l*.12],[mx+dx/l*.12,mz+dz/l*.12],0x33443a,.02)});
  mk(N[0],e0,e1,RED,a+"°",{r:.7});mk(N[1],e0,N[2],BLU,s.an?2*a+"°":"",{r:.4});mk(N[2],N[3],e1,GRN,s.an?3*a+"°":"",{r:.4});mk(N[3],e0,N[4],YEL,UN(s,4*a),{r:.45,c:"n"});return{b:BG(s,4*a),m:s.an?m("a",a,2*a,3*a,4*a):m("q")}}},
exterior:{jump:0,s0:{n:5,k:1},view:{az:0,el:66,d:9.4},
 ui:function(){return[seg("n",[3,4,5,6]),{t:"slider",k:"k",label:m("size"),min:0,max:1,step:.01},{t:"btns",i:[[m("b0"),{k:1}],[m("b1"),null,function(){tw("k",0,1500)},1]]}]},
 draw:function(s){var G={3:[100,215,335],4:[60,150,220,320],5:[80,150,215,300,5],6:[95,140,200,265,310,30]}[s.n],k=s.k,p=G.map(function(t){return[1.9*k*Math.cos(t*D),-1.9*k*Math.sin(t*D)]}),n=p.length,W=G.map(function(t){return[Math.cos(t*D),-Math.sin(t*D)]}),dir=W.map(function(v,i){return ang(xz(W[(i+1)%n]),xz(v))}),ex=dir.map(function(d,i){return(d-dir[(i+n-1)%n]+360)%360}),d=roundSum(ex,360),C=[RED,BLU,YEL,GRN,0x8a5cc2,OR];if(k>.05)poly(p,.03,.05,PAP);
  p.forEach(function(v,i){if(k>.03)ln(v,p[(i+1)%n]);var a=dir[(i+n-1)%n];ln(v,[v[0]+1.15*Math.cos(a*D),v[1]-1.15*Math.sin(a*D)],0x7a857d,.02);sector(V(v[0],.11,v[1]),.8,a,a+ex[i],C[i],{round:1});lab(P(a+ex[i]/2,1.12,.2,V(v[0],0,v[1])),d[i]+"°",["r","b","y","g","",""][i])});return{b:k<.03?sum(d)+" = 360°":m("t0"),m:m(k<.03?"m1":"m0")}}},
penta:{s0:{an:0,w:1},view:VW,
 ui:function(){return[{t:"seg",k:"w",set:function(){return{an:0}},i:[1,2,3,4].map(function(i){return[i,""+i]}),label:U.qno}].concat(XU([],0,null))},
 draw:function(s){var p=[0,1,2,3,4].map(function(i){return[2.4*Math.cos((90+72*i)*D),-2.4*Math.sin((90+72*i)*D)+.2]}),K=cross(p[0],p[2],p[1],p[4]),X=[0,108,36,36,72][s.w],w=s.w;poly(p,.03,.05,PAP);p.forEach(function(v,i){ln(v,p[(i+1)%5]);if(w>1)ln(v,p[(i+2)%5],0x7a857d,.025)});
  if(w===1)mk(p[0],p[1],p[4],YEL,UN(s,X),{r:.7,c:"n"});if(w===2){poly([p[0],p[1],p[4]],.085,.02,0xcfe9d8);mk(p[0],p[1],p[4],RED,"108°",{r:.55,y:.13});mk(p[1],p[0],p[4],YEL,UN(s,X),{r:.8,c:"n",y:.13})}
  if(w===3){mk(p[0],p[1],p[2],BLU,s.an?"36°":"",{r:.7,y:.13,l:1.6});mk(p[0],p[3],p[4],BLU,s.an?"36°":"",{r:.7,y:.13,l:1.6});mk(p[0],p[2],p[3],YEL,UN(s,X),{r:.9,c:"n",y:.13})}if(w===4){poly([p[0],p[1],K],.085,.02,0xcfe9d8);mk(p[0],p[1],p[2],BLU,"36°",{r:.6,y:.13});mk(p[1],p[0],p[4],BLU,"36°",{r:.6,y:.13});mk(K,p[1],p[2],YEL,UN(s,X),{r:.45,c:"n",y:.13})}
  return{b:BG(s,X),m:m((s.an?"a":"q")+w)}}},
cube:{s0:{an:0,w:1},view:{az:-28,el:24,d:9.6,ty:1.2},
 ui:function(){return[{t:"seg",k:"w",set:function(){return{an:0}},i:[1,2,3,4].map(function(i){return[i,""+i]}),label:U.qno},{t:"btns",i:[[U.front,null,function(){look(0,2)}],[U.top,null,function(){look(0,90)}],[m("face"),null,function(){look(S.w===1?-45:S.w===4?-45:-28,S.w===3?90:35)}]]}].concat(XU([],0,null))},
 draw:function(s){var w=1.25,C=[],i;for(i=0;i<8;i++)C.push(V(i&1?w:-w,(i&2?2*w:0)+.03,i&4?w:-w));var g=new T.Mesh(new T.BoxGeometry(2*w,2*w,2*w),mat(0x9fd3b6,{a:.26}));g.position.y=w+.03;grp.add(g);for(i=0;i<8;i++)[1,2,4].forEach(function(b){if(!(i&b))rod(C[i],C[i|b],.03,0x2f6b4a)});
  var q={1:[6,3,5,60],2:[4,5,6,90],3:[6,4,3,90],4:[4,6,7,45]}[s.w],o=C[q[0]],a=C[q[1]],b=C[q[2]],u=a.clone().sub(o).normalize(),v0=b.clone().sub(o).normalize(),v=v0.clone().addScaledVector(u,-v0.dot(u)).normalize(),X=q[3],mid=u.clone().add(v0).normalize(),nn=u.clone().cross(v).multiplyScalar(.03);
  tris([o.x,o.y,o.z,a.x,a.y,a.z,b.x,b.y,b.z],0xffd58a,{a:.6,ro:1});rod(o,a,.05,OR);rod(o,b,.05,OR);rod(a,b,.03,0x8a5a1c);sector(o.clone().add(nn),.7,0,X,RED,{u:u,v:v,round:!s.an});sector(o.clone().sub(nn),.7,0,X,RED,{u:u,v:v,round:!s.an});lab(o.clone().addScaledVector(mid,1.15),UN(s,X),"n");return{b:BG(s,X),m:m((s.an?"a":"q")+s.w)}}},
/* estimate the angle */
game:{s0:{a:0,tg:0,base:0,q:0,pt:0,ph:"start"},view:{az:0,el:62,d:9.4},
 ui:function(s){return s.ph==="start"?[{t:"btns",i:[[m("go"),null,function(){next(true)},1]]}]:s.ph==="play"?[{t:"btns",i:[["− 1°",null,function(){set("a",clamp(S.a-1,0,360))}],["+ 1°",null,function(){set("a",clamp(S.a+1,0,360))}],[m("ok"),null,judge,1]]}]:s.ph==="ans"?[{t:"btns",i:[[s.q<5?U.next:m("res"),null,function(){s.q<5?next():finish()},1]]}]:[{t:"btns",i:[[m("again"),null,function(){next(true)},1]]}]},
 tap:function(p){if(S.ph==="play"&&Math.hypot(p.x,p.z)>.5)tw("a",Math.round((ang(p)-S.base+360)%360))},
 draw:function(s){var b=s.base,a=Math.round(s.a);arm(b,2.7);ball(V(0,.2,0),.17,0x7a5a34);if(a>0)sector(V(0,.07,0),.95,b,b+a,YEL,{round:s.ph!=="ans"});var q=arm(b+a,2.7,{c:0xe7b877});if(s.ph==="play")handle(V(q.x,.22,q.z),function(p){set("a",turn(s.a,(ang(p)-b+360)%360,0,360))},{r:.23});
  if(s.ph==="ans"){arm(b+s.tg,2.7,{c:GRN,a:.6});lab(P(b+s.tg,3,.2),s.tg+"°","g");lab(P(b+a/2,1.35,.2),a+"°","n")}if(s.ph==="start"){var bs=store("a3best");return{b:m("t"),m:m("m")+(bs?" "+m("best",bs):"")}}if(s.ph==="end")return{b:m("pts",s.pt),m:m(s.pt>=90?"e2":s.pt>=60?"e1":"e0")+(s.nb?" "+m("nb"):"")};
  if(s.ph==="play")return{b:m("make",s.tg),m:m("tip",s.q)};var er=Math.abs(a-s.tg);return{b:er<=3?m("r0"):er<=8?m("r1"):m("r2",er),m:m("ra",a,s.tg,er,s.pt),pop:er<=8}}}
};
function z3(b){return("00"+b).slice(-3)}
function hang(f){return f==="hei"||f==="z"?0:f==="sq"?45:90}
function next(first){if(first)S.q=S.pt=S.nb=0;var t;do{t=20+5*Math.floor(Math.random()*(S.q<2?32:65))}while(t%90===0||t===S.tg);S.tg=t;S.q++;S.base=Math.floor(Math.random()*12)*30;S.a=10;S.ph="play";buildUI();refresh()}
function judge(){stop("a");var e=Math.abs(Math.round(S.a)-S.tg);S.pt+=e<=3?20:e<=8?15:e<=15?10:e<=30?5:0;S.ph="ans";buildUI();refresh()}
function finish(){var b=+store("a3best")||0;S.nb=S.pt>b;if(S.nb)store("a3best",S.pt);S.ph="end";S.a=0;buildUI();refresh();if(window.gtag)gtag("event","angle3d_game",{score:S.pt})}
/* ---------- camera ---------- */
var C={az:0,el:55,d:9,ty:0},reduce=window.matchMedia&&matchMedia("(prefers-reduced-motion:reduce)").matches;
function placeCam(){var w=cv.clientWidth,h=cv.clientHeight,as=w/h,d=C.d/Math.min(1,as/1.12),a=C.az*D,e=C.el*D;cam.aspect=as;cam.position.set(d*Math.cos(e)*Math.sin(a),C.ty+d*Math.sin(e),d*Math.cos(e)*Math.cos(a));cam.up.set(-Math.sin(e)*Math.sin(a),Math.cos(e),-Math.sin(e)*Math.cos(a));cam.lookAt(0,C.ty,0);cam.updateProjectionMatrix();cam.updateMatrixWorld()}
function home(){var v=cur.view,w=cur.vw?cur.vw(S.o):[v.az,v.el,v.d,v.ty||0];look(w[0],w[1],w[2],w[3])}
function look(az,el,d,ty){if(d===undefined){d=C.d;ty=C.ty}var x=((az-C.az)%360+540)%360-180;anim("cam",{az:C.az,el:C.el,d:C.d,ty:C.ty},{az:C.az+x,el:el,d:d,ty:ty},500,function(v){C.az=v.az;C.el=v.el;C.d=v.d;C.ty=v.ty;ask()})}
function anim(id,a,b,ms,fn,done){stop(id);if(reduce)ms=1;tws.push({id:id,a:a,b:b,ms:ms,t0:performance.now(),fn:fn,done:done});ask()}
function stop(id){tws=tws.filter(function(t){return t.id!==id})}
function tw(k,to,ms){var a={},b={};a.v=S[k];b.v=to;if(a.v===b.v)return;anim(k,a,b,ms||Math.min(1300,500+Math.abs(b.v-a.v)*(Math.abs(b.v-a.v)>5?3:350)),function(v){S[k]=v.v;refresh()},function(){S[k]=to;refresh()})}
function set(k,v){stop(k);S[k]=v;refresh()}
function ask(){if(!need){need=true;requestAnimationFrame(frame)}}
function frame(now){need=false;var l=tws.slice();l.forEach(function(t){var u=clamp((now-t.t0)/t.ms,0,1),e=u<.5?2*u*u:1-Math.pow(-2*u+2,2)/2,o={};for(var k in t.a)o[k]=t.a[k]+(t.b[k]-t.a[k])*e;if(u>=1){tws=tws.filter(function(x){return x!==t});t.fn(t.b);if(t.done)t.done()}else t.fn(o)});render();if(tws.length)ask()}
function render(){placeCam();ren.render(scn,cam);var w=cv.clientWidth,h=cv.clientHeight;
  while(labBox.children.length<labels.length)labBox.appendChild(document.createElement("span"));
  for(var i=0;i<labBox.children.length;i++){var e=labBox.children[i],l=labels[i];if(!l){e.style.display="none";continue}var p=l.p.clone().project(cam);e.style.display="";if(e._h!==l.h){e.innerHTML=l.h;e._h=l.h}e.className="a3-l "+l.c;e.style.transform="translate("+((p.x+1)/2*w).toFixed(1)+"px,"+((1-p.y)/2*h).toFixed(1)+"px) translate(-50%,-50%)"}
}
function refresh(){
  for(var i=grp.children.length-1;i>=0;i--){var c=grp.children[i];grp.remove(c);c.geometry.dispose();c.material.dispose()}
  handles=[];labels=[];var o=cur.draw(S),b=$("#a3big"),m=$("#a3msg"),bh=String(o.b),mh=String(o.m);
  if(b._h!==bh){b.innerHTML=bh;b._h=bh}if(m._h!==mh){m.innerHTML=mh;m._h=mh}b.classList.toggle("pop",!!o.pop);sync();ask()}


/* ---------- controls ---------- */
var ctr=[];
function el(t,c,h){var e=document.createElement(t);if(c)e.className=c;if(h!==undefined)e.innerHTML=h;return e}
function apply(o){for(var k in o){if(typeof o[k]==="number"&&typeof S[k]==="number"&&!(cur.jump&&k!=="x"))tw(k,o[k]);else{stop(k);S[k]=o[k]}}refresh()}
function buildUI(){
  var u=$("#a3ui");u.innerHTML="";ctr=[];
  cur.ui(S).forEach(function(d){
   var r=el("div","a3-row a3-"+d.t);if(d.label&&d.t!=="tog")r.appendChild(el("span","a3-lab",d.label));
   if(d.t==="slider"){var i=el("input");i.type="range";i.min=d.min;i.max=d.max;i.step=d.step;i.setAttribute("aria-label",d.label);
     var chg=function(v){touch();set(d.k,v)},step=function(g){return function(){chg(clamp(Math.round((S[d.k]+g*d.step)*100)/100,d.min,d.max))}};i.addEventListener("input",function(){chg(+i.value)});
     if(d.pm){var a=el("button","a3-pm","−");a.type="button";a.setAttribute("aria-label",U.less);a.onclick=step(-1);r.appendChild(a)}r.appendChild(i);if(d.pm){var b=el("button","a3-pm","+");b.type="button";b.setAttribute("aria-label",U.more);b.onclick=step(1);r.appendChild(b)}
     ctr.push(function(){if(+i.value!==S[d.k])i.value=S[d.k];i.style.setProperty("--p",((S[d.k]-d.min)/(d.max-d.min)*100)+"%")});
   }else if(d.t==="btns"){d.i.forEach(function(q){var b=el("button","a3-b"+(q[3]?" pri":""),q[0]);b.type="button";b.onclick=function(){touch();if(q[2])q[2]();else{apply(q[1]);if(d.anim){S[d.anim]=1;tw(d.anim,0,700)}}};r.appendChild(b);
      if(q[4]==="an")ctr.push(function(){var h=S.an?U.hide:U.ans;if(b.textContent!==h)b.textContent=h});if(q[4]==="hl")ctr.push(function(){b.classList.toggle("on",!!S.hl)});
      if(q[1])ctr.push(function(){var on=true;for(var k in q[1])if(Math.abs(S[k]-q[1][k])>.001)on=false;b.classList.toggle("on",on)})});
   }else if(d.t==="seg"){var bx=el("div","a3-sg");d.i.forEach(function(q){var b=el("button","",q[1]);b.type="button";b.onclick=function(){touch();var o=d.set?d.set(q[0]):{};stop(d.k);S[d.k]=q[0];for(var k in o){stop(k);S[k]=o[k]}if(d.re)buildUI();refresh();if(cur.vw)home()};bx.appendChild(b);ctr.push(function(){var on=S[d.k]===q[0];b.classList.toggle("on",on);b.setAttribute("aria-pressed",on)})});r.appendChild(bx);
   }else if(d.t==="tog"){var t=el("button","a3-t","<i></i>"+d.label);t.type="button";t.onclick=function(){touch();set(d.k,S[d.k]?0:1)};r.appendChild(t);ctr.push(function(){t.classList.toggle("on",!!S[d.k]);t.setAttribute("aria-pressed",!!S[d.k])})}
   u.appendChild(r)});
}
function sync(){ctr.forEach(function(f){f()})}
function touch(){if(!touched){touched=true;$("#a3hint").classList.add("off");if(window.gtag)gtag("event","angle3d_use",{scene:cid})}}
function tabOf(id){for(var i=0;i<A3D.tabs.length;i++)if(A3D.tabs[i].s.indexOf(id)>=0)return i;return 0}
function open(id,quiet){
  if(!SC[id]||!X3[id])return;tws=[];cid=id;cur=SC[id];S=JSON.parse(JSON.stringify(cur.s0));if(cid==="pairs")S.w=O.pairs[0];if(cid==="pairs")S.a=S.w===1?35:55;
  var v=cur.view;C={az:v.az,el:v.el,d:v.d,ty:v.ty||0};var ti=tabOf(id),gb=$("#a3g").children;for(var i=0;i<gb.length;i++){gb[i].classList.toggle("on",i===ti);gb[i].setAttribute("aria-pressed",i===ti)}
  var box=$("#a3s"),l=A3D.tabs[ti].s;box.innerHTML="";box.style.display=l.length>1?"":"none";box.classList.toggle("sc",l.length>4);
  l.forEach(function(x){var b=el("button",x===id?"on":"",X3[x].n);b.type="button";b.setAttribute("aria-pressed",x===id);b.onclick=function(){open(x)};box.appendChild(b);if(x===id&&l.length>4)setTimeout(function(){box.scrollLeft=b.offsetLeft-box.clientWidth/2+b.offsetWidth/2},0)});
  buildUI();refresh();if(id==="open"&&!quiet){S.a=0;refresh();tw("a",60,1100)}
}
/* ---------- finger and mouse ---------- */
function xy(e){var r=cv.getBoundingClientRect();return{x:e.clientX-r.left,y:e.clientY-r.top,w:r.width,h:r.height}}
function hit(q,pl){ray.setFromCamera({x:q.x/q.w*2-1,y:1-q.y/q.h*2},cam);var P0=pl&&pl!=="y"?new T.Plane(V(0,0,1),-parseFloat(pl.slice(1))):new T.Plane(V(0,1,0),pl==="y"?-1.15:-.1);return ray.ray.intersectPlane(P0,V(0,0,0))}
function pick(q,rad){var b=null,m=rad;handles.forEach(function(h){var p=h.p.clone().project(cam),d=Math.hypot((p.x+1)/2*q.w-q.x,(1-p.y)/2*q.h-q.y);if(d<m){m=d;b=h}});return b}
function bind(){
  var g=null;
  cv.addEventListener("pointerdown",function(e){if(g||e.button>0)return;var q=xy(e),h=pick(q,e.pointerType==="mouse"?26:42);cv.setPointerCapture(e.pointerId);g={id:e.pointerId,x:q.x,y:q.y,sx:q.x,sy:q.y,i:h?handles.indexOf(h):-1,h:h,mv:false,pl:h&&h.pl};stop("cam");cv.style.cursor="grabbing";e.preventDefault()});
  cv.addEventListener("pointermove",function(e){var q=xy(e);if(!g){cv.style.cursor=pick(q,26)?"pointer":"grab";return}if(e.pointerId!==g.id)return;
    if(!g.mv&&Math.hypot(q.x-g.sx,q.y-g.sy)<5)return;g.mv=true;touch();
    if(g.h&&g.h.drag){var p=hit(q,g.pl),n=handles[g.i];if(p&&n&&n.drag)n.drag(p)}
    else{C.az-=(q.x-g.x)*.45;C.el=clamp(C.el+(q.y-g.y)*.4,2,90);ask()}
    g.x=q.x;g.y=q.y});
  function end(e){if(!g||e.pointerId!==g.id)return;var q=xy(e);if(!g.mv&&e.type==="pointerup"){if(g.h&&g.h.tap)g.h.tap();else if(!g.h&&cur.tap){var p=hit(q);if(p){touch();cur.tap(p)}}}g=null;cv.style.cursor="grab"}
  cv.addEventListener("pointerup",end);cv.addEventListener("pointercancel",end);
}
function mats(){
  var c=document.createElement("canvas");c.width=c.height=1024;var x=c.getContext("2d");x.fillStyle="#dcebdf";x.fillRect(0,0,1024,1024);x.strokeStyle="#c3dbc9";for(var i=0;i<=16;i++){x.lineWidth=i%4?2:4;x.beginPath();x.moveTo(i*64,0);x.lineTo(i*64,1024);x.moveTo(0,i*64);x.lineTo(1024,i*64);x.stroke()}
  var t=new T.CanvasTexture(c);t.anisotropy=8;t.encoding=T.sRGBEncoding;var m=new T.Mesh(new T.BoxGeometry(8,.12,8),[0,0,1,0,0,0].map(function(k){return k?new T.MeshStandardMaterial({map:t,roughness:.95}):new T.MeshStandardMaterial({color:lin(0xa9c9b2),roughness:.95})}));m.position.y=-.062;m.receiveShadow=true;scn.add(m)
}
function size(){var w=wrap.clientWidth,h=wrap.clientHeight;if(!w||!h)return;ren.setPixelRatio(Math.min(2,window.devicePixelRatio||1));ren.setSize(w,h,false);ask()}
function fail(){$("#a3load").textContent=U.fail}
function boot(){
  T=window.THREE;if(!T)return fail();wrap=$("#a3stage");cv=$("#a3cv");labBox=$("#a3labs");
  try{ren=new T.WebGLRenderer({canvas:cv,antialias:true,alpha:true})}catch(e){return fail()}
  ren.outputEncoding=T.sRGBEncoding;ren.shadowMap.enabled=true;ren.shadowMap.type=T.PCFSoftShadowMap;scn=new T.Scene();cam=new T.PerspectiveCamera(36,1,.1,80);ray=new T.Raycaster();grp=new T.Group();scn.add(grp);
  scn.add(new T.HemisphereLight(0xffffff,0xcfd8cf,.62));var l=new T.DirectionalLight(0xffffff,.62);l.position.set(-3.5,8,3.5);l.castShadow=true;l.shadow.mapSize.set(1024,1024);var k=l.shadow.camera;k.left=k.bottom=-5;k.right=k.top=5;k.near=1;k.far=20;l.shadow.bias=-.0006;l.shadow.normalBias=.02;l.shadow.radius=3;scn.add(l);mats();bind();
  A3D.tabs.forEach(function(t){var b=el("button","",t.l);b.type="button";b.onclick=function(){open(t.s[0])};$("#a3g").appendChild(b)});
  $("#a3v1").onclick=home;$("#a3v2").onclick=function(){look(0,90)};$("#a3v3").onclick=function(){look(0,6)};
  $("#a3full").onclick=function(){var on=$("#a3").classList.toggle("full");document.documentElement.classList.toggle("a3-lock",on);this.textContent=on?U.back:U.full;size()};
  document.addEventListener("keydown",function(e){if(e.key==="Escape"&&$("#a3").classList.contains("full"))$("#a3full").click()});
  document.querySelectorAll("[data-a3]").forEach(function(b){b.addEventListener("click",function(e){e.preventDefault();open(b.getAttribute("data-a3"));$("#a3").scrollIntoView({behavior:reduce?"auto":"smooth",block:"start"})})});
  $("#a3load").style.display="none";if(window.ResizeObserver)new ResizeObserver(size).observe(wrap);else window.addEventListener("resize",size);
  size();var h=location.hash.replace("#3d-","");open(SC[h]&&X3[h]?h:A3D.first);if(SC[h]&&X3[h])setTimeout(function(){$("#a3").scrollIntoView({block:"start"})},50);
  window.A3T={open:open,state:function(){return S},set:set,scenes:[].concat.apply([],A3D.tabs.map(function(t){return t.s})),handles:function(){return handles.map(function(h){var p=h.p.clone().project(cam);return[(p.x+1)/2*cv.clientWidth,(1-p.y)/2*cv.clientHeight]})}};
}
function lib(u){var i=0;(function go(){if(window.THREE)return boot();if(i>=u.length)return fail();var s=document.createElement("script");s.src=u[i++];s.onload=function(){window.THREE?boot():go()};s.onerror=go;document.head.appendChild(s)})()}
lib(["https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js","https://cdn.jsdelivr.net/npm/three@0.128.0/build/three.min.js"]);
})();
