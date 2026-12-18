/* Study tools: draws the tool of window.AT.slug into #at. Words: AT.u (inc/tools/{lang}.json). Nothing is sent anywhere. */
(function () {
  var A = window.AT, R = document.getElementById("at"); if (!A || !R) return;
  var u = A.u, LG = A.key === "ch" ? "de-CH" : A.lang, K = "at:" + A.slug + (A.key ? ":" + A.key : ""), DOT = /^(en|zh|ko|ja|th|es-MX|de-CH)/.test(LG), l2 = LG.slice(0, 2);
  var OP = { mul: { de: "·", pl: "·", sv: "·", nb: "·", da: "·" }[l2] || "×", div: { de: ":", pl: ":", it: ":", nb: ":", da: ":", nl: ":", id: ":", vi: ":", sv: "/" }[l2] || "÷" };
  var SRC = document.currentScript && document.currentScript.src || "";
  var used = false; ["pointerdown", "keydown", "input", "change"].forEach(function (e) { R.addEventListener(e, function () { used = true; }, true); });      // samples in one language are not saved for the others
  function E(t, o, c) { var e = document.createElement(t); for (var k in o || {}) { if (k === "x") e.textContent = o[k]; else if (k === "h") e.innerHTML = o[k]; else if (k.slice(0, 2) === "on") e.addEventListener(k.slice(2), o[k]); else if (k in e && k !== "list" && typeof e[k] !== "function" && k !== "style") e[k] = o[k]; else e.setAttribute(k, o[k]); } (c || []).forEach(function (x) { if (x) e.appendChild(typeof x === "string" ? document.createTextNode(x) : x); }); return e; }
  function put() { for (var i = 0; i < arguments.length; i++) R.appendChild(arguments[i]); }
  var SR = null;      // seeded random numbers while playing together (everyone gets the same questions)
  function rnd(n) { if (SR) return Math.floor(SR() * n); var a = new Uint32Array(1), m = Math.floor(4294967296 / n) * n; do crypto.getRandomValues(a); while (a[0] >= m); return a[0] % n; }
  function shuf(a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = rnd(i + 1), t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  function nf(n, d) { try { return new Intl.NumberFormat(LG, { maximumFractionDigits: d === undefined ? 2 : d }).format(n); } catch (e) { return String(Math.round(n * 100) / 100); } }
  function pc(n) { try { return new Intl.NumberFormat(LG, { style: "percent", maximumFractionDigits: 2 }).format(n / 100); } catch (e) { return nf(n) + " %"; } }
  function num(s) { s = String(s).trim().replace(/[\s\u00a0%]/g, "").replace(/[−–]/g, "-").replace(/[０-９]/g, function (c) { return String.fromCharCode(c.charCodeAt(0) - 65248); }); s = DOT ? s.replace(/,(?=\d{3}(\D|$))/g, "").replace(",", ".") : s.replace(",", "."); return s === "" || isNaN(+s) ? NaN : +s; }
  function get() { try { return JSON.parse(localStorage.getItem(K)); } catch (e) { return null; } } function set(v) { if (used) try { localStorage.setItem(K, JSON.stringify(v)); } catch (e) {} }
  function btn(t, f, c) { return E("button", { type: "button", x: t, onclick: f, className: c || "" }); }
  function fld(t, el) { var id = "f" + Math.random().toString(36).slice(2, 8); el.id = id; return E("div", {}, [E("label", { x: t, htmlFor: id }), el]); }
  function sel(a, v, f) { var s = E("select", { onchange: f }); a.forEach(function (x) { s.appendChild(E("option", { value: x[0], x: x[1] })); }); s.value = v; return s; }
  function cpy(b, t) { if (navigator.clipboard) navigator.clipboard.writeText(t).then(function () { b.textContent = u.copied; setTimeout(function () { b.textContent = u.copy; }, 1500); }); }
  function lines(s) { return s.split(/[\n;]+/).map(function (x) { return x.trim(); }).filter(Boolean); }
  var ac = null; function beep(n) { try { ac = ac || new (window.AudioContext || window.webkitAudioContext)(); ac.resume(); for (var i = 0; i < n; i++) { var t = ac.currentTime + .05 + i * .45, o = ac.createOscillator(), g = ac.createGain(); o.frequency.value = 880; g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(.35, t + .02); g.gain.exponentialRampToValueAtTime(.001, t + .38); o.connect(g); g.connect(ac.destination); o.start(t); o.stop(t + .4); } } catch (e) {} }
  function full(el) { if (document.fullscreenElement) document.exitFullscreen(); else if (el.requestFullscreen) el.requestFullscreen(); }
  function p2(n) { return (n < 10 ? "0" : "") + n; }
  var wl = null; function wake(on) { if (on && navigator.wakeLock) navigator.wakeLock.request("screen").then(function (x) { wl = x; }).catch(function () {}); else if (wl) { wl.release().catch(function () {}); wl = null; } }
  var NAMES = { en: "Emma,Liam,Olivia,Noah,Ava,Ethan,Mia,Lucas", de: "Emma,Ben,Mia,Paul,Lina,Leon,Ida,Finn", fr: "Emma,Louis,Jade,Gabriel,Alice,Hugo,Lina,Jules", it: "Sofia,Leonardo,Giulia,Matteo,Aurora,Luca,Alice,Marco", es: "Lucía,Mateo,Sofía,Hugo,Valentina,Diego,Martina,Leo", pt: "Ana,Pedro,Laura,Miguel,Júlia,Davi,Alice,Lucas", nl: "Emma,Daan,Julia,Sem,Tess,Finn,Saar,Luuk", pl: "Zosia,Antek,Hania,Jaś,Maja,Franek,Ola,Kuba", sv: "Alice,Hugo,Maja,Liam,Elsa,William,Ella,Oscar", nb: "Nora,Jakob,Emma,Noah,Sofie,Oskar,Ella,Lucas", da: "Ida,William,Emma,Noah,Alma,Oscar,Freja,Carl", tr: "Zeynep,Yusuf,Elif,Mustafa,Defne,Ömer,Ayşe,Ali", id: "Siti,Budi,Putri,Andi,Dewi,Rizky,Ayu,Dimas", vi: "An,Bình,Chi,Dũng,Hà,Khánh,Lan,Minh", th: "มะลิ,ต้น,ฟ้า,กล้า,แพร,ภูมิ,ใบเตย,นนท์", ko: "서연,민준,지우,서준,하윤,도윤,수아,지호", ja: "さくら,はると,ゆい,そうた,ひなた,れん,あおい,ゆうと", zh: "小明,小红,小华,小丽,小刚,小芳,小强,小美" };
  if (LG === "zh-TW") NAMES.zh = "小明,小美,小華,小英,小傑,小玲,小宏,小婷";
  /* Clear and Save under every list: Save keeps it on this device (the tools' own input/change handlers store it) */
  function fire(ta) { used = true; ta.dispatchEvent(new Event("input")); ta.dispatchEvent(new Event("change")); }
  function ed(ta) { var k = btn(u.keep, function () { fire(ta); k.textContent = u.kept + " ✓"; setTimeout(function () { k.textContent = u.keep; }, 1600); }); return E("div", { className: "bs ed" }, [btn(u.clear, function () { ta.value = ""; fire(ta); ta.focus(); }), k]); }
  function fe(l, ta) { var f = fld(l, ta); f.appendChild(ed(ta)); return f; }
  function names() { return E("textarea", { value: (get() || (NAMES[l2] || NAMES.en).split(",").slice(0, 4)).join("\n"), rows: 5, spellcheck: false }); }

  var G = {};
  G.timer = function () {
    var tot = 300000, left = tot, end = 0, run = false, iv = 0, box = E("div", { className: "at-fs" }), n = E("div", { className: "big-n", role: "timer" }), bar = E("i"), msg = E("div", { className: "msg", "aria-live": "polite" });
    var go = btn(u.start, function () { if (run) stop(); else start(); }, "p big"), mm = E("input", { type: "number", min: 0, max: 999, value: 5 }), ss = E("input", { type: "number", min: 0, max: 59, value: 0 });
    function show() { var s = Math.max(0, Math.ceil(left / 1000)), h = Math.floor(s / 3600); n.textContent = (h ? h + ":" + p2(Math.floor(s / 60) % 60) : Math.floor(s / 60)) + ":" + p2(s % 60); n.style.fontSize = h ? "min(20vw,150px)" : ""; bar.style.width = (tot ? Math.max(0, left) / tot * 100 : 0) + "%"; go.textContent = run ? u.pause : u.start; document.title = run ? n.textContent + " – " + TT : TT; }
    function setT(ms) { stop(); tot = left = ms; box.classList.remove("over"); msg.textContent = ""; show(); }
    function stop() { if (run) left = end - Date.now(); run = false; clearInterval(iv); wake(false); show(); }
    function start() { if (left <= 0) left = tot; if (left <= 0) return; box.classList.remove("over"); msg.textContent = ""; beep(0); end = Date.now() + left; run = true; wake(true); iv = setInterval(function () { left = end - Date.now(); if (left <= 0) { left = 0; end = Date.now(); stop(); left = 0; box.classList.add("over"); msg.textContent = u.timeup; beep(6); } show(); }, 100); show(); }
    var TT = document.title, pre = E("div", { className: "bs" }); [1, 2, 3, 5, 10, 15, 20, 30, 45, 60].forEach(function (m) { pre.appendChild(btn(m + " " + u.min, function () { mm.value = m; ss.value = 0; setT(m * 60000); })); });
    function own() { var v = (+mm.value || 0) * 60 + (+ss.value || 0); if (v >= 0 && v < 6e4) setT(v * 1000); } mm.oninput = ss.oninput = own;
    [n, E("div", { className: "bar" }, [bar]), msg, E("div", { className: "bs" }, [go, btn(u.reset, function () { setT(tot); }), btn(u.full, function () { full(box); })])].forEach(function (x) { box.appendChild(x); });
    put(box, pre, E("div", { className: "r", style: "max-width:320px;margin:auto" }, [fld(u.min, mm), fld(u.sec, ss)])); show();
  };
  G.stopwatch = function () {
    var t0 = 0, acc = 0, run = false, laps = [], raf = 0, box = E("div", { className: "at-fs" }), n = E("div", { className: "big-n st", role: "timer" }), tb = E("div", { className: "sc" });
    function now() { return acc + (run ? performance.now() - t0 : 0); } function f(ms) { var c = Math.floor(ms / 10), s = Math.floor(c / 100), h = Math.floor(s / 3600); return (h ? h + ":" : "") + p2(Math.floor(s / 60) % 60) + ":" + p2(s % 60) + (DOT ? "." : ",") + p2(c % 100); }
    function loop() { n.textContent = f(now()); if (run) raf = requestAnimationFrame(loop); }
    var go = btn(u.start, function () { if (run) { acc = now(); run = false; wake(false); } else { t0 = performance.now(); run = true; wake(true); } ui(); loop(); }, "p big"), lp = btn(u.lap, function () { laps.push(now()); ui(); }), cp = btn(u.copy, function () { cpy(cp, laps.map(function (x, i) { return u.lap + " " + (i + 1) + "\t" + f(x - (laps[i - 1] || 0)) + "\t" + f(x); }).join("\n")); });
    function ui() { go.textContent = run ? u.pause : u.start; lp.disabled = !run; cp.hidden = !laps.length; var d = laps.map(function (x, i) { return x - (laps[i - 1] || 0); }), m = Math.min.apply(null, d); tb.innerHTML = laps.length ? "<table><tr><th>" + u.lap + "</th><th></th><th>" + u.total + "</th></tr>" + laps.map(function (x, i) { var b = laps.length > 1 && d[i] === m; return "<tr><td>" + (i + 1) + "</td><td" + (b ? ' class="ok"' : "") + "><b>" + (b ? "★ " : "") + f(d[i]) + "</b></td><td>" + f(x) + "</td></tr>"; }).reverse().join("") + "</table>" : ""; }
    [n, E("div", { className: "bs" }, [go, lp, btn(u.reset, function () { run = false; acc = 0; laps = []; cancelAnimationFrame(raf); wake(false); ui(); loop(); }), btn(u.full, function () { full(box); })])].forEach(function (x) { box.appendChild(x); }); put(box, tb, E("div", { className: "bs" }, [cp])); ui(); loop();
  };
  G["random-name-picker"] = function () {
    var ta = names(), cv = E("canvas", { width: 860, height: 900, className: "at-wheel", role: "img", "aria-label": document.title }), c = cv.getContext("2d"), win = E("div", { className: "win", "aria-live": "polite" }), ck = E("input", { type: "checkbox", checked: true }), a = 0, busy = false, C = ["#006633", "#e0a82e", "#2b6cb0", "#c2410c", "#7a4fa3", "#0f766e", "#b83a5e", "#5b6b1f"], last = null;
    function L() { return lines(ta.value).slice(0, 200); }
    function draw() { var l = L(), n = l.length, r = 415; c.clearRect(0, 0, 860, 900); c.save(); c.translate(430, 470); if (!n) { c.fillStyle = "#e8f4ed"; c.beginPath(); c.arc(0, 0, r, 0, 7); c.fill(); } for (var i = 0; i < n; i++) { var s = a + i * 2 * Math.PI / n, e = s + 2 * Math.PI / n; c.beginPath(); c.moveTo(0, 0); c.arc(0, 0, r, s, e); c.closePath(); c.fillStyle = C[(i % 8 === 0 && i === n - 1 && n > 1) ? 4 : i % 8]; c.fill(); if (n > 1) { c.strokeStyle = "#fff"; c.lineWidth = 3; c.stroke(); } c.save(); c.rotate((s + e) / 2); var z = Math.min(46, 2.1 * r / n + 8); c.font = "700 " + z + "px sans-serif"; while (c.measureText(l[i]).width > 290 && z > 10) { z--; c.font = "700 " + z + "px sans-serif"; } c.fillStyle = "#fff"; c.textAlign = "right"; c.textBaseline = "middle"; c.fillText(l[i], r - 22, 0); c.restore(); } c.beginPath(); c.arc(0, 0, 46, 0, 7); c.fillStyle = "#fff"; c.fill(); c.restore(); c.beginPath(); c.moveTo(398, 8); c.lineTo(462, 8); c.lineTo(430, 84); c.closePath(); c.fillStyle = "#b3261e"; c.fill(); c.lineWidth = 5; c.strokeStyle = "#fff"; c.stroke(); }
    function spin() { if (busy) return; if (last !== null && ck.checked) { var q = lines(ta.value), k = q.indexOf(last); if (k >= 0 && q.length > 1) { q.splice(k, 1); ta.value = q.join("\n"); set(q); draw(); } } last = null; var l = L(), n = l.length; if (n < 1) return; var w = rnd(n), st = 2 * Math.PI / n, to = -Math.PI / 2 - (w + .15 + .7 * rnd(1000) / 1000) * st, a0 = a % (2 * Math.PI), d = to - a0; while (d < 0) d += 2 * Math.PI; d += 2 * Math.PI * 6; busy = true; win.textContent = ""; var t0 = performance.now(), T = matchMedia("(prefers-reduced-motion:reduce)").matches ? 1 : 3800; (function f(t) { var x = Math.min(1, (t - t0) / T); if (x < 0) x = 0; a = a0 + d * (1 - Math.pow(1 - x, 3)); draw(); if (x < 1) requestAnimationFrame(f); else { busy = false; last = l[w]; win.textContent = last; } })(t0); }
    ta.oninput = function () { set(L()); last = null; win.textContent = ""; draw(); }; cv.onclick = spin; put(E("div", { className: "at-two" }, [E("div", {}, [cv, win, E("div", { className: "bs" }, [btn(u.spin, spin, "p big")])]), E("div", {}, [fe(u.names, ta), E("label", { className: "ck" }, [ck, u.take]), E("div", { className: "bs", style: "justify-content:flex-start" }, [btn(u.full, function () { full(R); })])])])); draw(); window.atWheel = function () { return { win: last, list: L() }; };
  };
  G["random-group-generator"] = function () {
    var ta = names(), md = "n", n = E("input", { type: "number", min: 1, max: 60, value: 2 }), out = E("div", { className: "at-g", "aria-live": "polite" }), er = E("div", { className: "er np" }), g = [], b1 = btn(u.ngroups, function () { m("n"); }), b2 = btn(u.size, function () { m("s"); });
    function m(x) { md = x; b1.setAttribute("aria-pressed", x === "n"); b2.setAttribute("aria-pressed", x === "s"); n.setAttribute("aria-label", x === "n" ? u.ngroups : u.size); }
    function go() { var l = shuf(lines(ta.value).slice(0, 500)), v = Math.floor(+n.value); er.textContent = !(v >= 1) || !l.length ? u.error : ""; if (er.textContent) return; var k = Math.min(l.length, md === "n" ? v : Math.max(1, Math.ceil(l.length / v))); g = []; for (var i = 0; i < k; i++) g.push([]); l.forEach(function (x, i) { g[i % k].push(x); }); out.textContent = ""; g.forEach(function (q, i) { out.appendChild(E("div", {}, [E("b", { x: LG.slice(0, 2) === "zh" ? "第 " + (i + 1) + " 组".replace("组", LG === "zh-TW" ? "組" : "组") : u.group + " " + (i + 1) }), E("ol", {}, q.map(function (x) { return E("li", { x: x }); }))])); }); }
    window.atGroups = function () { return g; }; ta.oninput = function () { set(lines(ta.value)); }; var cp = btn(u.copy, function () { cpy(cp, g.map(function (q, i) { return u.group + " " + (i + 1) + ": " + q.join(", "); }).join("\n")); });
    put(E("div", { className: "at-two np" }, [fe(u.names, ta), E("div", {}, [E("div", { className: "bs", style: "justify-content:flex-start;margin-top:22px" }, [b1, b2]), n, E("div", { className: "bs" }, [btn(u.make, go, "p big")]), E("div", { className: "bs" }, [cp, btn(u.print, function () { print(); })])])]), er, out); m("n"); go();
  };
  G["dice-roller"] = function () {
    var n = 2, d = [6, 3], box = E("div", { className: "at-d", role: "button", tabIndex: 0, "aria-label": u.roll }), t = E("div", { className: "win", "aria-live": "polite" }), row = E("div", { className: "bs" }), P = { 1: [4], 2: [0, 8], 3: [0, 4, 8], 4: [0, 2, 6, 8], 5: [0, 2, 4, 6, 8], 6: [0, 2, 3, 5, 6, 8] }, iv = 0;
    function draw(f) { box.innerHTML = d.map(function (v) { return '<svg viewBox="0 0 100 100"><rect x="4" y="4" width="92" height="92" rx="18" fill="#fff" stroke="#006633" stroke-width="6"/>' + P[v].map(function (i) { return '<circle cx="' + (26 + i % 3 * 24) + '" cy="' + (26 + Math.floor(i / 3) * 24) + '" r="' + (v === 1 ? 13 : 9) + '" fill="' + (v === 1 ? "#b3261e" : "#1d2b24") + '"/>'; }).join("") + "</svg>"; }).join(""); t.textContent = f ? u.total + ": " + d.reduce(function (a, b) { return a + b; }, 0) : "\u00a0"; }
    function roll() { clearInterval(iv); var k = 0; iv = setInterval(function () { d = Array.apply(null, Array(n)).map(function () { return 1 + rnd(6); }); k++; draw(k > 7); if (k > 7) clearInterval(iv); }, 70); }
    [1, 2, 3, 4, 5, 6].forEach(function (i) { var b = btn(String(i), function () { n = i; d = Array.apply(null, Array(n)).map(function () { return 1 + rnd(6); }); draw(1); row.querySelectorAll("button").forEach(function (x) { x.setAttribute("aria-pressed", x === b); }); }); b.setAttribute("aria-pressed", i === 2); row.appendChild(b); });
    box.onclick = roll; box.onkeydown = function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); roll(); } }; put(E("div", { className: "lb", x: u.ndice, style: "text-align:center" }), row, box, t, E("div", { className: "bs" }, [btn(u.roll, roll, "p big")])); draw(1); window.atDice = function () { return d; };
  };
  G["times-tables-practice"] = function () {
    var on = {}, tb = E("div", { className: "at-tb" }), q = [0, 0], ask = E("div", { className: "ask" }), ans = E("input", { type: "text", className: "ans", inputMode: "numeric", autocomplete: "off", "aria-label": u.result, maxLength: 3 }), ms = E("div", { className: "msg", "aria-live": "polite" }), ok = 0, all = 0, wait = false, pr = E("div"), ch = E("div", { className: "sc", hidden: true }), prev = "", bad = [];
    (get() || [2, 5, 10]).forEach(function (x) { on[x] = 1; }); for (var i = 1; i <= 12; i++) (function (i) { var b = btn("×" === OP.mul ? "× " + i : i + " ·", function () { if (on[i] && Object.keys(on).length > 1) delete on[i]; else on[i] = 1; b.setAttribute("aria-pressed", !!on[i]); set(Object.keys(on).map(Number)); nx(); }); b.setAttribute("aria-pressed", !!on[i]); tb.appendChild(b); })(i);
    function nx() { var k = Object.keys(on).map(Number), t = 0; if (bad.length && rnd(3) === 0) { q = bad.shift(); if (!on[q[1]]) q = [1 + rnd(12), k[rnd(k.length)]]; } else do q = [1 + rnd(12), k[rnd(k.length)]]; while (q.join() === prev && t++ < 9); prev = q.join(); ask.textContent = q[0] + " " + OP.mul + " " + q[1]; ans.value = ""; ms.className = "msg"; wait = false; cb.textContent = u.check; }
    function chk() { if (wait) { nx(); ans.focus(); return; } var v = num(ans.value); if (isNaN(v)) { ans.focus(); return; } all++; var r = v === q[0] * q[1]; if (r) { ok++; FX.hit(ask); } else bad.push(q.slice()); ms.className = "msg " + (r ? "ok" : "ng"); ms.textContent = (r ? u.right + "! " : q[0] + " " + OP.mul + " " + q[1] + " = " + q[0] * q[1] + "  ") + " (" + ok + "/" + all + ")"; wait = true; cb.textContent = u.next; if (r) setTimeout(function () { if (wait) { nx(); ans.focus(); } }, 750); }
    var cb = btn(u.check, chk, "p big"); ans.onkeydown = function (e) { if (e.key === "Enter") chk(); }; var h = "<table><tr><th>" + OP.mul + "</th>"; for (i = 1; i <= 12; i++) h += "<th>" + i + "</th>"; h += "</tr>"; for (i = 1; i <= 12; i++) { h += "<tr><th>" + i + "</th>"; for (var j = 1; j <= 12; j++) h += "<td>" + i * j + "</td>"; h += "</tr>"; } ch.innerHTML = h + "</table>"; ch.appendChild(E("div", { className: "bs np" }, [btn(u.print, function () { print(); }, "p")]));
    [E("div", { className: "lb", x: u.tables }), tb, ask, ans, E("div", { className: "bs" }, [cb]), ms].forEach(function (x) { pr.appendChild(x); }); var t1 = btn(u.practice, function () { sw(0); }), t2 = btn(u.chart, function () { sw(1); }); function sw(c) { pr.hidden = !!c; ch.hidden = !c; t1.setAttribute("aria-pressed", !c); t2.setAttribute("aria-pressed", !!c); } put(E("div", { className: "bs np", style: "margin-top:0" }, [t1, t2]), pr, ch); sw(0); nx(); window.atQ = function () { return q; };
  };
  G["math-worksheet-generator"] = function () {
    var S = get() || { o: ["+", "-"], m: 20, n: 40 }, O = [["+", "+"], ["-", "−"], ["*", OP.mul], ["/", OP.div]], row = E("div", { className: "bs" }), P = [], v = E("div", { className: "at-ps2 at-g np" }), pr = E("div", { className: "at-pr" });
    O.forEach(function (o) { var b = btn(o[1], function () { var i = S.o.indexOf(o[0]); if (i >= 0) { if (S.o.length > 1) S.o.splice(i, 1); } else S.o.push(o[0]); b.setAttribute("aria-pressed", S.o.indexOf(o[0]) >= 0); go(); }, "big"); b.setAttribute("aria-pressed", S.o.indexOf(o[0]) >= 0); row.appendChild(b); });
    function one() { var o = S.o[rnd(S.o.length)], m = S.m, a, b; if (o === "+") { a = rnd(m + 1); b = rnd(m - a + 1); return [a, "+", b, a + b]; } if (o === "-") { a = rnd(m + 1); b = rnd(a + 1); return [a, "−", b, a - b]; } var k = m <= 10 ? 5 : m <= 20 ? 9 : m <= 100 ? 12 : 12, x = m > 100 ? 2 + rnd(Math.max(2, Math.floor(m / 12)) - 1) : 1 + rnd(k); b = 1 + rnd(k); if (o === "*") return [x, OP.mul, b, x * b]; return [x * b, OP.div, b, x]; }
    function go() { set(S); P = []; var s = {}, g = 0; while (P.length < S.n && g++ < 9000) { var x = one(), k = x.join(); if (s[k] && g < 6000) continue; s[k] = 1; P.push(x); } v.innerHTML = P.slice(0, 12).map(function (x) { return "<div><b>" + x[0] + " " + x[1] + " " + x[2] + " =</b></div>"; }).join(""); var cl = S.m > 100 ? 3 : 4, hg = Math.min(19, 222 / Math.ceil(P.length / cl)); function pg(a) { return "<section><h2>" + (a ? u.answers : "<span>" + u.name + " ____________________</span><span>" + u.date + " ____________</span>") + '</h2><div class="at-ps" style="grid-template-columns:repeat(' + cl + ',1fr);grid-auto-rows:' + hg.toFixed(1) + 'mm">' + P.map(function (x, i) { return "<div><i>" + (i + 1) + ")</i>" + x[0] + " " + x[1] + " " + x[2] + " = " + (a ? "<b>" + x[3] + "</b>" : "") + "</div>"; }).join("") + "</div></section>"; } pr.innerHTML = pg(0) + pg(1); }
    var U = [5, 10, 20, 50, 100, 1000, 10000].map(function (x) { return [x, nf(x)]; }); put(E("div", { className: "np" }, [row, E("div", { className: "r" }, [fld(u.upto, sel(U, S.m, function () { S.m = +this.value; go(); })), fld(u.count, sel([[20, "20"], [40, "40"], [60, "60"], [80, "80"]], S.n, function () { S.n = +this.value; go(); }))]), E("div", { className: "bs" }, [btn(u.print, function () { print(); }, "p big"), btn(u.fresh, go)])]), v, pr); go(); window.atP = function () { return P; };
  };
  G["flashcard-maker"] = function () {
    var D = { en: "ancient, very old\nbrave, not afraid\nharvest, collecting crops\njourney, a long trip" }, ta = E("textarea", { rows: 5, spellcheck: false, value: get() || D[l2] || "apple, " + ({ de: "Apfel", fr: "pomme", it: "mela", es: "manzana", pt: "maçã", nl: "appel", pl: "jabłko", sv: "äpple", nb: "eple", da: "æble", tr: "elma", id: "apel", vi: "quả táo", th: "แอปเปิล", ko: "사과", ja: "りんご", zh: LG === "zh-TW" ? "蘋果" : "苹果" }[l2] || "") + "\nwater, " + ({ de: "Wasser", fr: "eau", it: "acqua", es: "agua", pt: "água", nl: "water (het)", pl: "woda", sv: "vatten", nb: "vann", da: "vand", tr: "su", id: "air", vi: "nước", th: "น้ำ", ko: "물", ja: "水", zh: "水" }[l2] || "") + "\nfriend, " + ({ de: "Freund", fr: "ami", it: "amico", es: "amigo", pt: "amigo", nl: "vriend", pl: "przyjaciel", sv: "vän", nb: "venn", da: "ven", tr: "arkadaş", id: "teman", vi: "bạn bè", th: "เพื่อน", ko: "친구", ja: "友だち", zh: "朋友" }[l2] || "") + "\nschool, " + ({ de: "Schule", fr: "école", it: "scuola", es: "escuela", pt: "escola", nl: "school (de)", pl: "szkoła", sv: "skola", nb: "skole", da: "skole", tr: "okul", id: "sekolah", vi: "trường học", th: "โรงเรียน", ko: "학교", ja: "学校", zh: LG === "zh-TW" ? "學校" : "学校" }[l2] || "") }), Q = [], tot = 0, back = false, card = E("button", { type: "button", className: "at-card", "aria-live": "polite", onclick: function () { if (Q.length) { back = !back; show(); } else start(); } }), st = E("div", { className: "msg" }), no = btn(u.again, function () { if (!Q.length) return; Q.push(Q.shift()); back = false; show(); }), ok = btn(u.know, function () { if (!Q.length) return; Q.shift(); back = false; show(); }, "p");
    function start() { Q = shuf(ta.value.split("\n").map(function (l) { var m = l.match(/^(.+?)\s*(?:\t|,|，|;| – | - )\s*(.*)$/); return m ? [m[1].trim(), m[2].trim()] : l.trim() ? [l.trim(), ""] : null; }).filter(Boolean).slice(0, 500)); tot = Q.length; back = false; show(); }
    function show() { card.className = "at-card" + (back ? " b" : ""); card.textContent = Q.length ? Q[0][back ? 1 : 0] || "—" : tot ? u.done + " ↻" : "—"; no.disabled = ok.disabled = !Q.length; st.textContent = tot - Q.length + " / " + tot; }
    ta.onchange = function () { set(ta.value); start(); }; put(card, E("div", { className: "bs" }, [no, btn(u.flip, function () { card.click(); }), ok]), st, fe(u.cards, ta)); start();
  };
  G["percentage-calculator"] = function () {
    var X = " " + OP.mul + " ", M = ["de", "pl", "it", "nb", "da", "vi"].indexOf(l2) >= 0 ? " : " : l2 === "sv" || l2 === "nl" ? " / " : " ÷ ", Q = [["p1", 20, 50, function (a, b) { return [nf(a / 100 * b, 4), nf(a, 6) + M + "100" + X + nf(b, 6) + " = " + nf(a / 100 * b, 4)]; }], ["p2", 12, 48, function (a, b) { return b ? [pc(a / b * 100), nf(a, 6) + M + nf(b, 6) + X + "100 = " + nf(a / b * 100, 2)] : null; }], ["p3", 80, 100, function (a, b) { var p = a ? (b - a) / Math.abs(a) * 100 : 0; return a ? [(p > 0 ? "+" : "") + pc(p), "(" + nf(b, 6) + " − " + nf(a, 6) + ")" + M + nf(Math.abs(a), 6) + X + "100 = " + nf(p, 2)] : null; }], ["p4", 30, 60, function (a, b) { return [nf(b * (1 - a / 100), 2), nf(b, 6) + X + "(100 − " + nf(a, 6) + ")" + M + "100 = " + nf(b * (1 - a / 100), 2)]; }]];
    Q.forEach(function (q) { var a = E("input", { type: "text", inputMode: "decimal", value: q[1], "aria-label": "A" }), b = E("input", { type: "text", inputMode: "decimal", value: q[2], "aria-label": "B" }), l = E("div", { className: "l" }), r = E("div", { className: "a", "aria-live": "polite" }), w = E("p", { className: "w" }); u[q[0]].split(/(\{a\}|\{b\})/).forEach(function (s) { if (s === "{a}") l.appendChild(a); else if (s === "{b}") l.appendChild(b); else if (s.trim()) l.appendChild(E("span", { x: s.trim() })); }); function go() { var x = num(a.value), y = num(b.value), z = isNaN(x) || isNaN(y) ? null : q[3](x, y); r.textContent = z ? "= " + z[0] : "—"; w.textContent = z ? z[1] : u.error; } a.oninput = b.oninput = go; put(E("div", { className: "at-q" }, [l, r, w])); go(); });
  };
  G["word-counter"] = function () {
    var ta = E("textarea", { rows: 9, placeholder: u.text, "aria-label": u.text, value: "" }), o = E("div", { className: "at-n", "aria-live": "polite" }), cjk = /^(zh|ja)/.test(LG), sg = window.Intl && Intl.Segmenter;
    function cnt(s) { var w; if (cjk) w = (s.match(/[\u3040-\u30ff\u3400-\u9fff\uf900-\ufaff]/g) || []).length + (s.match(/[A-Za-zÀ-ž0-9]+(?:['’.-][A-Za-zÀ-ž0-9]+)*/g) || []).length; else if (l2 === "th" && sg) { w = 0; var it = new Intl.Segmenter("th", { granularity: "word" }).segment(s)[Symbol.iterator](), x; while (!(x = it.next()).done) if (x.value.isWordLike) w++; } else w = (s.match(/[\p{L}\p{N}]+(?:['’.,-][\p{L}\p{N}]+)*/gu) || []).length; var ch = sg ? Array.from(new Intl.Segmenter(LG).segment(s.replace(/\r?\n/g, ""))).length : Array.from(s.replace(/\r?\n/g, "")).length, ns = Array.from(s.replace(/\s/g, "")).length; if (sg) ns = Array.from(new Intl.Segmenter(LG).segment(s.replace(/\s/g, ""))).length; var pa = s.split(/\n+/).filter(function (x) { return x.trim(); }).length, se = 0; if (sg && s.trim()) se = Array.from(new Intl.Segmenter(LG, { granularity: "sentence" }).segment(s)).filter(function (x) { return /[\p{L}\p{N}]/u.test(x.segment); }).length; else se = s.split(/[.!?。！？…]+(?:\s|$|(?<=[。！？]))/).filter(function (x) { return x.trim(); }).length; var sp = cjk ? w / 300 : l2 === "ko" ? ns / 500 : w / 200; return { w: w, c: ch, n: ns, s: se, p: pa, r: sp }; }
    window.atCount = cnt; function go() { var r = cnt(ta.value), t = Math.round(r.r * 60), a = [[u.words, r.w], [u.chars, r.c], [u.nosp, r.n], [u.sents, r.s], [u.paras, r.p]]; if (l2 === "ko" || l2 === "ja") a = [a[1], a[2], a[0], a[3], a[4]]; o.innerHTML = a.map(function (x) { return "<div><b>" + nf(x[1]) + "</b>" + x[0] + "</div>"; }).join("") + "<div><b>" + (t >= 60 ? Math.round(t / 60) + " " + u.min : t + " " + u.sec) + "</b>" + u.read + "</div>"; } ta.oninput = go; put(ta, o); go();
  };
  G["fraction-calculator"] = function () {
    var op = "+", W = [["", "1", "2"], ["", "1", "3"]], S = get(), ops = E("div", { className: "bs" }), out = E("div", { className: "at-res", "aria-live": "polite" }), st = E("div", { className: "at-fs2" }), er = E("div", { className: "er" }), SY = { "+": "+", "-": "−", "*": OP.mul, "/": OP.div }; if (S && S.w) { W = S.w; op = S.o; }
    function gcd(a, b) { a = a < 0n ? -a : a; b = b < 0n ? -b : b; while (b) { var t = a % b; a = b; b = t; } return a || 1n; }
    function fr(n, d) { return d === 1n ? "<span>" + String(n).replace("-", "−") + "</span>" : (n < 0n ? "<span>−</span>" : "") + '<span class="atfr"><i>' + (n < 0n ? -n : n) + "</i><i>" + d + "</i></span>"; }
    function mix(n, d) { var a = n < 0n ? -n : n, w = a / d, r = a % d; return (n < 0n ? "<span>−</span>" : "") + (w || !r ? "<span>" + w + "</span>" : "") + (r ? '<span class="atfr"><i>' + r + "</i><i>" + d + "</i></span>" : ""); }
    function par(n, d) { return n < 0n ? "<span>(</span>" + fr(n, d) + "<span>)</span>" : fr(n, d); } function o(x) { return "<span>" + x + "</span>"; }
    function rd(w) { var a = w.map(function (x) { return String(x).trim().replace(/−/g, "-").replace(/[０-９]/g, function (c) { return String.fromCharCode(c.charCodeAt(0) - 65248); }); }); if (a[1] === "" && a[0] !== "") { a[1] = "0"; a[2] = a[2] || "1"; } if (a[1] !== "" && a[2] === "") a[2] = "1"; if (!/^-?\d*$/.test(a[0]) || a[0] === "-" || !/^-?\d+$/.test(a[1]) || !/^\d+$/.test(a[2]) || +a[2] === 0) return null; var i = BigInt(a[0] || 0), n = BigInt(a[1]), d = BigInt(a[2]); return [a[0].charAt(0) === "-" ? i * d - n : i * d + n, d, i !== 0n && n !== 0n]; }
    function go() {
      set({ w: W, o: op }); var a = rd(W[0]), b = rd(W[1]); er.textContent = ""; out.innerHTML = st.innerHTML = "";
      if (!a || !b || (op === "/" && b[0] === 0n)) { er.textContent = u.error; return; }
      var n, d, L = [], q = SY[op], ex = fr(a[0], a[1]) + o(q) + par(b[0], b[1]), mid = "";
      if (a[2] || b[2]) L.push(mix(a[0], a[1]) + o(q) + mix(b[0], b[1]) + o("=") + ex);
      if (op === "+" || op === "-") { d = a[1] * b[1] / gcd(a[1], b[1]); var x = a[0] * (d / a[1]), y = b[0] * (d / b[1]); n = op === "+" ? x + y : x - y; if (a[1] !== b[1]) mid = fr2(x, d) + o(q) + (y < 0n ? o("(") + fr2(y, d) + o(")") : fr2(y, d)) + o("="); }
      else if (op === "*") { n = a[0] * b[0]; d = a[1] * b[1]; }
      else { var s = b[0] < 0n ? -1n : 1n; mid = fr(a[0], a[1]) + o(OP.mul) + par(s * b[1], s * b[0]) + o("="); n = a[0] * b[1] * s; d = a[1] * b[0] * s; }
      function fr2(n, d) { return (n < 0n ? o("−") : "") + '<span class="atfr"><i>' + (n < 0n ? -n : n) + "</i><i>" + d + "</i></span>"; }
      L.push(ex + o("=") + mid + fr2(n, d)); var g = gcd(n, d), N = n / g, D = d / g; if (g > 1n || D === 1n) L.push(fr2(n, d) + o("=") + fr(N, D)); if (D !== 1n && (N < 0n ? -N : N) > D) L.push(fr(N, D) + o("=") + mix(N, D));
      var t = D; while (t % 2n === 0n) t /= 2n; while (t % 5n === 0n) t /= 5n; var v = Number(N) / Number(D), ds = nf(v, 6), ext = t === 1n && Math.abs(v * 1e6 - Math.round(v * 1e6)) < 1e-6;
      out.innerHTML = u.result + '<div class="fx">' + mix(N, D) + "</div>" + (D !== 1n ? "<small>" + (ext ? "= " : "≈ ") + ds + "</small>" : ""); st.innerHTML = L.map(function (l) { return '<div class="atfl">' + l + "</div>"; }).join(""); window.atF = [String(N), String(D)];
    }
    function box(k) { function i(j, l, c) { return E("input", { type: "text", inputMode: "numeric", maxLength: 7, value: W[k][j], "aria-label": l, className: c, autocomplete: "off", oninput: function () { W[k][j] = this.value; go(); } }); } return E("div", { className: "fb" }, [i(0, "1", "w"), E("div", {}, [i(1, u.num), E("hr"), i(2, u.den)])]); }
    var sg = E("b", { className: "fo" }); ["+", "-", "*", "/"].forEach(function (x) { var b = btn(SY[x], function () { op = x; ui(); go(); }, "big"); b.dataset.o = x; ops.appendChild(b); }); function ui() { sg.textContent = SY[op]; ops.querySelectorAll("button").forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.o === op); }); }
    put(E("div", { className: "fw" }, [box(0), sg, box(1)]), ops, er, out, st); ui(); go();
  };
  G["exam-countdown"] = function () {
    function iso(d) { return d.getFullYear() + "-" + p2(d.getMonth() + 1) + "-" + p2(d.getDate()); } function nd() { var d = new Date(); d.setDate(d.getDate() + 30); return iso(d); }
    var R0 = get() || [[u.exam, nd()]], out = E("div", { "aria-live": "polite" }), ed = E("div", { className: "np at-ce" }); function day(s) { var a = s.split("-"); return Date.UTC(+a[0], a[1] - 1, +a[2]) / 864e5; }
    function un(n, t) { try { return new Intl.NumberFormat(LG, { style: "unit", unit: t, unitDisplay: "long" }).format(n); } catch (e) { return String(n); } }
    function show() { set(R0); var now = day(iso(new Date())), a = R0.filter(function (r) { return /^\d{4}-\d\d-\d\d$/.test(r[1]); }).map(function (r) { return [r[0], r[1], day(r[1]) - now]; }).sort(function (x, y) { return (x[2] < 0) - (y[2] < 0) || x[2] - y[2]; }); out.textContent = ""; a.forEach(function (r, i) { var n = r[2], rt = new Intl.RelativeTimeFormat(LG, { numeric: "auto" }), big = E("div", { className: "dn" }); if (Math.abs(n) < 2) big.textContent = rt.format(n, "day"); else rt.formatToParts(n, "day").forEach(function (p) { big.appendChild(p.type === "integer" || p.type === "group" ? E("b", { x: p.value }) : E("span", { x: p.value })); }); var dt = new Date(r[1] + "T12:00:00"), w = Math.floor(n / 7); out.appendChild(E("div", { className: "dc" + (i === 0 && n >= 0 ? " p" : "") + (n < 0 ? " past" : "") }, [E("strong", { x: r[0] || u.exam }), big, E("small", { x: dt.toLocaleDateString(LG, { weekday: "long", year: "numeric", month: "long", day: "numeric" }) + (n >= 14 ? " · " + un(w, "week") + (n % 7 ? " + " + un(n % 7, "day") : "") : "") })])); }); }
    function edit() { ed.textContent = ""; R0.forEach(function (r, i) { ed.appendChild(E("div", { className: "ce" }, [E("input", { type: "text", value: r[0], maxLength: 60, "aria-label": u.name, oninput: function () { r[0] = this.value; show(); } }), E("input", { type: "date", value: r[1], "aria-label": u.date, oninput: function () { r[1] = this.value; show(); } }), E("button", { type: "button", className: "x", x: "×", "aria-label": u.erase + " " + r[0], disabled: R0.length < 2, onclick: function () { R0.splice(i, 1); edit(); show(); } })])); }); ed.appendChild(E("div", { className: "bs" }, [btn("+ " + u.add, function () { if (R0.length < 40) { R0.push([u.exam + " " + (R0.length + 1), nd()]); edit(); show(); } }), btn(u.full, function () { full(R); })])); }
    put(out, ed); edit(); show(); document.addEventListener("visibilitychange", function () { if (!document.hidden) show(); });
  };
  G["seating-chart-maker"] = function () {
    var S = get() || {}, ta = E("textarea", { rows: 8, spellcheck: false, value: (S.l || (NAMES[LG === "zh-TW" ? "zh" : l2] || NAMES.en).split(",").slice(0, 4)).join("\n") }), r = S.r || 4, c = S.c || 5, seat = S.s || [], pick = -1, gr = E("div", { className: "sg" }), nr = [], nc = [];
    for (var i = 1; i <= 12; i++) { nr.push([i, String(i)]); nc.push([i, String(i)]); } var sr = sel(nr, r, function () { r = +this.value; sync(); }), sc = sel(nc, c, function () { c = +this.value; sync(); });
    function L() { return lines(ta.value).slice(0, 144); }
    function fitR(n) { while (r * c < n && r < 12) r++; while (r * c < n && c < 12) c++; sr.value = r; sc.value = c; }
    function sync() { var l = L(), left = l.slice(); fitR(l.length); var ns = []; for (var i = 0; i < r * c; i++) { var x = seat[i] || "", k = x ? left.indexOf(x) : -1; if (k >= 0) { left.splice(k, 1); ns.push(x); } else ns.push(""); } left.forEach(function (x) { var k = ns.indexOf(""); if (k >= 0) ns[k] = x; }); seat = ns; pick = -1; draw(); }
    function mixS() { var l = shuf(L()); fitR(l.length); seat = []; for (var i = 0; i < r * c; i++) seat.push(l[i] || ""); pick = -1; draw(); }
    function draw() { set({ l: L(), r: r, c: c, s: seat }); gr.textContent = ""; gr.style.gridTemplateColumns = "repeat(" + c + ",minmax(0,1fr))"; seat.forEach(function (x, i) { var b = E("button", { type: "button", x: x || "\u00a0", className: "s" + (x ? "" : " e"), "aria-label": x || "–", onclick: function () { if (pick < 0) { pick = i; b.setAttribute("aria-pressed", "true"); } else { var t = seat[pick]; seat[pick] = seat[i]; seat[i] = t; pick = -1; draw(); } } }); gr.appendChild(b); }); gr.style.fontSize = c > 8 ? "11px" : c > 6 ? "13px" : ""; }
    ta.onchange = sync; put(E("div", { className: "np at-two" }, [fe(u.names, ta), E("div", {}, [E("div", { className: "r" }, [fld(u.rows, sr), fld(u.cols, sc)]), E("div", { className: "bs" }, [btn(u.shuffle, mixS, "p big")]), E("div", { className: "bs" }, [btn(u.print, function () { print(); })])])]), E("div", { className: "sb", x: u.board }), gr); if (seat.length) sync(); else mixS(); window.atSeat = function () { return seat; };
  };
  G["bingo-card-generator"] = function () {
    var D = "cat\ndog\nbird\nfish\nhorse\nrabbit\napple\nbanana\nbread\nmilk\nrice\negg\nbook\npen\nbag\ndesk\nchair\nschool\ntrain\nbus\nbike\ntree\nflower\nsun\nmoon\nrain\nsnow\nriver", S = get() || { m: 0, g: 5, f: 1, n: 75, k: 10, w: D }, er = E("div", { className: "er np" }), v = E("div", { className: "bg np" }), pr = E("div", { className: "at-pr bg" }), call = E("div", { className: "win", "aria-live": "polite" }), hs = E("div", { className: "bh" }), pool = [], done = [], C = [];
    var ta = E("textarea", { rows: 6, spellcheck: false, value: S.w, onchange: function () { S.w = this.value; go(); } }), tw = fe(u.own + " (" + lines(S.w).length + ")", ta), up = fld(u.upto, sel([[25, "25"], [50, "50"], [75, "75"], [90, "90"], [100, "100"]], S.n, function () { S.n = +this.value; go(); })), b0 = btn(u.numbers, function () { S.m = 0; go(); }), b1 = btn(u.own, function () { S.m = 1; go(); }), fc = E("input", { type: "checkbox", checked: !!S.f, onchange: function () { S.f = this.checked ? 1 : 0; go(); } }), nk = []; [1, 2, 4, 6, 8, 10, 12, 16, 20, 24, 30, 36, 40, 60].forEach(function (x) { nk.push([x, String(x)]); });
    function uq(a) { var s = {}; return a.filter(function (x) { return s[x] ? 0 : s[x] = 1; }); } function items() { if (S.m) return uq(lines(S.w)); var a = []; for (var i = 1; i <= S.n; i++) a.push(String(i)); return a; }
    function card(A) { var g = S.g, f = S.f && g % 2, mid = (g * g - 1) / 2, o = []; if (!S.m && S.n === 75 && g === 5) { var col = []; for (var k = 0; k < 5; k++) col.push(shuf(A.slice(k * 15, k * 15 + 15))); for (var i = 0; i < 25; i++) o.push(col[i % 5][Math.floor(i / 5)]); } else o = shuf(A).slice(0, g * g); if (f) { if (o.length < g * g) o.splice(mid, 0, null); else o[mid] = null; } return o; }
    function html(o) { var g = S.g, h = g === 5 ? "<tr>" + "BINGO".split("").map(function (x) { return "<th>" + x + "</th>"; }).join("") + "</tr>" : "", t = document.createElement("div"); for (var i = 0; i < g * g; i++) { if (i % g === 0) h += "<tr>"; t.textContent = o[i] === null ? u.free : o[i]; h += "<td" + (o[i] === null ? ' class="f"' : "") + ((o[i] || "").length > 7 ? ' style="font-size:' + (o[i].length > 12 ? ".5em" : ".66em") + '"' : "") + ">" + t.innerHTML + "</td>"; if (i % g === g - 1) h += "</tr>"; } return '<table class="b' + g + '">' + h + "</table>"; }
    function go() { b0.setAttribute("aria-pressed", !S.m); b1.setAttribute("aria-pressed", !!S.m); tw.hidden = !S.m; up.hidden = !!S.m; tw.firstChild.textContent = u.own + " (" + uq(lines(S.w)).length + ")"; fc.parentNode.hidden = S.g % 2 === 0; set(S); var A = items(), need = S.g * S.g - (S.f && S.g % 2 ? 1 : 0); er.textContent = A.length < need ? u.own + ": " + A.length + " / " + need : ""; C = []; v.innerHTML = pr.innerHTML = ""; if (A.length < need) return; for (var i = 0; i < S.k; i++) C.push(card(A)); v.innerHTML = C.slice(0, 2).map(html).join(""); var h = ""; for (i = 0; i < C.length; i += 2) h += "<section>" + html(C[i]) + (C[i + 1] ? html(C[i + 1]) : "") + "</section>"; pr.innerHTML = h; rst(); }
    function rst() { pool = shuf(items()); done = []; call.textContent = "\u00a0"; hs.textContent = ""; dr.disabled = false; } var dr = btn(u.draw, function () { if (!pool.length) return; var x = pool.pop(); done.unshift(x); call.textContent = (!S.m && S.n === 75 && S.g === 5 ? "BINGO".charAt(Math.floor((x - 1) / 15)) + " " : "") + x; hs.textContent = done.slice(1).join(" · "); dr.disabled = !pool.length; }, "p big");
    put(E("div", { className: "np" }, [E("div", { className: "bs", style: "margin-top:0" }, [b0, b1]), tw, E("div", { className: "r", style: "margin-top:10px" }, [up, fld(u.grid, sel([[3, "3 × 3"], [4, "4 × 4"], [5, "5 × 5"]], S.g, function () { S.g = +this.value; go(); })), fld(u.nocards, sel(nk, S.k, function () { S.k = +this.value; go(); }))]), E("label", { className: "ck" }, [fc, u.free]), E("div", { className: "bs" }, [btn(u.print, function () { print(); }, "p big"), btn(u.shuffle, go)])]), er, v, E("div", { className: "np bc" }, [call, E("div", { className: "bs" }, [dr, btn(u.reset, rst)]), hs]), pr); go(); window.atB = function () { return { c: C, d: done, p: pool }; };
  };
  G["weekly-study-planner"] = function () {
    var D = { en: "Math,English,Science", de: "Mathe,Deutsch,Englisch", fr: "Maths,Français,Anglais", it: "Matematica,Italiano,Inglese", es: "Matemáticas,Lengua,Inglés", pt: "Matemática,Português,Inglês", nl: "Wiskunde,Nederlands,Engels", pl: "Matematyka,Polski,Angielski", sv: "Matte,Svenska,Engelska", nb: "Matte,Norsk,Engelsk", da: "Matematik,Dansk,Engelsk", tr: "Matematik,Türkçe,İngilizce", id: "Matematika,Bahasa Indonesia,Bahasa Inggris", vi: "Toán,Ngữ văn,Tiếng Anh", th: "คณิตศาสตร์,ภาษาไทย,ภาษาอังกฤษ", ko: "수학,국어,영어", ja: "国語,算数,英語", zh: LG === "zh-TW" ? "數學,國文,英文" : "数学,语文,英语" }, S = get() || { l: (D[l2] || D.en).split(","), a: 15, b: 22, p: {} }, C = ["#bfe3cd", "#fbe3a6", "#c5dcf5", "#f7cdb8", "#dccbf0", "#b9e4e2", "#f5c6d3", "#dfe5b4", "#d9d9d9", "#e8c9a0"], cur = 0, pal = E("div", { className: "bs np" }), tb = E("table", { className: "pl" }), tot = E("div", { className: "pt" }), dn = false, dv = null;
    var ta = E("textarea", { rows: 4, spellcheck: false, value: S.l.join("\n"), onchange: function () { S.l = lines(this.value).slice(0, 10); if (cur >= S.l.length) cur = 0; draw(); } }), hh = []; for (var i = 0; i < 24; i++) hh.push(i); function ho(i) { return new Date(2024, 0, 1, i % 24).toLocaleTimeString(LG, { hour: "numeric" }); }
    function hopt(a) { return a.map(function (i) { return [i, i === 24 ? ho(0) : ho(i)]; }); } var fa = sel(hopt(hh), S.a, function () { S.a = +this.value; if (S.b <= S.a) { S.b = S.a + 1; fb.value = S.b; } draw(); }), fb = sel(hopt(hh.slice(1).concat([24])), S.b, function () { S.b = +this.value; if (S.b <= S.a) { S.a = S.b - 1; fa.value = S.a; } draw(); });
    function cell(td, k) { var n = S.p[k], x = n === undefined ? "" : S.l[n]; td.style.background = x ? C[n] : ""; td.firstChild.textContent = x || "\u00a0"; }
    function sum() { set(S); tot.textContent = ""; S.l.forEach(function (x, n) { var h = 0; for (var k in S.p) { var t = +k.split("-")[1]; if (S.p[k] === n && t >= S.a && t < S.b) h++; } if (h) { var s; try { s = new Intl.NumberFormat(LG, { style: "unit", unit: "hour", unitDisplay: "short" }).format(h); } catch (e) { s = h + " h"; } tot.appendChild(E("span", { x: x + " " + s, style: "background:" + C[n] })); } }); }
    function pt(td, k, v) { if (v === null) delete S.p[k]; else S.p[k] = v; cell(td, k); }
    function draw() { pal.textContent = ""; S.l.forEach(function (x, n) { var b = btn(x, function () { cur = n; mk(); }); b.style.background = C[n]; b.style.color = "#1d2b24"; pal.appendChild(b); }); pal.appendChild(btn(u.erase, function () { cur = -1; mk(); })); mk(); tb.textContent = ""; var h = E("tr", {}, [E("th")]); for (var d = 0; d < 7; d++) h.appendChild(E("th", { x: new Date(2024, 0, 1 + d).toLocaleDateString(LG, { weekday: "short" }) })); tb.appendChild(h); for (var t = S.a; t < S.b; t++) { var r = E("tr", {}, [E("th", { x: ho(t) })]); for (d = 0; d < 7; d++) (function (k, l) { var td = E("td", {}, [E("button", { type: "button", "aria-label": l })]); td.dataset.k = k; cell(td, k); r.appendChild(td); })(d + "-" + t, new Date(2024, 0, 1 + d).toLocaleDateString(LG, { weekday: "long" }) + " " + ho(t)); tb.appendChild(r); } sum(); }
    function mk() { pal.querySelectorAll("button").forEach(function (b, i) { var on = i === (cur < 0 ? S.l.length : cur); b.setAttribute("aria-pressed", on); b.classList.toggle("on", on); }); }
    tb.onclick = function (e) { var td = e.target.closest("td"); if (!td || dn === 2) { dn = false; return; } pt(td, td.dataset.k, cur < 0 || S.p[td.dataset.k] === cur ? null : cur); sum(); };
    tb.onpointerdown = function (e) { var td = e.target.closest("td"); if (!td || e.pointerType !== "mouse") return; dn = 1; dv = [td, cur < 0 || S.p[td.dataset.k] === cur ? null : cur]; }; tb.onpointerover = function (e) { if (!dn || !(e.buttons & 1)) return; var td = e.target.closest("td"); if (!td || td === dv[0] && dn === 1) return; if (dn === 1) pt(dv[0], dv[0].dataset.k, dv[1]); dn = 2; pt(td, td.dataset.k, dv[1]); sum(); }; addEventListener("pointerup", function () { if (dn) setTimeout(function () { dn = false; }, 0); });
    put(E("div", { className: "np at-two" }, [fe(u.subject, ta), E("div", {}, [E("div", { className: "r" }, [fld(u.from, fa), fld(u.to, fb)])])]), pal, E("div", { className: "sc" }, [tb]), tot, E("div", { className: "bs np" }, [btn(u.print, function () { print(); }, "p big"), btn(u.reset, function () { S.p = {}; draw(); })])); draw(); window.atPl = S;
  };
  G["study-timer"] = function () {
    var S = get() || { f: 25, b: 5, l: 15 }, ph = 0, rd = 0, left = S.f * 60000, end = 0, run = false, iv = 0, TT = document.title, box = E("div", { className: "at-fs" }), lb = E("div", { className: "ph", "aria-live": "polite" }), n = E("div", { className: "big-n", role: "timer" }), bar = E("i"), dots = E("div", { className: "atrd" }), go = btn(u.start, function () { if (run) stop(); else start(); }, "p big");
    function dur() { return (ph === 0 ? S.f : ph === 1 ? S.b : S.l) * 60000; } function nextP() { if (ph === 0) { rd++; ph = rd % 4 === 0 ? 2 : 1; } else ph = 0; }
    function show() { var s = Math.max(0, Math.ceil(left / 1000)); n.textContent = Math.floor(s / 60) + ":" + p2(s % 60); lb.textContent = ph === 0 ? u.focus : ph === 1 ? u.brk : u.longbrk; box.classList.toggle("rest", ph > 0); bar.style.width = Math.max(0, left) / dur() * 100 + "%"; go.textContent = run ? u.pause : u.start; document.title = run ? n.textContent + " " + lb.textContent + " – " + TT : TT; var h = u.rounds + " "; for (var i = 0; i < 4; i++) h += '<i class="' + (i < (ph === 2 ? 4 : rd % 4) ? "on" : "") + '"></i>'; dots.innerHTML = h + " " + rd; }
    function stop() { if (run) left = end - Date.now(); run = false; clearInterval(iv); wake(false); show(); } function start() { beep(0); run = true; wake(true); end = Date.now() + left; iv = setInterval(tick, 200); show(); } function tick() { left = end - Date.now(); if (left <= 0) { var g = 0; while (left <= 0 && g++ < 50) { nextP(); end += dur(); left = end - Date.now(); } if (left <= 0) { left = dur(); end = Date.now() + left; } beep(ph === 0 ? 2 : 4); } show(); }
    function f(k, t, mx) { return fld(t + " (" + u.min + ")", E("input", { type: "number", min: 1, max: mx, value: S[k], onchange: function () { var v = Math.min(mx, Math.max(1, Math.round(+this.value) || 1)); this.value = v; S[k] = v; set(S); if (!run && ((k === "f" && ph === 0) || (k === "b" && ph === 1) || (k === "l" && ph === 2))) { left = dur(); show(); } } })); }
    [lb, n, E("div", { className: "bar" }, [bar]), dots, E("div", { className: "bs" }, [go, btn(u.next, function () { var r = run; stop(); nextP(); left = dur(); if (r) start(); else show(); }), btn(u.reset, function () { stop(); ph = rd = 0; left = dur(); show(); }), btn(u.full, function () { full(box); })])].forEach(function (x) { box.appendChild(x); }); put(box, E("div", { className: "r" }, [f("f", u.focus, 180), f("b", u.brk, 60), f("l", u.longbrk, 120)])); show(); window.atT = function () { return [ph, rd, left]; };
  };
  G["printable-paper"] = function () {
    var T = [["lined", [6, 7, 8, 9, 10, 12], 8], ["graph", [4, 5, 6, 7, 10], 5], ["dots", [4, 5, 7, 10], 5], ["handw", [9, 12, 15, 18, 24], 15], ["music", [6, 7, 8, 10], 8]], us = /-(US|CA|MX|PH)$/i.test(navigator.language || ""), S = get() || { t: 0, s: {}, z: us ? "Letter" : "A4" }, row = E("div", { className: "bs np", style: "margin-top:0" }), sp = E("div"), v = E("div", { className: "pp" }), css = E("style");
    function svg() { var W = S.z === "A4" ? 210 : 215.9, H = S.z === "A4" ? 296 : 278.4, t = T[S.t][0], g = S.s[t] || T[S.t][2], x0 = 12, x1 = W - 12, y0 = 14, y1 = H - 12, h = "", y, x; function ln(a, b, c, d, w, k, e) { h += '<path d="M' + a.toFixed(2) + " " + b.toFixed(2) + "L" + c.toFixed(2) + " " + d.toFixed(2) + '" stroke="' + k + '" stroke-width="' + w + '"' + (e ? ' stroke-dasharray="' + e + '"' : "") + "/>"; }
      if (t === "lined") { for (y = y0 + 14; y <= y1; y += g) ln(x0, y, x1, y, .25, "#7fa3c4"); ln(x0 + 20, y0, x0 + 20, y1, .3, "#e09a9a"); }
      else if (t === "graph" || t === "dots") { var nx = Math.floor((x1 - x0) / g), ny = Math.floor((y1 - y0) / g), ax = (W - nx * g) / 2, ay = (H - ny * g) / 2, i, j; if (t === "graph") { for (i = 0; i <= nx; i++) ln(ax + i * g, ay, ax + i * g, ay + ny * g, i % 5 ? .18 : .36, "#8ab39c"); for (j = 0; j <= ny; j++) ln(ax, ay + j * g, ax + nx * g, ay + j * g, j % 5 ? .18 : .36, "#8ab39c"); } else for (j = 0; j <= ny; j++) h += '<path d="M' + ax.toFixed(2) + " " + (ay + j * g).toFixed(2) + "h" + (nx * g + .01).toFixed(2) + '" stroke="#777" stroke-width=".55" stroke-linecap="round" stroke-dasharray="0 ' + g + '"/>'; }
      else if (t === "handw") { var k = g / 3; for (y = y0 + 4; y + g <= y1; y += g + Math.max(4, k)) { ln(x0, y, x1, y, .25, "#7fa3c4"); ln(x0, y + k, x1, y + k, .25, "#7fa3c4", "2 1.5"); ln(x0, y + 2 * k, x1, y + 2 * k, .4, "#c96b6b"); ln(x0, y + g, x1, y + g, .25, "#7fa3c4"); } }
      else for (y = y0 + 6; y + g <= y1; y += g * 2.2) for (x = 0; x < 5; x++) ln(x0, y + x * g / 4, x1, y + x * g / 4, .2, "#222");
      return '<svg viewBox="0 0 ' + W + " " + H + '" style="--w:' + W + "mm;--h:" + H + 'mm" fill="none" role="img" aria-label="' + u[t] + '">' + h + "</svg>"; }
    function go() { set(S); var t = T[S.t]; row.querySelectorAll("button").forEach(function (b, i) { b.setAttribute("aria-pressed", i === S.t); }); sp.textContent = ""; sp.appendChild(fld(u.spacing, sel(t[1].map(function (x) { return [x, nf(x) + " mm"]; }), S.s[t[0]] || t[2], function () { S.s[t[0]] = +this.value; go(); }))); v.innerHTML = svg(); css.textContent = "@media print{@page{size:" + (S.z === "A4" ? "A4" : "letter") + " portrait;margin:0}}"; }
    T.forEach(function (t, i) { row.appendChild(btn(u[t[0]], function () { S.t = i; go(); })); }); document.head.appendChild(css); put(row, E("div", { className: "r np", style: "max-width:460px;margin:0 auto 12px" }, [sp, E("div", {}, [E("span", { className: "lb", x: "A4 / Letter" }), sel([["A4", "A4"], ["Letter", "Letter"]], S.z, function () { S.z = this.value; go(); })]), E("div", {}, [btn(u.print, function () { print(); }, "p")])]), v); go();
  };
  G["word-search-maker"] = function () {
    var W8 = { en: "RABBIT,TIGER,HORSE,MONKEY,SHEEP,DOLPHIN,EAGLE,TURTLE", de: "HASE,TIGER,PFERD,AFFE,SCHAF,DELFIN,ADLER,IGEL", fr: "LAPIN,TIGRE,CHEVAL,SINGE,MOUTON,DAUPHIN,AIGLE,TORTUE", it: "CONIGLIO,TIGRE,CAVALLO,SCIMMIA,PECORA,DELFINO,AQUILA,RICCIO", es: "CONEJO,TIGRE,CABALLO,MONO,OVEJA,DELFÍN,ÁGUILA,TORTUGA", pt: "COELHO,TIGRE,CAVALO,MACACO,OVELHA,GOLFINHO,ÁGUIA,TARTARUGA", nl: "KONIJN,TIJGER,PAARD,AAP,SCHAAP,DOLFIJN,AREND,EGEL", pl: "KRÓLIK,TYGRYS,KOŃ,MAŁPA,OWCA,DELFIN,ORZEŁ,ŻÓŁW", sv: "KANIN,TIGER,HÄST,APA,FÅR,DELFIN,ÖRN,IGELKOTT", nb: "KANIN,TIGER,HEST,APEKATT,SAU,DELFIN,ØRN,PINNSVIN", da: "KANIN,TIGER,HEST,ABE,FÅR,DELFIN,ØRN,PINDSVIN", tr: "TAVŞAN,KAPLAN,MAYMUN,KOYUN,YUNUS,KARTAL,KİRPİ,ÖRDEK", id: "KELINCI,HARIMAU,KUDA,MONYET,DOMBA,ELANG,BEBEK,GAJAH", vi: "RABBIT,TIGER,HORSE,MONKEY,SHEEP,DOLPHIN,EAGLE,TURTLE", th: "RABBIT,TIGER,HORSE,MONKEY,SHEEP,DOLPHIN,EAGLE,TURTLE", ko: "호랑이,원숭이,고슴도치,다람쥐,돌고래,독수리,거북이,코끼리", ja: "ウサギ,トラ,ライオン,キリン,イルカ,ペンギン,カメ,ゾウ", zh: "RABBIT,TIGER,HORSE,MONKEY,SHEEP,DOLPHIN,EAGLE,TURTLE" };
    var S = get() || { w: (W8[l2] || W8.en).split(",").slice(0, 4).join("\n"), n: 12, d: 1, r: 0 }, gd = [], pl = [], out = [], n = 0, found = {}, pick = -1, ans = false, tb = E("div", { className: "awg" }), ls = E("div", { className: "awl" }), er = E("div", { className: "er np" }), pr = E("div", { className: "at-pr aws" }), sg = window.Intl && Intl.Segmenter ? new Intl.Segmenter(LG) : null;
    function gr(s) { s = s.normalize("NFC"); return sg ? Array.from(sg.segment(s), function (x) { return x.segment; }) : Array.from(s); } function up(s) { try { return s.toLocaleUpperCase(LG); } catch (e) { return s.toUpperCase(); } }
    function words() { var s = {}; return lines(S.w).map(function (x) { return [x, gr(up(x).replace(/[^\p{L}\p{M}\p{N}]/gu, ""))]; }).filter(function (x) { var k = x[1].join(""); if (x[1].length < 2 || s[k]) return false; return s[k] = 1; }).slice(0, 60); }
    function make() {
      set(S); var W = words().sort(function (a, b) { return b[1].length - a[1].length; }), D = [[0, 1], [1, 0]], best = null; n = S.n; if (S.d) D.push([1, 1], [-1, 1]); if (S.r) D = D.concat(D.map(function (d) { return [-d[0], -d[1]]; }));
      for (var t = 0; t < 30; t++) { var g = new Array(n * n).fill(""), P = [], O = []; shuf(W).sort(function (a, b) { return b[1].length - a[1].length; }).forEach(function (w) { var L = w[1], c = [], k = L.length; D.forEach(function (d) { for (var r = 0; r < n; r++) for (var q = 0; q < n; q++) { var er = r + d[0] * (k - 1), eq = q + d[1] * (k - 1); if (er < 0 || eq < 0 || er >= n || eq >= n) continue; var ov = 0, ok = true; for (var i = 0; i < k; i++) { var h = g[(r + d[0] * i) * n + q + d[1] * i]; if (h) { if (h !== L[i]) { ok = false; break; } ov++; } } if (ok && ov < k) c.push([r, q, d, ov]); } }); if (!c.length) { O.push(w[0]); return; } var m = c.filter(function (x) { return x[3] > 0; }), z = m.length && rnd(3) === 0 ? m : c, dd = D[rnd(D.length)], y = z.filter(function (x) { return x[2] === dd; }); if (y.length) z = y; var x = z[rnd(z.length)], cs = []; for (var i = 0; i < k; i++) { var id = (x[0] + x[2][0] * i) * n + x[1] + x[2][1] * i; g[id] = L[i]; cs.push(id); } P.push({ w: w[0], c: cs }); }); if (!best || O.length < best[2].length) best = [g, P, O]; if (!O.length) break; }
      gd = best[0]; pl = best[1]; out = best[2]; var al = []; W.forEach(function (w) { al = al.concat(w[1]); }); var lat = W.every(function (w) { return /^[\p{Script=Latin}\p{N}]+$/u.test(w[1].join("")); }); if (lat) al = al.concat(up("abcdefghijklmnoprstuvz").split("")); if (!al.length) al = ["A"]; gd = gd.map(function (x) { return x || al[rnd(al.length)]; }); found = {}; pick = -1; ans = false; draw();
    }
    function tbl(a) { var m = {}; if (a) pl.forEach(function (p) { p.c.forEach(function (i) { m[i] = 1; }); }); return '<div class="awg" style="--n:' + n + '">' + gd.map(function (x, i) { return '<span class="' + (m[i] ? "on" : "") + '">' + x + "</span>"; }).join("") + "</div>"; }
    function esc(s) { return E("i", { x: s }).innerHTML; } function list(l) { return pl.map(function (p, i) { return '<span class="' + (l && found[i] ? "on" : "") + '">' + esc(p.w) + "</span>"; }).join(""); }
    function draw() { var m = {}; pl.forEach(function (p, i) { if (found[i] || ans) p.c.forEach(function (c) { m[c] = 1; }); }); tb.style.setProperty("--n", n); tb.innerHTML = gd.map(function (x, i) { return '<span data-i="' + i + '" class="' + (i === pick ? "pk" : m[i] ? "on" : "") + '">' + x + "</span>"; }).join(""); ls.innerHTML = list(1); er.textContent = out.length ? "– " + out.join(", ") : ""; ab.setAttribute("aria-pressed", ans); var k = Object.keys(found).length; ms.textContent = k ? (k === pl.length ? u.done + " " : "") + k + " / " + pl.length : ""; pr.innerHTML = "<section><h2><span>" + u.name + " ____________________</span><span>" + u.date + " ____________</span></h2>" + tbl(0) + '<div class="awl">' + list(0) + "</div></section><section><h2>" + u.answers + "</h2>" + tbl(1) + "</section>"; }
    tb.onclick = function (e) { var s = e.target.closest("span"); if (!s || !s.dataset.i) return; var i = +s.dataset.i; if (pick < 0) pick = i; else { var a = pick; pick = -1; if (a !== i) { var hit = -1; pl.forEach(function (p, k) { var f = p.c[0], l = p.c[p.c.length - 1]; if ((f === a && l === i) || (f === i && l === a)) hit = k; }); if (hit >= 0) found[hit] = 1; else pick = i; } } draw(); };
    var ms = E("div", { className: "msg ok np", "aria-live": "polite" }), ab = btn(u.answers, function () { ans = !ans; draw(); }), ta = E("textarea", { rows: 8, spellcheck: false, value: S.w, onchange: function () { S.w = this.value; make(); } }); function ck(k, t) { return E("label", { className: "ck" }, [E("input", { type: "checkbox", checked: !!S[k], onchange: function () { S[k] = this.checked ? 1 : 0; make(); } }), t]); }
    put(E("div", { className: "np at-two" }, [fe(u.own, ta), E("div", {}, [E("div", { style: "margin-bottom:8px" }, [sel([8, 10, 12, 14, 16, 18, 20].map(function (x) { return [x, x + " × " + x]; }), S.n, function () { S.n = +this.value; make(); })]), ck("d", u.diag), ck("r", u.rev), E("div", { className: "bs" }, [btn(u.print, function () { print(); }, "p big"), btn(u.shuffle, make), ab])])]), er, tb, ms, ls, pr); make(); window.atWS = function () { return { g: gd, p: pl, o: out, n: n, f: found }; };
  };
  G.metronome = function () {
    var S = get() || { b: 100, m: 4 }, run = false, cx = null, nx = 0, bt = 0, iv = 0, taps = [], q = [], n = E("div", { className: "big-n" }), dots = E("div", { className: "awd", "aria-hidden": "true" }), rg = E("input", { type: "range", min: 30, max: 240, step: 1, "aria-label": u.bpm, className: "awr", oninput: function () { bpm(+this.value); } }), go = btn(u.start, function () { if (run) stop(); else start(); }, "p big");
    function bpm(v) { S.b = Math.min(240, Math.max(30, Math.round(v) || 100)); n.innerHTML = S.b + "<small>" + u.bpm + "</small>"; rg.value = S.b; set(S); } function dd() { dots.textContent = ""; for (var i = 0; i < S.m; i++) dots.appendChild(E("i")); }
    function tick() { while (nx < cx.currentTime + .25) { var o = cx.createOscillator(), g = cx.createGain(), hi = S.m > 1 && bt === 0; o.frequency.value = hi ? 1500 : 950; g.gain.setValueAtTime(.0001, nx); g.gain.exponentialRampToValueAtTime(hi ? .8 : .5, nx + .002); g.gain.exponentialRampToValueAtTime(.0001, nx + .06); o.connect(g); g.connect(cx.destination); o.start(nx); o.stop(nx + .07); q.push([nx, bt]); window.atM = (window.atM || []).concat([[nx, bt]]).slice(-50); bt = (bt + 1) % S.m; nx += 60 / S.b; } }
    function fr() { if (!run) return; while (q.length && q[0][0] <= cx.currentTime) { var b = q.shift()[1]; Array.prototype.forEach.call(dots.children, function (d, i) { d.className = i === b ? "on" : ""; }); } requestAnimationFrame(fr); }
    function start() { try { cx = cx || new (window.AudioContext || window.webkitAudioContext)(); cx.resume(); } catch (e) { return; } run = true; bt = 0; q = []; nx = cx.currentTime + .08; tick(); iv = setInterval(tick, 60); wake(true); go.textContent = u.pause; fr(); } function stop() { run = false; clearInterval(iv); wake(false); go.textContent = u.start; Array.prototype.forEach.call(dots.children, function (d) { d.className = ""; }); }
    var tp = btn(u.tap, function () { var t = performance.now(); if (taps.length && t - taps[taps.length - 1] > 2500) taps = []; taps.push(t); taps = taps.slice(-8); if (taps.length > 1) bpm(60000 * (taps.length - 1) / (taps[taps.length - 1] - taps[0])); }), ps = E("div", { className: "bs" }); [60, 80, 100, 120, 140].forEach(function (x) { ps.appendChild(btn(String(x), function () { bpm(x); })); });
    put(n, dots, E("div", { className: "awt" }, [E("button", { type: "button", x: "−", "aria-label": u.bpm + " −1", onclick: function () { bpm(S.b - 1); } }), rg, E("button", { type: "button", x: "+", "aria-label": u.bpm + " +1", onclick: function () { bpm(S.b + 1); } })]), E("div", { className: "bs" }, [go, tp]), ps, E("div", { style: "max-width:240px;margin:auto" }, [fld(u.beats, sel([1, 2, 3, 4, 5, 6, 7, 8, 9, 12].map(function (x) { return [x, String(x)]; }), S.m, function () { S.m = +this.value; bt = 0; set(S); dd(); }))])); dd(); bpm(S.b);
  };
  G["unit-converter"] = function () {
    var U = { length: [["mm", "millimeter", .001], ["cm", "centimeter", .01], ["m", "meter", 1], ["km", "kilometer", 1000], ["in", "inch", .0254], ["ft", "foot", .3048], ["yd", "yard", .9144], ["mi", "mile", 1609.344]], mass: [["mg", 0, 1e-6], ["g", "gram", .001], ["kg", "kilogram", 1], ["t", 0, 1000], ["oz", "ounce", .028349523125], ["lb", "pound", .45359237], ["st", "stone", 6.35029318]], temp: [["°C", "celsius"], ["°F", "fahrenheit"], ["K", 0]], area: [["cm²", 0, 1e-4], ["m²", 0, 1], ["ha", "hectare", 1e4], ["km²", 0, 1e6], ["in²", 0, 6.4516e-4], ["ft²", 0, .09290304], ["ac", "acre", 4046.8564224], ["mi²", 0, 2589988.110336]], volume: [["ml", "milliliter", .001], ["l", "liter", 1], ["m³", 0, 1000], ["tsp (US)", 0, .00492892159375], ["tbsp (US)", 0, .01478676478125], ["fl oz (US)", 0, .0295735295625], ["cup (US)", 0, .2365882365], ["pt (US)", 0, .473176473], ["qt (US)", 0, .946352946], ["gal (US)", 0, 3.785411784], ["gal (UK)", 0, 4.54609]], speed: [["m/s", "meter-per-second", 1], ["km/h", "kilometer-per-hour", 1 / 3.6], ["mph", "mile-per-hour", .44704], ["kn", 0, 1852 / 3600]], time: [["s", "second", 1], ["min", "minute", 60], ["h", "hour", 3600], ["d", "day", 86400], ["wk", "week", 604800]] }, DF = { length: [4, 1], mass: [5, 2], temp: [0, 1], area: [1, 5], volume: [9, 1], speed: [1, 2], time: [2, 1] };
    var S = get() || { k: "length", v: "1", f: {} }, row = E("div", { className: "bs", style: "margin-top:0" }), inp = E("input", { type: "text", inputMode: "decimal", value: S.v, "aria-label": u.numbers, className: "awi", oninput: function () { S.v = this.value; go(); } }), a, b, sl = E("div", { className: "awu" }), out = E("div", { className: "at-res", "aria-live": "polite" }), tb = E("div", { className: "sc" }), er = E("div", { className: "er" });
    function nm(x) { if (!x[1]) return x[0]; try { var t = new Intl.NumberFormat(LG, { style: "unit", unit: x[1], unitDisplay: "long" }).formatToParts(1).filter(function (p) { return p.type === "unit"; }).map(function (p) { return p.value.trim(); }).join(" "); return t && t !== x[0] ? t + " (" + x[0] + ")" : x[0]; } catch (e) { return x[0]; } }
    function fm(v) { if (v !== 0 && (Math.abs(v) < 1e-6 || Math.abs(v) >= 1e15)) return v.toExponential(6).replace(/\.?0+e/, "e").replace("e+", "e").replace(/e(-?\d+)/, " × 10^$1"); return new Intl.NumberFormat(LG, { maximumSignificantDigits: 8 }).format(v); }
    function cv(k, v, i, j) { if (i === j) return v; if (k === "temp") { var c = i === 0 ? v : i === 1 ? (v - 32) / 1.8 : v - 273.15; return +(j === 0 ? c : j === 1 ? c * 1.8 + 32 : c + 273.15).toFixed(9); } return v * U[k][i][2] / U[k][j][2]; } window.atCv = cv; window.atU = U;
    function F() { return S.f[S.k] || (S.f[S.k] = DF[S.k].slice()); }
    function go() { set(S); var k = S.k, v = num(S.v), f = F(); er.textContent = isNaN(v) ? u.error : ""; out.innerHTML = tb.innerHTML = ""; if (isNaN(v)) return; out.innerHTML = fm(v) + " " + U[k][f[0]][0] + " =<b>" + fm(cv(k, v, f[0], f[1])) + " " + U[k][f[1]][0] + "</b>"; tb.innerHTML = "<table>" + U[k].map(function (x, i) { return i === f[0] ? "" : "<tr><th>" + nm(x) + "</th><td><b>" + fm(cv(k, v, f[0], i)) + "</b> " + x[0] + "</td></tr>"; }).join("") + "</table>"; }
    function ui() { row.querySelectorAll("button").forEach(function (x) { x.setAttribute("aria-pressed", x.dataset.k === S.k); }); var o = U[S.k].map(function (x, i) { return [i, nm(x)]; }), f = F(); a = sel(o, f[0], function () { f[0] = +this.value; go(); }); b = sel(o, f[1], function () { f[1] = +this.value; go(); }); a.setAttribute("aria-label", u.from); b.setAttribute("aria-label", u.to); sl.textContent = ""; [inp, a, E("button", { type: "button", x: "⇄", "aria-label": "⇄", onclick: function () { f.reverse(); ui(); } }), b].forEach(function (x) { sl.appendChild(x); }); go(); }
    Object.keys(U).forEach(function (k) { var t = btn(u[k], function () { S.k = k; ui(); }); t.dataset.k = k; row.appendChild(t); }); put(row, sl, er, out, tb); ui();
  };
  G["average-calculator"] = function () {
    var ta = E("textarea", { rows: 4, value: get() || (DOT ? "7 8.5 9 6 8.5 10" : "7 8,5 9 6 8,5 10"), spellcheck: false, inputMode: "text", oninput: function () { go(); } }), er = E("div", { className: "er" }), o = E("div", { className: "at-n", "aria-live": "polite" }), w = E("div", { className: "awk" });
    function parse(s) { var t = s.split(DOT ? /[\s,;，、]+/ : /[\s;]+/).map(function (x) { return x.replace(/,$/, ""); }).filter(Boolean), r = []; t.forEach(function (x) { if (!DOT && /^-?[\d.]+(,-?[\d.]+){2,}$/.test(x)) r = r.concat(x.split(",")); else r.push(x); }); return r.map(num); }
    function st(a) { var n = a.length, s = a.slice().sort(function (x, y) { return x - y; }), t = a.reduce(function (x, y) { return x + y; }, 0), m = t / n, c = {}, mx = 0, md = [], v = 0; s.forEach(function (x) { c[x] = (c[x] || 0) + 1; mx = Math.max(mx, c[x]); v += (x - m) * (x - m); }); var ks = Object.keys(c); if (mx > 1 && !(ks.length > 1 && ks.every(function (k) { return c[k] === mx; }))) md = ks.filter(function (k) { return c[k] === mx; }).map(Number).sort(function (x, y) { return x - y; }); return { n: n, s: s, t: +t.toFixed(10), m: m, e: n % 2 ? s[(n - 1) / 2] : (s[n / 2 - 1] + s[n / 2]) / 2, o: md, r: +(s[n - 1] - s[0]).toFixed(10), p: Math.sqrt(v / n), q: n > 1 ? Math.sqrt(v / (n - 1)) : NaN }; } window.atSt = function (x) { return st(parse(x)); };
    function go() { set(ta.value); var a = parse(ta.value), bad = a.some(isNaN); er.textContent = bad ? u.error : ""; a = a.filter(function (x) { return !isNaN(x); }); o.innerHTML = w.innerHTML = ""; if (!a.length) return; var r = st(a), J = [[u.mean, nf(r.m, 4), 1], [u.median, nf(r.e, 4), 1], [u.mode, r.o.length ? r.o.map(function (x) { return nf(x, 4); }).join(DOT ? ", " : "; ") : "–", 1], [u.range, nf(r.r, 4)], [u.total, nf(r.t, 4)], [u.howmany, nf(r.n)], [u.smallest, nf(r.s[0], 4)], [u.largest, nf(r.s[r.n - 1], 4)], [u.sd + " (σ)", nf(r.p, 4)], [u.sd + " (s)", isNaN(r.q) ? "–" : nf(r.q, 4)]]; o.innerHTML = J.map(function (x) { return '<div class="' + (x[2] ? "m" : "") + '"><b>' + x[1] + "</b>" + x[0] + "</div>"; }).join(""); var md = r.n % 2 ? [(r.n - 1) / 2] : [r.n / 2 - 1, r.n / 2]; w.innerHTML = r.s.slice(0, 200).map(function (x, i) { return '<span class="' + (md.indexOf(i) >= 0 ? "on" : "") + '">' + nf(x, 6) + "</span>"; }).join("") + "<p>" + (r.n <= 12 ? "(" + a.map(function (x) { return x < 0 ? "(" + nf(x, 6) + ")" : nf(x, 6); }).join(" + ") + ") " : nf(r.t, 4) + " ") + (OP.div === "/" ? "/" : OP.div) + " " + r.n + " " + (Math.abs(r.m * 1e4 - Math.round(r.m * 1e4)) < 1e-7 ? "=" : "≈") + " <b>" + nf(r.m, 4) + "</b></p>"; }
    put(fe(u.list, ta), er, o, w); go();
  };
  G["noise-meter"] = function () {
    var S = get() || { l: 60, s: 0 }, run = false, st = null, cx = null, an = null, buf = null, lv = 0, over = 0, box = E("div", { className: "at-fs awn" }), n = E("div", { className: "big-n", x: "0" }), bar = E("i"), mk = E("b"), br = E("div", { className: "bar" }, [bar, mk]), ms = E("div", { className: "msg", "aria-live": "polite", x: "\u00a0" }), go = btn(u.start, function () { if (run) stop(); else start(); }, "p big");
    function rng(k, t, a, b) { return fld(t, E("input", { type: "range", min: a, max: b, value: S[k], className: "awr", oninput: function () { S[k] = +this.value; set(S); mk.style.left = S.l + "%"; } })); }
    function lev(r) { return Math.max(0, Math.min(100, (20 * Math.log10(Math.max(r, 1e-6)) + 65 + S.s) * 100 / 60)); } window.atLev = lev;
    function loop() { if (!run) return; an.getFloatTimeDomainData(buf); var s = 0; for (var i = 0; i < buf.length; i++) s += buf[i] * buf[i]; var x = lev(Math.sqrt(s / buf.length)); lv += (x - lv) * (x > lv ? .25 : .06); n.textContent = Math.round(lv); bar.style.width = lv + "%"; if (lv > S.l) over = performance.now(); var o = over && performance.now() - over < 1200; box.classList.toggle("loud", !!o); var t = o ? u.loud : u.quiet; if (ms.textContent !== t) ms.textContent = t; requestAnimationFrame(loop); }
    function start() { if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) { ms.textContent = u.mic; return; } navigator.mediaDevices.getUserMedia({ audio: { echoCancellation: false, noiseSuppression: false, autoGainControl: false } }).then(function (m) { st = m; cx = cx || new (window.AudioContext || window.webkitAudioContext)(); cx.resume(); an = cx.createAnalyser(); an.fftSize = 2048; buf = new Float32Array(an.fftSize); cx.createMediaStreamSource(m).connect(an); run = true; over = 0; wake(true); go.textContent = u.pause; loop(); }).catch(function () { ms.textContent = u.mic; }); }
    function stop() { run = false; if (st) st.getTracks().forEach(function (t) { t.stop(); }); st = null; wake(false); go.textContent = u.start; box.classList.remove("loud"); ms.textContent = "\u00a0"; lv = 0; n.textContent = "0"; bar.style.width = "0"; }
    [n, br, ms, E("div", { className: "bs" }, [go, btn(u.full, function () { full(box); })])].forEach(function (x) { box.appendChild(x); }); put(box, E("div", { className: "r" }, [rng("l", u.limit, 10, 95), rng("s", u.sens, -25, 25)])); bar.style.width = "0"; mk.style.left = S.l + "%";
  };
  G["qr-code-generator"] = function () {
    var ta = E("textarea", { rows: 3, value: get() || "https://www.apu2.com/", spellcheck: false, style: "min-height:96px", oninput: function () { go(); } }), v = E("div", { className: "awq", role: "img", "aria-label": "QR" }), cap = E("p", { className: "awc" }), er = E("div", { className: "er np" }), svg = "", M = null;
    function go() { set(ta.value); var t = ta.value.trim(), q; svg = ""; M = null; v.innerHTML = cap.textContent = er.textContent = ""; b1.disabled = b2.disabled = true; if (!t || !window.qrcode) return; try { qrcode.stringToBytes = function (s) { return Array.from(new TextEncoder().encode(s)); }; q = qrcode(0, "M"); q.addData(t); q.make(); } catch (e) { er.textContent = u.error.replace(/.*/, "max. 2300"); return; } var n = q.getModuleCount(), p = ""; M = q; for (var r = 0; r < n; r++) for (var c = 0; c < n; c++) if (q.isDark(r, c)) { var k = c; while (c + 1 < n && q.isDark(r, c + 1)) c++; p += "M" + (k + 4) + " " + (r + 4) + "h" + (c - k + 1) + "v1h-" + (c - k + 1) + "z"; } svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ' + (n + 8) + " " + (n + 8) + '" shape-rendering="crispEdges"><path fill="#fff" d="M0 0h' + (n + 8) + "v" + (n + 8) + 'H0z"/><path fill="#000" d="' + p + '"/></svg>'; v.innerHTML = svg; cap.textContent = t.length > 120 ? t.slice(0, 117) + "…" : t; b1.disabled = b2.disabled = false; }
    function dl(b, f) { var a = E("a", { href: URL.createObjectURL(b), download: f }); document.body.appendChild(a); a.click(); a.remove(); setTimeout(function () { URL.revokeObjectURL(a.href); }, 5000); }
    function png() { var n = M.getModuleCount() + 8, z = Math.max(4, Math.ceil(1000 / n)), c = E("canvas", { width: n * z, height: n * z }), x = c.getContext("2d"); x.fillStyle = "#fff"; x.fillRect(0, 0, n * z, n * z); x.fillStyle = "#000"; for (var r = 0; r < n - 8; r++) for (var k = 0; k < n - 8; k++) if (M.isDark(r, k)) x.fillRect((k + 4) * z, (r + 4) * z, z, z); c.toBlob(function (b) { dl(b, "qr-code.png"); }); } window.atPng = png;
    var b1 = btn(u.dl + " (PNG)", png, "p big"), b2 = btn(u.dl + " (SVG)", function () { dl(new Blob([svg], { type: "image/svg+xml" }), "qr-code.svg"); }); put(E("div", { className: "np" }, [fe(u.qrtext, ta)]), er, v, cap, E("div", { className: "bs np" }, [b1, b2, btn(u.print, function () { print(); })]));
    document.head.appendChild(E("script", { src: SRC.replace(/tools\.js/, "qr.js"), onload: go })); go();
  };
  G["stroop-test"] = function () {
    var C = [["#d32f2f", u.red], ["#1565c0", u.blue], ["#2e7d32", u.green], ["#e6a800", u.yellow]], N = 20, i = 0, ok = 0, t0 = 0, run = false, cur = null, best = get(), w = E("div", { className: "sw", "aria-live": "polite", x: "\u00a0" }), st = E("div", { className: "msg" }), bs = E("div", { className: "sbt" }), go = btn(u.start, start, "p big"), hint = E("p", { className: "sh", x: u.inkhint });
    function next() { if (i >= N) return end(); var a = rnd(4), b = rnd(5) ? (a + 1 + rnd(3)) % 4 : a; cur = b; w.textContent = C[a][1]; w.style.color = C[b][0]; st.textContent = (i + 1) + " / " + N + " · " + u.score + " " + ok; }
    function end() { run = false; var t = (performance.now() - t0) / 1000, sc = Math.round(ok * 1000 / Math.max(t, 1)); w.textContent = "\u00a0"; if (!best || ok > best.o || ok === best.o && t < best.t) { best = { o: ok, t: t }; used = true; set(best); } st.textContent = u.score + " " + ok + " / " + N + " · " + nf(t, 1) + " " + u.sec + (best ? " · " + u.best + " " + best.o + " / " + N + " · " + nf(best.t, 1) + " " + u.sec : ""); go.hidden = false; go.textContent = u.again; window.atSr = [ok, t, sc]; }
    function start() { i = 0; ok = 0; run = true; go.hidden = true; t0 = performance.now(); next(); }
    C.forEach(function (c, k) { var b = E("button", { type: "button", x: c[1], onclick: function () { if (!run) return; if (k === cur) ok++; else { w.classList.add("bad"); setTimeout(function () { w.classList.remove("bad"); }, 200); } i++; next(); } }); b.style.background = c[0]; bs.appendChild(b); });
    put(hint, w, bs, st, E("div", { className: "bs" }, [go])); window.atSt2 = function () { return cur; };
  };
  G["reaction-time-test"] = function () {
    var T = [], st = 0, to = 0, t0 = 0, box = E("button", { type: "button", className: "rt", x: u.start }), list = E("div", { className: "msg", "aria-live": "polite" }), best = get();
    function ms(x) { return Math.round(x) + " ms"; }
    function show() { var a = T.length ? T.reduce(function (x, y) { return x + y; }, 0) / T.length : 0; list.textContent = T.map(ms).join(" · ") + (T.length >= 5 ? "  —  " + u.avgt + " " + ms(a) : "") + (best ? "  (" + u.best + " " + ms(best) + ")" : ""); window.atRt = T.slice(); }
    function arm() { st = 1; box.className = "rt wait"; box.textContent = u.wait; to = setTimeout(function () { st = 2; box.className = "rt go"; box.textContent = u.tapnow; t0 = performance.now(); }, 1500 + rnd(2500)); }
    box.addEventListener("pointerdown", function (e) { e.preventDefault(); if (st === 0 || st === 3) { if (T.length >= 5) T = []; show(); arm(); } else if (st === 1) { clearTimeout(to); st = 3; box.className = "rt soon"; box.textContent = u.toosoon; } else if (st === 2) { var d = performance.now() - t0; T.push(d); st = 3; box.className = "rt"; box.textContent = ms(d) + (T.length < 5 ? " → " + u.next : ""); if (T.length >= 5) { var a = T.reduce(function (x, y) { return x + y; }, 0) / 5; if (!best || a < best) { best = a; used = true; set(Math.round(a)); } box.textContent = u.avgt + " " + ms(a) + " → " + u.again; } show(); } });
    box.addEventListener("keydown", function (e) { if (e.key === " " || e.key === "Enter") { e.preventDefault(); box.dispatchEvent(new PointerEvent("pointerdown")); } });
    put(box, list); show();
  };
  G["typing-test"] = function () {
    var D = { en: ["Reading every day helps you learn new words and write better.", "The best way to learn something is to practice it a little every day.", "A good friend listens, helps and tells you the truth."], de: ["Wer jeden Tag ein wenig liest, lernt viele neue Wörter.", "Übung macht den Meister, auch beim Schreiben auf der Tastatur.", "Am Wochenende fahren wir mit dem Fahrrad an den See."], fr: ["Lire un peu chaque jour aide à apprendre de nouveaux mots.", "C’est en forgeant qu’on devient forgeron, et en tapant qu’on tape vite.", "Le week-end, nous allons au parc avec nos amis."], it: ["Leggere un po’ ogni giorno aiuta a imparare parole nuove.", "La pratica rende perfetti, anche quando si scrive sulla tastiera.", "Nel fine settimana andiamo al mare con gli amici."], es: ["Leer un poco cada día ayuda a aprender palabras nuevas.", "La práctica hace al maestro, también al escribir en el teclado.", "El fin de semana vamos al parque con nuestros amigos."], pt: ["Ler um pouco todos os dias ajuda a aprender palavras novas.", "A prática leva à perfeição, também ao digitar no teclado.", "No fim de semana vamos ao parque com os amigos."], nl: ["Elke dag een beetje lezen helpt om nieuwe woorden te leren.", "Oefening baart kunst, ook bij het typen op het toetsenbord.", "In het weekend fietsen we met vrienden naar het strand."], pl: ["Czytanie każdego dnia pomaga poznać nowe słowa.", "Trening czyni mistrza, także w pisaniu na klawiaturze.", "W weekend jedziemy z przyjaciółmi nad jezioro."], sv: ["Att läsa lite varje dag hjälper dig att lära dig nya ord.", "Övning ger färdighet, även när du skriver på tangentbordet.", "På helgen cyklar vi till sjön med våra vänner."], nb: ["Å lese litt hver dag hjelper deg å lære nye ord.", "Øvelse gjør mester, også når du skriver på tastaturet.", "I helgen sykler vi til sjøen med vennene våre."], da: ["Når du læser lidt hver dag, lærer du mange nye ord.", "Øvelse gør mester, også når du skriver på tastaturet.", "I weekenden cykler vi til stranden med vores venner."], tr: ["Her gün biraz okumak yeni kelimeler öğrenmene yardım eder.", "Klavyede hızlı yazmanın yolu her gün biraz çalışmaktır.", "Hafta sonu arkadaşlarımızla parka gidiyoruz."], id: ["Membaca sedikit setiap hari membantu kita belajar kata baru.", "Latihan setiap hari membuat kita mengetik lebih cepat.", "Pada akhir pekan kami pergi ke taman bersama teman."], vi: ["Đọc sách mỗi ngày giúp em học thêm nhiều từ mới.", "Luyện tập một chút mỗi ngày sẽ giúp em gõ nhanh hơn.", "Cuối tuần chúng em đi công viên cùng bạn bè."], th: ["การอ่านหนังสือทุกวันช่วยให้เรารู้คำศัพท์ใหม่มากขึ้น", "ฝึกพิมพ์ทุกวันวันละนิดจะช่วยให้พิมพ์ได้เร็วขึ้น", "วันหยุดเราไปเที่ยวสวนสาธารณะกับเพื่อน"], ko: ["매일 조금씩 책을 읽으면 새로운 낱말을 많이 배울 수 있습니다.", "날마다 조금씩 연습하면 타자가 빨라집니다.", "주말에 친구들과 함께 공원에 갔습니다."], ja: ["毎日少しずつ本を読むと、新しいことばをたくさん覚えられます。", "毎日少しずつ練習すると、タイピングはどんどん速くなります。", "週末に友だちといっしょに公園で遊びました。"], zh: ["每天读一点书，可以学到很多新的词语。", "每天练习一点点，打字就会越来越快。", "周末我们和朋友一起去公园玩。"] };
    if (LG === "zh-TW") D.zh = ["每天讀一點書，可以學到很多新的詞語。", "每天練習一點點，打字就會越來越快。", "週末我們和朋友一起去公園玩。"];
    var L0 = D[l2] || D.en, k = 0, own = E("textarea", { rows: 3, value: get() || "", spellcheck: false, oninput: function () { set(this.value); if (!run) load(); } }), tx = E("div", { className: "tt", "aria-live": "off" }), inp = E("textarea", { rows: 3, className: "ti", spellcheck: false, autocomplete: "off", autocapitalize: "none", "aria-label": u.typehint }), o = E("div", { className: "at-n" }), T = [], t0 = 0, run = false, done = false, sp = !/^(zh|ja|th)/.test(LG), sg = window.Intl && Intl.Segmenter ? new Intl.Segmenter(LG) : null;
    function gs(x) { return sg ? Array.from(sg.segment(x), function (y) { return y.segment; }) : Array.from(x); }
    function load() { var c = own.value.trim(); T = gs(c || L0[k % L0.length]); inp.value = ""; t0 = 0; run = false; done = false; inp.disabled = false; paint(); }
    function paint() { var v = gs(inp.value), ok = 0, h = ""; T.forEach(function (c, i) { var e = E("i", { x: c }).innerHTML; if (i < v.length) { var g = v[i] === c; if (g) ok++; h += '<span class="' + (g ? "ok" : "ng") + '">' + e + "</span>"; } else h += '<span class="' + (i === v.length ? "cur" : "") + '">' + e + "</span>"; }); tx.innerHTML = h; var n = Math.min(v.length, T.length), m = t0 ? Math.max((performance.now() - t0) / 60000, 1 / 600) : 0, cpm = m ? ok / m : 0, a = n ? ok / n * 100 : 100; o.innerHTML = "<div><b>" + nf(Math.round(cpm)) + "</b>" + u.cpm + "</div>" + (sp ? "<div><b>" + nf(Math.round(cpm / 5)) + "</b>" + u.wpm + "</div>" : "") + "<div><b>" + nf(a, 0) + " %</b>" + u.accuracy + "</div><div><b>" + (n - ok) + "</b>" + u.mistakes + "</div>"; window.atTy = { ok: ok, n: n, cpm: cpm, done: done }; return n; }
    inp.addEventListener("input", function (e) { if (done) return; if (!t0 && inp.value) { t0 = performance.now(); run = true; } var n = paint(); if (n >= T.length && !e.isComposing) { run = false; paint(); done = true; inp.disabled = true; window.atTy.done = true; } });
    setInterval(function () { if (run && document.body.contains(R)) paint(); }, 500);
    put(E("p", { className: "lb", x: u.typehint }), tx, inp, o, E("div", { className: "bs" }, [btn(u.newtext, function () { k++; load(); inp.focus(); }, "p"), btn(u.reset, function () { load(); inp.focus(); })]), E("details", { className: "np" }, [E("summary", { x: u.text }), fe(u.text, own)])); load();
  };
  G["clock-practice"] = function () {
    var S = get() || { l: 1 }, STEP = [60, 30, 15, 5, 1], h = 3, m = 0, ok = 0, all = 0, wait = false, sv = E("div", { className: "ck2" }), hh = E("input", { type: "text", inputMode: "numeric", maxLength: 2, "aria-label": u.hours, className: "ans" }), mm = E("input", { type: "text", inputMode: "numeric", maxLength: 2, "aria-label": u.minutes, className: "ans" }), ms = E("div", { className: "msg", "aria-live": "polite" }), cb = btn(u.check, chk, "p big");
    function face() { var g = '<svg viewBox="0 0 200 200" role="img" aria-label="' + u.whattime + '"><circle cx="100" cy="100" r="94" fill="#fff" stroke="#006633" stroke-width="6"/>'; for (var i = 0; i < 60; i++) { var a = i * Math.PI / 30, r1 = i % 5 ? 86 : 80; g += '<line x1="' + (100 + 90 * Math.sin(a)).toFixed(1) + '" y1="' + (100 - 90 * Math.cos(a)).toFixed(1) + '" x2="' + (100 + r1 * Math.sin(a)).toFixed(1) + '" y2="' + (100 - r1 * Math.cos(a)).toFixed(1) + '" stroke="#1d2b24" stroke-width="' + (i % 5 ? 1 : 2.5) + '"/>'; } for (i = 1; i <= 12; i++) { a = i * Math.PI / 6; g += '<text x="' + (100 + 66 * Math.sin(a)).toFixed(1) + '" y="' + (100 - 66 * Math.cos(a) + 7).toFixed(1) + '" text-anchor="middle" font-size="20" font-weight="700" fill="#1d2b24" font-family="Arial">' + i + "</text>"; } var ha = ((h % 12) + m / 60) * 30, ma = m * 6; g += '<line x1="100" y1="100" x2="100" y2="54" stroke="#1d2b24" stroke-width="7" stroke-linecap="round" transform="rotate(' + ha + ' 100 100)"/><line x1="100" y1="100" x2="100" y2="26" stroke="#006633" stroke-width="4" stroke-linecap="round" transform="rotate(' + ma + ' 100 100)"/><circle cx="100" cy="100" r="6" fill="#1d2b24"/></svg>'; sv.innerHTML = g; window.atCk = [h, m]; }
    function nx() { var s = STEP[S.l], p = [h, m]; do { h = 1 + rnd(12); m = rnd(60 / s) * s; } while (h === p[0] && m === p[1]); face(); hh.value = mm.value = ""; ms.textContent = ""; ms.className = "msg"; wait = false; cb.textContent = u.check; }
    function fmt() { var d = new Date(2024, 0, 1, h, m); try { return d.toLocaleTimeString(LG, { hour: "numeric", minute: "2-digit" }); } catch (e) { return h + ":" + p2(m); } }
    function chk() { if (wait) { nx(); hh.focus(); return; } var a = num(hh.value), b = num(mm.value || "0"); if (isNaN(a)) { hh.focus(); return; } all++; var r = (a % 12) === (h % 12) && b === m; if (r) { ok++; FX.hit(sv); } ms.className = "msg " + (r ? "ok" : "ng"); ms.textContent = (r ? u.right + "! " : "") + fmt() + " (" + ok + "/" + all + ")"; wait = true; cb.textContent = u.next; }
    hh.onkeydown = mm.onkeydown = function (e) { if (e.key === "Enter") chk(); }; hh.oninput = function () { if (hh.value.length >= 2 || (+hh.value > 1)) mm.focus(); };
    var lv = sel([u.lv1, u.lv2, u.lv3, u.lv4, u.lv5].map(function (x, i) { return [i, x]; }), S.l, function () { S.l = +this.value; set(S); nx(); });
    put(E("div", { style: "max-width:260px;margin:0 auto 6px" }, [fld(u.level, lv)]), sv, E("div", { className: "ckin" }, [fld(u.hours, hh), E("b", { x: ":" }), fld(u.minutes, mm)]), E("div", { className: "bs" }, [cb]), ms); nx();
  };
  G["flash-mental-math"] = function () {
    var S = get() || { n: 5, d: 1, s: 1 }, seq = [], run = false, scr = E("div", { className: "fm", "aria-live": "off", x: "\u00a0" }), ans = E("input", { type: "text", inputMode: "numeric", className: "ans", "aria-label": u.answer, autocomplete: "off" }), ms = E("div", { className: "msg", "aria-live": "polite" }), aw = E("div", { hidden: true }), go = btn(u.start, start, "p big"), ok = 0, all = 0, tm = [];
    function opt(k, a, l) { return fld(l, sel(a.map(function (x) { return [x, nf(x)]; }), S[k], function () { S[k] = +this.value; set(S); })); }
    function start() { if (run) return; run = true; aw.hidden = true; ms.textContent = ""; seq = []; var lo = S.d === 1 ? 1 : Math.pow(10, S.d - 1), hi = Math.pow(10, S.d) - 1; for (var i = 0; i < S.n; i++) { var x; do x = lo + rnd(hi - lo + 1); while (seq.length && x === seq[seq.length - 1]); seq.push(x); } window.atFm = seq.slice(); var dt = S.s * 1000, on = dt * .72; go.disabled = true; scr.textContent = "\u00a0"; tm = []; seq.forEach(function (x, i) { tm.push(setTimeout(function () { scr.textContent = nf(x); }, 600 + i * dt)); tm.push(setTimeout(function () { scr.textContent = "\u00a0"; }, 600 + i * dt + on)); }); tm.push(setTimeout(function () { run = false; go.disabled = false; scr.textContent = "?"; aw.hidden = false; ans.value = ""; ans.focus(); }, 600 + seq.length * dt)); }
    function chk() { var v = num(ans.value); if (isNaN(v)) return; var t = seq.reduce(function (a, b) { return a + b; }, 0), r = v === t; all++; if (r) { ok++; FX.at(scr, 24, GOLD, 60); FX.word(pick(u.fx_ok.split("|")), true); } ms.className = "msg " + (r ? "ok" : "ng"); ms.textContent = (r ? u.right + "! " : "") + seq.map(function (x) { return nf(x); }).join(" + ") + " = " + nf(t) + " (" + ok + "/" + all + ")"; aw.hidden = true; scr.textContent = nf(t); go.textContent = u.again; }
    ans.onkeydown = function (e) { if (e.key === "Enter") chk(); }; aw.appendChild(ans); aw.appendChild(E("div", { className: "bs" }, [btn(u.check, chk, "p big")]));
    put(E("div", { className: "r np" }, [opt("n", [3, 4, 5, 7, 10, 15], u.count2), opt("d", [1, 2, 3], u.digits), opt("s", [.4, .6, .8, 1, 1.5, 2], u.speed)]), scr, aw, ms, E("div", { className: "bs" }, [go, btn(u.full, function () { full(R); })]));
  };
  G.whiteboard = function () {
    var cv = E("canvas", { className: "wb", "aria-label": document.title }), c = cv.getContext("2d"), K = ["#1d2b24", "#d32f2f", "#1565c0", "#2e7d32", "#e6a800", "#7b3fa0"], col = K[0], sz = 4, er = false, ST = [], cur = null, W = 0, H = 0, bar = E("div", { className: "bs wbb" });
    function fit() { var r = cv.getBoundingClientRect(), d = window.devicePixelRatio || 1; if (!r.width) return; W = r.width; H = r.height; cv.width = Math.round(W * d); cv.height = Math.round(H * d); c.setTransform(d, 0, 0, d, 0, 0); redraw(); }
    function line(s) { c.strokeStyle = s.c; c.lineWidth = s.w; c.lineCap = c.lineJoin = "round"; c.beginPath(); s.p.forEach(function (p, i) { var x = p[0] * W, y = p[1] * W; if (i) c.lineTo(x, y); else c.moveTo(x, y); }); if (s.p.length === 1) c.lineTo(s.p[0][0] * W + .01, s.p[0][1] * W); c.stroke(); }
    function redraw() { c.fillStyle = "#fff"; c.fillRect(0, 0, W, H); ST.forEach(line); }
    function pt(e) { var r = cv.getBoundingClientRect(); return [(e.clientX - r.left) / W, (e.clientY - r.top) / W]; }
    cv.addEventListener("pointerdown", function (e) { e.preventDefault(); used = true; cv.setPointerCapture(e.pointerId); cur = { c: er ? "#fff" : col, w: er ? sz * 5 : sz * (e.pointerType === "pen" && e.pressure ? .6 + e.pressure : 1), p: [pt(e)] }; ST.push(cur); line(cur); });
    cv.addEventListener("pointermove", function (e) { if (!cur) return; (e.getCoalescedEvents ? e.getCoalescedEvents() : [e]).forEach(function (x) { cur.p.push(pt(x)); }); redraw(); });
    ["pointerup", "pointercancel"].forEach(function (t) { cv.addEventListener(t, function () { cur = null; }); });
    function mark() { bar.querySelectorAll("[data-c]").forEach(function (b) { b.setAttribute("aria-pressed", !er && b.dataset.c === col); }); eb.setAttribute("aria-pressed", er); }
    K.forEach(function (k) { var b = E("button", { type: "button", className: "sw2", "aria-label": u.pen + " " + k, onclick: function () { col = k; er = false; mark(); } }); b.dataset.c = k; b.style.background = k; bar.appendChild(b); });
    var eb = btn(u.eraser, function () { er = !er; mark(); }); bar.appendChild(sel([[2, "S"], [4, "M"], [8, "L"], [14, "XL"]], 4, function () { sz = +this.value; })); bar.appendChild(eb);
    var b2 = E("div", { className: "bs np" }, [btn(u.undo, function () { ST.pop(); redraw(); }), btn(u.clear, function () { ST = []; redraw(); }), btn(u.save, function () { cv.toBlob(function (b) { var a = E("a", { href: URL.createObjectURL(b), download: "whiteboard.png" }); document.body.appendChild(a); a.click(); a.remove(); }); }, "p"), btn(u.full, function () { full(R); })]);
    put(bar, cv, b2); mark(); fit(); addEventListener("resize", fit); document.addEventListener("fullscreenchange", function () { setTimeout(fit, 120); }); window.atWb = ST;
  };
  /* ---------- grade calculator: modes avg, letters, sum, bands, marks, merit, ncea (tools/study_tools/build.py) ---------- */
  G["grade-calculator"] = function () {
    var C = A.cfg, S = get() || {}, md = 0, body = E("div"), tabs = E("div", { className: "bs np", style: "margin-top:0" });
    function esc(s) { return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;"); }
    if (C.modes.length > 1) { C.modes.forEach(function (m, i) { tabs.appendChild(btn(m.tab, function () { open(i); })); }); put(tabs); } put(body);
    function open(i) { md = i; tabs.querySelectorAll("button").forEach(function (b, j) { b.setAttribute("aria-pressed", j === i); }); body.textContent = ""; mode(C.modes[i], S[i] = S[i] || null); }
    function mode(m, sv) {
      var t = m.type, nm = m.rows || C.rows, rows = sv && sv.rows ? sv.rows : nm.map(function (n, i) { var d = m.def[i]; return t === "marks" ? [n, d[0], d[1]] : t === "ncea" ? [n].concat(d) : [n, t === "avg" ? nf(d, 2) : t === "bands" ? String(d) : d, t === "letters" || t === "avg" ? (m.ws ? nf(m.ws[i], 2) : m.w) : 0, 0]; }), X = sv && sv.x ? sv.x : { goal: m.goal !== undefined ? nf(m.goal, 2) : "", nw: m.nw, pass: m.pass !== undefined ? nf(m.pass, 2) : "", bonus: 0, best: 1, lang: "" };
      var box = E("div"), res = E("div", { "aria-live": "polite" }), need = E("div", { className: "at-need" }), er = E("div", { className: "er" });
      function save() { S[md] = { rows: rows, x: X }; set(S); }
      function inp(r, k, lab, w) { return E("input", { type: "text", inputMode: w ? "decimal" : "text", value: r[k], "aria-label": lab, maxLength: w ? 8 : 40, autocomplete: "off", oninput: function () { r[k] = this.value; calc(); } }); }
      function head(a) { return E("div", { className: "h" }, a.map(function (x) { return E("span", { x: x }); }).concat([E("span")])); }
      function opts(a, v, r, k, lab) { var s = sel(a.map(function (x, i) { return [i, x[0]]; }), v, function () { r[k] = +this.value; calc(); }); s.setAttribute("aria-label", lab); return s; }
      function gsel(r) { var s = E("select", { "aria-label": gl, onchange: function () { r[1] = this.value; calc(); } }); m.groups.forEach(function (g, i) { var o = E("optgroup", { label: g[0] }); g[1].forEach(function (x, j) { o.appendChild(E("option", { value: i + "." + j, x: x[0] })); }); s.appendChild(o); }); s.value = r[1]; return s; }
      var gl = m.gl || u.grade, wl = m.wl || u.weight;
      function draw() {
        box.textContent = ""; var c4 = t === "ncea" || m.extra, c2 = t === "sum" || t === "bands" || t === "merit", g = E("div", { className: "at-gr" + (c4 ? " c4" : c2 ? " c2" : "") });
        g.appendChild(head(t === "ncea" ? [u.subject].concat(m.cols) : m.extra ? [u.subject, u.grade, m.el, wl] : c2 ? [u.subject, gl, m.lab || (m.unit ? "Points" : u.result)] : [u.subject, gl, wl]));
        rows.forEach(function (r, i) {
          var c = [inp(r, 0, u.subject)];
          if (t === "ncea") [1, 2, 3].forEach(function (k) { c.push(inp(r, k, m.cols[k - 1], 1)); });
          else if (t === "letters") { c.push(opts(m.map, r[1], r, 1, gl)); if (m.extra) c.push(opts(m.extra, r[3], r, 3, m.el)); c.push(inp(r, 2, wl, 1)); }
          else if (t === "merit") { c.push(opts(m.map, r[1], r, 1, gl)); c.push(E("span", { className: "v" })); }
          else if (t === "sum") { c.push(gsel(r)); c.push(E("span", { className: "v" })); }
          else if (t === "bands") { c.push(inp(r, 1, gl, 1)); c.push(E("span", { className: "v" })); }
          else if (t === "avg" && m.vals) { c.push(sel(m.vals.map(function (v, j) { return [nf(v, 2), m.names[j]]; }), r[1], function () { r[1] = this.value; calc(); })); c.push(inp(r, 2, wl, 1)); }
          else { c.push(inp(r, 1, gl, 1)); c.push(inp(r, 2, wl, 1)); }
          c.push(E("button", { type: "button", className: "x", x: "×", "aria-label": "× " + r[0], disabled: !!m.fixed || rows.length < 2, onclick: function () { rows.splice(i, 1); draw(); calc(); } })); g.appendChild(E("div", { className: "w" }, c));
        });
        box.appendChild(g); if (!m.fixed) box.appendChild(E("div", { className: "bs", style: "justify-content:flex-start;margin:4px 0 10px" }, [btn("+ " + u.add, function () { if (rows.length >= 60) return; rows.push(t === "marks" ? ["", "", 100] : t === "ncea" ? ["", 0, 0, 0] : t === "sum" ? ["", "0.0", 0, 0] : t === "letters" || t === "merit" ? ["", 0, m.w || 1, 0] : t === "avg" && m.vals ? ["", nf(m.vals[2], 2), m.w] : ["", "", m.w || 1]); draw(); calc(); })]));
        if (t === "merit") box.appendChild(E("div", { className: "r" }, [fld(m.lang, sel([["", m.no]].concat(m.map.map(function (x, i) { return [i, x[0]]; })), X.lang, function () { X.lang = this.value; calc(); }))]));
        if (m.bonus) box.appendChild(E("label", { className: "ck" }, [E("input", { type: "checkbox", checked: !!X.bonus, onchange: function () { X.bonus = this.checked ? 1 : 0; calc(); } }), m.bonus[1] + " – " + (rows[0] ? rows[0][0] : "")]));
        if (t === "marks") box.appendChild(E("label", { className: "ck" }, [E("input", { type: "checkbox", checked: !!X.best, onchange: function () { X.best = this.checked ? 1 : 0; calc(); } }), m.bl]));
      }
      function vs(a) { box.querySelectorAll(".v").forEach(function (e, i) { e.textContent = a[i] === undefined || a[i] === null ? "—" : nf(a[i], 1); }); }
      function out(v, big, small, bad) { res.innerHTML = '<div class="at-res' + (bad ? " no" : "") + '">' + esc(v) + "<b>" + esc(big) + "</b>" + small.filter(Boolean).map(function (x) { return "<small>" + esc(x) + "</small>"; }).join("") + "</div>"; }
      function band(v) { var b = m.bands || [], i; if (m.low) { for (i = 0; i < b.length; i++) if (v <= b[i][0] + 1e-9) return b[i][1]; } else for (i = 0; i < b.length; i++) if (v >= b[i][0] - 1e-9) return b[i][1]; return ""; }
      function calc() {
        save(); er.textContent = ""; var s = 0, w = 0, bad = false, i;
        if (t === "avg" || t === "letters") {
          rows.forEach(function (r) { var a = t === "avg" ? (String(r[1]).trim() === "" ? null : num(r[1])) : m.map[r[1]][1] + (m.extra && m.map[r[1]][1] > 0 ? m.extra[r[3]][1] : 0), b = num(r[2]); if (a === null) return; if (isNaN(a) || isNaN(b) || b < 0 || (t === "avg" && (a < m.min || a > m.max))) { bad = true; return; } s += a * b; w += b; });
          if (bad) er.textContent = u.error + (t === "avg" ? " (" + nf(m.min) + "–" + nf(m.max) + ")" : ""); if (!w) { res.textContent = ""; needs(0, 0); return; } var v = s / w, ps = t === "avg" && X.pass !== "" ? num(X.pass) : NaN, fail = !isNaN(ps) && (m.low ? v > ps + 1e-9 : v < ps - 1e-9), un = 0; if (m.extra) rows.forEach(function (r) { un += m.map[r[1]][1] * (num(r[2]) || 0); });
          out(u.avg, nf(v, 2), [band(v), m.mult ? nf(Math.round(v * 100) / 100 * m.mult[0], 1) + " " + m.mult[1] : "", m.extra ? "Unweighted: " + nf(un / w, 2) : "", (t === "letters" ? wl : "") && wl + ": " + nf(w, 2)], fail); needs(s, w);
        } else if (t === "sum") { var P = rows.map(function (r) { var k = r[1].split("."); return m.groups[+k[0]][1][+k[1]][1]; }); if (m.bonus && X.bonus && P.length && rows[0][1].charAt(0) === "0" && P[0] >= m.bonus[2]) P[0] += m.bonus[0]; vs(P); var q = P.slice().sort(function (a, b) { return b - a; }).slice(0, m.best || 99); out(m.tot || u.total, nf(q.reduce(function (a, b) { return a + b; }, 0)), [m.max ? "Maximum " + m.max : "", m.best && P.length > m.best ? "Best " + m.best + " of " + P.length + " subjects" : ""]); }
        else if (t === "bands") { var B = rows.map(function (r) { var x = num(r[1]); if (String(r[1]).trim() === "") return null; if (isNaN(x) || x < 0 || x > 100) { bad = true; return null; } for (var j = 0; j < m.bands.length; j++) if (x >= m.bands[j][0]) return m.bands[j][1]; }); vs(B); if (bad) er.textContent = u.error + " (0–100)"; var z = B.filter(function (x) { return x !== null; }).sort(function (a, b) { return m.low ? a - b : b - a; }).slice(0, m.n); out(m.tot, nf(z.reduce(function (a, b) { return a + b; }, 0)), [m.low ? "Best possible score: " + m.n : "Maximum " + m.max, z.length < m.n ? z.length + " / " + m.n + " subjects" : ""]); }
        else if (t === "marks") { var Q = rows.map(function (r) { var a = num(r[1]), b = num(r[2]); if (String(r[1]).trim() === "") return null; if (isNaN(a) || isNaN(b) || b <= 0 || a < 0 || a > b) { bad = true; return null; } return [a, b]; }).filter(Boolean); if (bad) er.textContent = u.error; if (X.best && Q.length > m.best) Q = Q.sort(function (a, b) { return b[0] / b[1] - a[0] / a[1]; }).slice(0, m.best); Q.forEach(function (x) { s += x[0]; w += x[1]; }); if (w) out(m.tot, pc(s / w * 100), [nf(s) + " / " + nf(w)]); else res.textContent = ""; }
        else if (t === "merit") { var V = rows.map(function (r) { return m.map[r[1]][1]; }); vs(V); var T = V.slice().sort(function (a, b) { return b - a; }).slice(0, m.best).reduce(function (a, b) { return a + b; }, 0) + (X.lang === "" ? 0 : m.map[+X.lang][1]); out("Meritvärde", nf(T, 1), [(X.lang === "" ? "Högsta värdet är 320" : "Högsta värdet är 340")]); }
        else { var c = [0, 0, 0]; rows.forEach(function (r) { [1, 2, 3].forEach(function (k) { var x = String(r[k]).trim() === "" ? 0 : num(r[k]); if (isNaN(x) || x < 0) bad = true; else c[k - 1] += x; }); }); if (bad) er.textContent = u.error; var all = c[0] + c[1] + c[2], me = c[1] + c[2]; out("Credits", nf(all) + " / 60", [all >= 60 ? "You have the 60 credits for this level. You also need the 20-credit co-requisite." : nf(60 - all) + " more credits needed", c[2] >= 50 ? "Excellence endorsement reached" : me >= 50 ? "Merit endorsement reached. " + nf(50 - c[2]) + " more Excellence credits for Excellence" : nf(50 - me) + " more credits at Merit or Excellence for a Merit endorsement"]); }
      }
      var nr = E("p", { className: "win", style: "font-size:24px;margin:4px 0" });
      function needs(s, w) { if (t !== "avg") return; var g = num(X.goal), n = num(X.nw); if (isNaN(g) || !(n > 0)) { nr.textContent = "—"; return; } var x = (g * (w + n) - s) / n, r = m.low ? Math.floor(x * 100 + 1e-6) / 100 : Math.ceil(x * 100 - 1e-6) / 100, easy = m.low ? r >= m.max : r <= m.min, no = m.low ? r < m.min : r > m.max; nr.className = "win " + (no ? "ng" : "ok"); nr.textContent = u.need + ": " + (easy ? nf(m.low ? m.max : m.min) + " ✓" : nf(r, 2) + (no ? " ✕ (" + nf(m.min) + "–" + nf(m.max) + ")" : "")); }
      function xi(k) { return E("input", { type: "text", inputMode: "decimal", value: X[k], oninput: function () { X[k] = this.value; calc(); } }); }
      body.appendChild(box); body.appendChild(er); body.appendChild(res); if (t === "avg") { need.appendChild(E("div", { className: "r" }, [fld(u.goal, xi("goal")), fld(u.nextw, xi("nw"))])); need.appendChild(nr); body.appendChild(need); } body.appendChild(E("div", { className: "bs np" }, [btn(u.reset, function () { delete S[md]; set(S); open(md); }), btn(u.print, function () { print(); })])); draw(); calc();
    }
    open(0);
  };
  /* ---------- learning games: world map, periodic table, sudoku, 24, 2048, graphing and scientific calculator ---------- */
  /* PX: math expression -> function(x). Knows + - * / ^ ! ( ), sin cos tan asin acos atan sqrt abs log ln exp pi e, and 2x, 3(x+1), 2sin x */
  function PX(src, deg) {
    var s = String(src).toLowerCase().replace(/[−–]/g, "-").replace(/[×·]/g, "*").replace(/[÷:]/g, "/").replace(/,/g, ".").replace(/π/g, "pi").replace(/√/g, "sqrt").replace(/²/g, "^2").replace(/\s+/g, ""), T = [], i = 0, m;
    var NM = ["sqrt", "asin", "acos", "atan", "sin", "cos", "tan", "abs", "log", "ln", "exp", "pi", "x", "e"];
    while (i < s.length) { var r = s.slice(i); if ((m = r.match(/^(\d+\.?\d*|\.\d+)/))) { T.push({ n: +m[1] }); i += m[1].length; } else if (/^[a-z]/.test(r)) { var f = NM.filter(function (w) { return r.indexOf(w) === 0; })[0]; if (!f) throw 1; T.push({ w: f }); i += f.length; } else if ("+-*/^()!".indexOf(r[0]) >= 0) { T.push({ o: r[0] }); i++; } else throw 1; }
    var p = 0, K = deg ? Math.PI / 180 : 1, F = { sqrt: Math.sqrt, abs: Math.abs, log: Math.log10 || function (v) { return Math.log(v) / Math.LN10; }, ln: Math.log, exp: Math.exp, sin: function (v) { return Math.sin(v * K); }, cos: function (v) { return Math.cos(v * K); }, tan: function (v) { return Math.tan(v * K); }, asin: function (v) { return Math.asin(v) / K; }, acos: function (v) { return Math.acos(v) / K; }, atan: function (v) { return Math.atan(v) / K; } };
    function pk() { return T[p]; } function is(o) { return T[p] && T[p].o === o; }
    function fact(v) { if (v < 0 || v > 170 || v !== Math.floor(v)) return NaN; for (var r = 1, k = 2; k <= v; k++) r *= k; return r; }
    function expr() { var a = term(); while (is("+") || is("-")) { var o = T[p++].o, b = term(); a = (function (a, b, o) { return o === "+" ? function (x) { return a(x) + b(x); } : function (x) { return a(x) - b(x); }; })(a, b, o); } return a; }
    function term() { var a = un(); for (;;) { var t = pk(); if (!t) break; if (t.o === "*" || t.o === "/") { p++; var b = un(); a = (function (a, b, o) { return o === "*" ? function (x) { return a(x) * b(x); } : function (x) { return a(x) / b(x); }; })(a, b, t.o); } else if (t.n !== undefined || t.w || t.o === "(") { var c = pw(); a = (function (a, b) { return function (x) { return a(x) * b(x); }; })(a, c); } else break; } return a; }
    function un() { if (is("-")) { p++; var a = un(); return function (x) { return -a(x); }; } if (is("+")) { p++; return un(); } return pw(); }
    function pw() { var a = post(); if (is("^")) { p++; var b = un(); return function (x) { return Math.pow(a(x), b(x)); }; } return a; }
    function post() { var a = prim(); while (is("!")) { p++; a = (function (a) { return function (x) { return fact(a(x)); }; })(a); } return a; }
    function prim() { var t = T[p++]; if (!t) throw 1; if (t.n !== undefined) return function () { return t.n; }; if (t.o === "(") { var a = expr(); if (is(")")) p++; else if (p < T.length) throw 1; return a; } if (t.w === "x") return function (x) { return x; }; if (t.w === "pi") return function () { return Math.PI; }; if (t.w === "e") return function () { return Math.E; }; if (F[t.w]) { var g = F[t.w], a2 = pw(); return function (x) { return g(a2(x)); }; } throw 1; }
    if (!T.length) throw 1; var f = expr(); if (p < T.length) throw 1; return f;
  }
  function tidy(v) { return Math.abs(v) < 1e-12 ? 0 : +v.toPrecision(12); }
  function mode2(a, cur, f) { var w = E("div", { className: "bs np seg" }); a.forEach(function (x) { var b = btn(x[1], function () { w.querySelectorAll("button").forEach(function (y) { y.setAttribute("aria-pressed", y === b); }); f(x[0]); }); b.setAttribute("aria-pressed", x[0] === cur); w.appendChild(b); }); return w; }

  G["world-map-quiz"] = function () {
    var rkb = rkBox("world-map-quiz"), btr = null, frz = false;
    var S = get() || { r: "world", m: "q", b: 0 }, D = null, NS = "http://www.w3.org/2000/svg", sv = document.createElementNS(NS, "svg"), P = [], pool = [], tg = -1, ok = 0, all = 0, st = 0, wait = false;
    var ask = E("div", { className: "ask wq", "aria-live": "polite", x: "…" }), ch = E("div", { className: "wch" }), ms = E("div", { className: "msg", "aria-live": "polite" }), sc = E("div", { className: "wsc" });
    var dn = null; try { dn = new Intl.DisplayNames([LG], { type: "region" }); } catch (e) {}
    function nm(c) { try { return dn ? dn.of(c) : c; } catch (e) { return c; } }
    sv.setAttribute("class", "wmap"); sv.setAttribute("role", "img"); sv.setAttribute("aria-label", document.title);
    function score() { sc.textContent = u.score + ": " + ok + "/" + all + " · " + u.streak + ": " + st + " · " + u.best + ": " + S.b; }
    function paint() { P.forEach(function (q, i) { var inR = q.cc && (S.r === "world" || q.rg === S.r); q.el.setAttribute("class", "wc" + (inR ? " in" : "") + (i === tg && S.m === "q" ? " tg" : "")); }); }
    function view() { var v = D.v[S.r]; sv.setAttribute("viewBox", v.join(" ")); return v; }
    function next() { if (frz || !D) return; wait = false; ms.textContent = ""; ms.className = "msg"; var v = view(); pool = P.map(function (q, i) { return i; }).filter(function (i) { var q = P[i]; return q.cc && (S.r === "world" || q.rg === S.r) && (S.m === "q" || q.a >= (S.r === "world" ? 12 : 3)); }); var o = tg; do tg = pool[rnd(pool.length)]; while (tg === o && pool.length > 1); paint(); var old = sv.querySelector(".wmk"); if (old) old.remove();
      var q = P[tg], b = q.b; if (S.m === "q" && Math.max(b[2] - b[0], b[3] - b[1]) < v[2] * .025) { var c = document.createElementNS(NS, "circle"); c.setAttribute("cx", (b[0] + b[2]) / 2); c.setAttribute("cy", (b[1] + b[3]) / 2); c.setAttribute("r", v[2] * .022); c.setAttribute("class", "wmk"); sv.appendChild(c); }
      ch.textContent = ""; if (S.m === "q") { ask.textContent = u.wcountry; var opt = [tg], k = 0; while (opt.length < Math.min(4, pool.length) && k++ < 200) { var j = pool[rnd(pool.length)]; if (opt.indexOf(j) < 0 && nm(P[j].cc) !== nm(q.cc)) opt.push(j); } shuf(opt).forEach(function (j) { var b2 = btn(nm(P[j].cc), function () { if (!wait) res(j, b2); }); b2.dataset.i = j; ch.appendChild(b2); }); } else ask.innerHTML = "<small>" + u.wfind + "</small><b></b>", ask.querySelector("b").textContent = nm(q.cc);
      ch.appendChild(btn(u.skip, function () { if (!wait) { st = 0; score(); next(); } }, "sk")); }
    function res(j, b) { wait = true; all++; var r = j === tg, ps = st; if (!r && ps > 0) rkb.go(S.m + "." + S.r, ps); if (r) { ok++; st++; if (st > S.b) { S.b = st; used = true; set(S); } } else st = 0; score(); ms.className = "msg " + (r ? "ok" : "ng"); ms.textContent = (r ? u.right + "! " : "") + nm(P[tg].cc);
      if (S.m === "q") { ch.querySelectorAll("button[data-i]").forEach(function (x) { if (+x.dataset.i === tg) x.className = "ok"; else if (x === b) x.className = "ng"; x.disabled = true; }); } else { P[tg].el.setAttribute("class", "wc in ok"); if (!r && P[j]) P[j].el.setAttribute("class", "wc in ng"); }
      if (r) FX.hit(S.m === "q" ? b : P[tg].el, st); else if (!btr && ps >= 3 && ps >= S.b) FX.end("best", u.fx_best, u.fx_streak.replace("%d", ps));
      if (btr) btr(ok); setTimeout(next, btr ? (r ? 500 : 1200) : r ? 900 : 1900); }
    sv.addEventListener("click", function (e) { if (S.m !== "f" || wait) return; var i = e.target.dataset && e.target.dataset.i; if (i === undefined) return; i = +i; if (!P[i].cc || (S.r !== "world" && P[i].rg !== S.r)) return; res(i); });
    var rg = mode2([["world", u.world], ["af", u.af], ["am", u.am], ["as", u.as], ["eu", u.eu], ["oc", u.oc]], S.r, function (x) { S.r = x; set(S); st = 0; score(); next(); });
    var md = mode2([["q", u.wcountry], ["f", u.wfind]], S.m, function (x) { S.m = x; set(S); next(); });
    put(md, rg, E("div", { className: "wbox" }, [sv]), ask, ch, ms, sc, rkb, E("p", { className: "wsrc", h: 'Map: <a href="https://www.naturalearthdata.com/" rel="noopener">Natural Earth</a> · <a href="https://github.com/mledoze/countries" rel="noopener">mledoze/countries</a> (ODbL)' })); score();
    fetch(SRC.replace(/tools\.js.*$/, "world.json")).then(function (r) { return r.json(); }).then(function (d) { D = d; var bg = document.createElementNS(NS, "path"); bg.setAttribute("d", d.s); bg.setAttribute("class", "wsea"); sv.appendChild(bg); d.c.slice().reverse().forEach(function (c) { var e = document.createElementNS(NS, "path"); e.setAttribute("d", c[3]); e.dataset.i = P.length; sv.appendChild(e); P.push({ cc: c[0], rg: c[1], a: c[2], b: c[4], el: e }); }); next(); BTL("world-map-quiz", { mode: function () { return S.m + "." + S.r; }, setMode: function (m) { var a = m.split("."); S.m = a[0]; S.r = a[1]; }, begin: function (r) { btr = r; frz = false; ok = all = st = 0; score(); next(); }, end: function () { btr = null; frz = true; wait = true; ms.className = "msg"; ms.textContent = u.timeup; } }); window.atMap = function () { return { tg: P[tg].cc, mode: S.m, r: S.r, n: P.length }; }; });
  };

  G["periodic-table"] = function () {
    var R0 = "H,Hydrogen,1.008,n|He,Helium,4.0026,g|Li,Lithium,6.94,a|Be,Beryllium,9.0122,e|B,Boron,10.81,m|C,Carbon,12.011,n|N,Nitrogen,14.007,n|O,Oxygen,15.999,n|F,Fluorine,18.998,h|Ne,Neon,20.180,g|Na,Sodium,22.990,a|Mg,Magnesium,24.305,e|Al,Aluminium,26.982,p|Si,Silicon,28.085,m|P,Phosphorus,30.974,n|S,Sulfur,32.06,n|Cl,Chlorine,35.45,h|Ar,Argon,39.95,g|K,Potassium,39.098,a|Ca,Calcium,40.078,e|Sc,Scandium,44.956,t|Ti,Titanium,47.867,t|V,Vanadium,50.942,t|Cr,Chromium,51.996,t|Mn,Manganese,54.938,t|Fe,Iron,55.845,t|Co,Cobalt,58.933,t|Ni,Nickel,58.693,t|Cu,Copper,63.546,t|Zn,Zinc,65.38,t|Ga,Gallium,69.723,p|Ge,Germanium,72.630,m|As,Arsenic,74.922,m|Se,Selenium,78.971,n|Br,Bromine,79.904,h|Kr,Krypton,83.798,g|Rb,Rubidium,85.468,a|Sr,Strontium,87.62,e|Y,Yttrium,88.906,t|Zr,Zirconium,91.224,t|Nb,Niobium,92.906,t|Mo,Molybdenum,95.95,t|Tc,Technetium,[97],t|Ru,Ruthenium,101.07,t|Rh,Rhodium,102.91,t|Pd,Palladium,106.42,t|Ag,Silver,107.87,t|Cd,Cadmium,112.41,t|In,Indium,114.82,p|Sn,Tin,118.71,p|Sb,Antimony,121.76,m|Te,Tellurium,127.60,m|I,Iodine,126.90,h|Xe,Xenon,131.29,g|Cs,Caesium,132.91,a|Ba,Barium,137.33,e|La,Lanthanum,138.91,l|Ce,Cerium,140.12,l|Pr,Praseodymium,140.91,l|Nd,Neodymium,144.24,l|Pm,Promethium,[145],l|Sm,Samarium,150.36,l|Eu,Europium,151.96,l|Gd,Gadolinium,157.25,l|Tb,Terbium,158.93,l|Dy,Dysprosium,162.50,l|Ho,Holmium,164.93,l|Er,Erbium,167.26,l|Tm,Thulium,168.93,l|Yb,Ytterbium,173.05,l|Lu,Lutetium,174.97,l|Hf,Hafnium,178.49,t|Ta,Tantalum,180.95,t|W,Tungsten,183.84,t|Re,Rhenium,186.21,t|Os,Osmium,190.23,t|Ir,Iridium,192.22,t|Pt,Platinum,195.08,t|Au,Gold,196.97,t|Hg,Mercury,200.59,t|Tl,Thallium,204.38,p|Pb,Lead,207.2,p|Bi,Bismuth,208.98,p|Po,Polonium,[209],p|At,Astatine,[210],h|Rn,Radon,[222],g|Fr,Francium,[223],a|Ra,Radium,[226],e|Ac,Actinium,[227],c|Th,Thorium,232.04,c|Pa,Protactinium,231.04,c|U,Uranium,238.03,c|Np,Neptunium,[237],c|Pu,Plutonium,[244],c|Am,Americium,[243],c|Cm,Curium,[247],c|Bk,Berkelium,[247],c|Cf,Californium,[251],c|Es,Einsteinium,[252],c|Fm,Fermium,[257],c|Md,Mendelevium,[258],c|No,Nobelium,[259],c|Lr,Lawrencium,[266],c|Rf,Rutherfordium,[267],t|Db,Dubnium,[268],t|Sg,Seaborgium,[269],t|Bh,Bohrium,[270],t|Hs,Hassium,[269],t|Mt,Meitnerium,[278],t|Ds,Darmstadtium,[281],t|Rg,Roentgenium,[282],t|Cn,Copernicium,[285],t|Nh,Nihonium,[286],p|Fl,Flerovium,[289],p|Mc,Moscovium,[290],p|Lv,Livermorium,[293],p|Ts,Tennessine,[294],h|Og,Oganesson,[294],g";
    var CT = { a: u.c_am, e: u.c_ae, t: u.c_tm, p: u.c_pt, m: u.c_md, n: u.c_nm, h: u.c_ha, g: u.c_ng, l: u.c_la, c: u.c_ac }, EN = l2 === "en";
    var L = R0.split("|").map(function (x, i) { var a = x.split(","), z = i + 1, pd = z <= 2 ? 1 : z <= 10 ? 2 : z <= 18 ? 3 : z <= 36 ? 4 : z <= 54 ? 5 : z <= 86 ? 6 : 7, g, row = pd, col;
      if (z === 1) g = 1; else if (z === 2) g = 18; else if (pd <= 3) { var o = z - (pd === 2 ? 2 : 10); g = o <= 2 ? o : o + 10; } else if (pd <= 5) g = z - (pd === 4 ? 18 : 36); else { var b = pd === 6 ? 54 : 86, o2 = z - b; if (o2 <= 2) g = o2; else if (o2 <= 17) { g = o2 === 3 ? 3 : 0; row = pd + 3; col = o2; } else g = o2 - 14; }
      return { z: z, s: a[0], n: a[1], m: a[2].replace(".", DOT ? "." : ","), k: a[3], g: g, p: pd, r: row + (row > 7 ? .5 : 0), c: col || g }; });
    window.atPt = L;
    var tb = E("div", { className: "pt", role: "grid" }), info = E("div", { className: "pti", "aria-live": "polite" }), ask = E("div", { className: "ask pq" }), ms = E("div", { className: "msg", "aria-live": "polite" }), q = null, md = "x", ok = 0, all = 0, sel0 = null;
    L.forEach(function (e) { var b = E("button", { type: "button", className: "k" + e.k, "aria-label": e.s + " " + e.z, onclick: function () { tap(e, b); } }, [E("small", { x: e.z }), E("b", { x: e.s })]); b.style.gridRow = e.r > 7 ? (e.r === 9.5 ? 9 : 10) : e.r; b.style.gridColumn = e.c; if (e.r > 7) b.style.marginTop = e.r === 9.5 ? "10px" : "0"; e.el = b; tb.appendChild(b); });
    function show(e) { info.innerHTML = '<div class="k' + e.k + ' big"><small></small><b></b></div><dl></dl>'; info.querySelector("small").textContent = e.z; info.querySelector("b").textContent = e.s; var d = info.querySelector("dl"); [[EN ? "" : "", EN ? e.n : ""], [u.anum, e.z], [u.amass, e.m], [u.grp, e.g || "–"], [u.prd, e.p], [u.cat, CT[e.k]]].forEach(function (x) { if (x[1] === "") return; d.appendChild(E("div", {}, [x[0] ? E("dt", { x: x[0] }) : null, E("dd", { x: String(x[1]) })])); }); }
    function tap(e, b) { if (sel0) sel0.classList.remove("on"); sel0 = b; b.classList.add("on"); show(e); if (md !== "q" || !q) return; all++; var r = e === q; if (r) ok++; ms.className = "msg " + (r ? "ok" : "ng"); ms.textContent = (r ? u.right + "! " : "") + q.s + " = " + q.z + " (" + ok + "/" + all + ")"; if (!r) { q.el.classList.add("hit"); } var o = q; setTimeout(function () { o.el.classList.remove("hit"); if (md === "q") nq(); }, r ? 700 : 1800); }
    function nq() { var o = q; do q = L[rnd(L.length)]; while (q === o); ask.innerHTML = "<small></small><b></b>"; ask.querySelector("small").textContent = u.findel; ask.querySelector("b").textContent = EN ? q.n + " (" + q.s + ")" : q.s; }
    var lg = E("div", { className: "ptl" }); "a e t p m n h g l c".split(" ").forEach(function (k) { lg.appendChild(E("span", {}, [E("i", { className: "k" + k }), CT[k]])); });
    put(mode2([["x", u.explore], ["q", u.findel]], md, function (x) { md = x; ask.hidden = ms.hidden = x !== "q"; ms.textContent = ""; if (x === "q") nq(); }), ask, ms, E("div", { className: "ptw" }, [tb]), info, lg); ask.hidden = ms.hidden = true; show(L[0]);
    window.atPtQ = function () { return q; };
  };

  G.sudoku = function () {
    var S = get() || null, lv = S ? S.l : 0, pz, sol, cur, nt, giv, sel1 = -1, notes = false, box = E("div", { className: "sdk", role: "grid" }), ms = E("div", { className: "msg", "aria-live": "polite" }), cells = [];
    function cand(g, i) { var r = Math.floor(i / 9), c = i % 9, b = Math.floor(r / 3) * 27 + Math.floor(c / 3) * 3, m = 0; for (var k = 0; k < 9; k++) { m |= 1 << g[r * 9 + k]; m |= 1 << g[k * 9 + c]; m |= 1 << g[b + Math.floor(k / 3) * 9 + k % 3]; } return ~m & 1022; }
    function solve(g, lim, rand) { var best = -1, bm = 0, bc = 10; for (var i = 0; i < 81; i++) if (!g[i]) { var m = cand(g, i), c = 0; for (var t = m; t; t &= t - 1) c++; if (c < bc) { bc = c; best = i; bm = m; if (c < 2) break; } } if (best < 0) return 1; if (!bc) return 0; var ds = []; for (var d = 1; d <= 9; d++) if (bm >> d & 1) ds.push(d); if (rand) ds = shuf(ds); var n = 0; for (var j = 0; j < ds.length && n < lim; j++) { g[best] = ds[j]; n += solve(g, lim - n, rand); if (n && lim === 1) return n; } if (!(n && lim === 1)) g[best] = 0; return n; }
    function gen(l) { var g = []; for (var i = 0; i < 81; i++) g.push(0); solve(g, 1, true); var s = g.slice(), p = g.slice(), want = [38, 30, 24][l], n = 81; shuf(Array.apply(null, Array(81)).map(function (x, i) { return i; })).forEach(function (i) { if (n <= want) return; var v = p[i]; p[i] = 0; if (solve(p.slice(), 2, false) !== 1) p[i] = v; else n--; }); return [p, s]; }
    var done1 = 0;
    function fresh(l) { done1 = 0; lv = l; var r = gen(l); pz = r[0]; sol = r[1]; cur = pz.slice(); nt = pz.map(function () { return 0; }); sel1 = -1; ms.textContent = ""; ms.className = "msg"; save(); draw(); }
    function save() { set({ l: lv, p: pz, s: sol, c: cur, n: nt }); }
    for (var i = 0; i < 81; i++) (function (i) { var b = E("button", { type: "button", className: "c", onclick: function () { sel1 = i; draw(); } }); if (i % 9 === 2 || i % 9 === 5) b.classList.add("br"); if (Math.floor(i / 9) === 2 || Math.floor(i / 9) === 5) b.classList.add("bb"); cells.push(b); box.appendChild(b); })(i);
    function draw() { var sv = sel1 >= 0 ? cur[sel1] : 0; cells.forEach(function (b, i) { var r = Math.floor(i / 9), c = i % 9, sr = Math.floor(sel1 / 9), sc = sel1 % 9, same = sel1 >= 0 && (r === sr || c === sc || (Math.floor(r / 3) === Math.floor(sr / 3) && Math.floor(c / 3) === Math.floor(sc / 3))); b.classList.toggle("gv", !!pz[i]); b.classList.toggle("hl", same); b.classList.toggle("sm", !!sv && cur[i] === sv); b.classList.toggle("on", i === sel1); b.classList.remove("bad"); if (cur[i]) { b.textContent = cur[i]; b.classList.remove("nt"); } else if (nt[i]) { b.classList.add("nt"); b.innerHTML = ""; for (var d = 1; d <= 9; d++) b.appendChild(E("i", { x: nt[i] >> d & 1 ? d : "" })); } else { b.textContent = ""; b.classList.remove("nt"); } b.setAttribute("aria-label", (r + 1) + "-" + (c + 1) + (cur[i] ? ": " + cur[i] : "")); }); if (cur.join() === sol.join()) { ms.className = "msg ok"; ms.textContent = u.done; if (!done1) { done1 = 1; if (used) FX.end("best", u.fx_great, u.done, function () { done1 = 0; fresh(lv); }); } } }
    function put1(d) { if (sel1 < 0 || pz[sel1]) return; if (notes && d) { cur[sel1] = 0; nt[sel1] ^= 1 << d; } else { cur[sel1] = cur[sel1] === d ? 0 : d; nt[sel1] = 0; } save(); draw(); }
    var pad = E("div", { className: "sdp" }); for (var d = 1; d <= 9; d++) (function (d) { pad.appendChild(btn(String(d), function () { put1(d); })); })(d);
    pad.appendChild(btn("⌫", function () { put1(0); })); var nb = btn(u.notes, function () { notes = !notes; nb.setAttribute("aria-pressed", notes); }); nb.setAttribute("aria-pressed", false);
    document.addEventListener("keydown", function (e) { if (/INPUT|SELECT|TEXTAREA/.test(e.target.tagName)) return; var k = e.key; if (/^[1-9]$/.test(k)) put1(+k); else if (k === "Backspace" || k === "Delete" || k === "0") put1(0); else if (/^Arrow/.test(k) && sel1 >= 0) { e.preventDefault(); sel1 = (sel1 + { ArrowLeft: -1, ArrowRight: 1, ArrowUp: -9, ArrowDown: 9 }[k] + 81) % 81; draw(); cells[sel1].focus(); } });
    var lvs = sel([[0, u.easy], [1, u.medium], [2, u.hard]], lv, function () { fresh(+this.value); });
    function hint() { var e = []; for (var i = 0; i < 81; i++) if (!pz[i] && cur[i] !== sol[i]) e.push(i); if (!e.length) return; var i2 = sel1 >= 0 && e.indexOf(sel1) >= 0 ? sel1 : e[rnd(e.length)]; cur[i2] = sol[i2]; nt[i2] = 0; sel1 = i2; save(); draw(); }
    function check() { draw(); var bad = 0, emp = 0; cur.forEach(function (v, i) { if (!v) emp++; else if (v !== sol[i]) { bad++; cells[i].classList.add("bad"); } }); if (cur.join() !== sol.join()) { ms.className = "msg " + (bad ? "ng" : ""); ms.textContent = bad ? "✕ " + bad : u.right + "! (" + (81 - emp) + "/81)"; } }
    put(E("div", { className: "bs np sdt" }, [lvs, btn(u.newp, function () { fresh(lv); }), btn(u.hint, hint), btn(u.check, check, "p")]), box, pad, E("div", { className: "bs np" }, [nb, btn(u.print, function () { print(); })]), ms);
    if (S && S.p && S.p.length === 81) { pz = S.p; sol = S.s; cur = S.c; nt = S.n; draw(); } else fresh(0);
    window.atSdk = function () { return { p: pz, s: sol, c: cur }; };
  };

  G["24-game"] = function () {
    var N = [], used2 = [], tk = [], ok = 0, all = 0, wait = false, cd = E("div", { className: "c24" }), ex = E("div", { className: "x24", "aria-live": "polite" }), ms = E("div", { className: "msg", "aria-live": "polite" }), ops = E("div", { className: "o24" });
    function sol(a) { if (a.length === 1) return Math.abs(a[0][0] - 24) < 1e-9 ? a[0][1] : null; for (var i = 0; i < a.length; i++) for (var j = 0; j < a.length; j++) if (i !== j) { var r = a.filter(function (x, k) { return k !== i && k !== j; }), x = a[i], y = a[j], c = [[x[0] + y[0], x[1] + " + " + y[1]], [x[0] - y[0], x[1] + " − " + y[1]], [x[0] * y[0], x[1] + " " + OP.mul + " " + y[1]]]; if (Math.abs(y[0]) > 1e-9) c.push([x[0] / y[0], x[1] + " " + OP.div + " " + y[1]]); for (var k = 0; k < c.length; k++) { var w = sol(r.concat([[c[k][0], r.length ? "(" + c[k][1] + ")" : c[k][1]]])); if (w) return w; } } return null; }
    window.at24 = sol;
    function deal() { do N = [1, 2, 3, 4].map(function () { return 1 + rnd(10); }); while (!sol(N.map(function (n) { return [n, String(n)]; }))); clr(); ms.textContent = ""; ms.className = "msg"; wait = false; }
    function clr() { tk = []; used2 = [false, false, false, false]; show(); }
    function show() { cd.textContent = ""; N.forEach(function (n, i) { var b = btn(String(n), function () { if (used2[i] || wait) return; var l = tk[tk.length - 1]; if (l && (l.n !== undefined || l.t === ")")) return; used2[i] = true; tk.push({ n: n, i: i }); show(); }, "cd"); b.disabled = used2[i]; cd.appendChild(b); }); ex.textContent = tk.map(function (t) { return t.n !== undefined ? t.n : t.t; }).join(" ") || "\u00a0"; }
    [["+", "+"], ["−", "-"], [OP.mul, "*"], [OP.div, "/"], ["(", "("], [")", ")"]].forEach(function (o) { ops.appendChild(btn(o[0], function () { if (!wait) { tk.push({ t: o[0], v: o[1] }); show(); } })); });
    ops.appendChild(btn("⌫", function () { var t = tk.pop(); if (t && t.n !== undefined) used2[t.i] = false; show(); })); ops.appendChild(btn(u.clear, clr, "sm"));
    function chk() { if (wait) { deal(); return; } if (used2.indexOf(false) >= 0) { ms.className = "msg ng"; ms.textContent = u.make24; return; } var v; try { v = PX(tk.map(function (t) { return t.n !== undefined ? t.n : t.v; }).join(" "))(0); } catch (e) { v = NaN; } all++; var r = Math.abs(v - 24) < 1e-9; if (r) { ok++; FX.at(ex, 22, GOLD, 55); FX.word(pick(u.fx_ok.split("|")), true); } ms.className = "msg " + (r ? "ok" : "ng"); ms.textContent = (r ? u.right + "! " : "= " + (isNaN(v) ? "?" : nf(v, 3)) + "  ") + "(" + ok + "/" + all + ")"; if (r) { wait = true; setTimeout(function () { if (wait) deal(); }, 1300); } }
    put(E("p", { className: "lb", x: u.make24, style: "text-align:center" }), cd, ex, ops, E("div", { className: "bs" }, [btn(u.check, chk, "p big")]), E("div", { className: "bs np" }, [btn(u.solution, function () { ms.className = "msg"; ms.textContent = sol(N.map(function (n) { return [n, String(n)]; })) + " = 24"; wait = true; }), btn(u.next, deal)]), ms); deal();
    window.at24N = function () { return N; };
  };

  G["2048-game"] = function () {
    var rkb = rkBox("2048-game");
    var S = get() || {}, g, sc = 0, best = S.b || 0, won = false, over = false, bd = E("div", { className: "g48", tabIndex: 0, role: "application", "aria-label": document.title }), hd = E("div", { className: "h48" }), ms = E("div", { className: "msg", "aria-live": "polite" });
    function add() { var e = []; g.forEach(function (v, i) { if (!v) e.push(i); }); if (e.length) { var i = e[rnd(e.length)]; g[i] = rnd(10) ? 2 : 4; return i; } return -1; }
    var pb0 = best || null; function start() { pb0 = best || null; g = []; for (var i = 0; i < 16; i++) g.push(0); sc = 0; won = over = false; add(); add(); ms.textContent = ""; draw(-1); keep(); }
    function keep() { set({ b: best, g: g, s: sc, w: won }); }
    function draw(nw) { bd.textContent = ""; g.forEach(function (v, i) { bd.appendChild(E("div", { className: "t v" + Math.min(v, 4096) + (i === nw ? " nw" : ""), x: v || "" })); }); hd.innerHTML = ""; [[u.score, sc], [u.best, best]].forEach(function (x) { hd.appendChild(E("div", {}, [E("small", { x: x[0] }), E("b", { x: nf(x[1], 0) })])); }); }
    function mv(d) { if (over) return; var ch = false; for (var a = 0; a < 4; a++) { var idx = []; for (var b = 0; b < 4; b++) idx.push(d === 0 ? a * 4 + b : d === 1 ? a * 4 + 3 - b : d === 2 ? b * 4 + a : (3 - b) * 4 + a); var row = idx.map(function (i) { return g[i]; }).filter(Boolean), out = []; for (var k = 0; k < row.length; k++) { if (row[k] === row[k + 1]) { out.push(row[k] * 2); sc += row[k] * 2; if (row[k] * 2 === 2048 && !won) { won = true; ms.className = "msg ok"; ms.textContent = u.won; FX.end("best", u.won, nf(sc, 0)); } k++; } else out.push(row[k]); } while (out.length < 4) out.push(0); idx.forEach(function (i, k) { if (g[i] !== out[k]) ch = true; g[i] = out[k]; }); }
      if (!ch) return; used = true; if (sc > best) best = sc; var nw = add(); if (!can()) { over = true; ms.className = "msg ng"; ms.textContent = u.over; if (sc > 0) rkb.go("0", sc); FX.judge(sc, pb0, 1, start); } draw(nw); keep(); }
    function can() { for (var i = 0; i < 16; i++) { if (!g[i]) return true; if (i % 4 < 3 && g[i] === g[i + 1]) return true; if (i < 12 && g[i] === g[i + 4]) return true; } return false; }
    bd.addEventListener("keydown", function (e) { var d = { ArrowLeft: 0, ArrowRight: 1, ArrowUp: 2, ArrowDown: 3 }[e.key]; if (d !== undefined) { e.preventDefault(); mv(d); } });
    var x0 = null; bd.addEventListener("pointerdown", function (e) { x0 = [e.clientX, e.clientY]; bd.focus(); }); bd.addEventListener("pointerup", function (e) { if (!x0) return; var dx = e.clientX - x0[0], dy = e.clientY - x0[1]; x0 = null; if (Math.max(Math.abs(dx), Math.abs(dy)) < 24) return; mv(Math.abs(dx) > Math.abs(dy) ? (dx < 0 ? 0 : 1) : (dy < 0 ? 2 : 3)); });
    put(hd, bd, ms, rkb, E("div", { className: "bs" }, [btn(u.newgame, start, "p")])); if (S.g && S.g.length === 16) { g = S.g; sc = S.s || 0; won = !!S.w; over = !can(); if (over) { ms.className = "msg ng"; ms.textContent = u.over; } draw(-1); } else start();
    window.at48 = { mv: mv, g: function () { return g; }, set: function (a) { g = a; over = false; draw(-1); } };
  };

  G["graphing-calculator"] = function () {
    var COL = ["#1565c0", "#d32f2f", "#2e7d32", "#7b3fa0"], S = get() || { f: ["x^2 - 3", "sin(x)"] }, fs = [], cv = E("canvas", { className: "gcv", "aria-label": document.title }), c = cv.getContext("2d"), W = 0, H = 0, cx = 0, cy = 0, sc = 40, rd = E("div", { className: "grd", "aria-live": "off" }), list = E("div", { className: "gfl" }), hx = null;
    function row(v) { var i = fs.length, inp = E("input", { type: "text", value: v, spellcheck: false, autocomplete: "off", "aria-label": "y =" }), er = E("i"), o = { inp: inp, f: null, c: COL[i % 4] }; function cmp() { try { o.f = inp.value.trim() ? PX(inp.value) : null; inp.classList.remove("bad"); } catch (e) { o.f = null; inp.classList.add("bad"); } } inp.oninput = function () { cmp(); S.f = fs.map(function (x) { return x.inp.value; }); set(S); draw(); }; cmp(); var r = E("div", { className: "gfr" }, [E("span", { className: "dot", style: "background:" + o.c }), E("b", { x: "y =" }), inp, btn("✕", function () { if (fs.length < 2) { inp.value = ""; inp.oninput(); return; } fs.splice(fs.indexOf(o), 1); r.remove(); S.f = fs.map(function (x) { return x.inp.value; }); set(S); draw(); })]); fs.push(o); list.appendChild(r); }
    function fit() { var r = cv.getBoundingClientRect(), d = window.devicePixelRatio || 1; if (!r.width) return; var ow = W; W = r.width; H = r.height; cv.width = Math.round(W * d); cv.height = Math.round(H * d); c.setTransform(d, 0, 0, d, 0, 0); if (!ow) { cx = W / 2; cy = H / 2; } draw(); }
    function draw() { if (!W) return; c.fillStyle = "#fff"; c.fillRect(0, 0, W, H); var st = 80 / sc, p = Math.pow(10, Math.floor(Math.log10(st))), m = st / p; st = (m <= 1 ? 1 : m <= 2 ? 2 : m <= 5 ? 5 : 10) * p; c.lineWidth = 1; c.font = "12px sans-serif"; c.fillStyle = "#5b6b63";
      var x0 = Math.ceil(-cx / sc / st) * st; for (var x = x0; (x * sc + cx) < W; x += st) { var px = Math.round(x * sc + cx) + .5; c.strokeStyle = Math.abs(x) < st / 2 ? "#1d2b24" : "#e3ebe6"; c.beginPath(); c.moveTo(px, 0); c.lineTo(px, H); c.stroke(); if (Math.abs(x) > st / 2) c.fillText(nf(tidy(x), 6), px + 3, Math.min(H - 4, Math.max(14, cy + 14))); }
      var y0 = Math.ceil((cy - H) / sc / st) * st; for (var y = y0; (cy - y * sc) > 0; y += st) { var py = Math.round(cy - y * sc) + .5; c.strokeStyle = Math.abs(y) < st / 2 ? "#1d2b24" : "#e3ebe6"; c.beginPath(); c.moveTo(0, py); c.lineTo(W, py); c.stroke(); if (Math.abs(y) > st / 2) c.fillText(nf(tidy(y), 6), Math.min(W - 40, Math.max(3, cx + 4)), py - 3); }
      fs.forEach(function (o) { if (!o.f) return; c.strokeStyle = o.c; c.lineWidth = 2.5; c.beginPath(); var pen = false, ly = 0; for (var px = 0; px <= W; px += .5) { var v = o.f((px - cx) / sc), py = cy - v * sc; if (!isFinite(py) || Math.abs(py) > 1e6) { pen = false; continue; } if (pen && Math.abs(py - ly) > H * 2) pen = false; if (pen) c.lineTo(px, py); else c.moveTo(px, py); pen = true; ly = py; } c.stroke(); });
      if (hx !== null) { var xv = (hx - cx) / sc; c.strokeStyle = "#9aa9a1"; c.setLineDash([4, 4]); c.beginPath(); c.moveTo(hx + .5, 0); c.lineTo(hx + .5, H); c.stroke(); c.setLineDash([]); rd.textContent = "x = " + nf(tidy(xv), 4) + fs.map(function (o) { if (!o.f) return ""; var v = o.f(xv); if (isFinite(v)) { c.fillStyle = o.c; c.beginPath(); c.arc(hx, cy - v * sc, 4.5, 0, 7); c.fill(); } return "   y = " + (isFinite(v) ? nf(tidy(v), 4) : "–"); }).join(""); } else rd.textContent = "\u00a0"; }
    var drag = null; cv.addEventListener("pointerdown", function (e) { cv.setPointerCapture(e.pointerId); drag = [e.clientX, e.clientY, cx, cy, 0]; }); cv.addEventListener("pointermove", function (e) { var r = cv.getBoundingClientRect(); if (drag) { var dx = e.clientX - drag[0], dy = e.clientY - drag[1]; if (Math.abs(dx) + Math.abs(dy) > 4) drag[4] = 1; if (drag[4]) { cx = drag[2] + dx; cy = drag[3] + dy; } } hx = e.clientX - r.left; draw(); }); cv.addEventListener("pointerup", function (e) { if (drag && !drag[4]) { hx = e.clientX - cv.getBoundingClientRect().left; } drag = null; draw(); }); cv.addEventListener("pointerleave", function (e) { if (e.pointerType === "mouse") { hx = null; draw(); } });
    function zm(k, ax, ay) { ax = ax === undefined ? W / 2 : ax; ay = ay === undefined ? H / 2 : ay; var ns = Math.min(5000, Math.max(.5, sc * k)); k = ns / sc; cx = ax - (ax - cx) * k; cy = ay - (ay - cy) * k; sc = ns; draw(); }
    cv.addEventListener("wheel", function (e) { e.preventDefault(); var r = cv.getBoundingClientRect(); zm(e.deltaY < 0 ? 1.15 : 1 / 1.15, e.clientX - r.left, e.clientY - r.top); }, { passive: false });
    S.f.forEach(row); var ab = btn("+ y =", function () { if (fs.length < 6) { row(""); fs[fs.length - 1].inp.focus(); } });
    put(E("div", { className: "gw" }, [cv, E("div", { className: "gz np" }, [btn("+", function () { zm(1.5); }), btn("−", function () { zm(1 / 1.5); })])]), rd, E("div", { className: "bs np" }, [btn(u.resetv, function () { sc = 40; cx = W / 2; cy = H / 2; draw(); }), btn(u.full, function () { full(R); })]), E("div", { className: "lb", x: u.funcs }), list, E("div", { className: "bs np", style: "justify-content:flex-start" }, [ab]));
    fit(); addEventListener("resize", fit); document.addEventListener("fullscreenchange", function () { setTimeout(fit, 120); }); window.atGr = { fs: fs, px: PX };
  };

  G["scientific-calculator"] = function () {
    var S = get() || { d: 1 }, ex = "", ans = 0, done = false, top = E("div", { className: "sct", "aria-live": "off" }), out = E("div", { className: "sco", "aria-live": "polite", x: "0" }), dp = DOT ? "." : ",";
    function shw() { top.textContent = ex.replace(/\*/g, "×").replace(/\//g, "÷").replace(/-/g, "−").replace(/\./g, dp) || "\u00a0"; }
    function fmt(v) { if (!isFinite(v)) return "Error"; v = tidy(v); var a = Math.abs(v); if (a && (a >= 1e15 || a < 1e-9)) return v.toExponential(9).replace(/\.?0+e/, "e").replace(".", dp); return nf(v, 10); }
    function ev(final) { try { var v = PX(ex.replace(/ans/g, "(" + ans + ")"), S.d)(0); if (final) { ans = v; done = true; top.textContent += " ="; } out.textContent = fmt(v); out.classList.remove("er"); return v; } catch (e) { if (final) { out.textContent = "Error"; out.classList.add("er"); } } }
    function key(t) { if (t === "=") { if (ex) ev(true); return; } if (t === "AC") { ex = ""; done = false; out.textContent = "0"; shw(); return; } if (t === "⌫") { ex = ex.replace(/(sqrt\(|asin\(|acos\(|atan\(|sin\(|cos\(|tan\(|log\(|ln\(|pi|.)$/, ""); shw(); ev(); return; }
      if (done) { ex = /^[-+*/^!]/.test(t) ? (/e/.test(String(tidy(ans))) ? "ans" : String(tidy(ans))) : ""; done = false; } ex += t; shw(); ev(); }
    var K = [["(", "("], [")", ")"], ["x²", "^2"], ["xʸ", "^"], ["√", "sqrt("], ["n!", "!"], ["sin", "sin("], ["cos", "cos("], ["tan", "tan("], ["log", "log("], ["ln", "ln("], ["π", "pi"], ["7", "7"], ["8", "8"], ["9", "9"], [OP.div, "/"], ["AC", "AC"], ["⌫", "⌫"], ["4", "4"], ["5", "5"], ["6", "6"], [OP.mul, "*"], ["e", "e"], ["sin⁻¹", "asin("], ["1", "1"], ["2", "2"], ["3", "3"], ["−", "-"], ["cos⁻¹", "acos("], ["tan⁻¹", "atan("], ["0", "0"], [dp, "."], ["±", "-("], ["+", "+"], ["=", "="]];
    var pad = E("div", { className: "scp" }); K.forEach(function (k) { var b = btn(k[0], function () { key(k[1]); }, /^\d$/.test(k[1]) || k[1] === "." ? "n" : k[1] === "=" ? "p eq" : k[1] === "AC" ? "ac" : ""); pad.appendChild(b); });
    R.addEventListener("keydown", function (e) { var k = e.key; if (e.ctrlKey || e.metaKey) return; var m = { Enter: "=", "=": "=", Backspace: "⌫", Escape: "AC", "*": "*", x: "*", "/": "/", ":": "/", ",": ".", "^": "^" }[k] || (/^[\d.+\-()!]$/.test(k) ? k : null); if (m) { e.preventDefault(); key(m); } });
    put(E("div", { className: "scd", tabIndex: 0 }, [mode2([[1, u.deg], [0, u.rad]], S.d, function (x) { S.d = x; set(S); ev(); }), top, out]), pad); shw();
    window.atSc = { key: key, out: function () { return out.textContent; } };
  };
  G["math-sprint"] = function () {
    var rkb = rkBox("math-sprint");
    var S = get() || { o: 0, l: 0, b: {} }, run = false, end = 0, iv = 0, q = null, sc = 0, prev = "";
    var tm = E("div", { className: "big-n ms-t", role: "timer", x: "60" }), ask = E("div", { className: "ask ms-q", x: "\u00a0" }), ans = E("input", { type: "text", inputMode: "numeric", className: "ans", autocomplete: "off", "aria-label": u.answer, disabled: true }), info = E("div", { className: "wsc", "aria-live": "polite" }), ms = E("div", { className: "msg", "aria-live": "polite" }), go = btn(u.start, start, "p big");
    var OPS = [["+", "+"], ["−", "−"], [OP.mul, OP.mul], [OP.div, OP.div], ["+ − " + OP.mul + " " + OP.div, "mix"]];
    function key() { return S.o + "." + S.l; } function best() { return S.b[key()] || 0; }
    function show() { info.textContent = u.score + ": " + sc + " · " + u.best + ": " + best(); }
    function mk() { var o = S.o === 4 ? rnd(4) : S.o, M = [10, 20, 100][S.l], T = [5, 10, 12][S.l], a, b, r, t;
      do { if (o === 0) { a = 1 + rnd(M); b = 1 + rnd(M); r = a + b; t = a + " + " + b; } else if (o === 1) { a = 2 + rnd(M); b = 1 + rnd(a - 1); r = a - b; t = a + " − " + b; } else if (o === 2) { a = 2 + rnd(T - 1); b = 2 + rnd(T - 1); r = a * b; t = a + " " + OP.mul + " " + b; } else { b = 2 + rnd(T - 1); r = 1 + rnd(T); a = b * r; t = a + " " + OP.div + " " + b; } } while (t === prev);
      prev = t; q = [t, r]; ask.textContent = t + " ="; ans.value = ""; }
    function start(et) { if (run) return; run = true; used = true; sc = 0; ms.textContent = ""; ms.className = "msg"; go.disabled = true; ans.disabled = false; mk(); ans.focus(); end = typeof et === "number" ? et : Date.now() + 60000; show();
      iv = setInterval(function () { var l = Math.max(0, Math.ceil((end - Date.now()) / 1000)); tm.textContent = l; tm.classList.toggle("lw", l <= 10); if (l <= 0) stop(); }, 200); }
    function stop() { var pb = best(); clearInterval(iv); run = false; ans.disabled = true; go.disabled = false; go.textContent = u.again; ask.textContent = u.timeup; var nb = sc > best(); if (nb) { S.b[key()] = sc; set(S); } ms.className = "msg ok"; ms.textContent = u.score + ": " + sc + (nb ? " ★ " + u.best : ""); show(); beep(2); if (sc > 0) rkb.go(key(), sc); if (!btr) FX.judge(sc, pb || null, 1, function () { start(); }); }
    ans.oninput = function () { if (!run) return; if (num(ans.value) === q[1]) { sc++; show(); mk(); FX.hit(ask); if (btr) btr(sc); } };
    put(mode2(OPS.map(function (x, i) { return [i, x[0]]; }), S.o, function (x) { if (!run) { S.o = x; set(S); show(); } }), mode2([[0, u.easy], [1, u.medium], [2, u.hard]], S.l, function (x) { if (!run) { S.l = x; set(S); show(); } }), tm, ask, ans, E("div", { className: "bs" }, [go]), ms, info, rkb); show();
    var btr = null; BTL("math-sprint", { mode: function () { return key(); }, setMode: function (m) { var a = m.split("."); S.o = +a[0]; S.l = +a[1]; }, begin: function (r, et) { btr = r; start(et); }, end: function () { if (run) stop(); btr = null; } });
    window.atMs = function () { return { q: q, sc: sc, run: run }; };
  };

  G["memory-game"] = function () {
    var rkb = rkBox("memory-game");
    var S = get() || { m: 0, n: 16, b: {} }, deck = [], open = [], done = 0, mv = 0, lock = false, t0 = 0, box = E("div", { className: "mg" }), info = E("div", { className: "wsc", "aria-live": "polite" }), ms = E("div", { className: "msg", "aria-live": "polite" });
    var SH = ['<circle cx="12" cy="12" r="8"/>', '<rect x="4" y="4" width="16" height="16" rx="2"/>', '<path d="M12 3l9 17H3z"/>', '<path d="M12 2l3 7 7 .6-5.4 4.6 1.7 7.3L12 17.6 5.7 21.5l1.7-7.3L2 9.6 9 9z"/>', '<path d="M12 21s-8-5.2-8-11a4.5 4.5 0 0 1 8-2.8A4.5 4.5 0 0 1 20 10c0 5.8-8 11-8 11z"/>', '<path d="M12 2l8 10-8 10-8-10z"/>', '<path d="M3 12h18M12 3v18" stroke-width="5" fill="none"/>', '<path d="M12 3a9 9 0 1 0 9 9 7 7 0 1 1-9-9z"/>', '<path d="M5 3h14l-3 9 3 9H5l3-9z"/>', '<path d="M12 2l2.6 5.3 5.8.8-4.2 4.1 1 5.8L12 15.3 6.8 18l1-5.8-4.2-4.1 5.8-.8z" transform="rotate(36 12 12)"/>'];
    var CO = ["#d32f2f", "#1565c0", "#2e7d32", "#e6a800", "#7b3fa0", "#c2410c", "#0f766e", "#b83a5e", "#5b6b1f", "#1d2b24"];
    function key() { return S.m + "." + S.n; }
    function show() { info.textContent = u.pairs + ": " + done + "/" + deck.length / 2 + " · " + u.moves + ": " + mv + (S.b[key()] ? " · " + u.best + ": " + S.b[key()] : ""); }
    function deal() { var n = S.n / 2, a = [], i; if (S.m === 0) { var ix = shuf([0, 1, 2, 3, 4, 5, 6, 7, 8, 9]).slice(0, n); ix.forEach(function (k) { var f = '<svg viewBox="0 0 24 24" aria-hidden="true"><g fill="' + CO[k] + '" stroke="' + CO[k] + '">' + SH[k] + "</g></svg>"; a.push({ p: k, h: f }, { p: k, h: f }); }); }
      else { var seen = {}; while (a.length < S.n) { var x = 2 + rnd(8), y = 2 + rnd(8), r = x * y; if (seen[r]) continue; seen[r] = 1; a.push({ p: r, t: x + " " + OP.mul + " " + y }, { p: r, t: String(r) }); } }
      deck = shuf(a); open = []; done = 0; mv = 0; lock = false; t0 = 0; ms.textContent = ""; ms.className = "msg"; box.textContent = ""; box.style.gridTemplateColumns = "repeat(" + (S.n === 12 ? 4 : S.n === 16 ? 4 : 5) + ",1fr)";
      deck.forEach(function (c, i) { var b = E("button", { type: "button", className: "mc", "aria-label": String(i + 1), onclick: function () { flip(i); } }, [E("span", { className: "mb" }), E("span", { className: "mf", h: c.h || "" })]); if (c.t) b.lastChild.textContent = c.t; c.el = b; box.appendChild(b); }); show(); }
    function flip(i) { var c = deck[i]; if (lock || c.ok || open.indexOf(c) >= 0) return; used = true; if (!t0) t0 = Date.now(); c.el.classList.add("up"); c.el.setAttribute("aria-label", c.t || (i + 1) + ""); open.push(c); if (open.length < 2) return; mv++; var a = open[0], b = open[1];
      if (a.p === b.p) { a.ok = b.ok = true; a.el.classList.add("ok"); b.el.classList.add("ok"); open = []; done++; show(); FX.at(a.el, 10); FX.at(b.el, 10); if (done === deck.length / 2) { var pb = S.b[key()], s = Math.round((Date.now() - t0) / 1000), nb = !S.b[key()] || mv < S.b[key()]; if (nb) { S.b[key()] = mv; set(S); } ms.className = "msg ok"; ms.textContent = u.done + " " + u.moves + ": " + mv + " · " + Math.floor(s / 60) + ":" + p2(s % 60) + (nb ? " ★" : ""); show(); rkb.go(S.m + "." + S.n, mv); FX.judge(mv, pb || null, -1, deal, u.moves); } }
      else { lock = true; show(); setTimeout(function () { a.el.classList.remove("up"); b.el.classList.remove("up"); open = []; lock = false; }, 900); } }
    var shp = '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><circle cx="7" cy="8" r="4" fill="#d32f2f"/><rect x="13" y="4" width="8" height="8" rx="1" fill="#1565c0"/><path d="M12 13l5 9H7z" fill="#2e7d32"/></svg>';
    var m = mode2([[0, ""], [1, "2 " + OP.mul + " 3 = 6"]], S.m, function (x) { S.m = x; set(S); deal(); }); m.firstChild.innerHTML = shp; m.firstChild.setAttribute("aria-label", "◯ △ □");
    put(m, mode2([[12, u.easy], [16, u.medium], [20, u.hard]], S.n, function (x) { S.n = x; set(S); deal(); }), box, info, ms, rkb, E("div", { className: "bs" }, [btn(u.newgame, deal, "p")])); deal();
    window.atMg = { d: function () { return deck; }, flip: flip };
  };

  G["tower-of-hanoi"] = function () {
    var rkb = rkBox("tower-of-hanoi");
    var S = get() || { n: 4, b: {} }, P, hold = -1, mv = 0, box = E("div", { className: "th" }), info = E("div", { className: "wsc", "aria-live": "polite" }), ms = E("div", { className: "msg", "aria-live": "polite" }), pegs = [];
    var CO = ["#d32f2f", "#e6a800", "#2e7d32", "#1565c0", "#7b3fa0", "#c2410c", "#0f766e", "#b83a5e"];
    function reset() { P = [[], [], []]; for (var i = S.n; i >= 1; i--) P[0].push(i); hold = -1; mv = 0; ms.textContent = ""; ms.className = "msg"; draw(); }
    function draw() { pegs.forEach(function (pg, k) { var st = pg.querySelector(".ths"); st.textContent = ""; P[k].forEach(function (d, j) { var e = E("i", { className: "thd" + (hold === k && j === P[k].length - 1 ? " up" : "") }); e.style.width = (28 + d * (72 / S.n)) + "%"; e.style.background = CO[(d - 1) % 8]; st.appendChild(e); }); pg.classList.toggle("sel", hold === k); });
      var min = Math.pow(2, S.n) - 1; info.textContent = u.moves + ": " + mv + " · min " + min + (S.b[S.n] ? " · " + u.best + ": " + S.b[S.n] : ""); }
    function tap(k) { if (ms.className === "msg ok") return; used = true; if (hold < 0) { if (P[k].length) hold = k; } else if (hold === k) hold = -1; else { var d = P[hold][P[hold].length - 1], t = P[k][P[k].length - 1]; if (t && t < d) { ms.className = "msg ng"; ms.textContent = "✕"; hold = -1; draw(); setTimeout(function () { if (ms.className === "msg ng") { ms.textContent = ""; ms.className = "msg"; } }, 900); return; } P[k].push(P[hold].pop()); hold = -1; mv++; ms.textContent = ""; ms.className = "msg";
        if (P[1].length === S.n || P[2].length === S.n) { var pb = S.b[S.n], nb = !S.b[S.n] || mv < S.b[S.n]; if (nb) { S.b[S.n] = mv; set(S); } ms.className = "msg ok"; ms.textContent = u.done + " " + u.moves + ": " + mv + (mv === Math.pow(2, S.n) - 1 ? " ★" : ""); rkb.go(String(S.n), mv); if (mv === Math.pow(2, S.n) - 1) FX.end("best", u.fx_best, u.moves + ": " + mv, reset); else FX.judge(mv, pb || null, -1, reset, u.moves); } }
      draw(); }
    for (var k = 0; k < 3; k++) (function (k) { var pg = E("button", { type: "button", className: "thp", "aria-label": String(k + 1), onclick: function () { tap(k); } }, [E("span", { className: "thr" }), E("span", { className: "ths" })]); pegs.push(pg); box.appendChild(pg); })(k);
    R.addEventListener("keydown", function (e) { if (/^[123]$/.test(e.key)) tap(+e.key - 1); });
    put(E("div", { className: "r np", style: "max-width:260px;margin:0 auto 8px" }, [fld(u.disks, sel([3, 4, 5, 6, 7, 8].map(function (x) { return [x, String(x)]; }), S.n, function () { S.n = +this.value; set(S); reset(); }))]), box, info, ms, rkb, E("div", { className: "bs" }, [btn(u.reset, reset, "p")])); reset();
    window.atTh = { tap: tap, P: function () { return P; } };
  };

  G["sliding-puzzle"] = function () {
    var rkb = rkBox("sliding-puzzle");
    var S = get() || { n: 4, b: {} }, n, g, mv = 0, t0 = 0, box = E("div", { className: "sp" }), info = E("div", { className: "wsc", "aria-live": "polite" }), ms = E("div", { className: "msg", "aria-live": "polite" });
    function nb4(i) { var r = Math.floor(i / n), c = i % n, a = []; if (r) a.push(i - n); if (r < n - 1) a.push(i + n); if (c) a.push(i - 1); if (c < n - 1) a.push(i + 1); return a; }
    function shuffle() { n = S.n; g = []; for (var i = 1; i < n * n; i++) g.push(i); g.push(0); var e = n * n - 1, last = -1; for (var k = 0; k < n * n * 40 || solved(); k++) { var a = nb4(e).filter(function (x) { return x !== last; }), j = a[rnd(a.length)]; g[e] = g[j]; g[j] = 0; last = e; e = j; } mv = 0; t0 = 0; ms.textContent = ""; ms.className = "msg"; draw(); }
    function solved() { for (var i = 0; i < n * n - 1; i++) if (g[i] !== i + 1) return false; return true; }
    function draw() { box.textContent = ""; box.style.gridTemplateColumns = "repeat(" + n + ",1fr)"; box.style.fontSize = n === 3 ? "min(11vw,48px)" : "min(8vw,36px)"; g.forEach(function (v, i) { box.appendChild(v ? E("button", { type: "button", className: "spt" + (v === i + 1 ? " in" : ""), x: v, onclick: function () { tap(i); } }) : E("span", { className: "spe" })); }); info.textContent = u.moves + ": " + mv + (S.b[n] ? " · " + u.best + ": " + S.b[n] : ""); }
    function tap(i) { if (solved() && mv) return; var e = g.indexOf(0); if (nb4(e).indexOf(i) < 0) { var r = Math.floor(i / n), c = i % n, er = Math.floor(e / n), ec = e % n; if (r !== er && c !== ec) return; var st = r === er ? (c > ec ? 1 : -1) : (r > er ? n : -n); while (e !== i) { g[e] = g[e + st]; g[e + st] = 0; e += st; } } else { g[e] = g[i]; g[i] = 0; }
      used = true; if (!t0) t0 = Date.now(); mv++; if (solved()) { var pb = S.b[n], s = Math.round((Date.now() - t0) / 1000), b = !S.b[n] || mv < S.b[n]; if (b) { S.b[n] = mv; set(S); } ms.className = "msg ok"; ms.textContent = u.done + " " + u.moves + ": " + mv + " · " + Math.floor(s / 60) + ":" + p2(s % 60) + (b ? " ★" : ""); rkb.go(String(n), mv); draw(); FX.judge(mv, pb || null, -1, shuffle, u.moves); return; } draw(); }
    R.addEventListener("keydown", function (e) { var d = { ArrowLeft: 1, ArrowRight: -1, ArrowUp: n, ArrowDown: -n }[e.key]; if (d === undefined) return; var t = g.indexOf(0) + d, ei = g.indexOf(0); if (t < 0 || t >= n * n || (Math.abs(d) === 1 && Math.floor(t / n) !== Math.floor(ei / n))) return; e.preventDefault(); tap(t); });
    put(mode2([[3, "3 × 3"], [4, "4 × 4"]], S.n, function (x) { S.n = x; set(S); shuffle(); }), box, info, ms, rkb, E("div", { className: "bs" }, [btn(u.newgame, shuffle, "p")])); shuffle();
    window.atSp = { g: function () { return g; }, tap: tap, set: function (a) { g = a; mv = 1; draw(); } };
  };

  G["number-guess"] = function () {
    var rkb = rkBox("number-guess");
    var S = get() || { m: 100, b: {} }, sec = 0, tr = 0, lo = 1, hi = 100, over = false, hist = E("ol", { className: "ng-h" }), ask = E("div", { className: "lb", style: "text-align:center;font-size:18px" }), ans = E("input", { type: "text", inputMode: "numeric", className: "ans", autocomplete: "off", "aria-label": u.answer }), ms = E("div", { className: "msg", "aria-live": "polite" }), info = E("div", { className: "wsc" }), bar = E("div", { className: "ng-b" }, [E("i")]);
    function fresh() { sec = 1 + rnd(S.m); tr = 0; lo = 1; hi = S.m; over = false; hist.textContent = ""; ms.textContent = ""; ms.className = "msg"; ans.value = ""; ask.textContent = u.guessn.replace("%d", nf(S.m, 0)); cb.textContent = u.check; draw(); }
    function draw() { var i = bar.firstChild; i.style.left = (lo - 1) / S.m * 100 + "%"; i.style.width = (hi - lo + 1) / S.m * 100 + "%"; bar.setAttribute("data-r", nf(lo, 0) + " – " + nf(hi, 0)); info.textContent = u.tries + ": " + tr + (S.b[S.m] ? " · " + u.best + ": " + S.b[S.m] : "") + " · " + nf(lo, 0) + " – " + nf(hi, 0); }
    function go() { if (over) { fresh(); ans.focus(); return; } var v = num(ans.value); if (isNaN(v) || v < 1 || v > S.m || v !== Math.floor(v)) { ans.focus(); return; } used = true; tr++; var r = v === sec, t = r ? u.right + "!" : v > sec ? u.toobig : u.toosmall;
      if (!r) { if (v > sec) hi = Math.min(hi, v - 1); else lo = Math.max(lo, v + 1); }
      hist.insertBefore(E("li", { className: r ? "ok" : v > sec ? "up" : "dn" }, [E("b", { x: nf(v, 0) }), " " + t]), hist.firstChild); ms.className = "msg " + (r ? "ok" : "ng"); ms.textContent = r ? u.right + "! " + u.tries + ": " + tr : nf(v, 0) + ": " + t; ans.value = "";
      if (r) { over = true; lo = hi = sec; var pb = S.b[S.m], nb = !S.b[S.m] || tr < S.b[S.m]; if (nb) { S.b[S.m] = tr; set(S); } cb.textContent = u.again; rkb.go(String(S.m), tr); FX.judge(tr, pb || null, -1, function () { fresh(); ans.focus(); }, u.tries); } draw(); ans.focus(); }
    var cb = btn(u.check, go, "p big"); ans.onkeydown = function (e) { if (e.key === "Enter") go(); };
    put(mode2([[100, "1 – 100"], [1000, "1 – 1000"]], S.m, function (x) { S.m = x; set(S); fresh(); }), ask, bar, ans, E("div", { className: "bs" }, [cb]), ms, info, rkb, hist); fresh();
    window.atNg = { s: function () { return sec; } };
  };
  /* ---------- ranking of the games (api/game.php): no name, one best per device; "top %" in the world and the country ---------- */
  var RKC = "us gb au ca sg tw ph za de in fr it br es mx kr cn id tr ch se ng vn nl pl be ar th jp at ie nz no dk my".split(" ");
  function rkKey() { var k = null; try { k = localStorage.getItem("gm:k"); if (!k) { var a = new Uint8Array(18); crypto.getRandomValues(a); k = Array.prototype.map.call(a, function (x) { return "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_"[x & 63]; }).join(""); localStorage.setItem("gm:k", k); } } catch (e) { k = "tmp" + Date.now() + "abcdefghijk"; } return k; }
  function rkCC() { var c = ""; try { c = localStorage.getItem("gm:cc") || ""; if (!c) { var a = JSON.parse(localStorage.getItem("mq:area") || "null"); if (a && a.cc) c = String(a.cc).split("-")[0]; } } catch (e) {} if (c === "uk") c = "gb";
    if (!c) (navigator.languages || [navigator.language || ""]).some(function (l) { var m = /-([A-Za-z]{2})$/.exec(l || ""); if (m) { c = m[1].toLowerCase(); return true; } }); return /^[a-z]{2}$/.test(c) ? c : ""; }
  /* the area inside the country (prefecture, state, région …): the one chosen for the quizzes (mq:area), names from the shared list on eigo-duke.com */
  function rkRG(cc) { try { var a = JSON.parse(localStorage.getItem("mq:area") || "null"), c = a && a.cc ? String(a.cc).split("-")[0] : ""; if (c === "uk") c = "gb"; return cc && c === cc && /^[A-Z0-9]{1,3}$/.test(a.rg || "") ? a.rg : ""; } catch (e) { return ""; } }
  var rkGW = null;
  function rkGeo(cb) { if (window.MQ_GEO) return cb(window.MQ_GEO); if (rkGW) return rkGW.push(cb); rkGW = [cb]; var sc = document.createElement("script"); sc.src = "https://www.eigo-duke.com/common/js/mq-geo.js?v=20261129a"; sc.async = true;
    sc.onload = sc.onerror = function () { var l = rkGW; rkGW = null; l.forEach(function (f) { f(window.MQ_GEO || null); }); }; document.head.appendChild(sc); }
  function rkLi() { var l = String(LG || "en").toLowerCase(); return /^zh-(cn|hans)/.test(l) ? 9 : /^zh/.test(l) ? 2 : /^ko/.test(l) ? 8 : /^id/.test(l) ? 10 : /^tr/.test(l) ? 11 : /^sv/.test(l) ? 12 : /^vi/.test(l) ? 13 : /^de/.test(l) ? 3 : /^fr/.test(l) ? 4 : /^it/.test(l) ? 5 : /^es/.test(l) ? 6 : /^pt/.test(l) ? 7 : /^ja/.test(l) ? 0 : 1; }
  function rkRgName(G, cc, rg) { var c = G && G.c[cc], n = ""; if (c) c.r.forEach(function (r) { if (r[0] === rg) { var p = String(r[1]).split("|"); n = p.length < 2 ? p[0] : ((c.nl || [0]).indexOf(rkLi()) >= 0 ? p[0] : p[1]); } }); return n || rg; }
  function rkBox(game) {
    var box = E("div", { className: "grk", hidden: true, "aria-live": "polite" }), dn = null, last = null, vw = false; try { dn = new Intl.DisplayNames([LG], { type: "region" }); } catch (e) {}
    function cn(c) { try { return dn ? dn.of(c.toUpperCase()) : c.toUpperCase(); } catch (e) { return c.toUpperCase(); } }
    function line(l, r) { var t = r[1], pct = Math.max(1, Math.ceil(r[0] / t * 100)); return E("div", { className: "grk-r" }, [E("span", { x: l }), E("b", { x: t >= 10 ? u.rk_top.replace("%s", pct + "%") : "" }), E("small", { x: u.rk_no.replace("%a", nf(r[0], 0)).replace("%b", nf(t, 0)) })]); }
    function send(m, s, cc) { if (!/^[a-z]{2}$/.test(cc)) cc = ""; fetch(SRC.replace(/assets\/tools\.js.*$/, "api/game.php"), { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ a: "s", g: game, m: String(m), s: s, cc: cc, rg: rkRG(cc), k: rkKey() }) }).then(function (r) { return r.ok ? r.json() : null; }).then(function (j) { if (j && j.w) { show(j, cc); try { localStorage.setItem("gm:last:" + game, JSON.stringify({ m: String(m), b: j.b })); } catch (e) {} } }).catch(function () {}); }
    function view(m, s, cc) { if (!/^[a-z]{2}$/.test(cc)) cc = ""; vw = true; last = [m, s]; fetch(SRC.replace(/assets\/tools\.js.*$/, "api/game.php") + "?a=b&g=" + game + "&m=" + encodeURIComponent(m) + "&s=" + s + "&cc=" + cc + "&rg=" + rkRG(cc)).then(function (r) { return r.ok ? r.json() : null; }).then(function (j) { if (j && j.w) show(j, cc); }).catch(function () {}); }
    function show(j, cc) { if (j.r && !window.MQ_GEO) return rkGeo(function () { show1(j, cc); }); show1(j, cc); }
    function show1(j, cc) { box.textContent = ""; box.hidden = false; box.appendChild(E("div", { className: "grk-h" }, [E("b", { x: u.rk_t }), E("span", { x: u.rk_best + ": " + nf(j.b, 0) })]));
      if (j.r) box.appendChild(line(rkRgName(window.MQ_GEO, cc, rkRG(cc)), j.r));          // your place first: your area, your country, then the world
      if (j.c) box.appendChild(line(cn(cc), j.c)); box.appendChild(line(u.rk_world, j.w));
      var list = RKC.slice(); if (cc && list.indexOf(cc) < 0) list.push(cc); list.sort(function (a, b) { return cn(a).localeCompare(cn(b), LG); });
      var s = sel([["", "—"]].concat(list.map(function (c) { return [c, cn(c)]; })), cc, function () { try { localStorage.setItem("gm:cc", this.value); } catch (e) {} if (last) (vw ? view : send)(last[0], last[1], this.value); }); s.setAttribute("aria-label", u.rk_cty);
      box.appendChild(E("label", { className: "grk-c" }, [u.rk_cty + " ", s]));
      if (last && u.rk_see) box.appendChild(E("a", { className: "grk-a", href: location.pathname.replace(/\/?$/, "/") + "ranking/?m=" + encodeURIComponent(last[0]), x: u.rk_see }));   // countries compared: the game's ranking page (views/game_rank.php)
      window.atRk = j; }
    box.go = function (m, s) { if (!used) return; last = [m, s]; vw = false; send(m, s, rkCC()); };
    box.view = function (m, s) { view(m, s, rkCC()); };
    return box;
  }

  /* ---------- play together (api/room.php): a teacher makes a room, players join with the code, same questions (one seed) for 60 seconds ---------- */
  function mulb(a) { return function () { a |= 0; a = a + 0x6D2B79F5 | 0; var t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
  function BTL(game, A) {
    var cheered = 0, hcheer = 0, API = SRC.replace(/assets\/tools\.js.*$/, "api/room.php"), W = E("div", { className: "bt-wrap np" }), pan = E("div", { className: "bt", hidden: true }), me = null, host = null, off = 0, lastAt = 0, endT = 0, iv = 0, pv = 0, mysc = 0, sent = 0, stq = 0, clock = E("div", { className: "bt-clk", "aria-live": "off" }), board = E("ol", { className: "bt-lb" });
    var ico = '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="8" cy="8" r="3"/><circle cx="17" cy="9" r="2.5"/><path d="M2.5 19c.7-3.300 2.900-5 5.500-5s4.800 1.700 5.500 5M13.500 15c1-1.300 2.200-1.900 3.500-1.900 2.200 0 3.800 1.500 4.500 4.400"/></svg>';
    var bb = E("button", { type: "button", className: "bt-b", onclick: function () { pan.hidden = !pan.hidden; if (!pan.hidden && !me && !host) menu(""); } }); bb.innerHTML = ico; bb.appendChild(E("span", { x: u.bt_play }));
    var gl = R.querySelector(".gh-l"); W.appendChild(pan); if (gl) { gl.appendChild(bb); R.insertBefore(W, R.querySelector(".gh-p").nextSibling); } else { W.insertBefore(bb, pan); R.insertBefore(W, R.firstChild); }
    function post(o) { return fetch(API, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(o) }).then(function (r) { return r.json(); }); }
    function now() { return Date.now() + off; }
    function pageOf(g) { return location.pathname.replace(/[^\/]+\/?$/, g + "/"); }
    function menu(code) {
      pan.textContent = ""; var nm = ""; try { nm = localStorage.getItem("gm:nm") || ""; } catch (e) {}
      var ci = E("input", { type: "text", inputMode: "numeric", maxLength: 6, value: code, placeholder: "123456", autocomplete: "off" }), ni = E("input", { type: "text", maxLength: 16, value: nm, autocomplete: "off" }), er = E("div", { className: "er", "aria-live": "polite" });
      function join() { var c = ci.value.replace(/\D/g, ""); if (c.length !== 6) { ci.focus(); return; } used = true; try { localStorage.setItem("gm:nm", ni.value); } catch (e) {}
        post({ a: "state", code: c }).then(function (s) { if (!s || s.err) { er.textContent = u.bt_nor; return; } if (s.g !== game) { try { sessionStorage.setItem("gm:join", c); } catch (e) {} location.href = pageOf(s.g) + "?room=" + c; return; }
          return post({ a: "join", code: c, name: ni.value }).then(function (j) { if (!j || j.err) { er.textContent = u.bt_nor; return; } me = j; me.code = c; A.setMode(j.m); wait(); }); }).catch(function () { er.textContent = u.bt_nor; }); }
      ci.onkeydown = ni.onkeydown = function (e) { if (e.key === "Enter") join(); };
      pan.appendChild(E("p", { className: "bt-d", x: u.bt_desc }));
      pan.appendChild(E("div", { className: "bt-2" }, [E("div", { className: "bt-c" }, [btn(u.bt_new, make, "p big")]), E("div", { className: "bt-c" }, [fld(u.bt_code, ci), fld(u.bt_name, ni), E("div", { className: "bs" }, [btn(u.bt_join, join, "p")]), er])]));
      if (code) ni.focus();
      return join;
    }
    function make() { used = true; post({ a: "new", g: game, m: A.mode() }).then(function (j) { if (!j || !j.code) return; host = j; R.classList.add("bt-host"); hostView(); clearInterval(pv); pv = setInterval(hpoll, 1500); hpoll(); }); }
    function hostView() {
      pan.textContent = ""; var url = location.origin + location.pathname + "?room=" + host.code, qr = E("div", { className: "bt-qr" }), sb = btn(u.bt_start, function () { post({ a: "start", code: host.code, ht: host.ht }).then(hpoll); }, "p big bt-st");
      pan.appendChild(E("div", { className: "bt-hv" }, [E("div", {}, [E("div", { className: "lb", x: u.bt_code }), E("div", { className: "bt-code", x: host.code.slice(0, 3) + " " + host.code.slice(3) }), E("div", { className: "bt-url", x: url }), E("small", { x: u.bt_link })]), qr]));
      pan.appendChild(clock); pan.appendChild(E("div", { className: "lb bt-np" })); pan.appendChild(board); pan.appendChild(E("div", { className: "bs" }, [sb, btn(u.full, function () { full(R); })])); host.sb = sb;
      qrSvg(url, qr);
    }
    function draw(s, mine) {
      board.textContent = ""; var t = s.at + s.dur * 1000 - now(), ended = s.st === 1 && t <= 0;
      s.p.forEach(function (p, i) { board.appendChild(E("li", { className: (mine && p[3] === me.pid ? "me" : "") + (p[2] ? " dn" : "") }, [E("span", { className: "bt-rk", x: String(i + 1) }), E("span", { className: "bt-nm", x: p[0] }), E("b", { x: nf(p[1], 0) })])); });
      var np = pan.querySelector(".bt-np"); if (np) np.textContent = u.bt_players + ": " + s.p.length;
      return ended;
    }
    function tick() { var t = endT - Date.now(); if (t > 0) clock.textContent = Math.ceil(t / 1000) + ""; }
    function hpoll() { post({ a: "state", code: host.code }).then(function (s) { if (!s || s.err) return; off = s.now - Date.now(); var ended = draw(s, false);
      if (s.st !== 1) { clock.textContent = u.bt_wait; return; }
      var t = s.at - now(); endT = s.at + s.dur * 1000 - off;
      if (t > 0) { clock.textContent = Math.ceil(t / 1000) + "…"; host.sb.disabled = true; } else if (!ended) { clock.textContent = Math.ceil((s.at + s.dur * 1000 - now()) / 1000) + ""; host.sb.disabled = true; } else { clock.textContent = u.bt_res; host.sb.disabled = false; host.sb.textContent = u.bt_again; if (hcheer !== s.at && s.p.length) { hcheer = s.at; FX.confetti(90); FX.word(s.p[0][0] + " · " + u.fx_win, true); } }
    }).catch(function () {}); }
    function wait() {
      pan.hidden = false; pan.textContent = ""; pan.appendChild(E("div", { className: "bt-me" }, [E("b", { x: me.name }), E("span", { x: u.bt_code + " " + me.code })])); pan.appendChild(clock); pan.appendChild(E("div", { className: "lb bt-np" })); pan.appendChild(board);
      clock.textContent = u.bt_waith; clearInterval(pv); pv = setInterval(ppoll, 2000); ppoll();
    }
    function ppoll() { if (stq) return; stq = 1; post({ a: "state", code: me.code }).then(function (s) { stq = 0; if (!s || s.err) return; off = s.now - Date.now(); var ended = draw(s, true);
      if (s.st === 1 && s.at !== lastAt && now() < s.at + s.dur * 1000) { lastAt = s.at; round(s); }
      else if (ended && !iv && lastAt) { clock.textContent = u.bt_res; if (cheered !== lastAt) { cheered = lastAt; var k = 0; s.p.forEach(function (p, i) { if (p[3] === me.pid) k = i + 1; }); if (k) FX.end(k === 1 ? "best" : k <= 3 ? "good" : "retry", k === 1 ? u.fx_win : u.fx_rank.replace("%d", k), k > 3 ? u.fx_retry : u.score + ": " + nf(mysc, 0)); } }
    }).catch(function () { stq = 0; }); }
    function send(d) { var n = mysc; sent = Date.now(); post({ a: "score", code: me.code, pid: me.pid, pt: me.pt, s: n, d: d ? 1 : 0 }).catch(function () {}); }
    function round(s) {
      var st = s.at - off; endT = st + s.dur * 1000; mysc = 0; A.setMode(s.m); W.scrollIntoView({ block: "start", behavior: "smooth" });
      clearInterval(iv); iv = setInterval(function () { var t = st - Date.now(); if (t > 0) { clock.textContent = Math.ceil(t / 1000) + "…"; return; }
        if (!SR && Date.now() < endT && !round.on) { round.on = 1; clock.textContent = u.bt_go; SR = mulb(s.seed); A.begin(function (n) { mysc = n; if (Date.now() - sent > 700) send(0); }, endT); }
        tick();
        if (Date.now() >= endT) { clearInterval(iv); iv = 0; round.on = 0; A.end(); SR = null; send(1); clock.textContent = u.timeup; setTimeout(ppoll, 1500); setTimeout(ppoll, 4000); } }, 200);
    }
    var m = /[?&]room=(\d{6})/.exec(location.search); if (m) { pan.hidden = false; var jf = menu(m[1]), pj = ""; try { pj = sessionStorage.getItem("gm:join"); sessionStorage.removeItem("gm:join"); } catch (e) {} if (pj === m[1]) jf(); }
  }

  /* ---------- feeling good: a small pop on each right answer (it does not stop the learner), a big party at the end, a push to try again ---------- */
  var REDUCED = false; try { REDUCED = matchMedia("(prefers-reduced-motion: reduce)").matches; } catch (e) {}
  var FXC = ["#006633", "#7fd3a0", "#f2c94c", "#eb5757", "#2f80ed", "#9b51e0"], GOLD = ["#f2c94c", "#ffe27a", "#f5a623", "#fff3b0"];
  function pick(a) { return a[Math.floor(Math.random() * a.length)]; }
  var FX = {
    burst: function (x, y, n, colors, dist) { if (REDUCED) return; var w = E("div", { className: "fx-parts" }); w.style.left = x + "px"; w.style.top = y + "px";
      for (var i = 0; i < n; i++) { var p = E("i"), ang = Math.PI * 2 / n * i, d = dist + Math.random() * dist; p.style.background = colors ? pick(colors) : (i % 2 ? "#006633" : "#7fd3a0"); if (dist > 60) p.style.animationDuration = "900ms"; p.style.setProperty("--dx", Math.cos(ang) * d + "px"); p.style.setProperty("--dy", Math.sin(ang) * d + "px"); w.appendChild(p); }
      document.body.appendChild(w); setTimeout(function () { w.remove(); }, 950); },
    at: function (el, n, colors, dist) { if (!el || !el.getBoundingClientRect) return; var r = el.getBoundingClientRect(); FX.burst(r.left + r.width / 2, r.top + r.height / 2, n || 12, colors, dist || 40); },
    confetti: function (count) { if (REDUCED) return; var w = E("div", { className: "fx-confetti" }); for (var i = 0; i < (count || 70); i++) { var p = E("i"); p.style.left = Math.random() * 100 + "%"; p.style.background = pick(FXC); p.style.animationDelay = Math.random() * 500 + "ms"; p.style.animationDuration = 1400 + Math.random() * 900 + "ms"; w.appendChild(p); } R.appendChild(w); setTimeout(function () { w.remove(); }, 2900); },
    word: function (text, ok) { var w = E("div", { className: "fx-word " + (ok ? "ok" : "ng") + (REDUCED ? " fx-still" : ""), x: text }); R.appendChild(w); setTimeout(function () { w.remove(); }, 1300); },
    /* a right answer: the element pops, a few dots fly out; streaks of 5, 10, 20… get a short word */
    hit: function (el, streak) { if (el && el.classList && !REDUCED) { el.classList.remove("fx-pop"); void el.offsetWidth; el.classList.add("fx-pop"); } FX.at(el, 12);
      if (streak && (streak === 5 || streak === 10 || streak % 20 === 0)) { FX.word(u.fx_streak.replace("%d", streak), true); FX.at(el, 22, GOLD, 60); } },
    /* the end of a game. kind: "best" (new best or a win), "good", "retry" */
    end: function (kind, title, sub, again) {
      var old = R.querySelector(".fx-end"); if (old) old.remove();
      var c = E("div", { className: "fx-end " + kind, role: "status" }), x = E("button", { type: "button", className: "fx-x", "aria-label": u.close || "×", x: "×", onclick: function () { c.remove(); } });
      var ico = kind === "retry" ? '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12a8 8 0 1 0 2.4-5.7" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"/><path d="M4 4v5h5" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        : '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 3h10v3h3v2a5 5 0 0 1-4.6 5A5 5 0 0 1 13 15.9V18h3v3H8v-3h3v-2.1A5 5 0 0 1 8.6 13 5 5 0 0 1 4 8V6h3Zm-1 5a3 3 0 0 0 1 2.2V8Zm12 0h-1v2.2A3 3 0 0 0 18 8Z" fill="currentColor"/></svg>';
      var i = E("div", { className: "fx-ico", h: ico }), b = E("div", { className: "fx-t", x: title });
      [x, i, b, sub ? E("div", { className: "fx-s", x: sub }) : null, again ? E("div", { className: "bs" }, [btn(u.again, function () { c.remove(); again(); }, "p big")]) : null].forEach(function (n) { if (n) c.appendChild(n); });
      R.appendChild(c); var r = c.getBoundingClientRect();
      if (r.top < 0 || r.bottom > innerHeight) c.scrollIntoView({ block: "center", behavior: REDUCED ? "auto" : "smooth" });
      if (kind === "best") { setTimeout(function () { FX.confetti(90); var r2 = c.getBoundingClientRect(); [[.15, .2, 0], [.85, .15, 330], [.5, -.1, 660], [.25, .7, 990], [.75, .65, 1300], [.5, .3, 1650]].forEach(function (f) { setTimeout(function () { FX.burst(r2.left + r2.width * f[0], r2.top + r2.height * f[1], 30, FXC, 75); }, f[2]); }); }, 150); }
      else if (kind === "good") { setTimeout(function () { FX.confetti(28); var r2 = c.getBoundingClientRect(); [[.3, .2, 0], [.7, .2, 300], [.5, .5, 600]].forEach(function (f) { setTimeout(function () { FX.burst(r2.left + r2.width * f[0], r2.top + r2.height * f[1], 22, GOLD.concat(["#006633"]), 55); }, f[2]); }); }, 150); }
      else if (again) { var bt = c.querySelector(".bs button"); if (bt) setTimeout(function () { try { bt.focus({ preventScroll: true }); } catch (e) {} }, 300); }
      if (kind !== "retry") setTimeout(function () { if (c.parentNode) c.classList.add("fx-out"); setTimeout(function () { c.remove(); }, 600); }, 5200);
      return c;
    },
    /* score s, best before this game b (null if none), dir 1 when higher is better */
    judge: function (s, b, dir, again, lab) { var fmt = function (v) { return (lab || u.score) + ": " + nf(v, 0); };
      var nb = b === null || b === undefined || (dir > 0 ? s > b : s < b), near = !nb && (dir > 0 ? s >= b * .8 : s <= b * 1.25);
      if (nb) FX.end("best", u.fx_best, fmt(s), again); else if (near) FX.end("good", u.fx_great, fmt(s) + " · " + u.best + ": " + nf(b, 0), again); else FX.end("retry", u.fx_retry, u.fx_keep.replace("%s", nf(b, 0)), again); }
  };
  function loadQR(cb) { if (window.qrcode) return cb(); var s = document.createElement("script"); s.src = SRC.replace(/tools\.js/, "qr.js"); s.onload = cb; document.head.appendChild(s); }
  function qrSvg(url, box) { loadQR(function () { try { var c = qrcode(0, "M"); c.addData(url); c.make(); box.innerHTML = c.createSvgTag({ cellSize: 4, margin: 2, scalable: true }); } catch (e) {} }); }
  /* the header of every game: Ranking (gold, like the quizzes) and the QR code of the page; Play together goes on the left */
  var RANKED = "math-sprint world-map-quiz fraction-compare coordinate-game number-line-game angle-estimate memory-game sliding-puzzle tower-of-hanoi pattern-memory code-breaker number-guess 2048-game nonogram minesweeper lights-out make-ten time-sense equation-sprint".split(" ");
  function gameHead() {
    var hd = E("div", { className: "gh np" }), l = E("div", { className: "gh-l" }), r = E("div", { className: "gh-r" }), pop = E("div", { className: "gh-p", hidden: true }), cur = "";
    function open(k, fill) { if (cur === k && !pop.hidden) { pop.hidden = true; cur = ""; return; } cur = k; pop.textContent = ""; pop.hidden = false; fill(); }
    if (RANKED.indexOf(A.slug) >= 0) { var rb = E("button", { type: "button", className: "gh-rk", h: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 3h10v3h3v2a5 5 0 0 1-4.6 5A5 5 0 0 1 13 15.9V18h3v3H8v-3h3v-2.1A5 5 0 0 1 8.6 13 5 5 0 0 1 4 8V6h3Zm-1 5a3 3 0 0 0 1 2.2V8Zm12 0h-1v2.2A3 3 0 0 0 18 8Z" fill="#d4a017"/></svg>' });
      rb.appendChild(E("span", { x: u.hd_rk })); rb.onclick = function () { open("rk", function () { var last = null; try { last = JSON.parse(localStorage.getItem("gm:last:" + A.slug) || "null"); } catch (e) {}
        if (!last) { pop.appendChild(E("p", { className: "gh-m", x: u.rk_none })); return; } var bx = rkBox(A.slug); pop.appendChild(bx); bx.view(last.m, last.b); }); }; r.appendChild(rb); }
    var qi = E("span", { className: "gh-qi" }), qb = E("button", { type: "button", className: "gh-qr", "aria-label": u.hd_qr, title: u.hd_qr }, [qi]);
    qrSvg(location.origin + location.pathname, qi);
    qb.onclick = function () { open("qr", function () { var q = E("div", { className: "gh-qrb" }), url = location.origin + location.pathname; pop.appendChild(E("div", { className: "gh-qw" }, [q, E("div", {}, [E("b", { x: u.hd_share }), E("div", { className: "bt-url", x: url })])])); qrSvg(url, q); }); };
    r.insertBefore(qb, r.firstChild); hd.appendChild(l); hd.appendChild(r); R.insertBefore(pop, R.firstChild); R.insertBefore(hd, R.firstChild);
    return hd;
  }

  function tone(f, d) { try { ac = ac || new (window.AudioContext || window.webkitAudioContext)(); ac.resume(); var t = ac.currentTime + .01, o = ac.createOscillator(), g = ac.createGain(); o.frequency.value = f; o.type = "triangle"; g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(.3, t + .02); g.gain.exponentialRampToValueAtTime(.001, t + d); o.connect(g); g.connect(ac.destination); o.start(t); o.stop(t + d + .02); } catch (e) {} }
  function frac(a, b) { return E("span", { className: "frc" }, [E("b", { x: String(a) }), E("i", { x: String(b) })]); }
  function pie(a, b, c) { var s = '<svg viewBox="-52 -52 104 104" class="pie" aria-hidden="true"><circle r="50" fill="#fff" stroke="#1d2b24" stroke-width="2"/>'; for (var i = 0; i < b; i++) { var t0 = i / b * 2 * Math.PI - Math.PI / 2, t1 = (i + 1) / b * 2 * Math.PI - Math.PI / 2; s += '<path d="M0 0L' + (50 * Math.cos(t0)).toFixed(2) + " " + (50 * Math.sin(t0)).toFixed(2) + "A50 50 0 0 1 " + (50 * Math.cos(t1)).toFixed(2) + " " + (50 * Math.sin(t1)).toFixed(2) + 'Z" fill="' + (i < a ? c : "#fff") + '" stroke="#1d2b24" stroke-width="1.5"/>'; } return s + "</svg>"; }
  function streak(S, ok, info) { if (ok) { S.st = (S.st || 0) + 1; S.ok = (S.ok || 0) + 1; if (S.st > (S.b || 0)) { S.b = S.st; } } else S.st = 0; S.all = (S.all || 0) + 1; info.textContent = u.score + ": " + S.ok + "/" + S.all + " · " + u.streak + ": " + S.st + " · " + u.best + ": " + (S.b || 0); }

  G["fraction-compare"] = function () {
    var rkb = rkBox("fraction-compare");
    var S = get() || {}, P = null, wait = false, row = E("div", { className: "fc" }), pies = E("div", { className: "fcp" }), ms = E("div", { className: "msg", "aria-live": "polite" }), info = E("div", { className: "wsc" }), q = E("div", { className: "ask", x: u.bigger, style: "font-size:20px" });
    S.ok = S.st = S.all = 0; info.textContent = u.best + ": " + (S.b || 0);
    function gcd(a, b) { return b ? gcd(b, a % b) : a; }
    var btr = null, frz = false;
    function mk() { if (frz) return; var a, b, c, d; if (rnd(6) === 0) { b = 2 + rnd(5); a = 1 + rnd(b - 1); var k = 2 + rnd(3); c = a * k; d = b * k; } else do { b = 2 + rnd(11); d = 2 + rnd(11); a = 1 + rnd(b - 1); c = 1 + rnd(d - 1); } while (a * d === c * b || (a === c && b === d)); if (rnd(2)) { var t = [a, b]; a = c; b = d; c = t[0]; d = t[1]; } P = [a, b, c, d]; wait = false; ms.textContent = ""; ms.className = "msg"; pies.innerHTML = ""; row.textContent = "";
      row.appendChild(btn("", function () { ans(0); }, "fcb")); row.appendChild(btn("=", function () { ans(1); }, "fce")); row.appendChild(btn("", function () { ans(2); }, "fcb")); row.firstChild.appendChild(frac(a, b)); row.lastChild.appendChild(frac(c, d)); window.atFc = P; }
    function ans(k) { if (wait) return; wait = true; used = true; var l = P[0] * P[3], r = P[2] * P[1], w = l > r ? 0 : l === r ? 1 : 2, ok = k === w; row.children[w].classList.add("ok"); if (!ok) row.children[k].classList.add("ng"); var ps = S.st; if (!ok && S.st > 0) rkb.go("0", S.st); streak(S, ok, info); if (ok) FX.hit(row.children[w], S.st); else if (!btr && ps >= 3 && ps >= S.b) FX.end("best", u.fx_best, u.fx_streak.replace("%d", ps)); set({ b: S.b });
      ms.className = "msg " + (ok ? "ok" : "ng"); ms.textContent = (ok ? u.right + "! " : "") + P[0] + "/" + P[1] + (w === 0 ? " > " : w === 1 ? " = " : " < ") + P[2] + "/" + P[3]; pies.innerHTML = pie(P[0], P[1], "#e0a82e") + pie(P[2], P[3], "#4f9d69"); if (btr) btr(S.ok); setTimeout(mk, btr ? (ok ? 500 : 1300) : ok ? 1400 : 2600); }
    put(q, row, pies, ms, info, rkb); mk();
    BTL("fraction-compare", { mode: function () { return "0"; }, setMode: function () {}, begin: function (r) { btr = r; frz = false; S.ok = S.st = S.all = 0; mk(); }, end: function () { btr = null; frz = true; wait = true; ms.className = "msg"; ms.textContent = u.timeup; } });
  };

  G["number-line-game"] = function () {
    var rkb = rkBox("number-line-game");
    var S = get() || { l: 0, b: {} }, NS = "http://www.w3.org/2000/svg", sv = document.createElementNS(NS, "svg"), v = 0, lab = "", n = 0, tot = 0, wait = false, ask = E("div", { className: "ask nlq" }), ms = E("div", { className: "msg", "aria-live": "polite" }), info = E("div", { className: "wsc" }), nx = btn(u.next, next, "p"), LV = [[0, 10], [0, 100], [0, 1], [0, 1]];
    sv.setAttribute("viewBox", "0 0 1000 150"); sv.setAttribute("class", "nl");
    function fm(x) { return S.l === 3 ? null : nf(x, S.l === 2 ? 2 : 0); }
    function base() { var r = LV[S.l], h = '<rect x="0" y="0" width="1000" height="150" fill="transparent"/><line x1="40" y1="80" x2="960" y2="80" stroke="#1d2b24" stroke-width="4"/>'; for (var i = 0; i <= 10; i++) { var x = 40 + i * 92; h += '<line x1="' + x + '" y1="' + (i % 5 ? 70 : 62) + '" x2="' + x + '" y2="' + (i % 5 ? 90 : 98) + '" stroke="#1d2b24" stroke-width="' + (i % 5 ? 2 : 3) + '"/>'; } h += '<text x="40" y="132" text-anchor="middle" font-size="28" font-weight="700">' + nf(r[0], 0) + '</text><text x="960" y="132" text-anchor="middle" font-size="28" font-weight="700">' + nf(r[1], 0) + "</text>"; sv.innerHTML = h; }
    function next() { if (n >= 10) { n = 0; tot = 0; } wait = false; nx.hidden = true; ms.textContent = ""; ms.className = "msg"; base(); var r = LV[S.l];
      if (S.l === 3) { var b = 2 + rnd(9), a = 1 + rnd(b - 1); v = a / b; ask.innerHTML = ""; ask.appendChild(document.createTextNode(u.whereis.split("%s")[0])); ask.appendChild(frac(a, b)); ask.appendChild(document.createTextNode(u.whereis.split("%s")[1] || "")); }
      else { v = S.l === 2 ? (1 + rnd(99)) / 100 : 1 + rnd(r[1] - 1); if (S.l === 0) v = 1 + rnd(9); ask.textContent = u.whereis.replace("%s", fm(v)); }
      show(); }
    function show() { info.textContent = (n ? n + "/10 · " : "") + u.score + ": " + tot + (S.b[S.l] ? " · " + u.best + ": " + S.b[S.l] : ""); }
    function mark(x, c, t) { var g = document.createElementNS(NS, "g"); g.innerHTML = '<line x1="' + x + '" y1="40" x2="' + x + '" y2="100" stroke="' + c + '" stroke-width="5"/><circle cx="' + x + '" cy="80" r="9" fill="' + c + '"/>' + (t ? '<text x="' + x + '" y="30" text-anchor="middle" font-size="24" font-weight="700" fill="' + c + '">' + t + "</text>" : ""); sv.appendChild(g); }
    sv.addEventListener("click", function (e) { if (wait) return; var p = sv.createSVGPoint(); p.x = e.clientX; p.y = e.clientY; var q = p.matrixTransform(sv.getScreenCTM().inverse()), r = LV[S.l], x = Math.max(40, Math.min(960, q.x)), g = r[0] + (x - 40) / 920 * (r[1] - r[0]), err = Math.abs(g - v) / (r[1] - r[0]), pt = Math.max(0, Math.round(100 - err * 400)); wait = true; used = true; n++; tot += pt;
      mark(40 + (v - r[0]) / (r[1] - r[0]) * 920, "#2e7d32", S.l === 3 ? "" : fm(v)); mark(x, pt >= 80 ? "#1565c0" : "#d32f2f", ""); if (pt >= 80) FX.burst(e.clientX, e.clientY, pt >= 95 ? 18 : 12, pt >= 95 ? GOLD : null, 40); ms.className = "msg " + (pt >= 80 ? "ok" : "ng"); ms.textContent = "+" + pt + (pt >= 95 ? " ★" : ""); if (n >= 10) { var pb = S.b[S.l]; if (!S.b[S.l] || tot > S.b[S.l]) { S.b[S.l] = tot; set(S); } ms.textContent += " · " + u.score + ": " + tot + "/1000"; nx.textContent = u.again; rkb.go(String(S.l), tot); FX.judge(tot, pb || null, 1, next); } else nx.textContent = u.next; nx.hidden = false; show(); window.atNl = { v: v, g: g, pt: pt }; });
    put(mode2([[0, "0 – 10"], [1, "0 – 100"], [2, "0 – 1 (" + nf(.25, 2) + ")"], [3, "0 – 1 (½)"]], S.l, function (x) { S.l = x; set(S); n = 0; tot = 0; next(); }), ask, E("div", { className: "nlw" }, [sv]), ms, E("div", { className: "bs" }, [nx]), info, rkb); next();
    window.atNlV = function () { return v; };
  };

  G["coordinate-game"] = function () {
    var rkb = rkBox("coordinate-game");
    var S = get() || { m: 0 }, NS = "http://www.w3.org/2000/svg", sv = document.createElementNS(NS, "svg"), P = [0, 0], wait = false, ask = E("div", { className: "ask", style: "font-size:22px" }), ms = E("div", { className: "msg", "aria-live": "polite" }), info = E("div", { className: "wsc" }), SEP = { de: " | ", fr: " ; ", it: "; ", vi: "; " }[l2] || ", ";
    S.ok = S.st = S.all = 0; sv.setAttribute("class", "cg");
    function lo() { return S.m ? -10 : 0; } function W() { return 10 - lo(); }
    function px(x) { return 30 + (x - lo()) / W() * 440; } function py(y) { return 470 - (y - lo()) / W() * 440; }
    function grid() { var h = '<rect width="500" height="500" fill="#fff"/>'; for (var i = lo(); i <= 10; i++) { var c = i === 0 ? "#1d2b24" : "#d6e3db", w = i === 0 ? 2.5 : 1; h += '<line x1="' + px(i) + '" y1="' + py(lo()) + '" x2="' + px(i) + '" y2="' + py(10) + '" stroke="' + c + '" stroke-width="' + w + '"/><line x1="' + px(lo()) + '" y1="' + py(i) + '" x2="' + px(10) + '" y2="' + py(i) + '" stroke="' + c + '" stroke-width="' + w + '"/>'; if (i % (S.m ? 5 : 1) === 0 && i) h += '<text x="' + px(i) + '" y="' + (py(0) + 18) + '" text-anchor="middle" font-size="14" fill="#5b6b63">' + i + '</text><text x="' + (px(0) - 7) + '" y="' + (py(i) + 5) + '" text-anchor="end" font-size="14" fill="#5b6b63">' + i + "</text>"; } h += '<text x="' + (px(10) + 4) + '" y="' + (py(0) - 6) + '" font-size="16" font-style="italic" font-weight="700">x</text><text x="' + (px(0) + 6) + '" y="' + (py(10) + 4) + '" font-size="16" font-style="italic" font-weight="700">y</text><text x="' + (px(0) - 6) + '" y="' + (py(0) + 18) + '" text-anchor="end" font-size="14" fill="#5b6b63">0</text>'; sv.innerHTML = h; sv.setAttribute("viewBox", "0 0 500 500"); }
    function nm(p) { return ("(" + p[0] + SEP + p[1] + ")").replace(/-/g, "−"); }
    var btr = null, frz = false;
    function next() { if (frz) return; var o = P; do P = [lo() + rnd(W() + 1), lo() + rnd(W() + 1)]; while ((P[0] === o[0] && P[1] === o[1]) || (S.m && rnd(3) === 0 && P[0] > 0 && P[1] > 0)); grid(); ask.textContent = u.tapp.replace("%s", nm(P)); ms.textContent = ""; ms.className = "msg"; wait = false; window.atCg = P; }
    function dot(p, c) { var e = document.createElementNS(NS, "circle"); e.setAttribute("cx", px(p[0])); e.setAttribute("cy", py(p[1])); e.setAttribute("r", 9); e.setAttribute("fill", c); sv.appendChild(e); }
    sv.addEventListener("click", function (e) { if (wait) return; var pt = sv.createSVGPoint(); pt.x = e.clientX; pt.y = e.clientY; var q = pt.matrixTransform(sv.getScreenCTM().inverse()), g = [Math.round(lo() + (q.x - 30) / 440 * W()), Math.round(lo() + (470 - q.y) / 440 * W())]; if (g[0] < lo() || g[0] > 10 || g[1] < lo() || g[1] > 10) return; wait = true; used = true; var ok = g[0] === P[0] && g[1] === P[1];
      dot(P, "#2e7d32"); if (!ok) dot(g, "#d32f2f"); var ps = S.st; if (!ok && S.st > 0) rkb.go(String(S.m), S.st); streak(S, ok, info); if (ok) { FX.burst(e.clientX, e.clientY, 12); if (S.st === 5 || S.st === 10 || S.st % 20 === 0) FX.word(u.fx_streak.replace("%d", S.st), true); } else if (!btr && ps >= 3 && ps >= S.b) FX.end("best", u.fx_best, u.fx_streak.replace("%d", ps)); set({ m: S.m, b: S.b }); ms.className = "msg " + (ok ? "ok" : "ng"); ms.textContent = ok ? u.right + "! " + nm(P) : "✕ " + nm(g) + " → " + nm(P); if (btr) btr(S.ok); setTimeout(next, btr ? (ok ? 400 : 1200) : ok ? 900 : 2200); });
    put(mode2([[0, "0 – 10"], [1, "−10 – 10"]], S.m, function (x) { S.m = x; set({ m: S.m, b: S.b }); next(); }), ask, E("div", { className: "cgw" }, [sv]), ms, info, rkb); info.textContent = u.best + ": " + (S.b || 0); next();
    BTL("coordinate-game", { mode: function () { return String(S.m); }, setMode: function (m) { S.m = +m; }, begin: function (r) { btr = r; frz = false; S.ok = S.st = S.all = 0; next(); }, end: function () { btr = null; frz = true; wait = true; ms.className = "msg"; ms.textContent = u.timeup; } });
  };

  G["angle-estimate"] = function () {
    var rkb = rkBox("angle-estimate");
    var S = get() || { l: 0, b: {} }, NS = "http://www.w3.org/2000/svg", sv = document.createElementNS(NS, "svg"), A = 0, R0 = 0, n = 0, tot = 0, wait = false, ans = E("input", { type: "text", inputMode: "numeric", className: "ans", autocomplete: "off", "aria-label": u.answer }), ms = E("div", { className: "msg", "aria-live": "polite" }), info = E("div", { className: "wsc" }), cb = btn(u.check, chk, "p big");
    sv.setAttribute("viewBox", "0 0 400 300"); sv.setAttribute("class", "ag");
    function ray(a, c, w, d) { var r = (R0 + a) * Math.PI / 180; return '<line x1="200" y1="150" x2="' + (200 + 130 * Math.cos(r)).toFixed(1) + '" y2="' + (150 - 130 * Math.sin(r)).toFixed(1) + '" stroke="' + c + '" stroke-width="' + w + '" stroke-linecap="round"' + (d ? ' stroke-dasharray="8 7"' : "") + "/>"; }
    function arc(a, r, c) { var t0 = R0 * Math.PI / 180, t1 = (R0 + a) * Math.PI / 180; return '<path d="M' + (200 + r * Math.cos(t0)).toFixed(1) + " " + (150 - r * Math.sin(t0)).toFixed(1) + "A" + r + " " + r + " 0 " + (a > 180 ? 1 : 0) + " 0 " + (200 + r * Math.cos(t1)).toFixed(1) + " " + (150 - r * Math.sin(t1)).toFixed(1) + '" fill="none" stroke="' + c + '" stroke-width="3"/>'; }
    function next() { if (n >= 10) { n = 0; tot = 0; } A = S.l ? 5 + rnd(351) : 5 + rnd(171); R0 = rnd(360); sv.innerHTML = arc(A, 36, "#e0a82e") + ray(0, "#1d2b24", 5) + ray(A, "#1d2b24", 5) + '<circle cx="200" cy="150" r="5" fill="#1d2b24"/>'; ans.value = ""; ms.textContent = ""; ms.className = "msg"; wait = false; cb.textContent = u.check; show(); window.atAg = A; }
    function show() { info.textContent = (n ? n + "/10 · " : "") + u.score + ": " + tot + (S.b[S.l] ? " · " + u.best + ": " + S.b[S.l] : ""); }
    function chk() { if (wait) { next(); ans.focus(); return; } var g = num(ans.value); if (isNaN(g) || g < 0 || g > 360) { ans.focus(); return; } used = true; wait = true; n++; var e = Math.abs(g - A), pt = Math.max(0, Math.round(100 - e * 4)); tot += pt; if (e <= 5) FX.hit(ans);
      var p = ""; for (var i = 0; i <= (A > 180 ? 360 : 180); i += 10) { var r = (R0 + i) * Math.PI / 180, L = i % 30 ? 8 : 15; p += '<line x1="' + (200 + 95 * Math.cos(r)).toFixed(1) + '" y1="' + (150 - 95 * Math.sin(r)).toFixed(1) + '" x2="' + (200 + (95 - L) * Math.cos(r)).toFixed(1) + '" y2="' + (150 - (95 - L) * Math.sin(r)).toFixed(1) + '" stroke="#1565c0" stroke-width="1.5"/>'; }
      sv.innerHTML = p + sv.innerHTML + (g <= 360 ? ray(g, e <= 5 ? "#2e7d32" : "#d32f2f", 3, 1) : "") + '<text x="200" y="290" text-anchor="middle" font-size="26" font-weight="800" fill="#1565c0">' + A + "°</text>";
      ms.className = "msg " + (e <= 10 ? "ok" : "ng"); ms.textContent = A + "° · " + u.off.replace("%s", nf(e, 0) + "°") + " · +" + pt; if (n >= 10) { var pb = S.b[S.l]; if (!S.b[S.l] || tot > S.b[S.l]) { S.b[S.l] = tot; set(S); } ms.textContent += " · " + u.score + ": " + tot + "/1000"; cb.textContent = u.again; rkb.go(String(S.l), tot); FX.judge(tot, pb || null, 1, function () { next(); ans.focus(); }); } else cb.textContent = u.next; show(); }
    ans.onkeydown = function (e) { if (e.key === "Enter") chk(); };
    put(mode2([[0, "0° – 180°"], [1, "0° – 360°"]], S.l, function (x) { S.l = x; set(S); n = 0; tot = 0; next(); }), E("div", { className: "ask", x: u.anglehint, style: "font-size:18px" }), E("div", { className: "agw" }, [sv]), E("div", { className: "agi" }, [ans, E("b", { x: "°" })]), E("div", { className: "bs" }, [cb]), ms, info, rkb); next();
  };

  G["pattern-memory"] = function () {
    var rkb = rkBox("pattern-memory");
    var S = get() || { b: 0 }, C = [["#2e7d32", 330], ["#d32f2f", 262], ["#e6a800", 392], ["#1565c0", 523]], seq = [], pos = 0, mode = 0, pads = [], box = E("div", { className: "pm" }), st = E("div", { className: "ask pms", x: "\u00a0" }), ms = E("div", { className: "msg", "aria-live": "polite" }), info = E("div", { className: "wsc" }), go = btn(u.start, start, "p big"), snd = E("input", { type: "checkbox", checked: true });
    C.forEach(function (c, i) { var b = E("button", { type: "button", className: "pmp", "aria-label": String(i + 1), onclick: function () { hit(i); } }); b.style.background = c[0]; pads.push(b); box.appendChild(b); });
    function lit(i, d) { pads[i].classList.add("on"); if (snd.checked) tone(C[i][1], d / 1000); setTimeout(function () { pads[i].classList.remove("on"); }, d); }
    function show() { info.textContent = u.score + ": " + Math.max(0, seq.length - (mode === 2 ? 1 : 0)) + " · " + u.best + ": " + S.b; }
    function start() { used = true; seq = []; go.hidden = true; ms.textContent = ""; ms.className = "msg"; round(); }
    function round() { seq.push(rnd(4)); mode = 0; pos = 0; st.textContent = u.watch; show(); var sp = Math.max(260, 620 - seq.length * 25); seq.forEach(function (k, i) { setTimeout(function () { lit(k, sp * .75); }, 600 + i * sp); }); setTimeout(function () { mode = 1; st.textContent = u.yourturn; }, 600 + seq.length * sp); window.atPm = seq; }
    function hit(i) { if (mode !== 1) return; lit(i, 220); if (i !== seq[pos]) { mode = 2; var sc = seq.length - 1, pb = S.b; if (sc > S.b) { S.b = sc; set(S); } st.textContent = u.over; ms.className = "msg ng"; ms.textContent = u.score + ": " + sc; go.hidden = false; go.textContent = u.again; show(); if (sc > 0) rkb.go("0", sc); FX.judge(sc, pb || null, 1, start); return; } pos++; if (pos === seq.length) { FX.at(box, 14); mode = 0; if (seq.length > S.b) { S.b = seq.length; set(S); } st.textContent = u.right + "!"; setTimeout(round, 800); } }
    R.addEventListener("keydown", function (e) { if (/^[1-4]$/.test(e.key)) hit(+e.key - 1); });
    put(st, box, E("div", { className: "bs" }, [go]), ms, info, rkb, E("label", { className: "ck", style: "justify-content:center" }, [snd, "♪"])); show();
  };

  G["code-breaker"] = function () {
    var rkb = rkBox("code-breaker");
    var S = get() || { l: 0, b: {} }, C = ["#d32f2f", "#1565c0", "#2e7d32", "#e6a800", "#7b3fa0", "#f57c00"], code = [], cur = [], tries = 0, over = false, rows = E("div", { className: "cbr" }), now = E("div", { className: "cbn" }), pal = E("div", { className: "cbp" }), ms = E("div", { className: "msg", "aria-live": "polite" }), info = E("div", { className: "wsc" }), cb = btn(u.check, chk, "p big");
    function peg(c, cls) { var e = E("span", { className: cls || "cbs" }); if (c !== undefined && c !== null) e.style.background = C[c]; return e; }
    function fresh() { code = []; while (code.length < 4) { var k = rnd(6); if (S.l || code.indexOf(k) < 0) code.push(k); } cur = []; tries = 0; over = false; rows.textContent = ""; ms.textContent = ""; ms.className = "msg"; cb.textContent = u.check; draw(); window.atCb = code; }
    function draw() { now.textContent = ""; for (var i = 0; i < 4; i++) (function (i) { var b = E("button", { type: "button", className: "cbs lg", "aria-label": String(i + 1), onclick: function () { if (!over && cur[i] !== undefined) { cur[i] = undefined; draw(); } } }); if (cur[i] !== undefined) b.style.background = C[cur[i]]; now.appendChild(b); })(i); info.textContent = tries + "/10" + (S.b[S.l] ? " · " + u.best + ": " + S.b[S.l] : ""); }
    C.forEach(function (c, k) { var b = E("button", { type: "button", className: "cbc", "aria-label": String(k + 1), onclick: function () { if (over) return; for (var i = 0; i < 4; i++) if (cur[i] === undefined) { cur[i] = k; break; } draw(); } }); b.style.background = c; pal.appendChild(b); });
    function score(g) { var bl = 0, wh = 0, a = [], b = []; for (var i = 0; i < 4; i++) { if (g[i] === code[i]) bl++; else { a.push(code[i]); b.push(g[i]); } } b.forEach(function (x) { var j = a.indexOf(x); if (j >= 0) { wh++; a.splice(j, 1); } }); return [bl, wh]; }
    window.atCbScore = score;
    function chk() { if (over) { fresh(); return; } for (var i = 0; i < 4; i++) if (cur[i] === undefined) return; used = true; tries++; var r = score(cur), row = E("div", { className: "cbh" }, [E("small", { x: String(tries) })].concat(cur.map(function (c) { return peg(c); })).concat([E("span", { className: "cbk" }, [].concat(Array.apply(null, Array(r[0])).map(function () { return E("i", { className: "k" }); }), Array.apply(null, Array(r[1])).map(function () { return E("i", { className: "w" }); })))])); rows.insertBefore(row, rows.firstChild); cur = [];
      if (r[0] === 4) { over = true; var pb = S.b[S.l]; if (!S.b[S.l] || tries < S.b[S.l]) { S.b[S.l] = tries; set(S); } ms.className = "msg ok"; ms.textContent = u.right + "! " + u.tries + ": " + tries; cb.textContent = u.again; rkb.go(String(S.l), tries); FX.judge(tries, pb || null, -1, fresh, u.tries); }
      else if (tries >= 10) { over = true; FX.end("retry", u.fx_retry, "", fresh); ms.className = "msg ng"; ms.textContent = u.over; ms.appendChild(E("span", { className: "cbk2" }, code.map(function (c) { return peg(c); }))); cb.textContent = u.again; } draw(); }
    put(mode2([[0, u.easy], [1, u.hard]], S.l, function (x) { S.l = x; set(S); fresh(); }), E("div", { className: "ask", x: u.secret, style: "font-size:17px" }), now, pal, E("div", { className: "bs" }, [btn("⌫", function () { for (var i = 3; i >= 0; i--) if (cur[i] !== undefined) { cur[i] = undefined; break; } draw(); }), cb]), ms, info, rkb, rows, E("div", { className: "cbl" }, [E("span", {}, [E("i", { className: "k" }), u.exact]), E("span", {}, [E("i", { className: "w" }), u.near])])); fresh();
  };
  function clockTxt(ms) { var s = Math.floor(ms / 1000); return Math.floor(s / 60) + ":" + p2(s % 60); }

  G.nonogram = function () {
    var S = get() || { n: 5, b: {} }, n, sol, cur, tool = 1, t0 = 0, iv = 0, won = false, box = E("div", { className: "ng-g" }), ms = E("div", { className: "msg", "aria-live": "polite" }), info = E("div", { className: "wsc" }), cells = [], rcl = [], ccl = [];
    function clues(a) { var r = [], k = 0; a.forEach(function (v) { if (v) k++; else if (k) { r.push(k); k = 0; } }); if (k) r.push(k); return r.length ? r : [0]; }
    function row(g, i) { return g.slice(i * n, i * n + n).map(function (v) { return v === 1 ? 1 : 0; }); } function col(g, j) { var a = []; for (var i = 0; i < n; i++) a.push(g[i * n + j] === 1 ? 1 : 0); return a; }
    function fresh() { n = S.n; do { sol = []; for (var i = 0; i < n * n; i++) sol.push(rnd(100) < 58 ? 1 : 0); } while (sol.indexOf(1) < 0); cur = sol.map(function () { return 0; }); won = false; t0 = 0; clearInterval(iv); ms.textContent = ""; ms.className = "msg"; build(); }
    function build() { box.textContent = ""; cells = []; rcl = []; ccl = []; box.style.gridTemplateColumns = "auto repeat(" + n + ", minmax(0,1fr))"; box.className = "ng-g n" + n;
      box.appendChild(E("span")); for (var j = 0; j < n; j++) { var c = E("span", { className: "ng-cc", h: clues(col(sol, j)).join("<br>") }); ccl.push(c); box.appendChild(c); }
      for (var i = 0; i < n; i++) { var r = E("span", { className: "ng-rc", x: clues(row(sol, i)).join(" ") }); rcl.push(r); box.appendChild(r); for (var k = 0; k < n; k++) (function (ix) { var b = E("span", { className: "ng-c" + (ix % n === 4 && n > 5 ? " br" : "") + (Math.floor(ix / n) === 4 && n > 5 ? " bb" : "") }); b.dataset.i = ix; cells.push(b); box.appendChild(b); })(i * n + k); }
      draw(); info.textContent = (S.b[n] ? u.best + ": " + clockTxt(S.b[n] * 1000) : "\u00a0"); }
    function draw() { cells.forEach(function (b, i) { b.className = b.className.replace(/ (f|x)\b/g, "") + (cur[i] === 1 ? " f" : cur[i] === 2 ? " x" : ""); });
      for (var i = 0; i < n; i++) { rcl[i].classList.toggle("ok", clues(row(cur, i)).join() === clues(row(sol, i)).join()); ccl[i].classList.toggle("ok", clues(col(cur, i)).join() === clues(col(sol, i)).join()); } }
    function check() { for (var i = 0; i < n; i++) if (!rcl[i].classList.contains("ok") || !ccl[i].classList.contains("ok")) return; won = true; clearInterval(iv); var s = t0 ? Math.max(1, Math.round((Date.now() - t0) / 1000)) : 1, pb = S.b[n]; if (!pb || s < pb) { S.b[n] = s; set(S); }
      box.classList.add("won"); ms.className = "msg ok"; ms.textContent = u.done + " " + clockTxt(s * 1000); rkb.go(String(n), s); FX.judge(s, pb || null, -1, fresh, u.time || "⏱"); }
    var paint = null;
    function at(e) { var el = document.elementFromPoint(e.clientX, e.clientY); return el && el.dataset && el.dataset.i !== undefined && box.contains(el) ? +el.dataset.i : -1; }
    function apply(i) { if (i < 0 || won) return; if (cur[i] === paint) return; cur[i] = paint; draw(); }
    box.addEventListener("pointerdown", function (e) { var i = at(e); if (i < 0 || won) return; e.preventDefault(); used = true; if (!t0) { t0 = Date.now(); iv = setInterval(function () { info.textContent = clockTxt(Date.now() - t0); }, 500); } var t = e.button === 2 ? 2 : tool; paint = cur[i] === t ? 0 : t; apply(i); });
    box.addEventListener("pointermove", function (e) { if (paint !== null) apply(at(e)); });
    addEventListener("pointerup", function () { if (paint !== null) { paint = null; check(); } });
    box.addEventListener("contextmenu", function (e) { e.preventDefault(); });
    var rkb = rkBox("nonogram");
    put(mode2([[5, "5 × 5"], [10, "10 × 10"]], S.n, function (x) { S.n = x; set(S); fresh(); }), mode2([[1, "■"], [2, "×"]], 1, function (x) { tool = x; }), E("div", { className: "ng-w" }, [box]), ms, info, rkb, E("div", { className: "bs" }, [btn(u.newp || u.newgame, fresh, "p")])); fresh();
    window.atNgm = { sol: function () { return sol; }, fill: function () { cur = sol.slice(); draw(); check(); } };
  };

  G.minesweeper = function () {
    var LV = [[9, 9, 10], [12, 12, 22], [16, 12, 36]], S = get() || { l: 0, b: {} }, W, H, M, mine, open, flag, first, over, t0 = 0, iv = 0, fl = false, box = E("div", { className: "ms-g" }), ms = E("div", { className: "msg", "aria-live": "polite" }), cnt = E("div", { className: "ms-h" }), cells = [];
    var FLAG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 21V4M6 4h11l-2.5 4L17 12H6" fill="#d32f2f" stroke="#1d2b24" stroke-width="1.8" stroke-linejoin="round"/></svg>', MINE = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="6" fill="#1d2b24"/><path d="M12 3v4M12 17v4M3 12h4M17 12h4M5.6 5.6l2.8 2.8M15.6 15.6l2.8 2.8M18.4 5.6l-2.8 2.8M8.4 15.6l-2.8 2.8" stroke="#1d2b24" stroke-width="2"/><circle cx="10" cy="10" r="1.6" fill="#fff"/></svg>';
    function nb(i) { var x = i % W, y = Math.floor(i / W), a = []; for (var dy = -1; dy <= 1; dy++) for (var dx = -1; dx <= 1; dx++) if ((dx || dy) && x + dx >= 0 && x + dx < W && y + dy >= 0 && y + dy < H) a.push(i + dy * W + dx); return a; }
    function fresh() { var l = LV[S.l]; W = l[0]; H = l[1]; M = l[2]; mine = []; open = []; flag = []; for (var i = 0; i < W * H; i++) { mine.push(0); open.push(0); flag.push(0); } first = true; over = false; t0 = 0; clearInterval(iv); ms.textContent = ""; ms.className = "msg"; box.textContent = ""; cells = []; box.style.gridTemplateColumns = "repeat(" + W + ",1fr)";
      for (var k = 0; k < W * H; k++) (function (k) { var b = E("button", { type: "button", className: "ms-c", "aria-label": (k % W + 1) + "-" + (Math.floor(k / W) + 1) }); b.onclick = function () { hit(k, fl); }; b.oncontextmenu = function (e) { e.preventDefault(); hit(k, true); };
        var lt = 0; b.addEventListener("touchstart", function () { lt = setTimeout(function () { lt = -1; hit(k, true); }, 450); }, { passive: true }); b.addEventListener("touchend", function (e) { if (lt === -1) e.preventDefault(); clearTimeout(lt); lt = 0; }); cells.push(b); box.appendChild(b); })(k); head(); }
    function head() { var f = flag.filter(Boolean).length; cnt.innerHTML = ""; cnt.appendChild(E("span", { h: MINE + "<b>" + (M - f) + "</b>" })); cnt.appendChild(E("span", { x: t0 ? clockTxt(Date.now() - t0) : "0:00" })); }
    function place(safe) { var no = nb(safe).concat([safe]), idx = []; for (var i = 0; i < W * H; i++) if (no.indexOf(i) < 0) idx.push(i); shuf(idx).slice(0, M).forEach(function (i) { mine[i] = 1; }); }
    function num(i) { return nb(i).filter(function (j) { return mine[j]; }).length; }
    function reveal(i) { var st = [i]; while (st.length) { var k = st.pop(); if (open[k] || flag[k]) continue; open[k] = 1; var c = cells[k], v = num(k); c.className = "ms-c o"; c.textContent = v || ""; if (v) c.classList.add("v" + v); else nb(k).forEach(function (j) { if (!open[j]) st.push(j); }); } }
    function hit(i, asFlag) { if (over || open[i]) return; used = true;
      if (asFlag) { flag[i] = !flag[i]; cells[i].innerHTML = flag[i] ? FLAG : ""; head(); return; } if (flag[i]) return;
      if (first) { first = false; place(i); t0 = Date.now(); iv = setInterval(head, 500); }
      if (mine[i]) { over = true; clearInterval(iv); cells[i].classList.add("boom"); mine.forEach(function (m, k) { if (m) { cells[k].innerHTML = MINE; cells[k].classList.add("o"); } }); ms.className = "msg ng"; ms.textContent = u.over; FX.end("retry", u.fx_retry, "", fresh); return; }
      reveal(i); FX.at(cells[i], 6);
      if (open.filter(Boolean).length === W * H - M) { over = true; clearInterval(iv); var s = Math.max(1, Math.round((Date.now() - t0) / 1000)), pb = S.b[S.l]; if (!pb || s < pb) { S.b[S.l] = s; set(S); } mine.forEach(function (m, k) { if (m) cells[k].innerHTML = FLAG; }); ms.className = "msg ok"; ms.textContent = u.done + " " + clockTxt(s * 1000); head(); rkb.go(String(S.l), s); FX.judge(s, pb || null, -1, fresh, "⏱"); } }
    var rkb = rkBox("minesweeper"), fb = E("button", { type: "button", className: "ms-f", "aria-pressed": "false", h: FLAG, onclick: function () { fl = !fl; fb.setAttribute("aria-pressed", fl); } });
    put(mode2([[0, u.easy], [1, u.medium], [2, u.hard]], S.l, function (x) { S.l = x; set(S); fresh(); }), E("div", { className: "ms-bar" }, [cnt, fb]), E("div", { className: "ms-w" }, [box]), ms, rkb, E("div", { className: "bs" }, [btn(u.newgame, fresh, "p")])); fresh();
    window.atMsw = { mine: function () { return mine; }, hit: hit };
  };

  G["lights-out"] = function () {
    var S = get() || { l: 0, b: {} }, N = 5, g, mv = 0, done = false, box = E("div", { className: "lo-g" }), ms = E("div", { className: "msg", "aria-live": "polite" }), info = E("div", { className: "wsc" }), cells = [];
    function press(i, a) { [i, i - N, i + N].concat(i % N ? [i - 1] : [], i % N < N - 1 ? [i + 1] : []).forEach(function (k) { if (k >= 0 && k < N * N) a[k] ^= 1; }); }
    function fresh() { g = []; for (var i = 0; i < N * N; i++) g.push(0); var k = [5, 9, 15][S.l]; do { var p = shuf(Array.apply(null, Array(N * N)).map(function (x, i) { return i; })).slice(0, k); p.forEach(function (i) { press(i, g); }); } while (g.indexOf(1) < 0); mv = 0; done = false; ms.textContent = ""; ms.className = "msg"; draw(); }
    for (var i = 0; i < N * N; i++) (function (i) { var b = E("button", { type: "button", className: "lo-c", "aria-label": String(i + 1), onclick: function () { if (done) return; used = true; press(i, g); mv++; draw(); FX.at(b, 6, ["#ffe27a", "#f2c94c"], 24);
      if (g.indexOf(1) < 0) { done = true; var pb = S.b[S.l]; if (!pb || mv < pb) { S.b[S.l] = mv; set(S); } ms.className = "msg ok"; ms.textContent = u.done + " " + u.moves + ": " + mv; rkb.go(String(S.l), mv); FX.judge(mv, pb || null, -1, fresh, u.moves); } } }); cells.push(b); box.appendChild(b); })(i);
    function draw() { cells.forEach(function (b, i) { b.classList.toggle("on", !!g[i]); b.setAttribute("aria-pressed", !!g[i]); }); info.textContent = u.moves + ": " + mv + (S.b[S.l] ? " · " + u.best + ": " + S.b[S.l] : ""); }
    var rkb = rkBox("lights-out");
    put(mode2([[0, u.easy], [1, u.medium], [2, u.hard]], S.l, function (x) { S.l = x; set(S); fresh(); }), box, info, ms, rkb, E("div", { className: "bs" }, [btn(u.newgame, fresh, "p")])); fresh();
    window.atLo = { g: function () { return g; }, press: function (i) { cells[i].click(); } };
  };

  G["make-ten"] = function () {
    var S = get() || { t: 10, b: {} }, v = [], sel1 = -1, sc = 0, run = false, end = 0, iv = 0, btr = null, box = E("div", { className: "mt-g" }), tm = E("div", { className: "big-n ms-t", x: "60" }), ask = E("div", { className: "ask", style: "font-size:20px" }), ms = E("div", { className: "msg", "aria-live": "polite" }), info = E("div", { className: "wsc" }), go = btn(u.start, start, "p big"), cells = [];
    function val() { var T = S.t; return T === 100 ? 5 * (1 + rnd(19)) : 1 + rnd(T - 1); }
    function hasPair() { for (var i = 0; i < v.length; i++) for (var j = i + 1; j < v.length; j++) if (v[i] + v[j] === S.t) return true; return false; }
    function fix() { if (!hasPair()) { var a = rnd(v.length), b; do b = rnd(v.length); while (b === a); v[b] = S.t - v[a]; } }
    function fill() { v = []; for (var i = 0; i < 12; i++) v.push(val()); fix(); draw(); }
    function draw() { cells.forEach(function (b, i) { b.textContent = run ? v[i] : "?"; b.classList.toggle("on", i === sel1); b.disabled = !run; }); ask.textContent = u.pairs_n.replace("%d", S.t); info.textContent = u.score + ": " + sc + " · " + u.best + ": " + (S.b[S.t] || 0); }
    for (var i = 0; i < 12; i++) (function (i) { var b = E("button", { type: "button", className: "mt-c", onclick: function () { tap(i); } }); cells.push(b); box.appendChild(b); })(i);
    function tap(i) { if (!run) return; if (sel1 < 0) { sel1 = i; draw(); return; } if (sel1 === i) { sel1 = -1; draw(); return; } var a = sel1; sel1 = -1;
      if (v[a] + v[i] === S.t) { sc++; FX.at(cells[a], 8); FX.at(cells[i], 10); if (sc % 10 === 0) FX.word(pick(u.fx_ok.split("|")), true); v[a] = val(); v[i] = val(); fix(); draw(); [a, i].forEach(function (k) { cells[k].classList.remove("fx-pop"); void cells[k].offsetWidth; cells[k].classList.add("fx-pop"); }); if (btr) btr(sc); }
      else { [a, i].forEach(function (k) { cells[k].classList.remove("bad"); void cells[k].offsetWidth; cells[k].classList.add("bad"); }); draw(); } }
    function start(et) { if (run) return; run = true; used = true; sc = 0; sel1 = -1; go.disabled = true; ms.textContent = ""; ms.className = "msg"; end = typeof et === "number" ? et : Date.now() + 60000; fill();
      iv = setInterval(function () { var l = Math.max(0, Math.ceil((end - Date.now()) / 1000)); tm.textContent = l; tm.classList.toggle("lw", l <= 10); if (l <= 0) stop(); }, 200); }
    function stop() { if (!run) return; var pb = S.b[S.t]; clearInterval(iv); run = false; go.disabled = false; go.textContent = u.again; if (!pb || sc > pb) { S.b[S.t] = sc; set(S); } draw(); ms.className = "msg ok"; ms.textContent = u.timeup + " " + u.score + ": " + sc; beep(2); if (sc > 0) rkb.go(String(S.t), sc); if (!btr) FX.judge(sc, pb || null, 1, function () { start(); }); }
    var rkb = rkBox("make-ten");
    put(mode2([[10, "10"], [20, "20"], [100, "100"]], S.t, function (x) { if (!run) { S.t = x; set(S); draw(); } }), tm, ask, box, E("div", { className: "bs" }, [go]), ms, info, rkb); v = Array.apply(null, Array(12)).map(function () { return 0; }); draw();
    BTL("make-ten", { mode: function () { return String(S.t); }, setMode: function (m) { S.t = +m; draw(); }, begin: function (r, et) { btr = r; start(et); }, end: function () { if (run) stop(); btr = null; } });
    window.atMt = { v: function () { return v; }, tap: tap, sc: function () { return sc; } };
  };

  G["time-sense"] = function () {
    var S = get() || { b: 0 }, t0 = 0, raf = 0, run = false, big = E("div", { className: "big-n ts-n", x: nf(0, 2) }), ms = E("div", { className: "msg", "aria-live": "polite" }), info = E("div", { className: "wsc" }), go = btn(u.start, toggle, "p big ts-b");
    function f2(x) { return nf(x, 2); }
    function show() { info.textContent = S.b ? u.best + ": ± " + f2(S.b / 1000) : "\u00a0"; }
    function loop() { var t = (Date.now() - t0) / 1000; big.textContent = t < 3 ? f2(t) : "?.??"; big.classList.toggle("hid", t >= 3); raf = requestAnimationFrame(loop); }
    function toggle() { if (!run) { run = true; used = true; t0 = Date.now(); ms.textContent = ""; ms.className = "msg"; go.textContent = u.stop; go.classList.add("on"); loop(); return; }
      run = false; cancelAnimationFrame(raf); var t = Date.now() - t0, e = Math.abs(t - 10000), pb = S.b; big.textContent = f2(t / 1000); big.classList.remove("hid"); go.textContent = u.again; go.classList.remove("on");
      ms.className = "msg " + (e <= 500 ? "ok" : "ng"); ms.textContent = u.off.replace("%s", f2(e / 1000) + " s"); if (!pb || e < pb) { S.b = e; set(S); } show(); rkb.go("10", Math.min(9999, e));
      if (e <= 100) FX.end("best", u.fx_great, "± " + f2(e / 1000) + " s", toggle); else FX.judge(e, pb || null, -1, toggle, "±"); }
    var rkb = rkBox("time-sense");
    put(E("div", { className: "ask", x: u.stop_n.replace("%d", 10), style: "font-size:20px" }), big, E("div", { className: "bs" }, [go]), ms, info, rkb); show();
    R.addEventListener("keydown", function (e) { if (e.key === " " && document.activeElement === document.body) { e.preventDefault(); toggle(); } });
  };

  G["equation-sprint"] = function () {
    var S = get() || { l: 0, b: {} }, run = false, end = 0, iv = 0, q = null, sc = 0, prev = "", btr = null;
    var tm = E("div", { className: "big-n ms-t", x: "60" }), ask = E("div", { className: "ask ms-q eq-q", x: "\u00a0" }), ans = E("input", { type: "text", inputMode: "numeric", className: "ans", autocomplete: "off", "aria-label": "x", disabled: true }), info = E("div", { className: "wsc" }), ms = E("div", { className: "msg", "aria-live": "polite" }), go = btn(u.start, start, "p big");
    function sg(n) { return n < 0 ? " − " + (-n) : " + " + n; } function cx(a) { return a === 1 ? "x" : a + "x"; }
    function mk() { var x, t; do { x = 1 + rnd(S.l ? 12 : 10);
        if (S.l === 0) { var k = rnd(3), a = 2 + rnd(9); t = k === 0 ? "x + " + a + " = " + (x + a) : k === 1 ? "x − " + a + " = " + (x - a) : a + "x = " + a * x; if (k === 1 && x - a < 0) t = "x − " + a + " = −" + (a - x); }
        else if (S.l === 1) { var a2 = 2 + rnd(8), b = 1 + rnd(15) * (rnd(2) ? 1 : -1); t = cx(a2) + sg(b) + " = " + (a2 * x + b).toString().replace("-", "−"); }
        else { var c = 1 + rnd(6), a3 = c + 1 + rnd(5), b3 = rnd(19) - 9, d = (a3 - c) * x + b3; t = cx(a3) + (b3 ? sg(b3) : "") + " = " + cx(c) + (d ? sg(d) : ""); }
      } while (t === prev); prev = t; q = [t, x]; ask.textContent = t; ans.value = ""; }
    function show() { info.textContent = u.score + ": " + sc + " · " + u.best + ": " + (S.b[S.l] || 0); }
    function start(et) { if (run) return; run = true; used = true; sc = 0; ms.textContent = ""; ms.className = "msg"; go.disabled = true; ans.disabled = false; mk(); ans.focus(); end = typeof et === "number" ? et : Date.now() + 60000; show();
      iv = setInterval(function () { var l = Math.max(0, Math.ceil((end - Date.now()) / 1000)); tm.textContent = l; tm.classList.toggle("lw", l <= 10); if (l <= 0) stop(); }, 200); }
    function stop() { if (!run) return; var pb = S.b[S.l]; clearInterval(iv); run = false; ans.disabled = true; go.disabled = false; go.textContent = u.again; ask.textContent = u.timeup; if (!pb || sc > pb) { S.b[S.l] = sc; set(S); } ms.className = "msg ok"; ms.textContent = u.score + ": " + sc; show(); beep(2); if (sc > 0) rkb.go(String(S.l), sc); if (!btr) FX.judge(sc, pb || null, 1, function () { start(); }); }
    ans.oninput = function () { if (!run) return; if (num(ans.value.replace("−", "-")) === q[1]) { sc++; show(); mk(); FX.hit(ask, sc); if (btr) btr(sc); } };
    var rkb = rkBox("equation-sprint");
    put(mode2([[0, "x + 3 = 8"], [1, "2x + 1 = 9"], [2, "3x = x + 4"]], S.l, function (x) { if (!run) { S.l = x; set(S); show(); } }), tm, ask, E("div", { className: "agi" }, [E("b", { x: "x =" }), ans]), E("div", { className: "bs" }, [go]), ms, info, rkb); show();
    BTL("equation-sprint", { mode: function () { return String(S.l); }, setMode: function (m) { S.l = +m; }, begin: function (r, et) { btr = r; start(et); }, end: function () { if (run) stop(); btr = null; } });
    window.atEq = function () { return { q: q, sc: sc }; };
  };

  /* ---- money (slugs in {lang}.json "money"; words in u.m_*: tools/study_tools/text_money.txt): savings, interest, loans and tax ---- */
  var CURC = A.cur || (l2 === "ja" ? "jpy" : "usd"), JA = CURC === "jpy";
  function MON(c, n, d) { try { return new Intl.NumberFormat({ gbp: "en-GB", aud: "en-AU", cad: "en-CA", eur: /^en/.test(LG) ? "de-DE" : LG, brl: "pt-BR", mxn: "es-MX", pln: "pl-PL", try: "tr-TR", krw: "ko-KR", twd: "zh-TW", cny: "zh-CN", idr: "id-ID", vnd: "vi-VN", thb: "th-TH" }[c] || "en-US", { style: "currency", currency: c.toUpperCase(), minimumFractionDigits: d || 0, maximumFractionDigits: d || 0, useGrouping: "always" }).format(n).replace(c === "twd" ? /\$/ : /^\b$/, "NT$"); } catch (e) { return (c === "gbp" ? "£" : "$") + nf(n, d || 0); } }
  function USD(n, d) { return MON("usd", n, d); } function GBP(n, d) { return MON("gbp", n, d); }
  function UT(k) { return u[k + "_" + CURC] || u[k]; }
  function yen(n) { return nf(Math.round(n), 0) + "円"; }
  function man(n) { var a = Math.abs(n); return a >= 1e8 ? nf(n / 1e8, 2) + "億円" : a >= 1e4 ? nf(n / 1e4, a >= 1e6 ? 0 : 1) + "万円" : yen(n); }
  function cx(n) { return JA ? yen(n) : MON(CURC, n, Math.abs(n) < 1e4 && !/^(krw|idr|vnd|twd)$/.test(CURC) ? 2 : 0); }      /* exact (payments) */
  function cb(n) { return JA ? man(n) : MON(CURC, Math.round(n)); }                       /* big amounts */
  function ca(n) { if (JA) return man(n).replace("円", ""); var a = Math.abs(n); if (/^(pln|try|mxn|krw|twd|cny|idr|vnd|thb)$/.test(CURC)) try { return new Intl.NumberFormat({ mxn: "es-MX", pln: "pl-PL", try: "tr-TR", krw: "ko-KR", twd: "zh-TW", cny: "zh-CN", idr: "id-ID", vnd: "vi-VN", thb: "th-TH" }[CURC], { style: "currency", currency: CURC.toUpperCase(), notation: "compact", maximumFractionDigits: 1 }).format(n).replace(CURC === "twd" ? /\$/ : /^\b$/, "NT$"); } catch (e) {} if (CURC === "brl") return "R$ " + (a >= 1e6 ? nf(n / 1e6, 1) + " mi" : a >= 1e3 ? nf(n / 1e3, 0) + " mil" : nf(n, 0)); if (CURC === "eur") return (a >= 1e6 ? nf(n / 1e6, 1) + (l2 === "de" ? " Mio." : " M") : a >= 1e3 ? nf(n / 1e3, 0) + (l2 === "de" ? " Tsd." : l2 === "it" ? " mila" : l2 === "es" ? " mil" : " k") : nf(n, 0)) + " €"; return (CURC === "gbp" ? "£" : "$") + (a >= 1e6 ? nf(n / 1e6, 1) + "M" : a >= 1e3 ? nf(n / 1e3, 0) + "K" : nf(n, 0)); }
  function F(s, o) { return String(s).replace(/\{(\w+)\}/g, function (m, k) { return o[k] !== undefined ? o[k] : m; }); }
  function ym(t) { var y = Math.floor(t / 12), m = t % 12; return ((y ? F(u.m_ymy, { n: y }) : "") + (m ? F(u.m_ymm, { n: m }) : "")).trim(); }
  function abt(x) { return F(u.m_abt, { x: x }); }
  function mf(lab, v, unit, f) { var i = E("input", { type: "text", inputMode: "decimal", value: v, oninput: f }), d = fld(lab, i), pre = unit === "$" || unit === "£" || unit === "R$" || unit === "₺" || unit === "Rp" || unit === "฿"; d.className = "mi" + (pre ? " pre" : ""); d.appendChild(E("span", { className: "mu", x: unit })); return [d, i]; }
  function mnum(i, lo, hi) { var v = num(i.value); return isNaN(v) ? NaN : Math.min(hi, Math.max(lo, v)); }
  function stat(a) { return a.map(function (x) { return '<div class="' + (x[2] ? "m" : "") + '"><b>' + x[1] + "</b>" + x[0] + "</div>"; }).join(""); }
  function mbars(rows, cols, names) {      /* stacked bars: rows = [[label, v1, v2 …]], cols = colours */
    var W = 640, H = 280, L = 84, B = 34, n = rows.length, mx = 0; rows.forEach(function (r) { var s = 0; for (var k = 1; k < r.length; k++) s += r[k]; mx = Math.max(mx, s); }); if (!mx) mx = 1;
    var st = Math.pow(10, Math.floor(Math.log10(mx))), q = [1, 2, 2.5, 5, 10].map(function (x) { return x * st; }).filter(function (x) { return mx / x <= 5; })[0] || st * 10, top = Math.ceil(mx / q) * q, bw = (W - L - 8) / n, h = '<svg viewBox="0 0 ' + W + " " + H + '" class="mch" role="img" aria-label="' + names.join(" · ") + '">';
    for (var t = 0; t <= top + 1e-9; t += q) { var y = H - B - (H - B - 10) * t / top; h += '<line x1="' + L + '" x2="' + W + '" y1="' + y + '" y2="' + y + '" stroke="#e4ece7"/><text x="' + (L - 6) + '" y="' + (y + 4) + '" text-anchor="end">' + ca(t) + "</text>"; }
    rows.forEach(function (r, i) { var y = H - B, x = L + 4 + i * bw; for (var k = 1; k < r.length; k++) { var hh = (H - B - 10) * r[k] / top; y -= hh; if (hh > 0) h += '<rect x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" width="' + Math.max(1, bw - (n > 30 ? 1 : 3)).toFixed(1) + '" height="' + hh.toFixed(1) + '" fill="' + cols[k - 1] + '"/>'; } if (r[0] !== "" && (n <= 12 || i % Math.ceil(n / 10) === Math.ceil(n / 10) - 1 || i === n - 1)) h += '<text x="' + (x + bw / 2).toFixed(1) + '" y="' + (H - 8) + '" text-anchor="middle">' + r[0] + "</text>"; });
    return h + "</svg>" + '<div class="mlg">' + names.map(function (s, k) { return '<span><i style="background:' + cols[k] + '"></i>' + s + "</span>"; }).join("") + "</div>";
  }
  var MC = ["#9cc9ae", "#006633", "#f0a500", "#c2410c"], CUR = JA ? "円" : CURC === "gbp" ? "£" : CURC === "eur" ? "€" : CURC === "brl" ? "R$" : CURC === "pln" ? "zł" : CURC === "try" ? "₺" : { krw: "원", twd: "元", cny: "元", idr: "Rp", vnd: "₫", thb: "฿" }[CURC] || "$";
  function note(t) { return E("p", { className: "mnote", x: t }); }
  function mbar(P, parts) { return '<div class="mbar">' + parts.map(function (x) { return '<i style="width:' + Math.max(0, x[1] / P * 100).toFixed(2) + "%;background:" + x[2] + '"></i>'; }).join("") + '</div><div class="mlg">' + parts.map(function (x) { return '<span><i style="background:' + x[2] + '"></i>' + x[0] + "</span>"; }).join("") + "</div>"; }
  /* 큰 단위 통화의 기본값 배율 */
  var KX = { krw: 1000, twd: 30, cny: 5, idr: 10000, vnd: 20000, thb: 30 }[CURC] || 1;
  function XS(o, ks) { if (KX > 1) ks.forEach(function (k) { o[k] = String(+o[k] * KX); }); return o; }
  G["compound-interest"] = function () {
    var S = get() || (JA ? { p: "100000", m: "10000", r: "5", y: "20" } : XS({ p: "1000", m: "100", r: "7", y: "30" }, ["p", "m"])), o = E("div", { className: "at-n mn", "aria-live": "polite" }), ch = E("div", { className: "mcw" }), ex = E("p", { className: "mex" });
    var a = mf(u.m_cip, S.p, CUR, go), b = mf(u.m_cim, S.m, CUR, go), c = mf(u.m_cir, S.r, "%", go), d = mf(u.m_ciy, S.y, u.m_yr, go);
    function go() {
      S = { p: a[1].value, m: b[1].value, r: c[1].value, y: d[1].value }; set(S);
      var P = mnum(a[1], 0, 1e12), M = mnum(b[1], 0, 1e10), R = mnum(c[1], -50, 100) / 100, Y = Math.round(mnum(d[1], 1, 80));
      if ([P, M, R, Y].some(isNaN)) { o.innerHTML = ""; ch.innerHTML = ""; return; }
      var i = R / 12, v = P, pr = P, rows = [];
      for (var t = 1; t <= Y * 12; t++) { v = (v + M) * (1 + i); pr += M; if (t % 12 === 0) rows.push([F(u.m_yl, { n: t / 12 }), pr, Math.max(0, v - pr)]); }
      var simple = P * (1 + R * Y) + M * (Y * 12) + M * R / 12 * (Y * 12) * (Y * 12 + 1) / 2;
      o.innerHTML = stat([[F(u.m_ciafter, { y: Y }), cb(v), 1], [u.m_cipr, cb(pr)], [u.m_cigain, cb(v - pr)], [u.m_cisimple, cb(simple)]]);
      ch.innerHTML = mbars(rows, MC, [u.m_cil1, u.m_cil2]);
      ex.textContent = R > 0 ? F(u.m_r72, { r: nf(R * 100, 2), n: nf(72 / (R * 100), 1) }) : "";
    }
    put(E("div", { className: "mg" }, [a[0], b[0], c[0], d[0]]), o, ch, ex, note(UT("m_cinote"))); go();
  };
  G["savings-plan"] = function () {
    var S = get() || (JA ? { md: 0, g: "1000000", h: "0", n: "36", m: "30000", r: "0" } : XS({ md: 0, g: "5000", h: "0", n: "24", m: "200", r: "4" }, ["g", "m"])), o = E("div", { className: "at-n mn", "aria-live": "polite" }), ch = E("div", { className: "mcw" });
    var g = mf(u.m_svg, S.g, CUR, go), h = mf(u.m_svh, S.h, CUR, go), n = mf(u.m_svn, S.n, u.m_mo, go), m = mf(u.m_svm, S.m, CUR, go), r = mf(u.m_svr, S.r, "%", go);
    var tb = mode2([[0, u.m_svmd0], [1, u.m_svmd1]], S.md, function (x) { S.md = x; go(); });
    function go() {
      S = { md: S.md, g: g[1].value, h: h[1].value, n: n[1].value, m: m[1].value, r: r[1].value }; set(S); n[0].hidden = !!S.md; m[0].hidden = !S.md;
      var G0 = mnum(g[1], 0, 1e12), H0 = mnum(h[1], 0, 1e12), N = Math.round(mnum(n[1], 1, 1200)), M = mnum(m[1], 0, 1e10), i = mnum(r[1], 0, 50) / 1200, rows = [], v = H0, t;
      if ([G0, H0, i].some(isNaN) || (S.md ? isNaN(M) : isNaN(N))) { o.innerHTML = ch.innerHTML = ""; return; }
      if (H0 >= G0) { o.innerHTML = stat([[u.m_svto, u.m_svdone, 1]]); ch.innerHTML = ""; return; }
      if (!S.md) {
        var f = Math.pow(1 + i, N), pay = i ? (G0 - H0 * f) * i / (f - 1) : (G0 - H0) / N; pay = Math.max(0, JA ? Math.ceil(pay) : Math.ceil(pay * 100) / 100);
        for (t = 1; t <= N; t++) { v = v * (1 + i) + pay; if (t % 12 === 0 || t === N) rows.push([ym(t), H0 + pay * t, Math.max(0, v - H0 - pay * t)]); }
        o.innerHTML = stat([[u.m_svpm, cx(pay), 1], [u.m_svday, abt(cx(pay * 12 / 365))], [u.m_svyr, cb(pay * 12)], [u.m_svint, cb(Math.max(0, v - H0 - pay * N))]]);
      } else {
        if (M <= 0 && i === 0) { o.innerHTML = stat([[u.m_svto, u.m_svnever, 1]]); ch.innerHTML = ""; return; }
        for (t = 1; t <= 1200 && v < G0; t++) { v = v * (1 + i) + M; if (t % 12 === 0) rows.push([F(u.m_yl, { n: t / 12 }), H0 + M * t, Math.max(0, v - H0 - M * t)]); }
        t--; if (v < G0) { o.innerHTML = stat([[u.m_svto, u.m_sv100, 1]]); ch.innerHTML = ""; return; }
        if (t % 12) rows.push(["", H0 + M * t, Math.max(0, v - H0 - M * t)]);
        o.innerHTML = stat([[u.m_svtime, ym(t), 1], [u.m_svmos, t], [u.m_svend, cb(v)]]);
      }
      ch.innerHTML = rows.length > 1 ? mbars(rows.map(function (x) { return [x[0], x[1] - H0, x[2]]; }), MC, [u.m_svl1, u.m_svl2]) : "";
    }
    put(tb, E("div", { className: "mg" }, [g[0], h[0], n[0], m[0], r[0]]), o, ch, note(UT("m_svnote"))); go();
  };
  G["loan-calculator"] = function () {
    var S = get() || (JA ? { a: "3000000", r: "3", y: "5", k: 0 } : XS({ a: "25000", r: "7", y: "5", k: 0 }, ["a"])), o = E("div", { className: "at-n mn", "aria-live": "polite" }), ch = E("div", { className: "mcw" });
    var a = mf(u.m_lna, S.a, CUR, go), r = mf(u.m_lnr, S.r, "%", go), y = mf(u.m_lny, S.y, u.m_yr, go);
    var tb = mode2([[0, u.m_lnk0], [1, u.m_lnk1]], S.k, function (x) { S.k = x; go(); });
    function go() {
      S = { a: a[1].value, r: r[1].value, y: y[1].value, k: S.k }; set(S);
      var A = mnum(a[1], 0, 1e12), i = mnum(r[1], 0, 100) / 1200, n = Math.round(mnum(y[1], 1, 50) * 12), rows = [], bal = A, pi = 0, pp = 0, tot = 0, first = 0, last = 0;
      if ([A, i, n].some(isNaN) || !A) { o.innerHTML = ch.innerHTML = ""; return; }
      var pm = i ? A * i / (1 - Math.pow(1 + i, -n)) : A / n;
      for (var t = 1; t <= n; t++) { var it = bal * i, pr = S.k ? A / n : pm - it, p = pr + it; bal -= pr; pi += it; pp += pr; tot += p; if (t === 1) first = p; last = p; if (t % 12 === 0 || t === n) { rows.push([F(u.m_yth, { n: Math.ceil(t / 12) }), pp, pi]); pi = pp = 0; } }
      o.innerHTML = stat(S.k ? [[u.m_lnfirst, cx(first), 1], [u.m_lnlast, cx(last)], [u.m_lntot, cb(tot)], [u.m_lnint, cb(tot - A)]] : [[u.m_lnpm, cx(pm), 1], [u.m_lntot, cb(tot)], [u.m_lnint, cb(tot - A)]]);
      ch.innerHTML = mbars(rows, [MC[1], MC[3]], [u.m_lnl1, u.m_lnl2]);
    }
    put(tb, E("div", { className: "mg" }, [a[0], r[0], y[0]]), o, ch, note(UT("m_lnnote"))); go();
  };
  G["revolving-payment"] = G["credit-card-payoff"] = function () {
    var S = get() || (JA ? { a: "300000", r: "15", m: "10000" } : CURC === "brl" ? { a: "3000", r: "150", m: "500" } : XS({ a: "5000", r: "22", m: "150" }, ["a", "m"])), o = E("div", { className: "at-n mn", "aria-live": "polite" }), ch = E("div", { className: "mcw" }), w = E("div", { className: "at-res no", hidden: true });
    var a = mf(u.m_rva, S.a, CUR, go), r = mf(u.m_rvr, S.r, "%", go), m = mf(u.m_rvm, S.m, CUR, go);
    function go() {
      S = { a: a[1].value, r: r[1].value, m: m[1].value }; set(S);
      var A = mnum(a[1], 0, 1e10), i = mnum(r[1], 0, 500) / 1200, M = mnum(m[1], 0, 1e10), bal = A, ti = 0, t = 0, rows = [], yi = 0, yp = 0;
      if ([A, i, M].some(isNaN) || !A) { o.innerHTML = ch.innerHTML = ""; w.hidden = true; return; }
      w.hidden = M > A * i; w.innerHTML = "<b>" + u.m_rvnt + "</b><small>" + F(u.m_rvn, { x: cx(A * i) }) + "</small>";
      if (!w.hidden) { o.innerHTML = ch.innerHTML = ""; return; }
      while (bal > .005 && t < 600) { var it = bal * i, p = Math.min(M, bal + it); bal = bal + it - p; ti += it; yi += it; yp += p - it; t++; if (t % 12 === 0 || bal <= .005) { rows.push([F(u.m_yth, { n: Math.ceil(t / 12) }), yp, yi]); yi = yp = 0; } }
      o.innerHTML = stat([[u.m_rvtime, ym(t), 1], [u.m_rvfee, cx(ti)], [u.m_rvtot, cx(A + ti)], [u.m_rvonce, cx(A)]]);
      ch.innerHTML = mbars(rows, [MC[1], MC[3]], [u.m_rvl1, u.m_rvl2]);
    }
    put(E("div", { className: "mg" }, [a[0], r[0], m[0]]), w, o, ch, note(UT("m_rvnote"))); go();
  };
  G["inflation-calculator"] = function () {
    var S = get() || (JA ? { a: "1000000", r: "2", y: "20" } : XS({ a: "100", r: "3", y: "20" }, ["a"])), o = E("div", { className: "at-n mn", "aria-live": "polite" }), tb = E("div", { className: "mtb" });
    var a = mf(u.m_ina, S.a, CUR, go), r = mf(u.m_inr, S.r, "%", go), y = mf(u.m_iny, S.y, u.m_yr, go);
    function go() {
      S = { a: a[1].value, r: r[1].value, y: y[1].value }; set(S);
      var A = mnum(a[1], 0, 1e12), R = mnum(r[1], -20, 50) / 100, Y = Math.round(mnum(y[1], 1, 100));
      if ([A, R, Y].some(isNaN)) { o.innerHTML = tb.innerHTML = ""; return; }
      var f = Math.pow(1 + R, Y), Z = [1, 5, 10, 20, 30].filter(function (x) { return x <= Y; }); if (Z.indexOf(Y) < 0) Z.push(Y);
      o.innerHTML = stat([[F(u.m_inbuy, { y: Y }), cb(A * f), 1], [F(u.m_inval, { a: cb(A), y: Y }), cb(A / f)], [u.m_inpx, F(u.m_inx, { n: nf(f, 2) })]]);
      tb.innerHTML = "<table><tr><th>" + u.m_inth1 + "</th><th>" + u.m_inth2 + "</th><th>" + u.m_inth3 + "</th></tr>" + Z.map(function (x) { var g = Math.pow(1 + R, x); return "<tr><td>" + F(u.m_inrow, { n: x }) + "</td><td>" + cb(A * g) + "</td><td>" + cb(A / g) + "</td></tr>"; }).join("") + "</table>";
    }
    put(E("div", { className: "mg" }, [a[0], r[0], y[0]]), o, tb, note(UT("m_innote"))); go();
  };
  /* 会社員の税・社会保険（令和8年分の所得税、令和9年度分の住民税、令和8年度の保険料率。ボーナスなし・目安） */
  function JP(pay, o) {
    o = o || {}; var r = {}, s = Math.max(0, pay);
    var k = s <= 1800000 ? s * .4 - 100000 : s <= 3600000 ? s * .3 + 80000 : s <= 6600000 ? s * .2 + 440000 : s <= 8500000 ? s * .1 + 1100000 : 1950000;
    k = Math.min(s, Math.max(740000, k)); r.kyu = k; var sh = s - k; r.inc = sh;
    var mo = s / 12, hb = Math.min(mo, 1390000) * 12, pb = Math.min(mo, 650000) * 12;
    r.ken = hb * .0495; r.kai = o.a40 ? hb * .0081 : 0; r.shi = hb * .00115; r.nen = pb * .0915; r.koy = s * .005;
    if (s < 1060000 && !o.ins) r.ken = r.kai = r.shi = r.nen = 0;
    r.sha = r.ken + r.kai + r.shi + r.nen + r.koy;
    var id = (o.ideco || 0) * 12, bi = sh <= 4890000 ? 1040000 : sh <= 6550000 ? 670000 : sh <= 23500000 ? 620000 : sh <= 24000000 ? 480000 : sh <= 24500000 ? 320000 : sh <= 25000000 ? 160000 : 0;
    var sp = o.sp ? (sh <= 9000000 ? [380000, 330000] : sh <= 9500000 ? [260000, 220000] : sh <= 10000000 ? [130000, 110000] : [0, 0]) : [0, 0];
    var dep = [(o.d1 || 0) * 380000 + (o.d2 || 0) * 630000, (o.d1 || 0) * 330000 + (o.d2 || 0) * 450000];
    var ti = Math.max(0, Math.floor((sh - r.sha - id - bi - sp[0] - dep[0]) / 1000) * 1000);
    var B = [[1950000, .05, 0], [3300000, .1, 97500], [6950000, .2, 427500], [9000000, .23, 636000], [18000000, .33, 1536000], [40000000, .4, 2796000], [1 / 0, .45, 4796000]], b = B.filter(function (x) { return ti <= x[0]; })[0];
    r.rate = ti > 0 ? b[1] : 0; r.it = Math.floor((ti * b[1] - b[2]) * 1.021 / 100) * 100; r.ti = ti;
    var ri = Math.max(0, Math.floor((sh - r.sha - id - 430000 - sp[1] - dep[1]) / 1000) * 1000), nd = (o.sp ? 1 : 0) + (o.d1 || 0) + (o.d2 || 0);
    var free = nd ? sh <= 350000 * (1 + nd) + 100000 + 320000 : sh <= 450000, fl = nd ? sh <= 350000 * (1 + nd) + 100000 : sh <= 450000;
    var df = 50000 + (o.sp && sh <= 9000000 ? 50000 : 0) + (o.d1 || 0) * 50000 + (o.d2 || 0) * 180000, ch = ri <= 2000000 ? Math.min(df, ri) * .05 : Math.max(df - (ri - 2000000), 50000) * .05;
    r.rs = free ? 0 : Math.max(0, Math.floor((ri * .1 - (sh <= 25000000 ? ch : 0)) / 100) * 100); r.kin = fl ? 0 : 5000; r.rt = r.rs + r.kin;
    r.take = s - r.sha - r.it - r.rt;
    return r;
  }
  function famUI(S, go) {      /* 年収・年齢・家族の入力（手取り・ふるさと納税・NISA/iDeCo） */
    var p = mf("年収（額面）", S.p, "万円", go), a40 = E("input", { type: "checkbox", checked: !!S.a, onchange: go }), sp = E("input", { type: "checkbox", checked: !!S.s, onchange: go });
    var d1 = sel([[0, "0人"], [1, "1人"], [2, "2人"], [3, "3人"]], S.d1 || 0, go), d2 = sel([[0, "0人"], [1, "1人"], [2, "2人"], [3, "3人"]], S.d2 || 0, go);
    var box = E("div", { className: "mg" }, [p[0], E("label", { className: "mck" }, [a40, document.createTextNode("40〜64歳（介護保険料がかかる）")])]);
    var fam = E("details", { className: "mfam" }, [E("summary", { x: "家族（配偶者・扶養している子）" }), E("label", { className: "mck" }, [sp, document.createTextNode("収入のない配偶者がいる")]), fld("16〜18歳の子", d1), fld("19〜22歳の子", d2)]);
    return { box: box, fam: fam, val: function () { return { p: p[1].value, a: a40.checked, s: sp.checked, d1: +d1.value, d2: +d2.value }; }, pay: function () { return mnum(p[1], 0, 1e6) * 1e4; }, o: function (x) { return Object.assign({ a40: a40.checked, sp: sp.checked, d1: +d1.value, d2: +d2.value }, x || {}); } };
  }
  G["take-home-pay"] = function () {
    var S = get() || { p: "400" }, o = E("div", { className: "at-n mn", "aria-live": "polite" }), br = E("div", { className: "mbr" }), tb = E("div", { className: "mtb" }), F = famUI(S, go);
    function go() {
      S = F.val(); set(S); var P = F.pay(); if (isNaN(P) || !P) { o.innerHTML = br.innerHTML = tb.innerHTML = ""; return; }
      var r = JP(P, F.o()), parts = [["手取り", r.take, MC[1]], ["社会保険料", r.sha, MC[0]], ["所得税", r.it, MC[2]], ["住民税", r.rt, MC[3]]];
      o.innerHTML = stat([["手取り（1年）", man(r.take), 1], ["1か月あたり", "約" + man(r.take / 12)], ["手取りの割合", nf(r.take / P * 100, 1) + "%"]]);
      br.innerHTML = '<div class="mbar">' + parts.map(function (x) { return '<i style="width:' + Math.max(0, x[1] / P * 100).toFixed(2) + "%;background:" + x[2] + '"></i>'; }).join("") + '</div><div class="mlg">' + parts.map(function (x) { return '<span><i style="background:' + x[2] + '"></i>' + x[0] + "</span>"; }).join("") + "</div>";
      tb.innerHTML = "<table>" + [["年収（額面）", P], ["健康保険", r.ken], ["介護保険", r.kai], ["子ども・子育て支援金", r.shi], ["厚生年金", r.nen], ["雇用保険", r.koy], ["所得税（復興特別所得税を含む）", r.it], ["住民税", r.rt], ["手取り", r.take]].filter(function (x) { return x[0] !== "介護保険" || x[1]; }).map(function (x, k, s) { return "<tr" + (k === 0 || k === s.length - 1 ? ' class="mt"' : "") + "><td>" + x[0] + "</td><td>" + (k && k < s.length - 1 ? "−" : "") + yen(x[1]) + "</td></tr>"; }).join("") + "</table>";
    }
    put(F.box, F.fam, o, br, tb, note("会社員・ボーナスなしの目安です。令和8年（2026年）分の所得税、令和9年度分の住民税、協会けんぽの全国平均の保険料率（令和8年度）で計算しています。住んでいる市区町村や会社の健康保険によって変わります。")); go();
  };
  G["furusato-nozei"] = function () {
    var S = get() || { p: "500" }, o = E("div", { className: "at-n mn", "aria-live": "polite" }), tb = E("div", { className: "mtb" }), F = famUI(S, go);
    F.fam.open = true;
    function go() {
      S = F.val(); set(S); var P = F.pay(); if (isNaN(P) || !P) { o.innerHTML = tb.innerHTML = ""; return; }
      var r = JP(P, F.o()), lim = r.rs > 0 ? Math.floor(r.rs * .2 / (.9 - r.rate * 1.021) + 2000) : 0;
      o.innerHTML = stat([["寄付の上限の目安", lim > 2000 ? man(lim) : "ほぼ0円", 1], ["自分で払う金額", "2,000円"], ["戻ってくる税金", lim > 2000 ? "約" + man(lim - 2000) : "−"]]);
      tb.innerHTML = "<table><tr><td>所得税の税率</td><td>" + nf(r.rate * 100) + "%</td></tr><tr><td>住民税（所得割）</td><td>" + yen(r.rs) + "</td></tr></table><p class=\"mex\">上限 ＝ 住民税の所得割 × 20% ÷（90% − 所得税率 × 1.021）＋ 2,000円</p>";
    }
    put(F.box, F.fam, o, tb, note("会社員で、ほかに控除（医療費控除・住宅ローン控除・iDeCoなど）がない場合の目安です。上限を少し下回る金額で寄付すると安心です。")); go();
  };
  G["nisa-ideco"] = function () {
    var S = get() || { p: "500", m: "20000", r: "4", y: "20" }, o1 = E("div", { className: "at-n mn", "aria-live": "polite" }), o2 = E("div", { className: "at-n mn", "aria-live": "polite" }), F = famUI(S, go);
    var m = mf("毎月の積立", S.m, "円", go), r = mf("年利（想定）", S.r, "%", go), y = mf("期間", S.y, "年", go);
    function go() {
      var v0 = F.val(); S = Object.assign(v0, { m: m[1].value, r: r[1].value, y: y[1].value }); set(S);
      var M = mnum(m[1], 0, 1e7), i = mnum(r[1], -50, 50) / 1200, Y = Math.round(mnum(y[1], 1, 60)), P = F.pay();
      if ([M, i, Y, P].some(isNaN)) { o1.innerHTML = o2.innerHTML = ""; return; }
      var v = 0; for (var t = 0; t < Y * 12; t++) v = (v + M) * (1 + i); var gain = Math.max(0, v - M * Y * 12), tax = gain * .20315;
      o1.innerHTML = stat([[Y + "年後のお金", man(v), 1], ["増えたお金", man(gain)], ["NISAで払わずにすむ税金", man(tax), 1]]);
      var a = JP(P, F.o()), b = JP(P, F.o({ ideco: M })), sv = (a.it + a.rt) - (b.it + b.rt);
      o2.innerHTML = stat([["1年で減る税金", man(sv), 1], [Y + "年で", man(sv * Y)], ["所得税の税率", nf(a.rate * 100) + "%"]]);
    }
    put(E("div", { className: "mg" }, [m[0], r[0], y[0]]), E("h3", { className: "mh", x: "NISA：増えたお金に税金がかからない" }), o1, note("普通の口座では、増えたお金に20.315%の税金がかかります。NISAは年間360万円、生涯1,800万円まで非課税です。"), E("h3", { className: "mh", x: "iDeCo：積み立てたお金の分、税金が減る" }), F.box, F.fam, o2, note("iDeCoの掛金は全額が所得から引かれ、所得税と住民税が減ります。原則60歳まで引き出せず、掛金の上限は働き方で変わります。受け取るときに税金がかかる場合があります。")); go();
  };
  G["consumption-tax"] = function () {
    var S = get() || { a: "1000", t: 10, k: 0 }, o = E("div", { className: "at-n mn", "aria-live": "polite" });
    var a = mf("金額", S.a, "円", go), tr = mode2([[10, "10%"], [8, "8%（食品など）"]], S.t, function (x) { S.t = x; go(); }), kd = mode2([[0, "税抜 → 税込"], [1, "税込 → 税抜"]], S.k, function (x) { S.k = x; go(); });
    function go() {
      S = { a: a[1].value, t: S.t, k: S.k }; set(S); var A = mnum(a[1], 0, 1e12), T = S.t / 100; if (isNaN(A)) { o.innerHTML = ""; return; }
      if (!S.k) { var w = Math.floor(A * (1 + T) + 1e-6); o.innerHTML = stat([["税込", yen(w), 1], ["消費税", yen(w - A)]]); }
      else { var x = Math.ceil(A / (1 + T) - 1e-6); o.innerHTML = stat([["税抜", "約" + yen(x), 1], ["消費税", "約" + yen(A - x)]]); }
    }
    put(kd, tr, E("div", { className: "mg" }, [a[0]]), o, note("1円未満は切り捨てて計算しています（お店によって切り上げ・四捨五入の場合もあります）。")); go();
  };


  /* US paycheck and taxes (tax year 2026: IRS standard deduction and brackets, Social Security wage base $184,500, 401(k) limit $24,500). Estimates. */
  var USB = { s: [[12400, .1], [50400, .12], [105700, .22], [201775, .24], [256225, .32], [640600, .35], [1 / 0, .37]], j: [[24800, .1], [100800, .12], [211400, .22], [403550, .24], [512450, .32], [768700, .35], [1 / 0, .37]] }, USD_STD = { s: 16100, j: 32200 };
  function usFed(ti, st) { var t = 0, lo = 0, rate = 0; USB[st].forEach(function (b) { if (ti > lo) { t += (Math.min(ti, b[0]) - lo) * b[1]; rate = b[1]; } lo = b[0]; }); return [Math.max(0, t), ti > 0 ? rate : 0]; }
  function US(pay, o) {
    var r = {}, st = o.st || "s"; r.k401 = Math.min(pay * (o.k || 0) / 100 + (o.extra || 0), 24500);
    r.ss = Math.min(pay, 184500) * .062; r.med = pay * .0145 + Math.max(0, pay - (st === "j" ? 250000 : 200000)) * .009;
    var ti = Math.max(0, pay - r.k401 - USD_STD[st]), f = usFed(ti, st); r.fed = f[0]; r.rate = f[1];
    r.state = Math.max(0, pay - r.k401) * (o.sr || 0) / 100; r.take = pay - r.k401 - r.ss - r.med - r.fed - r.state; return r;
  }
  function usUI(S, go) {
    var p = mf("Yearly salary (before tax)", S.p, "$", go), fs = sel([["s", "Single"], ["j", "Married filing jointly"]], S.st || "s", go), sr = mf("State income tax (rough rate)", S.sr, "%", go);
    return { els: [p[0], fld("Filing status", fs), sr[0]], val: function () { return { p: p[1].value, st: fs.value, sr: sr[1].value }; }, pay: function () { return mnum(p[1], 0, 1e8); }, st: function () { return fs.value; }, sr: function () { return mnum(sr[1], 0, 20) || 0; } };
  }
  G["paycheck-calculator"] = function () {
    var S = get() || { p: "60000", st: "s", sr: "0", k: "5", f: 26 }, o = E("div", { className: "at-n mn", "aria-live": "polite" }), br = E("div", { className: "mbr" }), tb = E("div", { className: "mtb" }), U = usUI(S, go);
    var k = mf("401(k) contribution (% of pay)", S.k, "%", go), fq = sel([[12, "Monthly (12 a year)"], [24, "Twice a month (24)"], [26, "Every two weeks (26)"], [52, "Weekly (52)"]], S.f || 26, go);
    function go() {
      S = Object.assign(U.val(), { k: k[1].value, f: +fq.value }); set(S); var P = U.pay(); if (isNaN(P) || !P) { o.innerHTML = br.innerHTML = tb.innerHTML = ""; return; }
      var r = US(P, { st: U.st(), sr: U.sr(), k: mnum(k[1], 0, 100) || 0 }), n = S.f;
      o.innerHTML = stat([["Take-home pay (year)", cb(r.take), 1], ["Each paycheck", cx(r.take / n)], ["Share you keep", nf(r.take / P * 100, 1) + "%"]]);
      br.innerHTML = mbar(P, [["Take-home", r.take, MC[1]], ["401(k) savings", r.k401, "#5b8def"], ["Social Security + Medicare", r.ss + r.med, MC[0]], ["Federal tax", r.fed, MC[2]], ["State tax", r.state, MC[3]]]);
      tb.innerHTML = "<table>" + [["Salary", P], ["401(k)", r.k401], ["Social Security (6.2%)", r.ss], ["Medicare (1.45%)", r.med], ["Federal income tax", r.fed], ["State income tax", r.state], ["Take-home pay", r.take]].filter(function (x) { return x[1] || x[0] === "Salary"; }).map(function (x, i, a) { return "<tr" + (i === 0 || i === a.length - 1 ? ' class="mt"' : "") + "><td>" + x[0] + "</td><td>" + (i && i < a.length - 1 ? "−" : "") + cb(x[1]) + "</td></tr>"; }).join("") + "<tr><td>Your top federal tax rate</td><td>" + nf(r.rate * 100) + "%</td></tr></table>";
    }
    put(E("div", { className: "mg" }, U.els.concat([k[0], fld("Paid", fq)])), o, br, tb, note("An estimate for an employee with only wages, using the 2026 federal standard deduction and tax brackets. It does not include health insurance, local taxes or credits such as the Child Tax Credit. Some states (for example Texas and Florida) have no income tax.")); go();
  };
  G["retirement-savings"] = function () {
    var S = get() || { p: "60000", st: "s", sr: "0", m: "300", r: "7", y: "30" }, o1 = E("div", { className: "at-n mn", "aria-live": "polite" }), o2 = E("div", { className: "at-n mn", "aria-live": "polite" }), U = usUI(S, go);
    var m = mf("Monthly contribution", S.m, "$", go), r = mf("Annual return (expected)", S.r, "%", go), y = mf("Years", S.y, "years", go);
    function go() {
      S = Object.assign(U.val(), { m: m[1].value, r: r[1].value, y: y[1].value }); set(S);
      var M = mnum(m[1], 0, 1e6), i = mnum(r[1], -50, 50) / 1200, Y = Math.round(mnum(y[1], 1, 60)), P = U.pay();
      if ([M, i, Y, P].some(isNaN)) { o1.innerHTML = o2.innerHTML = ""; return; }
      var v = 0; for (var t = 0; t < Y * 12; t++) v = (v + M) * (1 + i); var gain = Math.max(0, v - M * Y * 12);
      o1.innerHTML = stat([["After " + Y + " years", cb(v), 1], ["Growth", cb(gain)], ["Tax you skip (vs. 15% on gains)", cb(gain * .15), 1]]);
      var a = US(P, { st: U.st(), sr: U.sr() }), b = US(P, { st: U.st(), sr: U.sr(), extra: M * 12 }), sv = (a.fed + a.state) - (b.fed + b.state);
      o2.innerHTML = stat([["Less tax this year", cb(sv), 1], ["Over " + Y + " years", cb(sv * Y)], ["Your top federal rate", nf(a.rate * 100) + "%"]]);
    }
    put(E("div", { className: "mg" }, [m[0], r[0], y[0]]), E("h3", { className: "mh", x: "Roth IRA: no tax on the growth" }), o1, note("In a regular brokerage account, long-term gains are usually taxed at 15% (0% or 20% for some incomes). A Roth IRA is paid with after-tax money; qualified withdrawals after age 59½ are tax-free. The 2026 IRA limit is $7,500 a year."), E("h3", { className: "mh", x: "Traditional 401(k): less tax now" }), E("div", { className: "mg" }, U.els), o2, note("Money you put in a traditional 401(k) is taken out before income tax, so you pay less tax now and pay it when you take the money out in retirement. The 2026 employee limit is $24,500. Many employers add a match.")); go();
  };
  G["sales-tax"] = function () {
    var S = get() || { a: "50", t: "8.25", k: 0 }, o = E("div", { className: "at-n mn", "aria-live": "polite" });
    var a = mf("Price", S.a, "$", go), t = mf("Sales tax rate", S.t, "%", go), kd = mode2([[0, "Before tax → with tax"], [1, "With tax → before tax"]], S.k, function (x) { S.k = x; go(); });
    function go() {
      S = { a: a[1].value, t: t[1].value, k: S.k }; set(S); var A = mnum(a[1], 0, 1e10), T = mnum(t[1], 0, 30) / 100; if (isNaN(A) || isNaN(T)) { o.innerHTML = ""; return; }
      var c = function (x) { return Math.round(x * 100 + 1e-6) / 100; };
      if (!S.k) { var w = c(A * (1 + T)); o.innerHTML = stat([["Total with tax", USD(w, 2), 1], ["Sales tax", USD(w - A, 2)]]); }
      else { var x = c(A / (1 + T)); o.innerHTML = stat([["Price before tax", USD(x, 2), 1], ["Sales tax", USD(A - x, 2)]]); }
    }
    put(kd, E("div", { className: "mg" }, [a[0], t[0]]), o, note("Sales tax is set by each state, county and city, so the rate depends on where you shop. A few states (such as Oregon and Delaware) have no sales tax.")); go();
  };
  G["tip-calculator"] = function () {
    var S = get() || { a: "48.60", t: 18, p: "2" }, o = E("div", { className: "at-n mn", "aria-live": "polite" });
    var a = mf("Bill", S.a, "$", go), p = mf("People", S.p, "", go), c = mf("Custom tip", "", "%", function () { S.t = 0; go(); }), tp = mode2([[15, "15%"], [18, "18%"], [20, "20%"], [25, "25%"]], S.t, function (x) { S.t = x; c[1].value = ""; go(); });
    function go() {
      var cu = mnum(c[1], 0, 100); if (!isNaN(cu) && c[1].value.trim()) S.t = 0; S = { a: a[1].value, t: S.t, p: p[1].value }; set(S);
      var A = mnum(a[1], 0, 1e7), N = Math.max(1, Math.round(mnum(p[1], 1, 100))), T = (S.t || (isNaN(cu) ? 0 : cu)) / 100; if (isNaN(A) || isNaN(N)) { o.innerHTML = ""; return; }
      var tip = Math.round(A * T * 100) / 100, tot = A + tip;
      o.innerHTML = stat([["Each person pays", USD(Math.ceil(tot / N * 100) / 100, 2), 1], ["Tip (" + nf(T * 100, 1) + "%)", USD(tip, 2)], ["Total", USD(tot, 2)]]);
    }
    put(tp, E("div", { className: "mg" }, [a[0], c[0], p[0]]), o, note("In the US, people usually tip 15–20% at a restaurant with table service. Each share is rounded up to the next cent.")); go();
  };

  /* UK (England, Wales and Northern Ireland), tax year 2026/27: Personal Allowance £12,570 (tapered above £100,000), bands 20% / 40% / 45%, employee NI 8% / 2%, student loans. Estimates. */
  var SL = { 0: null, 1: [26900, .09, "Plan 1"], 2: [29385, .09, "Plan 2"], 5: [25000, .09, "Plan 5"], 9: [21000, .06, "Postgraduate"] };
  function ukTax(adj) { var pa = Math.max(0, 12570 - Math.max(0, adj - 100000) / 2), t = Math.max(0, adj - pa); return [.2 * Math.min(t, 37700) + .4 * Math.max(0, Math.min(t, 125140) - 37700) + .45 * Math.max(0, t - 125140), t <= 0 ? 0 : t <= 37700 ? .2 : t <= 125140 ? (adj > 100000 && adj < 125140 ? .6 : .4) : .45, pa]; }
  function UKT(pay, o) {
    var r = {}; r.pen = pay * (o.pen || 0) / 100; var t = ukTax(pay - r.pen); r.tax = t[0]; r.rate = t[1]; r.pa = t[2];
    r.ni = .08 * Math.max(0, Math.min(pay, 50270) - 12570) + .02 * Math.max(0, pay - 50270);
    r.sl = 0; (o.sl || []).forEach(function (k) { var p = SL[k]; if (p) r.sl += Math.floor(Math.max(0, pay - p[0]) * p[1]); });
    r.take = pay - r.pen - r.tax - r.ni - r.sl; return r;
  }
  function slSel(v, f) { return sel([[0, "No student loan"], [1, "Plan 1"], [2, "Plan 2"], [5, "Plan 5"], [9, "Postgraduate loan"]], v || 0, f); }
  G["uk-take-home-pay"] = function () {
    var S = get() || { p: "35000", pen: "5", sl: 0 }, o = E("div", { className: "at-n mn", "aria-live": "polite" }), br = E("div", { className: "mbr" }), tb = E("div", { className: "mtb" });
    var p = mf("Yearly salary (before tax)", S.p, "£", go), pn = mf("Workplace pension (% of salary)", S.pen, "%", go), sl = slSel(S.sl, go);
    function go() {
      S = { p: p[1].value, pen: pn[1].value, sl: +sl.value }; set(S); var P = mnum(p[1], 0, 1e8); if (isNaN(P) || !P) { o.innerHTML = br.innerHTML = tb.innerHTML = ""; return; }
      var r = UKT(P, { pen: mnum(pn[1], 0, 100) || 0, sl: S.sl ? [S.sl] : [] });
      o.innerHTML = stat([["Take-home pay (year)", GBP(Math.round(r.take)), 1], ["Per month", GBP(r.take / 12, 2)], ["Per week", GBP(r.take / 52, 2)]]);
      br.innerHTML = mbar(P, [["Take-home", r.take, MC[1]], ["Pension", r.pen, "#5b8def"], ["Income Tax", r.tax, MC[2]], ["National Insurance", r.ni, MC[0]], ["Student loan", r.sl, MC[3]]].filter(function (x) { return x[1] > 0 || x[0] === "Take-home"; }));
      tb.innerHTML = "<table>" + [["Salary", P], ["Pension", r.pen], ["Income Tax", r.tax], ["National Insurance", r.ni], ["Student loan", r.sl], ["Take-home pay", r.take]].filter(function (x) { return x[1] || x[0] === "Salary" || x[0] === "Income Tax"; }).map(function (x, i, a) { return "<tr" + (i === 0 || i === a.length - 1 ? ' class="mt"' : "") + "><td>" + x[0] + "</td><td>" + (i && i < a.length - 1 ? "−" : "") + GBP(Math.round(x[1])) + "</td></tr>"; }).join("") + "<tr><td>Personal Allowance</td><td>" + GBP(r.pa) + "</td></tr><tr><td>Your top tax rate</td><td>" + nf(r.rate * 100) + "%</td></tr></table>";
    }
    put(E("div", { className: "mg" }, [p[0], pn[0], fld("Student loan", sl)]), o, br, tb, note("An estimate for an employee on a standard tax code (1257L) in England, Wales or Northern Ireland, 2026/27. The pension is taken before Income Tax (net pay arrangement). Scotland has its own Income Tax rates.")); go();
  };
  G["isa-pension-calculator"] = function () {
    var S = get() || { p: "35000", m: "200", r: "6", y: "25" }, o1 = E("div", { className: "at-n mn", "aria-live": "polite" }), o2 = E("div", { className: "at-n mn", "aria-live": "polite" });
    var m = mf("Monthly amount", S.m, "£", go), r = mf("Annual return (expected)", S.r, "%", go), y = mf("Years", S.y, "years", go), p = mf("Yearly salary (for tax relief)", S.p, "£", go);
    function go() {
      S = { m: m[1].value, r: r[1].value, y: y[1].value, p: p[1].value }; set(S);
      var M = mnum(m[1], 0, 1e6), i = mnum(r[1], -50, 50) / 1200, Y = Math.round(mnum(y[1], 1, 60)), P = mnum(p[1], 0, 1e8);
      if ([M, i, Y, P].some(isNaN)) { o1.innerHTML = o2.innerHTML = ""; return; }
      var v = 0; for (var t = 0; t < Y * 12; t++) v = (v + M) * (1 + i); var gain = Math.max(0, v - M * Y * 12), cg = P > 50270 ? .24 : .18;
      o1.innerHTML = stat([["After " + Y + " years", GBP(Math.round(v)), 1], ["Growth", GBP(Math.round(gain))], ["Tax an ISA saves (vs. " + nf(cg * 100) + "% CGT)", GBP(Math.round(gain * cg)), 1]]);
      var rel = M * 12 * ukTax(P)[1];
      o2.innerHTML = stat([["Tax relief each year", GBP(Math.round(rel)), 1], ["Over " + Y + " years", GBP(Math.round(rel * Y))], ["£100 into your pension costs you", GBP(100 - 100 * ukTax(P)[1])]]);
    }
    put(E("div", { className: "mg" }, [m[0], r[0], y[0]]), E("h3", { className: "mh", x: "Stocks and Shares ISA: no tax on growth" }), o1, note("Compared with paying Capital Gains Tax on all the growth outside an ISA (18% or 24%; the first £3,000 of gains a year is tax-free). You can put up to £20,000 a year into ISAs."), E("h3", { className: "mh", x: "Pension: tax relief on what you pay in" }), E("div", { className: "mg" }, [p[0]]), o2, note("Relief at your top Income Tax rate (England, Wales and Northern Ireland). You can usually take 25% tax-free from age 57 (from 2028); the rest is taxed as income. Investments can go down as well as up.")); go();
  };
  G["student-loan-repayment"] = function () {
    var S = get() || { p: "35000", sl: 2 }, o = E("div", { className: "at-n mn", "aria-live": "polite" });
    var p = mf("Yearly salary (before tax)", S.p, "£", go), sl = slSel(S.sl || 2, go);
    function go() {
      S = { p: p[1].value, sl: +sl.value }; set(S); var P = mnum(p[1], 0, 1e8), pl = SL[S.sl]; if (isNaN(P)) { o.innerHTML = ""; return; }
      if (!pl) { o.innerHTML = stat([["Repayment", GBP(0), 1]]); return; }
      var y = Math.max(0, P - pl[0]) * pl[1];
      o.innerHTML = stat([["Per month", GBP(y / 12, 2), 1], ["Per year", GBP(Math.round(y))], ["Per week", GBP(y / 52, 2)], [pl[2] + " threshold", GBP(pl[0])]]);
    }
    put(E("div", { className: "mg" }, [p[0], fld("Loan plan", sl)]), o, note("2026/27 thresholds. You repay " + "9% (6% for a Postgraduate loan) of what you earn above the threshold, taken from your pay. Interest and the amount you owe do not change the monthly repayment.")); go();
  };
  G["stamp-duty-calculator"] = function () {
    var S = get() || { p: "300000", b: 0 }, o = E("div", { className: "at-n mn", "aria-live": "polite" }), tb = E("div", { className: "mtb" });
    var p = mf("Property price", S.p, "£", go), b = sel([[0, "Home mover (main home)"], [1, "First-time buyer"], [2, "Additional property (second home, buy-to-let)"]], S.b || 0, go);
    function go() {
      S = { p: p[1].value, b: +b.value }; set(S); var P = mnum(p[1], 0, 1e10); if (isNaN(P)) { o.innerHTML = tb.innerHTML = ""; return; }
      var B = [[125000, 0], [250000, .02], [925000, .05], [1500000, .1], [1 / 0, .12]], ftb = S.b === 1 && P <= 500000;
      if (ftb) B = [[300000, 0], [500000, .05]];
      var lo = 0, tot = 0, rows = [];
      B.forEach(function (x) { if (P > lo) { var part = Math.min(P, x[0]) - lo, rt = x[1] + (S.b === 2 ? .05 : 0), t = Math.floor(part * rt); tot += t; rows.push([GBP(lo) + " – " + (x[0] === 1 / 0 ? "" : GBP(x[0])), nf(rt * 100) + "%", GBP(t)]); } lo = x[0]; });
      o.innerHTML = stat([["Stamp Duty to pay", GBP(tot), 1], ["Effective rate", P ? nf(tot / P * 100, 2) + "%" : "0%"]].concat(S.b === 1 && !ftb ? [["First-time buyer relief", "Not available over £500,000"]] : []));
      tb.innerHTML = "<table><tr><th>Part of the price</th><th>Rate</th><th>Tax</th></tr>" + rows.map(function (x) { return "<tr><td>" + x.join("</td><td>") + "</td></tr>"; }).join("") + "</table>";
    }
    put(E("div", { className: "mg" }, [p[0], fld("Buyer", b)]), o, tb, note("Stamp Duty Land Tax rates from 1 April 2025, for homes in England and Northern Ireland. Additional properties pay 5% more on every band. Non-UK residents pay a further 2%.")); go();
  };
  G["vat-calculator"] = function () {
    var S = get() || { a: "100", t: 20, k: 0 }, o = E("div", { className: "at-n mn", "aria-live": "polite" });
    var a = mf("Amount", S.a, "£", go), tr = mode2([[20, "20% standard"], [5, "5% reduced"]], S.t, function (x) { S.t = x; go(); }), kd = mode2([[0, "Add VAT"], [1, "Remove VAT"]], S.k, function (x) { S.k = x; go(); });
    function go() {
      S = { a: a[1].value, t: S.t, k: S.k }; set(S); var A = mnum(a[1], 0, 1e12), T = S.t / 100; if (isNaN(A)) { o.innerHTML = ""; return; }
      var c = function (x) { return Math.round(x * 100 + 1e-6) / 100; };
      if (!S.k) { var w = c(A * (1 + T)); o.innerHTML = stat([["Price with VAT", GBP(w, 2), 1], ["VAT", GBP(w - A, 2)]]); }
      else { var x = c(A / (1 + T)); o.innerHTML = stat([["Price without VAT", GBP(x, 2), 1], ["VAT", GBP(A - x, 2)]]); }
    }
    put(kd, tr, E("div", { className: "mg" }, [a[0]]), o, note("Rounded to the nearest penny. Many everyday items, such as most food and children's clothes, have 0% VAT.")); go();
  };

  function AUD(n, d) { return MON("aud", n, d); } function CAD(n, d) { return MON("cad", n, d); }
  function brk(ti, B) { var t = 0, lo = 0, rate = 0; B.forEach(function (b) { if (ti > lo) { t += (Math.min(ti, b[0]) - lo) * b[1]; rate = b[1]; } lo = b[0]; }); return [Math.max(0, t), ti > 0 ? rate : 0]; }
  function rowsT(P, L, f) { return "<table>" + L.filter(function (x, i) { return x[1] || i === 0 || x[2]; }).map(function (x, i, a) { return "<tr" + (i === 0 || i === a.length - 1 ? ' class="mt"' : "") + "><td>" + x[0] + "</td><td>" + (i && i < a.length - 1 ? "−" : "") + f(Math.round(x[1])) + "</td></tr>"; }).join("") + "</table>"; }
  /* Australia, 2026-27: resident rates 0 / 15% / 30% / 37% / 45%, Medicare levy 2% (low-income threshold $28,011), low income tax offset, HELP marginal repayments, super guarantee 12%. Estimates. */
  var AUB = [[18200, 0], [45000, .15], [135000, .3], [190000, .37], [1 / 0, .45]];
  function auHelp(p) { return p <= 69528 ? 0 : p <= 129717 ? (p - 69528) * .15 : p <= 186050 ? 9028.35 + (p - 129717) * .17 : p * .1; }
  function AU(pay, o) {
    var r = {}; r.ss = o.ss || 0; var ti = Math.max(0, pay - r.ss), t = brk(ti, AUB); r.rate = t[1];
    var lito = ti <= 37500 ? 700 : ti <= 45000 ? 700 - (ti - 37500) * .05 : ti <= 66667 ? 325 - (ti - 45000) * .015 : 0;
    r.tax = Math.max(0, t[0] - Math.max(0, lito)); r.med = ti <= 28011 ? 0 : ti <= 35014 ? (ti - 28011) * .1 : ti * .02;
    r.help = o.help ? auHelp(pay) : 0; r.take = pay - r.ss - r.tax - r.med - r.help; r.sup = pay * .12; return r;
  }
  G["au-take-home-pay"] = function () {
    var S = get() || { p: "75000", h: 0 }, o = E("div", { className: "at-n mn", "aria-live": "polite" }), br = E("div", { className: "mbr" }), tb = E("div", { className: "mtb" });
    var p = mf("Yearly salary (before tax, not counting super)", S.p, "$", go), h = E("input", { type: "checkbox", checked: !!S.h, onchange: go });
    function go() {
      S = { p: p[1].value, h: h.checked }; set(S); var P = mnum(p[1], 0, 1e8); if (isNaN(P) || !P) { o.innerHTML = br.innerHTML = tb.innerHTML = ""; return; }
      var r = AU(P, { help: S.h });
      o.innerHTML = stat([["Take-home pay (year)", AUD(Math.round(r.take)), 1], ["Per fortnight", AUD(r.take / 26, 2)], ["Per month", AUD(r.take / 12, 2)], ["Your employer adds to super (12%)", AUD(Math.round(r.sup))]]);
      br.innerHTML = mbar(P, [["Take-home", r.take, MC[1]], ["Income tax", r.tax, MC[2]], ["Medicare levy", r.med, MC[0]], ["HELP repayment", r.help, MC[3]]].filter(function (x) { return x[1] > 0 || x[0] === "Take-home"; }));
      tb.innerHTML = rowsT(P, [["Salary", P], ["Income tax (after the low income tax offset)", r.tax, 1], ["Medicare levy", r.med], ["HELP repayment", r.help], ["Take-home pay", r.take, 1]], AUD) + '<p class="mex">Your top tax rate: ' + nf(r.rate * 100) + "% (plus the 2% Medicare levy)</p>";
    }
    put(E("div", { className: "mg" }, [p[0], E("label", { className: "mck" }, [h, document.createTextNode("I have a HELP (HECS) debt")])]), o, br, tb, note("An estimate for an Australian resident employee in 2026-27 who claims the tax-free threshold. It does not include the Medicare levy surcharge, deductions or other offsets.")); go();
  };
  G["super-calculator"] = function () {
    var S = get() || { p: "75000", b: "20000", x: "0", r: "7", y: "30" }, o1 = E("div", { className: "at-n mn", "aria-live": "polite" }), o2 = E("div", { className: "at-n mn", "aria-live": "polite" });
    var p = mf("Yearly salary", S.p, "$", go), b = mf("Super balance now", S.b, "$", go), x = mf("Extra salary sacrifice (per year)", S.x, "$", go), r = mf("Annual return after fees", S.r, "%", go), y = mf("Years", S.y, "years", go);
    function go() {
      S = { p: p[1].value, b: b[1].value, x: x[1].value, r: r[1].value, y: y[1].value }; set(S);
      var P = mnum(p[1], 0, 1e8), B0 = mnum(b[1], 0, 1e9), X = mnum(x[1], 0, 1e6), i = mnum(r[1], -20, 30) / 1200, Y = Math.round(mnum(y[1], 1, 60));
      if ([P, B0, X, i, Y].some(isNaN)) { o1.innerHTML = o2.innerHTML = ""; return; }
      var inm = (P * .12 + X) * .85 / 12, v = B0, put0 = 0; for (var t = 0; t < Y * 12; t++) { v = (v + inm) * (1 + i); put0 += inm; }
      o1.innerHTML = stat([["Super after " + Y + " years", AUD(Math.round(v)), 1], ["Contributions (after 15% tax)", AUD(Math.round(put0 + B0))], ["Growth", AUD(Math.round(v - put0 - B0))]]);
      var a = AU(P, {}), c = AU(P, { ss: X }), sv = (a.tax + a.med) - (c.tax + c.med) - X * .15;
      o2.innerHTML = X > 0 ? stat([["Tax you save each year", AUD(Math.round(sv)), 1], ["Your take-home goes down by", AUD(Math.round(a.take - c.take))], ["Goes into your super", AUD(Math.round(X * .85))]]) : "";
    }
    put(E("div", { className: "mg" }, [p[0], b[0], x[0], r[0], y[0]]), o1, o2, note("Your employer pays 12% of your salary into super. Contributions from before-tax pay are taxed at 15% in the fund instead of your income tax rate, up to a yearly cap. You can usually take your super from age 60 when you retire.")); go();
  };
  G["help-repayment"] = function () {
    var S = get() || { p: "85000" }, o = E("div", { className: "at-n mn", "aria-live": "polite" });
    var p = mf("Repayment income (per year)", S.p, "$", go);
    function go() {
      S = { p: p[1].value }; set(S); var P = mnum(p[1], 0, 1e8); if (isNaN(P)) { o.innerHTML = ""; return; }
      var y = auHelp(P); o.innerHTML = stat([["Compulsory repayment (year)", AUD(Math.round(y)), 1], ["Per fortnight", AUD(y / 26, 2)], ["Per month", AUD(y / 12, 2)]]);
    }
    put(E("div", { className: "mg" }, [p[0]]), o, note("2026-27 marginal rates: nothing up to $69,528, then 15c for each dollar above it, 17c above $129,717, and 10% of all your income from $186,051. Your employer takes it from your pay with your tax.")); go();
  };
  G["gst-calculator"] = function () {
    var S = get() || { a: "100", k: 0 }, o = E("div", { className: "at-n mn", "aria-live": "polite" });
    var a = mf("Amount", S.a, "$", go), kd = mode2([[0, "Add GST"], [1, "Remove GST"]], S.k, function (x) { S.k = x; go(); });
    function go() {
      S = { a: a[1].value, k: S.k }; set(S); var A = mnum(a[1], 0, 1e12); if (isNaN(A)) { o.innerHTML = ""; return; }
      var c = function (x) { return Math.round(x * 100 + 1e-6) / 100; };
      if (!S.k) { var w = c(A * 1.1); o.innerHTML = stat([["Price with GST", AUD(w, 2), 1], ["GST (10%)", AUD(w - A, 2)]]); }
      else { var x = c(A / 1.1); o.innerHTML = stat([["Price without GST", AUD(x, 2), 1], ["GST (1/11 of the price)", AUD(A - x, 2)]]); }
    }
    put(kd, E("div", { className: "mg" }, [a[0]]), o, note("GST is 10%. Basic food, most health and education services are GST-free. To find the GST in a price that includes it, divide by 11.")); go();
  };
  /* Canada, 2026: federal 14% / 20.5% / 26% / 29% / 33%, CPP 5.95% (YMPE $74,600) and CPP2 4% (to $85,000), EI 1.63% (to $68,900); Ontario, British Columbia and Alberta. Estimates. */
  var CAP = {
    on: { n: "Ontario", b: [[53891, .0505], [107785, .0915], [150000, .1116], [220000, .1216], [1 / 0, .1316]], bpa: 12989, cr: .0505 },
    bc: { n: "British Columbia", b: [[50363, .056], [100728, .077], [115648, .105], [140430, .1229], [190405, .147], [265545, .168], [1 / 0, .205]], bpa: 13216, cr: .056 },
    ab: { n: "Alberta", b: [[61200, .08], [154259, .1], [185111, .12], [246813, .13], [370220, .14], [1 / 0, .15]], bpa: 22769, cr: .08 }
  };
  function onHP(x) { return x <= 2e4 ? 0 : x <= 25e3 ? Math.min(300, (x - 2e4) * .06) : x <= 36e3 ? 300 : x <= 38500 ? Math.min(450, 300 + (x - 36e3) * .06) : x <= 48e3 ? 450 : x <= 48600 ? Math.min(600, 450 + (x - 48e3) * .25) : x <= 72e3 ? 600 : x <= 72600 ? Math.min(750, 600 + (x - 72e3) * .25) : x <= 2e5 ? 750 : x <= 200600 ? Math.min(900, 750 + (x - 2e5) * .25) : 900; }
  function CA(pay, o) {
    var r = {}, pv = CAP[o.pv || "on"]; r.rrsp = o.rrsp || 0;
    var cpp = Math.max(0, Math.min(pay, 74600) - 3500) * .0595, cpp2 = Math.max(0, Math.min(pay, 85000) - 74600) * .04; r.cpp = cpp + cpp2; r.ei = Math.min(pay, 68900) * .0163;
    var base = cpp * 4.95 / 5.95, ti = Math.max(0, pay - r.rrsp - (cpp - base) - cpp2);
    var fb = ti <= 181440 ? 16452 : ti >= 258482 ? 14829 : 16452 - (ti - 181440) / (258482 - 181440) * 1623;
    var f = brk(ti, [[58523, .14], [117045, .205], [181440, .26], [258482, .29], [1 / 0, .33]]); r.fed = Math.max(0, f[0] - .14 * (fb + base + r.ei + Math.min(1501, pay)));
    var p = brk(ti, pv.b), pt = Math.max(0, p[0] - pv.cr * (pv.bpa + base + r.ei));
    if (o.pv === "on" || !o.pv) pt += Math.max(0, pt - 5818) * .2 + Math.max(0, pt - 7446) * .36 + onHP(ti);
    r.prov = pt; r.rate = f[1] + p[1]; r.take = pay - r.rrsp - r.cpp - r.ei - r.fed - r.prov; return r;
  }
  function pvSel(v, f) { return sel([["on", "Ontario"], ["bc", "British Columbia"], ["ab", "Alberta"]], v || "on", f); }
  G["ca-take-home-pay"] = function () {
    var S = get() || { p: "70000", pv: "on" }, o = E("div", { className: "at-n mn", "aria-live": "polite" }), br = E("div", { className: "mbr" }), tb = E("div", { className: "mtb" });
    var p = mf("Yearly salary (before tax)", S.p, "$", go), pv = pvSel(S.pv, go);
    function go() {
      S = { p: p[1].value, pv: pv.value }; set(S); var P = mnum(p[1], 0, 1e8); if (isNaN(P) || !P) { o.innerHTML = br.innerHTML = tb.innerHTML = ""; return; }
      var r = CA(P, { pv: S.pv });
      o.innerHTML = stat([["Take-home pay (year)", CAD(Math.round(r.take)), 1], ["Every two weeks", CAD(r.take / 26, 2)], ["Per month", CAD(r.take / 12, 2)]]);
      br.innerHTML = mbar(P, [["Take-home", r.take, MC[1]], ["Federal tax", r.fed, MC[2]], ["Provincial tax", r.prov, MC[3]], ["CPP + EI", r.cpp + r.ei, MC[0]]]);
      tb.innerHTML = rowsT(P, [["Salary", P], ["CPP", r.cpp], ["EI", r.ei], ["Federal income tax", r.fed, 1], [CAP[S.pv].n + " income tax" + (S.pv === "on" ? " (with surtax and health premium)" : ""), r.prov, 1], ["Take-home pay", r.take, 1]], CAD) + '<p class="mex">Your combined top tax rate: ' + nf(r.rate * 100, 2) + "%</p>";
    }
    put(E("div", { className: "mg" }, [p[0], fld("Province", pv)]), o, br, tb, note("An estimate for an employee in 2026 with only the basic personal amount and the Canada employment amount. It does not include other credits, Ontario's low-income tax reduction or B.C.'s tax reduction credit.")); go();
  };
  G["tfsa-rrsp-calculator"] = function () {
    var S = get() || { p: "70000", pv: "on", m: "300", r: "6", y: "25" }, o1 = E("div", { className: "at-n mn", "aria-live": "polite" }), o2 = E("div", { className: "at-n mn", "aria-live": "polite" });
    var m = mf("Monthly amount", S.m, "$", go), r = mf("Annual return (expected)", S.r, "%", go), y = mf("Years", S.y, "years", go), p = mf("Yearly salary (for the RRSP refund)", S.p, "$", go), pv = pvSel(S.pv, go);
    function go() {
      S = { m: m[1].value, r: r[1].value, y: y[1].value, p: p[1].value, pv: pv.value }; set(S);
      var M = mnum(m[1], 0, 1e6), i = mnum(r[1], -50, 50) / 1200, Y = Math.round(mnum(y[1], 1, 60)), P = mnum(p[1], 0, 1e8);
      if ([M, i, Y, P].some(isNaN)) { o1.innerHTML = o2.innerHTML = ""; return; }
      var v = 0; for (var t = 0; t < Y * 12; t++) v = (v + M) * (1 + i); var gain = Math.max(0, v - M * Y * 12), a = CA(P, { pv: S.pv }), cg = a.rate / 2;
      o1.innerHTML = stat([["After " + Y + " years", CAD(Math.round(v)), 1], ["Growth", CAD(Math.round(gain))], ["Tax a TFSA saves (gains taxed at " + nf(cg * 100, 1) + "%)", CAD(Math.round(gain * cg)), 1]]);
      var b = CA(P, { pv: S.pv, rrsp: M * 12 }), sv = (a.fed + a.prov) - (b.fed + b.prov);
      o2.innerHTML = stat([["RRSP tax refund each year", CAD(Math.round(sv)), 1], ["Over " + Y + " years", CAD(Math.round(sv * Y))]]);
    }
    put(E("div", { className: "mg" }, [m[0], r[0], y[0]]), E("h3", { className: "mh", x: "TFSA: no tax on growth" }), o1, note("Outside a TFSA, half of a capital gain is taxed at your income tax rate. The 2026 TFSA limit is $7,000 a year, and unused room carries forward."), E("h3", { className: "mh", x: "RRSP: a tax refund now" }), E("div", { className: "mg" }, [p[0], fld("Province", pv)]), o2, note("RRSP contributions are deducted from your income, so you pay less tax now; withdrawals are taxed later. You can contribute 18% of last year's earned income, up to $33,810 for 2026. Investments can go down as well as up.")); go();
  };
  G["gst-hst-calculator"] = function () {
    var R = [["on", "Ontario (HST 13%)", [13]], ["bc", "British Columbia (GST 5% + PST 7%)", [5, 7]], ["ab", "Alberta (GST 5%)", [5]], ["qc", "Quebec (GST 5% + QST 9.975%)", [5, 9.975]], ["ns", "Nova Scotia (HST 14%)", [14]], ["nb", "New Brunswick, Newfoundland and Labrador, P.E.I. (HST 15%)", [15]], ["mb", "Manitoba (GST 5% + RST 7%)", [5, 7]], ["sk", "Saskatchewan (GST 5% + PST 6%)", [5, 6]], ["t", "Yukon, N.W.T., Nunavut (GST 5%)", [5]]];
    var S = get() || { a: "100", pv: "on", k: 0 }, o = E("div", { className: "at-n mn", "aria-live": "polite" });
    var a = mf("Amount", S.a, "$", go), pv = sel(R.map(function (x) { return [x[0], x[1]]; }), S.pv || "on", go), kd = mode2([[0, "Add tax"], [1, "Remove tax"]], S.k, function (x) { S.k = x; go(); });
    function go() {
      S = { a: a[1].value, pv: pv.value, k: S.k }; set(S); var A = mnum(a[1], 0, 1e12); if (isNaN(A)) { o.innerHTML = ""; return; }
      var rt = R.filter(function (x) { return x[0] === S.pv; })[0][2], T = rt.reduce(function (s, x) { return s + x; }, 0) / 100, c = function (x) { return Math.round(x * 100 + 1e-6) / 100; };
      var pre = S.k ? c(A / (1 + T)) : A, parts = rt.map(function (x) { return c(pre * x / 100); }), tot = S.k ? A : c(pre + parts.reduce(function (s, x) { return s + x; }, 0));
      o.innerHTML = stat([[S.k ? "Price before tax" : "Total with tax", CAD(S.k ? pre : tot, 2), 1]].concat(rt.length > 1 ? [["GST (5%)", CAD(parts[0], 2)], [rt[1] === 9.975 ? "QST (9.975%)" : "Provincial sales tax (" + rt[1] + "%)", CAD(parts[1], 2)]] : [[rt[0] > 5 ? "HST (" + rt[0] + "%)" : "GST (5%)", CAD(tot - pre, 2)]]));
    }
    put(kd, E("div", { className: "mg" }, [a[0], fld("Province or territory", pv)]), o, note("Sales tax depends on the province where you buy. Basic groceries are zero-rated, and some items are exempt from the provincial part.")); go();
  };

  /* Deutschland 2026: Einkommensteuertarif § 32a EStG (Grundfreibetrag 12.348 €), Soli ab 20.350 € Steuer, Sozialversicherung (RV 9,3 %, AV 1,3 %, KV 7,3 % + Ø-Zusatzbeitrag 1,45 %, PV 1,8 % + 0,6 % kinderlos; BBG 8.450 € / 5.812,50 € im Monat). Schätzung. */
  function EUR(n, d) { return MON("eur", n, d); }
  function deESt(x) { x = Math.floor(x); var y; if (x <= 12348) return 0; if (x <= 17799) { y = (x - 12348) / 1e4; return Math.floor((914.51 * y + 1400) * y); } if (x <= 69878) { y = (x - 17799) / 1e4; return Math.floor((173.10 * y + 2397) * y + 1034.87); } if (x <= 277825) return Math.floor(.42 * x - 11135.63); return Math.floor(.45 * x - 19470.38); }
  function DE(pay, o) {
    var r = {}, rv = Math.min(pay, 8450 * 12), kv = Math.min(pay, 5812.5 * 12);
    r.rv = rv * .093; r.av = rv * .013; r.kv = kv * (.073 + .0145); r.pv = kv * (.018 + (o.kl ? .006 : 0)); r.sv = r.rv + r.av + r.kv + r.pv;
    var zve = Math.max(0, pay - 1230 - 36 - r.rv - r.kv * .96 - r.pv - (o.bav || 0)); r.zve = zve;
    r.est = deESt(zve); r.soli = r.est > 20350 ? Math.min(r.est * .055, (r.est - 20350) * .119) : 0; r.kist = o.ki ? r.est * o.ki : 0;
    r.rate = (deESt(zve + 100) - deESt(zve)) / 100; r.take = pay - r.sv - r.est - r.soli - r.kist; return r;
  }
  G["brutto-netto-rechner"] = function () {
    var S = get() || { p: "4000", kl: 1, ki: 0 }, o = E("div", { className: "at-n mn", "aria-live": "polite" }), br = E("div", { className: "mbr" }), tb = E("div", { className: "mtb" });
    var p = mf("Bruttogehalt im Monat", S.p, "€", go), kl = E("input", { type: "checkbox", checked: !!S.kl, onchange: go }), ki = sel([[0, "keine Kirchensteuer"], [.09, "Kirchensteuer 9 %"], [.08, "Kirchensteuer 8 % (Bayern, Baden-Württemberg)"]], S.ki || 0, go);
    function go() {
      S = { p: p[1].value, kl: kl.checked, ki: +ki.value }; set(S); var M = mnum(p[1], 0, 1e7); if (isNaN(M) || !M) { o.innerHTML = br.innerHTML = tb.innerHTML = ""; return; }
      var P = M * 12, r = DE(P, { kl: S.kl, ki: S.ki }), f = function (x) { return EUR(x / 12, 2); };
      o.innerHTML = stat([["Netto im Monat", EUR(r.take / 12, 2), 1], ["Netto im Jahr", EUR(Math.round(r.take))], ["Anteil netto", nf(r.take / P * 100, 1) + " %"]]);
      br.innerHTML = mbar(P, [["Netto", r.take, MC[1]], ["Sozialversicherung", r.sv, MC[0]], ["Lohnsteuer", r.est, MC[2]], ["Soli und Kirchensteuer", r.soli + r.kist, MC[3]]].filter(function (x) { return x[1] > 0 || x[0] === "Netto"; }));
      tb.innerHTML = "<table>" + [["Brutto", P], ["Rentenversicherung", r.rv], ["Arbeitslosenversicherung", r.av], ["Krankenversicherung", r.kv], ["Pflegeversicherung", r.pv], ["Lohnsteuer", r.est], ["Solidaritätszuschlag", r.soli], ["Kirchensteuer", r.kist], ["Netto", r.take]].filter(function (x, i) { return x[1] || i === 0 || x[0] === "Lohnsteuer"; }).map(function (x, i, a) { return "<tr" + (i === 0 || i === a.length - 1 ? ' class="mt"' : "") + "><td>" + x[0] + "</td><td>" + (i && i < a.length - 1 ? "−" : "") + f(x[1]) + "</td></tr>"; }).join("") + "</table><p class=\"mex\">Grenzsteuersatz: " + nf(r.rate * 100, 1) + " %</p>";
    }
    put(E("div", { className: "mg" }, [p[0], fld("Kirchensteuer", ki), E("label", { className: "mck" }, [kl, document.createTextNode("Kinderlos und 23 Jahre oder älter")])]), o, br, tb, note("Schätzung für Steuerklasse I (ledig) im Jahr 2026, gesetzlich krankenversichert mit durchschnittlichem Zusatzbeitrag (2,9 %), ohne Freibeträge. Beträge pro Monat.")); go();
  };
  G["etf-sparplan-rechner"] = function () {
    var S = get() || { m: "100", r: "6", y: "25", s: "0" }, o = E("div", { className: "at-n mn", "aria-live": "polite" }), ch = E("div", { className: "mcw" });
    var m = mf("Monatliche Sparrate", S.m, "€", go), r = mf("Rendite pro Jahr (erwartet)", S.r, "%", go), y = mf("Anlagedauer", S.y, "Jahre", go), s = mf("Startbetrag", S.s, "€", go);
    function go() {
      S = { m: m[1].value, r: r[1].value, y: y[1].value, s: s[1].value }; set(S);
      var M = mnum(m[1], 0, 1e6), i = mnum(r[1], -50, 50) / 1200, Y = Math.round(mnum(y[1], 1, 60)), P0 = mnum(s[1], 0, 1e9);
      if ([M, i, Y, P0].some(isNaN)) { o.innerHTML = ch.innerHTML = ""; return; }
      var v = P0, pr = P0, rows = []; for (var t = 1; t <= Y * 12; t++) { v = (v + M) * (1 + i); pr += M; if (t % 12 === 0) rows.push([String(t / 12), pr, Math.max(0, v - pr)]); }
      var g = Math.max(0, v - pr), tax = Math.max(0, g * .7 - 1000) * .26375;
      o.innerHTML = stat([["Depot nach " + Y + " Jahren", EUR(Math.round(v)), 1], ["Eingezahlt", EUR(Math.round(pr))], ["Gewinn", EUR(Math.round(g))], ["Steuer beim Verkauf", EUR(Math.round(tax))], ["Nach Steuern", EUR(Math.round(v - tax)), 1]]);
      ch.innerHTML = mbars(rows, MC, ["Eingezahlt", "Gewinn"]);
    }
    put(E("div", { className: "mg" }, [m[0], r[0], y[0], s[0]]), o, ch, note("Steuer bei Verkauf auf einmal: 30 % Teilfreistellung für Aktien-ETFs, Sparerpauschbetrag 1.000 €, Abgeltungsteuer 25 % plus Soli (26,375 %), ohne Kirchensteuer und Vorabpauschale. Kurse können auch fallen.")); go();
  };
  G["mehrwertsteuer-rechner"] = function () {
    var S = get() || { a: "100", t: 19, k: 0 }, o = E("div", { className: "at-n mn", "aria-live": "polite" });
    var a = mf("Betrag", S.a, "€", go), tr = mode2([[19, "19 %"], [7, "7 % (ermäßigt)"]], S.t, function (x) { S.t = x; go(); }), kd = mode2([[0, "Netto → Brutto"], [1, "Brutto → Netto"]], S.k, function (x) { S.k = x; go(); });
    function go() {
      S = { a: a[1].value, t: S.t, k: S.k }; set(S); var A = mnum(a[1], 0, 1e12), T = S.t / 100; if (isNaN(A)) { o.innerHTML = ""; return; }
      var c = function (x) { return Math.round(x * 100 + 1e-6) / 100; };
      if (!S.k) { var w = c(A * (1 + T)); o.innerHTML = stat([["Bruttobetrag", EUR(w, 2), 1], ["Mehrwertsteuer", EUR(w - A, 2)]]); }
      else { var x = c(A / (1 + T)); o.innerHTML = stat([["Nettobetrag", EUR(x, 2), 1], ["Mehrwertsteuer", EUR(A - x, 2)]]); }
    }
    put(kd, tr, E("div", { className: "mg" }, [a[0]]), o, note("Der ermäßigte Satz von 7 % gilt zum Beispiel für die meisten Lebensmittel, Bücher und seit 2026 für Speisen im Restaurant (ohne Getränke).")); go();
  };

  /* France : barème 2026 de l'impôt sur le revenu (0 / 11 / 30 / 41 / 45 %, seuils 11 600 / 29 579 / 84 577 / 181 917 €), quotient familial plafonné, décote ; cotisations salariales estimées (environ 22 % non-cadre, 25 % cadre). Estimation. */
  var FRB = [[11600, 0], [29579, .11], [84577, .3], [181917, .41], [1 / 0, .45]];
  function frParts(c, k) { var p = c ? 2 : 1; for (var i = 1; i <= k; i++) p += i <= 2 ? .5 : 1; if (!c && k) p += .5; return p; }
  function frIR(ri, c, k) {
    var p = frParts(c, k), b = c ? 2 : 1, t = brk(ri / p, FRB)[0] * p, t0 = brk(ri / b, FRB)[0] * b, cap = (p - b) * 2 * 1807;
    if (t0 - t > cap) t = t0 - cap;
    var s = c ? 1496 : 905; if (t < s / .4525) t = Math.max(0, t - (s - .4525 * t));
    return [Math.round(t), brk(ri / p, FRB)[1], p];
  }
  G["salaire-brut-net"] = function () {
    var S = get() || { p: "2800", ca: 0, c: 0, k: 0 }, o = E("div", { className: "at-n mn", "aria-live": "polite" }), br = E("div", { className: "mbr" }), tb = E("div", { className: "mtb" });
    var p = mf("Salaire brut par mois", S.p, "€", go), ca = sel([[0, "Non-cadre (environ 22 %)"], [1, "Cadre (environ 25 %)"]], S.ca || 0, go), c = sel([[0, "Célibataire"], [1, "Marié(e) ou pacsé(e), un seul revenu"]], S.c || 0, go), k = sel([[0, "0"], [1, "1"], [2, "2"], [3, "3"], [4, "4"]], S.k || 0, go);
    function go() {
      S = { p: p[1].value, ca: +ca.value, c: +c.value, k: +k.value }; set(S); var M = mnum(p[1], 0, 1e7); if (isNaN(M) || !M) { o.innerHTML = br.innerHTML = tb.innerHTML = ""; return; }
      var B = M * 12, cot = B * (S.ca ? .25 : .22), net = B - cot, imp = net + B * .9825 * .029, ab = Math.min(14426, Math.max(509, imp * .1)), ir = frIR(Math.max(0, imp - ab), S.c, S.k), take = net - ir[0];
      o.innerHTML = stat([["Net après impôt par mois", EUR(take / 12, 2), 1], ["Net avant impôt par mois", EUR(net / 12, 2)], ["Impôt prélevé à la source", EUR(ir[0] / 12, 2) + " / mois"], ["Taux moyen", nf(ir[0] / imp * 100, 1) + " %"]]);
      br.innerHTML = mbar(B, [["Net après impôt", take, MC[1]], ["Cotisations sociales", cot, MC[0]], ["Impôt sur le revenu", ir[0], MC[2]]].filter(function (x) { return x[1] > 0 || x[0] === "Net après impôt"; }));
      tb.innerHTML = "<table>" + [["Salaire brut", B], ["Cotisations sociales", cot], ["Salaire net", net], ["Impôt sur le revenu", ir[0]], ["Net après impôt", take]].map(function (x, i) { return "<tr" + (i === 0 || i === 4 ? ' class="mt"' : "") + "><td>" + x[0] + "</td><td>" + (i === 1 || i === 3 ? "−" : "") + EUR(Math.round(x[1])) + "</td></tr>"; }).join("") + "<tr><td>Parts de quotient familial</td><td>" + nf(ir[2], 1) + "</td></tr><tr><td>Tranche marginale</td><td>" + nf(ir[1] * 100) + " %</td></tr></table>";
    }
    put(E("div", { className: "mg" }, [p[0], fld("Statut", ca), fld("Situation", c), fld("Enfants à charge", k)]), o, br, tb, note("Estimation sur un an avec le barème 2026, l'abattement de 10 % pour frais professionnels et le quotient familial. Les cotisations réelles dépendent de l'entreprise, de la mutuelle et du temps de travail.")); go();
  };
  G["impot-sur-le-revenu"] = function () {
    var S = get() || { r: "30000", c: 0, k: 0 }, o = E("div", { className: "at-n mn", "aria-live": "polite" }), tb = E("div", { className: "mtb" });
    var r = mf("Revenu net imposable du foyer (par an)", S.r, "€", go), c = sel([[0, "Célibataire, divorcé(e) ou veuf(ve)"], [1, "Marié(e) ou pacsé(e)"]], S.c || 0, go), k = sel([[0, "0"], [1, "1"], [2, "2"], [3, "3"], [4, "4"]], S.k || 0, go);
    function go() {
      S = { r: r[1].value, c: +c.value, k: +k.value }; set(S); var R = mnum(r[1], 0, 1e9); if (isNaN(R)) { o.innerHTML = tb.innerHTML = ""; return; }
      var ir = frIR(R, S.c, S.k), q = R / ir[2], lo = 0;
      o.innerHTML = stat([["Impôt sur le revenu", EUR(ir[0]), 1], ["Par mois", EUR(ir[0] / 12, 2)], ["Taux moyen", nf(R ? ir[0] / R * 100 : 0, 1) + " %"], ["Tranche marginale", nf(ir[1] * 100) + " %"]]);
      tb.innerHTML = "<table><tr><th>Tranche (par part)</th><th>Taux</th><th>Impôt</th></tr>" + FRB.map(function (b) { var part = Math.max(0, Math.min(q, b[0]) - lo), row = "<tr><td>" + EUR(lo) + (b[0] === 1 / 0 ? " et plus" : " – " + EUR(b[0])) + "</td><td>" + nf(b[1] * 100) + " %</td><td>" + EUR(Math.round(part * b[1] * ir[2])) + "</td></tr>"; lo = b[0]; return row; }).join("") + "</table><p class=\"mex\">" + nf(ir[2], 1) + " part(s) de quotient familial · revenu par part : " + EUR(Math.round(q)) + "</p>";
    }
    put(E("div", { className: "mg" }, [r[0], fld("Situation", c), fld("Enfants à charge", k)]), o, tb, note("Barème 2026 (revenus 2025) avec le plafonnement du quotient familial et la décote. Le tableau montre le calcul avant plafonnement et décote. Les réductions et crédits d'impôt ne sont pas comptés.")); go();
  };
  G["calcul-tva"] = function () {
    var S = get() || { a: "100", t: 20, k: 0 }, o = E("div", { className: "at-n mn", "aria-live": "polite" });
    var a = mf("Montant", S.a, "€", go), tr = mode2([[20, "20 %"], [10, "10 %"], [5.5, "5,5 %"], [2.1, "2,1 %"]], S.t, function (x) { S.t = x; go(); }), kd = mode2([[0, "HT → TTC"], [1, "TTC → HT"]], S.k, function (x) { S.k = x; go(); });
    function go() {
      S = { a: a[1].value, t: S.t, k: S.k }; set(S); var A = mnum(a[1], 0, 1e12), T = S.t / 100; if (isNaN(A)) { o.innerHTML = ""; return; }
      var c = function (x) { return Math.round(x * 100 + 1e-6) / 100; };
      if (!S.k) { var w = c(A * (1 + T)); o.innerHTML = stat([["Prix TTC", EUR(w, 2), 1], ["TVA", EUR(w - A, 2)]]); }
      else { var x = c(A / (1 + T)); o.innerHTML = stat([["Prix HT", EUR(x, 2), 1], ["TVA", EUR(A - x, 2)]]); }
    }
    put(kd, tr, E("div", { className: "mg" }, [a[0]]), o, note("20 % : taux normal. 10 % : restauration, transports. 5,5 % : alimentation, livres. 2,1 % : médicaments remboursables, presse.")); go();
  };

  /* Italia 2026: IRPEF 23 % / 33 % / 43 % (28.000 / 50.000 €), detrazioni lavoro dipendente, taglio del cuneo fiscale, trattamento integrativo, contributi INPS 9,19 %, addizionali regionali e comunali (aliquota indicativa). Stima. */
  function itNet(ral, ad) {
    var r = {}; r.inps = Math.min(ral, 56224) * .0919 + Math.max(0, ral - 56224) * .0949; var R = ral - r.inps; r.imp = R;
    var lorda = brk(R, [[28000, .23], [50000, .33], [1 / 0, .43]]); r.rate = lorda[1];
    var d = R <= 15000 ? 1955 : R <= 28000 ? 1910 + 1190 * (28000 - R) / 13000 : R <= 50000 ? 1910 * (50000 - R) / 22000 : 0; if (R > 25000 && R <= 35000) d += 65;
    var cu = R <= 20000 ? 0 : R <= 32000 ? 1000 : R <= 40000 ? 1000 * (40000 - R) / 8000 : 0;
    var bonus = ral <= 8500 ? ral * .071 : ral <= 15000 ? ral * .053 : ral <= 20000 ? ral * .048 : 0;
    var irpef = Math.max(0, lorda[0] - d - cu);
    var ti = R <= 15000 && lorda[0] > d - 75 ? 1200 : 0;
    r.irpef = irpef; r.add = R * (ad || 0) / 100; r.bonus = bonus + ti; r.net = ral - r.inps - r.irpef - r.add + r.bonus; return r;
  }
  G["stipendio-netto"] = function () {
    var S = get() || { p: "30000", m: 13, ad: "2" }, o = E("div", { className: "at-n mn", "aria-live": "polite" }), br = E("div", { className: "mbr" }), tb = E("div", { className: "mtb" });
    var p = mf("RAL (retribuzione annua lorda)", S.p, "€", go), ad = mf("Addizionali regionale e comunale (circa)", S.ad, "%", go), m = sel([[12, "12 mensilità"], [13, "13 mensilità"], [14, "14 mensilità"]], S.m || 13, go);
    function go() {
      S = { p: p[1].value, ad: ad[1].value, m: +m.value }; set(S); var P = mnum(p[1], 0, 1e8); if (isNaN(P) || !P) { o.innerHTML = br.innerHTML = tb.innerHTML = ""; return; }
      var r = itNet(P, mnum(ad[1], 0, 5) || 0);
      o.innerHTML = stat([["Netto al mese", EUR(r.net / S.m, 2), 1], ["Netto all'anno", EUR(Math.round(r.net))], ["Quota netta", nf(r.net / P * 100, 1) + " %"]]);
      br.innerHTML = mbar(P, [["Netto", r.net - r.bonus, MC[1]], ["Contributi INPS", r.inps, MC[0]], ["IRPEF", r.irpef, MC[2]], ["Addizionali", r.add, MC[3]]].filter(function (x) { return x[1] > 0 || x[0] === "Netto"; }));
      tb.innerHTML = "<table>" + [["RAL", P, 0], ["Contributi INPS", r.inps, -1], ["IRPEF netta", r.irpef, -1], ["Addizionali", r.add, -1], ["Bonus e trattamento integrativo", r.bonus, 1], ["Netto all'anno", r.net, 0]].filter(function (x, i) { return x[1] || i === 0 || x[0] === "IRPEF netta"; }).map(function (x, i, a) { return "<tr" + (i === 0 || i === a.length - 1 ? ' class="mt"' : "") + "><td>" + x[0] + "</td><td>" + (x[2] < 0 ? "−" : x[2] > 0 ? "+" : "") + EUR(Math.round(x[1])) + "</td></tr>"; }).join("") + "</table><p class=\"mex\">Aliquota marginale IRPEF: " + nf(r.rate * 100) + " %</p>";
    }
    put(E("div", { className: "mg" }, [p[0], fld("Mensilità", m), ad[0]]), o, br, tb, note("Stima per un lavoratore dipendente nel 2026, senza familiari a carico, con le detrazioni per lavoro dipendente e il taglio del cuneo fiscale. Le addizionali cambiano da regione a regione e da comune a comune.")); go();
  };
  G["calcolo-iva"] = function () {
    var S = get() || { a: "100", t: 22, k: 0 }, o = E("div", { className: "at-n mn", "aria-live": "polite" });
    var a = mf("Importo", S.a, "€", go), tr = mode2([[22, "22 %"], [10, "10 %"], [5, "5 %"], [4, "4 %"]], S.t, function (x) { S.t = x; go(); }), kd = mode2([[0, "Aggiungi IVA"], [1, "Scorpora IVA"]], S.k, function (x) { S.k = x; go(); });
    function go() {
      S = { a: a[1].value, t: S.t, k: S.k }; set(S); var A = mnum(a[1], 0, 1e12), T = S.t / 100; if (isNaN(A)) { o.innerHTML = ""; return; }
      var c = function (x) { return Math.round(x * 100 + 1e-6) / 100; };
      if (!S.k) { var w = c(A * (1 + T)); o.innerHTML = stat([["Prezzo con IVA", EUR(w, 2), 1], ["IVA", EUR(w - A, 2)]]); }
      else { var x = c(A / (1 + T)); o.innerHTML = stat([["Prezzo senza IVA (imponibile)", EUR(x, 2), 1], ["IVA", EUR(A - x, 2)]]); }
    }
    put(kd, tr, E("div", { className: "mg" }, [a[0]]), o, note("22 %: aliquota ordinaria. 10 %: ristoranti, alberghi, molti alimenti. 5 % e 4 %: alcuni beni di prima necessità come pane, latte, libri e giornali.")); go();
  };

  /* España 2026: Seguridad Social del trabajador 6,50 % (base máxima 5.101,20 €/mes), IRPF con la escala general estatal + autonómica tipo (19 / 24 / 30 / 37 / 45 / 47 %), mínimo personal 5.550 €, reducción por rendimientos del trabajo. Estimación. */
  function esNet(b, o) {
    var r = {}; r.ss = Math.min(b, 5101.2 * 12) * .065; var rn = b - r.ss - 2000, red = rn <= 14852 ? 7302 : rn <= 17673.52 ? 7302 - 1.75 * (rn - 14852) : rn <= 19747.5 ? 2364.34 - 1.14 * (rn - 17673.52) : 0;
    var base = Math.max(0, rn - Math.max(0, red)), mp = 5550 + (o.k || 0 ? [0, 2400, 5100, 9100, 13600][Math.min(4, o.k)] : 0), B = [[12450, .19], [20200, .24], [35200, .3], [60000, .37], [300000, .45], [1 / 0, .47]];
    r.irpf = Math.max(0, brk(base, B)[0] - brk(mp, B)[0]); r.rate = brk(base, B)[1]; r.net = b - r.ss - r.irpf; return r;
  }
  G["sueldo-neto"] = function () {
    var S = get() || { p: "30000", n: 14, k: 0 }, o = E("div", { className: "at-n mn", "aria-live": "polite" }), br = E("div", { className: "mbr" }), tb = E("div", { className: "mtb" });
    var p = mf("Salario bruto anual", S.p, "€", go), n = sel([[12, "12 pagas"], [14, "14 pagas"]], S.n || 14, go), k = sel([[0, "0"], [1, "1"], [2, "2"], [3, "3"], [4, "4 o más"]], S.k || 0, go);
    function go() {
      S = { p: p[1].value, n: +n.value, k: +k.value }; set(S); var P = mnum(p[1], 0, 1e8); if (isNaN(P) || !P) { o.innerHTML = br.innerHTML = tb.innerHTML = ""; return; }
      var r = esNet(P, { k: S.k });
      o.innerHTML = stat([["Sueldo neto por paga", EUR(r.net / S.n, 2), 1], ["Neto al año", EUR(Math.round(r.net))], ["Retención de IRPF", nf(r.irpf / P * 100, 1) + " %"]]);
      br.innerHTML = mbar(P, [["Neto", r.net, MC[1]], ["Seguridad Social", r.ss, MC[0]], ["IRPF", r.irpf, MC[2]]].filter(function (x) { return x[1] > 0 || x[0] === "Neto"; }));
      tb.innerHTML = "<table>" + [["Salario bruto", P], ["Seguridad Social (6,50 %)", r.ss], ["IRPF", r.irpf], ["Neto al año", r.net]].map(function (x, i) { return "<tr" + (i === 0 || i === 3 ? ' class="mt"' : "") + "><td>" + x[0] + "</td><td>" + (i === 1 || i === 2 ? "−" : "") + EUR(Math.round(x[1])) + "</td></tr>"; }).join("") + "</table><p class=\"mex\">Tipo marginal: " + nf(r.rate * 100) + " %</p>";
    }
    put(E("div", { className: "mg" }, [p[0], fld("Pagas", n), fld("Hijos menores de 25 años", k)]), o, br, tb, note("Estimación para un trabajador con contrato indefinido en 2026, con la escala de IRPF estatal y una escala autonómica media. Cada comunidad autónoma tiene su propia escala, y la retención real puede variar un poco.")); go();
  };
  G["calculadora-iva"] = function () {
    var S = get() || { a: "100", t: 21, k: 0 }, o = E("div", { className: "at-n mn", "aria-live": "polite" });
    var a = mf("Importe", S.a, "€", go), tr = mode2([[21, "21 %"], [10, "10 %"], [4, "4 %"]], S.t, function (x) { S.t = x; go(); }), kd = mode2([[0, "Añadir IVA"], [1, "Quitar IVA"]], S.k, function (x) { S.k = x; go(); });
    function go() {
      S = { a: a[1].value, t: S.t, k: S.k }; set(S); var A = mnum(a[1], 0, 1e12), T = S.t / 100; if (isNaN(A)) { o.innerHTML = ""; return; }
      var c = function (x) { return Math.round(x * 100 + 1e-6) / 100; };
      if (!S.k) { var w = c(A * (1 + T)); o.innerHTML = stat([["Precio con IVA", EUR(w, 2), 1], ["IVA", EUR(w - A, 2)]]); }
      else { var x = c(A / (1 + T)); o.innerHTML = stat([["Precio sin IVA (base imponible)", EUR(x, 2), 1], ["IVA", EUR(A - x, 2)]]); }
    }
    put(kd, tr, E("div", { className: "mg" }, [a[0]]), o, note("21 %: tipo general. 10 %: hostelería, transporte y muchos alimentos. 4 %: pan, leche, huevos, frutas, verduras, libros y medicamentos. En Canarias se aplica el IGIC en lugar del IVA.")); go();
  };

  /* Brasil 2026: INSS progressivo (7,5 / 9 / 12 / 14 %, teto R$ 8.475,55), IRRF mensal (tabela de 7,5 % a 27,5 %), redução da Lei 15.270/2025 (isenção até R$ 5.000), dependentes R$ 189,59 ou desconto simplificado R$ 607,20. Estimativa. */
  function BRL(n, d) { return MON("brl", n, d); }
  function brNet(s, dep) {
    var r = {}; r.inss = brk(Math.min(s, 8475.55), [[1621, .075], [2902.84, .09], [4354.27, .12], [8475.55, .14]])[0];
    var ded = Math.max(r.inss + dep * 189.59, 607.20), b = Math.max(0, s - ded), T = [[2428.80, 0, 0], [2826.65, .075, 182.16], [3751.05, .15, 394.16], [4664.68, .225, 675.49], [1 / 0, .275, 908.73]], t = T.filter(function (x) { return b <= x[0]; })[0];
    var ir = Math.max(0, b * t[1] - t[2]), red = s <= 5000 ? Math.min(312.89, ir) : s <= 7350 ? Math.max(0, 978.62 - .133145 * s) : 0;
    r.ir = Math.max(0, ir - red); r.rate = t[1]; r.net = s - r.inss - r.ir; return r;
  }
  G["salario-liquido"] = function () {
    var S = get() || { p: "5000", d: 0 }, o = E("div", { className: "at-n mn", "aria-live": "polite" }), br = E("div", { className: "mbr" }), tb = E("div", { className: "mtb" });
    var p = mf("Salário bruto mensal", S.p, "R$", go), d = sel([[0, "0"], [1, "1"], [2, "2"], [3, "3"], [4, "4"]], S.d || 0, go);
    function go() {
      S = { p: p[1].value, d: +d.value }; set(S); var P = mnum(p[1], 0, 1e7); if (isNaN(P) || !P) { o.innerHTML = br.innerHTML = tb.innerHTML = ""; return; }
      var r = brNet(P, S.d);
      o.innerHTML = stat([["Salário líquido", BRL(r.net, 2), 1], ["Desconto do INSS", BRL(r.inss, 2)], ["Imposto de Renda (IRRF)", BRL(r.ir, 2)], ["Você recebe", nf(r.net / P * 100, 1) + " %"]]);
      br.innerHTML = mbar(P, [["Líquido", r.net, MC[1]], ["INSS", r.inss, MC[0]], ["IRRF", r.ir, MC[2]]].filter(function (x) { return x[1] > 0 || x[0] === "Líquido"; }));
      tb.innerHTML = "<table>" + [["Salário bruto", P], ["INSS", r.inss], ["IRRF", r.ir], ["Salário líquido", r.net]].map(function (x, i) { return "<tr" + (i === 0 || i === 3 ? ' class="mt"' : "") + "><td>" + x[0] + "</td><td>" + (i === 1 || i === 2 ? "−" : "") + BRL(x[1], 2) + "</td></tr>"; }).join("") + "</table>" + (P <= 5000 ? '<p class="mex">Até R$ 5.000 por mês, o Imposto de Renda fica zerado em 2026.</p>' : "");
    }
    put(E("div", { className: "mg" }, [p[0], fld("Dependentes", d)]), o, br, tb, note("Estimativa para um trabalhador CLT em 2026, sem outros descontos (vale-transporte, plano de saúde, pensão). O FGTS (8 %) é pago pela empresa e não sai do seu salário.")); go();
  };

  /* México 2026: tarifa mensual del ISR (artículo 96, Anexo 8 RMF 2026), subsidio para el empleo ($536.22 hasta $11,492.66 al mes), cuotas obreras del IMSS (aprox. 2.375 % + 0.40 % sobre el excedente de 3 UMA). Estimación. */
  function MXN(n, d) { return MON("mxn", n, d); }
  var MXT = [[0.01, 0, .0192], [844.60, 16.22, .064], [7168.52, 420.95, .1088], [12598.03, 1011.68, .16], [14644.65, 1339.14, .1792], [17533.65, 1856.84, .2136], [35362.84, 5665.16, .2352], [55736.69, 10457.09, .30], [106410.51, 25659.23, .32], [141880.67, 37009.69, .34], [425642, 133488.54, .35]];
  function mxNet(s) {
    var r = {}, uma = 117.31 * 30.4; r.imss = Math.min(s, 25 * uma) * .02375 + Math.max(0, Math.min(s, 25 * uma) - 3 * uma) * .004;
    var row = MXT.filter(function (x) { return s >= x[0]; }).pop() || MXT[0], isr = row[1] + (s - row[0]) * row[2], sub = s <= 11492.66 ? 536.22 : 0;
    r.isr = Math.max(0, isr - sub); r.rate = row[2]; r.net = s - r.imss - r.isr; return r;
  }
  G["sueldo-neto-mx"] = function () {
    var S = get() || { p: "15000" }, o = E("div", { className: "at-n mn", "aria-live": "polite" }), br = E("div", { className: "mbr" }), tb = E("div", { className: "mtb" });
    var p = mf("Sueldo bruto mensual", S.p, "$", go);
    function go() {
      S = { p: p[1].value }; set(S); var P = mnum(p[1], 0, 1e8); if (isNaN(P) || !P) { o.innerHTML = br.innerHTML = tb.innerHTML = ""; return; }
      var r = mxNet(P);
      o.innerHTML = stat([["Sueldo neto mensual", MXN(r.net, 2), 1], ["Por quincena", MXN(r.net / 2, 2)], ["ISR", MXN(r.isr, 2)], ["Cuotas del IMSS", MXN(r.imss, 2)]]);
      br.innerHTML = mbar(P, [["Neto", r.net, MC[1]], ["IMSS", r.imss, MC[0]], ["ISR", r.isr, MC[2]]].filter(function (x) { return x[1] > 0 || x[0] === "Neto"; }));
      tb.innerHTML = "<table>" + [["Sueldo bruto", P], ["ISR (después del subsidio)", r.isr], ["IMSS", r.imss], ["Sueldo neto", r.net]].map(function (x, i) { return "<tr" + (i === 0 || i === 3 ? ' class="mt"' : "") + "><td>" + x[0] + "</td><td>" + (i === 1 || i === 2 ? "−" : "") + MXN(x[1], 2) + "</td></tr>"; }).join("") + "</table><p class=\"mex\">Tasa marginal del ISR: " + nf(r.rate * 100, 2) + " %</p>";
    }
    put(E("div", { className: "mg" }, [p[0]]), o, br, tb, note("Estimación para un trabajador asalariado en 2026 con la tarifa mensual del ISR y el subsidio para el empleo. El IMSS se calcula de forma aproximada sobre el sueldo, sin INFONAVIT ni otros descuentos.")); go();
  };
  G["calculadora-iva-mexico"] = function () {
    var S = get() || { a: "1000", t: 16, k: 0 }, o = E("div", { className: "at-n mn", "aria-live": "polite" });
    var a = mf("Importe", S.a, "$", go), tr = mode2([[16, "16 %"], [8, "8 % (zona fronteriza)"]], S.t, function (x) { S.t = x; go(); }), kd = mode2([[0, "Agregar IVA"], [1, "Quitar IVA"]], S.k, function (x) { S.k = x; go(); });
    function go() {
      S = { a: a[1].value, t: S.t, k: S.k }; set(S); var A = mnum(a[1], 0, 1e12), T = S.t / 100; if (isNaN(A)) { o.innerHTML = ""; return; }
      var c = function (x) { return Math.round(x * 100 + 1e-6) / 100; };
      if (!S.k) { var w = c(A * (1 + T)); o.innerHTML = stat([["Precio con IVA", MXN(w, 2), 1], ["IVA", MXN(w - A, 2)]]); }
      else { var x = c(A / (1 + T)); o.innerHTML = stat([["Precio sin IVA", MXN(x, 2), 1], ["IVA", MXN(A - x, 2)]]); }
    }
    put(kd, tr, E("div", { className: "mg" }, [a[0]]), o, note("El IVA general es del 16 %. En la región fronteriza norte y sur se aplica el 8 % en muchos casos. Alimentos básicos y medicinas tienen tasa 0 %.")); go();
  };
  /* Nederland 2026: box 1 35,75 % / 37,56 % / 49,50 % (grenzen 38.883 en 78.426 €), algemene heffingskorting (max. 3.115 €), arbeidskorting (max. 5.712 €). Schatting. */
  function nlNet(y, pen) {
    var r = {}; r.pen = y * (pen || 0) / 100; var t = y - r.pen, b = brk(t, [[38883, .3575], [78426, .3756], [1 / 0, .495]]);
    var ahk = t <= 29736 ? 3115 : Math.max(0, 3115 - .06398 * (t - 29736));
    var ak = t <= 11965 ? t * .08324 : t <= 25845 ? 996 + (t - 11965) * .3119 : t <= 45593 ? 5325 + (t - 25845) * .0196 : Math.max(0, 5712 - (t - 45593) * .0651);
    r.tax = Math.max(0, b[0] - ahk - ak); r.rate = b[1]; r.net = y - r.pen - r.tax; return r;
  }
  G["netto-salaris"] = function () {
    var S = get() || { p: "3500", v: 1, pen: "0" }, o = E("div", { className: "at-n mn", "aria-live": "polite" }), br = E("div", { className: "mbr" }), tb = E("div", { className: "mtb" });
    var p = mf("Bruto maandsalaris", S.p, "€", go), pn = mf("Pensioenpremie (% van je salaris)", S.pen, "%", go), v = E("input", { type: "checkbox", checked: S.v !== false, onchange: go });
    function go() {
      S = { p: p[1].value, pen: pn[1].value, v: v.checked }; set(S); var M = mnum(p[1], 0, 1e7); if (isNaN(M) || !M) { o.innerHTML = br.innerHTML = tb.innerHTML = ""; return; }
      var Y = M * 12 * (S.v ? 1.08 : 1), r = nlNet(Y, mnum(pn[1], 0, 30) || 0), mn = (r.net / (S.v ? 1.08 : 1)) / 12;
      o.innerHTML = stat([["Netto per maand", EUR(mn, 2), 1], ["Netto per jaar", EUR(Math.round(r.net))], ["Loonheffing per jaar", EUR(Math.round(r.tax))]]);
      br.innerHTML = mbar(Y, [["Netto", r.net, MC[1]], ["Pensioen", r.pen, "#5b8def"], ["Loonheffing", r.tax, MC[2]]].filter(function (x) { return x[1] > 0 || x[0] === "Netto"; }));
      tb.innerHTML = "<table>" + [["Bruto per jaar" + (S.v ? " (met vakantiegeld)" : ""), Y], ["Pensioenpremie", r.pen], ["Loonheffing (na heffingskortingen)", r.tax], ["Netto per jaar", r.net]].filter(function (x, i) { return x[1] || i !== 1; }).map(function (x, i, a) { return "<tr" + (i === 0 || i === a.length - 1 ? ' class="mt"' : "") + "><td>" + x[0] + "</td><td>" + (i && i < a.length - 1 ? "−" : "") + EUR(Math.round(x[1])) + "</td></tr>"; }).join("") + "</table><p class=\"mex\">Je hoogste tarief: " + nf(r.rate * 100, 2) + " %</p>";
    }
    put(E("div", { className: "mg" }, [p[0], pn[0], E("label", { className: "mck" }, [v, document.createTextNode("Met 8 % vakantiegeld")])]), o, br, tb, note("Schatting voor 2026 voor een werknemer onder de AOW-leeftijd, met algemene heffingskorting en arbeidskorting. Het netto per maand is zonder vakantiegeld; dat krijg je meestal in mei of juni.")); go();
  };
  G["btw-calculator"] = function () {
    var S = get() || { a: "100", t: 21, k: 0 }, o = E("div", { className: "at-n mn", "aria-live": "polite" });
    var a = mf("Bedrag", S.a, "€", go), tr = mode2([[21, "21 %"], [9, "9 %"]], S.t, function (x) { S.t = x; go(); }), kd = mode2([[0, "Btw erbij"], [1, "Btw eraf"]], S.k, function (x) { S.k = x; go(); });
    function go() {
      S = { a: a[1].value, t: S.t, k: S.k }; set(S); var A = mnum(a[1], 0, 1e12), T = S.t / 100; if (isNaN(A)) { o.innerHTML = ""; return; }
      var c = function (x) { return Math.round(x * 100 + 1e-6) / 100; };
      if (!S.k) { var w = c(A * (1 + T)); o.innerHTML = stat([["Inclusief btw", EUR(w, 2), 1], ["Btw", EUR(w - A, 2)]]); }
      else { var x = c(A / (1 + T)); o.innerHTML = stat([["Exclusief btw", EUR(x, 2), 1], ["Btw", EUR(A - x, 2)]]); }
    }
    put(kd, tr, E("div", { className: "mg" }, [a[0]]), o, note("21 % is het algemene tarief. 9 % geldt onder meer voor eten, drinken (zonder alcohol), boeken en geneesmiddelen.")); go();
  };
  /* Polska 2026: PIT 12 % / 32 % (próg 120 000 zł, kwota zmniejszająca podatek 3 600 zł), ZUS pracownika 13,71 %, składka zdrowotna 9 %, koszty uzyskania przychodu 250 zł/mies. Szacunek. */
  function PLN(n, d) { return MON("pln", n, d); }
  function plNet(m, mlody) {
    var y = m * 12, r = {}; r.zus = Math.min(y, 282600) * .1126 + y * .0245; r.zdr = (y - r.zus) * .09;
    var tx = mlody ? Math.max(0, y - 85528) : y, base = tx ? Math.max(0, Math.round(tx - r.zus * tx / y - 3000)) : 0;
    var t = base <= 120000 ? base * .12 - 3600 : 10800 + (base - 120000) * .32; r.pit = Math.max(0, Math.round(t)); r.rate = base > 120000 ? .32 : .12; r.net = y - r.zus - r.zdr - r.pit; return r;
  }
  G["wynagrodzenie-netto"] = function () {
    var S = get() || { p: "8000", m: 0 }, o = E("div", { className: "at-n mn", "aria-live": "polite" }), br = E("div", { className: "mbr" }), tb = E("div", { className: "mtb" });
    var p = mf("Wynagrodzenie brutto (miesięcznie)", S.p, "zł", go), ml = E("input", { type: "checkbox", checked: !!S.m, onchange: go });
    function go() {
      S = { p: p[1].value, m: ml.checked }; set(S); var M = mnum(p[1], 0, 1e7); if (isNaN(M) || !M) { o.innerHTML = br.innerHTML = tb.innerHTML = ""; return; }
      var r = plNet(M, S.m), f = function (x) { return PLN(x / 12, 2); };
      o.innerHTML = stat([["Netto miesięcznie", f(r.net), 1], ["Netto rocznie", PLN(Math.round(r.net))], ["Udział netto", nf(r.net / M / 12 * 100, 1) + " %"]]);
      br.innerHTML = mbar(M * 12, [["Netto", r.net, MC[1]], ["ZUS", r.zus, MC[0]], ["Składka zdrowotna", r.zdr, MC[3]], ["PIT", r.pit, MC[2]]].filter(function (x) { return x[1] > 0 || x[0] === "Netto"; }));
      tb.innerHTML = "<table>" + [["Brutto", M * 12], ["Składki ZUS (emerytalna, rentowa, chorobowa)", r.zus], ["Składka zdrowotna", r.zdr], ["Zaliczka na PIT", r.pit], ["Netto", r.net]].filter(function (x, i) { return x[1] || i === 0 || i === 3; }).map(function (x, i, a) { return "<tr" + (i === 0 || i === a.length - 1 ? ' class="mt"' : "") + "><td>" + x[0] + "</td><td>" + (i && i < a.length - 1 ? "−" : "") + f(x[1]) + "</td></tr>"; }).join("") + "</table><p class=\"mex\">Kwoty miesięczne (średnio w roku).</p>";
    }
    put(E("div", { className: "mg" }, [p[0], E("label", { className: "mck" }, [ml, document.createTextNode("Mam mniej niż 26 lat (ulga dla młodych)")])]), o, br, tb, note("Szacunek dla umowy o pracę w 2026 r., z podstawowymi kosztami uzyskania przychodu i kwotą wolną. Bez PPK. Ulga dla młodych zwalnia z PIT przychody do 85 528 zł rocznie.")); go();
  };
  G["kalkulator-vat"] = function () {
    var S = get() || { a: "100", t: 23, k: 0 }, o = E("div", { className: "at-n mn", "aria-live": "polite" });
    var a = mf("Kwota", S.a, "zł", go), tr = mode2([[23, "23 %"], [8, "8 %"], [5, "5 %"]], S.t, function (x) { S.t = x; go(); }), kd = mode2([[0, "Netto → brutto"], [1, "Brutto → netto"]], S.k, function (x) { S.k = x; go(); });
    function go() {
      S = { a: a[1].value, t: S.t, k: S.k }; set(S); var A = mnum(a[1], 0, 1e12), T = S.t / 100; if (isNaN(A)) { o.innerHTML = ""; return; }
      var c = function (x) { return Math.round(x * 100 + 1e-6) / 100; };
      if (!S.k) { var w = c(A * (1 + T)); o.innerHTML = stat([["Kwota brutto", PLN(w, 2), 1], ["VAT", PLN(w - A, 2)]]); }
      else { var x = c(A / (1 + T)); o.innerHTML = stat([["Kwota netto", PLN(x, 2), 1], ["VAT", PLN(A - x, 2)]]); }
    }
    put(kd, tr, E("div", { className: "mg" }, [a[0]]), o, note("23 % to stawka podstawowa. 8 % obejmuje m.in. usługi gastronomiczne i budowlane, 5 % – podstawową żywność i książki.")); go();
  };
  /* Türkiye 2026: ücret gelir vergisi %15 / %20 / %27 / %35 / %40 (190.000 / 400.000 / 1.500.000 / 5.300.000 TL), SGK işçi payı %14 + işsizlik %1, damga vergisi %0,759, asgari ücret istisnası (brüt 33.030 TL). Tahmin. */
  function TRY(n, d) { return MON("try", n, d); }
  var TRB = [[190000, .15], [400000, .2], [1500000, .27], [5300000, .35], [1 / 0, .4]];
  function trNet(m) {
    var y = m * 12, cap = 33030 * 7.5, r = {}; r.sgk = Math.min(m, cap) * .15 * 12; var mat = y - r.sgk, mw = 33030 * 12 * .85;
    r.gv = Math.max(0, brk(mat, TRB)[0] - brk(Math.min(mat, mw), TRB)[0]); r.dv = Math.max(0, y - 33030 * 12) * .00759; r.rate = brk(mat, TRB)[1]; r.net = y - r.sgk - r.gv - r.dv; return r;
  }
  G["net-maas-hesaplama"] = function () {
    var S = get() || { p: "60000" }, o = E("div", { className: "at-n mn", "aria-live": "polite" }), br = E("div", { className: "mbr" }), tb = E("div", { className: "mtb" });
    var p = mf("Aylık brüt maaş", S.p, "₺", go);
    function go() {
      S = { p: p[1].value }; set(S); var M = mnum(p[1], 0, 1e8); if (isNaN(M) || !M) { o.innerHTML = br.innerHTML = tb.innerHTML = ""; return; }
      var r = trNet(M), f = function (x) { return TRY(x / 12, 2); };
      o.innerHTML = stat([["Aylık net maaş (yıl ortalaması)", f(r.net), 1], ["Yıllık net", TRY(Math.round(r.net))], ["Net oranı", nf(r.net / M / 12 * 100, 1) + " %"]]);
      br.innerHTML = mbar(M * 12, [["Net", r.net, MC[1]], ["SGK ve işsizlik", r.sgk, MC[0]], ["Gelir vergisi", r.gv, MC[2]], ["Damga vergisi", r.dv, MC[3]]].filter(function (x) { return x[1] > 0 || x[0] === "Net"; }));
      tb.innerHTML = "<table>" + [["Brüt", M * 12], ["SGK işçi payı ve işsizlik sigortası (%15)", r.sgk], ["Gelir vergisi (istisna sonrası)", r.gv], ["Damga vergisi", r.dv], ["Net", r.net]].filter(function (x, i) { return x[1] || i === 0 || i === 2; }).map(function (x, i, a) { return "<tr" + (i === 0 || i === a.length - 1 ? ' class="mt"' : "") + "><td>" + x[0] + "</td><td>" + (i && i < a.length - 1 ? "−" : "") + f(x[1]) + "</td></tr>"; }).join("") + "</table><p class=\"mex\">Aylık tutarlar yıl ortalamasıdır; vergi dilimi yıl içinde yükseldikçe net maaş azalır. En yüksek dilim: %" + nf(r.rate * 100) + "</p>";
    }
    put(E("div", { className: "mg" }, [p[0]]), o, br, tb, note("2026 yılı ücret gelir vergisi tarifesi ve asgari ücret istisnası ile yapılan tahmindir. Engellilik indirimi, BES ve diğer kesintiler dahil değildir.")); go();
  };
  G["kdv-hesaplama"] = function () {
    var S = get() || { a: "1000", t: 20, k: 0 }, o = E("div", { className: "at-n mn", "aria-live": "polite" });
    var a = mf("Tutar", S.a, "₺", go), tr = mode2([[20, "%20"], [10, "%10"], [1, "%1"]], S.t, function (x) { S.t = x; go(); }), kd = mode2([[0, "KDV ekle"], [1, "KDV çıkar"]], S.k, function (x) { S.k = x; go(); });
    function go() {
      S = { a: a[1].value, t: S.t, k: S.k }; set(S); var A = mnum(a[1], 0, 1e12), T = S.t / 100; if (isNaN(A)) { o.innerHTML = ""; return; }
      var c = function (x) { return Math.round(x * 100 + 1e-6) / 100; };
      if (!S.k) { var w = c(A * (1 + T)); o.innerHTML = stat([["KDV dahil", TRY(w, 2), 1], ["KDV", TRY(w - A, 2)]]); }
      else { var x = c(A / (1 + T)); o.innerHTML = stat([["KDV hariç", TRY(x, 2), 1], ["KDV", TRY(A - x, 2)]]); }
    }
    put(kd, tr, E("div", { className: "mg" }, [a[0]]), o, note("Genel KDV oranı %20'dir. Bazı gıda ürünleri ve hizmetlerde %10, ekmek ve bazı temel gıdalarda %1 uygulanır.")); go();
  };

  /* 한국 2026: 소득세 6~45 %(8구간) + 지방소득세 10 %, 근로소득공제, 근로소득세액공제, 인적공제 1인 150만 원, 표준세액공제 13만 원, 4대보험 근로자 부담(국민연금 4.75 %(상한 월 637만 원), 건강보험 3.595 %, 장기요양 건보료의 13.14 %, 고용보험 0.9 %). 추정. */
  function KRW(n) { return MON("krw", n, 0); }
  function krNet(y, fam) {
    var r = {}, m = y / 12; r.np = Math.min(m, 6370000) * .0475 * 12; r.hi = y * .03595; r.lt = r.hi * .1314; r.ei = y * .009; r.ins = r.np + r.hi + r.lt + r.ei;
    var d = y <= 5e6 ? y * .7 : y <= 15e6 ? 3.5e6 + (y - 5e6) * .4 : y <= 45e6 ? 7.5e6 + (y - 15e6) * .15 : y <= 1e8 ? 12e6 + (y - 45e6) * .05 : Math.min(2e7, 14.75e6 + (y - 1e8) * .02);
    var base = Math.max(0, y - d - 1.5e6 * (1 + (fam || 0)) - r.ins), b = brk(base, [[14e6, .06], [5e7, .15], [8.8e7, .24], [1.5e8, .35], [3e8, .38], [5e8, .4], [1e9, .42], [1 / 0, .45]]);
    var c = b[0] <= 1.3e6 ? b[0] * .55 : 715000 + (b[0] - 1.3e6) * .3, lim = y <= 3.3e7 ? 740000 : y <= 7e7 ? Math.max(660000, 740000 - (y - 3.3e7) * .008) : y <= 1.2e8 ? Math.max(500000, 660000 - (y - 7e7) * .5) : Math.max(200000, 500000 - (y - 1.2e8) * .5);
    r.it = Math.max(0, b[0] - Math.min(c, lim) - 130000); r.lit = r.it * .1; r.rate = b[1]; r.net = y - r.ins - r.it - r.lit; return r;
  }
  G["salary-calculator-kr"] = function () {
    var S = get() || { p: "40000000", f: 0 }, o = E("div", { className: "at-n mn", "aria-live": "polite" }), br = E("div", { className: "mbr" }), tb = E("div", { className: "mtb" });
    var p = mf("연봉 (세전)", S.p, "원", go), f = sel([[0, "0명"], [1, "1명"], [2, "2명"], [3, "3명"], [4, "4명"]], S.f || 0, go);
    function go() {
      S = { p: p[1].value, f: +f.value }; set(S); var Y = mnum(p[1], 0, 1e11); if (isNaN(Y) || !Y) { o.innerHTML = br.innerHTML = tb.innerHTML = ""; return; }
      var r = krNet(Y, S.f);
      o.innerHTML = stat([["월 실수령액", KRW(r.net / 12), 1], ["연 실수령액", KRW(r.net)], ["실수령 비율", nf(r.net / Y * 100, 1) + "%"]]);
      br.innerHTML = mbar(Y, [["실수령액", r.net, MC[1]], ["4대보험", r.ins, MC[0]], ["소득세·지방소득세", r.it + r.lit, MC[2]]].filter(function (x) { return x[1] > 0 || x[0] === "실수령액"; }));
      tb.innerHTML = "<table>" + [["연봉", Y], ["국민연금", r.np], ["건강보험", r.hi], ["장기요양보험", r.lt], ["고용보험", r.ei], ["소득세", r.it], ["지방소득세", r.lit], ["실수령액", r.net]].map(function (x, i, a) { return "<tr" + (i === 0 || i === a.length - 1 ? ' class="mt"' : "") + "><td>" + x[0] + "</td><td>" + (i && i < a.length - 1 ? "−" : "") + KRW(x[1] / 12) + "</td></tr>"; }).join("") + "</table><p class=\"mex\">월 금액입니다. 한계세율: " + nf(r.rate * 100) + "%</p>";
    }
    put(E("div", { className: "mg" }, [p[0], fld("부양가족 (본인 제외)", f)]), o, br, tb, note("2026년 기준 근로소득자의 추정치입니다. 비과세 수당, 자녀세액공제, 연말정산 공제는 넣지 않았습니다.")); go();
  };
  G["vat-calculator-kr"] = function () {
    var S = get() || { a: "100000", k: 0 }, o = E("div", { className: "at-n mn", "aria-live": "polite" });
    var a = mf("금액", S.a, "원", go), kd = mode2([[0, "부가세 더하기"], [1, "부가세 빼기"]], S.k, function (x) { S.k = x; go(); });
    function go() {
      S = { a: a[1].value, k: S.k }; set(S); var A = mnum(a[1], 0, 1e13); if (isNaN(A)) { o.innerHTML = ""; return; }
      if (!S.k) { var w = Math.round(A * 1.1); o.innerHTML = stat([["합계 (부가세 포함)", KRW(w), 1], ["부가세 10%", KRW(w - A)]]); }
      else { var x = Math.round(A / 1.1); o.innerHTML = stat([["공급가액", KRW(x), 1], ["부가세", KRW(A - x)]]); }
    }
    put(kd, E("div", { className: "mg" }, [a[0]]), o, note("부가가치세는 10%입니다. 부가세 포함 금액을 1.1로 나누면 공급가액이 나옵니다.")); go();
  };
  /* 台灣 2026（115 年度）：綜合所得稅 5／12／20／30／40 %（61／138／277／519 萬），免稅額 10.1 萬、標準扣除額 13.6 萬、薪資特別扣除額 22.7 萬；勞保與就業保險自付 2.5 %（月投保上限 45,800）、健保自付 1.551 %（上限 313,000）。估算。 */
  function TWD(n) { return MON("twd", n, 0); }
  function twNet(m, fam, pen) {
    var y = m * 12, r = {}; r.li = Math.min(m, 45800) * .025 * 12; r.nh = Math.min(m, 313000) * .01551 * (1 + Math.min(3, fam || 0)) * 12; r.pen = y * (pen || 0) / 100;
    var base = Math.max(0, y - r.pen - 101000 * (1 + (fam || 0)) - 136000 - Math.min(y, 227000)), b = brk(base, [[610000, .05], [1380000, .12], [2770000, .2], [5190000, .3], [1 / 0, .4]]);
    r.tax = b[0]; r.rate = b[1]; r.net = y - r.li - r.nh - r.pen - r.tax; return r;
  }
  G["salary-calculator-tw"] = function () {
    var S = get() || { p: "45000", f: 0, pen: "0" }, o = E("div", { className: "at-n mn", "aria-live": "polite" }), br = E("div", { className: "mbr" }), tb = E("div", { className: "mtb" });
    var p = mf("月薪（稅前）", S.p, "元", go), f = sel([[0, "0 人"], [1, "1 人"], [2, "2 人"], [3, "3 人"]], S.f || 0, go), pn = mf("勞退自提（0～6 %）", S.pen, "%", go);
    function go() {
      S = { p: p[1].value, f: +f.value, pen: pn[1].value }; set(S); var M = mnum(p[1], 0, 1e9); if (isNaN(M) || !M) { o.innerHTML = br.innerHTML = tb.innerHTML = ""; return; }
      var r = twNet(M, S.f, mnum(pn[1], 0, 6) || 0);
      o.innerHTML = stat([["每月實領（平均）", TWD(r.net / 12), 1], ["全年實領", TWD(r.net)], ["全年所得稅", TWD(r.tax)]]);
      br.innerHTML = mbar(M * 12, [["實領", r.net, MC[1]], ["勞健保", r.li + r.nh, MC[0]], ["勞退自提", r.pen, "#5b8def"], ["所得稅", r.tax, MC[2]]].filter(function (x) { return x[1] > 0 || x[0] === "實領"; }));
      tb.innerHTML = "<table>" + [["年薪", M * 12], ["勞保與就業保險", r.li], ["健保", r.nh], ["勞退自提", r.pen], ["綜合所得稅", r.tax], ["全年實領", r.net]].filter(function (x, i) { return x[1] || i === 0 || i === 4; }).map(function (x, i, a) { return "<tr" + (i === 0 || i === a.length - 1 ? ' class="mt"' : "") + "><td>" + x[0] + "</td><td>" + (i && i < a.length - 1 ? "−" : "") + TWD(x[1]) + "</td></tr>"; }).join("") + "</table><p class=\"mex\">適用稅率：" + nf(r.rate * 100) + "%</p>";
    }
    put(E("div", { className: "mg" }, [p[0], fld("受扶養親屬", f), pn[0]]), o, br, tb, note("以 115 年度（2026 年所得）的免稅額、標準扣除額與課稅級距估算，單身、無其他所得。勞健保以月薪近似投保金額計算。")); go();
  };
  G["vat-calculator-tw"] = function () {
    var S = get() || { a: "1000", k: 0 }, o = E("div", { className: "at-n mn", "aria-live": "polite" });
    var a = mf("金額", S.a, "元", go), kd = mode2([[0, "未稅 → 含稅"], [1, "含稅 → 未稅"]], S.k, function (x) { S.k = x; go(); });
    function go() {
      S = { a: a[1].value, k: S.k }; set(S); var A = mnum(a[1], 0, 1e13); if (isNaN(A)) { o.innerHTML = ""; return; }
      if (!S.k) { var w = Math.round(A * 1.05); o.innerHTML = stat([["含稅金額", TWD(w), 1], ["營業稅 5%", TWD(w - A)]]); }
      else { var x = Math.round(A / 1.05); o.innerHTML = stat([["未稅金額", TWD(x), 1], ["營業稅", TWD(A - x)]]); }
    }
    put(kd, E("div", { className: "mg" }, [a[0]]), o, note("台灣的營業稅（加值型）一般為 5%。含稅金額除以 1.05 就是未稅金額。")); go();
  };
  /* 中国 2026：个人所得税综合所得 3～45 %（年度累计），基本减除费用每年 6 万元，社保公积金个人缴费（比例可调），专项附加扣除。估算。 */
  function CNY(n, d) { return MON("cny", n, d); }
  function cnNet(m, rate, sp) {
    var y = m * 12, r = {}; r.si = y * rate / 100; var base = Math.max(0, y - r.si - 60000 - (sp || 0) * 12);
    var b = brk(base, [[36000, .03], [144000, .1], [300000, .2], [420000, .25], [660000, .3], [960000, .35], [1 / 0, .45]]); r.tax = b[0]; r.rate = b[1]; r.net = y - r.si - r.tax; return r;
  }
  G["salary-calculator-cn"] = function () {
    var S = get() || { p: "12000", s: "22.5", sp: "0" }, o = E("div", { className: "at-n mn", "aria-live": "polite" }), br = E("div", { className: "mbr" }), tb = E("div", { className: "mtb" });
    var p = mf("税前月薪", S.p, "元", go), s = mf("社保公积金个人比例", S.s, "%", go), sp = mf("专项附加扣除（每月）", S.sp, "元", go);
    function go() {
      S = { p: p[1].value, s: s[1].value, sp: sp[1].value }; set(S); var M = mnum(p[1], 0, 1e9); if (isNaN(M) || !M) { o.innerHTML = br.innerHTML = tb.innerHTML = ""; return; }
      var r = cnNet(M, mnum(s[1], 0, 40) || 0, mnum(sp[1], 0, 1e6) || 0);
      o.innerHTML = stat([["税后月薪（全年平均）", CNY(r.net / 12, 2), 1], ["全年税后", CNY(Math.round(r.net))], ["全年个人所得税", CNY(Math.round(r.tax))]]);
      br.innerHTML = mbar(M * 12, [["到手", r.net, MC[1]], ["社保公积金", r.si, MC[0]], ["个人所得税", r.tax, MC[2]]].filter(function (x) { return x[1] > 0 || x[0] === "到手"; }));
      tb.innerHTML = "<table>" + [["年薪", M * 12], ["社保公积金（个人）", r.si], ["个人所得税", r.tax], ["全年税后", r.net]].map(function (x, i) { return "<tr" + (i === 0 || i === 3 ? ' class="mt"' : "") + "><td>" + x[0] + "</td><td>" + (i === 1 || i === 2 ? "−" : "") + CNY(Math.round(x[1])) + "</td></tr>"; }).join("") + "</table><p class=\"mex\">适用税率：" + nf(r.rate * 100) + "%</p>";
    }
    put(E("div", { className: "mg" }, [p[0], s[0], sp[0]]), o, br, tb, note("按综合所得年度税率表估算。社保公积金比例（养老 8 %、医疗 2 %、失业 0.5 %、公积金 5～12 %）和缴费基数上限因城市而异，请按自己的情况修改。")); go();
  };
  G["vat-calculator-cn"] = function () {
    var S = get() || { a: "1000", t: 13, k: 0 }, o = E("div", { className: "at-n mn", "aria-live": "polite" });
    var a = mf("金额", S.a, "元", go), tr = mode2([[13, "13%"], [9, "9%"], [6, "6%"]], S.t, function (x) { S.t = x; go(); }), kd = mode2([[0, "不含税 → 含税"], [1, "含税 → 不含税"]], S.k, function (x) { S.k = x; go(); });
    function go() {
      S = { a: a[1].value, t: S.t, k: S.k }; set(S); var A = mnum(a[1], 0, 1e13), T = S.t / 100; if (isNaN(A)) { o.innerHTML = ""; return; }
      var c = function (x) { return Math.round(x * 100 + 1e-6) / 100; };
      if (!S.k) { var w = c(A * (1 + T)); o.innerHTML = stat([["含税金额", CNY(w, 2), 1], ["增值税", CNY(w - A, 2)]]); }
      else { var x = c(A / (1 + T)); o.innerHTML = stat([["不含税金额", CNY(x, 2), 1], ["增值税", CNY(A - x, 2)]]); }
    }
    put(kd, tr, E("div", { className: "mg" }, [a[0]]), o, note("13 %：一般货物；9 %：农产品、交通运输、建筑等；6 %：现代服务业等。小规模纳税人另有征收率。")); go();
  };
  /* Indonesia 2026: PPh 21 tahunan 5/15/25/30/35 % (60 jt / 250 jt / 500 jt / 5 M), PTKP TK/0 Rp54 jt (+Rp4,5 jt kawin dan tiap tanggungan), biaya jabatan 5 % (maks. Rp6 jt), BPJS pekerja (JHT 2 %, JP 1 %, Kesehatan 1 %). Perkiraan. */
  function IDR(n) { return MON("idr", n, 0); }
  function idNet(m, k, t) {
    var y = m * 12, r = {}; r.bp = (m * .02 + Math.min(m, 10547400) * .01 + Math.min(m, 12e6) * .01) * 12;
    var neto = y - Math.min(y * .05, 6e6) - (m * .02 + Math.min(m, 10547400) * .01) * 12, ptkp = 54e6 + (k ? 4.5e6 : 0) + 4.5e6 * Math.min(3, t || 0);
    var pkp = Math.max(0, Math.floor((neto - ptkp) / 1000) * 1000), b = brk(pkp, [[6e7, .05], [2.5e8, .15], [5e8, .25], [5e9, .3], [1 / 0, .35]]);
    r.tax = b[0]; r.rate = b[1]; r.net = y - r.bp - r.tax; return r;
  }
  G["kalkulator-gaji-bersih"] = function () {
    var S = get() || { p: "8000000", k: 0, t: 0 }, o = E("div", { className: "at-n mn", "aria-live": "polite" }), br = E("div", { className: "mbr" }), tb = E("div", { className: "mtb" });
    var p = mf("Gaji bruto per bulan", S.p, "Rp", go), k = sel([[0, "Tidak kawin"], [1, "Kawin"]], S.k || 0, go), t = sel([[0, "0"], [1, "1"], [2, "2"], [3, "3"]], S.t || 0, go);
    function go() {
      S = { p: p[1].value, k: +k.value, t: +t.value }; set(S); var M = mnum(p[1], 0, 1e11); if (isNaN(M) || !M) { o.innerHTML = br.innerHTML = tb.innerHTML = ""; return; }
      var r = idNet(M, S.k, S.t);
      o.innerHTML = stat([["Gaji bersih per bulan (rata-rata)", IDR(r.net / 12), 1], ["Gaji bersih setahun", IDR(r.net)], ["PPh 21 setahun", IDR(r.tax)]]);
      br.innerHTML = mbar(M * 12, [["Bersih", r.net, MC[1]], ["BPJS", r.bp, MC[0]], ["PPh 21", r.tax, MC[2]]].filter(function (x) { return x[1] > 0 || x[0] === "Bersih"; }));
      tb.innerHTML = "<table>" + [["Gaji bruto setahun", M * 12], ["Iuran BPJS (JHT, JP, Kesehatan)", r.bp], ["PPh 21", r.tax], ["Gaji bersih setahun", r.net]].map(function (x, i) { return "<tr" + (i === 0 || i === 3 ? ' class="mt"' : "") + "><td>" + x[0] + "</td><td>" + (i === 1 || i === 2 ? "−" : "") + IDR(x[1]) + "</td></tr>"; }).join("") + "</table><p class=\"mex\">Tarif tertinggi: " + nf(r.rate * 100) + "%</p>";
    }
    put(E("div", { className: "mg" }, [p[0], fld("Status", k), fld("Tanggungan", t)]), o, br, tb, note("Perkiraan PPh 21 setahun dengan tarif Pasal 17 untuk karyawan tetap. Potongan bulanan dengan tarif efektif (TER) bisa berbeda, tetapi totalnya disesuaikan di bulan Desember.")); go();
  };
  G["kalkulator-ppn"] = function () {
    var S = get() || { a: "100000", k: 0 }, o = E("div", { className: "at-n mn", "aria-live": "polite" });
    var a = mf("Jumlah", S.a, "Rp", go), kd = mode2([[0, "Tambah PPN"], [1, "Keluarkan PPN"]], S.k, function (x) { S.k = x; go(); });
    function go() {
      S = { a: a[1].value, k: S.k }; set(S); var A = mnum(a[1], 0, 1e14); if (isNaN(A)) { o.innerHTML = ""; return; }
      if (!S.k) { var w = Math.round(A * 1.11); o.innerHTML = stat([["Harga termasuk PPN", IDR(w), 1], ["PPN (11 % efektif)", IDR(w - A)]]); }
      else { var x = Math.round(A / 1.11); o.innerHTML = stat([["Harga sebelum PPN", IDR(x), 1], ["PPN", IDR(A - x)]]); }
    }
    put(kd, E("div", { className: "mg" }, [a[0]]), o, note("Tarif PPN 12 % dikenakan pada dasar pengenaan 11/12 dari harga, sehingga untuk barang dan jasa biasa hasilnya 11 %. Barang mewah dikenai 12 % penuh.")); go();
  };
  /* Việt Nam 2026: thuế TNCN 5 bậc 5/10/20/30/35 % (10 / 30 / 60 / 100 triệu/tháng), giảm trừ bản thân 15,5 triệu, người phụ thuộc 6,2 triệu, bảo hiểm bắt buộc 10,5 % (tối đa 20 lần lương cơ sở 2,34 triệu). Ước tính. */
  function VND(n) { return MON("vnd", n, 0); }
  function vnNet(m, dep) {
    var r = {}; r.ins = Math.min(m, 46.8e6) * .095 + m * .01; var tn = Math.max(0, m - r.ins - 15.5e6 - 6.2e6 * (dep || 0)), b = brk(tn, [[1e7, .05], [3e7, .1], [6e7, .2], [1e8, .3], [1 / 0, .35]]);
    r.tax = b[0]; r.rate = b[1]; r.net = m - r.ins - r.tax; return r;
  }
  G["tinh-luong-net"] = function () {
    var S = get() || { p: "25000000", d: 0 }, o = E("div", { className: "at-n mn", "aria-live": "polite" }), br = E("div", { className: "mbr" }), tb = E("div", { className: "mtb" });
    var p = mf("Lương gross mỗi tháng", S.p, "₫", go), d = sel([[0, "0"], [1, "1"], [2, "2"], [3, "3"]], S.d || 0, go);
    function go() {
      S = { p: p[1].value, d: +d.value }; set(S); var M = mnum(p[1], 0, 1e12); if (isNaN(M) || !M) { o.innerHTML = br.innerHTML = tb.innerHTML = ""; return; }
      var r = vnNet(M, S.d);
      o.innerHTML = stat([["Lương net mỗi tháng", VND(r.net), 1], ["Bảo hiểm bắt buộc", VND(r.ins)], ["Thuế TNCN", VND(r.tax)]]);
      br.innerHTML = mbar(M, [["Lương net", r.net, MC[1]], ["Bảo hiểm", r.ins, MC[0]], ["Thuế TNCN", r.tax, MC[2]]].filter(function (x) { return x[1] > 0 || x[0] === "Lương net"; }));
      tb.innerHTML = "<table>" + [["Lương gross", M], ["BHXH, BHYT, BHTN (10,5 %)", r.ins], ["Thuế TNCN", r.tax], ["Lương net", r.net]].map(function (x, i) { return "<tr" + (i === 0 || i === 3 ? ' class="mt"' : "") + "><td>" + x[0] + "</td><td>" + (i === 1 || i === 2 ? "−" : "") + VND(x[1]) + "</td></tr>"; }).join("") + "</table><p class=\"mex\">Thuế suất cao nhất áp dụng: " + nf(r.rate * 100) + "%</p>";
    }
    put(E("div", { className: "mg" }, [p[0], fld("Người phụ thuộc", d)]), o, br, tb, note("Ước tính theo biểu thuế 5 bậc và mức giảm trừ gia cảnh năm 2026, cho người lao động ký hợp đồng từ 3 tháng trở lên. Chưa tính phụ cấp miễn thuế và đoàn phí công đoàn.")); go();
  };
  G["tinh-thue-gtgt"] = function () {
    var S = get() || { a: "1000000", t: 10, k: 0 }, o = E("div", { className: "at-n mn", "aria-live": "polite" });
    var a = mf("Số tiền", S.a, "₫", go), tr = mode2([[10, "10%"], [8, "8%"], [5, "5%"]], S.t, function (x) { S.t = x; go(); }), kd = mode2([[0, "Cộng VAT"], [1, "Tách VAT"]], S.k, function (x) { S.k = x; go(); });
    function go() {
      S = { a: a[1].value, t: S.t, k: S.k }; set(S); var A = mnum(a[1], 0, 1e15), T = S.t / 100; if (isNaN(A)) { o.innerHTML = ""; return; }
      if (!S.k) { var w = Math.round(A * (1 + T)); o.innerHTML = stat([["Giá đã có VAT", VND(w), 1], ["Thuế GTGT", VND(w - A)]]); }
      else { var x = Math.round(A / (1 + T)); o.innerHTML = stat([["Giá chưa có VAT", VND(x), 1], ["Thuế GTGT", VND(A - x)]]); }
    }
    put(kd, tr, E("div", { className: "mg" }, [a[0]]), o, note("Thuế suất GTGT phổ biến là 10 %. Nhiều hàng hóa, dịch vụ đang được giảm còn 8 %; một số mặt hàng thiết yếu chịu 5 %.")); go();
  };
  /* ประเทศไทย: ภาษีเงินได้บุคคลธรรมดา 0–35 % (8 ขั้น), หักค่าใช้จ่าย 50 % ไม่เกิน 100,000 บาท, ลดหย่อนส่วนตัว 60,000 บาท, ประกันสังคม 5 % (ค่าจ้างสูงสุด 17,500 บาท/เดือน). ประมาณการ. */
  function THB(n, d) { return MON("thb", n, d); }
  function thNet(m, sp, ch) {
    var y = m * 12, r = {}; r.ss = Math.min(m, 17500) * .05 * 12; var base = Math.max(0, y - Math.min(y * .5, 1e5) - 6e4 - (sp ? 6e4 : 0) - 3e4 * (ch || 0) - r.ss);
    var b = brk(base, [[15e4, 0], [3e5, .05], [5e5, .1], [75e4, .15], [1e6, .2], [2e6, .25], [5e6, .3], [1 / 0, .35]]); r.tax = b[0]; r.rate = b[1]; r.net = y - r.ss - r.tax; return r;
  }
  G["salary-calculator-th"] = function () {
    var S = get() || { p: "30000", sp: 0, ch: 0 }, o = E("div", { className: "at-n mn", "aria-live": "polite" }), br = E("div", { className: "mbr" }), tb = E("div", { className: "mtb" });
    var p = mf("เงินเดือน (ก่อนหักภาษี)", S.p, "฿", go), sp = sel([[0, "ไม่มี"], [1, "มี (ไม่มีรายได้)"]], S.sp || 0, go), ch = sel([[0, "0"], [1, "1"], [2, "2"], [3, "3"]], S.ch || 0, go);
    function go() {
      S = { p: p[1].value, sp: +sp.value, ch: +ch.value }; set(S); var M = mnum(p[1], 0, 1e9); if (isNaN(M) || !M) { o.innerHTML = br.innerHTML = tb.innerHTML = ""; return; }
      var r = thNet(M, S.sp, S.ch);
      o.innerHTML = stat([["เงินเดือนสุทธิ (เฉลี่ยต่อเดือน)", THB(r.net / 12, 2), 1], ["สุทธิทั้งปี", THB(Math.round(r.net))], ["ภาษีทั้งปี", THB(Math.round(r.tax))]]);
      br.innerHTML = mbar(M * 12, [["สุทธิ", r.net, MC[1]], ["ประกันสังคม", r.ss, MC[0]], ["ภาษีเงินได้", r.tax, MC[2]]].filter(function (x) { return x[1] > 0 || x[0] === "สุทธิ"; }));
      tb.innerHTML = "<table>" + [["รายได้ทั้งปี", M * 12], ["ประกันสังคม", r.ss], ["ภาษีเงินได้", r.tax], ["สุทธิทั้งปี", r.net]].map(function (x, i) { return "<tr" + (i === 0 || i === 3 ? ' class="mt"' : "") + "><td>" + x[0] + "</td><td>" + (i === 1 || i === 2 ? "−" : "") + THB(Math.round(x[1])) + "</td></tr>"; }).join("") + "</table><p class=\"mex\">อัตราภาษีขั้นสูงสุดที่ใช้: " + nf(r.rate * 100) + "%</p>";
    }
    put(E("div", { className: "mg" }, [p[0], fld("คู่สมรส", sp), fld("บุตร", ch)]), o, br, tb, note("ประมาณการสำหรับลูกจ้างที่มีเงินเดือนอย่างเดียว ใช้ค่าลดหย่อนพื้นฐาน ยังไม่รวมกองทุนสำรองเลี้ยงชีพ ประกันชีวิต และค่าลดหย่อนอื่น")); go();
  };
  G["vat-calculator-th"] = function () {
    var S = get() || { a: "1000", k: 0 }, o = E("div", { className: "at-n mn", "aria-live": "polite" });
    var a = mf("จำนวนเงิน", S.a, "฿", go), kd = mode2([[0, "บวก VAT"], [1, "ถอด VAT"]], S.k, function (x) { S.k = x; go(); });
    function go() {
      S = { a: a[1].value, k: S.k }; set(S); var A = mnum(a[1], 0, 1e13); if (isNaN(A)) { o.innerHTML = ""; return; }
      var c = function (x) { return Math.round(x * 100 + 1e-6) / 100; };
      if (!S.k) { var w = c(A * 1.07); o.innerHTML = stat([["ราคารวม VAT", THB(w, 2), 1], ["VAT 7%", THB(w - A, 2)]]); }
      else { var x = c(A / 1.07); o.innerHTML = stat([["ราคาก่อน VAT", THB(x, 2), 1], ["VAT", THB(A - x, 2)]]); }
    }
    put(kd, E("div", { className: "mg" }, [a[0]]), o, note("ภาษีมูลค่าเพิ่มในไทยอยู่ที่ 7% ถอด VAT จากราคารวมโดยหารด้วย 1.07")); go();
  };

  try { if (!sessionStorage.getItem("gm:o:" + A.slug)) { sessionStorage.setItem("gm:o:" + A.slug, "1"); fetch(SRC.replace(/assets\/tools\.js.*$/, "api/pop.php") + "?a=o&g=" + encodeURIComponent(A.slug)).catch(function () {}); } } catch (e) {}
  if (A.game) gameHead();
  if (G[A.slug]) G[A.slug]();
})();
