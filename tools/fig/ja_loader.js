/*! 英語漬け.com 「図形を動かす」 /common/js/fig.js
 *  算数・数学の図形ページの いちばん上に、図形を動かす3問（1つめのタブ）と 10問クイズ（2つめのタブ）を並べ、
 *  その下に 自由に動かせる図を 出す。HTML は 直さなくてよい（下の PAGES にある ページだけで 動く）。
 *  common.js の いちばん下の 1行が このファイルを 読む。本体は fig-main.js（図形のページでだけ 読む）。
 *  止めるときは ON を false に。中身を変えたら VER を上げる。GA4：fig_start・fig_answer・fig_complete・fig_to_quiz・fig_tab・fig_lab_start・fig_lab_mode */
(function(){"use strict";
var ON=true,VER="__VER__";
// ページ: [3問の種類（順に出る）, 自由に動かす図, その中で使う動かし方（0 は全部）]
var PAGES=__PAGES__;
var p=location.pathname,u=PAGES[p];
if(!ON||!u||window.FIGPAGE)return;
var box,nav,n=0;
function el(t,a,h){var e=document.createElement(t);for(var k in a)e.setAttribute(k,a[k]);if(h!=null)e.innerHTML=h;return e}
function star(on){return'<i class="'+(on?"on":"")+'"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2.6l2.9 5.9 6.5.9-4.7 4.6 1.1 6.4L12 17.3l-5.8 3.1 1.1-6.4L2.6 9.4l6.5-.9z"/></svg></i>'}
window.FIGFX={answer:function(a,ok,r){var f=window.SansuFX;if(!f)return;a.classList.remove("fx-pop","fx-shake");f.answer(a,ok,r,0,false);setTimeout(function(){a.classList.remove("fx-pop","fx-shake")},700)},finish:function(r,o,t){if(window.SansuFX)window.SansuFX.finish(r,o,t)},starRow:function(k){return'<div class="fg-st">'+star(k>0)+star(k>1)+star(k>2)}};
window.FIGPAGE={kid:/^\/sansu\//.test(p),
 start:function(css,W){
  if(u[3]&&/2nen/.test(p))W=JSON.parse(JSON.stringify(W).replace(/<ruby>立方体<rt>りっぽうたい<\/rt><\/ruby>/g,"さいころの<ruby>形<rt>かたち</rt></ruby>").replace(/<ruby>展開図<rt>てんかいず<\/rt><\/ruby>を/,"はこを"));
  var t=W.t,run=box.classList.contains("sn-run"),tabs,fig,qz,m,k;
  document.head.appendChild(el("style",{},css));
  tabs=el("div",{"class":"fg-tabs google-anno-skip",role:"tablist"},'<button type="button" class="fg-tab" role="tab" data-tab="fig" aria-selected="true" aria-controls="fig"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 20h18L12 5z" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round"/><circle cx="12" cy="5" r="3.4" fill="#f08a24"/></svg><span>'+t.tabFig+'</span></button><button type="button" class="fg-tab" role="tab" data-tab="quiz" aria-selected="false" aria-controls="figquiz" tabindex="-1"><span>'+t.tabQuiz+"</span></button>");
  fig=el("section",{"class":"fg google-anno-skip",id:"fig",role:"tabpanel","aria-label":"図形を動かす"});
  qz=el("div",{id:"figquiz",role:"tabpanel"});qz.hidden=true;
  box.parentNode.insertBefore(tabs,box);box.parentNode.insertBefore(fig,box);box.parentNode.insertBefore(qz,box);qz.appendChild(box);
  if(window.MutationObserver)new MutationObserver(function(){if(!qz.hidden){var e;try{e=new Event("resize")}catch(x){return}window.dispatchEvent(e)}}).observe(qz,{attributes:true,attributeFilter:["hidden"]});
  window.FIG={key:p,list:u[0],t:t};this.run=run;
  if(u[1]&&nav){m={};for(k in W.lab[u[1]])m[k]=W.lab[u[1]][k];for(k in W.lab.all)m[k]=W.lab.all[k];if(!u[3])delete m.simple;
   nav.parentNode.insertBefore(el("section",{"class":"lb google-anno-skip",id:"figlab","aria-labelledby":"lbt"},'<h2 class="lb-h" id="lbt">'+m.title+'</h2><div id="lbx"></div>'),nav.nextSibling);
   window.FIGLAB={name:u[1],mode:"",modes:u[2]||null,t:m}}},
 ready:function(){if(this.run)document.querySelector('.fg-tab[data-tab="quiz"]').click()}};
(function wait(){box=document.querySelector(".sn-wrap .sn-quiz.sn-mix");nav=document.querySelector(".sn-wrap .mx-tabs");
 if(!box||!box.querySelector(".sn-choices button")){if(n++<200)setTimeout(wait,50);return}
 var s=el("script",{src:"/common/js/fig-main.js?v="+VER});document.head.appendChild(s)})();
})();
