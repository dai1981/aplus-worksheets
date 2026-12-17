<?php
/* =========================================================
   Aplus worksheets: extra questions of one unit (read only)
   ---------------------------------------------------------
   GET ?p=us/math/grade-3/area  ->  [[set 1 items…], …, [set 5 items…]]
   Questions of the same kinds with new numbers, made by the same generator (tools/more_build.py).
   ws.js asks for them so a second round brings questions the student has not seen.
   Only reads ws_unit. Writes nothing.
   ========================================================= */
require __DIR__ . '/../inc/core.php';

header('Content-Type: application/json; charset=utf-8');
header('X-Robots-Tag: noindex');
if (!ob_start('ob_gzhandler')) ob_start();

$p = isset($_GET['p']) ? trim((string)$_GET['p'], '/') : '';
$seg = explode('/', $p);
$ok = count($seg) === 4;
foreach ($seg as $s) { if (!preg_match('/^[a-z0-9-]{1,80}$/', $s)) $ok = false; }
if (!$ok) { http_response_code(400); echo '[]'; exit; }

try {
    $u = q1('SELECT sets_json, updated FROM ws_unit WHERE country=? AND subject=? AND grade=? AND slug=?', $seg);
} catch (PDOException $e) { http_response_code(503); echo '[]'; exit; }
$b64 = $u ? more_of($u['sets_json']) : '';
$raw = $b64 !== '' ? @gzdecode(base64_decode($b64)) : false;
if ($raw === false) { http_response_code(404); header('Cache-Control: public, max-age=3600'); echo '[]'; exit; }

$etag = '"more-' . md5($b64) . '"';
header('ETag: ' . $etag);
header('Cache-Control: public, max-age=86400');
$inm = isset($_SERVER['HTTP_IF_NONE_MATCH']) ? preg_replace('/-(gzip|br)"$/', '"', preg_replace('/^W\//', '', trim($_SERVER['HTTP_IF_NONE_MATCH']))) : '';
if ($inm === $etag) { http_response_code(304); exit; }
echo $raw;
