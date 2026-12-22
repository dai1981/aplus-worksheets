<?php
/* Aplus game room: the chat history for the teacher's page (Japanese). This file shows nothing by itself.
   In the teacher's page, AFTER its login check:
     require_once '/…/aplus/worksheets/inc/gameroom_admin.php'; gameroom_admin();
   It reads the files of inc/live/gameroom/ and changes only chat.json (take a message away) and chatu.json (stop a device).
   No database. */
require_once __DIR__ . '/gameroom_chat.php';

function gameroom_admin($prefix = 'gr_') {
    $tz = date_default_timezone_get(); date_default_timezone_set('Asia/Tokyo');
    $h = function ($s) { return htmlspecialchars((string)$s, ENT_QUOTES, 'UTF-8'); };
    $AN = explode(' ', 'ペンギン パンダ コアラ キリン ゾウ ライオン トラ ウサギ リス キツネ クマ イルカ クジラ カメ フクロウ ネコ イヌ ヒツジ シカ ウマ カンガルー ラッコ アザラシ ハリネズミ カピバラ アルパカ タカ ツバメ カエル ヒヨコ');
    $PH = explode('|', 'よろしく！|ナイス！|すごい！|おめでとう！|おしい！|がんばろう！|負けないよ！|もう1回！|むずかしい…|楽しい！|ありがとう！|またね！');
    $NO = array('ng' => '悪口・不適切', 'contact' => '連絡先', 'private' => '個人情報', 'link' => 'URL', 'ad' => '宣伝', 'spam' => '荒らし', 'dup' => '同じ文', 'lang' => '対象外の文字', 'care' => '心配なことば', 'rep' => '通報あり（表示中）', 'hid' => '通報2件で非表示');
    // a word that only this page knows: other sites cannot press the buttons
    $sec = gr_file('chatu', function (&$d) { if (empty($d['sec'])) { $d['sec'] = bin2hex(random_bytes(16)); $d['_w'] = 1; } return $d['sec']; });
    $tok = hash_hmac('sha256', date('Y-m-d'), (string)$sec);
    $p = function ($k) use ($prefix) { return isset($_POST[$prefix . $k]) && is_string($_POST[$prefix . $k]) ? $_POST[$prefix . $k] : ''; };
    $g = function ($k) use ($prefix) { return isset($_GET[$prefix . $k]) && is_string($_GET[$prefix . $k]) ? $_GET[$prefix . $k] : ''; };
    $note = '';
    if ($sec && $p('do') !== '' && hash_equals($tok, $p('t'))) {
        $id = preg_match('/^[0-9a-f]{20}\z/', $p('id')) ? $p('id') : '';
        if ($p('do') === 'del' && ctype_digit($p('i'))) { gr_remove((int)$p('i')); $note = 'チャットから消しました。'; }
        if ($p('do') === 'mute' && $id) { gr_mute($id, 7 * 86400); $note = 'この人の書き込みを7日間止めました。'; }
        if ($p('do') === 'ban' && $id) { gr_ban($id, (int)$p('a'), (int)$p('i')); $note = '参加禁止にしました。解除するまでゲームルームに入れません。'; }
        if ($p('do') === 'unban' && $id) { gr_unban($id); $note = '参加禁止を解除しました。'; }
        if ($p('do') === 'fix') { gr_fix(true); $note = '定型文だけにしました。自由な書き込みはできません。'; }
        if ($p('do') === 'open') { gr_fix(false); $note = '自由に書き込めるようにしました。'; }
        if ($p('do') === 'free' && $id) { gr_mute($id, 0); $note = '書き込みの停止を解除しました。'; }
    }
    $files = array(); foreach (glob(gr_dir() . '/log-*.jsonl') ?: array() as $f) if (preg_match('/log-(\d{6})\.jsonl\z/', $f, $m)) $files[] = $m[1];
    rsort($files);
    $ym = in_array($g('m'), $files, true) ? $g('m') : (isset($files[0]) ? $files[0] : date('Ym'));
    $show = in_array($g('f'), array('ok', 'no', 'rep'), true) ? $g('f') : 'all'; $q = mb_substr($g('q'), 0, 40, 'UTF-8');
    $pg = ctype_digit($g('p')) ? min(500, max(1, (int)$g('p'))) : 1; $N = 100;
    // from the end of the file, without reading everything into memory
    $rows = array(); $hits = 0; $all = 0; $bad = 0; $rep = 0; $f = gr_dir() . '/log-' . $ym . '.jsonl';
    if (is_file($f) && ($fh = fopen($f, 'r'))) {
        $keep = $pg * $N;
        while (($l = fgets($fh)) !== false) {
            $x = json_decode($l, true); if (!is_array($x)) continue;
            $rp = in_array($x['no'], array('rep', 'hid'), true); if ($rp) $rep++; else { $all++; if ($x['no'] !== '') $bad++; }
            if ($show === 'rep' && !$rp) continue; if ($show !== 'rep' && $show !== 'all' && $rp) continue;
            if (($show === 'ok' && $x['no'] !== '') || ($show === 'no' && $x['no'] === '')) continue;
            if ($q !== '' && mb_stripos($x['m'] . ' ' . $x['id'] . ' ' . (isset($AN[$x['a']]) ? $AN[$x['a']] : '') . $x['k'], $q, 0, 'UTF-8') === false) continue;
            $hits++; $rows[] = $x; if (count($rows) > $keep + 200) $rows = array_slice($rows, -$keep);
        }
        fclose($fh);
    }
    $rows = array_reverse($rows); $rows = array_slice($rows, ($pg - 1) * $N, $N);
    $live = gr_read('chat'); $L = array(); foreach (isset($live['m']) ? $live['m'] : array() as $m) if (empty($m['h'])) $L[$m['id'] . $m['t']] = $m['i'];
    $u = gr_read('chatu'); $u = isset($u['u']) ? $u['u'] : array();
    $b = gr_read('ban'); $B = isset($b['b']) ? $b['b'] : array();
    $url = function ($a) use ($prefix, $ym, $show, $q, $h) {
        $o = array(); foreach ($_GET as $k => $v) if (is_string($v) && strpos($k, $prefix) !== 0) $o[$k] = $v;
        foreach (array_merge(array('m' => $ym, 'f' => $show, 'q' => $q), $a) as $k => $v) $o[$prefix . $k] = $v;
        return $h('?' . http_build_query($o));
    };
    $btn = function ($do, $label, $id, $i = '', $a = '') use ($prefix, $tok, $h) {
        return '<form method="post" class="gra-f"' . ($do === 'ban' ? ' onsubmit="return confirm(\'この人を参加禁止にしますか？　解除するまでゲームルームに入れなくなり、いま見えている書き込みも消えます。\')"' : '') . '><input type="hidden" name="' . $prefix . 'a" value="' . $h($a) . '"><input type="hidden" name="' . $prefix . 'do" value="' . $do . '"><input type="hidden" name="' . $prefix . 't" value="' . $tok . '"><input type="hidden" name="' . $prefix . 'id" value="' . $h($id) . '"><input type="hidden" name="' . $prefix . 'i" value="' . $h($i) . '"><button type="submit">' . $label . '</button></form>';
    };
    echo '<section class="gra"><style>.gra{font:15px/1.6 sans-serif;color:#233;max-width:980px;margin:16px auto}.gra h2{font-size:1.15rem;margin:0 0 8px}.gra nav{display:flex;flex-wrap:wrap;gap:6px;margin:8px 0}.gra nav a,.gra button{cursor:pointer;border:1px solid #cfd9d4;background:#fff;color:#157a40;border-radius:999px;padding:4px 12px;font-size:.85rem;font-weight:700;text-decoration:none}.gra nav a.on{background:#157a40;color:#fff}.gra nav a:hover,.gra button:hover{border-color:#157a40}.gra nav form{display:flex;gap:6px}.gra input[type=text]{border:1px solid #cfd9d4;border-radius:8px;padding:4px 10px;font-size:16px;max-width:170px}.gra ol{list-style:none;margin:0;padding:0}.gra li{display:flex;flex-wrap:wrap;gap:4px 10px;align-items:center;border-bottom:1px solid #e3ebe7;padding:7px 2px}.gra li time,.gra li small{color:#5d6c6c;font-size:.82rem}.gra li p{flex:1 1 260px;margin:0;overflow-wrap:anywhere}.gra li.no p{color:#8a5a5a}.gra li em{font-style:normal;background:#fde8e8;color:#b3261e;border-radius:999px;padding:1px 9px;font-size:.78rem;font-weight:700}.gra-f{display:inline}.gra .n{background:#e8f6ee;border-radius:8px;padding:6px 12px}</style>';
    echo '<h2>ゲームルームのチャット履歴</h2>';
    if ($note) echo '<p class="n">' . $note . '</p>';
    echo '<p>いまのチャット：<b>' . (gr_fixed() ? '定型文だけ' : '自由に書ける') . '</b> ' . (gr_fixed() ? $btn('open', '自由に書けるようにする', '') : $btn('fix', '定型文だけにする', '')) . '</p>';
    echo '<nav>'; foreach (array_slice($files, 0, 12) as $m) echo '<a class="' . ($m === $ym ? 'on' : '') . '" href="' . $url(array('m' => $m)) . '">' . (int)substr($m, 0, 4) . '年' . (int)substr($m, 4) . '月</a>'; echo '</nav>';
    echo '<nav>'; foreach (array('all' => 'すべて ' . $all, 'ok' => '表示した ' . ($all - $bad), 'no' => '止めた ' . $bad, 'rep' => '通報 ' . $rep) as $k => $t) echo '<a class="' . ($k === $show ? 'on' : '') . '" href="' . $url(array('f' => $k)) . '">' . $t . '</a>';
    echo '<form method="get">'; foreach ($_GET as $k => $v) if (is_string($v) && $k !== $prefix . 'q' && $k !== $prefix . 'p') echo '<input type="hidden" name="' . $h($k) . '" value="' . $h($v) . '">';
    echo '<input type="text" name="' . $prefix . 'q" value="' . $h($q) . '" placeholder="ことば・名前"><button type="submit">探す</button></form></nav><ol>';
    foreach ($rows as $x) {
        $mt = $x['id'] . (isset($x['mt']) ? $x['mt'] : $x['t']); $i = isset($L[$mt]) && ($x['no'] === '' || $x['no'] === 'rep') ? $L[$mt] : 0; $mu = isset($u[$x['id']]['mu']) && $u[$x['id']]['mu'] > time();
        echo '<li class="' . ($x['no'] === '' ? '' : 'no') . '"><time>' . date('n/j H:i:s', (int)$x['t']) . '</time><b>' . $h((isset($AN[$x['a']]) ? $AN[$x['a']] : '?') . $x['k']) . '</b><small>' . $h(strtoupper($x['cc'])) . ' <a href="' . $url(array('q' => $x['id'], 'f' => 'all')) . '">' . $h(substr($x['id'], 0, 6)) . '</a></small><p>' . $h($x['x'] >= 0 ? (isset($PH[$x['x']]) ? $PH[$x['x']] : '') . '（定型文）' : $x['m']) . '</p>'
            . ($x['no'] === '' ? '' : '<em>' . $h(isset($NO[$x['no']]) ? $NO[$x['no']] : $x['no']) . '</em>') . ($i ? $btn('del', '消す', $x['id'], $i) : '') . ($mu ? $btn('free', '停止を解除', $x['id']) : $btn('mute', '7日止める', $x['id'])) . (isset($B[$x['id']]) ? '<em>参加禁止</em>' : $btn('ban', '参加禁止', $x['id'], $x['k'], $x['a'])) . '</li>';
    }
    if (!$rows) echo '<li>書き込みはありません。</li>';
    echo '</ol><nav>'; if ($pg > 1) echo '<a href="' . $url(array('p' => $pg - 1)) . '">新しい方へ</a>'; if ($hits > $pg * $N) echo '<a href="' . $url(array('p' => $pg + 1)) . '">古い方へ</a>'; echo '</nav>';
    if ($B) { echo '<h2>参加禁止の人（' . count($B) . '）</h2><ol>'; foreach (array_reverse($B, true) as $id => $x) echo '<li><time>' . date('Y/n/j H:i', (int)$x['t']) . '</time><p><b>' . $h((isset($AN[$x['a']]) ? $AN[$x['a']] : '?') . $x['k']) . '</b> <small><a href="' . $url(array('q' => $id, 'f' => 'all')) . '">' . $h(substr($id, 0, 6)) . '</a></small></p>' . $btn('unban', '解除', $id) . '</li>'; echo '</ol>'; }
    echo '</section>';
    date_default_timezone_set($tz);
}
