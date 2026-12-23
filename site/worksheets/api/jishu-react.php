<?php
// Aplus の自習室（/studyroom/）のリアクションの入り口。中身は英語漬けの /data/jishu_react.php（同じ部屋・同じ記録、DBは使わない）
define('JISHU_SITE', 'apu2');
$f = dirname(__DIR__, 3) . '/data/jishu_react.php';
if (is_file($f)) { require $f; exit; }
header('Content-Type: application/json; charset=utf-8');
echo '{"ok":false,"err":"off"}';
