<?php
/* /worksheets/sitemap.xml : sitemap index -> sitemap-pages.xml (home, ranking) and one sitemap per country (sitemap-us.xml …)
   One file per country lets Search Console show how many pages of each country are indexed.
   Every page has a lastmod: the newest unit under it. Pages in inc/noindex.json are left out.
   The root /sitemap.php (site/top/sitemap.php) copies the entries of this index into its own index. */
header('Content-Type: application/xml; charset=UTF-8');
header('Cache-Control: public, max-age=3600');
require_once __DIR__ . '/../inc/topics.php';
require_once __DIR__ . '/../inc/rank_text.php';
require_once __DIR__ . '/../inc/angle3d.php';

// newest unit per country / subject / grade
$UP = array();
foreach (qa('SELECT country, subject, grade, MAX(updated) AS up FROM ws_unit GROUP BY country, subject, grade') as $r) {
    if (is_noindex_path($r['country'] . '/' . $r['subject'])) continue;
    foreach (array($r['country'], $r['country'] . '/' . $r['subject'], $r['country'] . '/' . $r['subject'] . '/' . $r['grade']) as $k)
        if (!isset($UP[$k]) || $r['up'] > $UP[$k]) $UP[$k] = $r['up'];
}
foreach (qa('SELECT code FROM ws_country') as $c) foreach (guide_dates($c['code']) as $gk => $gd) {   // newer explanations count too
    $gp = explode('/', $gk);
    foreach (array($c['code'], $c['code'] . '/' . $gp[0], $c['code'] . '/' . $gp[0] . '/' . $gp[1]) as $k)
        if (isset($UP[$k]) && $gd > $UP[$k]) $UP[$k] = $gd;
}
$ALL = $UP ? max($UP) : null;
$countries = array();
foreach (qa('SELECT code FROM ws_country ORDER BY sort') as $c)
    if (isset($UP[$c['code']]) && !is_noindex_path($c['code'] . '/')) $countries[] = $c['code'];

function sm_urlset($urls) {
    echo '<?xml version="1.0" encoding="UTF-8"?>' . "\n";
    echo '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1" xmlns:xhtml="http://www.w3.org/1999/xhtml">' . "\n";
    foreach ($urls as $x) {
        echo '<url><loc>' . h(abs_url($x[0])) . '</loc>' . (!empty($x[1]) ? '<lastmod>' . h($x[1]) . '</lastmod>' : '');
        if (!empty($x[3])) foreach ($x[3] as $hl => $ap) echo '<xhtml:link rel="alternate" hreflang="' . h($hl) . '" href="' . h(abs_url($ap)) . '"/>';
        if (!empty($x[2])) echo '<image:image><image:loc>' . h(abs_url($x[2])) . '</image:loc></image:image>';
        echo "</url>\n";
    }
    echo "</urlset>\n";
}

if ($SM === '') {                                   // index
    echo '<?xml version="1.0" encoding="UTF-8"?>' . "\n" . '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' . "\n";
    echo '<sitemap><loc>' . h(abs_url('sitemap-pages.xml')) . '</loc>' . ($ALL ? '<lastmod>' . h($ALL) . '</lastmod>' : '') . "</sitemap>\n";
    foreach ($countries as $c) echo '<sitemap><loc>' . h(abs_url('sitemap-' . $c . '.xml')) . '</loc><lastmod>' . h($UP[$c]) . "</lastmod></sitemap>\n";
    echo "</sitemapindex>\n";
    return;
}

if ($SM === 'pages') {                              // home and the ranking in every language (linked to each other by hreflang)
    require_once __DIR__ . '/../inc/home_text.php';
    $halt = home_alternates();
    $urls = array(array('', $ALL, null, $halt));
    foreach ($halt as $hl => $ap) if ($hl !== 'x-default' && $ap !== '') $urls[] = array($ap, $ALL, null, $halt);
    $alt = rank_alternates();
    foreach ($alt as $hl => $ap) if ($hl !== 'x-default') $urls[] = array($ap, null, null, $alt);
    require_once __DIR__ . '/../inc/tools.php';          // study tools in every language, and the grade calculator of each country
    $tslugs = array_merge(array(''), array_keys(tool_text('en')['tools']), isset(tool_text('ja')['money']) ? tool_text('ja')['money'] : array());
    foreach ($tslugs as $s) { $ta = tool_alternates($s); foreach ($ta as $hl => $ap) if ($hl !== 'x-default') $urls[] = array($ap, TOOLS_UPDATED, null, $ta); }
    foreach (array_keys(grade_tools()) as $c) if (tools_live_cc($c) && in_array($c, $countries, true)) $urls[] = array($c . '/grade-calculator/', TOOLS_UPDATED);
    sm_urlset($urls);
    return;
}

if (!in_array($SM, $countries, true)) { http_response_code(404); echo '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"></urlset>'; return; }

$cc = $SM;
$country_hl = (string)get_country($cc)['hreflang'];
$urls = array(array($cc . '/', $UP[$cc]));
foreach (qa('SELECT slug FROM ws_subject WHERE country=? ORDER BY sort', array($cc)) as $s) {
    $k = $cc . '/' . $s['slug'];
    if (!isset($UP[$k])) continue;
    $urls[] = array($k . '/', $UP[$k]);
    if (($a3 = angle3d($cc)) && $a3['subject'] === $s['slug']) $urls[] = array(angle3d_path($cc), ANGLE3D_UPDATED, 'assets/a3/' . $cc . '-og.jpg');
    $tp = topics_for($cc, $s['slug']);
    if ($tp) {
        $urls[] = array($k . '/topics/', $UP[$k]);
        foreach ($tp as $t => $list) {
            $up = null;
            foreach ($list as $x) if ($up === null || $x['updated'] > $up) $up = $x['updated'];
            $urls[] = array($k . '/topics/' . $t . '/', $up);
            if (topic_grade_lang_ok(get_country($cc))) foreach (topic_grade_groups($list) as $tg => $tl) {   // one topic in one grade
                $tup = null;
                foreach ($tl as $x) if ($tup === null || $x['updated'] > $tup) $tup = $x['updated'];
                $urls[] = array($k . '/topics/' . $t . '/' . $tg . '/', $tup);
            }
        }
    }
}
foreach (qa('SELECT subject, slug FROM ws_grade WHERE country=? ORDER BY subject, sort', array($cc)) as $g) {
    $k = $cc . '/' . $g['subject'] . '/' . $g['slug'];
    if (isset($UP[$k])) $urls[] = array($k . '/', $UP[$k]);   // no entry in $UP: noindex or no units
}
foreach (qa('SELECT subject, grade, slug, updated FROM ws_unit WHERE country=? ORDER BY subject, grade, sort', array($cc)) as $u) {
    $p = $cc . '/' . $u['subject'] . '/' . $u['grade'] . '/' . $u['slug'] . '/';
    if (is_noindex_path($p)) continue;
    $alt = unit_alternates($cc, $u['subject'], $u['grade'], $u['slug']);
    if ($alt) $alt = array($country_hl => $p) + $alt;     // the same unit in other countries, and this page
    $urls[] = array($p, unit_updated($cc, $u['subject'], $u['grade'], $u['slug'], $u['updated']), preview_path($p), $alt);
    // print pages are not listed: they are reached from each lesson page
}
sm_urlset($urls);
