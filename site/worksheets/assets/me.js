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
  var DATA = null;
  function draw(d, me) {
    DATA = d;
    var h = "";
    if (!d || !d.units.length) {
      h += '<div class="me-empty"><p>' + esc(t("empty")) + '</p><p><a class="me-btn" href="' + esc(M.home || "/worksheets/") + '">' + esc(t("find")) + "</a></p></div>";
    } else {
      h += stats(d) + charts(d) + weak(d) + (d.units.length > 3 ? recent(d) : "") + byGrade(d);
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
  function dur(sec, short) {
    var m = Math.round(sec / 60), h = Math.floor(m / 60);
    if (h) return t("hm", { h: num(h), m: num(m % 60) });
    return t("mm", { m: num(m) });
  }
  function stats(d) {
    var q = 0, okq = 0, qq = 0, sec = 0;
    (d.sub || []).forEach(function (r) { q += r[3] + (r[5] || 0); sec += r[4]; okq += r[2]; qq += r[3]; });
    return '<div class="me-tiles">' + tile(num(q), "tq") + tile(qq ? pct(okq, qq) + "%" : "–", "tacc")
         + tile(dur(sec), "tt") + tile(num(streak(d)), "streak") + "</div>";
  }

  // ------------------------------------------------------------ the two charts: by subject, per day / week / month
  var COLORS = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"], GREY = "#a8a8a8";
  var PER = "d";
  try { PER = localStorage.getItem("ws:mep") || "d"; } catch (e) {}
  if (!/^[dwm]$/.test(PER)) PER = "d";
  function buckets(per) {
    var B = [], i, a, b, now = new Date();
    now = new Date(now.getFullYear(), now.getMonth(), now.getDate());
    if (per === "d") for (i = 6; i >= 0; i--) {
      a = new Date(now); a.setDate(a.getDate() - i); b = new Date(a); b.setDate(b.getDate() + 1);
      B.push({ a: ymd(a), b: ymd(b), lab: i ? numDate(a) : t("today"), tip: shortDate(a) });
    }
    if (per === "w") {
      var mon = new Date(now); mon.setDate(mon.getDate() - (mon.getDay() + 6) % 7);
      for (i = 7; i >= 0; i--) {
        a = new Date(mon); a.setDate(a.getDate() - 7 * i); b = new Date(a); b.setDate(b.getDate() + 7);
        B.push({ a: ymd(a), b: ymd(b), lab: numDate(a) + "–", tip: shortDate(a) + "–" });
      }
    }
    if (per === "m") for (i = 5; i >= 0; i--) {
      a = new Date(now.getFullYear(), now.getMonth() - i, 1); b = new Date(now.getFullYear(), now.getMonth() - i + 1, 1);
      var lab; try { lab = a.toLocaleDateString(L, { month: "short" }); } catch (e) { lab = String(a.getMonth() + 1); }
      B.push({ a: ymd(a), b: ymd(b), lab: lab, tip: lab });
    }
    return B;
  }
  // subjects in a fixed order (most questions ever first): the colour stays with the subject
  function subjects(d) {
    var tot = {}, many = {}, cs = {};
    (d.sub || []).forEach(function (r) { var k = r[1] || "~"; tot[k] = (tot[k] || 0) + r[3] + (r[5] || 0); });
    Object.keys(d.subs || {}).forEach(function (k) { cs[d.subs[k][1]] = 1; });
    var multi = Object.keys(cs).length > 1;
    var K = Object.keys(tot).filter(function (k) { return k !== "~" && d.subs && d.subs[k]; })
                            .sort(function (x, y) { return tot[y] - tot[x] || (x < y ? -1 : 1); });
    var S = {}, list = [];
    K.forEach(function (k, i) {
      if (i < COLORS.length) { S[k] = list.length; list.push({ k: k, c: COLORS[i], n: d.subs[k][0] + (multi ? " · " + d.subs[k][1] : "") }); }
    });
    var oth = list.length;
    list.push({ k: "~", c: GREY, n: t("other") });
    return { of: function (k) { return S[k] != null ? S[k] : oth; }, list: list };
  }
  function agg(d, S, B) {
    var A = B.map(function () { return S.list.map(function () { return { ok: 0, q: 0, okq: 0, qq: 0, sec: 0 }; }); });
    (d.sub || []).forEach(function (r) {
      for (var i = 0; i < B.length; i++) if (r[0] >= B[i].a && r[0] < B[i].b) {
        var c = A[i][S.of(r[1])];
        c.ok += r[2]; c.q += r[3] + (r[5] || 0); c.sec += r[4]; c.okq += r[2]; c.qq += r[3];
        break;
      }
    });
    return A;
  }
  function numDate(d) {
    try { return d.toLocaleDateString(L, { month: "numeric", day: "numeric" }); } catch (e) { return (d.getMonth() + 1) + "/" + d.getDate(); }
  }
  function bars(B, A, S, val, top, sub, aria) {
    // drawn at the width of the page, so the words are the same size on a phone and on a computer
    var W0 = Math.max(300, Math.min(760, app.clientWidth || 600)), H0 = W0 < 500 ? 140 : 180, T0 = 40, n = B.length, bw = W0 / n, max = 0, i;
    A.forEach(function (col) { var v = 0; col.forEach(function (c) { v += val(c); }); if (v > max) max = v; });
    var svg = '<svg class="me-chart" viewBox="0 0 ' + W0 + " " + (T0 + H0 + 30) + '" role="img" aria-label="' + esc(aria) + '">';
    for (i = 0; i < n; i++) {
      var col = A[i], tot = 0, y = T0 + H0, x = i * bw + bw * 0.24, w = bw * 0.52;
      col.forEach(function (c) { tot += val(c); });
      if (tot && max) {
        var hh = Math.max(4, tot / max * H0), segs = [];
        col.forEach(function (c, j) { if (val(c)) segs.push([j, val(c) / tot * hh]); });
        segs.forEach(function (sg, k) {
          var h1 = sg[1], last = k === segs.length - 1, top1 = y - h1;
          var tip = S.list[sg[0]].n + ": " + sub(col[sg[0]]);
          svg += '<path fill="' + S.list[sg[0]].c + '" d="' + seg(x, top1, w, h1, last) + '"><title>' + esc(B[i].tip + " · " + tip) + "</title></path>";
          y = top1;
        });
        var lab = top(col, tot);
        svg += '<text class="me-v" x="' + (x + w / 2).toFixed(1) + '" y="' + (y - (lab[1] ? 19 : 6)).toFixed(1) + '" text-anchor="middle">' + esc(lab[0]) + "</text>";
        if (lab[1]) svg += '<text class="me-v2" x="' + (x + w / 2).toFixed(1) + '" y="' + (y - 5).toFixed(1) + '" text-anchor="middle">' + esc(lab[1]) + "</text>";
      }
      svg += '<text x="' + (i * bw + bw / 2).toFixed(1) + '" y="' + (T0 + H0 + 22) + '" text-anchor="middle">' + esc(B[i].lab) + "</text>";
    }
    svg += '<line x1="0" y1="' + (T0 + H0 + 0.5) + '" x2="' + W0 + '" y2="' + (T0 + H0 + 0.5) + '"/></svg>';
    return svg;
  }
  // one segment of a stacked bar: a 2px gap between segments, round corners only at the top
  function seg(x, y, w, h, top) {
    var g = Math.min(2, h / 2), hh = h - g, r = top ? Math.min(4, hh, w / 2) : 0, b = y + h;
    if (hh <= 0) return "";
    var yt = b - hh;
    return "M" + x.toFixed(1) + " " + b.toFixed(1) + "V" + (yt + r).toFixed(1) + (r ? "Q" + x.toFixed(1) + " " + yt.toFixed(1) + " " + (x + r).toFixed(1) + " " + yt.toFixed(1) : "")
         + "H" + (x + w - r).toFixed(1) + (r ? "Q" + (x + w).toFixed(1) + " " + yt.toFixed(1) + " " + (x + w).toFixed(1) + " " + (yt + r).toFixed(1) : "") + "V" + b.toFixed(1) + "Z";
  }
  function legend(S, A, fmt) {
    var T = S.list.map(function () { return { ok: 0, q: 0, okq: 0, qq: 0, sec: 0 }; });
    A.forEach(function (col) { col.forEach(function (c, j) { for (var k in c) T[j][k] += c[k]; }); });
    var h = "";
    S.list.forEach(function (s, j) {
      if (!T[j].q && !T[j].sec) return;
      h += '<li><i style="background:' + s.c + '"></i><span>' + esc(s.n) + "</span><b>" + esc(fmt(T[j])) + "</b></li>";
    });
    return h ? '<ul class="me-legend">' + h + "</ul>" : "";
  }
  function charts(d) {
    var S = subjects(d), B = buckets(PER), A = agg(d, S, B);
    var acc = function (c) { return c.qq ? pct(c.okq, c.qq) + "%" : ""; };
    var tabs = '<div class="me-per" role="tablist">' + ["d", "w", "m"].map(function (p) {
      return '<button type="button" role="tab" data-per="' + p + '" aria-selected="' + (p === PER) + '"' + (p === PER ? ' class="on"' : "") + ">" + esc(t({ d: "pD", w: "pW", m: "pM" }[p])) + "</button>";
    }).join("") + "</div>";
    var qsvg = bars(B, A, S, function (c) { return c.q; }, function (col, tot) {
      var okq = 0, qq = 0; col.forEach(function (c) { okq += c.okq; qq += c.qq; });
      return [num(tot), qq ? pct(okq, qq) + "%" : ""];
    }, function (c) { return num(c.q) + (c.qq ? " · " + t("acc", { p: pct(c.okq, c.qq) }) : ""); }, t("qH"));
    var tsvg = bars(B, A, S, function (c) { return c.sec; }, function (col, tot) { return [dur(tot), ""]; },
      function (c) { return dur(c.sec); }, t("tH"));
    return '<section class="me-sec me-charts">' + tabs
         + "<h2>" + esc(t("qH")) + "</h2>" + qsvg + legend(S, A, function (c) { return num(c.q) + (c.qq ? " · " + pct(c.okq, c.qq) + "%" : ""); })
         + "<h2>" + esc(t("tH")) + "</h2>" + tsvg + legend(S, A, function (c) { return dur(c.sec); })
         + '<p class="me-p me-note">' + esc(t("tNote")) + "</p></section>";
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
  function bind(me, only) {
    Array.prototype.forEach.call(app.querySelectorAll("[data-per]"), function (b) {
      b.addEventListener("click", function () {
        PER = b.getAttribute("data-per");
        try { localStorage.setItem("ws:mep", PER); } catch (e) {}
        var box = app.querySelector(".me-charts");
        if (box && DATA) { box.outerHTML = charts(DATA); bind(me, true); }
      });
    });
    if (only) return;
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
