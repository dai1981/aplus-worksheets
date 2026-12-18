<?php
require_once __DIR__ . '/../inc/home_text.php';
require_once __DIR__ . '/../inc/tools.php';
$country = get_country($seg[0]);
if (!$country) not_found();
T(array($country['lang']));
$subjects = qa('SELECT * FROM ws_subject WHERE country=? ORDER BY sort, name', array($country['code']));
$base = $country['code'] . '/';
$stds = array();
foreach ($subjects as $s) $stds[subject_standard($country, $s['slug'])] = 1;   // math and science can follow different standards
$gr = array();
foreach (qa('SELECT country, subject, slug, name FROM ws_grade WHERE country=? ORDER BY sort', array($country['code'])) as $g)
    $gr[$g['country'] . '/' . $g['subject']][] = $g;
$crumbs = array(array(T('worksheets'), ''), array($country['name'], $base));

page_head(array(
    'lang' => $country['lang'], 'hreflang' => $country['hreflang'],
    'title' => sprintf(T('country_title'), $country['name'], implode(', ', array_keys($stds))) . ' | ' . SITE_NAME,
    'desc' => $country['intro'],
    'canonical' => $base, 'head' => tools_css($country['lang']),
));
site_header($crumbs);
?>
<main class="sn-wrap hm">
<h1><?= h(sprintf(T('country_h1'), $country['name'])) ?></h1>
<?= finder_box($country['lang'], array($country['code'])) ?>
<?php home_country($country, $subjects, $gr, true); ?>
<?= games_section($country['lang']) ?>
<?= tools_section($country['lang'], array($country['code'])) ?>
<?= money_section($country['lang'], array($country['code'])) ?>
<section class="hm-about">
<p><?= h($country['intro']) ?></p>
<ul class="hm-stds">
<?php foreach ($subjects as $s) { ?>  <li><b><?= h($s['name']) ?></b>: <?= h(subject_standard($country, $s['slug'])) ?></li>
<?php } ?>
</ul>
</section>
</main>
<?php
echo breadcrumb_ld($crumbs), finder_js($country['lang']);
site_footer($country['lang'], false);
?>
</body>
</html>
