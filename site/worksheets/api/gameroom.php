<?php
/* =========================================================
   Aplus game room: play short games together (/worksheets/api/gameroom.php, page: /gameroom/)
   ---------------------------------------------------------
   NO DATABASE. Everything is kept in a fixed number of small JSON files in inc/live/gameroom/ (the folder inc/ is
   closed to browsers by .htaccess). The files are used again and again and are never deleted:
     p01–p15.json  the rooms         sum.json  people per room   day.json / week.json  points of today and this week (Japan time)
     chat.json, chatu.json, log-YYYYMM.jsonl   the chat: see inc/gameroom_chat.php (words that are refused: inc/gameroom_ng.php)

   A page plays after its big "Start" button (before that the person only sits there); nothing is chosen: all rooms follow the same clock, a new round starts every GR_BREAK + GR_PLAY seconds, and
   the games of GR_ORDER take turns. One round = GR_BREAK seconds (results) + GR_PLAY seconds (everyone, same questions).

   No login, no name, no e-mail: a device sends a random key (only its hash is kept) and the number of an animal + 1–99.

   POST (form)  act = beat | leave | chat | react | cheer | report
     id   device key          a, k   animal and number        cc  country (2 letters, optional)
     r    room (p01 …; empty = the server chooses)            cl  number of the last chat message the page has
     beat:   rd, c, w  right and wrong answers of round rd
     chat:   m  text (up to 80 letters)  or  x  phrase        re  number of the message this one answers
     cheer:  to  seat
     react:  i   number of a chat message    v  one letter of GR_REACT, empty = take it back     (rv: the reactions the page has)
     report: i   number of a chat message
   The points are worked out here from c and w; answers faster than a person can give are not counted.
   ========================================================= */

require __DIR__ . '/../inc/gameroom_chat.php';

const GR_ON    = true;      // false = the game room stops (the page goes on as practice for one). Nothing else is touched
const GR_BREAK = 15;        // seconds
const GR_PLAY  = 30;
const GR_LOCK  = 7;         // the points of the last round are counted this many seconds into the break
const GR_LATE  = 6;         // the last scores of a round may arrive this late
const GR_SEATS = 20;        // people in one room
const GR_PUB   = 15;        // rooms
const GR_GONE  = 45;        // seconds without a sign of life: the seat is free again
const GR_KEEP  = 3000;      // people kept in day.json and week.json
const GR_ANIMALS = 30;
const GR_PHRASES = 12;
/* game => [points for a right answer, minus for a wrong one, least milliseconds for one answer]
   0 mental math, 1 make the number, 2 compare fractions, 3 flags, 4 English words, 5 number hunt (the page knows the same numbers) */
const GR_GAMES = array(array(10, 5, 450), array(10, 5, 550), array(6, 6, 300), array(10, 5, 400), array(10, 5, 400), array(3, 2, 150));

/* the games that take turns: so that everybody in the world can play (the words are shown in the language of the page). The page is told, so changing this line is enough */
const GR_ORDER = array(3, 4, 5, 0);

$origin = isset($_SERVER['HTTP_ORIGIN']) ? $_SERVER['HTTP_ORIGIN'] : '';
if (preg_match('#^https://(www\.)?(apu2|eigo-duke)\.com\z#', $origin)) { header('Access-Control-Allow-Origin: ' . $origin); header('Vary: Origin'); }
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
header('X-Robots-Tag: noindex');
header('X-Content-Type-Options: nosniff');
date_default_timezone_set('Asia/Tokyo');               // a new day starts at midnight in Japan, as in the study room

function out($a) { echo json_encode($a, JSON_HEX_TAG | JSON_HEX_AMP); exit; }
function bad($e) { out(array('ok' => false, 'err' => $e)); }
function post($k) { return isset($_POST[$k]) && is_string($_POST[$k]) ? $_POST[$k] : ''; }
function num($k, $lo, $hi, $def) { $v = post($k); return preg_match('/^\d{1,7}\z/', $v) && (int)$v >= $lo && (int)$v <= $hi ? (int)$v : $def; }

if (!GR_ON) bad('off');
if ($_SERVER['REQUEST_METHOD'] !== 'POST') { http_response_code(405); bad('post'); }
$DIR = __DIR__ . '/../inc/live/gameroom';
if (!is_dir($DIR) && !@mkdir($DIR, 0705, true) && !is_dir($DIR)) bad('dir');

/* one file, one lock: read, change, write. $f(&$d) returns the answer; $d['_w'] = 1 asks for a write */
function jfile($name, $f) {
    global $DIR;
    $h = @fopen($DIR . '/' . $name . '.json', 'c+');
    if (!$h) bad('file');
    flock($h, LOCK_EX);
    $d = json_decode((string)stream_get_contents($h), true);
    if (!is_array($d)) $d = array();
    $r = $f($d);
    if (!empty($d['_w'])) {
        unset($d['_w']);
        $s = json_encode($d);
        if ($s !== false) { rewind($h); fwrite($h, $s); ftruncate($h, strlen($s)); fflush($h); }
    }
    flock($h, LOCK_UN); fclose($h);
    return $r;
}
function jread($name) {
    global $DIR;
    $h = @fopen($DIR . '/' . $name . '.json', 'r');
    if (!$h) return array();
    flock($h, LOCK_SH); $d = json_decode((string)stream_get_contents($h), true); flock($h, LOCK_UN); fclose($h);
    return is_array($d) ? $d : array();
}

/* ---------------------------------------------------------------- the clock */
$NOW = microtime(true); $T = (int)$NOW;
$CYC = GR_BREAK + GR_PLAY;
$RD  = (int)floor($NOW / $CYC);
$POS = $NOW - $RD * $CYC;                              // seconds into this round
$GAME = GR_ORDER[$RD % count(GR_ORDER)];

/* ---------------------------------------------------------------- who */
$act = post('act');
$key = post('id');
if (!preg_match('/^[A-Za-z0-9_-]{16,64}\z/', $key)) bad('id');
$ID = substr(hash('sha256', 'gr:' . $key), 0, 20);
$cc = strtolower(post('cc')); if (!preg_match('/^[a-z]{2}\z/', $cc)) $cc = '';
$an = num('a', 0, GR_ANIMALS - 1, 0); $kn = num('k', 1, 99, 1);

/* a page from before game 4 (no v) gets math instead: the points are the same */
$OLD = num('v', 0, 99, 0) < 2;
function gm($g) { global $OLD; return $OLD && $g === 4 ? 0 : $g; }

/* ---------------------------------------------------------------- people per room */
function sum_all() {                                   // [room => people] of the last minute
    global $T; $o = array();
    foreach (jread('sum') as $r => $x) if (room_ok($r) && is_array($x) && $x[1] > $T - 60 && $x[0] > 0) $o[$r] = $x[0];
    return $o;
}
function sum_set($r, $n) {
    global $T;
    jfile('sum', function (&$d) use ($r, $n, $T) { $d[$r] = array($n, $T); $d['_w'] = 1; });
}
function room_ok($r) {
    return preg_match('/^p(\d\d)\z/', $r, $m) && (int)$m[1] >= 1 && (int)$m[1] <= GR_PUB;
}

/* ---------------------------------------------------------------- points of today and this week */
function board_add($name, $period, $add) {             // $add: id => [animal, number, country, points, game]; answer: top 10, top 10 per country, place of each
    return jfile($name, function (&$d) use ($period, $add) {
        if (!isset($d['t']) || $d['t'] !== $period) $d = array('t' => $period, 'p' => array());
        foreach ($add as $id => $x) {
            $o = isset($d['p'][$id]) ? $d['p'][$id] : array(); $old = $o ? $o[3] : 0;
            $b = isset($o[5]) ? array($o[4], $o[5]) : array(-1, 0);                       // the best single round: which game, how many points
            if ($x[3] > $b[1]) $b = array($x[4], $x[3]);
            if ($x[3] > 0 || $old) $d['p'][$id] = array($x[0], $x[1], $x[2], $old + $x[3], $b[0], $b[1]);
        }
        uasort($d['p'], function ($a, $b) { return $b[3] - $a[3]; });
        if (count($d['p']) > GR_KEEP) $d['p'] = array_slice($d['p'], 0, GR_KEEP, true);
        $d['_w'] = 1;
        $top = array(); $ccs = array(); $me = array(); $i = 0;
        foreach ($add as $x) if ($x[2] !== '') $ccs[$x[2]] = array();
        foreach ($d['p'] as $id => $x) {
            $i++;
            $g = isset($x[5]) ? $x[4] : -1; $gp = isset($x[5]) ? $x[5] : 0;
            $row = array($x[0], $x[1], $x[2], $x[3], $id, $g, $gp);
            if ($i <= 10) $top[] = $row;
            if (isset($ccs[$x[2]]) && count($ccs[$x[2]]) < 10) $ccs[$x[2]][] = $row;
            if (isset($add[$id])) $me[$id] = array($x[3], $i, $g, $gp);
        }
        return array('top' => $top, 'cc' => $ccs, 'me' => $me, 'n' => $i);
    });
}

/* ---------------------------------------------------------------- one room */
function pts($g, $c, $w) { $G = GR_GAMES[$g]; return max(0, $c * $G[0] - $w * $G[1]); }
function ev(&$d, $e) {
    global $T;
    $d['en'] = (isset($d['en']) ? $d['en'] : 0) + 1; $e['i'] = $d['en']; $e['t'] = $T;
    $d['ev'][] = $e; if (count($d['ev']) > 14) $d['ev'] = array_slice($d['ev'], -14);
    $d['_w'] = 1;
}
/* bring the room up to now: free the empty seats, count the points, get the next round ready */
function room_step(&$d, $r) {
    global $T, $RD, $POS, $GAME;
    foreach (array('p' => array(), 'ev' => array(), 'g' => array(), 'rk' => null, 'fin' => 0) as $k => $v) if (!isset($d[$k])) $d[$k] = $v;
    foreach ($d['p'] as $id => $p) if ($p['t'] < $T - GR_GONE) { unset($d['p'][$id]); $d['_w'] = 1; }
    if (!isset($d['g'][$RD]) && ($POS >= GR_LOCK || !$d['p'])) {
        // points of the round before
        $pr = $RD - 1; $add = array(); $best = 0; $who = array(); $played = 0;
        if ($d['fin'] !== $pr && isset($d['g'][$pr])) {
            foreach ($d['p'] as $id => $p) {
                $s = isset($p['s'][$pr]) ? pts($d['g'][$pr][0], $p['s'][$pr][0], $p['s'][$pr][1]) : 0;
                $add[$id] = array($p['a'], $p['k'], $p['cc'], $s, $d['g'][$pr][0]);
                if ($s > 0) $played++;
                if ($s > $best) { $best = $s; $who = array($id); } elseif ($s > 0 && $s === $best) $who[] = $id;
            }
            if ($played) {
                $day = board_add('day', date('Y-m-d'), $add); $week = board_add('week', date('o-W'), $add);
                $d['rk'] = array('d' => $day['top'], 'c' => $day['cc'], 'w' => $week['top'], 'n' => $day['n'], 'v' => 2);
                foreach ($d['p'] as $id => $p) if (isset($day['me'][$id])) { $d['p'][$id]['td'] = $day['me'][$id]; $d['p'][$id]['wk'] = isset($week['me'][$id]) ? $week['me'][$id] : array(0, 0); }
                if ($played >= 2) foreach ($who as $id) {
                    $p = $d['p'][$id]; $d['p'][$id]['win'] = 1 + (isset($p['win']) ? $p['win'] : 0);
                    ev($d, array('k' => 'win', 'a' => $p['a'], 'n' => $p['k'], 'cc' => $p['cc'], 's' => $p['n'], 'p' => $best, 'id' => $id));
                }
            }
            $d['fin'] = $pr;
        }
        $d['g'] = array_filter($d['g'], function ($k) use ($RD) { return $k >= $RD - 1; }, ARRAY_FILTER_USE_KEY);
        $d['g'][$RD] = array($GAME, mt_rand(1, 2000000000));
        foreach ($d['p'] as $id => $p) if (!empty($p['s'])) $d['p'][$id]['s'] = array_filter($p['s'], function ($k) use ($RD) { return $k >= $RD - 1; }, ARRAY_FILTER_USE_KEY);
        $d['_w'] = 1;
    }
}
/* right and wrong answers of a round, checked against the clock */
function room_score(&$d, $id, $rd, $c, $w) {
    global $NOW, $RD, $POS, $CYC;
    if (!isset($d['g'][$rd])) return;
    if (!($rd === $RD && $POS >= GR_BREAK) && !($rd === $RD - 1 && $POS <= GR_LATE && $d['fin'] !== $rd)) return;
    $start = $rd * $CYC + GR_BREAK; $gone = min($NOW, $start + GR_PLAY) - $start;
    $old = isset($d['p'][$id]['s'][$rd]) ? $d['p'][$id]['s'][$rd] : array(0, 0, $start);
    if ($c < $old[0] || $w < $old[1] || $c + $w === $old[0] + $old[1]) return;
    $ms = GR_GAMES[$d['g'][$rd][0]][2];
    if ($c + $w > $gone * 1000 / $ms + 2) return;                                             // faster than a person since the start
    if ($c + $w - $old[0] - $old[1] > ($NOW - $old[2] + 1.5) * 1000 / $ms + 2) return;        // … or since the last report
    $d['p'][$id]['s'][$rd] = array($c, $w, round($NOW, 1)); $d['_w'] = 1;
}
function room_view(&$d, $id, $r) {
    global $NOW, $RD, $GAME;
    $S = array(); $pr = $RD - 1;
    foreach ($d['p'] as $k => $p) {
        $x = array('s' => $p['n'], 'a' => $p['a'], 'k' => $p['k'], 'cc' => $p['cc'], 'td' => isset($p['td']) ? $p['td'][0] : 0, 'w' => isset($p['win']) ? $p['win'] : 0, 'h' => isset($p['h']) ? $p['h'] : 0);
        if (isset($d['g'][$RD]) && isset($p['s'][$RD])) $x['c'] = pts($d['g'][$RD][0], $p['s'][$RD][0], $p['s'][$RD][1]);
        if (isset($d['g'][$pr]) && isset($p['s'][$pr])) $x['l'] = pts($d['g'][$pr][0], $p['s'][$pr][0], $p['s'][$pr][1]);
        if ($k === $id) $x['me'] = 1;
        $S[] = $x;
    }
    usort($S, function ($a, $b) { return $a['s'] - $b['s']; });
    $me = $d['p'][$id];
    $rows = function ($L) use ($id) { $o = array(); foreach ((array)$L as $x) $o[] = array($x[0], $x[1], $x[2], $x[3], $x[4] === $id ? 1 : 0, isset($x[5]) ? $x[5] : -1, isset($x[6]) ? $x[6] : 0); return $o; };   // the hash is not sent
    $rk = $d['rk'];
    $sum = sum_all(); $tot = array_sum($sum); $rooms = array();
    foreach ($sum as $k => $n) if (room_ok($k)) $rooms[] = array($k, $n);
    sort($rooms);
    return array('ok' => true, 'now' => (int)round($NOW * 1000), 'r' => $r, 'rd' => $RD, 'brk' => GR_BREAK, 'play' => GR_PLAY, 'lock' => GR_LOCK, 'nx' => gm($GAME), 'od' => array_map('gm', GR_ORDER),
        'g' => isset($d['g'][$RD]) ? array(gm($d['g'][$RD][0]), $d['g'][$RD][1]) : null, 'pg' => isset($d['g'][$pr]) ? gm($d['g'][$pr][0]) : null,
        'p' => $S, 'ev' => array_map(function ($e) use ($id) { if (isset($e['id'])) { if ($e['id'] === $id) $e['me'] = 1; unset($e['id']); } return $e; }, $d['ev']),
        'rk' => $rk ? array('d' => $rows($rk['d']), 'w' => $rows($rk['w']), 'c' => $rows(isset($rk['c'][$me['cc']]) ? $rk['c'][$me['cc']] : array()), 'n' => $rk['n']) : null,
        'my' => array(isset($me['td']) ? $me['td'] : array(0, 0), isset($me['wk']) ? $me['wk'] : array(0, 0)),
        'rooms' => $rooms, 'tot' => $tot,
        'next' => $tot < 100 ? 10 : ($tot < 250 ? 15 : 25));                                   // busy: every page asks less often
}
/* do something in a room as the person $ID (who gets a seat when needed) */
function room_do($r, $f, $enter = true) {
    global $ID, $T, $an, $kn, $cc;
    $n = null;
    $res = jfile($r, function (&$d) use ($r, $f, $enter, &$n, $ID, $T, $an, $kn, $cc) {
        room_step($d, $r);
        if (!isset($d['p'][$ID])) {
            if (!$enter) return array('ok' => false, 'err' => 'out');
            if (count($d['p']) >= GR_SEATS) return array('ok' => false, 'err' => 'full');
            $used = array(); foreach ($d['p'] as $p) $used[$p['n']] = 1;
            for ($s = 1; isset($used[$s]); $s++);
            $d['p'][$ID] = array('n' => $s, 'a' => $an, 'k' => $kn, 'cc' => $cc, 't' => $T, 's' => array());
            if (empty($d['rk']['v']) || count($d['p']) === 1 || ($cc !== '' && !isset($d['rk']['c'][$cc]))) {   // first one in the room, or the first of a country: fetch the ranking, so that it is there before the first game
                $z = array($ID => array($an, $kn, $cc, 0, -1)); $day = board_add('day', date('Y-m-d'), $z); $week = board_add('week', date('o-W'), $z);
                $c = count($d['p']) > 1 && isset($d['rk']['c']) ? $d['rk']['c'] : array();
                $d['rk'] = array('d' => $day['top'], 'c' => $day['cc'] + $c, 'w' => $week['top'], 'n' => $day['n'], 'v' => 2);
                if (isset($day['me'][$ID])) $d['p'][$ID]['td'] = $day['me'][$ID];
                if (isset($week['me'][$ID])) $d['p'][$ID]['wk'] = $week['me'][$ID];
            } else foreach (array('td' => array('day', date('Y-m-d')), 'wk' => array('week', date('o-W'))) as $k => $b) {   // back again: the points of today are still there
                $x = jread($b[0]);
                if (isset($x['p'][$ID]) && $x['t'] === $b[1]) { $q = $x['p'][$ID]; $d['p'][$ID][$k] = array($q[3], array_search($ID, array_map('strval', array_keys($x['p'])), true) + 1, isset($q[5]) ? $q[4] : -1, isset($q[5]) ? $q[5] : 0); }
            }
            ev($d, array('k' => 'in', 'a' => $an, 'n' => $kn, 'cc' => $cc, 'id' => $ID)); $n = count($d['p']);
        }
        $p = &$d['p'][$ID];
        if ($p['t'] < $T - 9) { $p['t'] = $T; $d['_w'] = 1; }
        if ($p['a'] !== $an || $p['k'] !== $kn || $p['cc'] !== $cc) { $p['a'] = $an; $p['k'] = $kn; $p['cc'] = $cc; $d['_w'] = 1; }
        unset($p);
        $e = $f($d);
        if ($n === null && (!isset($d['sm']) || $d['sm'] < $T - 20)) $n = count($d['p']);
        if ($n !== null) { $d['sm'] = $T; $d['_w'] = 1; }
        if ($n !== null) sum_set($r, $n);
        $o = room_view($d, $ID, $r); if ($e) $o['err'] = $e;
        return $o;
    });
    return $res;
}

/* ---------------------------------------------------------------- requests */
$r = post('r'); $cl = num('cl', 0, 9999999, 0); $RV = post('rv') === '' ? -2 : num('rv', 0, 9999999, -1);
if ($r !== '' && !room_ok($r)) $r = '';
if (gr_banned($ID)) {                                  // banned by the teacher: the seat is taken away, nothing else is answered
    if ($r !== '') { $n = jfile($r, function (&$d) use ($ID) { if (!isset($d['p'][$ID])) return null; unset($d['p'][$ID]); $d['_w'] = 1; return count($d['p']); }); if ($n !== null) sum_set($r, $n); }
    bad('ban');
}
function done($o) { global $cl, $ID, $RV; if (!empty($o['ok'])) $o['ch'] = gr_new($cl, $ID, $RV); out($o); }

if ($act === 'leave') {
    if ($r === '') bad('room');
    $n = jfile($r, function (&$d) use ($ID) {
        if (!isset($d['p'][$ID])) return null;
        $p = $d['p'][$ID]; unset($d['p'][$ID]); ev($d, array('k' => 'out', 'a' => $p['a'], 'n' => $p['k'], 'cc' => $p['cc']));
        return count($d['p']);
    });
    if ($n !== null) sum_set($r, $n);
    out(array('ok' => true));
}
if ($act === 'chat') {
    if ($r === '') bad('out');
    $d = jread($r); if (!isset($d['p'][$ID])) bad('out');                       // only people with a seat can write
    $p = $d['p'][$ID];
    $x = num('x', 0, GR_PHRASES - 1, -1); $m = post('m'); if (strlen($m) > 400) bad('spam');
    $e = gr_say(array($ID, $p['a'], $p['k'], $p['cc'], $r, $p['n']), $x, $m, num('re', 1, 9999999, 0));
    $o = array('ok' => true, 'ch' => gr_new($cl, $ID, $RV)); if ($e !== '') $o['err'] = $e;
    out($o);
}
if ($act === 'report') {
    if ($r === '') bad('out');
    $d = jread($r); if (!isset($d['p'][$ID])) bad('out');
    $i = num('i', 1, 9999999, 0); if (!$i) bad('act');
    $e = gr_report($ID, $i);
    $o = array('ok' => true, 'ch' => gr_new($cl, $ID, $RV)); if ($e !== '') $o['err'] = $e;
    out($o);
}
if ($act === 'react') {
    if ($r === '') bad('out');
    $d = jread($r); if (!isset($d['p'][$ID])) bad('out');
    $i = num('i', 1, 9999999, 0); if (!$i) bad('act');
    $e = gr_react($ID, $i, post('v')); $RV = -1;
    $o = array('ok' => true, 'ch' => gr_new($cl, $ID, $RV)); if ($e !== '') $o['err'] = $e;
    out($o);
}
if ($act === 'cheer') {
    if ($r === '') bad('room');
    $to = num('to', 1, GR_SEATS, 0);
    done(room_do($r, function (&$d) use ($ID, $T, $to) {
        $p = $d['p'][$ID];
        if (isset($p['cy']) && $p['cy'] > $T - 5) return 'fast';
        foreach ($d['p'] as $id => $q) if ($q['n'] === $to && $id !== $ID) {
            $d['p'][$id]['h'] = 1 + (isset($q['h']) ? $q['h'] : 0); $d['p'][$ID]['cy'] = $T;
            ev($d, array('k' => 'cheer', 'a' => $p['a'], 'n' => $p['k'], 'cc' => $p['cc'], 'to' => $to, 'id' => $ID));
        }
    }, false));
}
if ($act === 'beat') {
    $rd = post('rd'); $rd = preg_match('/^\d{1,10}\z/', $rd) ? (int)$rd : 0;
    $c = num('c', 0, 999, 0); $w = num('w', 0, 999, 0);
    $f = function (&$d) use ($ID, $rd, $c, $w) {
        if ($rd && $c + $w > 0) room_score($d, $ID, $rd, $c, $w);
    };
    if ($r !== '') { $o = room_do($r, $f); if (!empty($o['ok'])) done($o); }
    // the server chooses: the first room that still has space, so that people meet
    $sum = sum_all(); $skip = $r;
    for ($i = 1; $i <= GR_PUB; $i++) {
        $q = sprintf('p%02d', $i);
        if ($q === $skip || (isset($sum[$q]) && $sum[$q] >= GR_SEATS)) continue;
        $o = room_do($q, $f); if (!empty($o['ok'])) done($o);
    }
    bad('full');
}
bad('act');
