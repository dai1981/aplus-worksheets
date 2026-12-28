<?php
/**
 * sitemap generator for www.apu2.com（20万ページ対応版）
 *
 * 運用: Search Console には sitemap.php を1つ登録するだけ
 *       https://www.apu2.com/sitemap.php
 *
 * 出力される URL
 *   sitemap.php                  … サイトマップインデックス（子サイトマップの一覧）
 *   sitemap.php?s=_root&p=1      … ルート直下の .html
 *   sitemap.php?s=english&p=1…   … /english/ を 10,000 件ずつ
 *   （ルート直下のフォルダは、置くだけで自動でセクションになります）
 *
 * しくみ
 *   - 配信は生成済みの XML を返すだけ（Googlebot を待たせない）
 *   - キャッシュが古くなったら、配信を終えた後に裏で作り直す
 *   - lastmod は「中身が変わった日」。再アップロードで日付だけ変わっても lastmod は変わらない
 *     （ファイルごとのハッシュを cache/sitemap/state-*.json に保存して比較）
 *   - noindex のページ、別ページに canonical しているページは載せない
 *
 * 今すぐ作り直す
 *   サーバーで:   php sitemap.php
 *   ブラウザで:   https://www.apu2.com/sitemap.php?refresh=キー（サーバーの sitemap-key.php に書いたもの）
 *   どちらもセクションごとの件数を表示します。
 *
 * 初回について
 *   初回だけ全ファイルを読むので数分かかります。途中で止まっても、
 *   終わったセクションは保存されるので、もう一度実行すれば続きから進みます。
 *   初回の lastmod はファイルの日付になります。
 *
 * 2026-10    新設
 * 2026-10-17 ルート直下のフォルダを自動で対象に。10万件規模に対応
 * 2026-10-19 ?refresh=キー でブラウザから今すぐ作り直せるように
 * 2026-10-26 test / コピー の除外を修正
 * 2026-10-29 配信中に生成しないように変更（取得失敗の対策）
 *            lastmod を中身のハッシュで判定。noindex / canonical 先が別のページを除外
 * 2026-11-01 PHPで作るページ（/worksheets/ など）のサイトマップをインデックスに追加
 * 2026-11-09 日本語辞書の単語ページ（PHP + DB）のサイトマップ /japanese/sitemap-{言語}.xml を追加
 * 2026-12-07 リポジトリ（aplus-worksheets の site/top/sitemap.php）で管理。push で /aplus/sitemap.php へ
 *            /worksheets/ はたどらない（/worksheets/sitemap.xml が国ごとのサイトマップの一覧を持つ）
 *            別のサイトマップがインデックス（sitemapindex）なら、その中の子サイトマップをこのインデックスに展開する
 *            （インデックスの中にインデックスは入れられないため）。読めなかったときは前回の一覧を使う
 * 2026-12-28 検索から外した辞書（/japanese/{言語}/word/・/english/{言語}/word/）を載せない（$excludeDictLangs）。
 *            このファイルを更新したら、6時間を待たずに次のアクセスで作り直す
 * 2026-11-04 PHPで作るページ（各国の算数・理科・社会・世界史など）を自動で載せる
 *            - 各フォルダのトップからリンクをたどり、ファイルとして存在しないページ（PHPで作るページ）を集める
 *              （サイト内のリンクでたどれるページはすべて載る。フォルダや教科を増やしても設定不要）
 *            - フォルダに sitemap.xml があれば、たどらずにそれをインデックスに追加する
 *            - 集めたページも noindex / canonical が別ページのものは載せない。lastmod は中身で判定
 * 2026-12-19 canonical の判定で http/https と www の有無を区別するように修正
 *            （canonical が wwwなし・http を指すページを、www 付きで載せてしまっていた）
 *            初回の作り直しで全ページを読み直す（lastmod は中身が同じなら変わらない）
 *            リンクをたどって 404 になった URL を cache/sitemap/404-*.txt に書き出す（リンク元つき）
 *            裏の作り直しでは、PHP のページが無かったフォルダはたどらない（週1回だけたどり直す）
 *            ?refresh= / php sitemap.php のときは、いつもどおり全フォルダをたどる
 */

$base       = 'https://www.apu2.com';
$perFile    = 10000;          // 子サイトマップ1つあたりの件数（上限は 50,000）
$ttl        = 6 * 3600;       // この時間を過ぎたら裏で作り直す（秒）
$minUrls    = 5;              // これ未満なら設定ミスとみなして更新しない
// ?refresh= のキーはリポジトリ（公開）に書かない。サーバーの sitemap-key.php（<?php return 'キー';）から読む。無ければ ?refresh= は使えない
$refreshKey = is_file(__DIR__ . '/sitemap-key.php') ? (string)(include __DIR__ . '/sitemap-key.php') : '';

/** noindex / canonical の判定ルールの版。変えると、次回の作り直しで全ページを読み直す */
const FLAG_VER = 2;

$excludeNoindex        = true;   // noindex のページを載せない
$excludeCanonicalOther = true;   // canonical が別ページを指すページを載せない

$cacheDir = __DIR__ . '/cache/sitemap';

/** ルート直下で、サイトマップに載せないフォルダ */
$skipRootDirs = [
    'common',
    'data',
    'mailform',
    'addon',
    'gif',
    'php',
    'jlpt',
    'reading',
    'tango',
    'worksheets',   // ページはDBから作る。サイトマップは $extraSitemaps で載せる
];

/**
 * 検索から外した（noindex）辞書の言語。/{japanese|english}/{言語}/word/ 以下を載せない。
 * 検索に戻すときは、noindex を外して、ここからその言語を消す（全部戻すなら [] にする）
 */
$excludeDictLangs = [
    'japanese' => ['en', 'vi', 'zh', 'tw', 'ko', 'id', 'es', 'pt', 'fr', 'de', 'ru', 'th', 'ar'],
    'english'  => ['vi', 'zh', 'tw', 'ko', 'id', 'es', 'pt', 'fr', 'de', 'ru', 'th', 'ar'],
];

/** 別に作っているサイトマップ（インデックスにそのまま追加する） */
$extraSitemaps = [
    $base . '/worksheets/sitemap.xml',
];
// 日本語辞書の単語ページ（DB から作る）。言語ごとのサイトマップ（/japanese/sitemap-{言語}.xml）
foreach (['en', 'vi', 'zh', 'tw', 'ko', 'id', 'es', 'pt', 'fr', 'de', 'ru', 'th', 'ar'] as $__l) {
    if (in_array($__l, $excludeDictLangs['japanese'] ?? [], true)) continue;   // 検索から外した言語
    $extraSitemaps[] = $base . '/japanese/sitemap-' . $__l . '.xml';
}

/* ---------- PHPで作るページ（リンクをたどって集める） ---------- */

$crawlEnabled   = true;
$crawlMaxPages  = 50000;     // 1フォルダで集める上限
$crawlMaxTime   = 1500;      // 1回の作り直しで、たどるのに使う時間の上限（秒）。超えたら次回に続ける
$crawlParallel  = 6;         // 同時に読むページ数（サーバーに負担をかけすぎない数）
$crawlTimeout   = 20;        // 1ページを読む時間の上限（秒）
$crawlUserAgent = 'apu2-sitemap/1.0 (+https://www.apu2.com/sitemap.php)';
$crawlHtmlDepth = 2;         // .html のページは、フォルダのトップから何回リンクをたどった所まで読むか
$crawlHtmlMax   = 300;
$crawlEmptyRecheck = 7 * 86400;   // PHP のページが無かったフォルダを、裏の作り直しでたどり直す間隔（秒）       // 1フォルダで読む .html の上限（.html 自体はファイルから集めている）

/** DB などから作るページだけのフォルダ（.html が無いので、トップからリンクをたどって集める） */
$crawlDirs = [];   // /worksheets/ は自分のサイトマップ（$extraSitemaps）があるので、たどらない

/** たどる出発点を足したいとき（例 '/us/math/'）。ふつうは空でよい（フォルダのトップから自動でたどる） */
$crawlSeeds = [];

/** たどらない URL（パスに含まれていたら除外。正規表現） */
$crawlSkipPatterns = [
    '#/(login|logout|signup|register|admin|api|ajax|cart|checkout|account|mypage)(/|\.php|$)#i',
    '#\.(php)\?.*\b(action|token|sid|PHPSESSID)=#i',
    '#/(print|download)(/|\.php|$)#i',
    '#\.(jpg|jpeg|png|gif|webp|svg|pdf|zip|mp3|mp4|css|js|json|xml|txt|csv)(\?|$)#i',
];

foreach ($excludeDictLangs as $__d => $__ls) {   // 検索から外した辞書はたどらない
    if ($__ls) $crawlSkipPatterns[] = '#^https?://[^/]+/' . $__d . '/(' . implode('|', $__ls) . ')/word(/|$)#';
}

/** URL から取り除くパラメータ（並び替え・計測用など。ページの中身は変わらないもの） */
$crawlDropParams = ['utm_source', 'utm_medium', 'utm_campaign', 'utm_term', 'utm_content',
                    'fbclid', 'gclid', 'sort', 'order', 'ref', 'from', 'PHPSESSID', 'sid'];

/** 完全一致で除外するファイル名 */
$excludeFiles = [
    'loggedIn.html',
    'loggedIn2.html',
    'login.html',
    'loginLine.html',
    'logout.html',
    'error.html',
    '404.html',
    '410.html',
    'header.html',
    'footer.html',
    'headermaster.html',
    'footertest.html',
];

/** バックアップ・テストとみなすファイル名（正規表現） */
$backupFilePatterns = [
    '/backup[ _\-]*\d{4,8}/i',
    '/\d{4,8}[ _\-]*backup/i',
    '/[_\-]backup/i',
    '/^backup[_\-]/i',
    '/\.htm_/i',
    '/コピー/u',
    '/\(\d+\)\.html$/',
    '/(^|[_\-])test([_\-\d]|\.html$)/i',
];

/** スキップするディレクトリ名（ルート直下にも適用） */
$excludeDirs = [
    'css', 'js', 'img', 'images', 'audio', 'sound', 'movie', 'pdf', 'svg',
    'admin', 'includes', 'inc', 'tmp', 'temp', 'cache', 'log', 'logs',
    'backup', 'bk', 'bak', 'old', 'test', 'draft', 'work', 'sample',
];

/* ============================================================ */

@ini_set('memory_limit', '512M');

$isCli = (PHP_SAPI === 'cli');
$force = !$isCli && $refreshKey !== '' && isset($_GET['refresh']) && hash_equals($refreshKey, (string)$_GET['refresh']);

$cfg = compact('excludeDictLangs', 'base', 'extraSitemaps', 'perFile', 'minUrls', 'cacheDir', 'skipRootDirs', 'excludeFiles',
               'backupFilePatterns', 'excludeDirs', 'excludeNoindex', 'excludeCanonicalOther',
               'crawlEnabled', 'crawlMaxPages', 'crawlMaxTime', 'crawlParallel', 'crawlTimeout',
               'crawlUserAgent', 'crawlDirs', 'crawlSeeds', 'crawlSkipPatterns', 'crawlDropParams', 'crawlHtmlDepth', 'crawlHtmlMax', 'crawlEmptyRecheck');

$indexFile = $cacheDir . '/index.xml';

/* ---------- 今すぐ作り直す（CLI / ?refresh=） ---------- */

if ($isCli || $force) {
    @set_time_limit(0);
    ignore_user_abort(true);
    if ($force) header('Content-Type: text/plain; charset=UTF-8');

    $ok = rebuild($cfg, true, true);
    echo $ok ? "\nsitemap を作り直しました: " . date('Y-m-d H:i:s') . "\n"
             : "\nsitemap は更新されませんでした\n";
    exit($isCli ? ($ok ? 0 : 1) : 0);
}

/* ---------- 通常の配信 ---------- */

if (!is_file($indexFile)) {
    // キャッシュがまったく無いときだけ、その場で作る
    @set_time_limit(0);
    rebuild($cfg, false, true);
    clearstatcache();
} elseif (time() - filemtime($indexFile) > $ttl || filemtime(__FILE__) > filemtime($indexFile)) {
    // 古いキャッシュを返し終わってから作り直す
    register_shutdown_function(function () use ($cfg) {
        ignore_user_abort(true);
        @set_time_limit(0);
        if (function_exists('fastcgi_finish_request')) {
            fastcgi_finish_request();
        } elseif (function_exists('litespeed_finish_request')) {
            litespeed_finish_request();
        }
        rebuild($cfg, false, false);
    });
}

$s = isset($_GET['s']) ? (string)$_GET['s'] : '';
$p = isset($_GET['p']) ? (int)$_GET['p'] : 1;

$file = $cacheDir . '/' . (($s === '') ? 'index.xml' : chunkFileName($s, $p));

if (!is_file($file)) {
    if ($s === '') {
        http_response_code(503);
        header('Retry-After: 600');
        header('Content-Type: text/plain; charset=UTF-8');
        echo "sitemap is being generated\n";
        exit;
    }
    http_response_code(404);
    header('Content-Type: text/plain; charset=UTF-8');
    echo "not found\n";
    exit;
}

header('Content-Type: application/xml; charset=UTF-8');
header('Content-Length: ' . filesize($file));
header('Last-Modified: ' . gmdate('D, d M Y H:i:s', filemtime($file)) . ' GMT');
readfile($file);
exit;

/* ============================================================ */

function say($verbose, $msg)
{
    if ($verbose) {
        echo $msg . "\n";
        @flush();
    }
}

/**
 * ロックを取って作り直す。
 * $wait=false のときは、他で作り直し中なら何もしない。
 */
function rebuild(array $cfg, $verbose, $wait)
{
    $dir = $cfg['cacheDir'];
    if (!is_dir($dir)) @mkdir($dir, 0755, true);
    if (!is_dir($dir) || !is_writable($dir)) {
        say($verbose, 'ERROR: cache/sitemap/ に書き込めません');
        return false;
    }

    $lock = @fopen($dir . '/.lock', 'c');
    if (!$lock) return false;
    if (!flock($lock, $wait ? LOCK_EX : (LOCK_EX | LOCK_NB))) {
        fclose($lock);
        return false;
    }

    try {
        $ok = buildAll($cfg, $verbose);
    } finally {
        flock($lock, LOCK_UN);
        fclose($lock);
    }
    return $ok;
}

/** 全セクションを作り、最後にまとめて差し替える */
function buildAll(array $cfg, $verbose)
{
    $dir  = $cfg['cacheDir'];
    $root = __DIR__;

    // セクション名 => [パス, 再帰するか]
    $sections = ['_root' => [$root, false]];
    $skip = array_map('strtolower', $cfg['skipRootDirs']);
    foreach (scandir($root) as $d) {
        if ($d === '.' || $d === '..' || $d[0] === '.') continue;
        if (!is_dir($root . '/' . $d)) continue;
        if (!isTargetDir($d, $cfg['excludeDirs'])) continue;
        if (in_array(strtolower($d), $skip, true)) continue;
        $sections[$d] = [$root . '/' . $d, true];
    }
    // ページだけを PHP で作るフォルダ（サイトマップに載せないフォルダに入っていても、たどって集める）
    foreach ($cfg['crawlDirs'] as $d) {
        if (!isset($sections[$d]) && is_dir($root . '/' . $d)) $sections[$d] = [null, false];
    }

    // フォルダ自身が sitemap.xml を持っていれば、たどらずにそれを使う
    $extra = $cfg['extraSitemaps'];
    $ownSitemap = [];
    foreach (scandir($root) as $d) {
        if ($d === '.' || $d === '..' || $d[0] === '.' || !is_dir($root . '/' . $d)) continue;
        if (is_file($root . '/' . $d . '/sitemap.xml')) {
            $ownSitemap[$d] = true;
            $u = $cfg['base'] . '/' . rawurlencode($d) . '/sitemap.xml';
            if (!in_array($u, $extra, true)) $extra[] = $u;
        }
    }
    $cfg['extraSitemaps'] = $extra;

    $crawlStart   = time();
    $written      = [];   // 最終ファイル名 => 一時ファイル
    $usedStates   = [];
    $indexEntries = [];
    $total        = 0;

    say($verbose, sprintf('%-14s %8s %6s %8s %9s %6s %7s', 'section', 'URLs', 'files', 'changed', 'noindex', 'canon', 'php'));

    foreach ($sections as $sec => $info) {
        $files = [];
        if ($info[0] !== null) collect($info[0], $info[1], $files, $cfg);

        // .php があるフォルダは、リンクをたどって PHP のページも集める
        $crawled = [];
        $doCrawl = $cfg['crawlEnabled'] && $sec !== '_root' && !isset($ownSitemap[$sec]);
        if ($doCrawl && !$verbose) {
            // 裏の作り直しでは、前回 PHP のページが1件も無かったフォルダはたどらない（週1回だけたどり直す）
            // 自分のサーバーへの無駄なアクセスを減らし、Googlebot への応答を遅くしないため
            $cf = $dir . '/crawl-' . md5($sec) . '.json';
            if (is_file($cf) && !loadState($cf) && time() - filemtime($cf) < $cfg['crawlEmptyRecheck']) {
                $doCrawl = false;
                $usedStates[basename($cf)] = true;
                $usedStates['404-' . md5($sec) . '.txt'] = true;
            }
        }
        if ($doCrawl) {
            $usedStates['404-' . md5($sec) . '.txt'] = true;
            $budget  = max(0, $cfg['crawlMaxTime'] - (time() - $crawlStart));
            $crawled = crawlSection($sec, $cfg, $budget, $verbose);
            $usedStates['crawl-' . md5($sec) . '.json'] = true;
        }
        if (!$files && !$crawled) continue;

        $stateFile = $dir . '/state-' . md5($sec) . '.json';
        $usedStates[basename($stateFile)] = true;

        $old  = loadState($stateFile);
        $new  = [];
        $urls = [];
        $cnt  = ['changed' => 0, 'noindex' => 0, 'canon' => 0];

        foreach ($files as $loc => $full) {
            $mtime = @filemtime($full);
            $size  = @filesize($full);
            if ($mtime === false) continue;

            $o = isset($old[$loc]) ? $old[$loc] : null;

            if ($o && $o[0] === $mtime && $o[1] === $size && isset($o[5]) && $o[5] === FLAG_VER) {
                // 日付もサイズも同じ → 読まない（判定ルールが変わったときだけ読み直す）
                $e = $o;
            } else {
                $html = @file_get_contents($full);
                if ($html === false) continue;
                $hash = md5($html);

                if ($o && $o[2] === $hash) {
                    $lastmod = $o[3];                    // 中身は同じ（再アップロードなど）
                } else {
                    $lastmod = date('Y-m-d', $mtime);    // 新規 or 中身が変わった
                    if ($o) $cnt['changed']++;
                }
                $e = [$mtime, $size, $hash, $lastmod, pageFlag($html, $loc), FLAG_VER];
                unset($html);
            }
            $new[$loc] = $e;

            if ($e[4] === 1 && $cfg['excludeNoindex'])        { $cnt['noindex']++; continue; }
            if ($e[4] === 2 && $cfg['excludeCanonicalOther']) { $cnt['canon']++;   continue; }
            $urls[$loc] = $e[3];
        }
        unset($files, $old);

        $php = 0;
        foreach ($crawled as $loc => $c) {
            if ($c[2] === 1 && $cfg['excludeNoindex'])        { $cnt['noindex']++; continue; }
            if ($c[2] === 2 && $cfg['excludeCanonicalOther']) { $cnt['canon']++;   continue; }
            if (!isset($urls[$loc])) { $urls[$loc] = $c[1]; $php++; }
        }
        unset($crawled);

        // 状態はセクションごとにすぐ保存（途中で止まっても次回はここから速い）
        $tmp = $stateFile . '.tmp';
        if (@file_put_contents($tmp, json_encode($new, JSON_UNESCAPED_SLASHES)) !== false) {
            @rename($tmp, $stateFile);
        }
        unset($new);

        $chunks = 0;
        if ($urls) {
            ksort($urls, SORT_STRING);
            foreach (array_chunk($urls, $cfg['perFile'], true) as $i => $chunk) {
                $p    = $i + 1;
                $name = chunkFileName($sec, $p);
                $tmp  = $dir . '/' . $name . '.tmp';
                if (@file_put_contents($tmp, urlsetXml($chunk)) === false) {
                    discard($written);
                    say($verbose, 'ERROR: 書き込みに失敗しました');
                    return false;
                }
                $written[$name] = $tmp;
                $indexEntries[] = [
                    'loc'     => $cfg['base'] . '/sitemap.php?s=' . rawurlencode($sec) . '&p=' . $p,
                    'lastmod' => max($chunk),
                ];
                $chunks++;
            }
            $total += count($urls);
        }

        say($verbose, sprintf('%-14s %8d %6d %8d %9d %6d %7d',
            $sec, count($urls), $chunks, $cnt['changed'], $cnt['noindex'], $cnt['canon'], $php));
        unset($urls);
    }

    say($verbose, sprintf('%-14s %8d', 'TOTAL', $total));

    if ($total < $cfg['minUrls']) {
        discard($written);
        say($verbose, "WARNING: URL が {$total} 件しかないため、更新しませんでした");
        if (is_file($dir . '/index.xml')) @touch($dir . '/index.xml');   // 毎回の再試行を防ぐ
        return false;
    }

    // 別に作っているサイトマップを追加（インデックスなら中の子サイトマップを展開）
    foreach (expandExtra($cfg['extraSitemaps'], $dir, $verbose) as $e) {
        $indexEntries[] = $e;
    }

    // 子 → インデックスの順に差し替え（途中の状態を配信しない）
    foreach ($written as $name => $tmp) {
        if (!@rename($tmp, $dir . '/' . $name)) {
            discard($written);
            say($verbose, 'ERROR: 差し替えに失敗しました');
            return false;
        }
    }
    $tmp = $dir . '/index.xml.tmp';
    if (@file_put_contents($tmp, indexXml($indexEntries)) === false || !@rename($tmp, $dir . '/index.xml')) {
        say($verbose, 'ERROR: index.xml を書けませんでした');
        return false;
    }

    // 使われなくなったファイルを掃除
    foreach (glob($dir . '/sec-*.xml') ?: [] as $f) {
        if (!isset($written[basename($f)])) @unlink($f);
    }
    foreach (glob($dir . '/crawl-*.json') ?: [] as $f) {
        if (!isset($usedStates[basename($f)])) @unlink($f);
    }
    foreach (glob($dir . '/state-*.json') ?: [] as $f) {
        if (!isset($usedStates[basename($f)])) @unlink($f);
    }
    foreach (glob($dir . '/404-*.txt') ?: [] as $f) {
        if (!isset($usedStates[basename($f)])) @unlink($f);
    }
    return true;
}

/**
 * 別のサイトマップの一覧。URL が sitemapindex を返すときは、その中の子サイトマップ（lastmod つき）に置き換える。
 * 読めなかったときは前回の結果（cache/sitemap/extra.json）を使い、それも無ければ URL をそのまま載せる。
 */
function expandExtra(array $urls, $dir, $verbose)
{
    $cacheFile = $dir . '/extra.json';
    $old = loadState($cacheFile);
    $out = [];
    $save = [];
    foreach ($urls as $u) {
        $body = false;
        if (function_exists('curl_init')) {
            $ch = curl_init($u);
            curl_setopt_array($ch, [CURLOPT_RETURNTRANSFER => true, CURLOPT_FOLLOWLOCATION => false, CURLOPT_TIMEOUT => 60,
                                    CURLOPT_CONNECTTIMEOUT => 10, CURLOPT_ENCODING => '', CURLOPT_USERAGENT => 'apu2-sitemap/1.0']);
            $body = curl_exec($ch);
            if ((int)curl_getinfo($ch, CURLINFO_HTTP_CODE) !== 200) $body = false;
            curl_close($ch);
        }
        $list = null;
        if (is_string($body) && strpos($body, '<urlset') !== false) {
            $list = [['loc' => $u, 'lastmod' => null]];
        } elseif (is_string($body) && strpos($body, '<sitemapindex') !== false
                  && preg_match_all('#<sitemap>\s*<loc>([^<]+)</loc>(?:\s*<lastmod>([^<]+)</lastmod>)?#', $body, $m, PREG_SET_ORDER)) {
            $list = [];
            foreach ($m as $x) $list[] = ['loc' => html_entity_decode($x[1], ENT_QUOTES | ENT_XML1, 'UTF-8'), 'lastmod' => isset($x[2]) ? $x[2] : null];
        }
        if ($list === null) {
            $list = isset($old[$u]) ? $old[$u] : [['loc' => $u, 'lastmod' => null]];
            say($verbose, "  $u: 読めなかったため前回の一覧を使います");
        } elseif (count($list) > 1 || $list[0]['loc'] !== $u) {
            say($verbose, sprintf('  %s: 子サイトマップ %d', $u, count($list)));
        }
        $save[$u] = $list;
        foreach ($list as $e) $out[] = $e;
    }
    $tmp = $cacheFile . '.tmp';
    if (@file_put_contents($tmp, json_encode($save, JSON_UNESCAPED_SLASHES)) !== false) @rename($tmp, $cacheFile);
    return $out;
}

function discard(array $written)
{
    foreach ($written as $tmp) @unlink($tmp);
}

function loadState($file)
{
    if (!is_file($file)) return [];
    $data = json_decode((string)@file_get_contents($file), true);
    return is_array($data) ? $data : [];
}

/**
 * 0 = 載せる / 1 = noindex / 2 = canonical が別ページ
 */
function pageFlag($html, $loc)
{
    $head = substr($html, 0, 30000);
    $end  = stripos($head, '</head>');
    if ($end !== false) $head = substr($head, 0, $end);

    if (preg_match_all('/<meta\b[^>]*>/i', $head, $m)) {
        foreach ($m[0] as $tag) {
            if (preg_match('/name\s*=\s*["\']?(robots|googlebot)\b/i', $tag)
                && preg_match('/content\s*=\s*["\'][^"\']*\bnoindex\b/i', $tag)) {
                return 1;
            }
        }
    }

    if (preg_match_all('/<link\b[^>]*>/i', $head, $m)) {
        foreach ($m[0] as $tag) {
            if (!preg_match('/rel\s*=\s*["\']?canonical\b/i', $tag)) continue;
            if (!preg_match('/href\s*=\s*["\']([^"\']+)["\']/i', $tag, $h)) break;
            $c = normUrl($h[1], $loc);
            if ($c !== null && $c !== normUrl($loc, $loc)) return 2;
            break;
        }
    }
    return 0;
}

/**
 * 比較用に URL をそろえる（index.html・%エンコード・ホスト名の大文字小文字の違いは無視）
 * http/https と www の有無は「別の URL」として扱う（Google も別の URL として扱うため）
 */
function normUrl($url, $loc)
{
    $url = html_entity_decode(trim($url), ENT_QUOTES | ENT_HTML5, 'UTF-8');
    $url = preg_replace('/#.*$/', '', $url);
    if ($url === '') return null;

    preg_match('#^(https?)://([^/?]+)(.*)$#i', $loc, $lm);
    if (substr($url, 0, 2) === '//') $url = $lm[1] . ':' . $url;

    if (preg_match('#^(https?)://([^/?]+)(.*)$#i', $url, $m)) {
        $scheme = $m[1];
        $host   = $m[2];
        $path   = ($m[3] === '' ? '/' : $m[3]);
    } else {
        $scheme = $lm[1];
        $host   = $lm[2];
        if ($url[0] === '/') {
            $path = $url;
        } else {
            $path = preg_replace('#[^/]*$#', '', $lm[3]) . $url;   // 相対パス
        }
    }

    $scheme = strtolower($scheme);
    $host   = strtolower(preg_replace('/:(80|443)$/', '', $host));
    $path = rawurldecode($path);
    $path = preg_replace('#/(\./)+#', '/', $path);
    while (preg_match('#/[^/]+/\.\./#', $path)) $path = preg_replace('#/[^/]+/\.\./#', '/', $path, 1);
    $path = preg_replace('#/index\.html?$#i', '/', $path);

    return $scheme . '://' . $host . $path;
}

function chunkFileName($section, $page)
{
    return 'sec-' . md5($section) . '-' . (int)$page . '.xml';
}

function urlsetXml(array $urls)
{
    $out = [];
    $out[] = '<?xml version="1.0" encoding="UTF-8"?>';
    $out[] = '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">';
    foreach ($urls as $loc => $lastmod) {
        $out[] = '  <url>';
        $out[] = '    <loc>' . escXml($loc) . '</loc>';
        $out[] = '    <lastmod>' . $lastmod . '</lastmod>';
        $out[] = '  </url>';
    }
    $out[] = '</urlset>';
    return implode("\n", $out) . "\n";
}

function indexXml(array $entries)
{
    $out = [];
    $out[] = '<?xml version="1.0" encoding="UTF-8"?>';
    $out[] = '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">';
    foreach ($entries as $e) {
        $out[] = '  <sitemap>';
        $out[] = '    <loc>' . escXml($e['loc']) . '</loc>';
        if (!empty($e['lastmod'])) $out[] = '    <lastmod>' . $e['lastmod'] . '</lastmod>';
        $out[] = '  </sitemap>';
    }
    $out[] = '</sitemapindex>';
    return implode("\n", $out) . "\n";
}

function isTargetDir($name, array $excludeDirs)
{
    if (in_array(strtolower($name), $excludeDirs, true)) return false;
    if (preg_match('/backup/i', $name)) return false;
    if (preg_match('/\d{6,8}$/', $name)) return false;
    return true;
}

/** 対象の .html を集める: $files[公開URL] = ファイルパス */
function collect($dirPath, $recursive, array &$files, array $cfg)
{
    $entries = @scandir($dirPath);
    if ($entries === false) return;

    foreach ($entries as $entry) {
        if ($entry === '.' || $entry === '..' || $entry[0] === '.') continue;

        $full = $dirPath . '/' . $entry;

        if (is_dir($full)) {
            if (!$recursive) continue;
            if (!isTargetDir($entry, $cfg['excludeDirs'])) continue;
            if (isExcludedDict($full, $cfg)) continue;
            collect($full, true, $files, $cfg);
            continue;
        }

        if (!preg_match('/\.html$/i', $entry)) continue;
        if (in_array($entry, $cfg['excludeFiles'], true)) continue;
        foreach ($cfg['backupFilePatterns'] as $re) {
            if (preg_match($re, $entry)) continue 2;
        }

        $loc = buildLoc($full, $cfg['base']);
        if ($loc !== null) $files[$loc] = $full;
    }
}

/** 検索から外した辞書のフォルダ（/japanese/vi/word など）か */
function isExcludedDict($dirPath, array $cfg)
{
    $rel = ltrim(substr(str_replace('\\', '/', $dirPath), strlen(str_replace('\\', '/', __DIR__))), '/');
    return preg_match('#^(japanese|english)/([a-z]{2})/word$#', $rel, $m)
        && in_array($m[2], $cfg['excludeDictLangs'][$m[1]] ?? [], true);
}

function buildLoc($fullPath, $base)
{
    $p = str_replace('\\', '/', $fullPath);
    $r = str_replace('\\', '/', __DIR__);
    if (strpos($p, $r) !== 0) return null;

    $rel = ltrim(substr($p, strlen($r)), '/');
    if ($rel === '') return null;

    if ($rel === 'index.html') return $base . '/';
    if (substr($rel, -11) === '/index.html') $rel = substr($rel, 0, -10);

    $segments = array_map(function ($s) {
        return $s === '' ? '' : rawurlencode($s);
    }, explode('/', $rel));

    return $base . '/' . implode('/', $segments);
}

/* ============================================================
 * PHPで作るページを、リンクをたどって集める
 * ============================================================ */

/** フォルダ（$depth 階層まで）に .php があるか */
function hasPhp($dir, $depth)
{
    $entries = @scandir($dir);
    if ($entries === false) return false;
    foreach ($entries as $e) {
        if ($e === '.' || $e === '..' || $e[0] === '.') continue;
        $full = $dir . '/' . $e;
        if (is_file($full) && preg_match('/\.php$/i', $e)) return true;
    }
    if ($depth <= 1) return false;
    foreach ($entries as $e) {
        if ($e === '.' || $e === '..' || $e[0] === '.') continue;
        $full = $dir . '/' . $e;
        if (is_dir($full) && hasPhp($full, $depth - 1)) return true;
    }
    return false;
}

/**
 * フォルダのトップからサイト内リンクをたどり、PHP のページを集める。
 * 戻り値: [URL => [hash, lastmod, flag]]  flag: 0 = 載せる / 1 = noindex / 2 = canonical が別
 * .html のページはファイルから集めているので、ここでは集めない。
 * 時間切れのときは、前回の結果を合わせて返す（ページが消えたように見せない）。
 */
function crawlSection($sec, array $cfg, $budget, $verbose)
{
    $dir       = $cfg['cacheDir'];
    $stateFile = $dir . '/crawl-' . md5($sec) . '.json';
    $old       = loadState($stateFile);
    $prefix    = '/' . rawurlencode($sec) . '/';

    if (!function_exists('curl_multi_init')) {
        say($verbose, "  $sec: curl が使えないため、前回の結果を使います");
        return $old;
    }

    $seeds = [$cfg['base'] . $prefix];
    foreach ($cfg['crawlSeeds'] as $sd) {
        $u = crawlNorm($sd, $cfg['base'] . $prefix, $cfg);
        if ($u !== null && strpos(crawlPath($u), $prefix) === 0) $seeds[] = $u;
    }
    // 前回見つけたページも出発点にする（リンクが一時的に外れても消えない）
    foreach (array_keys($old) as $u) {
        if (!crawlTarget($u, $prefix, $cfg)) { unset($old[$u]); continue; }   // 除外にしたページは引き継がない
        $seeds[] = $u;
    }

    $queue = [];
    $oldSeed = array_flip(array_keys($old));
    foreach (array_values(array_unique($seeds)) as $u) $queue[] = [$u, 0, isset($oldSeed[$u]) ? '(前回の記録)' : '(出発点)'];
    $notFound = [];   // 404 になった URL => リンク元
    $seen   = [];
    foreach ($queue as $q) $seen[$q[0]] = true;
    $result = [];
    $stat   = ['read' => 0, 'html' => 0, 'fail' => 0, 'codes' => []];
    $deadline = time() + $budget;
    $timedOut = false;

    $mh = curl_multi_init();
    $active = [];   // (int)handle => [handle, url]

    while ($queue || $active) {
        if (time() >= $deadline) { $timedOut = true; break; }
        if (count($result) >= $cfg['crawlMaxPages']) break;

        while ($queue && count($active) < $cfg['crawlParallel']) {
            list($url, $depth, $from) = array_shift($queue);
            // ファイルとして存在する .html は、浅い所だけ読む（リンクを見つけるため）
            if (isStaticFile($url, $cfg)) {
                if ($depth > $cfg['crawlHtmlDepth'] || $stat['html'] >= $cfg['crawlHtmlMax']) continue;
                $stat['html']++;
            }
            $ch  = curl_init($url);
            curl_setopt_array($ch, [
                CURLOPT_RETURNTRANSFER => true,
                CURLOPT_FOLLOWLOCATION => false,
                CURLOPT_TIMEOUT        => $cfg['crawlTimeout'],
                CURLOPT_CONNECTTIMEOUT => 10,
                CURLOPT_USERAGENT      => $cfg['crawlUserAgent'],
                CURLOPT_ENCODING       => '',
                CURLOPT_HTTPHEADER     => ['Accept: text/html'],
            ]);
            curl_multi_add_handle($mh, $ch);
            $active[(int)$ch] = [$ch, $url, $depth, $from];
        }

        do { $st = curl_multi_exec($mh, $running); } while ($st === CURLM_CALL_MULTI_PERFORM);
        if ($running) curl_multi_select($mh, 1.0);

        while ($info = curl_multi_info_read($mh)) {
            $ch = $info['handle'];
            list(, $url, $depth, $from) = $active[(int)$ch];
            unset($active[(int)$ch]);

            $code  = (int)curl_getinfo($ch, CURLINFO_HTTP_CODE);
            $type  = (string)curl_getinfo($ch, CURLINFO_CONTENT_TYPE);
            $body  = (string)curl_multi_getcontent($ch);
            $redir = (string)curl_getinfo($ch, CURLINFO_REDIRECT_URL);
            curl_multi_remove_handle($mh, $ch);
            curl_close($ch);

            // 転送されたら、転送先を候補にする（転送元は載せない）
            if ($code >= 300 && $code < 400 && $redir !== '') {
                $u = crawlNorm($redir, $url, $cfg);
                if ($u !== null && !isset($seen[$u]) && crawlTarget($u, $prefix, $cfg)) { $seen[$u] = true; $queue[] = [$u, $depth, $from]; }
                continue;
            }
            $stat['read']++;
            if ($code !== 200 || stripos($type, 'html') === false) {
                $stat['fail']++;
                $stat['codes'][$code] = isset($stat['codes'][$code]) ? $stat['codes'][$code] + 1 : 1;
                if ($code === 404 || $code === 410) $notFound[$url] = $from;
                continue;
            }
            if (stripos($body, '<title') === false) continue;   // ページの部品（ヘッダーだけ等）は載せない

            // 同じフォルダ内のリンクを集める
            if (preg_match_all('/<a\b[^>]*\bhref\s*=\s*["\']([^"\'#][^"\']*)["\']/i', $body, $m)) {
                foreach ($m[1] as $href) {
                    $u = crawlNorm($href, $url, $cfg);
                    if ($u === null || isset($seen[$u])) continue;
                    $seen[$u] = true;
                    if (crawlTarget($u, $prefix, $cfg)) $queue[] = [$u, $depth + 1, $url];
                }
            }

            if (isStaticFile($url, $cfg)) continue;   // ファイルとして存在するページはファイルから集めている

            $flag = pageFlag($body, $url);
            // 中身の比較は、スクリプトと空白を除いて行う（毎回変わる部分で lastmod が動かないように）
            $text = preg_replace('#<script\b.*?</script>#is', '', $body);
            $text = preg_replace('/\s+/', ' ', $text);
            $hash = md5($text);
            $o = isset($old[$url]) ? $old[$url] : null;
            $lastmod = ($o && $o[0] === $hash) ? $o[1] : date('Y-m-d');
            $result[$url] = [$hash, $lastmod, $flag];
        }
    }

    foreach ($active as $a) { curl_multi_remove_handle($mh, $a[0]); curl_close($a[0]); }
    curl_multi_close($mh);

    if ($timedOut) {
        // 今回たどれなかったページは前回の結果を残す
        foreach ($old as $u => $o) if (!isset($result[$u])) $result[$u] = $o;
        say($verbose, "  $sec: 時間の上限に達したため、続きは次回たどります");
    }
    if (!$timedOut && $old && $stat['read'] - $stat['fail'] <= 0) {
        // 1ページも読めなかった（サーバーが一時的に重い等）→ 前回の結果を使う（ページが消えたように見せない）
        $result = $old;
        say($verbose, "  $sec: ページを読めなかったため、前回の結果を使います");
    }

    $codes = [];
    foreach ($stat['codes'] as $c => $n) $codes[] = ($c === 0 ? 'つながらない' : $c) . '×' . $n;
    say($verbose, sprintf('  %s: 読んだページ %d（うちPHP %d）%s', $sec, $stat['read'], count($result),
        $codes ? '　読めなかった: ' . implode(', ', $codes) : ''));

    write404($sec, $notFound, $dir, $verbose);

    $tmp = $stateFile . '.tmp';
    if (@file_put_contents($tmp, json_encode($result, JSON_UNESCAPED_SLASHES)) !== false) {
        @rename($tmp, $stateFile);
    }
    return $result;
}

/**
 * 404 になった URL の一覧を cache/sitemap/404-{md5(フォルダ名)}.txt に書く（タブ区切り: 404のURL / リンク元）
 * リンク元が「(前回の記録)」なら、前回あったページが消えただけ（リンク切れではない）
 * リンク元がページの URL なら、そのページに切れたリンクがある（ページ側を直すと SEO に有利）
 */
function write404($sec, array $notFound, $dir, $verbose)
{
    $file = $dir . '/404-' . md5($sec) . '.txt';
    if (!$notFound) { @unlink($file); return; }

    ksort($notFound, SORT_STRING);
    $byFrom = [];
    $lines  = ["# フォルダ: $sec", "# 作成: " . date('Y-m-d H:i:s'), "# 404のURL\tリンク元"];
    foreach ($notFound as $u => $f) {
        $lines[] = rawurldecode($u) . "\t" . ($f[0] === '(' ? $f : rawurldecode($f));
        $byFrom[$f] = isset($byFrom[$f]) ? $byFrom[$f] + 1 : 1;
    }
    $tmp = $file . '.tmp';
    if (@file_put_contents($tmp, implode("\n", $lines) . "\n") !== false) @rename($tmp, $file);

    $old = isset($byFrom['(前回の記録)']) ? $byFrom['(前回の記録)'] : 0;
    say($verbose, sprintf('  %s: 404 %d件（リンク切れ %d件 / 前回の記録の残り %d件）→ cache/sitemap/%s',
        $sec, count($notFound), count($notFound) - $old, $old, basename($file)));
    arsort($byFrom);
    $n = 0;
    foreach ($byFrom as $f => $c) {
        if ($f === '(前回の記録)') continue;
        say($verbose, sprintf('      リンク元 %s … %d件', $f[0] === '(' ? $f : rawurldecode($f), $c));
        if (++$n >= 5) break;
    }
    $n = 0;
    foreach ($notFound as $u => $f) {
        say($verbose, '      例: ' . rawurldecode($u));
        if (++$n >= 5) break;
    }
}

/** URL がサーバー上のファイル（.html など）そのものか */
function isStaticFile($url, array $cfg)
{
    $path = rawurldecode(crawlPath($url));
    if (strpos($path, '..') !== false) return false;
    if (parse_url($url, PHP_URL_QUERY)) return false;
    $full = __DIR__ . $path;
    if (substr($path, -1) === '/') {
        return is_file($full . 'index.html') || is_file($full . 'index.htm');
    }
    return is_file($full) && !preg_match('/\.php$/i', $path);
}

/** たどる対象か（同じフォルダの中・除外パターンに当たらない） */
function crawlTarget($url, $prefix, array $cfg)
{
    $path = crawlPath($url);
    if (strpos($path, $prefix) !== 0) return false;
    foreach ($cfg['crawlSkipPatterns'] as $re) {
        if (preg_match($re, $url)) return false;
    }
    return true;
}

function crawlPath($url)
{
    $p = parse_url($url, PHP_URL_PATH);
    return $p === null || $p === false ? '/' : $p;
}

/** リンクを、このサイトの正規の URL にそろえる（他サイト・mailto などは null） */
function crawlNorm($href, $from, array $cfg)
{
    $href = html_entity_decode(trim($href), ENT_QUOTES | ENT_HTML5, 'UTF-8');
    $href = preg_replace('/#.*$/', '', $href);
    if ($href === '' || preg_match('/^(mailto|tel|javascript|data):/i', $href)) return null;

    $b = parse_url($cfg['base']);
    if (substr($href, 0, 2) === '//') $href = $b['scheme'] . ':' . $href;

    if (preg_match('#^https?://#i', $href)) {
        $host = strtolower((string)parse_url($href, PHP_URL_HOST));
        if (preg_replace('/^www\./', '', $host) !== preg_replace('/^www\./', '', strtolower($b['host']))) return null;
        $path  = (string)parse_url($href, PHP_URL_PATH);
        $query = (string)parse_url($href, PHP_URL_QUERY);
    } else {
        $parts = explode('?', $href, 2);
        $path  = $parts[0];
        $query = isset($parts[1]) ? $parts[1] : '';
        if ($path === '') {
            $path = crawlPath($from);
        } elseif ($path[0] !== '/') {
            $path = preg_replace('#[^/]*$#', '', crawlPath($from)) . $path;
        }
    }
    if ($path === '') $path = '/';

    // ./ ../ をたたむ
    $path = preg_replace('#/(\./)+#', '/', $path);
    while (preg_match('#/[^/]+/\.\./#', $path)) $path = preg_replace('#/[^/]+/\.\./#', '/', $path, 1);
    $path = preg_replace('#/index\.(php|html?)$#i', '/', $path);

    // パスの文字を正しくエンコード
    $path = implode('/', array_map(function ($s) { return rawurlencode(rawurldecode($s)); }, explode('/', $path)));

    // パラメータ：中身が変わらないものは除き、並びをそろえる
    $q = [];
    if ($query !== '') {
        parse_str($query, $q);
        foreach ($cfg['crawlDropParams'] as $k) unset($q[$k]);
        ksort($q);
    }
    $qs = $q ? '?' . http_build_query($q, '', '&', PHP_QUERY_RFC3986) : '';

    return $cfg['base'] . $path . $qs;
}

function escXml($str)
{
    return htmlspecialchars($str, ENT_XML1 | ENT_QUOTES, 'UTF-8');
}
