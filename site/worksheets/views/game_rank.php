<?php
/* Ranking of one learning game: /worksheets/tools/{lang}/{slug}/ranking/
   Where you stand, first of all: in your area when one is chosen (mq:area, shared with the quizzes), else in your country; the wider places follow.
   It is not a contest between countries. Everything is drawn by the script at the end from this device's last result
   (localStorage gm:last:{game}) and api/game.php (a=b reads; a=s with nop when the country or the area is changed here).
   Words: the game's own words (inc/tools/{lang}.json: rk_*, bt_players, avg, best). No DB in this view. */
require_once __DIR__ . '/../inc/tools.php';
require_once __DIR__ . '/../inc/home_text.php';
$TL = tool_langs();
$code = $seg[1]; $slug = $seg[2]; $X = tool_text($code); $t = $X['tools'][$slug]; $u = $X['u'];
$uil = $TL[$code][0]; $hlang = $TL[$code][1];
T(array($uil));
$path = 'tools/' . $code . '/' . $slug . '/';
$title = $t['n'] . ': ' . $u['rk_t'];
$crumbs = array(array(T('worksheets'), ''), array($X['btn'], 'tools/' . $code . '/'), array($t['n'], $path), array($u['rk_t'], $path . 'ranking/'));
page_head(array('lang' => $hlang, 'title' => $title . ' | ' . SITE_NAME, 'desc' => $t['d'], 'canonical' => $path . 'ranking/', 'sheet' => true, 'noindex' => true,
                'body_class' => 'ws-page at-page', 'head' => tools_css() . '<link rel="stylesheet" href="' . url('assets/tools.css') . '?v=' . TOOLS_VER . "\">\n"));
site_header($crumbs);
$cup = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 3h10v3h3v2a5 5 0 0 1-4.6 5A5 5 0 0 1 13 15.9V18h3v3H8v-3h3v-2.1A5 5 0 0 1 8.6 13 5 5 0 0 1 4 8V6h3Zm-1 5a3 3 0 0 0 1 2.2V8Zm12 0h-1v2.2A3 3 0 0 0 18 8Z" fill="#d4a017"/></svg>';
?>
<main class="sn-wrap">
<h1 class="at-h1 gr-h1"><?= $cup ?><span><?= h($title) ?></span></h1>
<div class="gr" lang="<?= h($hlang) ?>">
<div class="gr-me" aria-live="polite"></div>
<p class="gr-none" hidden><?= h($u['rk_none']) ?></p>
<div class="gr-ar" hidden></div>
<a class="gr-play" href="<?= url($path) ?>"><?= tool_icon($slug) ?><span><?= h($t['n']) ?></span><svg class="ar" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg></a>
</div>
</main>
<script>
(function () {
  var R = document.querySelector(".gr"), G = <?= json_encode($slug) ?>, LG = <?= json_encode($hlang) ?>, API = <?= json_encode(url('api/game.php'), JSON_UNESCAPED_SLASHES) ?>,
      U = <?= json_encode(array('w' => $u['rk_world'], 'top' => $u['rk_top'], 'no' => $u['rk_no'], 'mine' => $u['rk_best'], 'cty' => $u['rk_cty'], 'pl' => $u['bt_players'], 'avg' => $u['avg'], 'best' => $u['best']), JSON_UNESCAPED_UNICODE | JSON_HEX_TAG) ?>;
  var RKC = "us gb au ca sg tw ph za de in fr it br es mx kr cn id tr ch se ng vn nl pl be ar th jp at ie nz no dk my".split(" ");
  var me = R.querySelector(".gr-me"), ar = R.querySelector(".gr-ar"), GEO = null, busy = 0;
  function el(t, c, x) { var e = document.createElement(t); if (c) e.className = c; if (x != null) e.textContent = x; return e; }
  function nf(x, d) { try { return Number(x).toLocaleString(LG, { minimumFractionDigits: 0, maximumFractionDigits: d || 0 }); } catch (e) { return String(x); } }
  var dn = null; try { dn = new Intl.DisplayNames([LG], { type: "region" }); } catch (e) {}
  function cn(c) { try { return dn ? dn.of(c.toUpperCase()) : c.toUpperCase(); } catch (e) { return c.toUpperCase(); } }
  function ls(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }
  function li() { var l = LG.toLowerCase(); return /^zh-(cn|hans)/.test(l) ? 9 : /^zh/.test(l) ? 2 : /^ko/.test(l) ? 8 : /^id/.test(l) ? 10 : /^tr/.test(l) ? 11 : /^sv/.test(l) ? 12 : /^vi/.test(l) ? 13 : /^de/.test(l) ? 3 : /^fr/.test(l) ? 4 : /^it/.test(l) ? 5 : /^es/.test(l) ? 6 : /^pt/.test(l) ? 7 : 1; }
  function rgn(c, nm) { var p = String(nm).split("|"); return p.length < 2 ? p[0] : ((c.nl || [0]).indexOf(li()) >= 0 ? p[0] : p[1]); }
  function area() { try { var a = JSON.parse(ls("mq:area") || "null"); if (a && a.cc) { var c = String(a.cc).split("-")[0]; return { cc: c === "uk" ? "gb" : c, rg: a.rg || "" }; } } catch (e) {} return null; }
  // this device: the last result of the game, the country (as on the game page: gm:cc, mq:area, browser language) and the area (mq:area)
  var last = null; try { last = JSON.parse(ls("gm:last:" + G) || "null"); } catch (e) {}
  function myCC() { var c = ls("gm:cc") || "", a = area(); if (!c && a) c = a.cc; if (c === "uk") c = "gb";
    if (!c) (navigator.languages || [navigator.language || ""]).some(function (l) { var m = /-([A-Za-z]{2})$/.exec(l || ""); if (m) { c = m[1].toLowerCase(); return true; } });
    return /^[a-z]{2}$/.test(c) ? c : ""; }
  function myRG(cc) { var a = area(); return a && cc && a.cc === cc && /^[A-Z0-9]{1,3}$/.test(a.rg) ? a.rg : ""; }
  if (!last || last.b == null) { R.querySelector(".gr-none").hidden = false; return; }

  // one place: x = [rank, players, average best, best]
  function pct(x) { return Math.max(1, Math.ceil(x[0] / x[1] * 100)); }
  function no(x) { return U.no.replace("%a", nf(x[0])).replace("%b", nf(x[1])); }
  function bar(x) { var b = el("span", "bar"), i = el("i"); i.style.width = Math.max(4, Math.round(100 * (1 - (x[0] - 1) / x[1]))) + "%"; b.appendChild(i); return b; }
  function draw(j, cc, rg) {
    var L = [], c = GEO && GEO.c[cc], rn = "";
    if (c && rg) c.r.forEach(function (r) { if (r[0] === rg) rn = rgn(c, r[1]); });
    if (j.r) L.push([rn || rg, j.r]);
    if (j.c && cc) L.push([cn(cc), j.c]);
    L.push([U.w, j.w]);
    me.textContent = "";
    var p = L[0], x = p[1], hero = el("div", "gr-hero");
    hero.appendChild(el("p", "a", p[0]));
    hero.appendChild(el("p", "bg", x[1] >= 10 ? U.top.replace("%s", pct(x) + "%") : no(x)));
    if (x[1] >= 10) hero.appendChild(el("p", "sub", no(x)));
    hero.appendChild(bar(x));
    hero.appendChild(el("p", "mine", U.mine + ": " + nf(j.b)));
    me.appendChild(hero);
    if (x.length > 3) {                                    // the same place in numbers: players, average best, best
      var st = el("div", "gr-st");
      [[nf(x[1]), U.pl], [nf(x[2], 1), U.avg], [nf(x[3]), U.best]].forEach(function (v) { var d = el("div"); d.appendChild(el("b", "", v[0])); d.appendChild(el("span", "", v[1])); st.appendChild(d); });
      me.appendChild(st);
    }
    if (L.length > 1) {                                    // the wider places, smaller
      var ol = el("ol", "gr-w");
      L.slice(1).forEach(function (q) { var l = el("li"); l.appendChild(el("span", "lb", q[0])); l.appendChild(el("b", "", q[1][1] >= 10 ? U.top.replace("%s", pct(q[1]) + "%") : ""));
        l.appendChild(el("small", "", no(q[1]))); l.appendChild(bar(q[1])); ol.appendChild(l); });
      me.appendChild(ol);
    }
  }
  // choose the country and the area (kept on this device; the area is the one the quizzes use)
  function pick(cc, rg) {
    ar.textContent = ""; ar.hidden = false;
    function sel(opts, v, lab, f) { var s = el("select"), l = el("label"); opts.forEach(function (o) { var p = el("option", "", o[1]); p.value = o[0]; if (o[0] === v) p.selected = true; s.appendChild(p); });
      s.onchange = function () { f(s.value); }; l.appendChild(el("span", "", lab)); l.appendChild(s); ar.appendChild(l); }
    var list = RKC.slice(); if (cc && list.indexOf(cc) < 0) list.push(cc);
    list.sort(function (a, b) { return cn(a).localeCompare(cn(b), LG); });
    sel([["", "—"]].concat(list.map(function (c) { return [c, cn(c)]; })), cc, U.cty, function (v) { try { localStorage.setItem("gm:cc", v); } catch (e) {} load(true); });
    var c = GEO && GEO.c[cc];
    if (c && c.r && c.r.length > 1) sel([["", "—"]].concat(c.r.map(function (r) { return [r[0], rgn(c, r[1])]; })), rg, c.lv[li()] || c.lv[1], function (v) {
      try { localStorage.setItem("mq:area", JSON.stringify({ cc: cc, rg: v })); } catch (e) {} load(true); });
  }
  function load(changed) {
    var cc = myCC(), rg = myRG(cc), my = ++busy, k = ls("gm:k"), req;
    pick(cc, rg);
    if (changed && k) req = fetch(API, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ a: "s", g: G, m: String(last.m), s: last.b, cc: cc, rg: rg, k: k, nop: 1 }) });
    else req = fetch(API + "?a=b&g=" + encodeURIComponent(G) + "&m=" + encodeURIComponent(last.m) + "&s=" + encodeURIComponent(last.b) + "&cc=" + cc + "&rg=" + rg);
    req.then(function (r) { return r.ok ? r.json() : null; }).then(function (j) { if (my === busy && j && j.w) draw(j, cc, rg); }).catch(function () {});
  }
  if (!window.fetch) return;
  var sc = document.createElement("script");                // names of the areas: one shared list on eigo-duke.com
  sc.src = "https://www.eigo-duke.com/common/js/mq-geo.js?v=20261129a"; sc.async = true;
  sc.onload = sc.onerror = function () { GEO = window.MQ_GEO || null; load(false); };
  document.head.appendChild(sc);
})();
</script>
<?php
echo breadcrumb_ld($crumbs);
site_footer($uil, false);
?>
</body>
</html>
