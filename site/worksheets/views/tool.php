<?php
/* One study tool: /worksheets/tools/{lang}/{slug}/ ($TOOL_CC not set) or /worksheets/{country}/grade-calculator/ ($TOOL_CC = country).
   The tool itself is drawn by assets/tools.js; the words below it are in the HTML. */
require_once __DIR__ . '/../inc/tools.php';
require_once __DIR__ . '/../inc/home_text.php';
$TL = tool_langs(); $mg = null;
if (isset($TOOL_CC)) {
    $country = get_country($TOOL_CC);
    if (!$country) not_found();
    $code = tool_lang_of($country['lang']); $G = grade_tools(); $t = $G[$TOOL_CC];
    $slug = 'grade-calculator'; $path = $TOOL_CC . '/grade-calculator/'; $uil = $country['lang']; $hlang = $country['lang'];
    $X = tool_text($code);
    T(array($country['lang']));
    $crumbs = array(array(T('worksheets'), ''), array($country['name'], $TOOL_CC . '/'), array($t['n'], $path));
    $cards = array_slice(tool_cards_of($code, array(), ''), 0, 8);
    $cfg = array('modes' => $t['modes'], 'rows' => $t['rows']);
    $alt = array(); $hl = $country['hreflang'];
} else {
    $code = $seg[1]; $slug = $seg[2]; $X = tool_text($code); $t = $X['tools'][$slug]; $path = 'tools/' . $code . '/' . $slug . '/';
    $uil = $TL[$code][0]; $hlang = $TL[$code][1];
    T(array($uil));
    $isg = !empty($X['games']) && in_array($slug, $X['games'], true);     // a learning game: the game list below and in the path, a tool: the tools
    $ism = !empty($X['money']) && in_array($slug, $X['money'], true);     // a money simulator: the money list of its country (?c=gbp picks the group)
    $mg = $ism ? money_group($code, array(), isset($_GET['c']) && is_string($_GET['c']) ? $_GET['c'] : '', $slug) : null;
    $crumbs = array(array(T('worksheets'), ''), $isg ? array($X['gbtn'], 'tools/' . $code . '/#games') : ($ism ? array($X['mbtn'], 'tools/' . $code . '/#money') : array($X['btn'], 'tools/' . $code . '/')), array($t['n'], $path));
    $nos = function ($c) use ($slug) { return $c[1] !== $slug; };
    $cards = $isg ? array_values(array_filter(game_cards_of($code), $nos)) : ($ism ? array_values(array_filter(money_cards_of($code, $mg), $nos)) : tool_cards_of($code, array(), $slug));
    $cfg = null; $alt = tool_alternates($slug); $hl = '';
}
page_head(array('lang' => $hlang, 'title' => $t['t'] . ' | ' . SITE_NAME, 'desc' => $t['d'], 'canonical' => $path, 'sheet' => true, 'hreflang' => $hl,
                'alternates' => $alt, 'body_class' => 'ws-page at-page', 'head' => tools_css() . '<link rel="stylesheet" href="' . url('assets/tools.css') . '?v=' . TOOLS_VER . "\">\n"));
site_header($crumbs);
?>
<main class="sn-wrap">
<h1 class="at-h1"><?= tool_icon($slug) ?><span><?= h($t['n']) ?></span></h1>
<div id="at" class="at at-<?= h($slug) ?>" lang="<?= h($hlang) ?>"></div>
<section class="at-no">
<?php if (isset($TOOL_CC)) { ?>
<p class="at-lead"><?= h($t['d']) ?></p>
<h2><?= h($X['how']) ?></h2>
<p><?= h($t['p']) ?></p>
<?php } else { ?>
<p class="at-lead"><?= h($t['d']) ?></p>
<h2><?= h($X['how']) ?></h2>
<ol class="at-steps"><?php foreach ($t['s'] as $s) { ?><li><?= h($s) ?></li><?php } ?></ol>
<?php } ?>
<h2><?= h(T('faq')) ?></h2>
<?php foreach ($t['q'] as $f) { ?><details class="hm-faq" open><summary><?= h($f[0]) ?></summary><p><?= h($f[1]) ?></p></details>
<?php } ?>
<h2><a href="<?= url('tools/' . $code . '/' . (!empty($isg) ? '#games' : (!empty($ism) ? '#money' : ''))) ?>"><?= h(!empty($isg) ? $X['more_g'] : (!empty($ism) ? $X['more_m'] : $X['other'])) ?></a></h2>
<?= tool_cards_html($cards) ?>
</section>
</main>
<script>window.AT=<?= json_encode(array('slug' => $slug, 'lang' => $hlang, 'u' => $X['u'], 'cfg' => $cfg, 'key' => isset($TOOL_CC) ? $TOOL_CC : '', 'game' => isset($X['games']) && in_array($slug, $X['games'], true), 'cur' => $mg ? $mg['cur'] : ''), JSON_UNESCAPED_UNICODE | JSON_HEX_TAG) ?>;</script>
<script src="<?= url('assets/tools.js') ?>?v=<?= TOOLS_VER ?>" defer></script>
<?php
echo jsonld(array('@context' => 'https://schema.org', '@type' => 'WebApplication', 'name' => $t['n'], 'url' => abs_url($path), 'description' => $t['d'], 'inLanguage' => $hlang,
    'applicationCategory' => 'EducationalApplication', 'operatingSystem' => 'Web', 'browserRequirements' => 'JavaScript', 'isAccessibleForFree' => true,
    'offers' => array('@type' => 'Offer', 'price' => '0', 'priceCurrency' => 'USD'), 'publisher' => array('@type' => 'Organization', 'name' => SITE_NAME, 'url' => SITE_HOME)));
echo tool_faq_ld($t['q'], $hlang), breadcrumb_ld($crumbs);
site_footer($uil, false);
?>
</body>
</html>
