<?php
/* Results from the app (Expo, slug science) -> the same tables as the web (shared mq.php, a=solo).
   This file only checks the request and then runs api/mq.php with the same body:
   - a = solo (POST JSON) only; nothing else (no rooms, no admin, no GET). Its answer already has the
     position in the world / country / area (p), so the app needs no other call
   - page must be a unit that the app knows (../inc/app-ids.json)
   - set is s1..s5 when the app played one whole web set, otherwise "app"
   - no per-question data (qs / ans): the app's question order and text differ from the web page
   It never writes by itself. */
header('X-Robots-Tag: noindex');
header('Access-Control-Allow-Origin: *');
function mqa_fail($m, $code = 400) {
    http_response_code($code);
    header('Content-Type: application/json; charset=utf-8');
    echo json_encode(array('err' => $m));
    exit;
}
function mqa_page_ok($page) {
    if (!is_string($page) || !preg_match('#^/worksheets/([a-z0-9-]+/[a-z0-9-]+/[a-z0-9-]+/[a-z0-9-]+)/$#', $page, $m)) return false;
    $ids = json_decode((string)@file_get_contents(__DIR__ . '/../inc/app-ids.json'), true);
    return is_array($ids) && isset($ids[$m[1]]);
}

$method = isset($_SERVER['REQUEST_METHOD']) ? $_SERVER['REQUEST_METHOD'] : '';
if ($method === 'OPTIONS') {
    header('Access-Control-Allow-Methods: POST');
    header('Access-Control-Allow-Headers: Content-Type');
    exit;
}
if ($method === 'POST') {
    $raw = file_get_contents('php://input');
    if (strlen($raw) > 4000) mqa_fail('size');
    $in = json_decode($raw, true);
    if (!is_array($in) || !isset($in['a']) || $in['a'] !== 'solo') mqa_fail('a');
    if (isset($in['qs']) || isset($in['ans'])) mqa_fail('fields');
    if (!mqa_page_ok(isset($in['page']) ? $in['page'] : '')) mqa_fail('page');
    if (!isset($in['set']) || !preg_match('/^(s[1-5]|app)$/', (string)$in['set'])) mqa_fail('set');
} else {
    mqa_fail('method', 405);
}
require __DIR__ . '/mq.php';   // reads php://input again (same body)
