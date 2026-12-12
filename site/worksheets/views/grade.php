<?php
$country = get_country($seg[0]);
$subject = $country ? get_subject($seg[0], $seg[1]) : null;
$grade = $subject ? get_grade($seg[0], $seg[1], $seg[2]) : null;
if (!$grade) not_found();
T(array($country['lang']));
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

page_head(array(
    'lang' => $country['lang'], 'hreflang' => $country['hreflang'],
    'title' => gws($grade['name'], $subject['name'])
             . (($ctag = country_tag($seg[0], $seg[1])) !== '' ? ' (' . $ctag . ')' : '') . T('grade_title_sfx') . ' | ' . SITE_NAME,
    'desc' => fr_elide(sprintf(T('grade_desc'), $grade['name'], lc($subject['name']), grade_standard($country, $grade),
                      implode(T('list_sep'), array_slice($names, 0, 6)))),
    'canonical' => $base, 'image' => preview_path($base),
));
site_header($crumbs);
?>
<main class="sn-wrap">
<h1><?= h(gws($grade['name'], $subject['name'])) ?></h1>
<?php if ($MIX): ?><div class="mx-sum" data-mx-sum="<?= h(json_encode($mxu, JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE)) ?>"></div><div class="rv-box" hidden></div><?php endif; ?>

<section class="lv" aria-label="Rank"<?= rank_attrs($seg[0], $seg[1], $seg[2], $units, gs($grade['name'], $subject['name']), 'card') ?>></section>

<?php foreach ($groups as $domain => $list): ?>
<h2><?= h($domain) ?></h2>
<ul class="sx-list">
<?php foreach ($list as $u): $up = $base . $u['slug'] . '/'; ?>
<li><div class="m"><a class="t" href="<?= url($up) ?>"><?= h($u['title']) ?></a>
  <span class="d"><?= h($u['standard_code']) ?> · 100 <?= h(T('questions')) ?></span>
  <?php if ($MIX): ?><span class="mx-st" data-mx="<?= h(prog_key($seg[0], $seg[1], $seg[2], $u['slug'])) ?>"></span><?php endif; ?>
  <span class="sp-bar" data-prog="<?= h(prog_key($seg[0], $seg[1], $seg[2], $u['slug'])) ?>" data-sets="<?= $MIX ? 10 : 5 ?>" data-per="<?= $MIX ? 10 : 20 ?>"></span></div>
  <p class="act"><a class="q" href="<?= url($up) ?>"><?= h(T($MIX ? 'mix_go' : 'learn_quiz')) ?></a><a href="<?= url($up . 'print/') ?>"><?= h(T('print')) ?></a><?php if ($u['pdf_url']): ?><a class="f" href="<?= h($u['pdf_url']) ?>" download><?= h(T('pdf')) ?></a><?php endif; ?></p></li>
<?php endforeach; ?>
</ul>
<?php endforeach; ?>

<p class="lv-clear"><button type="button" class="sp-clear" data-prog-clear="<?= h($gkey) ?>"><span class="sp-clear-t"><?= h(T('clear_grade')) ?></span></button></p>

<?php
require_once __DIR__ . '/../inc/topics.php';
$gtopics = array(); $tdefs = topic_defs($seg[0], $seg[1]);
foreach (topics_for($seg[0], $seg[1]) as $tk => $tu) {
    foreach ($tu as $x) { if ($x['grade'] === $seg[2]) { $gtopics[$tk] = topic_name($tdefs[$tk], $seg[0]); break; } }
}
if ($gtopics): ?>
<h2 id="topics"><?= h(sprintf(T('topics_all'), lc(T('grades')))) ?></h2>
<ul class="tp-chips">
<?php foreach ($gtopics as $tk => $tn): ?>
  <li><a href="<?= url($seg[0] . '/' . $seg[1] . '/topics/' . $tk . '/') ?>"><?= h($tn) ?></a></li>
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
site_footer($country['lang']);
?>
</body>
</html>
