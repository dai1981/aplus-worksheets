<?php
/* 英語漬けアプリ（science）用：世界の算数・理科・英語 — 問題と一覧（読むだけ）
   中身は同じサーバーの apu2.com の /aplus/worksheets/api/app.php（GitHub から自動で更新される）。
   このファイルはそれを呼ぶだけで、ほかのファイル・テーブルには何もしない。 */
$_SERVER['HTTP_HOST'] = 'www.apu2.com';   // 成績を apu2.com の行として記録する（英語漬け.com の行と混ざらない）
$__f = array(
    '/home/users/1/lolipop.jp-dp07302908/web/aplus/worksheets/api/app.php',
    __DIR__ . '/../../aplus/worksheets/api/app.php',
);
foreach ($__f as $f) {
    if (is_file($f)) { require $f; exit; }
}
http_response_code(503);
header('Content-Type: application/json; charset=utf-8');
echo '{"err":"setup"}';
