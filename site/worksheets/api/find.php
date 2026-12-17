<?php
/* =========================================================
   Search data of one or more countries (read only), for assets/find.js
   GET ?c=us,us-tx -> {"g":{"us/math/grade-3/":"Grade 3 · Math", …},"u":[["Perimeter","us/math/grade-3/","perimeter"], …]}
   Only reads ws_country, ws_subject, ws_grade and ws_unit. Writes nothing.
   ========================================================= */
require __DIR__ . '/../inc/core.php';
header('Content-Type: application/json; charset=utf-8');
header('X-Robots-Tag: noindex');
$cs = array_slice(array_unique(explode(',', isset($_GET['c']) && is_string($_GET['c']) ? $_GET['c'] : '')), 0, 4);
$cs = array_values(array_filter($cs, function ($c) { return preg_match('/^[a-z]{2}(-[a-z]{2})?$/', $c); }));
if (!$cs) { http_response_code(400); echo '{"g":{},"u":[]}'; exit; }
$in = implode(',', array_fill(0, count($cs), '?'));
try {
    $cn = array(); foreach (qa("SELECT code, name FROM ws_country WHERE code IN ($in)", $cs) as $r) $cn[$r['code']] = $r['name'];
    $g = array(); $sn = array(); $has = array(); $u = array();
    foreach (qa("SELECT country, subject, grade, slug, short_title, title FROM ws_unit WHERE country IN ($in) ORDER BY country, subject, grade, sort", $cs) as $r) {
        $p = $r['country'] . '/' . $r['subject'] . '/' . $r['grade'] . '/';
        $has[$p] = 1; $has[$r['country'] . '/' . $r['subject'] . '/'] = 1;
        $u[] = array($r['short_title'] !== '' && $r['short_title'] !== null ? $r['short_title'] : $r['title'], $p, $r['slug']);
    }
    $sfx = function ($c) use ($cs, $cn) { return count($cs) > 1 && isset($cn[$c]) && $c !== $cs[0] ? ' · ' . $cn[$c] : ''; };
    foreach (qa("SELECT country, slug, name FROM ws_subject WHERE country IN ($in) ORDER BY sort", $cs) as $r) {
        $p = $r['country'] . '/' . $r['slug'] . '/'; $sn[$p] = $r['name'];
        if (isset($has[$p])) $g[$p] = $r['name'] . $sfx($r['country']);
    }
    foreach (qa("SELECT country, subject, slug, name FROM ws_grade WHERE country IN ($in) ORDER BY sort", $cs) as $r) {
        $p = $r['country'] . '/' . $r['subject'] . '/' . $r['slug'] . '/'; $s = $r['country'] . '/' . $r['subject'] . '/';
        if (isset($has[$p])) $g[$p] = $r['name'] . (isset($sn[$s]) ? ' · ' . $sn[$s] : '') . $sfx($r['country']);
    }
} catch (PDOException $e) { http_response_code(503); echo '{"g":{},"u":[]}'; exit; }
$out = json_encode(array('g' => (object)$g, 'u' => $u), JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
$etag = '"find-' . md5($out) . '"';
header('ETag: ' . $etag);
header('Cache-Control: public, max-age=86400');
$inm = isset($_SERVER['HTTP_IF_NONE_MATCH']) ? preg_replace('/-(gzip|br)"$/', '"', preg_replace('/^W\//', '', trim($_SERVER['HTTP_IF_NONE_MATCH']))) : '';
if ($inm === $etag) { http_response_code(304); exit; }
if (!ob_start('ob_gzhandler')) ob_start();
echo $out;
