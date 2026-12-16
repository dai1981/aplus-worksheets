/*! Aplus worksheets  /worksheets/assets/fc.js
 *  Flashcards for every unit page. Loaded by ws.js when the Flashcards button is pressed.
 *  Cards = the page's questions (front) and their answers with the explanation (back).
 *  Each card has a box (0 = not yet … 5); cards you miss and new cards come first, 20 per round.
 *  Stored in localStorage only:  wsf:<page key> = {"b": {"s1.0": 2, …}}
 */
(function () {
  "use strict";
  var ROUND = 20, MAXBOX = 5;
  var api, ov, st, deck, all, key, title;

  function rd(k, d) { try { var v = localStorage.getItem(k); return v ? JSON.parse(v) : d; } catch (e) { return d; } }
  function wr(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  function t(k, m) { return api.t(k, m); }
  function el(tag, cls, html) { var e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; }
  function shuffle(a) { for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), x = a[i]; a[i] = a[j]; a[j] = x; } return a; }

  function load() {
    all = [];
    var ss = document.querySelectorAll("script[data-quiz-for]");
    Array.prototype.forEach.call(ss, function (s) {
      var id = s.getAttribute("data-quiz-for");
      if (!/^s\d+$/.test(id)) return;
      var d; try { d = JSON.parse(s.textContent); } catch (e) { return; }
      if (!key && d.key) key = String(d.key).replace(/-\d+$/, "");
      (d.items || []).forEach(function (it, i) {
        if (it && it.c && it.c.length) all.push({ id: id + "." + i, q: it.q, c: it.c, a: it.a, e: it.e || "", n: all.length });
      });
    });
    var mx = document.querySelector(".sn-quiz[data-mix]");
    if (mx && mx.getAttribute("data-key")) key = mx.getAttribute("data-key");
    var h1 = document.querySelector("h1");
    title = h1 ? h1.textContent : "";
    st = rd("wsf:" + key, { b: {} });
    if (!st.b) st.b = {};
  }
  function box(c) { var v = st.b[c.id]; return v == null ? -1 : v; }
  function learned() { var k = 0; all.forEach(function (c) { if (box(c) >= 1) k++; }); return k; }

  function makeDeck() {
    // missed cards (box 0) first, then new cards in page order (easy to hard), then known cards from the lowest box
    var miss = [], fresh = [], known = [];
    all.forEach(function (c) { var b = box(c); if (b === 0) miss.push(c); else if (b < 0) fresh.push(c); else known.push(c); });
    shuffle(miss);
    known.sort(function (x, y) { return box(x) - box(y) || Math.random() - 0.5; });
    var pick = miss.slice(0, ROUND);
    if (pick.length < ROUND) pick = pick.concat(fresh.slice(0, ROUND - pick.length));
    if (pick.length < ROUND) pick = pick.concat(known.slice(0, ROUND - pick.length));
    return { q: pick, n: pick.length, first: 0, seen: {}, done: 0 };
  }

  function choicesHTML(c) {
    return c.c.map(function (x, i) { return '<li' + (i === c.a ? ' data-ok="1"' : "") + ">" + x + "</li>"; }).join("");
  }
  function bar() {
    var pct = deck.n ? Math.round(100 * deck.done / deck.n) : 0;
    ov.querySelector(".fc-bar i").style.width = pct + "%";
    ov.querySelector(".fc-left").textContent = t("fcLeft", { n: deck.q.length });
    ov.querySelector(".fc-learned").textContent = t("fcLearned", { k: api.fmt(learned()), n: api.fmt(all.length) });
  }

  function show() {
    var body = ov.querySelector(".fc-body");
    bar();
    if (!deck.q.length) return finish();
    var c = deck.q[0];
    body.innerHTML = "";
    var card = el("div", "fc-card");
    card.setAttribute("tabindex", "0");
    card.setAttribute("role", "button");
    card.innerHTML = '<div class="fc-q">' + c.q + "</div>"
      + '<button type="button" class="fc-ch">' + t("fcChoices") + "</button>"
      + '<ol class="fc-cl" hidden>' + choicesHTML(c) + "</ol>"
      + '<p class="fc-tap">' + t("fcTap") + "</p>"
      + '<div class="fc-a" hidden><span class="fc-al">' + t("fcAnswer") + '</span><div class="fc-ans">' + c.c[c.a] + "</div>"
      + (c.e ? '<div class="fc-e">' + c.e + "</div>" : "") + "</div>";
    body.appendChild(card);
    var btns = el("div", "fc-btns");
    btns.hidden = true;
    btns.innerHTML = '<button type="button" class="fc-ng">' + t("fcAgain") + '</button><button type="button" class="fc-ok">' + t("fcKnow") + "</button>";
    body.appendChild(btns);
    card.querySelector(".fc-ch").addEventListener("click", function (e) {
      e.stopPropagation();
      card.querySelector(".fc-cl").hidden = false;
      this.hidden = true;
    });
    card.addEventListener("click", flip);
    btns.querySelector(".fc-ok").addEventListener("click", function () { answer(true); });
    btns.querySelector(".fc-ng").addEventListener("click", function () { answer(false); });
    card.scrollTop = 0;
    try { card.focus({ preventScroll: true }); } catch (e) { card.focus(); }
  }

  function flip() {
    var card = ov.querySelector(".fc-card");
    if (!card || card.classList.contains("back")) return;
    card.classList.add("fl");
    setTimeout(function () {
      card.classList.add("back");
      card.querySelector(".fc-a").hidden = false;
      card.querySelector(".fc-tap").hidden = true;
      var b = ov.querySelector(".fc-btns");
      if (b) b.hidden = false;
    }, 140);
    setTimeout(function () { card.classList.remove("fl"); }, 300);
  }

  function answer(ok) {
    var c = deck.q.shift();
    var missed = deck.seen[c.id];
    if (ok) {
      st.b[c.id] = missed ? 1 : Math.min(MAXBOX, Math.max(0, box(c)) + 1);
      if (!missed) deck.first++;
      deck.done++;
    } else {
      st.b[c.id] = 0;
      deck.seen[c.id] = 1;
      deck.q.splice(Math.min(3, deck.q.length), 0, c);   // see it again a little later
    }
    wr("wsf:" + key, st);
    show();
  }

  function finish() {
    var body = ov.querySelector(".fc-body");
    var more = Math.min(ROUND, all.length);
    body.innerHTML = '<div class="fc-end"><b>' + t("fcDone") + "</b><p>" + t("fcDoneSub", { k: deck.first, n: deck.n }) + "</p>"
      + '<p class="fc-big">' + t("fcLearned", { k: api.fmt(learned()), n: api.fmt(all.length) }) + "</p>"
      + '<button type="button" class="fc-ok fc-more">' + t("fcNext", { n: more }) + "</button>"
      + '<button type="button" class="fc-ng fc-cls">' + t("fcClose") + "</button>"
      + '<button type="button" class="fc-reset">' + t("fcReset") + "</button></div>";
    body.querySelector(".fc-more").addEventListener("click", function () { deck = makeDeck(); show(); });
    body.querySelector(".fc-cls").addEventListener("click", close);
    body.querySelector(".fc-reset").addEventListener("click", function () { st = { b: {} }; wr("wsf:" + key, st); deck = makeDeck(); show(); });
    if (api.gaEv) api.gaEv("flashcards_round", { known: deck.first, cards: deck.n, learned: learned(), total: all.length });
    bar();
  }

  function onKey(e) {
    if (!ov || ov.hidden) return;
    var card = ov.querySelector(".fc-card");
    if (e.key === "Escape") { close(); return; }
    if (!card) return;
    if (!card.classList.contains("back")) {
      if (e.key === " " || e.key === "Enter") { e.preventDefault(); flip(); }
      return;
    }
    if (e.key === "ArrowRight" || e.key === "2") { e.preventDefault(); answer(true); }
    else if (e.key === "ArrowLeft" || e.key === "1") { e.preventDefault(); answer(false); }
  }

  function build() {
    ov = el("div", "fc-ov");
    ov.setAttribute("role", "dialog");
    ov.setAttribute("aria-modal", "true");
    ov.setAttribute("aria-label", t("fcBtn"));
    ov.innerHTML = '<div class="fc-box"><div class="fc-top"><span class="fc-tt"></span><span class="fc-left"></span>'
      + '<button type="button" class="fc-x" aria-label="' + t("fcClose") + '"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg></button></div>'
      + '<div class="fc-bar"><i></i></div><div class="fc-body"></div><p class="fc-learned"></p></div>';
    document.body.appendChild(ov);
    ov.querySelector(".fc-x").addEventListener("click", close);
    ov.addEventListener("click", function (e) { if (e.target === ov) close(); });
    document.addEventListener("keydown", onKey);
    window.addEventListener("popstate", function () { if (!ov.hidden && location.hash !== "#flashcards") hide(); });
  }

  function hide() {
    ov.hidden = true;
    document.documentElement.classList.remove("fc-lock");
  }
  function close() {
    if (location.hash === "#flashcards") {
      try { history.replaceState(null, "", location.pathname + location.search); } catch (e) {}
    }
    hide();
  }

  function open(a) {
    api = a;
    if (!all) load();
    if (!all.length) return;
    if (!ov) build();
    ov.querySelector(".fc-tt").textContent = t("fcBtn") + (title ? " · " + title : "");
    deck = makeDeck();
    ov.hidden = false;
    document.documentElement.classList.add("fc-lock");
    if (location.hash !== "#flashcards") { try { history.pushState(null, "", "#flashcards"); } catch (e) {} }
    show();
    if (api.gaEv) api.gaEv("flashcards_open", { cards: all.length, learned: learned() });
  }

  window.WSFC = { open: open };
})();
