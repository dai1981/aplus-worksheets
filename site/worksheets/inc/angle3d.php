<?php
/* Angles in 3D: /worksheets/{country}/{math}/{slug}/ (us/math/angles-3d/, uk/maths/angles-3d/, de/mathe/winkel-3d/ …).
   Words, scenes and links: inc/angle3d/{country}.json, made by tools/angle3d/build.py. Page: views/angle3d.php, 3D: assets/angle3d.js.
   A country without a JSON file has no page and no links. */
define('ANGLE3D_VER', '20261224b');        // ?v= of angle3d.js / angle3d.css: change it when they change
define('ANGLE3D_UPDATED', '2026-12-24');   // lastmod in the sitemap

function angle3d($cc) {
    static $C = array();
    if (!isset($C[$cc])) {
        $f = __DIR__ . '/angle3d/' . $cc . '.json';
        $C[$cc] = preg_match('/^[a-z-]{2,6}$/', $cc) && is_file($f) ? json_decode((string)file_get_contents($f), true) : null;
    }
    return $C[$cc];
}
function angle3d_path($cc) { $a = angle3d($cc); return $a ? $cc . '/' . $a['subject'] . '/' . $a['slug'] . '/' : null; }

/* The orange card. $grade and $unit null = the math index; $unit null = a grade page. '' when there is nothing to show. */
function angle3d_card($cc, $subject, $grade = null, $unit = null) {
    $a = angle3d($cc);
    if (!$a || $a['subject'] !== $subject) return '';
    $scene = '';
    if ($unit !== null) { $k = $grade . '/' . $unit; if (!isset($a['units'][$k])) return ''; $scene = $a['units'][$k]; }
    elseif ($grade !== null) { if (!isset($a['grades'][$grade])) return ''; $scene = $a['grades'][$grade]; }
    $t = $unit !== null ? $a['card'] : $a['card_index'];
    $css = 'display:flex;align-items:center;gap:14px;border:3px solid #f08a24;border-radius:14px;background:#fffaf2;padding:12px 16px;margin:18px 0 22px;color:#4d443b;text-decoration:none;line-height:1.45';
    return '<a class="a3-card" style="' . $css . '" href="' . url(angle3d_path($cc)) . ($scene !== '' ? '#3d-' . h($scene) : '') . '">'
         . '<svg viewBox="0 0 64 52" width="60" height="49" aria-hidden="true" style="flex:none"><path d="M8 44L27 44A19 19 0 0 0 17.5 27.5Z" fill="#e4573d"/><path d="M58 44H8L37 6" fill="none" stroke="#b97a34" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="37" cy="7" r="6.5" fill="#f08a24"/></svg>'
         . '<span><b style="display:block;font-size:18px;color:#8a4500">' . h($t[0]) . '</b><span style="font-size:14.5px">' . h($t[1]) . '</span></span></a>' . "\n";
}
