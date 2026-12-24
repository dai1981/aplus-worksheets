/*! Aplus worksheets  /worksheets/assets/ws.js
 *  One file = reactions + scores + 100-question quiz + top CTA.
 *  Ported from eigo-duke.com sansu-fx.js / sansu-progress.js / sansu-quiz.js.
 *  All words come from window.WS_T (set by PHP per language).
 *
 *  Page markup:
 *    <div class="sn-quiz" data-quiz="s1"></div>
 *    <script type="application/json" data-quiz-for="s1">
 *      {"title":"...","key":"us-math-grade-3-area-1","items":[{"q":"","c":["","","",""],"a":0,"e":""}]}
 *    </script>
 *    <span class="sp-bar" data-prog="us-math-grade-3-area" data-sets="5"></span>
 *    <p data-prog-total="us-math-grade-3"></p>  <button data-prog-clear="us-math-grade-3">
 *  Scores live in localStorage only:  wsq:<key>-<set> = {"o":best correct,"t":total}
 */
(function () {
  "use strict";

  var T = window.WS_T || {};
  var ST = "wsq:";
  function t(k, map) {
    var s = T[k] != null ? String(T[k]) : k;
    if (map) for (var m in map) s = s.split("{" + m + "}").join(map[m]);
    return s;
  }

  // ------------------------------------------------------------ settings
  var CONFIG = {
    on: true,
    flow: { autoNext: true, okMs: 650, expOnCorrect: false, keys: true },
    color: { ok: "#006633", okLight: "#7fd3a0", ng: "#c0392b",
             confetti: ["#006633", "#7fd3a0", "#f2c94c", "#eb5757", "#2f80ed", "#9b51e0"] },
    particles: 12, confetti: 70, goodLine: 80,
    streakAt: [3, 5, 10, 15, 20]
  };
  var reduced = false;
  try { reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches; } catch (e) {}

  function pick(a) { return a[Math.floor(Math.random() * a.length)]; }
  function el(tag, cls, html) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (html != null) n.innerHTML = html;
    return n;
  }
  function later(n, ms) { setTimeout(function () { if (n && n.parentNode) n.parentNode.removeChild(n); }, ms); }

  // ------------------------------------------------------------ effects
  function ringSvg(c) {
    return '<svg viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="17" fill="none" stroke="'
      + c + '" stroke-width="6" stroke-linecap="round"/></svg>';
  }
  function crossSvg(c) {
    return '<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M13 13 L35 35 M35 13 L13 35" fill="none" stroke="'
      + c + '" stroke-width="6" stroke-linecap="round"/></svg>';
  }
  // right answer: a ring in Japan, a check mark everywhere else
  var JA = /^ja/i.test(document.documentElement.lang || "");
  function checkSvg(c) {
    return '<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M11 25 L20 34 L37 14" fill="none" stroke="'
      + c + '" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  }
  function svgMark(ok) { return ok ? (JA ? ringSvg : checkSvg)(CONFIG.color.ok) : crossSvg(CONFIG.color.ng); }

  var FX = {
    badge: function (target, ok) {
      var b = el("span", "fx-badge" + (reduced ? " fx-still" : ""), svgMark(ok));
      target.appendChild(b);
      later(b, 1400);
    },
    word: function (root, text, ok) {
      if (!text) return;
      var w = el("div", "fx-word " + (ok ? "ok" : "ng") + (reduced ? " fx-still" : ""), text);
      root.appendChild(w);
      later(w, 1300);
    },
    particles: function (target, big) {
      if (reduced || !CONFIG.particles) return;
      var r = target.getBoundingClientRect();
      FX.burst(r.left + r.width / 2, r.top + r.height / 2, big ? 26 : CONFIG.particles, big ? CONFIG.color.confetti : null, big ? 110 : 40);
    },
    // particles flying out from one point (x, y on the screen)
    burst: function (x, y, n, colors, dist) {
      if (reduced) return;
      var wrap = el("div", "fx-parts");
      wrap.style.left = x + "px";
      wrap.style.top = y + "px";
      for (var i = 0; i < n; i++) {
        var p = el("i"), ang = (Math.PI * 2 / n) * i, d = dist + Math.random() * dist;
        p.style.background = colors ? pick(colors) : i % 2 ? CONFIG.color.ok : CONFIG.color.okLight;
        if (dist > 60) p.style.animationDuration = "900ms";
        p.style.setProperty("--dx", Math.cos(ang) * d + "px");
        p.style.setProperty("--dy", Math.sin(ang) * d + "px");
        wrap.appendChild(p);
      }
      document.body.appendChild(wrap);
      later(wrap, 900);
    },
    confetti: function (root, count) {
      if (reduced || !CONFIG.confetti) return;
      var wrap = el("div", "fx-confetti");
      for (var i = 0; i < (count || CONFIG.confetti); i++) {
        var p = el("i");
        p.style.left = Math.random() * 100 + "%";
        p.style.background = pick(CONFIG.color.confetti);
        p.style.animationDelay = (Math.random() * 500) + "ms";
        p.style.animationDuration = (1400 + Math.random() * 900) + "ms";
        wrap.appendChild(p);
      }
      root.appendChild(wrap);
      later(wrap, 2800);
    },
    answer: function (btn, ok, root, streak, quiet, first) {
      if (!CONFIG.on) return;
      if (!reduced) btn.classList.add(ok ? "fx-pop" : "fx-shake");
      FX.badge(btn, ok);
      if (ok) FX.particles(btn, first);
      if (quiet) return;
      var words = ok ? (T.okWords || ["Correct!"]) : (T.ngWords || ["Almost!"]);
      var text = first && T.fsWord ? T.fsWord : pick(words);
      if (ok && streak && CONFIG.streakAt.indexOf(streak) >= 0 && T.streak && T.streak[streak]) {
        text = T.streak[streak];
      }
      FX.word(root, text, ok);
    },
    clear: function (root) {
      Array.prototype.forEach.call(root.querySelectorAll(".fx-word"), function (w) {
        if (w.parentNode) w.parentNode.removeChild(w);
      });
    },
    // stars for a finished round: 5 stars, one for every 20% (10 questions: one star for every 2 correct)
    stars: function (ok, total) {
      return total ? Math.max(0, Math.min(5, Math.floor(ok / total * 5 + 1e-9))) : 0;
    },
    starRow: function (n) {
      var h = '<div class="sn-stars s' + n + '">';
      for (var i = 0; i < 5; i++) h += '<i class="' + (i < n ? "on" : "") + '" style="animation-delay:' + (i < n ? 200 + i * 230 : 200 + n * 230 + (i - n) * 60) + 'ms"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.6l2.9 6 6.5.9-4.7 4.5 1.1 6.5L12 17.4l-5.8 3.1 1.1-6.5L2.6 9.5l6.5-.9z"/></svg></i>';
      return h + "</div>";
    },
    // the score counts up, each star lands with a sparkle, then the big finish by the number of stars
    finish: function (root, ok, total) {
      var n = FX.stars(ok, total), r = root.getBoundingClientRect(), W = window.innerWidth || 400, H = window.innerHeight || 600;
      function at(fx, fy) { return [Math.max(20, Math.min(W - 20, r.left + r.width * fx)), Math.max(40, Math.min(H - 40, r.top + Math.max(120, r.height * fy)))]; }
      var sc = root.querySelector(".sn-score b");
      if (sc && !reduced && ok > 1) {
        var t0 = null, dur = Math.min(900, 120 * ok);
        sc.textContent = "0";
        var step = function (ts) {
          if (t0 === null) t0 = ts;
          var k = Math.min(1, (ts - t0) / dur);
          sc.textContent = String(Math.round(ok * (1 - Math.pow(1 - k, 3))));
          if (k < 1) requestAnimationFrame(step); else { sc.textContent = String(ok); sc.classList.add("sc-pop"); }
        };
        requestAnimationFrame(step);
      }
      var lit = root.querySelectorAll(".sn-stars i.on"), GOLD = ["#f2c94c", "#ffe27a", "#f5a623", "#fff3b0"];
      Array.prototype.forEach.call(lit, function (s, i) {
        setTimeout(function () {
          var q = s.getBoundingClientRect(), last = i === lit.length - 1;
          FX.burst(q.left + q.width / 2, q.top + q.height / 2, last ? 16 : 10, GOLD, last ? 38 : 26);
        }, 200 + i * 230 + 320);
      });
      var end = 200 + n * 230 + 300;                             // after the last star lands
      if (n === 5) {                                             // all correct: confetti, fireworks, the stars shine
        setTimeout(function () {
          FX.confetti(root); FX.word(root, t("perfect"), true);
          var row = root.querySelector(".sn-stars"); if (row) row.classList.add("shine");
          [[.2, .25, 0], [.8, .2, 330], [.5, .12, 660], [.3, .38, 990], [.72, .32, 1300], [.5, .28, 1650]].forEach(function (f) {
            setTimeout(function () { var p = at(f[0], f[1]); FX.burst(p[0], p[1], 32, CONFIG.color.confetti, 75); }, f[2]);
          });
        }, end);
      } else if (n === 4) {                                      // 8-9 of 10: gold fireworks and a little confetti
        setTimeout(function () {
          FX.word(root, t("good"), true);
          FX.confetti(root, 28);
          [[.3, .2, 0], [.7, .2, 300], [.5, .3, 600]].forEach(function (f) {
            setTimeout(function () { var p = at(f[0], f[1]); FX.burst(p[0], p[1], 24, GOLD.concat(["#006633"]), 60); }, f[2]);
          });
        }, end);
      } else if (n === 3) {                                      // 6-7 of 10: gold sparkles
        setTimeout(function () {
          FX.word(root, T.nice6 ? t("nice6") : t("good"), true);
          [[.38, .2, 0], [.62, .2, 280]].forEach(function (f) {
            setTimeout(function () { var p = at(f[0], f[1]); FX.burst(p[0], p[1], 18, GOLD.concat(["#7fd3a0"]), 48); }, f[2]);
          });
        }, end);
      }
    }
  };

  // ------------------------------------------------------------ scores
  function get(k) {
    try {
      var d = JSON.parse(localStorage.getItem(ST + k));
      return (d && typeof d.o === "number") ? d : null;
    } catch (e) { return null; }
  }
  function put(k, ok, total) {
    try {
      var cur = get(k);
      if (!cur || ok > cur.o) localStorage.setItem(ST + k, JSON.stringify({ o: ok, t: total }));
    } catch (e) {}
  }
  function sum(prefix, sets, per) {
    var ok = 0, total = 0, done = 0, bars = [];
    for (var i = 1; i <= sets; i++) {
      var d = get(prefix + "-" + i);
      total += d ? d.t : per || 20;
      if (d) { ok += d.o; if (d.o === d.t) done++; bars.push(Math.round(d.o / d.t * 100)); }
      else bars.push(-1);
    }
    return { ok: ok, total: total, done: done, bars: bars };
  }
  function drawBar(e) {
    var n = parseInt(e.getAttribute("data-sets"), 10) || 5, s = sum(e.getAttribute("data-prog"), n, parseInt(e.getAttribute("data-per"), 10) || 20);
    var h = '<span class="sp-segs">';
    for (var i = 0; i < s.bars.length; i++) {
      var v = s.bars[i];
      h += '<i class="' + (v < 0 ? "none" : v === 100 ? "full" : "part") + '"><b style="width:' + (v < 0 ? 0 : v) + '%"></b></i>';
    }
    e.innerHTML = h + '</span><span class="sp-num">' + (s.ok ? s.ok + " / " + s.total : t("notYet")) + "</span>";
    e.setAttribute("data-done", s.done === n ? "1" : "0");
  }
  function drawTotal(e) {
    var g = e.getAttribute("data-prog-total"), ok = 0, total = 0, units = 0, clear = 0;
    Array.prototype.forEach.call(document.querySelectorAll('.sp-bar[data-prog^="' + g + '-"]'), function (r) {
      var n = parseInt(r.getAttribute("data-sets"), 10) || 5, s = sum(r.getAttribute("data-prog"), n, parseInt(r.getAttribute("data-per"), 10) || 20);
      ok += s.ok; total += s.total; units++;
      if (s.done === n) clear++;
    });
    e.innerHTML = t("total", { o: ok, t: total }) + (clear ? " " + t("mastered", { c: clear, u: units }) : "");
  }
  function drawHook(b) {
    var k = b.getAttribute("data-k"), n = parseInt(b.getAttribute("data-n"), 10) || 5, done = 0, tried = 0;
    for (var i = 1; i <= n; i++) { var d = get(k + "-" + i); if (d) { tried++; if (d.o === d.t) done++; } }
    var m = b.querySelector(".qz-hook-m");
    if (m) m.textContent = !tried ? t("hook0") : done === n ? t("hookAll") : t("hookSome", { d: done, n: n, r: n - done });
  }
  function redraw() {
    Array.prototype.forEach.call(document.querySelectorAll("[data-prog]"), drawBar);
    Array.prototype.forEach.call(document.querySelectorAll("[data-prog-total]"), drawTotal);
    Array.prototype.forEach.call(document.querySelectorAll(".qz-hook[data-k]"), drawHook);
    Array.prototype.forEach.call(document.querySelectorAll("[data-mx]"), drawMx);
    Array.prototype.forEach.call(document.querySelectorAll("[data-mx-sum]"), drawMxSum);
    Array.prototype.forEach.call(document.querySelectorAll("[data-set-k]"), function (a) {   // set chips on the unit page
      var d = get(a.getAttribute("data-set-k"));
      a.className = d ? (d.o === d.t ? "full" : "part") : "";
    });
    Rank.refresh();
  }
  function bindClear() {
    Array.prototype.forEach.call(document.querySelectorAll("[data-prog-clear]"), function (b) {
      b.addEventListener("click", function () {
        if (!window.confirm(t("confirm"))) return;
        var g = ST + b.getAttribute("data-prog-clear") + "-";
        try {
          var del = [];
          for (var i = 0; i < localStorage.length; i++) {
            var k = localStorage.key(i);
            if (k && k.indexOf(g) === 0) del.push(k);
          }
          del.forEach(function (k) { localStorage.removeItem(k); });
        } catch (e) {}
        Rank.clear(b.getAttribute("data-prog-clear"));
        redraw();
      });
    });
  }


  // ------------------------------------------------------------ records
  //  ws:sum  { unitKey: {x: correct answers in total, n: sets done} }
  //  ws:day  { "2026-11-01": { gradeKey: correct answers } }  (60 days)
  //  ws:lv   { gradeKey: {goal: tier index, got: tiers reached, seen: number shown last time} }
  function rd(k, d) { try { var v = localStorage.getItem(k); return v ? JSON.parse(v) : d; } catch (e) { return d; } }
  function wr(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  function pad(n) { return (n < 10 ? "0" : "") + n; }
  function today() { var d = new Date(); return d.getFullYear() + "-" + pad(d.getMonth() + 1) + "-" + pad(d.getDate()); }
  function fmt(n) { return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, T.sep || ","); }

  function record(setKey, gradeKey, ok, total) {
    var u = String(setKey).replace(/-\d+$/, "");
    var sum = rd("ws:sum", {}), e = sum[u] || (sum[u] = { x: 0, n: 0 });
    e.x += ok; e.n += 1;
    wr("ws:sum", sum);
    if (gradeKey) {
      var day = rd("ws:day", {}), d = day[today()] || (day[today()] = {});
      d[gradeKey] = (d[gradeKey] || 0) + ok;
      var ks = Object.keys(day).sort();
      while (ks.length > 60) delete day[ks.shift()];
      wr("ws:day", day);
    }
  }

  // ------------------------------------------------------------ ranks
  //  1 lap = every question of the grade answered correctly once.
  //  Each skill counts only up to the lap you are on, so practicing every skill moves you up.
  var Rank = (function () {
    var TIERS = [
      { k: "above",  x: 0.5 },  { k: "sight", x: 0.75 }, { k: "class", x: 1 },
      { k: "grade",  x: 2 },    { k: "state", x: 3 },    { k: "nation", x: 4 }, { k: "world", x: 5 }
    ];
    var COLORS = ["#4f9a6a", "#1f7a4c", "#b4783f", "#8e9cab", "#d39b12", "#c0392b", "#2f6fc4"];
    var FIRST_GOAL = 2, PER_SET = 20, RED = "#d6453b", EXAM = false;
    //  exam sections (11+ …): stages towards the exam, a near first goal, no laps
    var EXAM_TIERS = [
      { k: "warm", x: 0.02 }, { k: "build", x: 0.05 }, { k: "track", x: 0.1 }, { k: "strong", x: 0.2 },
      { k: "mock", x: 0.35 }, { k: "ready", x: 0.5 }, { k: "top", x: 1 }
    ];
    function examMode() {
      if (EXAM || !T.tierExam) return;
      EXAM = true; TIERS = EXAM_TIERS; FIRST_GOAL = 0;
      T.tier = T.tierExam;
      ["yourRank", "rankOf", "ranks", "how", "allDone", "moreAfter", "levelUp"].forEach(function (k) { if (T["ex_" + k]) T[k] = T["ex_" + k]; });
    }
    function name(i) { return i < 0 ? t("start") : (T.tier && T.tier[TIERS[i].k]) || TIERS[i].k; }
    function lapText(i) {
      if (EXAM) return t("ex_stage", { n: i + 1, m: TIERS.length });
      var x = TIERS[i].x; return x >= 1 ? t(x === 1 ? "lap" : "laps", { n: x }) : "";
    }

    function best(u) {
      var b = 0;
      for (var i = 1; i <= u.sets; i++) { var d = get(u.k + "-" + i); if (d) b += d.o; }
      return b;
    }
    function measure(units, goal) {
      var sum = rd("ws:sum", {}), N = 0, xs = [];
      units.forEach(function (u) {
        var q = u.sets * (u.per || PER_SET), x = Math.max(sum[u.k] ? sum[u.k].x : 0, best(u));
        N += q; xs.push([x, q]);
      });
      function capped(L) { var c = 0; xs.forEach(function (a) { c += Math.min(a[0], L * a[1]); }); return c; }
      var T2 = TIERS.map(function (r) { return Math.round(r.x * N); }), got = 0;
      for (var i = 0; i < TIERS.length && i <= goal; i++) {
        if (N && capped(Math.max(1, Math.ceil(TIERS[i].x))) >= T2[i]) got = i + 1;
      }
      return { N: N, T: T2, got: got, total: capped(Math.max(1, Math.ceil(TIERS[goal].x))) };
    }
    function sk(g) { return EXAM ? g + "#ex" : g; }
    function st(g) { var s = rd("ws:lv", {}); return s[sk(g)] || { goal: FIRST_GOAL, got: 0, seen: 0 }; }
    function save(g, v) { var s = rd("ws:lv", {}); s[sk(g)] = v; wr("ws:lv", s); }
    function todayOf(g) { var d = rd("ws:day", {})[today()]; return (d && d[g]) || 0; }

    function starPath(cx, cy, R1, r) {
      var p = "";
      for (var i = 0; i < 10; i++) {
        var a = (-90 + 36 * i) * Math.PI / 180, rr = i % 2 ? r : R1;
        p += (i ? "L" : "M") + (cx + rr * Math.cos(a)).toFixed(1) + " " + (cy + rr * Math.sin(a)).toFixed(1);
      }
      return p + "Z";
    }
    function medal(i, sz, dim) {
      var c = i < 0 || dim ? "#c9c2b6" : COLORS[i], inner;
      if (i === TIERS.length - 1) inner = '<circle cx="32" cy="41" r="10" fill="none" stroke="#fff" stroke-width="2.4"/><ellipse cx="32" cy="41" rx="4.2" ry="10" fill="none" stroke="#fff" stroke-width="2"/><path d="M22 41h20" stroke="#fff" stroke-width="2"/>';
      else if (i <= 0) inner = '<circle cx="32" cy="41" r="5" fill="#fff"/>';
      else inner = '<path d="' + starPath(32, 41, 10.5, 4.6) + '" fill="#fff"/>';
      return '<svg class="lv-medal" width="' + sz + '" height="' + sz + '" viewBox="0 0 64 64" aria-hidden="true" focusable="false">'
        + '<path d="M17 2h12l7 21H24z" fill="' + c + '" opacity=".7"/><path d="M47 2H35l-7 21h12z" fill="' + c + '"/>'
        + '<circle cx="32" cy="41" r="20" fill="' + c + '"/><circle cx="32" cy="41" r="15.5" fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="1.5"/>'
        + inner + "</svg>";
    }
    function chest(open) {   // a treasure chest on each rank of the bar; open once reached
      return '<svg class="lv-chest" width="28" height="26" viewBox="0 0 28 26" aria-hidden="true" focusable="false">'
        + (open ? '<path d="M3 10 6 2h16l3 8z" fill="#c98a2e"/><path d="M3 10h22" stroke="#7a4f14" stroke-width="1.5"/><circle cx="14" cy="9" r="5" fill="#ffd34d" opacity=".9"/>'
                : '<path d="M3 11q0-8 11-8t11 8z" fill="#b8742a"/>')
        + '<rect x="3" y="11" width="22" height="13" rx="2" fill="' + (open ? "#d89b3c" : "#a8661f") + '"/>'
        + '<path d="M3 15h22" stroke="#7a4f14" stroke-width="1.5"/><rect x="11.5" y="13" width="5" height="6" rx="1" fill="#ffd34d" stroke="#7a4f14" stroke-width="1"/></svg>';
    }
    var STAR = '<svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M12 2.5l2.9 6.1 6.6.8-4.9 4.6 1.3 6.6L12 17.3 6.1 20.6l1.3-6.6L2.5 9.4l6.6-.8z" fill="#ffc83d" stroke="#d39b12" stroke-width="1.3" stroke-linejoin="round"/></svg>';
    //  small stars close to the start: the first one is only a few questions away
    function stopsOf(m, goal) {
      var top = m.T[goal], a = [10, 30, 60, 100, 150, 200, 300, 400, 500, 650, 800, 1000, 1300, 1600, 2000];
      return a.filter(function (x) {
        if (x >= top) return false;
        for (var i = 0; i < goal; i++) if (Math.abs(m.T[i] - x) < top * 0.04) return false;
        return true;
      });
    }
    function nextStop(m, goal, n) {
      var a = stopsOf(m, goal);
      for (var i = 0; i < a.length; i++) if (a[i] > n) return a[i];
      return 0;
    }
    function say(m, goal, n) {
      var x = nextStop(m, goal, n), go = x ? (t("toStar") !== "toStar" ? t("toStar", { n: fmt(x - n) }) : "★ " + t("toGoShort", { n: fmt(x - n) })) : "";
      if (!n) return go || t("letsGo") || "Let’s go!";
      return go || fmt(n);
    }
    var CHECK = '<svg width="14" height="14" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/></svg>';

    // ---------- the big card (grade page)
    function cardHTML(ctx, m, s, from) {
      var goal = s.goal, top = m.T[goal], reached = m.total >= top, got = Math.max(m.got, s.got), tn = todayOf(ctx.g), h = "";
      h += '<div class="lv-head">' + medal(got - 1, 64) + '<div class="lv-hd"><p class="lv-sub">' + t("yourRank", { name: ctx.name })
        + '</p><p class="lv-title">' + name(got - 1) + '</p></div><p class="lv-cnt"><b class="lv-num">' + fmt(from) + "</b><span>"
        + t("correct") + "</span>" + (tn ? "<i>" + t("todayPlus", { n: fmt(tn) }) + "</i>" : "") + "</p></div>";
      var p0 = top ? Math.min(100, from / top * 100) : 0;
      h += '<div class="lv-track"><div class="lv-in"><div class="lv-bar"><i class="lv-fill" style="width:' + p0.toFixed(1) + '%"></i></div>'
        + '<span class="lv-pin' + (p0 < 12 ? " l" : p0 > 82 ? " r" : "") + '" style="left:' + p0.toFixed(1) + '%"><b></b></span>';
      var ns = nextStop(m, goal, m.total);
      //  the next star is always shown; close to the dot it sits a little to the right so the two do not overlap
      if (ns) h += '<span class="lv-st" style="left:' + Math.min(96, Math.max(ns / top * 100, p0 + 5)).toFixed(1) + '%">' + STAR + '</span>';
      for (var i = goal === FIRST_GOAL ? 0 : FIRST_GOAL; i < goal; i++) {
        var at = m.T[i] / top * 100;
        h += '<span class="lv-mk' + (m.total >= m.T[i] ? " on" : "") + (i % 2 ? " lo" : "") + '" style="left:' + at.toFixed(1) + '%"><em>' + chest(m.total >= m.T[i]) + '</em><small>'
          + name(i) + '<span class="c"><br>' + fmt(m.T[i]) + "</span></small></span>";
      }
      h += '</div><span class="lv-flag' + (reached ? " got" : "") + '">' + medal(goal, 46) + "</span></div>";
      h += '<div class="lv-ends"><span>' + t("start") + '</span><span class="lv-goalname"><b>' + name(goal) + "</b><small>"
        + (lapText(goal) ? lapText(goal) + " · " : "") + fmt(top) + "</small></span></div>";
      if (EXAM) {   // the big goal: Exam Ready
        var R = m.T[5], pr = R ? Math.min(100, Math.floor(m.total / R * 100)) : 0;
        h += '<p class="lv-exam"><span>' + t("ex_toReady", { t: name(5) }) + '</span><b>' + pr + '%</b><span class="lv-eb"><i style="width:' + pr + '%"></i></span></p>';
      }
      if (!reached) h += '<p class="lv-rest">' + t("more", { n: fmt(top - m.total), t: name(goal) }) + "</p>";
      else if (goal + 1 < TIERS.length) h += '<button type="button" class="lv-up">' + t("reachedBtn") + "</button>";
      else h += '<p class="lv-rest"><b>' + t("allDone") + "</b></p>";
      return h + ladderHTML(ctx, m, got, goal);
    }

    // ---------- ranking ladder: top rank first, "You" row where you stand
    //  Ranks up to the current goal are shown. Above it, one locked row:
    //  far from the goal it only says more ranks follow; one rank before the goal it reveals the next rank's name,
    //  so a new target is waiting before the current one is reached.
    var LOCK = '<svg width="30" height="30" viewBox="0 0 64 64" aria-hidden="true" focusable="false"><circle cx="32" cy="34" r="22" fill="#ece7df"/>'
      + '<rect x="21" y="31" width="22" height="16" rx="3" fill="#b3aa9e"/><path d="M25 31v-5a7 7 0 0 1 14 0v5" fill="none" stroke="#b3aa9e" stroke-width="4"/></svg>';
    function ladderHTML(ctx, m, got, goal) {
      var h = '<div class="lv-ladder"><p class="lv-lh">' + t("ranks") + "</p><ol>", you = false, nextShown = false;
      var top = Math.min(TIERS.length - 1, Math.max(FIRST_GOAL, got, goal || 0));
      if (top < TIERS.length - 1) {
        if (got >= top) h += '<li class="lock peek"><span class="md">' + LOCK + '</span><span class="n">' + name(top + 1)
          + "<small>" + t("unlocksAfter", { t: name(top) }) + '</small></span><span class="r">' + fmt(m.T[top + 1]) + '</span><span class="s"></span></li>';
        else h += '<li class="lock"><span class="md">' + LOCK + '</span><span class="n">' + t("moreAfter", { t: name(top) })
          + '</span><span class="r"></span><span class="s"></span></li>';
      }
      function youRow() {
        return '<li class="you"><span class="md"><span class="dot"></span></span><span class="n">' + t("you") + '</span><span class="r">'
          + fmt(m.total) + "</span><span class=\"s\"></span></li>";
      }
      for (var i = top; i >= 0; i--) {
        var done = i < got;
        if (done && !you) { h += youRow(); you = true; }
        var cls = done ? "done" : "", tag = "";
        if (done) tag = CHECK + '<span class="tx">' + t("reached") + "</span>";
        else if (i === got) { cls = "next"; tag = t("toGoShort", { n: fmt(Math.max(0, m.T[i] - m.total)) }); nextShown = true; }
        h += '<li class="' + cls + '"><span class="md">' + medal(i, 30, !done && i !== got) + '</span><span class="n">' + name(i)
          + (lapText(i) ? "<small>" + lapText(i) + "</small>" : "") + '</span><span class="r">' + fmt(m.T[i]) + '</span><span class="s">' + tag + "</span></li>";
      }
      if (!you) h += youRow();
      return h + '</ol><p class="lv-how">' + t("how", { name: ctx.name, n: fmt(m.N) }) + "</p></div>";
    }

    // ---------- small strip (skill page) and tiles (subject page)
    function miniHTML(ctx, m, s) {
      var got = Math.max(m.got, s.got), goal = s.goal, top = m.T[goal], p = top ? Math.min(100, m.total / top * 100) : 0;
      return medal(got - 1, 38) + '<span class="t"><small>' + t("rankOf", { name: ctx.name }) + "</small><b>" + name(got - 1) + "</b></span>"
        + '<span class="br"><i style="width:' + p.toFixed(1) + '%"></i></span><span class="c">'
        + (m.total >= top ? name(goal) + " " + CHECK : t("toGo", { n: fmt(top - m.total), t: name(goal) })) + "</span>";
    }
    function tileHTML(m, s) {
      var got = Math.max(m.got, s.got), top = m.T[s.goal], p = top ? Math.min(100, m.total / top * 100) : 0;
      if (!m.total) return '<span class="lv-t0">' + t("notStarted") + "</span>";
      return '<span class="lv-t">' + medal(got - 1, 20) + name(got - 1) + '</span><span class="lv-tb"><i style="width:' + p.toFixed(1) + '%"></i></span>';
    }

    // ---------- popups
    function confetti() {
      if (reduced) return "";
      var cols = ["#d6453b", "#d39b12", "#2f6fc4", "#1f8a5b", "#b4783f"], cf = "";
      for (var i = 0; i < 28; i++) cf += '<i style="left:' + (Math.random() * 100).toFixed(1) + "%;background:" + cols[i % 5] + ";animation-delay:" + (Math.random() * .6).toFixed(2) + 's"></i>';
      return '<div class="lv-cf">' + cf + "</div>";
    }
    function modal(html, buttons) {
      var el = document.createElement("div");
      el.className = "lv-pop"; el.setAttribute("role", "dialog"); el.setAttribute("aria-modal", "true");
      el.innerHTML = confetti() + '<div class="lv-pin2">' + html + '<p class="lv-btns"></p></div>';
      var row = el.querySelector(".lv-btns");
      function close() { if (el.parentNode) el.parentNode.removeChild(el); }
      buttons.forEach(function (b, i) {
        var bt = document.createElement("button");
        bt.type = "button"; bt.className = i ? "sub" : ""; bt.textContent = b.t;
        bt.onclick = function () { close(); if (b.f) b.f(); };
        row.appendChild(bt);
      });
      el.addEventListener("click", function (e) { if (e.target === el) close(); });
      document.body.appendChild(el);
      try { row.firstChild.focus(); } catch (e) {}
    }
    function popPass(i) {
      modal(medal(i, 96) + '<p class="lv-p1">' + t("levelUp") + '</p><p class="lv-p2">' + name(i) + '</p><p class="lv-p3">'
        + t("keepGoing", { t: name(i + 1) }) + "</p>", [{ t: t("yay") }]);
    }
    function popGoal(i, onYes) {
      var nx = i + 1 < TIERS.length ? '<p class="lv-ask">' + t("ask", { t: name(i + 1), l: lapText(i + 1) }) + "</p>" : "";
      modal(medal(i, 110) + '<p class="lv-p1">' + t("achieved") + '</p><p class="lv-p2">' + name(i) + "</p>" + nx,
        nx ? [{ t: t("goFor"), f: onYes }, { t: t("later") }] : [{ t: t("yay") }]);
    }

    // ---------- mount
    function ctxOf(el) {
      var units = [];
      try { units = JSON.parse(el.getAttribute("data-lv-units")) || []; } catch (e) {}
      return { el: el, g: el.getAttribute("data-lv"), name: el.getAttribute("data-lv-name") || "",
               mode: el.getAttribute("data-lv-mode") || "card",
               units: units.map(function (a) { return { k: a[0], sets: a[1] || 5, per: a[2] || PER_SET }; }) };
    }
    var popped = false;
    function draw(ctx) {
      var s = st(ctx.g), m = measure(ctx.units, s.goal);
      if (!m.N) return;
      if (ctx.mode === "tile") { ctx.el.innerHTML = tileHTML(m, s); return; }
      if (ctx.mode === "mini") ctx.el.innerHTML = miniHTML(ctx, m, s);
      if (ctx.mode === "card") {
        var sig = m.total + "|" + s.goal + "|" + todayOf(ctx.g);
        if (ctx.sig !== sig) {
          ctx.sig = sig;
          var from = Math.min(m.total, s.seen || 0);
          ctx.el.innerHTML = cardHTML(ctx, m, s, from);
          grow(ctx.el, from, m.total, m.T[s.goal], m, s.goal);
          var up = ctx.el.querySelector(".lv-up");
          if (up) up.onclick = function () { popGoal(s.goal, function () { next(ctx); }); };
        }
        s.seen = m.total;
      }
      // a new rank was reached: celebrate once (card or mini, not tiles)
      if (m.got > (s.got || 0)) {
        var i = m.got - 1, goal = s.goal;
        s.got = m.got;
        if (!popped) {
          popped = true;
          setTimeout(function () {
            popped = false;
            if (i === goal) popGoal(i, function () { next(ctx); }); else popPass(i);
          }, ctx.mode === "card" ? 1700 : 300);
        }
      }
      save(ctx.g, s);
    }
    function next(ctx) {
      var s = st(ctx.g);
      if (s.goal + 1 < TIERS.length) s.goal++;
      s.seen = 0;
      save(ctx.g, s);
      ctx.sig = "";
      draw(ctx);
    }
    function grow(root, from, to, top, m, goal) {
      var fill = root.querySelector(".lv-fill"), pin = root.querySelector(".lv-pin"), tag = pin && pin.querySelector("b"),
          num = root.querySelector(".lv-num"), pct = (top ? Math.min(100, to / top * 100) : 0).toFixed(1) + "%";
      var end = say(m, goal, to), moved = to > from && !reduced;
      if (tag) tag.textContent = to > from ? "+" + fmt(to - from) : end;
      setTimeout(function () {
        if (fill) fill.style.width = pct;
        if (pin) { pin.style.left = pct; if (moved) pin.classList.add("walk"); }
        if (tag) tag.className = "show";
        if (pin) setTimeout(function () {   // arrived: hop, and say how far the next star is
          pin.classList.remove("walk");
          var p = top ? to / top * 100 : 0;
          pin.classList.toggle("l", p < 12); pin.classList.toggle("r", p > 82);
          if (moved) { pin.classList.add("hop"); setTimeout(function () { pin.classList.remove("hop"); }, 700); }
          if (tag) tag.textContent = end;
        }, moved ? 1450 : 0);
        if (!num) return;
        if (reduced || to === from) { num.textContent = fmt(to); return; }
        var t0 = null;
        function step(ts) {
          if (!t0) t0 = ts;
          var k = Math.min(1, (ts - t0) / 1400), e = 1 - Math.pow(1 - k, 3);
          num.textContent = fmt(Math.round(from + (to - from) * e));
          if (k < 1) requestAnimationFrame(step);
          else num.className = "lv-num pop";
        }
        requestAnimationFrame(step);
      }, 250);
    }

    var list = null;
    function refresh() {
      if (!list) {
        if (document.querySelector('[data-lv-kind="exam"]')) examMode();
        list = Array.prototype.map.call(document.querySelectorAll("[data-lv]"), ctxOf);
      }
      list.forEach(draw);
    }
    function clear(g) {
      var s = rd("ws:lv", {}); delete s[g]; delete s[g + "#ex"]; wr("ws:lv", s);
      var sum = rd("ws:sum", {});
      Object.keys(sum).forEach(function (k) { if (k.indexOf(g + "-") === 0) delete sum[k]; });
      wr("ws:sum", sum);
      var day = rd("ws:day", {});
      Object.keys(day).forEach(function (d) { delete day[d][g]; });
      wr("ws:day", day);
      (list || []).forEach(function (c) { c.sig = ""; });
    }
    return { refresh: refresh, clear: clear };
  })();

  // ------------------------------------------------------------ quiz
  function cols(cs) {
    var mx = 0;
    for (var i = 0; i < cs.length; i++) {
      var s = String(cs[i]).replace(/<[^>]*>/g, "");
      if (s.length > mx) mx = s.length;
    }
    return mx <= 12 ? " sn-c2" : "";
  }
  function shuffle(a) {
    for (var i = a.length - 1; i > 0; i--) {
      var j = Math.floor(Math.random() * (i + 1)), x = a[i]; a[i] = a[j]; a[j] = x;
    }
    return a;
  }

  function Quiz(root, data) {
    var self = this;
    this.root = root;
    this.title = data.title || t("practice");
    this.key = data.key || location.pathname + root.getAttribute("data-quiz");
    this.grade = data.grade || "";
    this.all = data.items || [];
    this.mix = data.mix || null;
    var sm = !this.mix && /^s(\d+)$/.exec(root.getAttribute("data-quiz") || "");
    if (sm) this.all.forEach(function (it, i) { if (!it.id) it.id = sm[1] + "-" + i; if (it.ii == null) it.ii = i; });   // so missed questions in a set come back first in the round
    this.cum = data.cum || (this.mix ? this.mix.key : "");     // unit key: every round adds to the correct answers on this skill                              // 10-question round (picked from every set)
    this.lockAll = data.lockAll || null;                      // measure these for the card height
    this.minH = 0;
    this.timer = null;
    this.shell();
    if (!this.resume()) this.begin(this.all);
    // the round on top is measured at once; the sets further down when the page is idle
    if (this.mix || !window.requestIdleCallback) setTimeout(function () { self.lock(); }, 0);
    else requestIdleCallback(function () { self.lock(); }, { timeout: 2000 });
    try { if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { self.lock(); }); } catch (e) {}
    window.addEventListener("load", function () { self.lock(); });
    var rt = null;
    window.addEventListener("resize", function () {
      clearTimeout(rt);
      rt = setTimeout(function () { self.lock(true); }, 200);
    });
  }

  Quiz.prototype.shell = function () {
    var self = this;
    this.root.innerHTML = '<div class="sn-quiz-h"><span class="t"></span><span class="sn-done" hidden></span>'
      + '<span class="sn-tally" hidden><span class="o">' + svgMark(true) + '<b>0</b></span><span class="x">' + svgMark(false) + '<b>0</b></span></span>'
      + '<span class="n"></span></div>'
      + '<div class="sn-quiz-b"><div class="sn-stage">'
      + '<div class="sn-q"></div><div class="sn-choices"></div></div><div class="sn-fb" hidden></div></div>';
    this.root.querySelector(".sn-quiz-h .t").textContent = this.title;
    // ranking button (class rankings by country and state; the country of this page, this unit)
    if (window.WS_RK) {
      var rk = document.createElement("a");
      rk.className = "sn-rk";
      rk.href = window.WS_RK + (/[?&]fd=/.test(window.WS_RK) ? "" : "&k=" + encodeURIComponent("https://www.apu2.com" + location.pathname)) + "&src=b";   // fd: this unit's field in every country; src=b: together and on my own
      rk.target = "_blank"; rk.rel = "noopener";
      rk.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 3h10v3h3v2a5 5 0 0 1-4.6 5A5 5 0 0 1 13 15.9V18h3v3H8v-3h3v-2.1A5 5 0 0 1 8.6 13 5 5 0 0 1 4 8V6h3Zm-1 5a3 3 0 0 0 1 2.2V8Zm12 0h-1v2.2A3 3 0 0 0 18 8Z" fill="#d4a017"/></svg><span></span>';
      rk.querySelector("span").textContent = t("rankBtn");
      var hd = this.root.querySelector(".sn-quiz-h"), br = document.createElement("i");
      br.className = "sn-br";
      hd.appendChild(rk); hd.appendChild(br);
      var pre = function () { prefetchRank(rk.href); };
      rk.addEventListener("pointerenter", pre); rk.addEventListener("focus", pre);
      try { rk.addEventListener("touchstart", pre, { passive: true }); } catch (e) { rk.addEventListener("touchstart", pre); }
    }
    // start over at any time (shown once a question is answered)
    var re = document.createElement("button");
    re.type = "button"; re.className = "sn-re"; re.hidden = true;
    re.title = t("rsReset"); re.setAttribute("aria-label", t("rsReset"));
    re.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 12a8 8 0 1 0 2.4-5.7"/><path d="M4 4v5h5"/></svg><span></span>';
    re.querySelector("span").textContent = t("rsReset");
    this.root.querySelector(".sn-quiz-h .n").insertAdjacentElement("afterend", re);
    re.addEventListener("click", function () { self.restart(); });
    this.eRe = re;
    if (this.mix) {                                             // the number of questions (10; tap to pick another)
      var ns = document.createElement("label"), sel = document.createElement("select");
      ns.className = "sn-nq";
      sel.setAttribute("aria-label", t("nq", { n: "" }).replace(/\s+/g, " ").trim());
      MIX_NS.forEach(function (v) { var o = document.createElement("option"); o.value = v; o.textContent = nqText(v); sel.appendChild(o); });
      sel.value = String(this.mix.cnt || 10);
      sel.addEventListener("change", function () {
        var v = +sel.value;
        wr("ws:mxn", v); self.mix.cnt = v;
        self.root.querySelector(".sn-quiz-h .t").textContent = n10(self.title, v);
        gaEv("quiz_count", { questions: v });
        self.restart();
      });
      ns.appendChild(sel);
      this.root.querySelector(".sn-quiz-h .t").textContent = n10(this.title, this.mix.cnt || 10);
      re.insertAdjacentElement("afterend", ns);
      this.eNs = sel;
    }
    this.eN = this.root.querySelector(".sn-quiz-h .n");
    this.eDone = this.root.querySelector(".sn-done");
    this.mark();
    this.eBar = this.root.querySelector(".sn-bar i") || document.createElement("i");
    this.eTl = this.root.querySelector(".sn-tally");
    this.eTo = this.root.querySelector(".sn-tally .o b");
    this.eTx = this.root.querySelector(".sn-tally .x b");
    this.eStage = this.root.querySelector(".sn-stage");
    this.eQ = this.root.querySelector(".sn-q");
    this.eC = this.root.querySelector(".sn-choices");
    this.eFb = this.root.querySelector(".sn-fb");
    this.eFb.addEventListener("click", function () { self.next(); });
    this.root.addEventListener("keydown", function (ev) {
      if (!CONFIG.flow.keys) return;
      if (ev.key === "Enter" || ev.key === " ") {
        if (!self.eFb.hidden) { ev.preventDefault(); self.next(); }
        return;
      }
      var k = "1234".indexOf(ev.key);
      if (k >= 0 && self.eFb.hidden && !self.fig) {
        var b = self.eC.children[k];
        if (b && !b.disabled) { ev.preventDefault(); b.click(); }
      }
    });
  };

  // 高さは 組ごと（下の groupH）。図の ない ふつうの 問題は 低い まま（スマホで「次へ」が 見える）
  // long passages (SAT, reading) read better left-aligned; short questions stay centred
  function qCls(q) { return String(q).replace(/<svg[\s\S]*?<\/svg>|<table[\s\S]*?<\/table>|<[^>]+>/gi, "").replace(/\s+/g, " ").length > 140 ? "sn-q sn-long" : "sn-q"; }
  function figOf(it) { return /<svg|<img|<table|qfig/i.test(it.q + " " + (it.c || []).join(" ")); }
  // 3つの 組：図の ある 問題（hF）、文が 長くて 高い 問題（hT：ふつうの 問題の まん中の 高さの 1.35倍 より 高い）、ふつう（hP）。
  // 組ごとに いちばん 高い ものに そろえる。ふつうの 問題どうしは 高さが 変わらない
  Quiz.prototype.groupH = function (A, H) {
    var P = [], k;
    for (k = 0; k < A.length; k++) if (!figOf(A[k])) P.push(H[k]);
    P.sort(function (a, b) { return a - b; });
    var med = P.length ? P[Math.floor(P.length / 2)] : 0, g = this.grp = {};
    for (k = 0; k < A.length; k++) {
      var key = figOf(A[k]) ? "hF" : H[k] > med * 1.35 ? "hT" : "hP";
      g[A[k].q] = key;
      if (H[k] > (this[key] || 0)) this[key] = H[k];
    }
  };
  Quiz.prototype.fitH = function (it) {
    if (!it) return;
    if (it.fig) {                                            // a figure question has its own height
      this.eStage.style.minHeight = this.hG ? this.hG + "px" : "";
      this.hG = Math.max(this.hG || 0, this.eStage.scrollHeight);
      return;
    }
    var g = (this.grp && this.grp[it.q]) || (figOf(it) ? "hF" : "hP"), h0 = this[g] || 0;
    this.eStage.style.minHeight = h0 ? h0 + "px" : "";
    var h = this.eStage.scrollHeight;
    if (h > h0) { this[g] = h; this.eStage.style.minHeight = h + "px"; }
    if ((this[g] || 0) > this.minH) this.minH = this[g];
  };
  // measure every question once so the card height never jumps
  Quiz.prototype.lock = function (reset) {
    var L = this.lockAll || this.all;
    if (!L.length) return;
    var w = this.root.offsetWidth;
    if (!w) return;
    if (reset) { this.minH = 0; this.eStage.style.minHeight = ""; }
    if (this.lockedW === w && this.minH && !reset) return;
    this.lockedW = w;
    var probe = document.createElement("div");
    probe.className = "sn-quiz";
    probe.style.cssText = "position:absolute;left:-99999px;top:0;visibility:hidden;pointer-events:none;box-sizing:border-box;width:" + w + "px;";
    document.body.appendChild(probe);
    // every question and its answer box at once, then one read (one layout instead of two per question)
    var max = 0, out = [], mk = svgMark(false);
    for (var i = 0; i < L.length; i++) {
      var it = L[i], html = "";
      for (var k = 0; k < it.c.length; k++) html += '<button type="button">' + it.c[k] + "</button>";
      out.push('<div class="sn-quiz-b"><div class="sn-bar"><i></i></div><div class="sn-stage"><div class="' + qCls(it.q) + '">'
        + it.q + '</div><div class="sn-choices' + cols(it.c) + '">' + html + "</div></div></div>"
        + '<div class="sn-quiz-b"><div class="sn-fb ng" style="position:static"><div class="sn-fb-in"><div class="sn-fb-body">'
        + '<div class="sn-fb-mk">' + mk + '</div><p class="sn-fb-t">' + t("ng") + '</p><p class="sn-fb-a">'
        + t("ans") + " <b>" + it.c[it.a] + "</b></p>" + (it.e ? '<div class="sn-exp">' + it.e + "</div>" : "")
        + '</div><button type="button" class="sn-next">' + t("next") + "</button></div></div></div>");
    }
    probe.innerHTML = out.join("");
    var E = probe.querySelectorAll(".sn-stage,.sn-fb"), H = [];
    for (var j = 0; j < L.length; j++) {             // the taller of the question and its answer box
      H.push(Math.max(E[2 * j].offsetHeight, E[2 * j + 1].offsetHeight));
      if (H[j] > max) max = H[j];
    }
    probe.parentNode.removeChild(probe);
    if (reset) { this.hP = 0; this.hT = 0; this.hF = 0; }
    this.groupH(L, H);
    if (max > this.minH) this.minH = max;
    if (this.items && this.items[this.i] && !this.ended) this.fitH(this.items[this.i]);
    else if (!this.eStage.style.minHeight) this.eStage.style.minHeight = this.hP + "px";
  };

  // done mark on the header: a check and the best score (gold when all correct)
  var CHECK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>';
  Quiz.prototype.mark = function () {
    var d = get(this.key), e = this.eDone;
    if (!e) return;
    if (this.mix) {
      var m = mixGet(this.mix.key); d = m.r ? { o: m.b, t: 10 } : null;
      this.rankPill(m, this.rkWaiting ? { wait: 1 } : this.rkHold && this.liveP ? { p: this.liveP } : null);
    }
    if (!d) { e.hidden = true; return; }
    e.innerHTML = CHECK + d.o + " / " + d.t;
    e.className = "sn-done" + (d.o === d.t ? " full" : "");
    e.title = t("best", { o: d.o, t: d.t });
    e.hidden = false;
  };

  // the 10-question round: the gold Ranking button (ws.css .sn-mix .sn-rk) says where you stand, live
  //   live = null / { left: questions to go, p: estimate now, up: went up, wait: counting }
  var UPA = '<svg class="ar" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 19V6M6 11l6-6 6 6"/></svg>';
  function bnum(s) { return "<em>" + esc(s).replace(/\d+/, "<b>$&</b>") + "</em>"; }
  Quiz.prototype.rankPill = function (m, live) {
    var a = this.root.querySelector(".sn-quiz-h .sn-rk");
    if (!a) return;
    var sp = a.querySelector("span"), p = m && m.p ? m.p : 0, h, on = false;
    if (live && live.wait) h = esc(t("rkWait")) + '<i class="dots"><i>.</i><i>.</i><i>.</i></i>';
    else if (live && live.p) { h = (live.up ? UPA : "") + bnum(t("rkLive", { p: live.p })); on = true; }
    else if (live && live.left > 0 && !p) h = bnum(t("rkLeft", { n: live.left }));
    else if (p) { h = (T.rkNow ? "<small>" + esc(t("rkNow")) + "</small>" : "") + bnum(t("mixCardP", { p: p })); on = true; }
    else h = esc(t("rankBtn"));                              // no rank yet: just "Ranking" (the header is one row)
    if (sp.innerHTML !== h) sp.innerHTML = h;
    a.title = t("mixRank");
    a.setAttribute("aria-live", "polite");
    a.className = "sn-rk" + (on ? " on" : "") + (this.rkAnim ? " " + this.rkAnim : "");
  };
  // move it for a moment (adding the class again starts the animation again)
  Quiz.prototype.rankBump = function (kind) {
    var a = this.root.querySelector(".sn-quiz-h .sn-rk"), self = this;
    if (!a) return;
    a.classList.remove("up", "pub");
    void a.offsetWidth;
    a.classList.add(kind);
    this.rkAnim = kind;
    clearTimeout(this.rkT);
    this.rkT = setTimeout(function () { self.rkAnim = ""; a.classList.remove(kind); }, kind === "pub" ? 1600 : 900);
  };
  // the estimate right now: your record + this round so far (same normal curve as sk_est in mq.php)
  function ncdf(x) {
    var tt = 1 / (1 + 0.2316419 * Math.abs(x)), d = 0.3989423 * Math.exp(-x * x / 2),
        q = d * tt * (0.3193815 + tt * (-0.3565638 + tt * (1.781478 + tt * (-1.821256 + tt * 1.330274))));
    return x > 0 ? 1 - q : q;
  }
  function skEst(v) { return Math.max(1, Math.min(99, Math.round(100 * (1 - ncdf((v - 620) / 130))))); }
  Quiz.prototype.liveRank = function (right) {
    if (!this.mix || !this.full || this.items.length !== 10 || !this.root.querySelector(".sn-quiz-h .sn-rk")) return;
    var st = mixGet(this.cum), n = this.items.length, done = this.i + 1, left = n - done;
    if (!st.p || st.sk < 0) {                                 // first time: questions to go, then "counting"
      if (left <= 0) this.rkWaiting = true;
      this.rankPill(st, left > 0 ? { left: left } : { wait: 1 });
      return;
    }
    var base = skOf(st), h = { h: st.h.slice() };
    addRound(h, this.ok, done);
    var p = Math.max(1, Math.min(99, st.p + skEst(skOf(h)) - skEst(base < 0 ? st.sk : base)));
    var up = right && p < (this.liveP || st.p);
    this.liveP = p;
    if (left <= 0) this.rkHold = true;                        // keep it until the server answers
    this.rankPill(st, { p: p, up: up });
    if (up) this.rankBump("up");
  };
  // open the ranking page sooner: fetch it once when the button is touched
  var rkPre = false;
  function prefetchRank(u) {
    if (rkPre || !u) return;
    rkPre = true;
    try { var l = document.createElement("link"); l.rel = "prefetch"; l.href = u; document.head.appendChild(l); } catch (e) { /* old browsers */ }
  }

  Quiz.prototype.begin = function (items) {
    this.items = items.slice();
    this.full = items === this.all;                         // a whole round (not only the misses again)
    this.i = 0; this.ok = 0; this.streak = 0; this.miss = []; this.ended = false;
    this.ans = []; this.ms = 0;                                 // for the anonymous "where do I stand" count
    this.started = false; this.logged = false;                  // every try is counted (a=play), see logPlay
    if (QUIZZES.indexOf(this) < 0) QUIZZES.push(this);
    this.liveP = 0; this.rkHold = false; this.rkWaiting = false;
    if (this.mix && this.eDone) this.mark();
    this.segs();
    this.tally();
    if (!restoring) { this.unsave(); this.draw(); }
  };
  var restoring = false;
  // the progress bar as one block per question: green right, red wrong, the current one light
  Quiz.prototype.segs = function () {
    var bar = this.root.querySelector(".sn-bar"), n = this.items.length;
    if (!bar) return;
    Array.prototype.forEach.call(bar.querySelectorAll("b"), function (b) { b.parentNode.removeChild(b); });
    bar.className = "sn-bar" + (n > 1 && n <= 20 ? " seg" : "");
    if (n > 20) return;
    for (var k = 0; k < n; k++) bar.appendChild(document.createElement("b"));
  };
  Quiz.prototype.tally = function (pop) {
    if (!this.eTo) return;
    var on = this.ans.length > 0 && !this.ended, hd = this.root.querySelector(".sn-quiz-h");
    if (hd) { hd.style.boxSizing = on ? "border-box" : ""; hd.style.height = on ? (hd.style.height || hd.offsetHeight + "px") : ""; }   // while answering, the header keeps its height (nothing below jumps)
    this.eTl.hidden = !on;
    this.root.classList.toggle("sn-run", on);
    this.root.classList.toggle("sn-pre", !this.ans.length && !this.ended);   // before the first answer: the number of questions instead of "1 / 10"
    if (this.eNs && this.full && MIX_NS.indexOf(this.items.length) >= 0) this.eNs.value = String(this.items.length);       // while answering: no Quiz together / Ranking buttons, just the tally and n / 10
    if (this.eDone) this.eDone.style.display = on ? "none" : "";
    this.eTo.textContent = this.ok;
    this.eTx.textContent = this.miss.length;
    if (pop && !reduced) {
      var e = pop === "o" ? this.eTo.parentNode : this.eTx.parentNode;
      e.classList.remove("pop"); void e.offsetWidth; e.classList.add("pop");
    }
  };
  Quiz.prototype.seg = function (k, cls) {
    var b = this.root.querySelectorAll(".sn-bar b")[k];
    if (b) b.className = cls;
  };
  // ------------------------------------------------------------ carry on later
  //  wsr:<key> = { ids, i, ok, ans, miss, ms, full, at }: a round left part-way is there again for a day
  var RESUME_MS = 24 * 3600000;
  Quiz.prototype.save = function () {
    if (!this.items.length || !this.items[0].id || this.i + 1 >= this.items.length) return this.unsave();
    wr("wsr:" + this.key, { ids: this.items.map(function (it) { return it.id; }), i: this.i + 1, ok: this.ok, st: this.streak,
       ans: this.ans, miss: this.miss.map(function (it) { return it.id; }), ms: this.ms, full: this.full ? 1 : 0, at: Date.now() });
  };
  Quiz.prototype.restart = function () {
    if (this.rsNote && this.rsNote.parentNode) this.rsNote.parentNode.removeChild(this.rsNote);
    if (this.started && !this.ended && this.ans.length) this.logPlay(true);
    clearTimeout(this.timer);
    this.unsave();
    if (!this.eStage.querySelector(".sn-q")) {
      this.eStage.innerHTML = '<div class="sn-q"></div><div class="sn-choices"></div>';
      if (this.minH) this.eStage.style.minHeight = this.minH + "px";
    }
    this.eQ = this.eStage.querySelector(".sn-q");
    this.eC = this.eStage.querySelector(".sn-choices");
    if (this.mix) this.all = mixPick(this.mix);
    this.begin(this.all);
    gaEv("quiz_restart", { quiz_set: this.setName() });
  };
  Quiz.prototype.unsave = function () { try { localStorage.removeItem("wsr:" + this.key); } catch (e) {} };
  Quiz.prototype.resume = function () {
    var d = rd("wsr:" + this.key, null), self = this;
    if (!d || !d.ids || !(d.i > 0) || d.i >= d.ids.length || Date.now() - (d.at || 0) > RESUME_MS) return false;
    var pool = {}, items = [];
    (this.lockAll || this.all).concat(this.all).forEach(function (it) { if (it.id) pool[it.id] = it; });
    (this.mix ? [].concat.apply([], this.mix.sets) : MORE.sets[this.setNo()] || []).forEach(function (it) { if (it.id) pool[it.id] = it; });
    if (window.FIGQ) d.ids.forEach(function (id) { if (/^f\./.test(id) && !pool[id]) pool[id] = FIGQ.item(id) || undefined; });
    for (var k = 0; k < d.ids.length; k++) { if (!pool[d.ids[k]]) return false; items.push(pool[d.ids[k]]); }
    if (d.full) this.all = items;
    restoring = true;
    try { this.begin(d.full ? this.all : items); } finally { restoring = false; }
    this.i = d.i; this.ok = d.ok || 0; this.streak = d.st || 0; this.ans = d.ans || []; this.ms = d.ms || 0;
    this.miss = (d.miss || []).map(function (id) { return pool[id]; }).filter(Boolean);
    this.started = true;
    for (k = 0; k < this.i; k++) this.seg(k, this.ans[k] === "1" ? "ok" : "ng");
    this.tally();
    // no note above the quiz: the header already shows 2 / 10 and Start over
    gaEv("quiz_resume", { quiz_set: this.setName(), questions: items.length, at: this.i });
    if (this.mix) { this.i--; this.liveRank(this.ans[this.i] === "1"); this.i++; }
    this.draw();
    return true;
  };

  Quiz.prototype.draw = function () {
    if (this.i >= this.items.length) return this.done();
    var self = this, it = this.items[this.i], n = this.items.length;
    clearTimeout(this.timer);
    FX.clear(this.root);
    this.eFb.hidden = true;
    this.eFb.className = "sn-fb";
    this.eFb.innerHTML = "";
    this.eN.textContent = (this.i + 1) + " / " + n;
    this.eBar.style.width = (this.i / n * 100) + "%";
    this.seg(this.i, "cur");
    if (this.eRe) this.eRe.hidden = this.i === 0;
    this.eQ.innerHTML = it.q;
    this.eQ.className = qCls(it.q);
    this.eC.className = "sn-choices" + cols(it.c);
    this.eC.innerHTML = "";
    this.fig = null;
    if (it.fig) {                                            // answered by moving the figure (fig-num.js)
      this.opts = [];
      this.eC.className = "sn-choices fig";
      this.fig = FIGQ.mount(this.eC, it, function (right) { self.figHit(right); });
      this.fitH(it);
      this.shown = Date.now();
      if (this.i && this.eQ.getBoundingClientRect().top < 0) try { this.root.scrollIntoView({ behavior: reduced ? "auto" : "smooth", block: "start" }); } catch (e) {}
      return;
    }
    var opts = it.c.map(function (s, k) { return { t: s, ok: k === it.a, k: k }; });
    // choices that are picture labels (A-D, Net 1, Mix B) stay in order so they match the picture
    var labels = it.c.every(function (s) { return /^\s*(?:[A-H]|[A-Za-z]+ [A-H1-9])\s*$/.test(String(s).replace(/<[^>]+>/g, "")); });
    this.opts = labels ? opts.sort(function (x, y) {
      var a = String(x.t).replace(/<[^>]+>/g, "").trim(), b = String(y.t).replace(/<[^>]+>/g, "").trim();
      return a.localeCompare(b, "en", { numeric: true });
    }) : shuffle(opts);
    this.opts.forEach(function (o) {
      var b = document.createElement("button");
      b.type = "button";
      b.innerHTML = o.t;
      b.addEventListener("click", function () { self.hit(o.ok, b, o.k); });
      self.eC.appendChild(b);
    });
    this.fitH(this.items[this.i]);
    this.shown = Date.now();
  };

  Quiz.prototype.hit = function (right, clicked, k) {
    var self = this, it = this.items[this.i], F = CONFIG.flow;
    this.ms += Math.min(60000, Date.now() - (this.shown || Date.now()));
    this.ans.push(right ? "1" : k >= 0 && k < 6 ? String.fromCharCode(97 + k) : "0");
    if (!this.started) { this.started = true; gaEv("quiz_start", { quiz_set: this.setName(), quiz_kind: this.full ? "all" : "miss" }); }
    var btns = this.eC.querySelectorAll("button");
    Array.prototype.forEach.call(btns, function (b, k) {
      b.disabled = true;
      if (self.opts[k].ok) b.classList.add("ok");
    });
    if (right) { this.ok++; this.streak++; }
    else { clicked.classList.add("ng"); this.streak = 0; this.miss.push(it); }
    this.seg(this.i, right ? "ok" : "ng");
    this.tally(right ? "o" : "x");
    if (this.eRe) this.eRe.hidden = false;
    this.save();
    if (this.mix) this.liveRank(right);
    FX.answer(clicked, right, this.root, this.streak, !right || F.expOnCorrect || !F.autoNext, right && this.i === 0 && this.full);
    if (!right) {
      Array.prototype.forEach.call(btns, function (b, k) { if (self.opts[k].ok) FX.badge(b, true); });
    }
    if (right && F.autoNext && !F.expOnCorrect) {
      this.timer = setTimeout(function () { self.next(); }, F.okMs);
      return;
    }
    this.show(right, it);
  };

  // a figure question: the same score, ranking and effects as the others; the figure stays in view with the explanation under it
  Quiz.prototype.figHit = function (right) {
    var self = this, it = this.items[this.i], ex = it.ex(right), last = this.i + 1 >= this.items.length, box = this.eC.querySelector(".fq"), r = document.createElement("div");
    this.ms += Math.min(60000, Date.now() - (this.shown || Date.now()));
    this.ans.push(right ? "1" : "b");
    if (!this.started) { this.started = true; gaEv("quiz_start", { quiz_set: this.setName(), quiz_kind: this.full ? "all" : "miss" }); }
    if (right) { this.ok++; this.streak++; } else { this.streak = 0; this.miss.push(it); }
    this.seg(this.i, right ? "ok" : "ng");
    this.tally(right ? "o" : "x");
    if (this.eRe) this.eRe.hidden = false;
    this.save();
    if (this.mix) this.liveRank(right);
    gaEv("quiz_figure", { fig_type: it.id.split("~")[0].slice(2), fig_ok: right ? 1 : 0 });
    r.className = "fq-r " + (right ? "ok" : "ng");
    r.innerHTML = '<p><span class="k">' + t(right ? "ok" : "ng") + "</span> " + (right || it.c[0] === "✓" ? "" : t("ans") + " <b>" + it.c[0] + "</b>") + "</p>" + (ex && (!right || last) ? "<p>" + ex + "</p>" : "")
      + (right && !last ? "" : '<button type="button" class="sn-next">' + t(last ? "result" : "next") + "</button>");
    var tip = box.querySelector(".fq-t"), go = box.querySelector(".fq-b"), nx = r.querySelector(".sn-next");
    if (tip) box.removeChild(tip);
    if (go) box.removeChild(go);
    box.appendChild(r);
    FX.answer(box, right, this.root, this.streak, !right, right && this.i === 0 && this.full);
    if (nx) {
      nx.addEventListener("click", function (ev) { ev.stopPropagation(); self.next(); });
      try { nx.focus({ preventScroll: true }); } catch (e) {}
    }
    this.hG = Math.max(this.hG || 0, this.eStage.scrollHeight);
    if (right) this.timer = setTimeout(function () { self.next(); }, 1000);   // right: enjoy the figure for a moment, then go on by itself
  };

  Quiz.prototype.show = function (right, it) {
    var self = this, last = this.i + 1 >= this.items.length, ans = "";
    if (!right) for (var k = 0; k < this.opts.length; k++) if (this.opts[k].ok) { ans = this.opts[k].t; break; }
    this.eFb.className = "sn-fb " + (right ? "ok" : "ng");
    this.eFb.innerHTML = '<div class="sn-fb-in"><div class="sn-fb-body"><div class="sn-fb-mk">' + svgMark(right) + "</div>"
      + '<p class="sn-fb-t">' + t(right ? "ok" : "ng") + "</p>"
      + (ans ? '<p class="sn-fb-a">' + t("ans") + " <b>" + ans + "</b></p>" : "")
      + (it.e ? '<div class="sn-exp">' + it.e + "</div>" : "")
      + '</div><button type="button" class="sn-next">' + t(last ? "result" : "next") + "</button></div>";
    this.eFb.hidden = false;
    var nx = this.eFb.querySelector(".sn-next");
    nx.addEventListener("click", function (ev) { ev.stopPropagation(); self.next(); });
    try { nx.focus({ preventScroll: true }); } catch (e) { nx.focus(); }
    if (right && CONFIG.flow.autoNext) this.timer = setTimeout(function () { self.next(); }, CONFIG.flow.okMs + 900);
  };

  Quiz.prototype.next = function () {
    clearTimeout(this.timer);
    if (this.ended) return;
    this.i++;
    this.draw();
  };

  Quiz.prototype.done = function () {
    this.unsave();
    if (this.eRe) this.eRe.hidden = true;
    if (this.rsNote && this.rsNote.parentNode) this.rsNote.parentNode.removeChild(this.rsNote);
    this.logPlay();
    if (this.mix) return this.mixDone();
    var self = this, n = this.items.length, rate = n ? Math.round(this.ok / n * 100) : 0, prev = get(this.key);
    this.ended = true;
    clearTimeout(this.timer);
    if (n === this.all.length) put(this.key, this.ok, n);   // retrying only the misses is not recorded
    this.mark();
    this.tally();
    record(this.key, this.grade, this.ok, n);                // every correct answer counts toward the rank
    var skm = /^(.+)-(\d+)$/.exec(this.key);
    if (skm) meSave(skm[1], +skm[2], this.ok, n, n === this.all.length, this.ms);
    if (this.cum) keepMiss(this.cum, this.items, this.miss);
    var cst = null;
    if (this.cum && n === this.all.length) {                 // correct answers on this skill (the ranking compares this)
      cst = mixGet(this.cum);
      if (this.ms >= SOLO_FAST_MS * n) addRound(cst, this.ok, n);
      this.items.forEach(function (it) { if (it.id && cst.s.indexOf(it.id) < 0) cst.s.push(it.id); });
      mixPut(this.cum, cst);
    }
    this.eN.textContent = t("done");
    this.eBar.style.width = "100%";
    this.eFb.hidden = true;
    this.eFb.innerHTML = "";
    this.eStage.innerHTML = '<div class="sn-result">' + FX.starRow(FX.stars(this.ok, n)) + '<p class="sn-score">' + t("score", { o: this.ok, n: n }) + "</p>"
      + '<div class="sn-pos' + (cst ? " mx-pos" : "") + '" hidden></div>'
      + '<p class="sn-msg">' + t(rate === 100 ? "m100" : rate >= 80 ? "m80" : "mlow") + "</p>"
      + (this.miss.length ? '<button type="button" class="sn-again p" data-m="1">' + t("redoMiss", { n: this.miss.length }) + "</button>" : "")
      + '<button type="button" class="sn-again" data-m="0">' + t("redoAll") + "</button>"
      + '<div class="sn-after">'
      + (prev || cst ? '<p class="sn-best">' + (prev ? t("best", { o: prev.o, t: prev.t }) : "") + (prev && cst ? "<br>" : "")
                       + (cst ? skLine(cst) : "") + "</p>" : "")
      + (this.miss.length ? '<p class="rv-hint">' + t("rvHint") + "</p>" : "") + meLinkHtml() + "</div></div>";
    FX.finish(this.root, this.ok, n);
    redraw();
    if (n === this.all.length) { if (cst) this.mixStand(n); else this.stand(n); }
    Array.prototype.forEach.call(this.eStage.querySelectorAll(".sn-again"), function (btn) {
      btn.addEventListener("click", function () {
        self.eStage.innerHTML = '<div class="sn-q"></div><div class="sn-choices"></div>';
        self.eQ = self.eStage.querySelector(".sn-q");
        self.eC = self.eStage.querySelector(".sn-choices");
        if (self.minH) self.eStage.style.minHeight = self.minH + "px";
        if (btn.getAttribute("data-m") !== "1") self.all = self.fresh();
        self.begin(btn.getAttribute("data-m") === "1" ? self.miss : self.all);
      });
    });
  };

  // the "choose your area" line goes under the buttons (the rank line stays above)
  function afterRg(el) {
    var g = el.querySelector(".sn-rg"), r = el.parentNode, box = r && r.querySelector(".sn-after");
    if (!g || !box) return;
    var old = box.querySelector(".sn-rg");
    if (old) box.removeChild(old);
    box.insertBefore(g, box.firstChild);
    if (!el.textContent.replace(/\s+/g, "")) el.hidden = true;
  }
  // ------------------------------------------------------------ where do I stand
  //  A finished full set is sent once per device (no name, no account): score, time and the answer to each question.
  //  The server answers how many students did this set and how many scored higher.
  var SOLO_API = "/worksheets/api/mq.php", SOLO_MIN = 10, SOLO_FAST_MS = 800;   // SOLO_FAST_MS = MQ_FAST_MS in mq.php
  function plain(html) {
    var d = document.createElement("div");
    d.innerHTML = String(html).replace(/<rt>.*?<\/rt>/g, "");
    return (d.textContent || "").replace(/\s+/g, " ").trim();
  }
  // Country of the page, as the server counts it (Texas with the US, Ontario / BC with Canada, England as gb)
  function pageCC() {
    var m = /^\/worksheets\/([a-z-]+)\//.exec(location.pathname), c = m ? m[1] : "";
    return { "us-tx": "us", "ca-on": "ca", "ca-bc": "ca", "ca-ab": "ca", uk: "gb" }[c] || c;
  }
  function pageRg() {
    var m = /^\/worksheets\/([a-z-]+)\//.exec(location.pathname);
    return m ? ({ "us-tx": "TX", "ca-on": "ON", "ca-bc": "BC", "ca-ab": "AB" }[m[1]] || "") : "";
  }
  // the area chosen on this device (shared with Quiz together's waiting screen)
  function myRg(cc) { var a = rd("mq:area", null); return a && a.cc === cc && a.rg ? a.rg : ""; }
  // names of countries and areas: one shared list on eigo-duke.com (loaded only when a set is finished)
  var GEO_SRC = "https://www.eigo-duke.com/common/js/mq-geo.js?v=20261129a", geoWait = null;
  function geo(cb) {
    if (window.MQ_GEO) return cb(window.MQ_GEO);
    if (geoWait) return geoWait.push(cb);
    geoWait = [cb];
    var sc = document.createElement("script");
    sc.src = GEO_SRC; sc.async = true;
    sc.onload = sc.onerror = function () { var l = geoWait; geoWait = null; l.forEach(function (f) { f(window.MQ_GEO || null); }); };
    document.head.appendChild(sc);
  }
  function geoLi() {
    var l = (document.documentElement.lang || "en").toLowerCase();
    return /^zh-(cn|hans)/.test(l) ? 9 : /^zh/.test(l) ? 2 : /^ko/.test(l) ? 8 : /^id/.test(l) ? 10 : /^tr/.test(l) ? 11 : /^sv/.test(l) ? 12 : /^vi/.test(l) ? 13
         : /^de/.test(l) ? 3 : /^fr/.test(l) ? 4 : /^it/.test(l) ? 5 : /^es/.test(l) ? 6 : /^pt/.test(l) ? 7 : /^ja/.test(l) ? 0 : 1;
  }
  function esc(x) { return String(x).replace(/[&<>"']/g, function (m) { return "&#" + m.charCodeAt(0) + ";"; }); }
  function rgName(c, nm) {
    var p = String(nm).split("|"), li = geoLi();
    return p.length < 2 ? p[0] : ((c.nl || [0]).indexOf(li) >= 0 ? p[0] : p[1]);
  }
  //  GA4 events for every try (nothing new is sent to the DB: rankings still use the first full try, a=solo above):
  //  quiz_start, quiz_complete (first / repeat / miss) and quiz_abandon (the page was closed part-way).
  var QUIZZES = [];
  function gaEv(name, p) { try { if (window.gtag) window.gtag("event", name, p); } catch (e) { /* no GA */ } }
  Quiz.prototype.setName = function () { return this.mix ? "mix" : (this.root.getAttribute("data-quiz") || "set"); };
  Quiz.prototype.logPlay = function (part) {
    if (this.logged || !this.started) return;
    this.logged = true;
    var n = part ? this.ans.length : this.items.length, ok = part ? this.ans.filter(function (x) { return x === "1"; }).length : this.ok, kind;
    if (part) kind = "part";
    else if (!this.full) kind = "miss";
    else { var pl = rd("ws:played", {}); kind = pl[this.key] ? "repeat" : "first"; pl[this.key] = (pl[this.key] || 0) + 1; wr("ws:played", pl); }
    gaEv(part ? "quiz_abandon" : "quiz_complete", { quiz_set: this.setName(), quiz_kind: kind,
         score: ok, questions: n, percent: n ? Math.round(ok / n * 100) : 0, transport_type: "beacon" });
  };
  function partAll() { QUIZZES.forEach(function (q) { if (!q.ended && q.ans && q.ans.length) q.logPlay(true); }); }
  window.addEventListener("pagehide", partAll);              // closing or leaving the page part-way

  Quiz.prototype.stand = function (n) {
    var self = this, sent = rd("ws:sent", {}), rec = !sent[this.key] && this.ans.length === n;
    if (!window.fetch || !window.JSON) return;
    var cc = pageCC(), rg = myRg(cc) || pageRg();
    var body = { a: "solo", page: location.pathname, set: this.root.getAttribute("data-quiz"), title: this.title,
                 n: n, ok: this.ok, ms: this.ms, ans: this.ans.join(""), rec: rec ? 1 : 0, rg: rg };
    if (rec) body.qs = this.all.slice(0, 100).map(function (it) {
      return [plain(it.q).slice(0, 400), (it.c || []).slice(0, 8).map(function (c) { return plain(c).slice(0, 120); }),
              it.a, /<(svg|img)\b/i.test(it.q) ? 1 : 0];
    });
    // too fast (under 0.8 s a question on average): the server did not count this try
    var fast = rec && self.ms < SOLO_FAST_MS * n, ok = this.ok;
    fetch(SOLO_API, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) })
      .then(function (r) { return r.json(); })
      .then(function (j) {
        if (!j || !j.w) return;
        if (rec) { sent = rd("ws:sent", {}); sent[self.key] = 1; wr("ws:sent", sent); }
        var el = self.eStage.querySelector(".sn-pos");
        if (!el) return;
        geo(function (G) { draw(j.p, j.rg || "", G); });
        function draw(p, rgNow, G) {
          var c = G && j.cc && G.c[j.cc], lines = [];
          // one line: x = [players, top %, 1 if this is an estimate (few players yet)]
          function line(x, lab, kp, ke) {
            if (!x || !(x[1] > 0)) return;
            lines.push(x[2] ? t(ke, { c: lab, p: x[1] }) : t(kp, { c: lab, p: x[1], n: fmt(x[0]) }));
          }
          if (p) {
            if (c && rgNow) c.r.forEach(function (r) { if (r[0] === rgNow) line(p.r, rgName(c, r[1]), "soloC", "soloE"); });
            line(p.c, window.WS_CC || (c ? c.n[geoLi()] : ""), "soloC", "soloE");
            var k = lines.length; line(p.w, "", "soloW", "soloWE");
            if (lines.length > k && k) lines[k] = "<small>" + lines[k] + "</small>";
          }
          else {                                     // older server (no "p"): counts of this set only
            [[j.c, window.WS_CC || "", "soloC", "soloR"], [j.w, "", "soloW", "soloWR"]].forEach(function (L, i) {
              var all = (L[0] && L[0][0]) || 0, up = (L[0] && L[0][1]) || 0;
              if (all < 2 || (i === 0 && !L[1])) return;
              var x = all >= SOLO_MIN ? t(L[2], { c: L[1], p: Math.max(1, Math.ceil(100 * (up + 1) / all)), n: fmt(all) })
                                      : t(L[3], { c: L[1], r: up + 1, n: fmt(all) });
              lines.push(i && lines.length ? "<small>" + x + "</small>" : x);
            });
          }
          if (!lines.length && !fast) lines.push(t("soloOne"));
          if (fast) lines.push("<small>" + t("soloFast") + "</small>");
          var h = lines.join("<br>");
          var rr = p && p.rr;                        // the area's rank in its country (estimates until enough players)
          if (c && rgNow && rr && rr[0]) {
            var an = "", bn = "";
            c.r.forEach(function (r) { if (r[0] === rgNow) an = esc(rgName(c, r[1])); if (r[0] === rr[4]) bn = esc(rgName(c, r[1])); });
            if (an) h += '<span class="sn-rr">' + t("soloRR", { a: an, n: rr[1], k: rr[0] }) + "<small>"
              + (rr[0] === 1 ? t("soloRRTop", { a: an })
                 : t("soloRRUp", { a: an, b: bn, k2: rr[0] - 1, d: Math.max(0.1, Math.round(rr[5] - rr[3]) / 10).toFixed(1) })) + "</small></span>";
          }
          if (c && c.r && c.r.length > 1) {          // choose your area (once on this device)
            h += '<span class="sn-rg"><label>' + esc(c.lv[geoLi()]) + ' <select><option value="">' + esc(t("soloPick")) + "</option>"
              + c.r.map(function (r) { return '<option value="' + esc(r[0]) + '"' + (r[0] === rgNow ? " selected" : "") + ">" + esc(rgName(c, r[1])) + "</option>"; }).join("")
              + "</select></label>" + (rgNow ? "" : "<small>" + esc(t("soloRgN")) + "</small>") + "</span>";
          }
          el.innerHTML = h;
          el.hidden = false;
          var sel = el.querySelector(".sn-rg select");
          afterRg(el);
          if (sel) sel.addEventListener("change", function () {
            var v = sel.value;
            wr("mq:area", { cc: j.cc, rg: v });
            fetch(SOLO_API + "?a=pos&k=" + encodeURIComponent("https://www.apu2.com" + location.pathname) + "&ok=" + ok + "&qs=" + n
                  + "&cc=" + encodeURIComponent(j.cc) + "&rg=" + encodeURIComponent(v))
              .then(function (r) { return r.json(); })
              .then(function (q) { if (q && q.w) draw(q, v, G); })
              .catch(function () {});
          });
        }
      })
      .catch(function () {});
  };


  // ------------------------------------------------------------ 10-question round
  //  Two questions from each set, easy to hard. Missed questions come back first, then ones not seen yet.
  //  wsm:<unit key> = { b: best of 10, r: rounds, s: ids seen, m: ids missed, l: ids of the last round, p: top % last time,
  //                     h: [[correct, questions], …] newest first (rounds and sets, the last 50 answers or a little more),
  //                     sk: skill score the server counts (‰, -1 = not yet), cr: area it is counted in }
  //  Skill score = (correct in the last 50 answers + 12) / (answers + 20): a guess of 60% for 20 answers is mixed in,
  //  so one perfect round gives 730‰ (not the top). Five perfect rounds in a row give 886‰, and a mistake brings it down.
  // how many questions in a round: 10 unless the student picks another number (one choice for the whole site)
  var MIX_NS = [3, 5, 10, 20, 30, 50, 100];
  function mixN() { var v = rd("ws:mxn", 10); return MIX_NS.indexOf(v) >= 0 ? v : 10; }
  function plFix(s, n) {
    if (/^pl/.test(document.documentElement.lang || "") && n % 10 >= 2 && n % 10 <= 4 && (n % 100 < 12 || n % 100 > 14)) s = s.replace("pytań", "pytania");
    return s;
  }
  function nqText(n) { return plFix(t("nq", { n: n }), n); }
  function n10(s, n) { return n === 10 ? s : plFix(String(s).replace(/10/, n), n); }   // "Next 10 questions" -> "Next 5 questions"
  function mixGet(k) {
    var d = rd("wsm:" + k, null) || {};
    return { b: d.b || 0, r: d.r || 0, s: d.s || [], m: d.m || [], l: d.l || [], p: d.p || 0, h: d.h || [], sk: d.sk == null ? -1 : d.sk, cr: d.cr || "", d: d.d || 0 };
  }
  var SK_LAST = 50, SK_PRIOR = 20, SK_P0 = 0.6;
  function addRound(st, ok, n) {
    st.h.unshift([ok, n]);
    var a = 0;
    for (var i = 0; i < st.h.length; i++) { a += st.h[i][1]; if (a >= SK_LAST) { st.h = st.h.slice(0, i + 1); break; } }
  }
  function skOf(st) {
    var ok = 0, a = 0;
    for (var i = 0; i < st.h.length && a < SK_LAST; i++) {
      var take = Math.min(st.h[i][1], SK_LAST - a);
      ok += st.h[i][0] * take / st.h[i][1]; a += take;
    }
    return a ? Math.round(1000 * (ok + SK_PRIOR * SK_P0) / (a + SK_PRIOR)) : -1;
  }
  function skLine(st) {
    var a = 0; st.h.forEach(function (x) { a += x[1]; });
    var v = skOf(st);
    return v < 0 ? "" : t("mixSk", { s: Math.round(v / 10), n: Math.min(a, SK_LAST) });
  }
  function mixPut(k, d) { wr("wsm:" + k, d); }
  // ------------------------------------------------------------ my progress on the server (api/me.php, page /worksheets/me/)
  //  No name, no email: a secret key on this device (ws:me = {k, c}) and a transfer code (c) for other devices.
  //  Each finished quiz goes into a queue (ws:meq) and is sent when the network is there.
  //  The first time, the scores already on this device are sent with it (wsq: sets, wsm: rounds, ws:day).
  var ME_API = "/worksheets/api/me.php", meBusy = false, meRetry = 0;
  function meKey() { var d = rd("ws:me", null); return d && d.k ? d : null; }
  function mePost(body, cb) {
    if (!window.fetch || !window.JSON) return cb(null);
    fetch(ME_API, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body), keepalive: true })
      .then(function (r) { return r.ok ? r.json() : null; }).then(cb, function () { cb(null); });
  }
  function meImport() {
    var s = [], d = [], day = rd("ws:day", {}), i, k, m, v;
    try {
      for (i = 0; i < localStorage.length; i++) {
        k = localStorage.key(i);
        if ((m = /^wsq:(.+)-(\d+)$/.exec(k)) && (v = rd(k, null)) && typeof v.o === "number" && v.t > 0 && v.t <= 10) s.push([m[1], +m[2], v.o, v.t, 1]);
        else if ((m = /^wsm:(.+)$/.exec(k)) && (v = mixGet(m[1])).r > 0) s.push([m[1], 0, v.b, 10, v.r]);
      }
    } catch (e) { /* storage blocked */ }
    Object.keys(day).forEach(function (dt) {                      // [day, correct, grade key]
      Object.keys(day[dt] || {}).forEach(function (g) { var n = +day[dt][g] || 0; if (n) d.push([dt, n, g]); });
    });
    return { s: s.slice(0, 3000), d: d.slice(-600) };
  }
  function meHasLocal() { var x = meImport(); return x.s.length > 0 || x.d.length > 0; }
  // the key of this device; a new learner is made when force is set or there are scores on the device
  function meEnsure(force, cb) {
    var me = meKey();
    if (me) return cb(me);
    if (!force && !meHasLocal()) return cb(null);
    mePost({ a: "new", imp: meImport() }, function (r) {
      if (r && r.k) { wr("ws:me", { k: r.k, c: r.c }); return cb(meKey()); }
      cb(null);
    });
  }
  function meFlush() {
    var q = rd("ws:meq", []);
    if (meBusy || !q.length) return;
    meBusy = true;
    meEnsure(true, function (me) {
      if (!me) { meBusy = false; return; }
      var send = q.slice(0, 200);
      mePost({ a: "save", k: me.k, ev: send }, function (r) {
        meBusy = false;
        if (r && r.ok) {
          wr("ws:meq", rd("ws:meq", []).slice(send.length));
          if (rd("ws:meq", []).length) meFlush();
        } else if (r && r.err === "key" && meRetry++ < 1) {         // this device is not known any more: start again
          try { localStorage.removeItem("ws:me"); } catch (e) {}
          meFlush();
        }
      });
    });
  }
  // a finished quiz: unit key, set (0 = 10-question challenge), correct, questions, whole set (counts as the best)
  function meLinkHtml() { return T.meLink ? '<p class="me-res"><a href="' + esc(T.meUrl || "/worksheets/me/") + '">' + esc(T.meLink) + "</a></p>" : ""; }
  function meSave(pkey, set, ok, n, full, ms) {
    if (!pkey || !n) return;
    var q = rd("ws:meq", []);
    q.push([pkey, set, ok, n, full ? 1 : 0, today(), Math.max(0, Math.round(ms || 0))]);
    wr("ws:meq", q.slice(-500));
    meFlush();
  }
  window.WSME = { key: meKey, ensure: meEnsure, flush: meFlush, local: meHasLocal,
                  set: function (d) { wr("ws:me", d); }, url: function () { return T.meUrl || "/worksheets/me/"; } };
  // questions missed in a set of 10 come back first in the next round (and count on the review box of the grade page)
  function keepMiss(k, items, miss) {
    if (!items.length || !items[0].id) return;
    items = items.filter(noFig); miss = miss.filter(noFig);
    var st = mixGet(k), bad = {}, M;
    miss.forEach(function (it) { bad[it.id] = 1; });
    M = st.m.filter(function (x) { return bad[x] || !items.some(function (it) { return it.id === x; }); });
    items.forEach(function (it) { if (bad[it.id] && M.indexOf(it.id) < 0) M.push(it.id); });
    st.m = M; st.d = Date.now();
    mixPut(k, st);
  }
  // grade page: units with questions to review, the oldest try first
  function reviewBox() {
    var box = document.querySelector(".rv-box");
    if (!box) return;
    var list = [];
    Array.prototype.forEach.call(document.querySelectorAll(".mx-st[data-mx]"), function (el) {
      var st = mixGet(el.getAttribute("data-mx")), li = el.closest ? el.closest("li") : null, a = li && li.querySelector("a.t");
      if (st.m.length && a) list.push({ n: st.m.length, d: st.d, t: a.textContent, h: a.getAttribute("href") });
    });
    if (!list.length) { box.hidden = true; return; }
    list.sort(function (x, y) { return x.d - y.d; });
    box.innerHTML = '<p class="rv-h">' + t("rvTitle") + "</p><ul>" + list.slice(0, 5).map(function (x) {
      return '<li><a href="' + esc(x.h) + '">' + esc(x.t) + "</a><span>" + t("rvLine", { n: x.n }) + "</span></li>";
    }).join("") + "</ul>";
    box.hidden = false;
    Array.prototype.forEach.call(box.querySelectorAll("a"), function (a) {
      a.addEventListener("click", function () { gaEv("review_open", { transport_type: "beacon" }); });
    });
  }
  // figure questions are made with new numbers every time: they are not kept as "seen" or "missed"
  function noFig(it) { return !it.fig; }
  // up to 6 of 10 questions are answered by moving a figure, as many as the unit has good figures for: 2 for each type (questions to review stay)
  function withFigs(out, M) {
    if (!window.FIGQ || !FIGQ.n || !out.length) return out;
    // as many figure questions as the page has different ones: at most 6 in 10, and never the same one twice
    var N = out.length, L = FIGQ.list(Math.min(Math.ceil(N * 0.6), Math.max(3, FIGQ.n * 2))), k = L.length, at = [], i;
    for (i = 0; i < k; i++) { var j = Math.floor(i * N / k); while (j < N && (M[out[j].id] || at.indexOf(j) >= 0)) j++; if (j < N) at.push(j); }
    at.forEach(function (j, n) { out[j] = L[n]; });
    return out;
  }
  function mixPick(mix) {
    var st = mixGet(mix.key), S = {}, M = {}, L = {}, out = [], n = mix.sets.length, N = mix.cnt || 10;
    st.s.forEach(function (x) { S[x] = 1; }); st.m.forEach(function (x) { M[x] = 1; }); st.l.forEach(function (x) { L[x] = 1; });
    // back after a break (30 min or more): last time's misses first, even from the last round
    var back = st.d && Date.now() - st.d >= 30 * 60000;
    mix.sets.forEach(function (items, k) {
      var need = Math.floor((k + 1) * N / n) - Math.floor(k * N / n);     // N questions spread over the sets (easy to hard)
      var list = shuffle(items.slice()).map(function (it) {
        var id = it.id, w = M[id] && (back || !L[id]) ? 0 : L[id] ? 3 : !S[id] ? (it.x ? 1.5 : 1) : 2;
        return [w, it];
      });
      list.sort(function (a, b) { return a[0] - b[0]; });
      list.slice(0, need).map(function (a) { return a[1]; })
        .sort(function (a, b) { return a.ii - b.ii; })
        .forEach(function (it) { out.push(it); });
    });
    return withFigs(out, M);
  }
  function bootMix(root) {
    var key = root.getAttribute("data-key"), sets = [];
    for (var k = 1; k < 400; k++) {
      var src = document.querySelector('script[data-quiz-for="s' + k + '"]');
      if (!src) break;
      try {
        var d = JSON.parse(src.textContent);
        sets.push((d.items || []).map(function (it, i) {
          return { q: it.q, c: it.c, a: it.a, e: it.e, id: k + "-" + i, ii: i };
        }));
      } catch (e) {}
    }
    if (!sets.length) return;
    var mix = { key: key, sets: sets, cnt: mixN() };
    // Quiz together: all questions as one quiz "all". When the host picks 10, mq.js gives the whole
    // room the same 10 questions, one from each set (easy to hard), a new pick for each room.
    root.setAttribute("data-quiz", "all");
    var all = document.createElement("script");
    all.type = "application/json"; all.setAttribute("data-quiz-for", "all");
    all.textContent = JSON.stringify({ title: root.getAttribute("data-title") || t("practice"), key: key + "-all",
      grade: root.getAttribute("data-grade") || "",
      items: [].concat.apply([], sets).map(function (it) { return { q: it.q, c: it.c, a: it.a, e: it.e }; }) });
    if (root.parentNode) root.parentNode.insertBefore(all, root.nextSibling);
    try {                                                   // rooms start with 10 questions (the host can change it)
      var hk = "mq:h:" + location.pathname + ":all";
      if (!sessionStorage.getItem(hk)) sessionStorage.setItem(hk, JSON.stringify({ cnt: 10 }));
    } catch (e) { /* storage blocked */ }
    var url = moreUrl(), st0 = mixGet(key), made = false;
    function make() {
      if (made) return;
      made = true;
      if (MORE.st === 2) addMore(mix);
      startMix(root, key, mix, sets);
    }
    if (url) {
      // someone who has done rounds here: wait a moment for the new questions (a first visit starts at once)
      var got = function () { if (made) addMore(mix); else make(); };
      if (st0.s.length || st0.r) { loadMore(url, got); setTimeout(make, 1500); return; }
      setTimeout(function () { loadMore(url, got); }, 4000);   // a first visit: start at once, fetch them later
    }
    make();
  }
  function startMix(root, key, mix, sets) {
    var pick = mixPick(mix), st0 = mixGet(key), back = pick.filter(function (it) { return st0.m.indexOf(it.id) >= 0; }).length;
    if (back && root.parentNode && !rd("wsr:" + key + "-mix", null)) {                           // a returning student: last time's misses come first
      var note = document.createElement("p");
      note.className = "rv-note"; note.innerHTML = t("rvNote", { n: back });
      root.parentNode.insertBefore(note, root);
      gaEv("review_round", { questions: back });
    }
    new Quiz(root, { title: root.getAttribute("data-title") || t("practice"), key: key + "-mix",
                     grade: root.getAttribute("data-grade") || "", items: pick,
                     lockAll: [].concat.apply([], sets), mix: mix });
  }
  // ------------------------------------------------------------ extra questions (math: the same kinds with new numbers)
  //  api/more.php gives [[set 1 items…], …] (sets of 20). Page set n of 10 gets every other one of its set of 20.
  //  A second round (10-question round or a set again) brings questions not seen yet first.
  var MORE = { sets: {}, st: 0, cb: [] };                   // st: 0 not asked, 1 loading, 2 done
  function loadMore(url, cb) {
    if (MORE.st === 2) return cb();
    MORE.cb.push(cb);
    if (MORE.st === 1) return;
    MORE.st = 1;
    function end() { MORE.st = 2; var c = MORE.cb; MORE.cb = []; c.forEach(function (f) { try { f(); } catch (e) {} }); }
    if (!window.fetch) return end();
    fetch(url).then(function (r) { return r.ok ? r.json() : []; }).then(function (ex) {
      var npage = document.querySelectorAll('script[data-quiz-for^="s"]').length;
      if (Array.isArray(ex) && ex.length) {
        var two = npage === 2 * ex.length;
        for (var n = 1; n <= npage; n++) {
          var b = two ? Math.floor((n - 1) / 2) : n - 1, h = two ? (n - 1) % 2 : -1, out = [];
          (ex[b] || []).forEach(function (it, j) {
            if (h < 0 || j % 2 === h) out.push({ q: it.q, c: it.c, a: it.a, e: it.e, id: n + "-x" + j, ii: 10 + j, x: 1 });
          });
          MORE.sets[n] = out;
        }
      }
      end();
    }).catch(end);
  }
  function moreUrl() { var m = document.querySelector(".sn-quiz[data-more]"); return m ? m.getAttribute("data-more") : ""; }
  function addMore(mix) {
    mix.sets.forEach(function (items, k) {
      var have = {};
      items.forEach(function (it) { have[it.id] = 1; });
      (MORE.sets[k + 1] || []).forEach(function (it) { if (!have[it.id]) items.push(it); });
    });
  }
  Quiz.prototype.setNo = function () { var m = /^s(\d+)$/.exec(this.root.getAttribute("data-quiz") || ""); return m ? +m[1] : 0; };
  // a set again: the questions not seen yet first (new numbers), the set's own questions when all are seen
  Quiz.prototype.fresh = function () {
    var n = this.setNo(), base = this.base || (this.base = this.all.slice()), ex = MORE.sets[n] || [];
    if (!ex.length || !this.cum) return base;
    var st = mixGet(this.cum), S = {};
    st.s.forEach(function (x) { S[x] = 1; });
    var list = shuffle(base.concat(ex)).map(function (it) { return [S[it.id] ? 1 : 0, it]; });
    list.sort(function (a, b) { return a[0] - b[0]; });
    return list.slice(0, base.length).map(function (a) { return a[1]; }).sort(function (a, b) { return (a.ii || 0) - (b.ii || 0); });
  };
  Quiz.prototype.mixDone = function () {
    var self = this, mix = this.mix, n = this.items.length, ok = this.ok, full = this.full, st = mixGet(mix.key), bad = {};
    this.ended = true;
    clearTimeout(this.timer);
    this.miss.filter(noFig).forEach(function (it) { bad[it.id] = 1; });
    var M = st.m.filter(function (x) { return !self.items.some(function (it) { return it.id === x; }) || bad[x]; });
    this.items.forEach(function (it) { if (bad[it.id] && M.indexOf(it.id) < 0) M.push(it.id); });
    st.m = M;
    st.d = Date.now();
    var ten = full && n === 10;                               // the best score and the ranking are for rounds of 10
    if (full) {
      if (ten) st.r++;
      if (this.ms >= SOLO_FAST_MS * n) addRound(st, ok, n);   // too fast (guessing): not counted, as on the server
      if (ten && ok > st.b) st.b = ok;
      this.items.filter(noFig).forEach(function (it) { if (st.s.indexOf(it.id) < 0) st.s.push(it.id); });
      st.l = this.items.filter(noFig).map(function (it) { return it.id; });
    }
    mixPut(mix.key, st);
    record(mix.key + "-0", this.grade, ok, n);               // every correct answer counts toward the rank
    meSave(mix.key, 0, ok, n, ten, this.ms);
    this.mark();
    this.tally();
    this.eN.textContent = t("done");
    this.eBar.style.width = "100%";
    this.eFb.hidden = true;
    this.eFb.innerHTML = "";
    var rk = window.WS_RK ? window.WS_RK + (/[?&]fd=/.test(window.WS_RK) ? "" : "&k=" + encodeURIComponent("https://www.apu2.com" + location.pathname)) + "&src=b" : "";
    this.eStage.innerHTML = '<div class="sn-result mx-res">' + FX.starRow(FX.stars(ok, n)) + '<p class="sn-score">' + t("mixScore", { o: ok, n: n }) + "</p>"
      + (ten ? '<div class="sn-pos mx-pos" hidden></div>' : "")
      + '<div class="mx-btns">'
      + (this.miss.length ? '<button type="button" class="sn-again p" data-m="1">' + t("redoMiss", { n: this.miss.length }) + "</button>" : "")
      + '<button type="button" class="sn-again mx-go' + (this.miss.length ? "" : " p") + '" data-m="2">' + n10(t("mixNext"), mix.cnt || 10) + "</button></div>"
      + (rk ? '<a class="mx-rk" href="' + esc(rk) + '" target="_blank" rel="noopener">' + t("mixRank") + "</a>" : "")
      + '<div class="sn-after">'
      + (ten ? '<p class="sn-best">' + (st.r === 1 ? t("mixFirst") : t("mixBest", { b: st.b, r: st.r })) + "<br>" + skLine(st) + "</p>" : full && skLine(st) ? '<p class="sn-best">' + skLine(st) + "</p>" : "")
      + (this.miss.length ? '<p class="rv-hint">' + t("rvHint") + "</p>" : "") + meLinkHtml() + "</div></div>";
    FX.finish(this.root, ok, n);
    redraw();
    var note = this.root.previousElementSibling;
    if (note && note.className === "rv-note") note.hidden = true;   // "missed questions first" was for the first round
    if (ten) this.mixStand(n);
    Array.prototype.forEach.call(this.eStage.querySelectorAll(".sn-again"), function (btn) {
      btn.addEventListener("click", function () {
        self.eStage.innerHTML = '<div class="sn-q"></div><div class="sn-choices"></div>';
        self.eQ = self.eStage.querySelector(".sn-q");
        self.eC = self.eStage.querySelector(".sn-choices");
        if (self.minH) self.eStage.style.minHeight = self.minH + "px";
        if (btn.getAttribute("data-m") === "1") self.begin(self.miss.slice());
        else { self.all = mixPick(mix); self.begin(self.all); }
        var r = self.root.getBoundingClientRect();
        if (r.top < 0) try { self.root.scrollIntoView({ behavior: reduced ? "auto" : "smooth", block: "start" }); } catch (e) {}
      });
    });
  };
  // one line: where you stand (your area if chosen, else the country), the wider place in brackets
  Quiz.prototype.mixStand = function (n) {
    var self = this, key = this.cum, sent = rd("ws:sent", {}), sk = this.mix ? key + "-mix" : this.key, ok = this.ok;
    function idle() { if (self.rkWaiting || self.rkHold) { self.rkWaiting = false; self.rkHold = false; self.mark(); } }
    if (!window.fetch || !window.JSON) return idle();
    var cc = pageCC(), rg = myRg(cc) || pageRg(), st0 = mixGet(key), fast = this.ms < SOLO_FAST_MS * n;
    function post(b) {
      return fetch(SOLO_API, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(b) })
        .then(function (r) { return r.json(); });
    }
    // the first round on this device also counts in the accuracy of the area / country (like the 20-question sets)
    var sb = { a: "solo", page: location.pathname, set: this.mix ? "mix" : this.root.getAttribute("data-quiz"), title: this.title, n: n, ok: ok, ms: this.ms, rec: 1, rg: rg };
    if (this.ans.length === n) {                             // the answer to each question too (the server counts only tries that send them)
      sb.ans = this.ans.join("");
      sb.qs = this.all.slice(0, 100).map(function (it) {
        return [plain(it.q).slice(0, 400), (it.c || []).slice(0, 8).map(function (c) { return plain(c).slice(0, 120); }),
                it.a, /<(svg|img)\b/i.test(it.q) ? 1 : 0];
      });
    }
    if (!sent[sk]) post(sb)
      .then(function (j) { if (j && j.w) { sent = rd("ws:sent", {}); sent[sk] = 1; wr("ws:sent", sent); } }).catch(function () {});
    // where you stand: skill score from the last 50 answers on this skill (rounds and sets)
    var h1 = document.querySelector("h1"), label = h1 ? plain(h1.innerHTML) : this.title;
    function save(j) {
      var st = mixGet(key);
      if (j.moved >= 0) { st.sk = j.moved; st.cr = j.rg || ""; mixPut(key, st); }
      var L = rd("mq:last", []) || [], k = "https://www.apu2.com" + location.pathname;   // the ranking page shows this first
      L = L.filter(function (e) { return e && e.k !== k; });
      L.unshift({ k: k, t: label, ok: st.b, qs: 10, sk: j.moved >= 0 ? j.moved : st.sk, cc: j.cc || "", rg: j.rg || "", at: Date.now() });
      wr("mq:last", L.slice(0, 20));
    }
    if (skOf(st0) < 0) {                                       // nothing counted yet (answered too fast)
      var e0 = this.eStage.querySelector(".mx-pos");
      if (e0 && fast) { e0.innerHTML = "<small class=\"f\">" + t("soloFast") + "</small>"; e0.hidden = false; }
      return idle();
    }
    post({ a: "mix", v: 2, page: location.pathname, from: st0.sk, to: skOf(st0), n: n, ms: this.ms, frg: st0.cr, rg: rg })
      .then(function (j) {
        if (!j || !j.w) return idle();
        save(j);
        var el = self.eStage.querySelector(".mx-pos");
        if (!el) return idle();
        geo(function (G) { draw(j, j.rg || "", G); });
        function draw(p, rgNow, G) {
          var c = G && j.cc && G.c[j.cc], cn = window.WS_CC || (c ? c.n[geoLi()] : ""), rn = "", main = null, wide = null, h = "";
          if (c && rgNow) c.r.forEach(function (r) { if (r[0] === rgNow) rn = rgName(c, r[1]); });
          if (rn && p.r && p.r[1] > 0) { main = [p.r, rn]; wide = [p.c, cn]; }
          else if (p.c && p.c[1] > 0 && cn) { main = [p.c, cn]; wide = [p.w, t("mixWorld")]; }
          else if (p.w && p.w[1] > 0) main = [p.w, t("mixWorld")];
          if (main) {
            var x = main[0];
            h = t(x[2] ? "mixPosE" : "mixPos", { c: esc(main[1]), p: x[1] });
            if (wide && wide[0] && wide[0][1] > 0 && !wide[0][2]) h += " <small>(" + t("mixWide", { c: esc(wide[1]), p: wide[0][1] }) + ")</small>";   // estimates only once
            var st = mixGet(key), first = !st.p || self.rkWaiting, better = st.p && x[1] < st.p;
            st.p = x[1]; mixPut(key, st); self.rkWaiting = false; self.rkHold = false; redraw(); self.mark();
            if (first || better) self.rankBump(first ? "pub" : "up");
          } else idle();
          if (fast) h += "<small class=\"f\">" + t("soloFast") + "</small>";
          if (c && c.r && c.r.length > 1) {
            h += '<span class="sn-rg"><label>' + esc(c.lv[geoLi()]) + ' <select><option value="">' + esc(t("soloPick")) + "</option>"
              + c.r.map(function (r) { return '<option value="' + esc(r[0]) + '"' + (r[0] === rgNow ? " selected" : "") + ">" + esc(rgName(c, r[1])) + "</option>"; }).join("")
              + "</select></label>" + (rgNow ? "" : "<small>" + esc(t("soloRgN")) + "</small>") + "</span>";
          }
          el.innerHTML = h;
          el.hidden = !h;
          var sel = el.querySelector(".sn-rg select");
          afterRg(el);
          if (sel) sel.addEventListener("change", function () {
            var v = sel.value, st = mixGet(key);
            wr("mq:area", { cc: j.cc, rg: v });
            if (st.sk < 0) return;
            post({ a: "mix", v: 2, page: location.pathname, from: st.sk, to: st.sk, n: 0, ms: 0, frg: st.cr, rg: v })   // move your score to this area
              .then(function (q) { if (q && q.w) { save(q); draw(q, q.rg || "", G); } })
              .catch(function () {});
          });
        }
      })
      .catch(idle);
  };
  // grade page: best of 10 and top % on each skill card, how many skills tried, which one is next
  function drawMx(e) {
    var st = mixGet(e.getAttribute("data-mx"));
    e.hidden = !st.r;                                         // not tried yet: the score bar below already says so
    e.innerHTML = st.r ? t("mixCard", { b: st.b }) + (st.p ? " · " + t("mixCardP", { p: st.p }) : "") : "";
    e.className = "mx-st" + (st.r ? " on" : "") + (st.b === 10 ? " full" : "");
  }
  function drawMxSum(e) {
    var list = [];
    try { list = JSON.parse(e.getAttribute("data-mx-sum")) || []; } catch (x) {}
    var d = 0, nx = null, low = 11;
    list.forEach(function (u) {
      var st = mixGet(u[0]);
      if (st.r) { d++; if (!nx && st.b < low) low = st.b; } else if (!nx) nx = u;
    });
    if (!nx) list.forEach(function (u) { if (!nx && mixGet(u[0]).b === low) nx = u; });
    e.innerHTML = '<span class="c">' + t("mixTried", { d: d, n: list.length }) + "</span>"
      + (nx ? '<a class="mx-nx" href="' + esc(nx[1]) + '"><span class="l">' + esc(String(t("mixUp")).replace(/\s*[:：]\s*$/, ""))
        + '</span><span class="n">' + esc(nx[2]) + '</span><svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true">'
        + '<path d="M5 12h13M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg></a>' : "");
  }

  // ------------------------------------------------------------ boot
  // sets of 10 (US Grade 3): scores kept from the old sets of 20 no longer match the sets, so they are dropped once
  function migrate() {
    Array.prototype.forEach.call(document.querySelectorAll("[data-prog][data-per]"), function (e) {
      var per = parseInt(e.getAttribute("data-per"), 10), n = parseInt(e.getAttribute("data-sets"), 10) || 5, k = e.getAttribute("data-prog");
      if (per === 20) return;
      var sent = rd("ws:sent", {}), ch = false;
      for (var i = 1; i <= n; i++) {
        var d = get(k + "-" + i);
        if (d && d.t !== per) { try { localStorage.removeItem(ST + k + "-" + i); } catch (x) {} delete sent[k + "-" + i]; ch = true; }
      }
      if (ch) wr("ws:sent", sent);
    });
  }
  // Exam sections (100 sets of 10): one quiz box; the set numbers load a set into it
  function bindPlayer() {
    var root = document.querySelector(".sn-quiz[data-player]");
    if (!root) return;
    var mixEl = document.querySelector(".sn-quiz[data-mix]");
    function play(n, scroll) {
      var src = document.querySelector('script[data-quiz-for="s' + n + '"]'), data;
      if (!src) return false;
      try { data = JSON.parse(src.textContent); } catch (e) { return false; }
      var cur = document.querySelector(".sn-quiz[data-player]"), box = document.createElement("div");
      box.className = "sn-quiz"; box.setAttribute("data-quiz", "s" + n); box.setAttribute("data-player", "1");
      cur.parentNode.replaceChild(box, cur);
      var hd = document.querySelector(".px-h");
      if (hd) { hd.textContent = n + ". " + data.title; hd.id = "set" + n; }
      if (mixEl) data.cum = mixEl.getAttribute("data-key");
      new Quiz(box, data);
      if (scroll && hd) try { hd.scrollIntoView({ block: "start" }); } catch (e) { /* old browsers */ }
      return true;
    }
    document.addEventListener("click", function (ev) {
      var a = ev.target.closest && ev.target.closest('a[href^="#set"]');
      if (!a) return;
      var m = /^#set(\d+)$/.exec(a.getAttribute("href"));
      if (m && play(+m[1], true)) { ev.preventDefault(); try { history.replaceState(null, "", "#set" + m[1]); } catch (e) { /* file: */ } }
    });
    var m0 = /^#set(\d+)$/.exec(location.hash);
    if (m0 && +m0[1] > 1) play(+m0[1], true);
  }
  // ------------------------------------------------------------ Flashcards (fc.js is loaded when opened)
  function flashBtn() {
    var n = 0;
    Array.prototype.forEach.call(document.querySelectorAll("script[data-quiz-for]"), function (s) {
      if (!/^s\d+$/.test(s.getAttribute("data-quiz-for"))) return;
      try { n += (JSON.parse(s.textContent).items || []).length; } catch (e) {}
    });
    if (!n) return;
    var a = el("a", "fc-open");
    a.href = "#flashcards";
    a.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="6" width="14" height="14" rx="2"/><path d="M7 3h12a2 2 0 0 1 2 2v12"/></svg>'
      + "<span>" + esc(t("fcBtn")) + "<small>" + esc(t("fcSub", { n: fmt(n) })) + "</small></span>";
    var tabs = document.querySelector(".mx-tabs"), les = tabs && tabs.querySelector('a[href="#lesson"]');
    if (les) tabs.insertBefore(a, les);
    else if (tabs) tabs.appendChild(a);
    else {
      var hook = document.querySelector(".qz-hook");
      if (!hook) return;
      a.className = "fc-open fc-solo";
      hook.parentNode.insertBefore(a, hook.nextSibling);
    }
    a.addEventListener("click", function (e) { e.preventDefault(); openFlash(); });
    if (location.hash === "#flashcards") openFlash();
    window.addEventListener("hashchange", function () { if (location.hash === "#flashcards") openFlash(); });
  }
  var fcLoading = false;
  function openFlash() {
    var api = { t: t, fmt: fmt, gaEv: gaEv };
    if (window.WSFC) { window.WSFC.open(api); return; }
    if (fcLoading) return;
    fcLoading = true;
    var me = document.querySelector('script[src*="ws.js"]');
    var sc = document.createElement("script");
    sc.src = me ? me.src.replace(/ws\.js/, "fc.js") : "/worksheets/assets/fc.js";
    sc.onload = function () { fcLoading = false; if (window.WSFC) window.WSFC.open(api); };
    sc.onerror = function () { fcLoading = false; };
    document.head.appendChild(sc);
  }
  function boot() {
    migrate();
    var mixEl = document.querySelector(".sn-quiz[data-mix]");
    Array.prototype.forEach.call(document.querySelectorAll(".sn-quiz[data-mix]"), bootMix);
    Array.prototype.forEach.call(document.querySelectorAll(".sn-quiz[data-quiz]"), function (root) {
      if (root.getAttribute("data-mix")) return;               // the 10-question round is made above
      var src = document.querySelector('script[data-quiz-for="' + root.getAttribute("data-quiz") + '"]');
      if (!src) return;
      var data;
      try { data = JSON.parse(src.textContent); }
      catch (e) { root.innerHTML = '<div class="sn-quiz-b">' + t("loadErr") + "</div>"; return; }
      if (mixEl) data.cum = mixEl.getAttribute("data-key");   // sets of 10: count toward the correct answers on this skill
      if (data.items && data.items.length) new Quiz(root, data);
    });
    flashBtn();
    bindPlayer();
    bindClear();
    redraw();
    reviewBox();
    if (rd("ws:meq", []).length) setTimeout(meFlush, 1500);   // quizzes finished while offline
    // Quiz together is not needed to start: load it when the page is idle (at once when joining a room)
    if (/[?&]mq=/.test(location.search)) loadMQ();
    else {
      var go = function () { if (window.requestIdleCallback) requestIdleCallback(loadMQ, { timeout: 3000 }); else setTimeout(loadMQ, 800); };
      if (document.readyState === "complete") go(); else window.addEventListener("load", go);
    }
  }
  // ------------------------------------------------------------ Quiz together (small QR on each quiz)
  //  The QR opens a room that classmates or friends join from their phones.
  //  The code is one shared file on the server: https://www.eigo-duke.com/common/js/mq.js
  //  (it calls /worksheets/api/mq.php). Set MQ_ON to false to hide it everywhere.
  var MQ_ON = true;
  // the hour number makes browsers fetch a fresh copy at least once an hour
  var MQ_SRC = "https://www.eigo-duke.com/common/js/mq.js?h=" + Math.floor(Date.now() / 3600000);
  function loadMQ() {
    if (!MQ_ON || window.MQ || !document.querySelector(".sn-quiz[data-quiz]")) return;
    var sc = document.createElement("script");
    sc.src = MQ_SRC; sc.async = true;
    document.head.appendChild(sc);
  }

  FX.svg = svgMark;
  window.WS = { config: CONFIG, redraw: redraw, get: get, put: put, rank: Rank, fx: FX,
                // a finished set from Quiz together: same record as a normal set
                rec: function (key, grade, ok, n) { put(key, ok, n); record(key, grade, ok, n); redraw(); } };
  window.addEventListener("pageshow", function (e) { if (e.persisted) redraw(); });
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot);
  else boot();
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
