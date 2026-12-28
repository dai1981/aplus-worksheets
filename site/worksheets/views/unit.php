<?php
$country = get_country($seg[0]);
$subject = $country ? get_subject($seg[0], $seg[1]) : null;
$grade = $subject ? get_grade($seg[0], $seg[1], $seg[2]) : null;
$u = $grade ? get_unit($seg[0], $seg[1], $seg[2], $seg[3]) : null;
if (!$u) not_found();
$u['updated'] = unit_updated($seg[0], $seg[1], $seg[2], $u['slug'], $u['updated']);   // the explanation may be newer
T(array($country['lang']));
$std_name = ($country['code'] === 'it' && substr($grade['slug'], -6) === '-liceo') ? 'Indicazioni nazionali per i licei' : grade_standard($country, $grade);   // Italy: the licei have their own Indicazioni (DM 211/2010)

$gbase = $seg[0] . '/' . $seg[1] . '/' . $seg[2] . '/';
$path = $gbase . $u['slug'] . '/';
$pkey = prog_key($seg[0], $seg[1], $seg[2], $u['slug']);
$sets = sets_of($u['sets_json']);
$faq = json_decode($u['faq_json'], true);
if (!$faq) $faq = array();
$siblings = list_units($seg[0], $seg[1], $seg[2]);
$prev = $next = null;
foreach ($siblings as $i => $s) {
    if ($s['slug'] === $u['slug']) {
        if ($i > 0) $prev = $siblings[$i - 1];
        if ($i < count($siblings) - 1) $next = $siblings[$i + 1];
    }
}
$crumbs = array(array(T('worksheets'), ''), array($country['name'], $seg[0] . '/'),
                array($subject['name'], $seg[0] . '/' . $seg[1] . '/'),
                array($grade['name'], $gbase), array($u['short_title'], $path));
require_once __DIR__ . '/../inc/topics.php';
$utopics = array();                              // topic hubs this skill belongs to
$tall = topics_for($seg[0], $seg[1]);
$tdefs = topic_defs($seg[0], $seg[1]);
foreach (unit_topic_slugs($u['slug'], $seg[0], $seg[1]) as $tk) {
    if (isset($tall[$tk])) $utopics[$tk] = sprintf(T('topic_ws'), topic_name($tdefs[$tk], $seg[0]), topic_range($tall[$tk]));
}
if (is_exam_subject($seg[1])) foreach ($sets as $k_ => $s_) $sets[$k_]['title'] = exam_set_title($s_['title']);
$MIX = ten_mode($seg[0], $seg[1], $seg[2]);   // 10-question round first (trial: US Grade 3)
$PER = 20;
if ($MIX) {                                      // sets of 10 (each set of 20 in two halves, easy half first)
    $PER = 10; $s10 = array();
    foreach ($sets as $s) {
        $ch = array_chunk($s['items'], 10);
        foreach ($ch as $j => $part) $s10[] = array('title' => $s['title'] . (count($ch) > 1 ? ' (' . ($j + 1) . ')' : ''), 'items' => $part);
    }
    $sets = $s10;
}
$BIG = $MIX && count($sets) > 10;                // exam sections: 1000 questions = 100 sets of 10, played in one box
$JF = JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES | JSON_HEX_TAG;

page_head(array(
    'lang' => $country['lang'], 'hreflang' => $country['hreflang'],
    'title' => $u['seo_title'] . ' | ' . SITE_NAME,
    'desc' => $u['meta_desc'], 'canonical' => $path, 'og_type' => 'article',
    'image' => preview_path($path),
    'alternates' => unit_alternates($seg[0], $seg[1], $seg[2], $u['slug']),
));
site_header($crumbs);
?>
<main class="sn-wrap">
<article>
  <span class="sn-grade"><?= h(gs($grade['name'], $subject['name']) . ' · ' . $u['domain']) ?></span>
<?php $TITLE = '  <h1>' . h($u['title']) . "</h1>\n"; ?>
<?php if (!$MIX) echo $TITLE; ?>

<?php if ($MIX): ?>
<?php require_once __DIR__ . '/../inc/fig.php'; $FIG = fig_unit($seg[0], $seg[1], $seg[2], $u['slug']); if ($FIG) echo fig_open($FIG, $pkey);   // figure quiz first, the 10-question quiz in the second tab
$NUM = num_unit($seg[0], $seg[1], $seg[2], $u['slug']); if ($NUM) echo num_open($NUM, (bool)$FIG);   // questions with a figure inside the 10-question quiz ?>
  <div class="sn-quiz sn-mix" data-mix="1" data-qz-try="off" data-key="<?= h($pkey) ?>" data-grade="<?= h(prog_key($seg[0], $seg[1], $seg[2])) ?>" data-title="<?= h(T('mix_title')) ?>"<?= has_more($u['sets_json']) ? ' data-more="' . h(url('api/more.php') . '?p=' . $path) . '"' : '' ?>></div>
<?php if ($FIG) echo "</div>\n"; ?>  <nav class="mx-tabs" aria-label="<?= h(T('quiz100')) ?>">
<?php if ($BIG): ?>    <details class="mx-big"><summary><?= h(rtrim(T('mix_sets'), ': ')) ?>: 1–<?= count($sets) ?></summary><p class="mx-sets"><?php foreach ($sets as $i => $s): ?><a href="#set<?= $i + 1 ?>" data-set-k="<?= h($pkey . '-' . ($i + 1)) ?>" title="<?= h($s['title']) ?>"><?= $i + 1 ?></a><?php endforeach; ?></p></details>
<?php else: ?>
    <p class="mx-sets"><span><?= h(T('mix_sets')) ?></span><?php foreach ($sets as $i => $s): ?><a href="#set<?= $i + 1 ?>" data-set-k="<?= h($pkey . '-' . ($i + 1)) ?>" title="<?= h($s['title']) ?>"><?= $i + 1 ?></a><?php endforeach; ?></p>
<?php endif; ?>
    <a href="#lesson"><?= h(T('mix_lesson')) ?></a>
    <a href="<?= url($path . 'print/') ?>"><?= h(T('print')) ?></a>
<?php if ($next): ?>    <a class="nx" href="<?= url($gbase . $next['slug'] . '/') ?>"><?= h(T('mix_next')) ?><small><?= h($next['short_title']) ?></small></a>
<?php endif; ?>
  </nav>
<?php if ($FIG && ($FIG['lab'] || !$NUM)) echo lab_html($FIG); elseif ($NUM) echo lab_html($NUM);   // free play with the figure of this unit ?>
  <a class="lv-mini" href="<?= url($gbase) ?>"<?= rank_attrs($seg[0], $seg[1], $seg[2], $siblings, gs($grade['name'], $subject['name']), 'mini') ?>></a>
  <div class="mx-title">
<?= $TITLE ?>  </div>
<?php require_once __DIR__ . '/../inc/angle3d.php'; echo angle3d_card($seg[0], $seg[1], $seg[2], $u['slug']); ?>

<?php else: ?>
  <div class="qz-hook" data-k="<?= h($pkey) ?>" data-n="<?= count($sets) ?>">
    <div class="qz-hook-h"><?= h(T('hook_title')) ?> <small><?= h(T('hook_sub')) ?></small></div>
    <div class="sp-bar" data-prog="<?= h($pkey) ?>" data-sets="<?= count($sets) ?>"></div>
    <p class="qz-hook-m"></p>
    <a class="qz-hook-go" href="#quiz"><?= h(T('hook_go')) ?><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v15M5 12l7 7 7-7"/></svg></a>
  </div>

  <a class="lv-mini" href="<?= url($gbase) ?>"<?= rank_attrs($seg[0], $seg[1], $seg[2], $siblings, gs($grade['name'], $subject['name']), 'mini') ?>></a>

<?php endif; ?>
  <div class="sn-key"<?= $MIX ? ' id="lesson"' : '' ?>>
    <div class="sn-key-h"><?= h(T('points')) ?></div>
    <div class="sn-key-b"><span class="big"><?= h($u['key_big']) ?></span>
    <p class="sub"><?= h($u['key_sub']) ?></p></div>
  </div>
  <?= share_tools($seg[0], $path, $u['title'], pin_link($path, sprintf(T('pin_unit'), $grade['name'], lc($subject['name']), lc($u['short_title'])))) ?>


  <?= $u['body_html'] /* trusted: written by us in content/*.json */ ?>

  <h2 id="quiz"><?= h(T('quiz100')) ?></h2>
  <p><?= h(T($MIX ? 'quiz_lead10' : 'quiz_lead')) ?></p>
  <div class="sp-wrap"><div class="h"><span><?= h(T('your_score')) ?></span></div>
    <div class="sp-bar" data-prog="<?= h($pkey) ?>" data-sets="<?= count($sets) ?>" data-per="<?= $PER ?>"></div></div>
<?php if ($BIG): ?>
  <h3 id="set1" class="px-h">1. <?= h($sets[0]['title']) ?></h3>
  <div class="sn-quiz" data-quiz="s1" data-player="1"></div>
<?php endif; ?>
<?php foreach ($sets as $i => $s): $n = $i + 1; ?>
<?php if (!$BIG): ?>
  <h3<?= $MIX ? ' id="set' . $n . '"' : '' ?>><?= $n ?>. <?= h($s['title']) ?></h3>
  <div class="sn-quiz" data-quiz="s<?= $n ?>"></div>
<?php endif; ?>
  <script type="application/json" data-quiz-for="s<?= $n ?>"><?= json_encode(array('title' => $s['title'], 'key' => $pkey . '-' . $n, 'grade' => prog_key($seg[0], $seg[1], $seg[2]), 'items' => $s['items']), $JF) ?></script>
<?php endforeach; ?>

<?php require_once __DIR__ . '/../inc/solved.php'; if (solved_on($path)) echo solved_html($sets, $country['lang']);   // 10 questions as page text (trial) ?>

  <?php if ($u['standard_code']): ?>
  <p class="ws-std"><span><?= h($std_name) ?></span>
    <?php if ($u['standard_url']): ?><a href="<?= h($u['standard_url']) ?>" rel="noopener" target="_blank"><?= h($u['standard_code']) ?></a><?php else: ?><b><?= h($u['standard_code']) ?></b><?php endif; ?>
    <?= h($u['standard_text']) ?></p>
  <?php endif; ?>

<?php if ($faq): ?>
  <section class="sn-faq">
  <h2><?= h(T('faq')) ?></h2>
<?php foreach ($faq as $f): ?>
    <details><summary><?= h($f['q']) ?></summary><div class="sn-a"><?= h($f['a']) ?></div></details>
<?php endforeach; ?>
  </section>
<?php endif; ?>

  <p class="sn-byline sn-byline-b"><?= h(T('by')) ?> <?= h(SITE_NAME) ?> | <?= h(T('updated')) ?> <time datetime="<?= h($u['updated']) ?>"><?= h(date(T('date_fmt'), strtotime($u['updated']))) ?></time></p>
</article>

<nav class="sn-related">
  <h2><?= h(T('related')) ?></h2>
  <?php if ($prev || $next): ?>
  <div class="sn-pn">
    <?php if ($prev): ?><a href="<?= url($gbase . $prev['slug'] . '/') ?>"><small><?= h(T('prev')) ?></small><?= h($prev['short_title']) ?></a><?php endif; ?>
    <?php if ($next): ?><a class="sn-nx" href="<?= url($gbase . $next['slug'] . '/') ?>"><small><?= h(T('next_u')) ?></small><?= h($next['short_title']) ?></a><?php endif; ?>
  </div>
  <?php endif; ?>
  <ul class="sn-links">
    <li><a href="<?= url($path . 'print/') ?>"><?= h(T('printable_of')) ?></a></li>
    <li><a href="<?= url($gbase) ?>"><?= h(T('all_units')) ?> <?= h(gs($grade['name'], $subject['name'])) ?></a></li>
<?php foreach ($utopics as $tk => $tn): ?>
    <li><a href="<?= url($seg[0] . '/' . $seg[1] . '/topics/' . $tk . '/') ?>"><?= h($tn) ?></a></li>
<?php endforeach; ?>
  </ul>
  <h3><?= h(gs($grade['name'], $subject['name'])) ?></h3>
  <ul class="sn-links">
<?php foreach ($siblings as $s): ?>
    <li><a href="<?= url($gbase . $s['slug'] . '/') ?>"<?= $s['slug'] === $u['slug'] ? ' aria-current="page"' : '' ?>><?= h($s['title']) ?></a></li>
<?php endforeach; ?>
  </ul>
</nav>
</main>
<?php
echo breadcrumb_ld($crumbs);
$lr = array('@context' => 'https://schema.org', '@type' => 'LearningResource',
    'name' => $u['title'], 'description' => $u['meta_desc'], 'url' => abs_url($path),
    'inLanguage' => $country['hreflang'], 'isAccessibleForFree' => true,
    'learningResourceType' => array('Lesson', 'Practice problems', 'Worksheet'),
    'educationalLevel' => $grade['name'],
    'about' => array('@type' => 'Thing', 'name' => $subject['name']),
    'author' => array('@type' => 'Organization', 'name' => SITE_NAME),
    'publisher' => array('@type' => 'Organization', 'name' => SITE_NAME, 'url' => SITE_HOME),
    'dateModified' => $u['updated']);
if (preview_path($path)) $lr['image'] = abs_url(preview_path($path));
// what the page teaches, who it is for (helps search engines and AI answers)
$lr['about'] = array(array('@type' => 'Thing', 'name' => $u['short_title']), array('@type' => 'Thing', 'name' => $subject['name']));
if ($u['key_big']) $lr['teaches'] = $u['key_big'];
$lr['audience'] = array('@type' => 'EducationalAudience', 'educationalRole' => array('student', 'teacher', 'parent'));
if (preg_match('/^grade-(\d+)$/', $grade['slug'], $gm) && ($country['code'] === 'us' || $country['code'] === 'us-tx' || $country['code'] === 'ph' || $country['code'] === 'za' || $country['code'] === 'tw' || $country['code'] === 'cn' || $country['code'] === 'kr' || $country['code'] === 'jp' || strpos($country['code'], 'ca') === 0)) {   // Texas, the Philippines, Canada and Taiwan: Grade 3 = age 8-9, like the US
    $lr['typicalAgeRange'] = ((int)$gm[1] + 5) . '-' . ((int)$gm[1] + 6);
} elseif ($grade['slug'] === 'okul-oncesi' && $country['code'] === 'tr') {
    $lr['typicalAgeRange'] = '5-6';   // Türkiye: okul öncesi 60-72 ay
    $lr['educationalLevel'] = array($grade['name'], 'Okul Öncesi Eğitim (60-72 ay)');
} elseif (preg_match('/^(\d+)-sinif$/', $grade['slug'], $gm) && $country['code'] === 'tr') {
    $lr['typicalAgeRange'] = ((int)$gm[1] + 5) . '-' . ((int)$gm[1] + 6);   // Türkiye: 3. sınıf = age 8-9
    $lr['educationalLevel'] = array($grade['name'], (int)$gm[1] <= 4 ? 'İlkokul' : ((int)$gm[1] <= 8 ? 'Ortaokul' : 'Lise'));
} elseif (preg_match('/^(\d+)-trinn$/', $grade['slug'], $gm) && $country['code'] === 'no') {
    $lr['typicalAgeRange'] = ((int)$gm[1] + 5) . '-' . ((int)$gm[1] + 6);   // Norge: 1. trinn = age 6-7
    $lr['educationalLevel'] = array($grade['name'], (int)$gm[1] <= 7 ? 'Barneskolen' : 'Ungdomsskolen');
} elseif (preg_match('/^vg(\d)$/', $grade['slug'], $gm) && $country['code'] === 'no') {
    $lr['typicalAgeRange'] = ((int)$gm[1] + 15) . '-' . ((int)$gm[1] + 16);   // Norge: Vg1 = age 16-17
    $lr['educationalLevel'] = array($grade['name'], 'Videregående skole');
} elseif (preg_match('/^(\d+)-klasse$/', $grade['slug'], $gm) && $country['code'] === 'dk') {
    $lr['typicalAgeRange'] = ((int)$gm[1] + 6) . '-' . ((int)$gm[1] + 7);   // Danmark: 0. klasse (børnehaveklassen) = age 6-7
    $lr['educationalLevel'] = array($grade['name'], (int)$gm[1] === 0 ? 'Børnehaveklassen' : 'Folkeskolen');
} elseif (preg_match('/^(\d)g$/', $grade['slug'], $gm) && $country['code'] === 'dk') {
    $lr['typicalAgeRange'] = ((int)$gm[1] + 15) . '-' . ((int)$gm[1] + 16);   // Danmark: 1.g = age 16-17
    $lr['educationalLevel'] = array($grade['name'], 'Gymnasiet (stx)');
} elseif (preg_match('/^arskurs-(\d+)$/', $grade['slug'], $gm) && $country['code'] === 'se') {
    $lr['typicalAgeRange'] = ((int)$gm[1] + 6) . '-' . ((int)$gm[1] + 7);   // Sverige: årskurs 3 = age 9-10 (förskoleklass at 6)
    $lr['educationalLevel'] = array($grade['name'], (int)$gm[1] <= 3 ? 'Grundskolan, lågstadiet' : ((int)$gm[1] <= 6 ? 'Grundskolan, mellanstadiet' : 'Grundskolan, högstadiet'));
} elseif ($country['code'] === 'se' && $grade['slug'] === 'forskoleklass') {
    $lr['typicalAgeRange'] = '6-7';   // Sverige: förskoleklass, the year children turn 6
    $lr['educationalLevel'] = array($grade['name'], 'Förskoleklass');
} elseif ($country['code'] === 'se' && isset(array('matematik-1c' => 1, 'matematik-2c' => 1, 'matematik-3c' => 1, 'matematik-4' => 1, 'matematik-5' => 1)[$grade['slug']])) {
    $ages = array('matematik-1c' => '16-17', 'matematik-2c' => '16-18', 'matematik-3c' => '17-18', 'matematik-4' => '17-19', 'matematik-5' => '18-19');
    $lr['typicalAgeRange'] = $ages[$grade['slug']];   // Sverige, gymnasieskolan: nivå 1c–2c in year 1, 3c–4 in year 2, 5 in year 3
    $lr['educationalLevel'] = array($grade['name'], 'Gymnasieskolan');
} elseif ($country['code'] === 'se' && strpos($grade['slug'], 'programmering-') === 0) {
    $lr['typicalAgeRange'] = $grade['slug'] === 'programmering-2' ? '17-19' : '16-18';   // Sverige, gymnasieskolan: Programmering nivå 1 usually in year 1–2
    $lr['educationalLevel'] = array($grade['name'], 'Gymnasieskolan');
} elseif ($country['code'] === 'se' && preg_match('/^engelska-([123])$/', $grade['slug'], $gm)) {
    $lr['typicalAgeRange'] = ((int)$gm[1] + 15) . '-' . ((int)$gm[1] + 16);   // Sverige, gymnasieskolan: Engelska nivå 1 usually in year 1 (16-17)
    $lr['educationalLevel'] = array($grade['name'], 'Gymnasieskolan');
} elseif ($country['code'] === 'se' && preg_match('/^(biologi|fysik|kemi)-(1|1b|2)$/', $grade['slug'], $gm)) {
    $lr['typicalAgeRange'] = $gm[2] === '2' ? '17-19' : '16-18';   // Sverige, gymnasieskolan: nivå 1 usually in year 1–2, nivå 2 in year 2–3
    $lr['educationalLevel'] = array($grade['name'], 'Gymnasieskolan');
} elseif (preg_match('/^liceum-(\d+)$/', $grade['slug'], $gm) && $country['code'] === 'pl') {
    $lr['typicalAgeRange'] = ((int)$gm[1] + 14) . '-' . ((int)$gm[1] + 15);   // Polska: liceum klasa 1 = age 15-16
    $lr['educationalLevel'] = array($grade['name'], 'Liceum ogólnokształcące');
} elseif (preg_match('/^klasa-(\d+)$/', $grade['slug'], $gm) && $country['code'] === 'pl') {
    $lr['typicalAgeRange'] = ((int)$gm[1] + 6) . '-' . ((int)$gm[1] + 7);   // Polska: klasa 1 = age 7-8
    $lr['educationalLevel'] = array($grade['name'], 'Szkoła podstawowa');
} elseif ($country['code'] === 'ar' && preg_match('/^(\d)-(grado|ano)$/', $grade['slug'], $gm)) {
    $a = ($gm[2] === 'grado' ? 5 : 11) + (int)$gm[1];   // Argentina: 1.er grado = age 6-7, 1.er año = age 12-13
    $lr['typicalAgeRange'] = $a . '-' . ($a + 1);
    $lr['educationalLevel'] = array($grade['name'], $gm[2] === 'grado' ? 'Educación primaria' : 'Educación secundaria');
} elseif ($country['code'] === 'be-vl') {
    $bs = $grade['slug']; $by = array('kleuter' => 5, 'leerjaar-1' => 6, 'leerjaar-2' => 7, 'leerjaar-3' => 8, 'leerjaar-4' => 9, 'leerjaar-5' => 10, 'leerjaar-6' => 11, 'secundair-1' => 12, 'secundair-2' => 13, 'secundair-3' => 14, 'secundair-4' => 15, 'secundair-5' => 16, 'secundair-6' => 17);
    $lr['typicalAgeRange'] = isset($by[$bs]) ? $by[$bs] . '-' . ($by[$bs] + 1) : '16-18';   // Vlaanderen: 1ste leerjaar = age 6-7; biologie/fysica/chemie = derde graad
    $lr['educationalLevel'] = array($grade['name'], $bs === 'kleuter' ? 'Kleuteronderwijs' : (strpos($bs, 'leerjaar-') === 0 ? 'Lager onderwijs' : 'Secundair onderwijs'));
} elseif ($country['code'] === 'be-fr' && preg_match('/^([ps])(\d)$/', $grade['slug'], $gm)) {
    $a = ($gm[1] === 'p' ? 5 : 11) + (int)$gm[2];   // FWB: P1 = age 6-7, S1 = age 12-13
    $lr['typicalAgeRange'] = $a . '-' . ($a + 1);
    $lr['educationalLevel'] = array($grade['name'], $gm[1] === 'p' ? 'Enseignement primaire' : 'Enseignement secondaire');
} elseif ($country['code'] === 'nl' && $grade['slug'] === 'groep-1-2') {
    $lr['typicalAgeRange'] = '4-6';   // Nederland: kleuters
    $lr['educationalLevel'] = array($grade['name'], 'Kleuters (groep 1–2)', 'Basisschool (primair onderwijs)');
} elseif ($country['code'] === 'nl' && in_array($grade['slug'], array('wiskunde-a', 'wiskunde-b', 'biologie', 'natuurkunde', 'scheikunde'), true)) {
    $lr['typicalAgeRange'] = '15-18';   // Nederland: bovenbouw havo (klas 4–5) en vwo (klas 4–6)
    $lr['educationalLevel'] = array($grade['name'], 'Voortgezet onderwijs, bovenbouw (havo/vwo)');
} elseif (preg_match('/^klas-(\d+)$/', $grade['slug'], $gm) && $country['code'] === 'nl') {
    $lr['typicalAgeRange'] = ((int)$gm[1] + 11) . '-' . ((int)$gm[1] + 12);   // Nederland: klas 1 (brugklas) = age 12-13
    $lr['educationalLevel'] = array($grade['name'], (int)$gm[1] >= 4 ? 'Voortgezet onderwijs, bovenbouw (havo/vwo)' : 'Voortgezet onderwijs, onderbouw');
} elseif (preg_match('/^groep-(\d+)$/', $grade['slug'], $gm) && $country['code'] === 'nl') {
    $lr['typicalAgeRange'] = ((int)$gm[1] + 3) . '-' . ((int)$gm[1] + 4);   // Nederland: groep 3 = age 6-7
    $lr['educationalLevel'] = array($grade['name'], 'Basisschool (primair onderwijs)');
} elseif (preg_match('/^(prathom|matthayom)-(\d+)$/', $grade['slug'], $gm) && $country['code'] === 'th') {
    $tn = (int)$gm[2] + ($gm[1] === 'matthayom' ? 6 : 0);
    $lr['typicalAgeRange'] = ($tn + 5) . '-' . ($tn + 6);   // Thailand: ป.1 = age 6-7, ม.1 = age 12-13
    $lr['educationalLevel'] = array($grade['name'], $gm[1] === 'prathom' ? 'ระดับประถมศึกษา' : ((int)$gm[2] <= 3 ? 'มัธยมศึกษาตอนต้น' : 'มัธยมศึกษาตอนปลาย'));
} elseif (preg_match('/^lop-(\d+)$/', $grade['slug'], $gm) && $country['code'] === 'vn') {
    $lr['typicalAgeRange'] = ((int)$gm[1] + 5) . '-' . ((int)$gm[1] + 6);   // Việt Nam: lớp 1 = age 6-7
    $lr['educationalLevel'] = array($grade['name'], (int)$gm[1] <= 5 ? 'Tiểu học' : ((int)$gm[1] <= 9 ? 'Trung học cơ sở' : 'Trung học phổ thông'));
} elseif (preg_match('/^kelas-(\d+)$/', $grade['slug'], $gm) && $country['code'] === 'id') {
    $lr['typicalAgeRange'] = ((int)$gm[1] + 5) . '-' . ((int)$gm[1] + 6);   // Indonesia: SD kelas 4 = age 9-10
    $lr['educationalLevel'] = array($grade['name'], (int)$gm[1] <= 6 ? 'Sekolah Dasar' : ((int)$gm[1] <= 9 ? 'Sekolah Menengah Pertama' : 'Sekolah Menengah Atas'));
} elseif ($country['code'] === 'jp' && $grade['slug'] === 'elementary') {
    $lr['typicalAgeRange'] = isset($grade['subject']) && $grade['subject'] === 'home' ? '10-12' : '8-12';    // 小学生の保健（3〜6年）・家庭科（5・6年）
    $lr['educationalLevel'] = array($grade['name'], '小学校');
} elseif ($country['code'] === 'jp' && strpos($grade['slug'], 'chu-') === 0) {
    $lr['typicalAgeRange'] = '12-15';   // 中学社会の分野（地理・歴史・公民）
    $lr['educationalLevel'] = array($grade['name'], '中学校');
} elseif ($country['code'] === 'jp' && strpos($grade['slug'], 'grade-') !== 0) {
    $lr['typicalAgeRange'] = '15-18';   // 日本の高校の科目（数学I・物理基礎 など）
    $lr['educationalLevel'] = array($grade['name'], '高等学校');
} elseif ($country['code'] === 'cn' && isset(array('required-1' => 1, 'required-2' => 1, 'elective-1' => 1, 'elective-2' => 1, 'elective-3' => 1)[$grade['slug']])) {
    $ages = array('required-1' => '15-16', 'required-2' => '15-16', 'elective-1' => '16-17', 'elective-2' => '16-17', 'elective-3' => '16-18');
    $lr['typicalAgeRange'] = $ages[$grade['slug']];   // China, 普通高中: 必修 = 高一, 选择性必修 = 高二〜高三
    $lr['educationalLevel'] = array($grade['name'], '普通高中');
} elseif ($country['code'] === 'kr' && isset(array('integrated-science-1' => 1, 'integrated-science-2' => 1, 'physics' => 1, 'chemistry' => 1, 'life-science' => 1, 'earth-science' => 1)[$grade['slug']])) {
    $ages = array('integrated-science-1' => '15-16', 'integrated-science-2' => '15-16', 'physics' => '16-17', 'chemistry' => '16-17', 'life-science' => '16-17', 'earth-science' => '16-17');
    $lr['typicalAgeRange'] = $ages[$grade['slug']];   // Korea, 고등학교: 통합과학1·2 = 1학년, 물리학·화학·생명과학·지구과학 = 2학년
    $lr['educationalLevel'] = array($grade['name'], '고등학교');
} elseif ($country['code'] === 'kr' && isset(array('common-math-1' => 1, 'common-math-2' => 1, 'algebra' => 1, 'calculus-1' => 1, 'probability-and-statistics' => 1, 'calculus-2' => 1, 'geometry' => 1, 'ai-basics' => 1, 'data-science' => 1)[$grade['slug']])) {
    $ages = array('common-math-1' => '15-16', 'common-math-2' => '15-16', 'algebra' => '16-17', 'calculus-1' => '16-17', 'probability-and-statistics' => '17-18', 'calculus-2' => '17-18', 'geometry' => '17-18', 'ai-basics' => '16-18', 'data-science' => '16-18');
    $lr['typicalAgeRange'] = $ages[$grade['slug']];   // Korea, 고등학교: 공통수학1·2 = 1학년, 대수·미적분Ⅰ = 2학년, 확률과 통계 = 2~3학년
    $lr['educationalLevel'] = array($grade['name'], '고등학교');
} elseif (preg_match('/^class-(\d+)$/', $grade['slug'], $gm) && $country['code'] === 'in') {
    $lr['typicalAgeRange'] = ((int)$gm[1] + 5) . '-' . ((int)$gm[1] + 6);   // India: Class 10 = age 15-16
} elseif (preg_match('/^klasse-(\d+)$/', $grade['slug'], $gm) && $country['code'] === 'ch') {
    $lr['typicalAgeRange'] = ((int)$gm[1] + 5) . '-' . ((int)$gm[1] + 6);   // Schweiz (Lehrplan 21): 3. Klasse = age 8-9
    $lr['educationalLevel'] = array($grade['name'], (int)$gm[1] <= 6 ? 'Primarstufe' : 'Sekundarstufe I');
} elseif (preg_match('/^schulstufe-(\d+)$/', $grade['slug'], $gm) && $country['code'] === 'at') {
    $lr['typicalAgeRange'] = ((int)$gm[1] + 5) . '-' . ((int)$gm[1] + 6);   // Österreich: 3. Schulstufe (3. Klasse Volksschule) = age 8-9
    $lr['educationalLevel'] = array($grade['name'], (int)$gm[1] <= 4 ? 'Volksschule' : ((int)$gm[1] <= 8 ? 'Sekundarstufe I (Mittelschule, AHS-Unterstufe)' : 'AHS-Oberstufe'));
} elseif (preg_match('/^klasse-(\d+)$/', $grade['slug'], $gm) && $country['code'] === 'de') {
    $lr['typicalAgeRange'] = ((int)$gm[1] + 5) . '-' . ((int)$gm[1] + 6);   // Germany: Klasse 3 = age 8-9
    if ((int)$gm[1] >= 11) $lr['educationalLevel'] = array($grade['name'], 'Gymnasiale Oberstufe');
} elseif ($country['code'] === 'fr' && isset(array('cp' => 1, 'ce1' => 1, 'ce2' => 1, 'cm1' => 1, 'cm2' => 1, '6e' => 1, '5e' => 1, '4e' => 1, '3e' => 1, 'seconde' => 1, 'premiere' => 1, 'terminale' => 1)[$grade['slug']])) {
    $fy = array('cp' => 6, 'ce1' => 7, 'ce2' => 8, 'cm1' => 9, 'cm2' => 10, '6e' => 11, '5e' => 12, '4e' => 13, '3e' => 14, 'seconde' => 15, 'premiere' => 16, 'terminale' => 17);   // France: CE2 = age 8-9
    $lr['typicalAgeRange'] = $fy[$grade['slug']] . '-' . ($fy[$grade['slug']] + 1);
} elseif ($country['code'] === 'it' && isset(array('classe-prima' => 1, 'classe-seconda' => 1, 'classe-terza' => 1, 'classe-quarta' => 1, 'classe-quinta' => 1, 'prima-media' => 1, 'seconda-media' => 1, 'terza-media' => 1, 'prima-liceo' => 1, 'seconda-liceo' => 1, 'terza-liceo' => 1, 'quarta-liceo' => 1, 'quinta-liceo' => 1)[$grade['slug']])) {
    $iy = array('classe-prima' => 6, 'classe-seconda' => 7, 'classe-terza' => 8, 'classe-quarta' => 9, 'classe-quinta' => 10, 'prima-media' => 11, 'seconda-media' => 12, 'terza-media' => 13, 'prima-liceo' => 14, 'seconda-liceo' => 15, 'terza-liceo' => 16, 'quarta-liceo' => 17, 'quinta-liceo' => 18);   // Italy: classe terza = age 8-9
    $lr['typicalAgeRange'] = $iy[$grade['slug']] . '-' . ($iy[$grade['slug']] + 1);
} elseif (preg_match('/^(\d)-ano$/', $grade['slug'], $gm) && $country['code'] === 'br') {
    $lr['typicalAgeRange'] = ((int)$gm[1] + 5) . '-' . ((int)$gm[1] + 6);   // Brazil: 1º ano = age 6-7, 3º ano = age 8-9
} elseif (preg_match('/^(\d)-primaria$/', $grade['slug'], $gm) && $country['code'] === 'es') {
    $lr['typicalAgeRange'] = ((int)$gm[1] + 5) . '-' . ((int)$gm[1] + 6);   // Spain: 4.º de Primaria = age 9-10
    $lr['educationalLevel'] = array($grade['name'], 'Educación Primaria');
} elseif ($grade['slug'] === 'preescolar' && $country['code'] === 'mx') {
    $lr['typicalAgeRange'] = '5-6';   // México: 3.er grado de preescolar (Fase 2)
    $lr['educationalLevel'] = array('3.er grado de preescolar', 'Educación preescolar');
} elseif (preg_match('/^(\d)-primaria$/', $grade['slug'], $gm) && $country['code'] === 'mx') {
    $lr['typicalAgeRange'] = ((int)$gm[1] + 5) . '-' . ((int)$gm[1] + 6);   // México: 3.er grado de primaria = age 8-9
    $lr['educationalLevel'] = array($grade['name'], 'Educación primaria');
} elseif (preg_match('/^(\d)-bachillerato$/', $grade['slug'], $gm) && $country['code'] === 'mx') {
    $lr['typicalAgeRange'] = ((int)$gm[1] + 14) . '-' . ((int)$gm[1] + 15);   // México: 1.er año de bachillerato = age 15-16
    $lr['educationalLevel'] = array($grade['name'], 'Educación media superior (bachillerato)');
} elseif (preg_match('/^(\d)-secundaria$/', $grade['slug'], $gm) && $country['code'] === 'mx') {
    $lr['typicalAgeRange'] = ((int)$gm[1] + 11) . '-' . ((int)$gm[1] + 12);   // México: 1.er grado de secundaria = age 12-13
    $lr['educationalLevel'] = array($grade['name'], 'Educación secundaria');
} elseif ($country['code'] === 'mx' && isset(array('pensamiento-matematico-1' => 1, 'pensamiento-matematico-2' => 1, 'pensamiento-matematico-3' => 1, 'temas-selectos-1' => 1, 'temas-selectos-2' => 1, 'la-materia-y-sus-interacciones' => 1, 'conservacion-de-la-energia' => 1, 'ecosistemas' => 1, 'reacciones-quimicas' => 1, 'la-energia-en-la-vida-diaria' => 1, 'organismos-herencia-y-evolucion' => 1, 'cultura-digital-1' => 1, 'cultura-digital-2' => 1, 'cultura-digital-3' => 1, 'lengua-y-comunicacion-1' => 1, 'lengua-y-comunicacion-2' => 1, 'lengua-y-comunicacion-3' => 1)[$grade['slug']])) {
    $ages = array('pensamiento-matematico-1' => '15-16', 'pensamiento-matematico-2' => '15-16', 'pensamiento-matematico-3' => '16-17', 'temas-selectos-1' => '16-17', 'temas-selectos-2' => '17-18', 'la-materia-y-sus-interacciones' => '15-16', 'conservacion-de-la-energia' => '15-16', 'ecosistemas' => '16-17', 'reacciones-quimicas' => '16-17', 'la-energia-en-la-vida-diaria' => '17-18', 'organismos-herencia-y-evolucion' => '17-18', 'cultura-digital-1' => '15-16', 'cultura-digital-2' => '15-16', 'cultura-digital-3' => '16-17', 'lengua-y-comunicacion-1' => '15-16', 'lengua-y-comunicacion-2' => '15-16', 'lengua-y-comunicacion-3' => '16-17');
    $lr['typicalAgeRange'] = $ages[$grade['slug']];   // México, bachillerato (MCCEMS): Pensamiento Matemático I = 1.er semestre
    $lr['educationalLevel'] = array($grade['name'], 'Educación media superior (bachillerato)');
} elseif (preg_match('/^(\d)-eso$/', $grade['slug'], $gm) && $country['code'] === 'es') {
    $lr['typicalAgeRange'] = ((int)$gm[1] + 11) . '-' . ((int)$gm[1] + 12);   // Spain: 1.º de ESO = age 12-13
    $lr['educationalLevel'] = array($grade['name'], 'Educación Secundaria Obligatoria');
} elseif (preg_match('/^(\d)-bachillerato$/', $grade['slug'], $gm) && $country['code'] === 'es') {
    $lr['typicalAgeRange'] = ((int)$gm[1] + 15) . '-' . ((int)$gm[1] + 16);   // Spain: 1.º de Bachillerato = age 16-17
    $lr['educationalLevel'] = array($grade['name'], 'Bachillerato');
} elseif (preg_match('/^(\d)-bachillerato-ccss$/', $grade['slug'], $gm) && $country['code'] === 'es') {
    $lr['typicalAgeRange'] = ((int)$gm[1] + 15) . '-' . ((int)$gm[1] + 16);   // Spain: Matemáticas Aplicadas a las Ciencias Sociales I = age 16-17
    $lr['educationalLevel'] = array($grade['name'], 'Bachillerato');
} elseif (preg_match('/^(\d)-serie$/', $grade['slug'], $gm) && $country['code'] === 'br') {
    $lr['typicalAgeRange'] = ((int)$gm[1] + 14) . '-' . ((int)$gm[1] + 15);   // Brazil, Ensino Médio: 1ª série = age 15-16
    $lr['educationalLevel'] = array($grade['name'], 'Ensino Médio');
} elseif ($grade['slug'] === 'grade-r' && $country['code'] === 'za') {
    $lr['typicalAgeRange'] = '5-6';   // South Africa: Grade R (Reception Year), the year before Grade 1
    $lr['educationalLevel'] = array('Grade R', 'Reception Year');
} elseif ($grade['slug'] === 'kindergarten' && $country['code'] === 'kr') {
    $lr['typicalAgeRange'] = '5-6';   // Korea: 유치원 만 5세반 (2019 개정 누리과정)
    $lr['educationalLevel'] = array('유치원', '만 5세', '누리과정');
} elseif ($grade['slug'] === 'kindergarten' && $country['code'] === 'cn') {
    $lr['typicalAgeRange'] = '5-6';   // China: 幼儿园大班 (《3-6岁儿童学习与发展指南》)
    $lr['educationalLevel'] = array('幼儿园大班', '学前教育');
} elseif ($grade['slug'] === 'tk' && $country['code'] === 'id') {
    $lr['typicalAgeRange'] = '5-6';   // Indonesia: TK B (Taman Kanak-kanak), Fase Fondasi
    $lr['educationalLevel'] = array('TK B', 'Taman Kanak-kanak', 'PAUD');
} elseif (preg_match('/^gymnasium-(\d)$/', $grade['slug'], $gm) && $country['code'] === 'ch') {
    $lr['typicalAgeRange'] = ((int)$gm[1] + 14) . '-' . ((int)$gm[1] + 15);   // Switzerland: Gymnasium (4 years to the Matura), 1. Klasse = age 15-16
    $lr['educationalLevel'] = array('Gymnasium', 'Sekundarstufe II', 'Maturitätsschule');
} elseif ($grade['slug'] === 'kindergarten' && $country['code'] === 'ch') {
    $lr['typicalAgeRange'] = '4-6';   // Switzerland: 2 years of Kindergarten, Zyklus 1 of Lehrplan 21
    $lr['educationalLevel'] = array('Kindergarten', 'Zyklus 1');
} elseif ($grade['slug'] === 'kindergarten' && $country['code'] === 'ng') {
    $lr['typicalAgeRange'] = '5-6';   // Nigeria: Kindergarten / Nursery 2, the year before Primary 1 (ECCDE)
    $lr['educationalLevel'] = array('Kindergarten', 'Nursery 2', 'Early Childhood Care and Development Education');
} elseif ($grade['slug'] === 'kindergarten') {
    $lr['typicalAgeRange'] = '5-6';
} elseif ($subject['slug'] === 'science' && in_array($grade['slug'], array('biology', 'chemistry', 'physics', 'earth-and-space-science', 'earth-systems-science'), true)) {
    $lr['typicalAgeRange'] = array('biology' => '14-15', 'chemistry' => '15-16', 'physics' => '16-17', 'earth-and-space-science' => '14-18', 'earth-systems-science' => '16-18')[$grade['slug']];   // US high school science courses (NGSS HS; Texas TEKS)
    $lr['educationalLevel'] = array($grade['name'], 'High school');
} elseif (in_array($grade['slug'], array('english-1', 'english-2', 'english-3', 'english-4'), true)) {
    $lr['typicalAgeRange'] = array('english-1' => '14-15', 'english-2' => '15-16', 'english-3' => '16-17', 'english-4' => '17-18')[$grade['slug']];   // Texas high school English I–IV
    $lr['educationalLevel'] = array($grade['name'], 'High school');
} elseif ($grade['slug'] === 'algebra-1') {
    $lr['typicalAgeRange'] = '14-15';   // usually taken in Grade 9
} elseif ($grade['slug'] === 'geometry') {
    $lr['typicalAgeRange'] = '15-16';   // usually taken in Grade 10
} elseif ($grade['slug'] === 'algebra-2') {
    $lr['typicalAgeRange'] = '16-17';   // usually taken in Grade 11
} elseif ($grade['slug'] === 'precalculus') {
    $lr['typicalAgeRange'] = '17-18';   // usually taken in Grade 12
} elseif ($grade['slug'] === 'foundation') {
    $lr['typicalAgeRange'] = '5-6';   // Australia: first year of school
    // the same year has a different name in each state
    $lr['educationalLevel'] = array('Foundation', 'Prep', 'Kindergarten', 'Pre-primary', 'Reception', 'Transition');
} elseif ($country['code'] === 'us' && isset(array('intro-to-computer-science' => 1, 'ap-computer-science-principles' => 1, 'ap-computer-science-a' => 1)[$grade['slug']])) {
    $lr['typicalAgeRange'] = array('intro-to-computer-science' => '14-16', 'ap-computer-science-principles' => '15-18', 'ap-computer-science-a' => '16-18')[$grade['slug']];
    $lr['educationalLevel'] = array($grade['name'], 'High school');
} elseif ($country['code'] === 'us-tx' && isset(array('fundamentals-of-computer-science' => 1, 'ap-computer-science-principles' => 1, 'ap-computer-science-a' => 1)[$grade['slug']])) {
    $lr['typicalAgeRange'] = array('fundamentals-of-computer-science' => '14-16', 'ap-computer-science-principles' => '15-18', 'ap-computer-science-a' => '16-18')[$grade['slug']];
    $lr['educationalLevel'] = array($grade['name'], 'High school');
} elseif ($country['code'] === 'ca-bc' && preg_match('/^(?:computer-(?:studies|science|programming)|foundations-and-pre-calculus|foundations-of-mathematics|pre-calculus|calculus)-(\d+)$/', $grade['slug'], $gm)) {
    $lr['typicalAgeRange'] = ((int)$gm[1] + 5) . '-' . ((int)$gm[1] + 6);   // B.C.: Computer Science 11 = Grade 11, age 16-17
    $lr['educationalLevel'] = array($grade['name'], 'Grade ' . $gm[1], 'Secondary school');
} elseif ($country['code'] === 'ca-ab' && preg_match('/^mathematics-(\d)0?/', $grade['slug'], $gm)) {
    $ag = array('mathematics-10c' => 15, 'mathematics-20-1' => 16, 'mathematics-20-2' => 16, 'mathematics-30-1' => 17, 'mathematics-30-2' => 17, 'mathematics-31' => 17);   // Alberta: Mathematics 10C = Grade 10
    $a0 = isset($ag[$grade['slug']]) ? $ag[$grade['slug']] : 15;
    $lr['typicalAgeRange'] = $a0 . '-' . ($a0 + 1);
    $lr['educationalLevel'] = array($grade['name'], 'Grade ' . ($a0 - 5), 'High school');
} elseif ($country['code'] === 'ie' && isset(array('senior-infants' => 1, 'first-class' => 1, 'second-class' => 1, 'third-class' => 1, 'fourth-class' => 1, 'fifth-class' => 1, 'sixth-class' => 1, 'first-year' => 1, 'second-year' => 1, 'third-year' => 1, 'fifth-year' => 1, 'sixth-year' => 1)[$grade['slug']])) {
    $iy = array('senior-infants' => 5, 'first-class' => 6, 'second-class' => 7, 'third-class' => 8, 'fourth-class' => 9, 'fifth-class' => 10, 'sixth-class' => 11, 'first-year' => 12, 'second-year' => 13, 'third-year' => 14, 'fifth-year' => 16, 'sixth-year' => 17);   // Ireland: 1st Class = age 6-7, 1st Year = age 12-13
    $lr['typicalAgeRange'] = $iy[$grade['slug']] . '-' . ($iy[$grade['slug']] + 1);
    $lr['educationalLevel'] = array($grade['name'], $iy[$grade['slug']] <= 11 ? 'Primary school' : ($iy[$grade['slug']] <= 14 ? 'Junior Cycle (post-primary)' : 'Senior Cycle (post-primary)'));
} elseif (preg_match('/^year-(\d+)$/', $grade['slug'], $gm) && $country['code'] === 'uk') {
    $lr['typicalAgeRange'] = ((int)$gm[1] + 4) . '-' . ((int)$gm[1] + 5);   // England: Year 4 = age 8-9
} elseif (preg_match('/^(year|form)-(\d+)$/', $grade['slug'], $gm) && $country['code'] === 'my') {
    $ma = $gm[1] === 'year' ? (int)$gm[2] + 6 : (int)$gm[2] + 12;   // Malaysia: Year 1 = age 7-8, Form 1 = age 13-14
    $lr['typicalAgeRange'] = $ma . '-' . ($ma + 1);
    $lr['educationalLevel'] = array($grade['name'], $gm[1] === 'year' ? 'Primary school (KSSR)' : ((int)$gm[2] === 6 ? 'Form 6 (STPM)' : 'Secondary school (KSSM)'));
} elseif (preg_match('/^year-(\d+)$/', $grade['slug'], $gm) && $country['code'] === 'nz') {
    $lr['typicalAgeRange'] = ((int)$gm[1] + 4) . '-' . ((int)$gm[1] + 5);   // New Zealand: Year 1 = age 5-6
    $lr['educationalLevel'] = array($grade['name'], (int)$gm[1] <= 8 ? 'Primary school' : ((int)$gm[1] >= 11 ? 'Secondary school (NCEA)' : 'Secondary school'));
} elseif (preg_match('/^year-(\d+)$/', $grade['slug'], $gm) && $country['code'] === 'au') {
    $lr['typicalAgeRange'] = ((int)$gm[1] + 5) . '-' . ((int)$gm[1] + 6);   // Australia: Year 3 = age 8-9
    if ((int)$gm[1] >= 11) $lr['educationalLevel'] = array($grade['name'], 'Senior secondary');   // Years 11-12
} elseif (preg_match('/^primary-(\d+)$/', $grade['slug'], $gm) && $country['code'] === 'ng') {
    $lr['typicalAgeRange'] = ((int)$gm[1] + 5) . '-' . ((int)$gm[1] + 6);   // Nigeria: Primary 1 at 6, Primary 4 = age 9-10
    $lr['educationalLevel'] = array($grade['name'], 'Primary school (9-Year Basic Education)');
} elseif (preg_match('/^sss-(\d+)$/', $grade['slug'], $gm) && $country['code'] === 'ng') {
    $lr['typicalAgeRange'] = ((int)$gm[1] + 14) . '-' . ((int)$gm[1] + 15);   // Nigeria: SSS 1 = age 15-16; SSS 3 is the year of WAEC and NECO
    $lr['educationalLevel'] = array('Senior Secondary School', 'SSS', 'WAEC', 'NECO');
} elseif (preg_match('/^jss-(\d+)$/', $grade['slug'], $gm) && $country['code'] === 'ng') {
    $lr['typicalAgeRange'] = ((int)$gm[1] + 11) . '-' . ((int)$gm[1] + 12);   // Nigeria: JSS 1 = age 12-13
    $lr['educationalLevel'] = array($grade['name'], 'Junior Secondary School (Upper Basic Education)');
} elseif (preg_match('/^primary-(\d+)$/', $grade['slug'], $gm) && $country['code'] === 'sg') {
    $lr['typicalAgeRange'] = ((int)$gm[1] + 5) . '-' . ((int)$gm[1] + 6);   // Singapore: Primary 4 = age 9-10
} elseif (preg_match('/^secondary-(\d+)$/', $grade['slug'], $gm) && $country['code'] === 'sg') {
    $lr['typicalAgeRange'] = ((int)$gm[1] + 11) . '-' . ((int)$gm[1] + 12);   // Singapore: Secondary 1 = age 12-13
} elseif (preg_match('/^jc-(\d+)$/', $grade['slug'], $gm) && $country['code'] === 'sg') {
    $lr['typicalAgeRange'] = ((int)$gm[1] + 16) . '-' . ((int)$gm[1] + 17);   // Singapore: JC 1 = age 17-18
    $lr['educationalLevel'] = array($grade['name'], 'Junior college (pre-university)');
}
if ($u['standard_code']) {
    $al = array('@type' => 'AlignmentObject', 'alignmentType' => 'teaches',
                'educationalFramework' => $std_name, 'targetName' => $u['standard_code'],
                'targetDescription' => $u['standard_text']);
    if ($u['standard_url']) $al['targetUrl'] = $u['standard_url'];
    $lr['educationalAlignment'] = $al;
}
echo jsonld($lr);
if ($faq) {
    $qs = array();
    foreach ($faq as $f) {
        $qs[] = array('@type' => 'Question', 'name' => $f['q'],
                      'acceptedAnswer' => array('@type' => 'Answer', 'text' => $f['a']));
    }
    echo jsonld(array('@context' => 'https://schema.org', '@type' => 'FAQPage', 'mainEntity' => $qs));
}
// country name for "where do I stand" (the server counts Texas with the US and Ontario / BC with Canada)
$__cc = array('us-tx' => 'us', 'ca-on' => 'ca', 'ca-bc' => 'ca', 'ca-ab' => 'ca');
$__cn = isset($__cc[$country['code']]) ? ($__cc[$country['code']] === 'ca' ? 'Canada' : get_country('us')['name']) : $country['name'];
$__rcc = isset($__cc[$country['code']]) ? $__cc[$country['code']] : ($country['code'] === 'uk' ? 'gb' : $country['code']);
// ranking button: countries compared in this unit's field (fractions, ratios, …; inc/fields.php), or this unit when it is in no field
require_once __DIR__ . '/../inc/fields.php';
$__fd = subject_group($subject['slug']) !== '' ? unit_fields($country['code'], $subject['slug'], $seg[3]) : array();
$__rk = url('ranking/') . '?cc=' . rawurlencode($__rcc)
      . ($__fd ? '&scope=cc&sub=' . subject_group($subject['slug']) . '&fd=' . $__fd[0] : '')
      . ($country['lang'] === 'en' || $country['lang'] === 'en-CA' ? '' : '&lang=' . rawurlencode($country['lang']));
echo '<script>window.WS_CC=' . json_encode($__cn, JSON_UNESCAPED_UNICODE | JSON_HEX_TAG) . ';window.WS_RK=' . json_encode($__rk, JSON_UNESCAPED_SLASHES | JSON_HEX_TAG) . ";</script>\n";
site_footer($country['lang']);
?>
</body>
</html>
