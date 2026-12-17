/* Search bar of the country and home pages (inc/tools.php finder_box and the pages in site/top).
   Links on the page are searched at once; the skills of the country come from api/find.php when the box is first used. */
(function () {
  var B = document.querySelector(".apf"); if (!B) return;
  var I = B.querySelector("input"), L = B.querySelector(".apf-l"), P = "/worksheets/", D = {}, cur = [], at = -1;
  function nz(s) { s = String(s).toLowerCase().replace(/đ/g, "d").replace(/ł/g, "l").replace(/ø/g, "o").replace(/ı/g, "i").replace(/ß/g, "ss").replace(/æ/g, "ae"); return /[\u0e00-\u0e7f\uac00-\ud7af]/.test(s) ? s.normalize("NFC") : s.normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/[’‘'`]/g, ""); }
  function page() {                                   // links that are on the page: tools, subjects, grades
    var o = [], seen = {};
    Array.prototype.forEach.call(document.querySelectorAll(".apt a"), function (a) { add(a, 1); });
    Array.prototype.forEach.call(document.querySelectorAll('main a[href^="/"], .hero .pick a[href^="/"], .also a, a.scard'), function (a) { add(a, 0); });
    function add(a, tool) {
      var h = a.getAttribute("href"), b = a.querySelector("b,.hm-tn"), t = (b ? b.textContent : a.textContent).replace(/\s+/g, " ").trim(), m = "";
      if (!t || t.length > 70 || seen[h] || h.indexOf("/mailform") === 0) return; seen[h] = 1;
      if (tool) { var fi = a.querySelector("i"); if (fi) m = fi.textContent.trim(); } else { var box = a.closest && a.closest(".hm-t,.wt,.sb"), hd = box && box.querySelector(".hm-tn,h3,h4,b"); if (hd && hd.textContent.trim() !== t && !hd.contains(a)) m = hd.childNodes[0] ? String(hd.childNodes[0].textContent).trim() : ""; }
      o.push({ t: t, m: m, h: h, k: tool ? 1 : 0, n: nz(t), a: nz(t + " " + m + (tool ? "" : " " + a.textContent.slice(0, 220))) });
    }
    return o;
  }
  var base = null;
  function load(cc) {
    if (!cc || D[cc]) return; D[cc] = [];
    fetch(P + "api/find.php?c=" + encodeURIComponent(cc)).then(function (r) { return r.ok ? r.json() : null; }).then(function (j) {
      if (!j) return; var o = [];
      Object.keys(j.g).forEach(function (p) { o.push({ t: j.g[p], m: "", h: P + p, k: 0, n: nz(j.g[p]), a: nz(j.g[p]) }); });
      j.u.forEach(function (x) { var m = j.g[x[1]] || ""; o.push({ t: x[0], m: m, h: P + x[1] + x[2] + "/", k: 2, n: nz(x[0]), a: nz(x[0] + " " + m) }); });
      D[cc] = o; if (document.activeElement === I) show();
    }).catch(function () { delete D[cc]; });
  }
  function find(q) {
    var T = nz(q).split(/[\s·,]+/).filter(Boolean), c0 = (B.getAttribute("data-cc") || "").split(","); if (!T.length) return [];
    if (!base) base = page();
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
    return o.map(function (y) { return y[1]; }).filter(function (y) { if (seen[y.h]) return false; return seen[y.h] = 1; }).slice(0, 20);
  }
  window.apFind = find;
  function close() { L.hidden = true; I.setAttribute("aria-expanded", "false"); I.removeAttribute("aria-activedescendant"); at = -1; }
  function show() {
    var q = I.value.trim(); if (!q) { close(); return; }
    cur = find(q); at = -1; L.textContent = "";
    if (!cur.length) { var p = document.createElement("p"); p.textContent = B.getAttribute("data-none"); L.appendChild(p); }
    cur.forEach(function (x, i) {
      var a = document.createElement("a"), b = document.createElement("b"); a.href = x.h; a.id = "apf-" + i; a.setAttribute("role", "option"); a.tabIndex = -1; b.textContent = x.t; a.appendChild(b);
      if (x.m) { var s = document.createElement("span"); s.textContent = x.m; a.appendChild(s); } L.appendChild(a);
    });
    L.hidden = false; I.setAttribute("aria-expanded", "true"); L.scrollTop = 0;
  }
  function mark(n) { var A = L.querySelectorAll("a"); if (!A.length) return; if (at >= 0) A[at].removeAttribute("aria-selected"); at = (n + A.length) % A.length; A[at].setAttribute("aria-selected", "true"); A[at].scrollIntoView({ block: "nearest" }); I.setAttribute("aria-activedescendant", A[at].id); }
  I.addEventListener("focus", function () { load(B.getAttribute("data-cc")); if (I.value.trim()) show(); });
  I.addEventListener("input", function () { load(B.getAttribute("data-cc")); show(); });
  I.addEventListener("keydown", function (e) {
    if (e.isComposing) return;
    if (e.key === "ArrowDown") { e.preventDefault(); if (L.hidden) show(); else mark(at + 1); } else if (e.key === "ArrowUp") { e.preventDefault(); mark(at - 1); }
    else if (e.key === "Enter") { e.preventDefault(); var x = cur[at < 0 ? 0 : at]; if (x && !L.hidden) location.href = x.h; } else if (e.key === "Escape") close();
  });
  document.addEventListener("click", function (e) { if (!B.contains(e.target)) close(); });
})();
