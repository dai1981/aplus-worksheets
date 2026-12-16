<?php
/* /worksheets/{country}/{subject}/topics/{topic}/{grade}/ : one topic in one grade ("grade 4 fractions worksheets").
   English-language countries only, and only when the grade has TOPIC_GRADE_MIN or more units of the topic
   (inc/topics.php). Each skill shows its key idea and one sample question with the answer. */
require_once __DIR__ . '/../inc/topics.php';
$country = get_country($seg[0]);
$subject = $country ? get_subject($seg[0], $seg[1]) : null;
if (!$subject || !topic_grade_lang_ok($country)) not_found();
T(array($country['lang']));
$country['standard'] = subject_standard($country, $seg[1]);
$defs = topic_defs($seg[0], $seg[1]);
$all = topics_for($seg[0], $seg[1]);
$tk = $seg[3];
if (!isset($all[$tk])) not_found();
$groups = topic_grade_groups($all[$tk]);
$gk = $seg[4];
if (!isset($groups[$gk])) not_found();
$grade = get_grade($seg[0], $seg[1], $gk);
if (!$grade) not_found();

$units = $groups[$gk];
$name = topic_name($defs[$tk], $seg[0]);
$lc = topic_lc($name);
$gname = $grade['name'];
$sname = $subject['name'];
$sbase = $seg[0] . '/' . $seg[1] . '/';
$tpath = $sbase . 'topics/' . $tk . '/';
$path = $tpath . $gk . '/';
$gpath = $sbase . $gk . '/';
$paper = $country['paper'] === 'letter' ? 'Letter' : 'A4';
$crumbs = array(array(T('worksheets'), ''), array($country['name'], $seg[0] . '/'),
                array($sname, $sbase), array($name, $tpath), array($gname, $path));

// full rows: key idea, explanation and one sample question per skill
$full = array();
foreach ($units as $u) {
    $r = get_unit($seg[0], $seg[1], $gk, $u['slug']);
    if (!$r) continue;
    $sample = null;
    $sets = json_decode($r['sets_json'], true);
    if (is_array($sets)) {
        foreach (array(0, 1, 2) as $si) {
            if (!isset($sets[$si]['items'])) continue;
            foreach ($sets[$si]['items'] as $it) {
                if (strpos($it['q'], '<svg') !== false || strlen(strip_tags($it['q'])) > 220 || !isset($it['c'][$it['a']])) continue;
                $bad = false;
                foreach ($it['c'] as $c) if (strpos($c, '<svg') !== false) $bad = true;
                if ($bad) continue;
                $sample = $it; break 2;
            }
        }
    }
    $full[] = array('u' => $u, 'key_sub' => $r['key_sub'], 'sample' => $sample);
}
$titles = array(); $codes = array();
foreach ($units as $u) { $titles[] = $u['short_title']; foreach (preg_split('/\s*,\s*/', $u['standard_code']) as $c) if ($c !== '') $codes[$c] = true; }
$codes = array_keys($codes);

// the topic in the grades before and after
$order = array(); foreach ($all[$tk] as $u) $order[$u['grade']] = $u['grade_name'];
$gl = array_keys($order); $gi = array_search($gk, $gl, true);
$prev = $gi > 0 ? $gl[$gi - 1] : null;
$next = $gi < count($gl) - 1 ? $gl[$gi + 1] : null;
$by = array(); foreach ($all[$tk] as $u) $by[$u['grade']][] = $u['short_title'];
$n = count($units);
$pr = topic_gb($seg[0]) ? 'practise' : 'practice';   // the verb (British spelling for the British-style countries)

$h1 = $gname . ' ' . $name . ' Worksheets';
$faq = array(
    array('q' => 'What ' . $lc . ' skills are taught in ' . $gname . '?',
          'a' => 'This page has ' . $n . ' ' . $gname . ' ' . $lc . ' skills: ' . implode(', ', $titles) . '. '
               . 'Each one has a short lesson, 100 practice questions and a printable worksheet with an answer key.'),
    array('q' => 'Which standards do these ' . $gname . ' ' . $lc . ' worksheets follow?',
          'a' => 'They follow the ' . $country['standard'] . ($codes ? ' (' . implode(', ', array_slice($codes, 0, 8)) . ')' : '') . '.'),
);
if ($prev || $next) {
    $a = '';
    if ($prev) $a .= 'Before ' . $gname . ', ' . $order[$prev] . ' covers ' . implode(', ', array_slice($by[$prev], 0, 4)) . '. ';
    if ($next) $a .= 'After it, ' . $order[$next] . ' goes on to ' . implode(', ', array_slice($by[$next], 0, 4)) . '.';
    $faq[] = array('q' => 'What comes before and after ' . $gname . ' ' . $lc . '?', 'a' => trim($a));
}
$faq[] = array('q' => 'How should my child ' . $pr . ' ' . $lc . ' with these worksheets?',
               'a' => 'Start with the first skill, read the short lesson, then answer the practice questions online: every answer is checked right away and the explanation shows how to solve it. '
                    . 'Redo the questions you missed, then print the ' . $paper . ' worksheet for extra practice. The answer key is on the last page.');
$faq[] = array('q' => 'Are these ' . $gname . ' ' . $lc . ' worksheets free?',
               'a' => 'Yes. The lessons, the online practice and the printable worksheets with answer keys are free for home and classroom use. No sign-up is needed.');

page_head(array(
    'lang' => $country['lang'], 'hreflang' => $country['hreflang'],
    'title' => $h1 . ': Free ' . $sname . ' Practice with Answers | ' . SITE_NAME,
    'desc' => 'Free ' . $gname . ' ' . $lc . ' worksheets aligned to the ' . $country['standard'] . ': '
              . implode(', ', array_slice($titles, 0, 5)) . '. Lessons, 100 practice questions per skill and printable answer keys.',
    'canonical' => $path,
));
site_header($crumbs);
?>
<main class="sn-wrap">
<span class="sn-grade"><?= h($gname . ' · ' . $country['standard']) ?></span>
<h1><?= h($h1) ?></h1>
<div class="sx-hero"><p><?= h(topic_blurb($defs[$tk], $seg[0])) ?> <?= h('In ' . $gname . ' there are ' . $n . ' ' . $lc . ' skills to ' . $pr . ': ' . implode(', ', $titles) . '. Each has a short lesson, 100 questions with instant feedback and a printable ' . $paper . ' worksheet with an answer key.') ?></p></div>

<?php foreach ($full as $x): $u = $x['u']; $up = $gpath . $u['slug'] . '/'; ?>
<section class="tg-skill">
<h2><a href="<?= url($up) ?>"><?= h($u['title']) ?></a></h2>
<p class="d"><?= h($u['standard_code']) ?> · 100 <?= h(T('questions')) ?></p>
<?php if ($u['key_big']): ?><p class="k"><b><?= h($u['key_big']) ?></b><?= $x['key_sub'] ? ' ' . h($x['key_sub']) : '' ?></p><?php endif; ?>
<?php if ($x['sample']): $s = $x['sample']; ?>
<div class="tg-q"><p class="tg-ql"><?= h('Sample question') ?></p><div class="tg-qt"><?= $s['q'] ?></div>
<ol type="A" class="tg-c"><?php foreach ($s['c'] as $c): ?><li><?= $c ?></li><?php endforeach; ?></ol>
<details><summary><?= h('Show the answer') ?></summary><div class="sn-a"><b><?= h('Answer:') ?></b> <?= $s['c'][$s['a']] ?><?= !empty($s['e']) ? '<br>' . $s['e'] : '' ?></div></details></div>
<?php endif; ?>
<p class="act"><a class="q" href="<?= url($up) ?>"><?= h(T('learn_quiz')) ?></a><a href="<?= url($up . 'print/') ?>"><?= h(T('print')) ?></a></p>
</section>
<?php endforeach; ?>

<section class="sn-faq">
<h2><?= h(T('faq')) ?></h2>
<?php foreach ($faq as $f): ?>
  <details><summary><?= h($f['q']) ?></summary><div class="sn-a"><?= h($f['a']) ?></div></details>
<?php endforeach; ?>
</section>

<h2><?= h($name . ' in other ' . strtolower(T('grades'))) ?></h2>
<ul class="tp-chips">
<?php foreach ($order as $og => $on): ?>
  <li><?php if ($og === $gk): ?><span aria-current="page"><?= h($on) ?></span><?php else: $tp = topic_grade_path($country, $seg[1], $tk, $og); ?><a href="<?= url($tp !== '' ? $tp : $tpath . '#' . $og) ?>"><?= h($on . ' ' . $name) ?></a><?php endif; ?></li>
<?php endforeach; ?>
</ul>
<p class="tg-more"><a href="<?= url($tpath) ?>"><?= h('All ' . $lc . ' worksheets') ?></a> · <a href="<?= url($gpath) ?>"><?= h(gws($gname, $sname)) ?></a></p>
</main>
<?php
echo breadcrumb_ld($crumbs);
$items = array();
foreach ($units as $i => $u) $items[] = array('@type' => 'ListItem', 'position' => $i + 1, 'name' => $u['title'], 'url' => abs_url($gpath . $u['slug'] . '/'));
echo jsonld(array('@context' => 'https://schema.org', '@type' => 'CollectionPage',
    'name' => $h1, 'description' => topic_blurb($defs[$tk], $seg[0]), 'url' => abs_url($path),
    'inLanguage' => $country['hreflang'], 'isAccessibleForFree' => true,
    'about' => array('@type' => 'Thing', 'name' => $name),
    'educationalLevel' => $gname,
    'mainEntity' => array('@type' => 'ItemList', 'numberOfItems' => count($items), 'itemListElement' => $items)));
$qs = array();
foreach ($faq as $f) $qs[] = array('@type' => 'Question', 'name' => $f['q'], 'acceptedAnswer' => array('@type' => 'Answer', 'text' => $f['a']));
echo jsonld(array('@context' => 'https://schema.org', '@type' => 'FAQPage', 'mainEntity' => $qs));
site_footer($country['lang']);
?>
</body>
</html>
