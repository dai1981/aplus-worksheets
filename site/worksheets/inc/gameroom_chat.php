<?php
/* Aplus game room: the chat (one chat for all rooms). Used by api/gameroom.php and by inc/gameroom_admin.php.
   No database. Files in inc/live/gameroom/ (closed to browsers):
     chat.json          the newest GR_CHAT messages (what the pages show)
     chatu.json         who wrote when, warnings, stops (forgotten after a day)
     log-YYYYMM.jsonl   everything that was written this month, also what was refused and why; lines are only added
     ban.json           devices that may not take part any more (teacher's page)
   Kept of a person: the hash of the random device key, and for one day a hash of the IP address made with a random
   word that changes every day. The address itself is not kept. For a banned device a second hash of the address is kept for GR_BAN_IP seconds. */
require_once __DIR__ . '/gameroom_ng.php';

const GR_CHAT    = 60;              // messages kept for the pages
const GR_BAN_IP  = 259200;          // three days: a new device key from the same address does not help (a school may share one address, so not for ever)
const GR_LOG_MAX = 30000000;        // bytes of one month's log; after that nothing more is written to it

function gr_dir() { return __DIR__ . '/live/gameroom'; }
/* one file, one lock: read, change, write ($d['_w'] = 1 asks for a write) */
function gr_file($name, $f) {
    $h = @fopen(gr_dir() . '/' . $name . '.json', 'c+');
    if (!$h) return null;
    flock($h, LOCK_EX);
    $d = json_decode((string)stream_get_contents($h), true);
    if (!is_array($d)) $d = array();
    $r = $f($d);
    if (!empty($d['_w'])) {
        unset($d['_w']); $s = json_encode($d);
        if ($s !== false) { rewind($h); fwrite($h, $s); ftruncate($h, strlen($s)); fflush($h); }
    }
    flock($h, LOCK_UN); fclose($h);
    return $r;
}
function gr_read($name) {
    $h = @fopen(gr_dir() . '/' . $name . '.json', 'r'); if (!$h) return array();
    flock($h, LOCK_SH); $d = json_decode((string)stream_get_contents($h), true); flock($h, LOCK_UN); fclose($h);
    return is_array($d) ? $d : array();
}
function gr_log($x) {
    $f = gr_dir() . '/log-' . date('Ym') . '.jsonl';
    if (@filesize($f) > GR_LOG_MAX) return;
    $s = json_encode($x, JSON_UNESCAPED_UNICODE); if ($s !== false) @file_put_contents($f, $s . "\n", FILE_APPEND | LOCK_EX);
}
/* what a page has not seen yet. A message: [number, time, animal, n, country, mine, phrase or -1, text, room, seat, reply] */
function gr_new($cl, $id, $rv = -2) {                        // $rv: the reactions the page knows (-2: a page without reactions)
    $d = gr_read('chat'); if (empty($d['m'])) return array('n' => 0, 'm' => array(), 'x' => array());
    if ($cl > $d['n']) $cl = 0;
    $o = array();
    foreach ($d['m'] as $m) if ($m['i'] > $cl && empty($m['h'])) $o[] = array($m['i'], $m['t'], $m['a'], $m['k'], $m['cc'], $m['id'] === $id ? 1 : 0, $m['x'], $m['m'], $m['r'], $m['s'],
        isset($m['re']) ? array($m['re'][0], $m['re'][1], $m['re'][2], $m['re'][3], $m['re'][4] === $id ? 1 : 0) : 0);
    $a = array('n' => $d['n'], 'm' => array_slice($o, -40), 'x' => isset($d['x']) ? $d['x'] : array(), 'f' => empty($d['fix']) ? 0 : 1);
    $v = isset($d['rv']) ? $d['rv'] : 0;
    if ($rv > -2 && $rv !== $v) {                              // reactions: number of the message => how many of each kind, and mine
        $a['rv'] = $v; $a['rx'] = array();
        foreach ($d['m'] as $m) if (!empty($m['rx']) && empty($m['h'])) { $c = array_count_values($m['rx']); if (isset($m['rx'][$id])) $c['me'] = $m['rx'][$id]; $a['rx'][$m['i']] = $c; }
        $a['rx'] = (object)$a['rx'];
    }
    return $a;
}
/* the ban: a device for ever, its address for GR_BAN_IP seconds. Only this small file is read, and only when it exists */
function gr_addr($salt) { return substr(hash_hmac('sha256', isset($_SERVER['REMOTE_ADDR']) ? $_SERVER['REMOTE_ADDR'] : '', $salt), 0, 20); }
function gr_banned($id) {
    if (!is_file(gr_dir() . '/ban.json')) return false;
    $b = gr_read('ban'); if (isset($b['b'][$id])) return true;
    if (empty($b['ip'])) return false;
    $a = gr_addr($b['salt']); return isset($b['ip'][$a]) && $b['ip'][$a][0] > time();
}
function gr_ban($id, $a, $k) {
    $c = gr_read('chatu'); $ad = isset($c['u'][$id]['ad']) ? $c['u'][$id]['ad'] : '';
    gr_file('ban', function (&$d) use ($id, $a, $k, $ad) {
        if (!isset($d['b'])) $d['b'] = array(); if (!isset($d['ip'])) $d['ip'] = array();
        foreach ($d['ip'] as $x => $v) if ($v[0] < time()) unset($d['ip'][$x]);
        $d['b'][$id] = array('t' => time(), 'a' => $a, 'k' => $k); if ($ad !== '') $d['ip'][$ad] = array(time() + GR_BAN_IP, $id);
        $d['_w'] = 1;
    });
    gr_file('chat', function (&$d) use ($id) {                          // what this device wrote goes away too
        if (!isset($d['m'])) return;
        foreach ($d['m'] as $m) if ($m['id'] === $id) $d['x'][] = $m['i'];
        $d['m'] = array_values(array_filter($d['m'], function ($m) use ($id) { return $m['id'] !== $id; }));
        foreach ($d['m'] as $k => $m) unset($d['m'][$k]['rx'][$id]);
        $d['rv'] = (isset($d['rv']) ? $d['rv'] : 0) + 1; $d['x'] = array_slice(isset($d['x']) ? $d['x'] : array(), -60); $d['_w'] = 1;
    });
}
function gr_unban($id) {
    gr_file('ban', function (&$d) use ($id) {
        unset($d['b'][$id]); foreach (isset($d['ip']) ? $d['ip'] : array() as $x => $v) if ($v[1] === $id) unset($d['ip'][$x]);
        $d['_w'] = 1;
    });
}
function gr_salt() {
    $b = gr_read('ban'); if (!empty($b['salt'])) return $b['salt'];
    return gr_file('ban', function (&$d) { if (empty($d['salt'])) { $d['salt'] = bin2hex(random_bytes(16)); $d['_w'] = 1; } return $d['salt']; });
}
/* write one message. $who = [id, animal, n, country, room, seat]. Answer: '' or the reason why not */
function gr_say($who, $x, $text, $re) {
    $now = time(); $id = $who[0];
    if ($x < 0) { $text = gr_clean($text); if ($text === '') return 'empty'; if (gr_fixed()) return 'off'; } else $text = '';
    $why = ''; $log = true; $ad = gr_addr((string)gr_salt());
    $r = gr_file('chatu', function (&$d) use ($id, $x, $text, $now, $ad, &$why, &$log) {
        if (!isset($d['day']) || $d['day'] !== date('Y-m-d')) { $d['day'] = date('Y-m-d'); $d['salt'] = bin2hex(random_bytes(16)); $d['ip'] = array(); }
        if (!isset($d['u'])) $d['u'] = array();
        foreach ($d['u'] as $k => $u) if ($u['l'] < $now - 86400 && (!isset($u['mu']) || $u['mu'] < $now)) unset($d['u'][$k]);
        $ip = substr(hash('sha256', $d['salt'] . (isset($_SERVER['REMOTE_ADDR']) ? $_SERVER['REMOTE_ADDR'] : '')), 0, 16);
        $u = isset($d['u'][$id]) ? $d['u'][$id] : array('l' => 0, 't' => array(), 'b' => array(), 'x' => array());
        $q = isset($d['ip'][$ip]) ? $d['ip'][$ip] : array('t' => array(), 'b' => array(), 'mu' => 0);
        $u['t'] = array_values(array_filter($u['t'], function ($t) use ($now) { return $t > $now - 600; }));
        $q['t'] = array_values(array_filter($q['t'], function ($t) use ($now) { return $t > $now - 60; }));
        $n30 = count(array_filter($u['t'], function ($t) use ($now) { return $t > $now - 30; }));
        if ((isset($u['mu']) && $u['mu'] > $now) || $q['mu'] > $now) { $log = false; return 'mute'; }
        if ($u['l'] > $now - 3 || $n30 >= 5 || count($u['t']) >= 30 || count($q['t']) >= 60) { $log = false; return 'fast'; }   // a class may share one address
        $u['l'] = $now; $u['ip'] = $ip; $u['ad'] = $ad; $u['t'][] = $now; $q['t'][] = $now;
        if ($x < 0) {
            $short = array(); foreach (array_slice($u['x'], -4) as $o) if ($o[0] > $now - 90 && $o[1] !== '' && mb_strlen($o[1], 'UTF-8') <= 8) $short[] = $o[1];
            $why = gr_check($text, $short);
            $norm = preg_replace('/[^\p{L}\p{N}]+/u', '', gr_plain($text));
            if ($why === '') foreach ($u['x'] as $o) if ($o[0] > $now - 300 && $norm !== '' && $o[2] === md5($norm)) $why = 'dup';
            if ($why === '' && mb_strlen($norm, 'UTF-8') > 8) {              // the same long text from several devices
                $same = 0; foreach ($d['u'] as $k => $o) if ($k !== $id) foreach ($o['x'] as $p) if ($p[0] > $now - 600 && $p[2] === md5($norm)) $same++;
                if ($same >= 2) $why = 'dup';
            }
            $u['x'][] = array($now, $why === '' ? mb_substr($text, 0, 12, 'UTF-8') : '', md5($norm)); $u['x'] = array_slice($u['x'], -6);
            if (in_array($why, array('ng', 'contact', 'private', 'link', 'ad'), true)) {
                $u['b'][] = $now; $q['b'][] = $now;
                $u['b'] = array_values(array_filter($u['b'], function ($t) use ($now) { return $t > $now - 86400; }));
                $q['b'] = array_values(array_filter($q['b'], function ($t) use ($now) { return $t > $now - 3600; }));
                $b10 = count(array_filter($u['b'], function ($t) use ($now) { return $t > $now - 600; }));
                if (count($u['b']) >= 6) $u['mu'] = $now + 86400; elseif ($b10 >= 3) $u['mu'] = $now + 600;       // 3 in 10 minutes: 10 minutes; 6 in a day: one day
                if (count($q['b']) >= 10) $q['mu'] = $now + 1800;                                               // a new device key does not help
            }
        }
        $d['u'][$id] = $u; $d['ip'][$ip] = $q;
        if (count($d['u']) > 3000) $d['u'] = array_slice($d['u'], -3000, null, true);
        if (count($d['ip']) > 3000) $d['ip'] = array_slice($d['ip'], -3000, null, true);
        $d['_w'] = 1;
        return $why;
    });
    if ($r === null) return 'net';
    if ($log) gr_log(array('t' => $now, 'id' => $id, 'a' => $who[1], 'k' => $who[2], 'cc' => $who[3], 'r' => $who[4], 'x' => $x,
        'm' => $r === 'contact' ? preg_replace('/\p{Nd}/u', '*', $text) : $text, 'no' => $r));               // numbers of telephones are not kept
    if ($r !== '') return $r;
    gr_file('chat', function (&$d) use ($who, $x, $text, $re, $now) {
        if (!isset($d['m'])) $d = array('n' => 0, 'm' => array(), 'x' => array());
        $d['n']++;
        $m = array('i' => $d['n'], 't' => $now, 'id' => $who[0], 'a' => $who[1], 'k' => $who[2], 'cc' => $who[3], 'r' => $who[4], 's' => $who[5], 'x' => $x, 'm' => $text);
        if ($re) foreach ($d['m'] as $o) if ($o['i'] === $re) $m['re'] = array($o['a'], $o['k'], $o['x'], mb_substr($o['m'], 0, 24, 'UTF-8'), $o['id']);
        $d['m'][] = $m; if (count($d['m']) > GR_CHAT) $d['m'] = array_slice($d['m'], -GR_CHAT);
        $d['_w'] = 1;
    });
    return '';
}
/* a reaction to somebody else's message: one per device, '' takes it back. Only the letter is kept, so everybody sees it in the own language */
const GR_REACT = 'ghkqnsupw';
function gr_react($id, $i, $v) {
    if ($v !== '' && (strlen($v) !== 1 || strpos(GR_REACT, $v) === false)) return 'net';
    $now = time();
    $r = gr_file('chatu', function (&$d) use ($id, $now) {
        if (!isset($d['day']) || $d['day'] !== date('Y-m-d')) { $d['day'] = date('Y-m-d'); $d['salt'] = bin2hex(random_bytes(16)); $d['ip'] = array(); }
        $ip = substr(hash('sha256', $d['salt'] . (isset($_SERVER['REMOTE_ADDR']) ? $_SERVER['REMOTE_ADDR'] : '')), 0, 16);
        $q = isset($d['ip'][$ip]) ? $d['ip'][$ip] : array('t' => array(), 'b' => array(), 'mu' => 0);
        if (isset($d['u'][$id]['mu']) && $d['u'][$id]['mu'] > $now) return 'mute';
        if (!isset($d['rt'][$id]) || $d['rt'][$id][0] < $now - 60) $d['rt'][$id] = array($now, 0);
        if (!isset($q['rc']) || $q['rc'][0] < $now - 60) $q['rc'] = array($now, 0);
        if ($d['rt'][$id][1] >= 15 || $q['rc'][1] >= 90) return 'fast';                              // in one minute; a class may share one address
        $d['rt'][$id][1]++; $q['rc'][1]++; $d['ip'][$ip] = $q; if (count($d['rt']) > 500) $d['rt'] = array_slice($d['rt'], -500, null, true);
        $d['_w'] = 1; return '';
    });
    if ($r !== '') return $r === null ? 'net' : $r;
    gr_file('chat', function (&$d) use ($id, $i, $v) {
        if (!isset($d['m'])) return;
        foreach ($d['m'] as $k => $m) if ($m['i'] === $i && $m['id'] !== $id && empty($m['h'])) {
            $x = isset($m['rx']) ? $m['rx'] : array();
            if ($v === '') unset($x[$id]); elseif (isset($x[$id]) || count($x) < 300) $x[$id] = $v;
            $d['m'][$k]['rx'] = $x; $d['rv'] = (isset($d['rv']) ? $d['rv'] : 0) + 1; $d['_w'] = 1;
        }
    });
    return '';
}
/* only the ready-made phrases may be sent (a switch of the teacher's page) */
function gr_fixed() { $d = gr_read('chat'); return !empty($d['fix']); }
function gr_fix($on) { gr_file('chat', function (&$d) use ($on) { if (!isset($d['m'])) $d = array('n' => 0, 'm' => array(), 'x' => array()); $d['fix'] = $on ? 1 : 0; $d['_w'] = 1; }); }
/* a player reports a message. Two reports from different devices at different addresses take it away for everybody
   (one person alone cannot silence others); the teacher's page shows every report. Answer: '' or the reason why not */
function gr_report($id, $i) {
    $now = time(); $ip = '';
    $r = gr_file('chatu', function (&$d) use ($id, $now, &$ip) {
        if (!isset($d['day']) || $d['day'] !== date('Y-m-d')) { $d['day'] = date('Y-m-d'); $d['salt'] = bin2hex(random_bytes(16)); $d['ip'] = array(); }
        $ip = substr(hash('sha256', $d['salt'] . (isset($_SERVER['REMOTE_ADDR']) ? $_SERVER['REMOTE_ADDR'] : '')), 0, 16);
        $q = isset($d['ip'][$ip]) ? $d['ip'][$ip] : array('t' => array(), 'b' => array(), 'mu' => 0);
        $q['rp'] = array_values(array_filter(isset($q['rp']) ? $q['rp'] : array(), function ($t) use ($now) { return $t > $now - 3600; }));
        if (count($q['rp']) >= 10) return 'fast';
        $q['rp'][] = $now; $d['ip'][$ip] = $q; $d['_w'] = 1; return '';
    });
    if ($r !== '') return $r === null ? 'net' : $r;
    $log = null;
    gr_file('chat', function (&$d) use ($id, $i, $ip, $now, &$log) {
        if (!isset($d['m'])) return;
        foreach ($d['m'] as $k => $m) if ($m['i'] === $i && $m['id'] !== $id) {
            $rp = isset($m['rp']) ? $m['rp'] : array();
            foreach ($rp as $o) if ($o[0] === $id) return;
            $rp[] = array($id, $ip); $d['m'][$k]['rp'] = array_slice($rp, -8); $d['_w'] = 1;
            $n = count(array_unique(array_column($rp, 1)));
            if ($n >= 2) { $d['m'][$k]['h'] = 1; $d['x'][] = $i; $d['x'] = array_values(array_slice(array_unique($d['x']), -20)); }
            $log = array('t' => $now, 'id' => $m['id'], 'a' => $m['a'], 'k' => $m['k'], 'cc' => $m['cc'], 'r' => $m['r'], 'x' => $m['x'], 'm' => $m['m'], 'no' => $n >= 2 ? 'hid' : 'rep', 'mt' => $m['t']);
        }
    });
    if ($log) gr_log($log);
    return '';
}
/* for the teacher: take a message away, stop or free a device */
function gr_remove($i) {
    gr_file('chat', function (&$d) use ($i) {
        if (!isset($d['m'])) return;
        $d['m'] = array_values(array_filter($d['m'], function ($m) use ($i) { return $m['i'] !== $i; }));
        $d['x'][] = $i; $d['x'] = array_slice($d['x'], -20); $d['_w'] = 1;
    });
}
function gr_mute($id, $sec) {
    gr_file('chatu', function (&$d) use ($id, $sec) {
        if (!isset($d['u'][$id])) $d['u'][$id] = array('l' => time(), 't' => array(), 'b' => array(), 'x' => array());
        $d['u'][$id]['mu'] = $sec ? time() + $sec : 0; if (!$sec) $d['u'][$id]['b'] = array(); $d['_w'] = 1;
        $ip = isset($d['u'][$id]['ip']) ? $d['u'][$id]['ip'] : '';                  // also the address, for a short time: a new device key does not help
        if ($ip !== '' && isset($d['ip'][$ip])) { $d['ip'][$ip]['mu'] = $sec ? time() + 7200 : 0; if (!$sec) $d['ip'][$ip]['b'] = array(); }
    });
}
