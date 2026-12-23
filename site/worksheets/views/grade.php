<?php
$country = get_country($seg[0]);
$subject = $country ? get_subject($seg[0], $seg[1]) : null;
$grade = $subject ? get_grade($seg[0], $seg[1], $seg[2]) : null;
if (!$grade) not_found();
T(array($country['lang']));
require_once __DIR__ . '/../inc/topics.php';
$units = list_units($seg[0], $seg[1], $seg[2]);
if (!$units) not_found();                       // a grade with no units yet is not shown
$base = $seg[0] . '/' . $seg[1] . '/' . $seg[2] . '/';
$gkey = prog_key($seg[0], $seg[1], $seg[2]);
$crumbs = array(array(T('worksheets'), ''), array($country['name'], $seg[0] . '/'),
                array($subject['name'], $seg[0] . '/' . $seg[1] . '/'),
                array($grade['name'], $base));

// group by domain, keep order
$groups = array();
foreach ($units as $u) { $groups[$u['domain']][] = $u; }
$keys = array();
foreach ($units as $u) { $keys[] = prog_key($seg[0], $seg[1], $seg[2], $u['slug']); }
$MIX = ten_mode($seg[0], $seg[1], $seg[2]);   // 10-question rounds (trial: US Grade 3)
$mxu = array();
foreach ($units as $u) { $mxu[] = array(prog_key($seg[0], $seg[1], $seg[2], $u['slug']), url($base . $u['slug'] . '/'), $u['short_title']); }
$names = array();
foreach ($units as $u) { $names[] = $u['short_title']; }

// English-language pages: a short intro and FAQ, and exam pages named for the searches people make ("SAT Math practice questions")
$EN = strpos($country['lang'], 'en') === 0 && isset($GLOBALS['UI_LANG']) && strpos($GLOBALS['UI_LANG'], 'en') === 0;
$EXAM = is_exam_subject($seg[1]);
$gfull = gs($grade['name'], $subject['name']);
$nU = count($units);
$std = grade_standard($country, $grade);
$domains = array_keys($groups);
$intro = $faq = null;
if ($EN) {
    $paper = $country['paper'] === 'letter' ? 'Letter' : 'A4';
    $gb = topic_gb($seg[0]);
    if ($EXAM) {
        $nq = number_format($nU * 1000);
        $intro = 'Free ' . $gfull . ' practice: ' . $nU . ' skills with 1,000 questions each (' . $nq . ' in all), from starter sets to exam level. '
               . 'Every answer is checked right away with an explanation, and you can print any set as a worksheet with an answer key.';
        $faq = array(
            array('q' => 'What does this ' . $gfull . ' practice cover?',
                  'a' => 'It covers ' . $nU . ' skills' . (count($domains) > 1 ? ' in ' . implode(', ', $domains) : '') . ': ' . implode(', ', array_slice($names, 0, 10)) . ($nU > 10 ? ', and more' : '') . '.'),
            array('q' => 'How many ' . $gfull . ' practice questions are there?',
                  'a' => 'Each skill has 1,000 questions in 100 sets of 10, so there are ' . $nq . ' questions in all. The sets go from starter level to exam level, so you can begin wherever you are.'),
            array('q' => 'How should I ' . ($gb ? 'revise' : 'study') . ' for ' . $gfull . ' with these questions?',
                  'a' => 'Pick a skill, do a 10-question round and read the explanation for every mistake. The questions you got wrong come back for review later. Move up the levels until you reach the exam-level sets, then mix skills with the 10-question challenge.'),
            array('q' => 'Are these official ' . $gfull . ' questions?',
                  'a' => 'No. They are original practice questions written for this site in the style of the published specification (' . $std . '). They are free, and no sign-up is needed.'),
        );
    } else {
        $intro = 'Free ' . $gfull . ' practice aligned to the ' . $std . ': ' . $nU . ' skills' . (count($domains) > 1 ? ' in ' . implode(', ', array_slice($domains, 0, 5)) : '') . '. '
               . 'Each skill has a short lesson, 100 practice questions with instant feedback and a printable ' . $paper . ' worksheet with an answer key.';
        $faq = array(
            array('q' => 'What do students learn in ' . $gfull . '?',
                  'a' => 'This page has ' . $nU . ' ' . $gfull . ' skills' . (count($domains) > 1 ? ' in ' . implode(', ', $domains) : '') . ', including ' . implode(', ', array_slice($names, 0, 8)) . '.'),
            array('q' => 'Which standards do these ' . $gfull . ' worksheets follow?',
                  'a' => 'Every skill follows the ' . $std . '. The code for each skill is shown under its name.'),
            array('q' => 'How should my child use these worksheets?',
                  'a' => 'Choose a skill, read the short lesson, then answer the practice questions online: every answer is checked right away with an explanation. '
                       . 'Questions your child misses come back for review later. Print the ' . $paper . ' worksheet for extra practice; the answer key is on the last page.'),
            array('q' => 'Are these ' . $gfull . ' worksheets free?',
                  'a' => 'Yes. The lessons, the online practice and the printable worksheets with answer keys are free for home and classroom use. No sign-up is needed.'),
        );
    }
}

page_head(array(
    'lang' => $country['lang'], 'hreflang' => $country['hreflang'],
    'title' => ($EN && $EXAM ? $gfull . ' Practice Questions: ' . number_format($nU * 1000) . ' Free Questions with Answers'
              : gws($grade['name'], $subject['name']) . (($ctag = country_tag($seg[0], $seg[1])) !== '' ? ' (' . $ctag . ')' : '') . T('grade_title_sfx')) . ' | ' . SITE_NAME,
    'desc' => $EN && $EXAM ? 'Free ' . $gfull . ' practice questions: ' . $nU . ' skills with 1,000 questions each, from easy to exam level, with answers and explanations: ' . implode(', ', array_slice($names, 0, 5)) . '.'
              : fr_elide(sprintf(T('grade_desc'), $grade['name'], lc($subject['name']), grade_standard($country, $grade),
                      implode(T('list_sep'), array_slice($names, 0, 6)))),
    'canonical' => $base, 'image' => preview_path($base),
));
site_header($crumbs);
?>
<main class="sn-wrap">
<h1><?= h($EN && $EXAM ? $gfull . ' Practice Questions' : gws($grade['name'], $subject['name'])) ?></h1>
<?php if ($MIX): ?><div class="mx-sum" data-mx-sum="<?= h(json_encode($mxu, JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE)) ?>"></div><div class="rv-box" hidden></div><?php endif; ?>

<section class="lv" aria-label="Rank"<?= rank_attrs($seg[0], $seg[1], $seg[2], $units, gs($grade['name'], $subject['name']), 'card') ?>></section>

<?php foreach ($groups as $domain => $list): ?>
<h2><?= h($domain) ?></h2>
<ul class="sx-list">
<?php foreach ($list as $u): $up = $base . $u['slug'] . '/'; ?>
<li><div class="m"><a class="t" href="<?= url($up) ?>"><?= h($u['title']) ?></a>
  <span class="d"><?= h($u['standard_code']) ?> · <?= is_exam_subject($seg[1]) ? ($EN ? '1,000' : '1000') : 100 ?> <?= h(T('questions')) ?></span>
  <?php if ($MIX): ?><span class="mx-st" data-mx="<?= h(prog_key($seg[0], $seg[1], $seg[2], $u['slug'])) ?>"></span><?php endif; ?>
  <span class="sp-bar" data-prog="<?= h(prog_key($seg[0], $seg[1], $seg[2], $u['slug'])) ?>" data-sets="<?= $MIX ? 10 : 5 ?>" data-per="<?= $MIX ? 10 : 20 ?>"></span></div>
  <p class="act"><a class="q" href="<?= url($up) ?>"><?= h(T($MIX ? 'mix_go' : 'learn_quiz')) ?></a><a href="<?= url($up . 'print/') ?>"><?= h(T('print')) ?></a><?php if ($u['pdf_url']): ?><a class="f" href="<?= h($u['pdf_url']) ?>" download><?= h(T('pdf')) ?></a><?php endif; ?></p></li>
<?php endforeach; ?>
</ul>
<?php endforeach; ?>

<?php require_once __DIR__ . '/../inc/angle3d.php'; echo angle3d_card($seg[0], $seg[1], $seg[2]); ?>
<p class="lv-clear"><button type="button" class="sp-clear" data-prog-clear="<?= h($gkey) ?>"><span class="sp-clear-t"><?= h(T('clear_grade')) ?></span></button></p>

<?php
require_once __DIR__ . '/../inc/topics.php';
$gtopics = array(); $tdefs = topic_defs($seg[0], $seg[1]);
foreach (topics_for($seg[0], $seg[1]) as $tk => $tu) {
    foreach ($tu as $x) { if ($x['grade'] === $seg[2]) { $gtopics[$tk] = topic_name($tdefs[$tk], $seg[0]); break; } }
}
if ($gtopics): ?>
<h2 id="topics"><?= h($EN ? $gfull . ' by topic' : sprintf(T('topics_all'), lc(T('grades')))) ?></h2>
<ul class="tp-chips">
<?php foreach ($gtopics as $tk => $tn): ?>
  <li><?php $tgp = topic_grade_path($country, $seg[1], $tk, $seg[2]); ?><a href="<?= url($tgp !== '' ? $tgp : $seg[0] . '/' . $seg[1] . '/topics/' . $tk . '/') ?>"><?= h($tgp !== '' ? ($EN ? $grade['name'] . ' ' . $tn : tg('chip', array('t' => $tn, 'g' => $grade['name'], 'gl' => tg_lcf($grade['name'], tg_lang($country))), tg_lang($country))) : $tn) ?></a></li>
<?php endforeach; ?>
</ul>
<?php endif; ?>

<h2 id="print"><?= h(T('print_sheets')) ?></h2>
<div class="sx-hero"><p><?= h(T('print_note')) ?>. <?= h(T('license')) ?></p></div>
<ul class="pg">
<?php foreach ($units as $u): ?>
  <li><a href="<?= url($base . $u['slug'] . '/print/') ?>"><span class="pg-doc" aria-hidden="true"><i></i><i></i><i></i><i></i></span><span class="t"><?= h($u['short_title']) ?></span><span class="d"><?= h($u['standard_code']) ?></span><span class="f"><?= h(strtoupper($country['paper'])) ?> · <?= h(T('pages4')) ?></span></a></li>
<?php endforeach; ?>
</ul>
<?php
$ograd = qa('SELECT g.slug, g.name FROM ws_grade g WHERE g.country=? AND g.subject=?
             AND EXISTS (SELECT 1 FROM ws_unit u WHERE u.country=g.country AND u.subject=g.subject AND u.grade=g.slug)
             ORDER BY g.sort', array($seg[0], $seg[1]));
if (count($ograd) > 1): ?>
<h2 id="grades"><?= h(T('pick_grade')) ?></h2>
<ul class="tp-chips">
<?php foreach ($ograd as $og): ?>
  <li><?php if ($og['slug'] === $seg[2]): ?><span aria-current="page"><?= h($og['name']) ?></span><?php else: ?><a href="<?= url($seg[0] . '/' . $seg[1] . '/' . $og['slug'] . '/') ?>"><?= h(gws($og['name'], $subject['name'])) ?></a><?php endif; ?></li>
<?php endforeach; ?>
</ul>
<?php endif; ?>
<?php if ($faq): ?>
<section class="sn-faq">
<h2><?= h(T('faq')) ?></h2>
<?php foreach ($faq as $f): ?>
  <details><summary><?= h($f['q']) ?></summary><div class="sn-a"><?= h($f['a']) ?></div></details>
<?php endforeach; ?>
</section>
<?php endif; ?>
<?php if ($intro): ?><div class="sx-hero sx-about"><p><?= h($intro) ?></p></div><?php endif; ?>
<?php if (trim($grade['intro']) !== ''): ?><div class="sx-hero sx-about"><p><?= h($grade['intro']) ?></p></div><?php endif; ?>
</main>
<?php
echo breadcrumb_ld($crumbs);
$items = array();
foreach ($units as $i => $u) {
    $items[] = array('@type' => 'ListItem', 'position' => $i + 1, 'name' => $u['title'],
                     'url' => abs_url($base . $u['slug'] . '/'));
}
echo jsonld(array('@context' => 'https://schema.org', '@type' => 'CollectionPage',
    'name' => gws($grade['name'], $subject['name']), 'url' => abs_url($base),
    'inLanguage' => $country['hreflang'],
    'mainEntity' => array('@type' => 'ItemList', 'itemListElement' => $items)));
if ($faq) {
    $qs = array();
    foreach ($faq as $f) $qs[] = array('@type' => 'Question', 'name' => $f['q'], 'acceptedAnswer' => array('@type' => 'Answer', 'text' => $f['a']));
    echo jsonld(array('@context' => 'https://schema.org', '@type' => 'FAQPage', 'mainEntity' => $qs));
}
site_footer($country['lang']);
?>
</body>
</html>
