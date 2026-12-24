/* Social studies figures: maps, timelines, supply and demand, the globe grid, compass, map grid, scale, population pyramid, climate graph.
   Needs fig.js, fig-num.js, fig-set.js. Data: tools/fig/sets/ (pics_soc*.py). No words here. */
(function(){"use strict";
var F=window.FIGT,N=window.FIGN,X=window.FIGNT,S=X&&X.S;if(!F||!N||!X||!S)return;
var H=F.H,U=X.U,T=X.T,m=U.m,n=U.n,rnd=U.rnd,pick=U.pick,shuf=U.shuf,rc=U.rc,ci=U.ci,tag=U.tag,path=U.path,arr=U.arr,ln=H.ln,tx=H.tx,pg=H.pg,clamp=H.clamp,r2=H.r2,RED=H.RED,BLU=H.BLU,GRN=H.GRN,ORG=H.ORG,INK=H.INK,P=H.P,A=H.A,GRY=U.GRY,DASH=U.DASH,B=S.B,D=S.D,wt=S.wt,es=S.es,tap=S.tap,O=N.o||{};
function none(){return[]}
function cap(s){return s.charAt(0).toUpperCase()+s.slice(1)}

/* ---- map: tap one place. d.p like "spot" */
B.map=function(d){var L=d.p.filter(function(x){return!(d.no&&d.no.indexOf(x[0])>=0)&&(!d.only||d.only.indexOf(x[0])>=0)}),p=pick(L),job=p[2]&&Math.random()<.5;
 return{q:job?m("mapJob",p[2]):m("mapQ",p[1]),a:"✓",s:{v:""},ans:{v:p[0]},ok:function(s){return s.v===p[0]},ex:p[2]?m("mapEx",cap(p[1]),p[2]):m("mapEx0",p[1]),h:none,tap:function(s,k){s.v=k},sol:[p[0]],hint:d.h||m("hiMap"),
  draw:function(s,e){return S.pic(d,s,e)+(e?tag(p[4],p[5],p[1],GRN):"")}}};
/* ---- map: tap every place of a group. d.g: {name: [keys]} */
B.mapg=function(d){var g=pick(d.ask||Object.keys(d.g)),t=d.g[g].slice().sort(),nm=function(k){return d.p.filter(function(p){return p[0]===k})[0][1]};
 return{q:d.q.replace("{g}","<b>"+g+"</b>"),a:"✓",s:{v:[]},ans:{v:t},ok:function(s){return s.v.slice().sort().join()===t.join()},ex:(d.e&&d.e[g])||m("sPickEx","<b>"+g+"</b>",t.map(nm).join(", ")),h:none,hint:d.h||m("hiMapg",t.length),
  tap:function(s,k){var i=s.v.indexOf(k);if(i<0)s.v.push(k);else s.v.splice(i,1)},sol:t,
  draw:function(s,e){return d.b+d.p.map(function(p){var on=s.v.indexOf(p[0])>=0;return tap(p[0],"<g"+(on?' class="mg'+(e?" ok":"")+'"':' class="mu"')+">"+p[3]+"</g>",m("part"),on)}).join("")}}};

/* ---- timeline. d.r: [from, to, labels every], d.v: [[year, event, note]] */
var ERA=0;
function yr(y){return y<0?m("bc",-y>=1e4?n(-y):String(-y)):y===0?(ERA?m("ad",1):"1"):y<700&&ERA?m("ad",y):String(y)}
function TX(d,y){return 26+(y-d.r[0])/(d.r[1]-d.r[0])*308}
function tline(d){ERA=d.r[0]<0;var o=ln([18,150],[342,150],INK,4),y,k=0;for(y=d.r[0];y<=d.r[1]+.01;y+=d.r[2]){o+=ln([TX(d,y),143],[TX(d,y),157],INK,2.4)+yr(y).split(" ").map(function(w,i){return tx([clamp(TX(d,y),w.length>4?22:20,338),170+i*13],w,i?GRY:INK,i||(d.r[1]-d.r[0])/d.r[2]>6?11:12.5)}).join("")}return o}
function tstep(d){var L=d.r[1]-d.r[0];return L<=60?1:L<=150?2:L<=400?5:L<=900?10:L<=2500?50:L<=6000?100:500}
B.tl=function(d){ERA=d.r[0]<0;var st=tstep(d),c=pick(d.v),t=c[0],L=d.r[1]-d.r[0],tol=L<=16?0:Math.max(st,L*.03),q=shuf(d.v.filter(function(v){return Math.abs(TX(d,v[0])-TX(d,t))>30})),a=[];q.forEach(function(v){if(a.length<2&&a.every(function(z){return Math.abs(clamp(TX(d,z[0]),60,300)-clamp(TX(d,v[0]),60,300))>118}))a.push(v)});
 var far=t-d.r[0]>L/2?d.r[0]+st*Math.round(L*.08/st):d.r[1]-st*Math.round(L*.08/st);
 return{q:m("tlQ",c[1]),a:yr(t),s:{y:far},ans:{y:t},ok:function(s){return Math.abs(s.y-t)<=tol+1e-6},ex:m("tlEx",yr(t),c[1])+(c[2]?" "+c[2]:""),keep:1,hint:m("hiTl"),nud:function(s,g){s.y=clamp(s.y+g*st,d.r[0],d.r[1])},
  h:function(s){return[[TX(d,s.y),196,function(p){s.y=clamp(Math.round((d.r[0]+(p[0]-26)/308*L)/st)*st,d.r[0],d.r[1])}]]},
  draw:function(s,e){var o="";a.forEach(function(v){var x=TX(d,v[0]);o+=ln([x,92],[x,143],"#b9b2a3",2,DASH)+rc(clamp(x-57,3,243),30,114,64,"#eef4fb","#9cc3e6",1.6,9)+wt(clamp(x,60,300),44,yr(v[0]),108,18,"#1a5ca3",15)+wt(clamp(x,60,300),72,v[1],106,38,INK,13)});
   if(e&&tol)o+=rc(TX(d,t)-tol/L*308,140,tol/L*616,20,"#2f8f5b33","none",0,4);return tline(d)+o+ln([TX(d,s.y),150],[TX(d,s.y),196],e?GRN:ORG,3.4)+H.dot([TX(d,s.y),150],5,e?GRN:ORG)+tag(TX(d,s.y),222,yr(s.y),e?GRN:ORG)}}};

/* ---- supply and demand. d.c: [situation, "s+|s-|d+|d-", why] */
function SDX(x){return 52+x*2.9}function SDY(y){return 206-y*1.9}
function sdv(s,e,o){var i,a="",S0=[[10,10],[90,90]],D0=[[10,90],[90,10]],mv=function(l,k){return l.map(function(p){return[SDX(p[0]+k),SDY(p[1])]})},q=50+(s.s+s.d)/2,p=50+(s.d-s.s)/2;
 a+=ln([52,12],[52,206],INK,2.6)+ln([52,206],[350,206],INK,2.6)+'<text transform="translate(16 106) rotate(-90)" text-anchor="middle" font-size="14" font-weight="700" fill="'+GRY+'">'+es(m("price"))+'</text><text x="200" y="230" text-anchor="middle" font-size="14" font-weight="700" fill="'+GRY+'">'+es(m("qty"))+"</text>";
 if(s.s)a+=path(mv(S0,0),BLU,2,"none",DASH+' opacity=".5"');if(s.d)a+=path(mv(D0,0),RED,2,"none",DASH+' opacity=".5"');
 a+=path(mv(S0,s.s),BLU,4)+path(mv(D0,s.d),RED,4)+tx([clamp(SDX(92+s.s),60,334),SDY(96)],m("sup"),"#1a5ca3",14)+tx([clamp(SDX(92+s.d),60,320),SDY(4)],m("dem"),"#b5331b",14);
 if(!o||!o.p)a+=ln([52,SDY(p)],[SDX(q),SDY(p)],GRY,1.8,DASH)+ln([SDX(q),206],[SDX(q),SDY(p)],GRY,1.8,DASH)+H.dot([SDX(q),SDY(p)],6,INK);return a}
B.sd=function(d){var c=pick(d.c),k=c[1].charAt(0),g=c[1].charAt(1)==="+"?1:-1,an={s:0,d:0};an[k]=22*g;
 return{q:c[0]+" "+m("sdQ"),a:m("sdA_"+k+(g>0?"p":"m")),s:{s:0,d:0},ans:an,ok:function(s){var o=k==="s"?"d":"s";return s[k]*g>=8&&Math.abs(s[o])<6},ex:c[2]+" "+m("sdEx_"+k+(g>0?"p":"m")),keep:1,hint:m("hiSd"),
  nud:function(s,g,j){var z=j?"d":"s";s[z]=clamp(s[z]+g*8,-30,30)},
  h:function(s){return[[SDX(76+s.s),SDY(76),function(p){s.s=clamp(Math.round((p[0]-52)/2.9-76),-30,30);if(Math.abs(s.s)<4)s.s=0},"b"],[SDX(76+s.d),SDY(24),function(p){s.d=clamp(Math.round((p[0]-52)/2.9-76),-30,30);if(Math.abs(s.d)<4)s.d=0}]]},
  draw:function(s,e){return sdv(s,e)+(e?arr([SDX(k==="s"?76:76),SDY(k==="s"?76:24)],[SDX(76+an[k]),SDY(k==="s"?76:24)],GRN,4):"")}}};

/* ---- latitude and longitude. d.v: [[place, lat, lon]] */
function lat(v){return Math.abs(v)+"°"+(v>0?m("dN"):v<0?m("dS"):"")}function lon(v){return Math.abs(v)+"°"+(v>0?m("dE"):v<0&&v>-180?m("dW"):"")}
function LX(o){return o+180}function LY(a){return 118-a*1.12}
function globe(s){var o=rc(0,16,360,204,"#e3f0fa","none",0)+'<path d="'+((N.p||{})["#world"]||{}).d+'" fill="#e6dcc0" stroke="#c4b88f" stroke-width=".7"/>',i;
 for(i=-150;i<=150;i+=30)o+=ln([LX(i),17],[LX(i),219],i?"#a9bccb":"#c0392b",i?1:2.2);for(i=-60;i<=60;i+=30)o+=ln([0,LY(i)],[360,LY(i)],i?"#a9bccb":"#c0392b",i?1:2.2);
 for(i=-120;i<=120;i+=60)o+=tx([LX(i),229],lon(i),INK,12);for(i=-60;i<=60;i+=30)o+=wt(17,LY(i)-7,lat(i),40,14,INK,11);return o}
function pin(x,y,c){return ln([0,y],[360,y],c,1.6,DASH)+ln([x,17],[x,219],c,1.6,DASH)+ci([x,y],6,c,"#fff",2)}
B.ll=function(d){var c=pick(d.v),a=Math.round(c[1]/5)*5,b=Math.round(c[2]/5)*5;
 return{q:m("llQ",lat(a),lon(b)),a:lat(a)+", "+lon(b),s:{a:a>0?-20:30,b:b>0?-60:60},ans:{a:a,b:b},ok:function(s){return s.a===a&&s.b===b},ex:m("llEx",lat(a),lon(b),c[0]),hint:m("hiLl"),
  h:function(s){return[[LX(s.b),LY(s.a),function(p){s.b=clamp(Math.round((p[0]-180)/5)*5,-175,175);s.a=clamp(Math.round((118-p[1])/1.12/5)*5,-80,85)}]]},
  draw:function(s,e){return globe()+pin(LX(s.b),LY(s.a),e?GRN:ORG)+tag(clamp(LX(s.b),60,300),clamp(LY(s.a)+(s.a<0?-24:26),32,206),lat(s.a)+", "+lon(s.b),e?GRN:ORG)}}};

/* ---- compass: 4 or 8 points; ab: the way from A to B */
var DIR=["n","ne","e","se","s","sw","w","nw"];
function rose(k,no){var o=ci([180,120],84,"#fff","#c9c2b4",2),i;for(i=0;i<8;i++){var a=90-i*45,p=P([180,120],a,i%2?42:66),q=P([180,120],a+90,9),r=P([180,120],a-90,9);if(i%2&&k<8)continue;o+=pg([p,q,r],i%2?"#e3dcc9":"#cbbf9f","#8d867a",1.4)}if(!no)for(i=0;i<8;i+=2){var t=P([180,120],90-i*45,100);o+=tx(t,m("c_"+DIR[i]).charAt(0).toUpperCase(),INK,18)}else o+=tx([180,20],m("c_n").charAt(0).toUpperCase(),INK,18);return o}
T.cp=function(a){var k=+(a[0]||"8").replace("ab","")||8,ab=/ab/.test(a[0]||""),i=k===4?rnd(0,3)*2:pick([1,3,5,7,1,3,5,7,2,4,6]),w=m("c_"+DIR[i]),t=90-i*45,A0,B0;if(ab){A0=[180,120];B0=P(A0,t,88)}
 return{q:ab?m("cpAB"):m("cpQ",w),a:w,s:{a:i===4?90:-90},ans:{a:t},ok:function(s){return((s.a-t)%360+360)%360<1},ex:m(ab?"cpABEx":"cpEx",w,i*45),nud:function(s,g){s.a-=g*(k===4?90:45)},hint:m("hiCp"),
  h:function(s){var p=P([180,120],s.a,ab?56:76);return[[p[0],p[1],function(z){var st=k===4?90:45;s.a=Math.round(A([180,120],z)/st)*st}]]},
  draw:function(s,e){var o,q=P([180,120],s.a,ab?50:68);if(ab){o=rc(4,4,352,232,"#eef3e0","#c9d3ae",2,8)+path([[4,190],[90,170],[150,206],[260,180],[356,200]],"#8cc0e6",9)+tag(B0[0],B0[1],"B",BLU)+tx([332,24],m("c_n").charAt(0).toUpperCase(),INK,15)+arr([332,62],[332,34],INK,3)}else o=rose(k,!e);
   return o+arr([180,120],q,e?GRN:ORG,6)+(ab?tag(180,120,"A",INK):ci([180,120],7,INK,"#fff",2))+(e?ab?tag(60,24,w,GRN):tag(clamp(q[0]+(q[0]<180?-60:60),60,300),clamp(q[1],20,222),w,GRN):"")}}};

/* ---- map grid: letters and numbers, 4 figures, 6 figures */
function vill(){return rc(48,14,300,186,"#edf4dd","none",0)+path([[48,60],[110,74],[150,120],[230,130],[290,176],[348,186]],"#8cc0e6",9)+path([[48,170],[140,160],[210,80],[348,40]],"#d9b26a",6)+'<g fill="#7fb36a">'+[[78,30],[92,42],[70,46],[104,28],[300,96],[316,108],[290,112]].map(function(p){return'<path d="M'+p[0]+" "+(p[1]-9)+"l8 15h-16z"+'"/>'}).join("")+"</g>"+rc(222,60,16,12,"#e08a6a","#8a4a30",1.4)+rc(246,50,14,12,"#e08a6a","#8a4a30",1.4)+rc(180,142,18,13,"#b9a2dc","#5c4a86",1.4)}
T.gr=function(a){var k=a[0]||"l",e0=pick([10,21,32,43,54]),n0=pick([12,23,34,45,61]),C=5,Rw=3.1,w=60,x,y,q,t,L="ABCDE";if(k==="l"){x=rnd(0,4);y=rnd(0,2);t=L[x]+(3-y)}else if(k==="4"){x=rnd(0,4);y=rnd(0,2);t=""+(e0+x)+(n0+y)}else{x=rnd(3,46)/10;y=rnd(3,27)/10;if(x%1===0)x+=.3;if(y%1===0)y+=.4;x=Math.round(x*10)/10;y=Math.round(y*10)/10;t=(e0+Math.floor(x))+""+Math.round(x%1*10)+" "+(n0+Math.floor(y))+Math.round(y%1*10)}
 var six=k==="6",hh=62,X0=48,Y0=200;function PX(v){return X0+v*w}function PY(v){return Y0-v*hh}var ty=k==="l"?2-y:y;if(k==="l")ty=y;
 function nmv(s){return six?(e0+Math.floor(s.x))+""+Math.round(s.x%1*10)+" "+(n0+Math.floor(s.y))+Math.round(s.y%1*10):k==="l"?L[s.x]+(3-s.y):""+(e0+s.x)+(n0+s.y)}
 return{q:m(six?"grQ6":k==="4"?"grQ4":"grQl",t),a:t,s:six?{x:x>2.5?.5:4.5,y:y>1.5?.5:2.5}:{x:x>2?0:4,y:ty>1?0:2},ans:{x:x,y:ty},ok:function(s){return Math.abs(s.x-x)<.06&&Math.abs(s.y-ty)<.06},ex:six?m("grEx6",t.split(" ")[0],t.split(" ")[1]):k==="4"?m("grEx4",e0+x,n0+y):m("grExl",L[x],3-y),hint:m(six||k==="4"?"hiGr":"hiGrl"),
  h:function(s){return[[PX(s.x+(six?0:.5)),PY(s.y+(six?0:.5)),function(p){var u=(p[0]-X0)/w,v=(Y0-p[1])/hh;if(six){s.x=clamp(Math.round(u*10)/10,.1,4.9);s.y=clamp(Math.round(v*10)/10,.1,2.9)}else{s.x=clamp(Math.floor(u),0,4);s.y=clamp(Math.floor(v),0,2)}}]]},
  draw:function(s,e){var o=vill(),i;if(!six)o+=rc(PX(s.x),PY(s.y+1),w,hh,(e?GRN:ORG)+"44",e?GRN:ORG,3);for(i=0;i<=5;i++)o+=ln([PX(i),14],[PX(i),200],"#4f86b5",1.5);for(i=0;i<=3;i++)o+=ln([48,PY(i)],[348,PY(i)],"#4f86b5",1.5);
   for(i=0;i<(k==="l"?5:6);i++)o+=tx([PX(i+(k==="l"?.5:0)),216],k==="l"?L[i]:e0+i,"#1a5ca3",15);for(i=0;i<(k==="l"?3:4);i++)o+=tx([30,PY(i+(k==="l"?.5:0))],k==="l"?3-i:n0+i,"#1a5ca3",15);
   if(six)o+=ln([PX(s.x),PY(s.y)],[PX(s.x),200],e?GRN:ORG,2,DASH)+ln([PX(s.x),PY(s.y)],[48,PY(s.y)],e?GRN:ORG,2,DASH)+ci([PX(s.x),PY(s.y)],5,e?GRN:ORG,"#fff",2);return o+(e?tag(PX(s.x+(six?0:.5)),PY(s.y+(six?0:.5))-(six?24:0),t,GRN):"")}}};

/* ---- scale bar: drag B to a distance from A */
T.sc=function(a){var u=a[0]||"km",k=pick([1,2,5,10,20,50]),c=rnd(3,9),t=c*k,w=30;return{q:m("scQ",n(t),u),a:n(t)+" "+u,s:{c:c>5?2:9},ans:{c:c},ok:function(s){return s.c===c},ex:m("scEx",n(k),u,c,n(t)),hint:m("hiSc"),
  h:function(s){return[[40+s.c*w,92,function(p){s.c=clamp(Math.round((p[0]-40)/w),1,10)}]]},
  draw:function(s,e){var o=rc(4,4,352,150,"#edf4dd","#c9d3ae",2,8)+path([[4,30],[90,50],[170,26],[270,60],[356,40]],"#8cc0e6",8)+path([[40,92],[40+s.c*w,92]],"#d9822b",5)+tag(40,66,"A",INK)+ci([40,92],6,INK,"#fff",2)+tag(40+s.c*w,120,"B",e?GRN:ORG),i;for(i=0;i<4;i++)o+=rc(40+i*w,180,w,10,i%2?"#fff":INK,INK,1.6);for(i=0;i<=4;i+=1)o+=tx([40+i*w,204],n(i*k),INK,13);return o+tx([40+4*w+30,186],u,INK,14)+(e?tag(290,200,n(t)+" "+u,GRN):"")}}};

/* ---- population pyramid: width of the bottom and of the top */
function pyrw(s,i){var t=i/8;return t<.45?s.b+(56-s.b)*(t/.45):56+(s.t-56)*((t-.45)/.55)}
function pyr(s,e){var o="",i;for(i=0;i<9;i++){var w=pyrw(s,i)*1.2,y=196-i*21;o+=rc(172-w,y,w,18,"#8fbbe6","#3f78ad",1.2,2)+rc(188,y,w,18,"#f3b39a","#b5603f",1.2,2)}for(i=0;i<9;i+=2)o+=tx([180,205-i*21],i*10,INK,11);return o+ln([20,217],[340,217],INK,2)+tx([90,229],m("male"),"#1a5ca3",14)+tx([270,229],m("fem"),"#a4481f",14)}
var PY={grow:[85,100,5,24],stab:[50,66,34,58],age:[20,42,44,80]};
T.py=function(){var k=pick(["grow","stab","age"]),r=PY[k],a=k==="grow"?{b:94,t:12}:k==="stab"?{b:58,t:46}:{b:32,t:60};return{q:m("pyQ_"+k),a:"✓",s:k==="grow"?{b:32,t:60}:{b:94,t:12},ans:a,ok:function(s){return s.b>=r[0]&&s.b<=r[1]&&s.t>=r[2]&&s.t<=r[3]&&(k!=="age"||s.t>=s.b)},ex:m("pyEx_"+k),keep:1,hint:m("hiPy"),
  h:function(s){return[[188+pyrw(s,0)*1.2,205,function(p){s.b=clamp(Math.round((p[0]-188)/1.2),20,100)}],[188+pyrw(s,8)*1.2,37,function(p){s.t=clamp(Math.round((p[0]-188)/1.2),5,80)},"b"]]},draw:function(s,e){return pyr(s,e)}}};

/* ---- climate graph. d.n place, d.t temperatures, d.r rainfall: tap a month */
function clim(d,on,e){var mx=Math.max.apply(null,d.r),top=mx<=100?100:mx<=200?200:mx<=300?300:mx<=500?500:900,lo=Math.min.apply(null,d.t),L=lo<-20?-40:lo<0?-20:0,Z=40-L,M=m("months").split(" "),o="",i;function Yt(t){return 196-(t-L)/Z*170}
 for(i=0;i<=4;i++)o+=ln([40,196-i*42.5],[322,196-i*42.5],"#e3ddd0",1.2)+tx([22,196-i*42.5],L+i*Z/4+"°","#b5331b",12)+tx([341,196-i*42.5],top*i/4,"#1a5ca3",12);
 for(i=0;i<12;i++){var h=d.r[i]/top*170,x=42+i*23.4;o+=tap(i,rc(x,14,23,200,on===i?"#fff1d9":"transparent","none",0,3)+rc(x+3,196-h,17,h,on===i?(e?GRN:ORG):"#8fbbe6","#3f78ad",1.2)+tx([x+11.5,206],M[i].charAt(0),INK,13),M[i],on===i)}
 return o+path(d.t.map(function(t,i){return[53.5+i*23.4,Yt(t)]}),RED,3.4,"none",'pointer-events="none"')+d.t.map(function(t,i){return ci([53.5+i*23.4,Yt(t)],3,RED,"#fff",1,'pointer-events="none"')}).join("")+wt(181,228,d.n,200,18,INK,14)+tx([22,228],"°C","#b5331b",13)+tx([340,228],"mm","#1a5ca3",13)}
B.cg=function(d){var K=[["wet",d.r,1],["dry",d.r,-1],["hot",d.t,1],["cold",d.t,-1]].map(function(k){var v=(k[2]>0?Math.max:Math.min).apply(null,k[1]);return[k[0],k[1].indexOf(v),v,k[1].filter(function(z){return z===v}).length]}).filter(function(k){return k[3]===1}),k=pick(K),M=m("months").split(" ");
 return{q:m("cgQ_"+k[0],d.n),a:M[k[1]],s:{v:-1},ans:{v:k[1]},ok:function(s){return+s.v===k[1]},ex:m(k[0]==="wet"||k[0]==="dry"?"cgExR":"cgExT",M[k[1]],n(k[2]))+(d.e?" "+d.e:""),h:none,tap:function(s,z){s.v=+z},sol:[k[1]],hint:m("hiCg"),draw:function(s,e){return clim(d,+s.v,e)}}};

/* ---- free play */
var P0=window.FIGLY;
window.FIGLY=function(L,Q){if(P0)P0(L,Q);var row=Q.row,mm=Q.m;function RR(k,a,b,st,u,f){return[k,"r",a,b,st,u||"",f]}
/* timelines of the unit go into "parts" next to its pictures and maps */
Object.keys(D).forEach(function(k){var d=D[k];if(d.k!=="tl")return;var st=tstep(d),v=d.v.slice().sort(function(a,b){return a[0]-b[0]}),W=Q.W;W["m_"+k]=W.tlM;W[k+"_y"]=W.c_y;W["i_"+k]=W.i_tl||[];L.parts[k]={s:{y:v[0][0]},c:[["y","r",d.r[0],d.r[1],st,"",function(s){ERA=d.r[0]<0;return yr(s.y)}]],h:function(s){return[[TX(d,s.y),196,function(p){s.y=clamp(Math.round((d.r[0]+(p[0]-26)/308*(d.r[1]-d.r[0]))/st)*st,d.r[0],d.r[1])}]]},
  d:function(s){var o=tline(d),c=v[0];v.forEach(function(z){var on=z[0]<=s.y;if(on)c=z;o+=ci([TX(d,z[0]),150],on?7:5,on?ORG:"#fff",INK,2)});var x=TX(d,c[0]);return o+(c[0]<=s.y?ln([x,104],[x,143],ORG,2.4)+rc(clamp(x-110,4,136),26,220,78,"#fff7e8",ORG,2.4,10)+wt(clamp(x,114,246),44,yr(c[0]),200,22,"#8a4500",18)+wt(clamp(x,114,246),78,c[1],206,46,INK,16):"")+ln([TX(d,s.y),156],[TX(d,s.y),196],ORG,3)},o:function(s){ERA=d.r[0]<0;var c=v.filter(function(z){return z[0]<=s.y}).pop();return row(c?["<b>"+yr(c[0])+"</b>: "+es(c[1])+(c[2]?". "+es(c[2]):"")]:[mm("tl0")])}}});
L.market={shift:{s:{s:0,d:0},c:[RR("s",-30,30,2),RR("d",-30,30,2)],h:function(s){return[[SDX(76+s.s),SDY(76),function(p){s.s=clamp(Math.round((p[0]-52)/5.8-38)*2,-30,30)},"b"],[SDX(76+s.d),SDY(24),function(p){s.d=clamp(Math.round((p[0]-52)/5.8-38)*2,-30,30)}]]},d:function(s){return sdv(s)},o:function(s){var p=(s.d-s.s)/2,q=(s.d+s.s)/2;return row([mm("mkP")+": <b>"+(p>0?"▲":p<0?"▼":"=")+"</b> · "+mm("mkQ")+": <b>"+(q>0?"▲":q<0?"▼":"=")+"</b>",mm(s.s&&s.d?"mkTwo":s.s>0?"mkSp":s.s<0?"mkSm":s.d>0?"mkDp":s.d<0?"mkDm":"mkEq")])}},
 set:{s:{p:70},c:[RR("p",20,80,5,"",function(s){return O.cur+(s.p/10).toFixed(2)})],h:function(s){return[[60,SDY(s.p),function(p){s.p=clamp(Math.round((206-p[1])/1.9/5)*5,20,80)}]]},d:function(s){var y=SDY(s.p),a=SDX(s.p),b=SDX(100-s.p),o=sdv({s:0,d:0},0,{p:1})+ln([52,y],[346,y],ORG,3);if(s.p!==50)o+=ln([a,y],[b,y],s.p>50?"#7a4fb0":"#b5331b",8)+ln([a,y],[a,206],BLU,2,DASH)+ln([b,y],[b,206],RED,2,DASH);return o},o:function(s){return row([mm("qs")+": <b>"+s.p+"</b> · "+mm("qd")+": <b>"+(100-s.p)+"</b>",s.p>50?mm("surp",2*s.p-100):s.p<50?mm("short",100-2*s.p):mm("mkEq")])}}};
L.globe={pin:{s:{a:40,b:-75},c:[RR("a",-85,85,5,"",function(s){return lat(s.a)}),RR("b",-175,175,5,"",function(s){return lon(s.b)})],h:function(s){return[[LX(s.b),LY(s.a),function(p){s.b=clamp(Math.round((p[0]-180)/5)*5,-175,175);s.a=clamp(Math.round((118-p[1])/1.12/5)*5,-85,85)}]]},d:function(s){return globe()+pin(LX(s.b),LY(s.a),ORG)},o:function(s){var z=Math.abs(s.a),h=Math.round(s.b/15);return row(["<b>"+lat(s.a)+", "+lon(s.b)+"</b>",mm(z<=23.5?"zTr":z>=66.5?"zPo":"zTe"),mm("glT",(h<0?"−":"+")+Math.abs(h),((12+h+24)%24)+":00")])}}};
L.compass={turn:{s:{a:0},c:[RR("a",0,359,1,"°")],h:function(s){var p=P([180,120],90-s.a,76);return[[p[0],p[1],function(z){s.a=((Math.round(90-A([180,120],z))%360)+360)%360}]]},d:function(s){return rose(8)+arr([180,120],P([180,120],90-s.a,68),ORG,6)+ci([180,120],7,INK,"#fff",2)},o:function(s){var i=Math.round(s.a/45)%8;return row(["<b>"+m("c_"+DIR[i])+"</b> · "+s.a+"°",mm("cpBk",m("c_"+DIR[(i+4)%8]))])}}};
L.pyramid={pop:{s:{b:94,t:12},c:[RR("b",20,100,2),RR("t",5,80,1)],h:function(s){return[[188+pyrw(s,0)*1.2,205,function(p){s.b=clamp(Math.round((p[0]-188)/2.4)*2,20,100)}],[188+pyrw(s,8)*1.2,37,function(p){s.t=clamp(Math.round((p[0]-188)/1.2),5,80)},"b"]]},d:function(s){return pyr(s)},o:function(s){var y=0,o=0,a=0,i;for(i=0;i<9;i++){a+=pyrw(s,i);if(i<2)y+=pyrw(s,i);if(i>6)o+=pyrw(s,i)}return row([mm("pyY",Math.round(y/a*100)),mm("pyO",Math.round(o/a*100)),mm(s.b>=80?"pyG":s.b<=44?"pyA":"pyS")])}}};
};
})();
