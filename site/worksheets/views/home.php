<?php
/* Worksheets home: /worksheets/ (English) and /worksheets/?lang=xx (one version per language, linked by hreflang).
   A visitor on /worksheets/ is sent to the version in their browser language (script at the end); the choice in the
   language menu is remembered. Words: inc/home_text.php */
require_once __DIR__ . '/../inc/home_text.php';
require_once __DIR__ . '/../inc/tools.php';

$hl = isset($_GET['lang']) && is_string($_GET['lang']) ? $_GET['lang'] : 'en';
if (!in_array($hl, home_langs(), true)) $hl = 'en';
$X = home_text($hl);
foreach (array('title', 'h1', 'about_h') as $__k) $X[$__k] = quiz_brand($X[$__k], $hl);   // quizzes & worksheets
T(array($hl));                                                    // header and footer words

$countries = qa('SELECT * FROM ws_country ORDER BY sort, name');
$subjects = qa('SELECT * FROM ws_subject ORDER BY sort, name');
$by = array();
foreach ($subjects as $s) $by[$s['country']][] = $s;
$byc = array();
foreach ($countries as $c) $byc[$c['code']] = $c;
$feat = array();
foreach ($X['feat'] as $cc) if (isset($byc[$cc]) && !empty($by[$cc])) $feat[] = $byc[$cc];
$gr = array();                                                     // grades of the countries shown: country/subject => list
if ($feat) {
    $in = array(); foreach ($feat as $c) $in[] = $c['code'];
    foreach (qa('SELECT country, subject, slug, name FROM ws_grade WHERE country IN (' . implode(',', array_fill(0, count($in), '?')) . ') ORDER BY sort', $in) as $g)
        $gr[$g['country'] . '/' . $g['subject']][] = $g;
}

page_head(array(
    'lang' => $hl,
    'title' => $X['title'],
    'desc' => $X['desc'],
    'canonical' => $hl === 'en' ? '' : '?lang=' . $hl,
    'alternates' => home_alternates(), 'head' => tools_css($hl),
));
site_header(array());

?>
<main class="sn-wrap hm">
<div class="hm-top">
<h1><?= h($X['h1']) ?></h1>
<label class="hm-lang"><?= subject_icon('globe') ?><span class="sr"><?= h($X['lang']) ?></span>
<select id="hm-lang" aria-label="<?= h($X['lang']) ?>">
<?php foreach (home_langs() as $l) { $t = home_text($l); ?>
  <option value="<?= h($l) ?>"<?= $l === $hl ? ' selected' : '' ?>><?= h($t['name']) ?></option>
<?php } ?>
</select></label>
</div>
<ul class="hm-feat">
  <li><?= subject_icon('free') ?><span><?= h($X['f'][0]) ?></span></li>
  <li><?= subject_icon('quiz') ?><span><?= h($X['f'][1]) ?></span></li>
  <li><?= subject_icon('print') ?><span><?= h($X['f'][2]) ?></span></li>
</ul>

<?php $fcc = array(); foreach ($feat as $c) $fcc[] = $c['code']; ?>
<?= finder_box($hl, array_slice($fcc, 0, 1)) ?>

<?php if (count($feat) > 1) { ?>
<div class="hm-tabs" role="tablist">
<?php foreach ($feat as $n => $c) { ?>  <button type="button" role="tab" data-cc="<?= h($c['code']) ?>" aria-selected="<?= $n ? 'false' : 'true' ?>"><?= flag_img($c['code']) ?><span><?= h($c['name']) ?></span></button>
<?php } ?></div>
<?php } ?>
<?php foreach ($feat as $n => $c) home_country($c, $by[$c['code']], $gr, $n === 0); ?>

<?= games_section($hl) ?>
<?= tools_section($hl, $fcc) ?>
<?= money_section($hl, array_slice($fcc, 0, 1)) ?>

<section class="hm-about">
<h2><?= h($X['about_h']) ?></h2>
<?php foreach ($X['about'] as $p) { ?><p><?= h($p) ?></p>
<?php } ?>
<h3><?= h(T('faq')) ?></h3>
<?php foreach ($X['faq'] as $f) { ?>
<details class="hm-faq"><summary><?= h($f[0]) ?></summary><p><?= h($f[1]) ?></p></details>
<?php } ?>
</section>
</main>
<?= finder_js($hl) ?>
<script>
(function () {
  var L = <?= json_encode(home_langs()) ?>, cur = <?= json_encode($hl) ?>, K = "ws:hl";
  function pickLang() {
    var ls = (navigator.languages && navigator.languages.length ? navigator.languages : [navigator.language || "en"]);
    for (var i = 0; i < ls.length; i++) {
      var x = String(ls[i]).toLowerCase(), b = x.split("-")[0];
      if (b === "zh") return /tw|hk|mo|hant/.test(x) ? "zh-TW" : "zh-CN";
      if (b === "pt") return "pt-BR";
      if (b === "no" || b === "nn") b = "nb";
      if (b === "dk") b = "da";
      for (var j = 0; j < L.length; j++) if (L[j].toLowerCase() === b) return L[j];
      if (b === "en") return "en";
    }
    return "en";
  }
  function go(l) { location.replace(location.pathname + (l === "en" ? "" : "?lang=" + l)); }
  var saved = null;
  try { saved = localStorage.getItem(K); } catch (e) {}
  if (!/[?&]lang=/.test(location.search)) {                       // /worksheets/ : open the visitor's language
    var want = saved && L.indexOf(saved) >= 0 ? saved : pickLang();
    if (want !== "en") { go(want); return; }
  }
  var sel = document.getElementById("hm-lang");
  if (sel) sel.addEventListener("change", function () { try { localStorage.setItem(K, sel.value); } catch (e) {} go(sel.value); });
  // countries of this language: tabs (the visitor's own country opens first, e.g. en-GB -> United Kingdom, es-MX -> México)
  var R = { us: "us", gb: "uk", uk: "uk", ie: "ie", au: "au", nz: "nz", ca: "ca-on", "in": "in", sg: "sg", my: "my", ph: "ph", za: "za", ng: "ng",
            mx: "mx", ar: "ar", es: "es", ch: "ch", de: "de", at: "at", fr: "fr", be: cur === "nl" ? "be-vl" : "be-fr", nl: "nl" };
  var tabs = document.querySelectorAll(".hm-tabs button"), CK = "ws:cc:" + cur;
  function show(cc) {
    var ok = false;
    for (var i = 0; i < tabs.length; i++) { var on = tabs[i].getAttribute("data-cc") === cc; tabs[i].setAttribute("aria-selected", on ? "true" : "false"); ok = ok || on; }
    if (!ok) return;
    var cs = document.querySelectorAll(".hm-cty");
    for (var j = 0; j < cs.length; j++) cs[j].hidden = cs[j].getAttribute("data-cc") !== cc;
<?php if (finder_box($hl, array()) !== '') { ?>
    var fb = document.querySelector(".apf"); if (fb) fb.setAttribute("data-cc", cc);              // search the country that is open
<?php } ?>
  }
  for (var t = 0; t < tabs.length; t++) tabs[t].addEventListener("click", function () { var cc = this.getAttribute("data-cc"); show(cc); try { localStorage.setItem(CK, cc); } catch (e) {} });
  if (tabs.length) {
    var mine = null; try { mine = localStorage.getItem(CK); } catch (e) {}
    if (!mine) { var rg = (String(navigator.language || "").split("-")[1] || "").toLowerCase(); mine = R[rg] || null; }
    if (mine) show(mine);
  }
})();
</script>
<?php
echo jsonld(array('@context' => 'https://schema.org', '@type' => 'WebSite', 'inLanguage' => $hl,
                  'name' => SITE_NAME . ' Quizzes & Worksheets', 'url' => abs_url('')));
$fq = array();
foreach ($X['faq'] as $f) $fq[] = array('@type' => 'Question', 'name' => $f[0], 'acceptedAnswer' => array('@type' => 'Answer', 'text' => $f[1]));
echo jsonld(array('@context' => 'https://schema.org', '@type' => 'FAQPage', 'inLanguage' => $hl, 'mainEntity' => $fq));
site_footer($hl, false);
?>
</body>
</html>
