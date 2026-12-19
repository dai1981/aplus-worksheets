/* Search bar of the country and home pages (inc/tools.php finder_box and the pages in site/top).
   A click opens a list of everything on the page, by subject; typing narrows it. The list is made from the links of the page,
   so it needs no change when a link is added. The skills of the country come from api/find.php when the box is first used. */
(function () {
  var B = document.querySelector(".apf"); if (!B) return;
  var I = B.querySelector("input"), L = B.querySelector(".apf-l"), Q = B.querySelector(".apf-p"), TA = "", X = B.querySelector(".apf-x"), AL = B.querySelector(".apf-a"), P = "/worksheets/", D = {}, at = -1, MAX = 40;
  function nz(s) { s = String(s).toLowerCase().replace(/đ/g, "d").replace(/ł/g, "l").replace(/ø/g, "o").replace(/ı/g, "i").replace(/ß/g, "ss").replace(/æ/g, "ae"); return /[\u0e00-\u0e7f\uac00-\ud7af]/.test(s) ? s.normalize("NFC") : s.normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/[’‘'`]/g, ""); }
  function tx(e) { return e ? e.textContent.replace(/\s+/g, " ").trim() : ""; }
  function first(e) {                                 // words of a heading without its <small>
    if (!e) return ""; var s = ""; for (var n = e.firstChild; n; n = n.nextSibling) if (!(n.nodeType === 1 && n.nodeName === "SMALL")) s += n.textContent; return s.replace(/\s+/g, " ").trim();
  }
  var base = null, G = [];                            // G: [{t: heading, h: link, a: [items]}] in the order of the page
  function page() {
    var o = [], seen = {}, by = {}, head = first(document.querySelector("main h1")), c1 = null, cn = "";
    function group(k, t, h, c) { if (!by[k]) { by[k] = { t: t, h: h, c: c, a: [] }; G.push(by[k]); } return by[k]; }
    Array.prototype.forEach.call(document.querySelectorAll("main h2, main h3, main a[href], main .wt-cty b, main .hm-std b"), function (a) {
      if (a.nodeName === "B") { cn = tx(a); if (c1 === null) c1 = cn; return; }      // name of the country or state above its subjects
      if (a.nodeName !== "A") { head = first(a); return; }
      var h = a.getAttribute("href");
      if (!/^\/(?!\/)/.test(h) && !/\bscard\b/.test(a.className) || h.indexOf("/mailform") === 0 || B.contains(a)) return;
      var tile = a.closest(".wt,.hm-t"), tool = !!a.closest(".apt"), it, g;
      if (tile) {                                     // a subject with its grades
        var cty = tile.closest(".mc,.hm-cty"), th = tile.querySelector(".wt-h,.hm-th"), sn = first(tile.querySelector(".wt-n,.hm-tn"));
        var gt = sn + (cn && cn !== c1 ? " · " + cn : "");
        g = group(th.getAttribute("href"), gt, th.getAttribute("href"), cty);
        it = a === th ? { t: gt, m: "", c: "", hd: 1 } : { t: tx(a), m: "", c: gt };
      } else {
        var b = a.querySelector("b"), sp = b && b.parentNode.querySelector("span:not(.apf-tt)"), t = b ? tx(b) : tx(a);
        if (a.closest("h2,h3") || !t || t.length > 80) return;
        if (tool) sp = a.querySelector("i");
        g = group("h:" + head, head, ""); it = { t: t, m: tx(sp), c: head };
      }
      if (seen[h]) return; seen[h] = 1;
      it.h = h; it.k = tool ? 1 : 0; it.n = nz(it.t); it.a = nz(it.t + " " + it.c + " " + it.m); o.push(it); if (!it.hd) g.a.push(it);
    });
    return o;
  }
  function init() { if (!base) base = page(); }
  function load(cc) {
    if (!cc || D[cc]) return; D[cc] = [];
    fetch(P + "api/find.php?c=" + encodeURIComponent(cc)).then(function (r) { return r.ok ? r.json() : null; }).then(function (j) {
      if (!j) return; var o = [];
      Object.keys(j.g).forEach(function (p) { o.push({ t: j.g[p], m: "", c: "", h: P + p, k: 0, n: nz(j.g[p]), a: nz(j.g[p]) }); });
      j.u.forEach(function (x) {                      // x: [title, path of the grade, slug]
        var m = j.g[x[1]] || "", s = j.g[x[1].split("/").slice(0, 2).join("/") + "/"] || "", e = " · " + s;
        o.push({ t: x[0], m: s && m.slice(-e.length) === e ? m.slice(0, -e.length) : m, c: s, h: P + x[1] + x[2] + "/", k: 2, n: nz(x[0]), a: nz(x[0] + " " + m) });
      });
      D[cc] = o; if (!Q.hidden && I.value.trim()) show();
    }).catch(function () { delete D[cc]; });
  }
  function find(q) {
    var T = nz(q).split(/[\s·,]+/).filter(Boolean), c0 = (B.getAttribute("data-cc") || "").split(","); if (!T.length) return [];
    init();
    var A = base.concat(D[B.getAttribute("data-cc")] || []), seen = {}, o = [];
    function has(x, w) { return x.a.indexOf(w) >= 0 || (w.length > 4 && /s$/.test(w) && x.a.indexOf(w.slice(0, -1)) >= 0); }
    for (var i = 0; i < A.length; i++) {
      var x = A[i], ok = true; for (var j = 0; j < T.length; j++) if (!has(x, T[j])) { ok = false; break; }
      if (!ok) continue;
      var p = x.n.indexOf(T[0]), s = (p === 0 ? 0 : p > 0 && /[^a-z0-9]/.test(x.n.charAt(p - 1)) ? 20 : p > 0 ? 40 : 60) + (x.k === 2 ? 6 : x.k) + Math.min(x.t.length, 60) / 12;
      if (c0.length > 1 && x.k !== 1 && x.h.indexOf(P) === 0 && x.h.indexOf(P + c0[0] + "/") !== 0) s += 3;      // the first country of the page comes first
      if (x.n === T.join(" ")) s -= 50;
      o.push([s, x]);
    }
    o.sort(function (a, b) { return a[0] - b[0]; });
    return o.map(function (y) { return y[1]; }).filter(function (y) { if (seen[y.h]) return false; return seen[y.h] = 1; });
  }
  window.apFind = find;
  var no = 0;
  function el(n, c, t) { var e = document.createElement(n); if (c) e.className = c; if (t !== undefined) e.textContent = t; return e; }
  function opt(a, h) { a.href = h; a.id = "apf-" + no++; a.setAttribute("role", "option"); a.tabIndex = -1; return a; }
  function row(x, w, chip) {
    var a = opt(el("a", "apf-i"), x.h), s = el("span"), b = el("b"), p = w && x.n.length === x.t.length ? x.n.indexOf(w) : -1;
    if (p >= 0) { b.appendChild(document.createTextNode(x.t.slice(0, p))); b.appendChild(el("mark", "", x.t.slice(p, p + w.length))); b.appendChild(document.createTextNode(x.t.slice(p + w.length))); } else b.textContent = x.t;
    s.appendChild(b); if (x.m) s.appendChild(el("small", "", x.m)); a.appendChild(s);
    if (chip && x.c && x.c !== x.t) a.appendChild(el("em", "", x.c)); return a;
  }
  function hits(q) {
    var r = find(q), w = nz(q).split(/[\s·,]+/).filter(Boolean)[0] || "", g = el("div", "apf-g w");
    if (!r.length) { L.appendChild(el("p", "", B.getAttribute("data-none"))); return; }
    L.appendChild(el("p", "n", r.length > MAX ? "1–" + MAX + " / " + r.length : String(r.length)));
    r.slice(0, MAX).forEach(function (x) { g.appendChild(row(x, w, 1)); }); L.appendChild(g);
  }
  function all() {
    init();
    G.forEach(function (g) {
      if (!g.a.length && !g.h || g.c && !g.c.offsetParent) return;      // only the country that is open; typing searches the others too
      var d = el("div", "apf-h"), t = g.h ? opt(el("a"), g.h) : el("span"), w = g.a.some(function (x) { return x.m || x.t.length > 26; });
      t.appendChild(document.createTextNode(g.t)); if (g.h) t.insertAdjacentHTML("beforeend", '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg>');
      d.appendChild(t); L.appendChild(d); if (!g.a.length) return;
      var l = el("div", "apf-g" + (w ? " w" : "")); g.a.forEach(function (x) { l.appendChild(row(x, "", 0)); }); L.appendChild(l);
    });
    if (!L.firstChild) L.appendChild(el("p", "", B.getAttribute("data-none")));
  }
  /* the list never fills the screen: there is always room under it to tap, also above the keyboard of a phone */
  function fit() {
    if (Q.hidden) return; var v = window.visualViewport, H = v ? v.height : innerHeight, b = B.getBoundingClientRect().bottom - (v ? v.offsetTop : 0), ph = innerWidth < 700;
    Q.style.maxHeight = Math.max(190, Math.min(H - Math.max(b, 60) - 8 - (ph ? 64 : 40), ph ? 400 : 480)) + "px";
  }
  function close() { Q.hidden = true; B.classList.remove("on"); AL.textContent = TA; AL.setAttribute("aria-expanded", "false"); I.setAttribute("aria-expanded", "false"); I.removeAttribute("aria-activedescendant"); at = -1; }
  function show() {
    var q = I.value.trim(), was = Q.hidden; at = -1; no = 0; L.textContent = ""; X.hidden = !I.value; I.removeAttribute("aria-activedescendant");
    load(B.getAttribute("data-cc")); if (q) hits(q); else all();
    Q.hidden = false; B.classList.add("on"); AL.textContent = AL.getAttribute("data-close"); AL.setAttribute("aria-expanded", "true"); I.setAttribute("aria-expanded", "true"); L.scrollTop = 0;
    if (was && innerWidth < 700) { var y = B.getBoundingClientRect().top; if (y > 60) scrollTo({ top: scrollY + y - 10, behavior: "smooth" }); }
    fit(); setTimeout(fit, 450);      // phone: room for the list above the keyboard
  }
  function mark(n) { var A = L.querySelectorAll("a"); if (!A.length) return; if (at >= 0) A[at].removeAttribute("aria-selected"); at = (n + A.length) % A.length; A[at].setAttribute("aria-selected", "true"); A[at].scrollIntoView({ block: "nearest", behavior: "instant" }); I.setAttribute("aria-activedescendant", A[at].id); }
  I.addEventListener("focus", function () { if (Q.hidden) show(); });
  I.addEventListener("click", function () { if (Q.hidden) show(); });
  I.addEventListener("input", show);
  TA = AL.textContent;
  function shut() { close(); I.blur(); }
  AL.addEventListener("click", function () { if (!Q.hidden) { shut(); return; } I.value = ""; X.hidden = true; show(); });      // no focus: the keyboard of a phone stays closed
  B.querySelector(".apf-c").addEventListener("click", shut);
  B.addEventListener("click", function (e) { if (e.target === B) shut(); });      // the dark area around the list
  L.addEventListener("touchmove", function () { if (document.activeElement === I) I.blur(); }, { passive: true });      // scrolling the list puts the keyboard away
  if (window.visualViewport) visualViewport.addEventListener("resize", fit); addEventListener("resize", fit); addEventListener("scroll", fit, { passive: true });
  X.addEventListener("click", function () { I.value = ""; show(); I.focus(); });
  B.addEventListener("keydown", function (e) {
    if (e.key === "Escape") { close(); return; }
    if (e.target !== I || e.isComposing) return;
    if (e.key === "ArrowDown") { e.preventDefault(); if (Q.hidden) show(); else mark(at + 1); } else if (e.key === "ArrowUp") { e.preventDefault(); mark(at < 0 ? -1 : at - 1); }
    else if (e.key === "Enter") { e.preventDefault(); var A = L.querySelectorAll("a"), x = at >= 0 ? A[at] : I.value.trim() ? A[0] : null; if (x && !Q.hidden) location.href = x.href; }
  });
  document.addEventListener("click", function (e) { if (!B.contains(e.target)) close(); });
  B.addEventListener("focusout", function (e) { if (e.relatedTarget && !B.contains(e.relatedTarget)) close(); });
})();

/* the game and tool lists (<section class="apt-s" data-more>): the most opened first (api/pop.php), the first 8 shown, the rest behind "More games ▼" */
(function () {
  var S = document.querySelectorAll(".apt-s[data-more]"); if (!S.length) return;
  var src = (document.currentScript && document.currentScript.src) || "", api = src ? src.replace(/assets\/find\.js.*$/, "api/pop.php?a=p") : "/worksheets/api/pop.php?a=p", SHOW = 8;
  function slug(li) { var a = li.querySelector("a"), m = a && /\/tools\/[^\/]+\/([^\/]+)\//.exec(a.getAttribute("href") || ""); return m ? m[1] : ""; }
  function fold(sec) { var ul = sec.querySelector("ul.apt"); if (!ul) return; var li = ul.children, old = sec.querySelector(".apt-more"); if (old) old.remove();
    var cols = (getComputedStyle(ul).gridTemplateColumns || "").split(" ").filter(Boolean).length || 3; SHOW = cols * (cols >= 5 ? 2 : 3);
    if (li.length <= SHOW + 2) return; for (var i = 0; i < li.length; i++) li[i].hidden = i >= SHOW; if (li.length <= SHOW) return;
    var b = document.createElement("button"), open = false; b.type = "button"; b.className = "apt-more"; b.setAttribute("aria-expanded", "false");
    function lab() { b.innerHTML = ""; b.appendChild(document.createTextNode(open ? sec.getAttribute("data-less") : sec.getAttribute("data-more") + " (" + (li.length - SHOW) + ")")); var s = document.createElementNS("http://www.w3.org/2000/svg", "svg"); s.setAttribute("viewBox", "0 0 24 24"); s.setAttribute("aria-hidden", "true"); s.innerHTML = '<path d="M6 9l6 6 6-6" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>'; b.appendChild(s); }
    b.onclick = function () { open = !open; for (var i = SHOW; i < li.length; i++) li[i].hidden = !open; b.classList.toggle("on", open); b.setAttribute("aria-expanded", open); lab(); if (!open) sec.scrollIntoView({ block: "nearest" }); };
    lab(); ul.insertAdjacentElement("afterend", b); }
  function sort(pop) { Array.prototype.forEach.call(S, function (sec) { var ul = sec.querySelector("ul.apt"); if (!ul) return; var li = Array.prototype.slice.call(ul.children), n = li.length;
      li.map(function (x, i) { var k = slug(x), c = k && pop[k] || 0; return [x, c + (n - i) * 0.001 + (k ? 0 : 1e9)]; })          // the grade calculator (no slug) stays first, ties keep the old order
        .sort(function (a, b) { return b[1] - a[1]; }).forEach(function (p) { ul.appendChild(p[0]); }); fold(sec); }); }
  Array.prototype.forEach.call(S, fold);
  try { fetch(api).then(function (r) { return r.ok ? r.json() : null; }).then(function (j) { if (j && typeof j === "object" && Object.keys(j).length) sort(j); }).catch(function () {}); } catch (e) {}
})();
/* Back-to-top button: appears softly after scrolling down, scrolls up with a slow start */
(function () {
  if (window.__apTop) return; window.__apTop = 1;
  var d = document, w = window;
  function init() {
    if (d.getElementById("ap-top")) return;
    var st = d.createElement("style");
    st.textContent = "#ap-top{position:fixed;right:18px;bottom:22px;z-index:50;width:52px;height:52px;border-radius:50%;border:0;background:#006633;color:#fff;cursor:pointer;display:flex;align-items:center;justify-content:center;box-shadow:0 8px 22px rgba(0,60,30,.32);opacity:0;transform:translateY(18px) scale(.8);pointer-events:none;transition:opacity .7s cubic-bezier(.22,1,.36,1),transform .7s cubic-bezier(.22,1,.36,1),background .2s}"
      + "#ap-top.on{opacity:.94;transform:none;pointer-events:auto}#ap-top.on:hover{background:#004d26;opacity:1}#ap-top:focus-visible{outline:3px solid #f0a500;outline-offset:2px}"
      + "#ap-top svg{width:26px;height:26px;fill:none;stroke:currentColor;stroke-width:2.8;stroke-linecap:round;stroke-linejoin:round;transition:transform .3s}#ap-top:hover svg{transform:translateY(-2px)}"
      + "@media(max-width:600px){#ap-top{right:14px;bottom:16px;width:48px;height:48px}}@media print{#ap-top{display:none}}"
      + "@media(prefers-reduced-motion:reduce){#ap-top{transition:opacity .2s}}";
    d.head.appendChild(st);
    var b = d.createElement("button");
    b.id = "ap-top"; b.type = "button";
    var lab = ({ja: "トップへ戻る", de: "Nach oben", fr: "Haut de page", es: "Volver arriba", it: "Torna su", pt: "Voltar ao topo", nl: "Naar boven", pl: "Do góry", sv: "Till toppen", nb: "Til toppen", da: "Til toppen", tr: "Başa dön", id: "Kembali ke atas", vi: "Lên đầu trang", th: "กลับขึ้นด้านบน", ko: "맨 위로", zh: "回到顶部"})[(d.documentElement.lang || "en").slice(0, 2)] || "Back to top";
    b.setAttribute("aria-label", lab); b.title = lab;
    b.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 19V6M6 11l6-6 6 6"/></svg>';
    d.body.appendChild(b);
    var shown = false, tick = false;
    function check() {
      tick = false;
      if (anim) return;
      var on = (w.pageYOffset || d.documentElement.scrollTop) > 800;
      if (on !== shown) { shown = on; b.classList.toggle("on", on); }
    }
    w.addEventListener("scroll", function () { if (!tick) { tick = true; w.requestAnimationFrame(check); } }, {passive: true});
    check();
    var anim = 0;
    function stop() { if (anim) { w.cancelAnimationFrame(anim); anim = 0; d.documentElement.style.scrollBehavior = ""; check(); } }
    ["wheel", "touchstart", "keydown"].forEach(function (e) { w.addEventListener(e, stop, {passive: true}); });
    b.addEventListener("click", function () {
      stop();
      var y0 = w.pageYOffset || d.documentElement.scrollTop;
      if (y0 <= 0) return;
      shown = false; b.classList.remove("on"); b.blur();
      if (w.matchMedia && w.matchMedia("(prefers-reduced-motion: reduce)").matches) { w.scrollTo(0, 0); return; }
      var dur = Math.min(1300, 650 + y0 * 0.06), t0 = null;
      d.documentElement.style.scrollBehavior = "auto";
      function ease(t) { return t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; }
      function step(now) {
        if (t0 === null) t0 = now;
        var t = Math.min(1, (now - t0) / dur);
        w.scrollTo(0, Math.round(y0 * (1 - ease(t))));
        if (t < 1) anim = w.requestAnimationFrame(step); else { anim = 0; d.documentElement.style.scrollBehavior = ""; check(); }
      }
      anim = w.requestAnimationFrame(step);
    });
  }
  if (d.readyState === "loading") d.addEventListener("DOMContentLoaded", init); else init();
})();

