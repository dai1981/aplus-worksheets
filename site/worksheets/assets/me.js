/*! Aplus worksheets  /worksheets/assets/me.js
 *  My progress page (/worksheets/me/). Words: window.ME_T (inc/me_text.php). Data: api/me.php.
 *  The key of this device and the transfer code come from ws.js (window.WSME, localStorage ws:me).
 */
(function () {
  "use strict";
  var M = window.ME_T || {}, W = window.WSME, app = document.getElementById("me-app");
  if (!app || !W) return;
  var API = "/worksheets/api/me.php", L = M.lang || "en", QR_SRC = "https://cdnjs.cloudflare.com/ajax/libs/qrcode-generator/1.4.4/qrcode.min.js";
  var NF = window.Intl ? new Intl.NumberFormat(L) : null;
  function t(k, map) {
    var s = M[k] != null ? String(M[k]) : k;
    if (map) for (var m in map) s = s.split("{" + m + "}").join(map[m]);
    return s;
  }
  function esc(x) { return String(x).replace(/[&<>"']/g, function (m) { return "&#" + m.charCodeAt(0) + ";"; }); }
  function num(n) { return NF ? NF.format(n) : String(n); }
  function pct(a, b) { return b ? Math.round(a / b * 100) : 0; }
  function pad(n) { return (n < 10 ? "0" : "") + n; }
  function ymd(d) { return d.getFullYear() + "-" + pad(d.getMonth() + 1) + "-" + pad(d.getDate()); }
  function dateOf(s) { var p = s.split("-"); return new Date(+p[0], +p[1] - 1, +p[2]); }
  function shortDate(d) {
    try { return d.toLocaleDateString(L, { month: "short", day: "numeric" }); } catch (e) { return (d.getMonth() + 1) + "/" + d.getDate(); }
  }
  function codeFmt(c) { return String(c || "").replace(/(.{4})(?=.)/g, "$1-"); }
  function param(k) { var m = new RegExp("[?&]" + k + "=([^&#]*)").exec(location.search); return m ? decodeURIComponent(m[1]) : ""; }
  function post(body, cb) {
    fetch(API, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) })
      .then(function (r) { return r.json(); }).then(cb, function () { cb(null); });
  }
  function meUrl(extra) {
    return location.origin + "/worksheets/me/?" + (L !== "en" ? "lang=" + encodeURIComponent(L) + "&" : "") + extra;
  }

  // ------------------------------------------------------------ start
  var retried = false;
  function start() {
    W.ensure(false, function (me) {
      if (!me) return draw(null, null);
      try { if ((JSON.parse(localStorage.getItem("ws:meq") || "[]") || []).length) { W.flush(); return setTimeout(function () { load(me); }, 900); } } catch (e) {}
      load(me);
    });
  }
  function load(me) {
    post({ a: "get", k: me.k, lang: L }, function (d) {
      if (d && d.err === "key" && !retried) {           // this device is not known any more
        retried = true;
        try { localStorage.removeItem("ws:me"); } catch (e) {}
        return start();
      }
      if (!d || d.err) { app.innerHTML = '<p class="me-err">' + esc(t("err")) + "</p>"; return; }
      if (d.c && d.c !== me.c) W.set({ k: me.k, c: d.c });
      draw(d, me);
    });
  }

  // ------------------------------------------------------------ the page
  function draw(d, me) {
    var h = "";
    if (!d || !d.units.length) {
      h += '<div class="me-empty"><p>' + esc(t("empty")) + '</p><p><a class="me-btn" href="' + esc(M.home || "/worksheets/") + '">' + esc(t("find")) + "</a></p></div>";
    } else {
      h += stats(d) + chart(d) + weak(d) + (d.units.length > 3 ? recent(d) : "") + byGrade(d);
    }
    if (me && me.c) h += codeBox(me.c);
    h += linkForm();
    app.innerHTML = h;
    bind(me);
    if (me && me.c) qr(me.c);
  }

  function unitStat(u, N) {
    var ok = 0, n = 0, last = 0, cleared = 0;
    u.sc.forEach(function (s) {
      ok += s[6]; n += s[7]; if (s[8] > last) last = s[8];
      if (s[0] >= 1 && s[0] <= N && s[2] > 0 && s[1] / s[2] >= 0.8) cleared++;
    });
    return { ok: ok, n: n, acc: pct(ok, n), last: last, cleared: cleared };
  }
  function units(d) {
    return d.units.map(function (u) {
      var g = d.grades[u.g] || ["", "", 0, 10], s = unitStat(u, g[3]);
      s.u = u; s.g = g; s.N = g[3];
      return s;
    });
  }
  function dayMap(d) { var m = {}; d.days.forEach(function (x) { m[x[0]] = x; }); return m; }
  function streak(d) {
    var m = dayMap(d), dt = new Date(), n = 0;
    if (!m[ymd(dt)]) dt.setDate(dt.getDate() - 1);
    while (m[ymd(dt)] && m[ymd(dt)][1] > 0) { n++; dt.setDate(dt.getDate() - 1); }
    return n;
  }
  function tile(v, k) { return '<div class="me-tile"><b>' + esc(v) + "</b><span>" + esc(t(k)) + "</span></div>"; }
  function stats(d) {
    var U = units(d), ok = 0, m = dayMap(d), td = m[ymd(new Date())];
    U.forEach(function (s) { ok += s.ok; });
    return '<div class="me-tiles">' + tile(num(ok), "total") + tile(num(U.length), "skills")
         + tile(num(streak(d)), "streak") + tile(num(td ? td[1] : 0), "today") + "</div>";
  }
  function chart(d) {
    var m = dayMap(d), bars = [], max = 1, i, dt;
    for (i = 29; i >= 0; i--) {
      dt = new Date(); dt.setDate(dt.getDate() - i);
      var v = m[ymd(dt)] ? m[ymd(dt)][1] : 0;
      bars.push([dt, v]); if (v > max) max = v;
    }
    var W0 = 600, H0 = 120, bw = W0 / 30, svg = '<svg class="me-chart" viewBox="0 0 ' + W0 + " " + (H0 + 26) + '" role="img" aria-label="' + esc(t("days30")) + '">';
    bars.forEach(function (b, j) {
      var hh = b[1] ? Math.max(3, Math.round(b[1] / max * H0)) : 0;
      if (hh) svg += '<rect x="' + (j * bw + 2).toFixed(1) + '" y="' + (H0 - hh) + '" width="' + (bw - 4).toFixed(1) + '" height="' + hh + '" rx="3"><title>' + esc(shortDate(b[0]) + ": " + num(b[1])) + "</title></rect>";
    });
    svg += '<line x1="0" y1="' + (H0 + 0.5) + '" x2="' + W0 + '" y2="' + (H0 + 0.5) + '"/>';
    svg += '<text x="2" y="' + (H0 + 22) + '">' + esc(shortDate(bars[0][0])) + '</text><text x="' + (W0 - 2) + '" y="' + (H0 + 22) + '" text-anchor="end">' + esc(t("today")) + "</text>";
    svg += '<text x="2" y="16">' + esc(num(max)) + "</text></svg>";
    return '<section class="me-sec"><h2>' + esc(t("days30")) + "</h2>" + svg + "</section>";
  }
  function href(p) { return "/worksheets/" + p + "/"; }
  function row(s) {
    var w = s.N ? Math.round(s.cleared / s.N * 100) : 0;
    return '<li><a href="' + esc(href(s.u.p)) + '"><span class="me-t">' + esc(s.u.t) + "</span>"
         + '<span class="me-g">' + esc(s.g[0]) + (s.g[1] ? " · " + esc(s.g[1]) : "") + "</span>"
         + '<span class="me-bar"><i style="width:' + w + '%"></i></span>'
         + '<span class="me-n">' + esc(t("sets", { a: s.cleared, n: s.N })) + " · " + esc(t("acc", { p: s.acc })) + "</span></a></li>";
  }
  function weak(d) {
    var W1 = units(d).filter(function (s) { return s.n >= 10 && s.acc < 80; })
                     .sort(function (a, b) { return a.acc - b.acc || b.last - a.last; }).slice(0, 5);
    if (!W1.length) return "";
    return '<section class="me-sec me-weak"><h2>' + esc(t("weak")) + '</h2><p class="me-p">' + esc(t("weakP")) + '</p><ul class="me-list">'
         + W1.map(function (s) { return row(s).replace("</a></li>", '<span class="me-go">' + esc(t("go")) + "</span></a></li>"); }).join("") + "</ul></section>";
  }
  function recent(d) {
    var R = units(d).sort(function (a, b) { return b.last - a.last; }).slice(0, 6);
    return '<section class="me-sec"><h2>' + esc(t("recent")) + '</h2><ul class="me-list">' + R.map(row).join("") + "</ul></section>";
  }
  function byGrade(d) {
    var G = {}, order = [];
    units(d).forEach(function (s) {
      if (!G[s.u.g]) { G[s.u.g] = []; order.push(s.u.g); }
      G[s.u.g].push(s);
    });
    order.sort(function (a, b) { return (d.grades[a] || [0, 0, 0])[2] - (d.grades[b] || [0, 0, 0])[2]; });
    var h = '<section class="me-sec"><h2>' + esc(t("byg")) + '</h2><p class="me-p">' + esc(t("cleared")) + "</p>";
    order.forEach(function (g, i) {
      var L1 = G[g].sort(function (a, b) { return b.last - a.last; }), info = d.grades[g] || [g, ""], ok = 0, n = 0;
      L1.forEach(function (s) { ok += s.ok; n += s.n; });
      h += '<details class="me-grade"' + (i === 0 ? " open" : "") + "><summary><b>" + esc(info[0]) + "</b>" + (info[1] ? " · " + esc(info[1]) : "")
         + '<span class="me-n">' + esc(t("acc", { p: pct(ok, n) })) + "</span></summary>"
         + '<ul class="me-list">' + L1.map(function (s) { return row(s).replace(/<span class="me-g">.*?<\/span>/, ""); }).join("") + "</ul></details>";
    });
    return h + "</section>";
  }
  function codeBox(c) {
    return '<section class="me-sec me-code"><h2>' + esc(t("codeH")) + '</h2><p class="me-p">' + esc(t("codeP")) + "</p>"
         + '<div class="me-code-row"><code>' + esc(codeFmt(c)) + '</code><button type="button" class="me-btn" data-copy="' + esc(codeFmt(c)) + '">' + esc(t("copy")) + "</button></div>"
         + '<div class="me-qr" hidden><div class="me-qr-img"></div><p>' + esc(t("qr")) + "</p></div></section>";
  }
  function linkForm() {
    var pre = param("code").replace(/[^A-Za-z0-9-]/g, "").toUpperCase();
    return '<section class="me-sec me-link" id="me-link"><h2>' + esc(t("linkH")) + '</h2><p class="me-p">' + esc(t("linkP")) + "</p>"
         + '<form class="me-form" autocomplete="off"><input type="text" name="code" maxlength="20" inputmode="text" autocapitalize="characters" spellcheck="false" placeholder="'
         + esc(t("ph")) + '" value="' + esc(pre) + '" aria-label="' + esc(t("codeH")) + '"><button type="submit" class="me-btn">' + esc(t("use")) + "</button></form>"
         + '<p class="me-msg" hidden></p></section>';
  }

  // ------------------------------------------------------------ buttons
  function bind(me) {
    var cp = app.querySelector("[data-copy]");
    if (cp) cp.addEventListener("click", function () {
      var v = cp.getAttribute("data-copy");
      var done = function () { cp.textContent = t("copied"); setTimeout(function () { cp.textContent = t("copy"); }, 1800); };
      if (navigator.clipboard) navigator.clipboard.writeText(v).then(done, done); else done();
    });
    var f = app.querySelector(".me-form"), msg = app.querySelector(".me-msg");
    if (param("code")) { try { app.querySelector("#me-link").scrollIntoView({ block: "center" }); } catch (e) {} }
    f.addEventListener("submit", function (e) {
      e.preventDefault();
      var code = f.code.value.replace(/[^A-Za-z0-9]/g, "").toUpperCase(), btn = f.querySelector("button");
      if (code.length !== 12) { msg.hidden = false; msg.className = "me-msg bad"; msg.textContent = t("bad"); return; }
      btn.disabled = true;
      post({ a: "link", code: code, k: me ? me.k : undefined }, function (r) {
        btn.disabled = false;
        msg.hidden = false;
        if (!r || !r.k) { msg.className = "me-msg bad"; msg.textContent = t(r && r.err === "code" ? "bad" : "err"); return; }
        W.set({ k: r.k, c: r.c });
        try { history.replaceState(null, "", location.pathname + (L !== "en" ? "?lang=" + encodeURIComponent(L) : "")); } catch (x) {}
        msg.className = "me-msg ok"; msg.textContent = t("ok");
        setTimeout(start, 1200);
      });
    });
  }
  // QR code of this page with the code filled in (scan it with the other device)
  function qr(c) {
    var box = app.querySelector(".me-qr"), img = box && box.querySelector(".me-qr-img");
    if (!box) return;
    function make() {
      try {
        var q = window.qrcode(0, "M");
        q.addData(meUrl("code=" + c));
        q.make();
        img.innerHTML = q.createSvgTag({ cellSize: 4, margin: 2, scalable: true });
        box.hidden = false;
      } catch (e) { /* no QR: the code is enough */ }
    }
    if (window.qrcode) return make();
    var s = document.createElement("script");
    s.src = QR_SRC; s.async = true; s.onload = make;
    document.head.appendChild(s);
  }

  start();
})();
