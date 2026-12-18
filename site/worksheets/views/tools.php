<?php
/* /worksheets/tools/{lang}/ : every study tool in one language, and the grade calculator of every country that uses it */
require_once __DIR__ . '/../inc/tools.php';
require_once __DIR__ . '/../inc/home_text.php';
$TL = tool_langs();
$code = $seg[1]; $lg = $TL[$code]; $X = tool_text($code);
T(array($lg[0]));
$ccs = array(); $names = array();
foreach (qa('SELECT code, name, lang FROM ws_country ORDER BY sort') as $c) if (tool_lang_of($c['lang']) === $code && grade_tool_country($c['code']) === $c['code']) { $ccs[] = $c['code']; $names[$c['code']] = $c['name']; }
$base = 'tools/' . $code . '/';
$crumbs = array(array(T('worksheets'), ''), array($X['btn'], $base));
page_head(array('lang' => $lg[1], 'title' => $X['title'] . ' | ' . SITE_NAME, 'desc' => $X['desc'], 'canonical' => $base, 'sheet' => true,
                'alternates' => tool_alternates(), 'head' => tools_css()));
site_header($crumbs);
?>
<main class="sn-wrap">
<h1><?= h($X['h1']) ?></h1>
<?= finder_box($lg[0], array()) ?>
<?php if (!empty($X['games'])) { ?><h2 id="games"><?= h($X['gbtn']) ?></h2>
<?= tool_cards_html(game_cards_of($code)) ?>
<h2 id="tools"><?= h($X['btn']) ?></h2>
<?php } ?><?= tool_cards_html(tool_cards_of($code)) ?>
<?php if (!empty($X['mgroups'])) { $mgs = $X['mgroups']; ?><h2 id="money"><?= h($X['mbtn']) ?></h2>
<?php foreach ($mgs as $g) { $mc = get_country($g['cc'][0]); if (count($mgs) > 1) { ?><h3 class="at-mh"><?= flag_img($g['cc'][0]) ?><?= h($mc ? $mc['name'] : '') ?></h3>
<?php } ?><?= tool_cards_html(money_cards_of($code, $g)) ?>
<?php } } ?>
<?php if ($ccs) { $G = grade_tools(); ?>
<?php if (count($ccs) > 1) { ?><h2><?= h($G[$ccs[0]]['n'] === 'GPA and grade calculator' ? 'Grade calculators by country' : $G[$ccs[0]]['n']) ?></h2><?php } ?>
<ul class="apt<?= count($ccs) > 1 ? ' apt-c' : '' ?>">
<?php foreach ($ccs as $c) { ?>  <li><a href="<?= url($c . '/grade-calculator/') ?>"><?= tool_icon('grade-calculator') ?><b><?= h($G[$c]['n']) ?></b><?php if (count($ccs) > 1) { ?><i><?= flag_img($c) ?><?= h($names[$c]) ?></i><?php } ?></a></li>
<?php } ?></ul>
<?php } ?>
<p class="at-lead"><?= h($X['desc']) ?></p>
<dl class="at-dl">
<?php foreach ($X['tools'] as $s => $t) { ?><dt><a href="<?= url($base . $s . '/') ?>"><?= h($t['n']) ?></a></dt><dd><?= h($t['d']) ?></dd>
<?php } ?></dl>
</main>
<?php
$il = array(); $i = 0;
foreach ($X['tools'] as $s => $t) $il[] = array('@type' => 'ListItem', 'position' => ++$i, 'name' => $t['n'], 'url' => abs_url($base . $s . '/'));
echo jsonld(array('@context' => 'https://schema.org', '@type' => 'ItemList', 'name' => $X['h1'], 'itemListElement' => $il)), breadcrumb_ld($crumbs), finder_js();
site_footer($lg[0], false);
?>
</body>
</html>
