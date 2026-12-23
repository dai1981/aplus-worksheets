<?php
$country = get_country($seg[0]);
$subject = $country ? get_subject($seg[0], $seg[1]) : null;
if (!$subject) not_found();
T(array($country['lang']));
$country['standard'] = subject_standard($country, $seg[1]);
$grades = qa('SELECT g.*, (SELECT COUNT(*) FROM ws_unit u WHERE u.country=g.country AND u.subject=g.subject AND u.grade=g.slug) AS n
              FROM ws_grade g WHERE g.country=? AND g.subject=? ORDER BY g.sort', array($seg[0], $seg[1]));
$grades = array_values(array_filter($grades, function ($g) { return $g['n'] > 0; }));   // hide grades with no units yet
$base = $seg[0] . '/' . $seg[1] . '/';
require_once __DIR__ . '/../inc/topics.php';
$topics = topics_for($seg[0], $seg[1]);
$tdefs = topic_defs($seg[0], $seg[1]);
require_once __DIR__ . '/../inc/subj_text.php';
$cstd = std_short($country['standard']);   // short name at the top; the full text is at the end of the page
$EXAM = is_exam_subject($seg[1]);
$crumbs = array(array(T('worksheets'), ''), array($country['name'], $seg[0] . '/'),
                array($subject['name'], $base));

page_head(array(
    'lang' => $country['lang'], 'hreflang' => $country['hreflang'],
    'title' => fr_elide(sprintf(T('subj_title'), $subject['name'], T('by_grade'), $cstd)) . ' | ' . SITE_NAME,
    'desc' => str_replace("\n", ' ', $subject['intro']),
    'canonical' => $base,
));
site_header($crumbs);
?>
<main class="sn-wrap">
<h1><?= h(fr_elide(sprintf(T('subj_h1'), $subject['name']))) ?></h1>
<?php $sf = subj_feats($country['lang']); ?>
<div class="sx-hero sx-feat">
<?php if ($grades): ?><p class="sx-range"><?= subj_icon('range') ?><span><?= $EXAM ? '' : h($grades[0]['name'] . (count($grades) > 1 ? ' – ' . $grades[count($grades) - 1]['name'] : '')) . ' · ' ?><?= h($cstd) ?></span></p><?php endif; ?>
<ul>
  <li><?= subj_icon('lesson') ?><span><?= h($sf[0]) ?></span></li>
  <li><?= subj_icon('print') ?><span><?= h($sf[2]) ?></span></li>
  <li><?= subj_icon('free') ?><span><?= h(T('free')) ?></span></li>
</ul>
</div>
<?php require_once __DIR__ . '/../inc/angle3d.php'; echo angle3d_card($seg[0], $seg[1]); ?>
<h2><?= h(T('pick_grade')) ?></h2>
<ul class="sx-grades">
<?php foreach ($grades as $gi => $g): ?>
  <li><a href="<?= url($base . $g['slug'] . '/') ?>"><span class="gi"><?= grade_icon($gi, count($grades)) ?></span><span class="gn"><?= h($g['name']) ?></span><span class="n"><?= subj_icon('list', 14) ?><?= h(sprintf(T('skills_count'), $g['n'])) ?></span><span class="lv-tile"<?= rank_attrs($seg[0], $seg[1], $g['slug'], list_units($seg[0], $seg[1], $g['slug']), gs($g['name'], $subject['name']), 'tile') ?>></span></a></li>
<?php endforeach; ?>
</ul>
<?php if ($topics): ?>
<h2 id="topics"><a href="<?= url($base . 'topics/') ?>"><?= h(T('browse_topic')) ?></a></h2>
<ul class="tp-chips">
<?php foreach ($topics as $tk => $tu): ?>
  <li><a href="<?= url($base . 'topics/' . $tk . '/') ?>"><?= h(topic_name($tdefs[$tk], $seg[0])) ?><span class="n"><?= count($tu) ?></span></a></li>
<?php endforeach; ?>
</ul>
<?php endif; ?>
<?php if (trim($subject['intro']) !== ''): ?>
<p class="sx-about"><?= nl2br(h(trim($subject['intro']))) ?></p>
<?php endif; ?>
<?php if ($cstd !== $country['standard']): ?>
<p class="sx-about"><?= h($country['standard']) ?></p>
<?php endif; ?>
</main>
<?php
echo breadcrumb_ld($crumbs);
site_footer($country['lang']);
?>
</body>
</html>
