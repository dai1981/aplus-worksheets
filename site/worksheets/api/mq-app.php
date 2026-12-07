<?php
/* The app (Expo, slug science) -> the same ranking tables as the web (shared mq.php).
   This file only checks the request and then runs api/mq.php with the same request:
   - POST a = solo (JSON): the result of one quiz. Its answer already has the position in the
     world / country / area (p). page must be a unit that the app knows (../inc/app-ids.json),
     set is s1..s10 (a set of 10), mix (the 10-question round) or app, no qs / ans
   - POST a = mix (JSON): the skill score of this unit moved from "from" to "to" (the same as the web's
     10-question round). Its answer has the position (r / c / w) and the new score (moved)
   - GET a = rank (read only): the ranking of one app unit by country or by area (src=b: together and on my own)
   - GET a = pos (read only): where a score stands (after the player chooses an area)
   - GET a = geo (read only): country and area names from the shared /common/js/mq-geo.js, in one language
   Nothing else (no rooms, no admin). It never writes by itself. */
header('X-Robots-Tag: noindex');
header('Access-Control-Allow-Origin: *');
function mqa_fail($m, $code = 400) {
    http_response_code($code);
    header('Content-Type: application/json; charset=utf-8');
    echo json_encode(array('err' => $m));
    exit;
}
function mqa_ids() {
    $ids = json_decode((string)@file_get_contents(__DIR__ . '/../inc/app-ids.json'), true);
    return is_array($ids) ? $ids : array();
}
function mqa_page_ok($page) {
    if (!is_string($page) || !preg_match('#^/worksheets/([a-z0-9-]+/[a-z0-9-]+/[a-z0-9-]+/[a-z0-9-]+)/$#', $page, $m)) return false;
    $ids = mqa_ids();
    return isset($ids[$m[1]]);
}
/* k of a GET: https://www.apu2.com/worksheets/<country>/<subject>/<grade>/<unit>/ of an app unit */
function mqa_k_ok($k) {
    if (!is_string($k) || !preg_match('#^https://www\.apu2\.com(/worksheets/[a-z0-9-]+/[a-z0-9-]+/[a-z0-9-]+/[a-z0-9-]+/)$#', $k, $m)) return false;
    return mqa_page_ok($m[1]);
}

$method = isset($_SERVER['REQUEST_METHOD']) ? $_SERVER['REQUEST_METHOD'] : '';
if ($method === 'OPTIONS') {
    header('Access-Control-Allow-Methods: GET, POST');
    header('Access-Control-Allow-Headers: Content-Type');
    exit;
}
if ($method === 'GET') {
    $a = isset($_GET['a']) ? (string)$_GET['a'] : '';
    if ($a === 'geo') {                                   // names of countries and areas in one language
        $lang = isset($_GET['lang']) ? (string)$_GET['lang'] : 'en';
        $li = array('ja' => 0, 'en' => 1, 'zh-TW' => 2, 'de' => 3, 'fr' => 4, 'it' => 5, 'es' => 6, 'pt' => 7,
                    'ko' => 8, 'zh-CN' => 9, 'id' => 10, 'tr' => 11, 'sv' => 12, 'vi' => 13);
        $L = isset($li[$lang]) ? $li[$lang] : (isset($li[substr($lang, 0, 2)]) ? $li[substr($lang, 0, 2)] : 1);
        $src = '';
        foreach (array('/home/users/1/lolipop.jp-dp07302908/web/common/js/mq-geo.js', __DIR__ . '/../../../common/js/mq-geo.js') as $f) {
            if (is_file($f)) { $src = (string)file_get_contents($f); break; }
        }
        $p = strpos($src, '{');
        $G = $p === false ? null : json_decode(rtrim(substr($src, $p), " \t\r\n;"), true);
        if (!is_array($G) || !isset($G['c'])) mqa_fail('geo', 503);
        $one = function ($c) use ($L) { return isset($c['n'][$L]) ? $c['n'][$L] : $c['n'][1]; };
        $out = array('c' => array(), 'lv' => array(), 'r' => array());
        foreach ($G['c'] as $code => $c) {
            $out['c'][$code] = $one($c);
            $out['lv'][$code] = isset($c['lv'][$L]) ? $c['lv'][$L] : '';
            $nat = in_array($L, isset($c['nl']) ? $c['nl'] : array(0), true);
            $rs = array();
            foreach ((array)$c['r'] as $r) {
                $nm = explode('|', (string)$r[1]);
                $rs[] = array((string)$r[0], count($nm) < 2 ? $nm[0] : ($nat ? $nm[0] : $nm[1]));
            }
            $out['r'][$code] = $rs;
        }
        $out['order'] = isset($G['order']) ? $G['order'] : array_keys($G['c']);
        header('Content-Type: application/json; charset=utf-8');
        header('Cache-Control: public, max-age=86400');
        echo json_encode($out, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
        exit;
    }
    if ($a !== 'rank' && $a !== 'pos') mqa_fail('a');
    if (!mqa_k_ok(isset($_GET['k']) ? $_GET['k'] : '')) mqa_fail('k');
    if ($a === 'rank') {
        if (!isset($_GET['src']) || $_GET['src'] !== 'b') mqa_fail('src');
        if (isset($_GET['u'])) mqa_fail('u');             // no unit lists
    }
} elseif ($method === 'POST') {
    $raw = file_get_contents('php://input');
    if (strlen($raw) > 4000) mqa_fail('size');
    $in = json_decode($raw, true);
    if (!is_array($in) || !isset($in['a']) || ($in['a'] !== 'solo' && $in['a'] !== 'mix')) mqa_fail('a');
    if (isset($in['qs']) || isset($in['ans'])) mqa_fail('fields');
    if (!mqa_page_ok(isset($in['page']) ? $in['page'] : '')) mqa_fail('page');
    if ($in['a'] === 'solo' && (!isset($in['set']) || !preg_match('/^(s([1-9]|10)|mix|app)$/', (string)$in['set']))) mqa_fail('set');
    if ($in['a'] === 'mix') {
        foreach (array('v', 'from', 'to', 'n', 'ms') as $f) if (!isset($in[$f]) || !is_numeric($in[$f])) mqa_fail('fields');
        foreach (array_keys($in) as $f) if (!in_array($f, array('a', 'v', 'page', 'from', 'to', 'n', 'ms', 'frg', 'rg'), true)) mqa_fail('fields');
    }
} else {
    mqa_fail('method', 405);
}
require __DIR__ . '/mq.php';   // reads the same GET / POST body
