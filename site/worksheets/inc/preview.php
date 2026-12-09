<?php
/* Preview images for search results, social cards and Pinterest.
   preview.png  1200 x 630   (og:image, sitemap)
   pin.png      1000 x 1500  (Pinterest: tall pictures get more space in the feed)
   /worksheets/{c}/{s}/{g}/{unit}/preview.png   one skill   (also pin.png)
   /worksheets/{c}/{s}/{g}/preview.png          one grade   (also pin.png)
   /worksheets/{c}/{s}/topics/{t}/preview.png   one topic   (also pin.png)
   Drawn with GD on each request (no files are written to the server) and cached by browsers and CDNs. */

function preview_supported() {
    return function_exists('imagecreatetruecolor') && function_exists('imagettftext');
}

/* question / choice HTML -> one line of plain text */
function pv_text($html) {
    $s = preg_replace("/<div class='qfig'>.*?<\\/div>/s", ' ', (string)$html);
    $s = preg_replace('/<svg.*?<\/svg>/s', ' ', $s);
    $s = preg_replace("/<span class='fn'>(.*?)<\\/span><span class='fd'>(.*?)<\\/span>/s", '$1/$2', $s);
    $s = preg_replace_callback('/<sup>(.*?)<\/sup>/s', function ($m) {      // 2<sup>3</sup> -> 2³
        $t = strip_tags($m[1]);
        $map = array('0' => '⁰', '1' => '¹', '2' => '²', '3' => '³', '4' => '⁴', '5' => '⁵', '6' => '⁶',
                     '7' => '⁷', '8' => '⁸', '9' => '⁹', '−' => '⁻', '-' => '⁻', '+' => '⁺', 'n' => 'ⁿ');
        $o = '';
        foreach (preg_split('//u', $t, -1, PREG_SPLIT_NO_EMPTY) as $ch) {
            if (!isset($map[$ch])) return '^' . $t;
            $o .= $map[$ch];
        }
        return $o;
    }, $s);
    $s = preg_replace('/<br\s*\/?>/i', ' ', $s);
    $s = html_entity_decode(strip_tags($s), ENT_QUOTES | ENT_HTML5, 'UTF-8');
    if (!empty($GLOBALS['PV_CJK'])) $s = pv_cjk_safe($s);
    return trim(preg_replace('/[ \t\r\n]+/u', ' ', $s));
}

/* Noto Sans SC/TC/KR have only ¹²³ among the superscript digits: write the others as ^5, and subscripts as plain digits */
function pv_cjk_safe($s) {
    $up = array('⁰' => '0', '¹' => '1', '²' => '2', '³' => '3', '⁴' => '4', '⁵' => '5', '⁶' => '6', '⁷' => '7', '⁸' => '8', '⁹' => '9', '⁻' => '-', '⁺' => '+',
                'ⁿ' => 'n', 'ˣ' => 'x', 'ʳ' => 'r', 'ˢ' => 's', 'ᵇ' => 'b', 'ᵏ' => 'k', 'ᵐ' => 'm', 'ᵘ' => 'u');
    $s = preg_replace_callback('/[⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺ⁿˣʳˢᵇᵏᵐᵘ]+/u', function ($m) use ($up) {
        if (preg_match('/^[¹²³]+$/u', $m[0])) return $m[0];
        return '^' . strtr($m[0], $up);
    }, $s);
    return strtr($s, array('₀' => '0', '₁' => '1', '₂' => '2', '₃' => '3', '₄' => '4', '₅' => '5', '₆' => '6', '₇' => '7', '₈' => '8', '₉' => '9',
                           '₊' => '+', '₋' => '-', 'ₐ' => 'a', 'ₘ' => 'm', 'ₙ' => 'n', 'ₚ' => 'p', 'ᵢ' => 'i', 'ᵣ' => 'r', 'ᵤ' => 'U', '∁' => 'C',
                           'ŷ' => 'y', 'ȳ' => 'y', "\u{0302}" => '', '⁄' => '/', '⅓' => '1/3', '∛' => '3√', '☐' => '□'));
}

/* Thai: GD does not use GSUB/GPOS, so put tone marks above upper vowels and shift marks over ป ฝ ฟ ฬ with the
   private-use glyphs of NotoSansThaiUI (tools/build_thai_font.py) */
function pv_thai($s) {
    $up = '\x{0E31}\x{0E34}-\x{0E37}\x{0E47}\x{0E4D}';
    $v = array(0x0E31 => 0xF715, 0x0E34 => 0xF716, 0x0E35 => 0xF717, 0x0E36 => 0xF718, 0x0E37 => 0xF719, 0x0E47 => 0xF71A, 0x0E4D => 0xF71B);
    $s = preg_replace_callback('/([\x{0E1B}\x{0E1D}\x{0E1F}\x{0E2C}])([' . $up . '])([\x{0E48}-\x{0E4C}]?)/u', function ($m) use ($v) {
        return $m[1] . mb_chr($v[mb_ord($m[2])]) . ($m[3] !== '' ? mb_chr(0xF700 + mb_ord($m[3]) - 0x0E48) : '');
    }, $s);
    $s = preg_replace_callback('/([' . $up . '\x{F715}-\x{F71B}])([\x{0E48}-\x{0E4C}])/u', function ($m) { return $m[1] . mb_chr(0xF700 + mb_ord($m[2]) - 0x0E48); }, $s);
    return preg_replace_callback('/([\x{0E1B}\x{0E1D}\x{0E1F}\x{0E2C}])([\x{0E48}-\x{0E4C}])/u', function ($m) { return $m[1] . mb_chr(0xF710 + mb_ord($m[2]) - 0x0E48); }, $s);
}

function pv_font($w) {
    $d = __DIR__ . '/../assets/fonts/';
    if (!empty($GLOBALS['PV_TH'])) return $d . ($w === 'b' ? 'NotoSansThaiUI-Bold.ttf' : 'NotoSansThaiUI-Regular.ttf');
    if (!empty($GLOBALS['PV_CJK'])) {           // Chinese / Korean pages: Noto Sans TC / KR (subsets made by tools/build_cjk_font.py)
        $f = $GLOBALS['PV_CJK'] === 'kr' ? 'NotoSansKR' : ($GLOBALS['PV_CJK'] === 'sc' ? 'NotoSansSC' : ($GLOBALS['PV_CJK'] === 'jp' ? 'NotoSansJP' : 'NotoSansTC'));
        return $d . $f . ($w === 'b' ? '-Bold.otf' : '-Regular.otf');
    }
    return $d . ($w === 'b' ? 'Inter-Bold.otf' : ($w === 'm' ? 'DejaVuSans.ttf' : 'Inter-Regular.otf'));
}
/* Chinese has no spaces between words: wrap at any character */
function pv_is_cjk($s) {   // Korean has spaces between words: wrap at spaces
    return preg_match('/[\x{AC00}-\x{D7A3}]/u', $s) !== 1 && preg_match('/[\x{3000}-\x{9fff}\x{ff00}-\x{ffef}]/u', $s) === 1;
}
/* Inter has no glyph for a few maths signs: use DejaVu for those lines */
function pv_face($s, $w) {
    if (!empty($GLOBALS['PV_CJK']) || !empty($GLOBALS['PV_TH'])) return pv_font($w);
    return preg_match('/[∛∠∡⊥∥]/u', $s) ? pv_font('m') : pv_font($w);
}
function pv_tt($im, $size, $angle, $x, $y, $col, $font, $s) {
    return imagettftext($im, $size, $angle, $x, $y, $col, $font, !empty($GLOBALS['PV_TH']) ? pv_thai($s) : $s);
}
function pv_width($size, $font, $s) {
    if (!empty($GLOBALS['PV_TH'])) $s = pv_thai($s);
    $b = imagettfbbox($size, 0, $font, $s);
    return $b[2] - $b[0];
}
/* wrap text into lines no wider than $max; the last allowed line ends with … if cut */
function pv_wrap($s, $size, $font, $max, $lines) {
    $cjk = pv_is_cjk($s);
    $sep = $cjk ? '' : ' ';
    $words = $cjk ? preg_split('//u', $s, -1, PREG_SPLIT_NO_EMPTY) : preg_split('/ /u', $s);
    if (!$cjk && !empty($GLOBALS['PV_TH'])) {      // Thai has no spaces inside phrases: split a phrase that is too wide into clusters
        $ws = array();
        foreach ($words as $w) {
            if (pv_width($size, $font, $w) <= $max) { $ws[] = $w; continue; }
            preg_match_all('/\X/u', $w, $cl);
            $cur = '';
            foreach ($cl[0] as $c) {
                if ($cur !== '' && pv_width($size, $font, $cur . $c) > $max) { $ws[] = $cur; $cur = ''; }
                $cur .= $c;
            }
            if ($cur !== '') $ws[] = $cur;
        }
        $words = $ws;
    }
    $out = array(); $cur = '';
    foreach ($words as $w) {
        $try = $cur === '' ? $w : $cur . $sep . $w;
        if (pv_width($size, $font, $try) <= $max || $cur === '') { $cur = $try; continue; }
        $out[] = $cur; $cur = $w;
        if (count($out) === $lines) break;
    }
    if (count($out) < $lines && $cur !== '') { $out[] = $cur; $cur = ''; }
    if ($cur !== '' || count($out) > $lines) {                        // text was cut
        $out = array_slice($out, 0, $lines);
        $last = $out[$lines - 1];
        while ($last !== '' && pv_width($size, $font, $last . '…') > $max) {
            $nl = $cjk ? mb_substr($last, 0, -1, 'UTF-8') : preg_replace('/\s*\S+\s*$/u', '', $last);
            if ($nl === $last) break;
            $last = $nl;
        }
        $out[$lines - 1] = rtrim($last, ' ,;:') . '…';
    }
    return $out;
}
function pv_color($im, $hex) {
    return imagecolorallocate($im, hexdec(substr($hex, 1, 2)), hexdec(substr($hex, 3, 2)), hexdec(substr($hex, 5, 2)));
}
function pv_rrect($im, $x1, $y1, $x2, $y2, $r, $col) {
    imagefilledrectangle($im, $x1 + $r, $y1, $x2 - $r, $y2, $col);
    imagefilledrectangle($im, $x1, $y1 + $r, $x2, $y2 - $r, $col);
    foreach (array(array($x1 + $r, $y1 + $r), array($x2 - $r, $y1 + $r), array($x1 + $r, $y2 - $r), array($x2 - $r, $y2 - $r)) as $c) {
        imagefilledellipse($im, $c[0], $c[1], 2 * $r, 2 * $r, $col);
    }
}
function pv_logo($im, $cx, $cy, $r, $col) {     // the Aplus hexagon cube (thick lines, round corners)
    $t = max(3, (int)round($r / 3.6));
    imagesetthickness($im, $t);
    $p = array();
    for ($i = 0; $i < 6; $i++) {
        $a = deg2rad(-90 + 60 * $i);
        $p[] = array($cx + $r * cos($a), $cy + $r * sin($a));
    }
    for ($i = 0; $i < 6; $i++) {
        $q = $p[($i + 1) % 6];
        imageline($im, (int)$p[$i][0], (int)$p[$i][1], (int)$q[0], (int)$q[1], $col);
    }
    imageline($im, (int)$p[5][0], (int)$p[5][1], $cx, $cy, $col);
    imageline($im, (int)$p[1][0], (int)$p[1][1], $cx, $cy, $col);
    imageline($im, $cx, $cy, $cx, (int)$p[3][1], $col);
    foreach (array_merge($p, array(array($cx, $cy))) as $v) {
        imagefilledellipse($im, (int)round($v[0]), (int)round($v[1]), $t, $t, $col);
    }
    imagesetthickness($im, 1);
}

/* $c: label, title, chips[], paper_title, paper_sub, lines[] (each [text, sub]), mode quiz|list, foot */
function preview_render($c) {
    $W = 1200; $H = 630;
    $im = imagecreatetruecolor($W, $H);
    imagealphablending($im, true);
    $bg = pv_color($im, '#f7f3ea'); $green = pv_color($im, '#006633'); $ink = pv_color($im, '#1f2522');
    $muted = pv_color($im, '#6f675d'); $white = pv_color($im, '#ffffff'); $line = pv_color($im, '#e3dccf');
    $soft = pv_color($im, '#e6f0ea'); $red = pv_color($im, '#c0392b');
    imagefilledrectangle($im, 0, 0, $W, $H, $bg);
    imagefilledrectangle($im, 0, 0, $W, 14, $green);

    // ---- right: a worksheet page
    $px1 = 690; $py1 = 58; $px2 = 1150; $py2 = 650;
    $sh = imagecolorallocatealpha($im, 70, 55, 30, 122);   // soft shadow
    for ($i = 8; $i >= 1; $i--) pv_rrect($im, $px1 + $i, $py1 + 2 + $i, $px2 + $i, $py2 + $i, 12, $sh);
    pv_rrect($im, $px1, $py1, $px2, $py2, 10, $white);
    $x = $px1 + 30; $y = $py1 + 44;
    pv_tt($im, 13, 0, $x, $y, $muted, pv_font('r'), T('pv_name1'));
    $y += 40;
    foreach (pv_wrap($c['paper_title'], 22, pv_font('b'), $px2 - $px1 - 60, 2) as $l) {
        pv_tt($im, 22, 0, $x, $y, $ink, pv_face($l, 'b'), $l); $y += 32;
    }
    pv_tt($im, 13, 0, $x, $y, $green, pv_font('b'), pv_up($c['paper_sub']));
    $y += 16;
    imagesetthickness($im, 2); imageline($im, $x, $y, $px2 - 30, $y, $line); imagesetthickness($im, 1);
    $y += 34;
    $n = 0;
    foreach ($c['lines'] as $ln) {
        if ($y > $py2 - 40) break;
        $n++;
        $txt = $ln[0];
        if ($c['mode'] === 'quiz') {
            pv_tt($im, 15, 0, $x, $y, $green, pv_font('b'), $n . '.');
            $rows = pv_wrap($txt, 15, pv_face($txt, 'r'), $px2 - $x - 60, 2);
            foreach ($rows as $r) { pv_tt($im, 15, 0, $x + 30, $y, $ink, pv_face($r, 'r'), $r); $y += 23; }
            if (!empty($ln[1])) {
                $ch = pv_wrap($ln[1], 13, pv_face($ln[1], 'r'), $px2 - $x - 60, 1);
                pv_tt($im, 13, 0, $x + 30, $y, $muted, pv_face($ch[0], 'r'), $ch[0]); $y += 22;
            }
            $y += 18;
        } else {
            imagerectangle($im, $x, $y - 15, $x + 16, $y + 1, $green);
            $rows = pv_wrap($txt, 16, pv_face($txt, 'b'), $px2 - $x - 70, 1);
            pv_tt($im, 16, 0, $x + 30, $y, $ink, pv_face($rows[0], 'b'), $rows[0]);
            if (!empty($ln[1])) {
                pv_tt($im, 12, 0, $x + 30, $y + 20, $muted, pv_font('r'), $ln[1]); $y += 20;
            }
            $y += 34;
        }
    }

    // ---- left: what this is
    $lx = 64;
    pv_logo($im, $lx + 18, 74, 18, $green);
    pv_tt($im, 22, 0, $lx + 48, 83, $green, pv_font('b'), sprintf(T('pv_brand'), SITE_NAME));
    $y = 150;
    foreach (pv_wrap(pv_up($c['label']), 15, pv_font('b'), 580, 2) as $l) {
        pv_tt($im, 15, 0, $lx, $y, $muted, pv_face($l, 'b'), $l); $y += 24;
    }
    $y += 34;
    $size = 60; $tl = pv_wrap($c['title'], $size, pv_font('b'), 590, 3);
    while ($size > 40 && (count($tl) > 2 || substr(end($tl), -3) === '…')) {
        $size -= 4; $tl = pv_wrap($c['title'], $size, pv_font('b'), 590, 3);
    }
    foreach ($tl as $l) { pv_tt($im, $size, 0, $lx, $y + $size, $ink, pv_face($l, 'b'), $l); $y += (int)($size * 1.22); }
    $y += 36;
    $cx = $lx;
    foreach ($c['chips'] as $chip) {
        $w = pv_width(16, pv_font('b'), $chip) + 34;
        if ($cx + $w > 640) { $cx = $lx; $y += 54; }
        pv_rrect($im, $cx, $y, $cx + $w, $y + 40, 20, $soft);
        pv_tt($im, 16, 0, $cx + 17, $y + 27, $green, pv_font('b'), $chip);
        $cx += $w + 12;
    }
    pv_tt($im, 16, 0, $lx, $H - 48, $muted, pv_font('r'), $c['foot']);
    imagefilledrectangle($im, $lx, $H - 80, $lx + 56, $H - 76, $red);

    header('Content-Type: image/png');
    header('Cache-Control: public, max-age=604800');
    imagepng($im, null, 6);
    imagedestroy($im);
}

/* tall picture for Pinterest: big title on top, a worksheet page below, a clear "free" band at the bottom */
function pin_render($c) {
    $W = 1000; $H = 1500;
    $im = imagecreatetruecolor($W, $H);
    imagealphablending($im, true);
    $bg = pv_color($im, '#f7f3ea'); $green = pv_color($im, '#006633'); $ink = pv_color($im, '#1f2522');
    $muted = pv_color($im, '#6f675d'); $white = pv_color($im, '#ffffff'); $line = pv_color($im, '#e3dccf');
    $soft = pv_color($im, '#e6f0ea');
    imagefilledrectangle($im, 0, 0, $W, $H, $bg);
    imagefilledrectangle($im, 0, 0, $W, 16, $green);

    $lx = 70;
    pv_logo($im, $lx + 20, 86, 20, $green);
    pv_tt($im, 26, 0, $lx + 54, 96, $green, pv_font('b'), sprintf(T('pv_brand'), SITE_NAME));
    $y = 178;
    foreach (pv_wrap(pv_up($c['label']), 20, pv_font('b'), $W - 2 * $lx, 2) as $l) {
        pv_tt($im, 20, 0, $lx, $y, $muted, pv_face($l, 'b'), $l); $y += 30;
    }
    $y += 20;
    $size = 88; $tl = pv_wrap($c['title'], $size, pv_font('b'), $W - 2 * $lx, 3);
    while ($size > 52 && (count($tl) > 2 || substr(end($tl), -3) === '…')) {
        $size -= 6; $tl = pv_wrap($c['title'], $size, pv_font('b'), $W - 2 * $lx, 3);
    }
    foreach ($tl as $l) { pv_tt($im, $size, 0, $lx, $y + $size, $ink, pv_face($l, 'b'), $l); $y += (int)($size * 1.2); }
    $y += 34;
    $cx = $lx;
    foreach ($c['chips'] as $chip) {
        $w = pv_width(22, pv_font('b'), $chip) + 44;
        if ($cx + $w > $W - $lx) { $cx = $lx; $y += 66; }
        pv_rrect($im, $cx, $y, $cx + $w, $y + 52, 26, $soft);
        pv_tt($im, 22, 0, $cx + 22, $y + 35, $green, pv_font('b'), $chip);
        $cx += $w + 14;
    }
    $y += 92;

    // a worksheet page
    $px1 = $lx; $py1 = $y; $px2 = $W - $lx; $py2 = $H - 190;
    $sh = imagecolorallocatealpha($im, 70, 55, 30, 122);
    for ($i = 10; $i >= 1; $i--) pv_rrect($im, $px1 + $i, $py1 + 2 + $i, $px2 + $i, $py2 + $i, 14, $sh);
    pv_rrect($im, $px1, $py1, $px2, $py2, 12, $white);
    $x = $px1 + 40; $yy = $py1 + 52;
    pv_tt($im, 17, 0, $x, $yy, $muted, pv_font('r'), T('pv_name2'));
    $yy += 30;
    imagesetthickness($im, 2); imageline($im, $x, $yy, $px2 - 40, $yy, $line); imagesetthickness($im, 1);
    $yy += 52;
    $n = 0;
    foreach ($c['lines'] as $ln) {
        $txt = $ln[0];
        if ($c['mode'] === 'quiz') {
            $rows = pv_wrap($txt, 22, pv_face($txt, 'r'), $px2 - $x - 80, 2);
            $need = count($rows) * 32 + (!empty($ln[1]) ? 34 : 0) + 30;
            if ($yy + $need > $py2 - 20) break;
            $n++;
            pv_tt($im, 22, 0, $x, $yy, $green, pv_font('b'), $n . '.');
            foreach ($rows as $r) { pv_tt($im, 22, 0, $x + 42, $yy, $ink, pv_face($r, 'r'), $r); $yy += 32; }
            if (!empty($ln[1])) {
                $ch = pv_wrap($ln[1], 18, pv_face($ln[1], 'r'), $px2 - $x - 80, 1);
                pv_tt($im, 18, 0, $x + 42, $yy, $muted, pv_face($ch[0], 'r'), $ch[0]); $yy += 34;
            }
            $yy += 30;
        } else {
            if ($yy > $py2 - 50) break;
            imagerectangle($im, $x, $yy - 20, $x + 22, $yy + 2, $green);
            $rows = pv_wrap($txt, 24, pv_face($txt, 'b'), $px2 - $x - 90, 1);
            pv_tt($im, 24, 0, $x + 40, $yy, $ink, pv_face($rows[0], 'b'), $rows[0]);
            $yy += 54;
        }
    }

    // bottom band
    pv_rrect($im, $lx, $H - 150, $W - $lx, $H - 60, 45, $green);
    $cta = $c['cta'];
    $fs = 30;
    while ($fs > 20 && pv_width($fs, pv_font('b'), $cta) > $W - 2 * $lx - 60) $fs -= 2;
    pv_tt($im, $fs, 0, (int)(($W - pv_width($fs, pv_font('b'), $cta)) / 2), $H - 93, $white, pv_font('b'), $cta);
    $ft = 'apu2.com/worksheets';
    pv_tt($im, 18, 0, (int)(($W - pv_width(18, pv_font('r'), $ft)) / 2), $H - 22, $muted, pv_font('r'), $ft);

    header('Content-Type: image/png');
    header('Cache-Control: public, max-age=604800');
    imagepng($im, null, 6);
    imagedestroy($im);
}

/* draw the picture of the kind that was asked for */
function pv_out($kind, $c) {
    if ($kind === 'pin') {
        if (!isset($c['cta'])) $c['cta'] = T('pv_cta_unit');
        pin_render($c);
    } else {
        preview_render($c);
    }
}

/* the ETag only changes when the data behind the picture changes */
function preview_cache_check($tag) {
    global $PV_KIND;
    $etag = '"pv-' . md5($tag . '|v3|' . $PV_KIND) . '"';
    header('ETag: ' . $etag);
    if (isset($_SERVER['HTTP_IF_NONE_MATCH']) && trim($_SERVER['HTTP_IF_NONE_MATCH']) === $etag) {
        http_response_code(304);
        exit;
    }
}

/* upper case that keeps accents (É, Ü) */
function pv_up($s) {
    if (!empty($GLOBALS['PV_TR'])) $s = strtr($s, array('i' => 'İ', 'ı' => 'I'));   // Turkish dotted / dotless i
    return function_exists('mb_strtoupper') ? mb_strtoupper($s, 'UTF-8') : strtoupper($s);
}

function preview_route($seg, $kind = 'preview') {
    global $PV_KIND;
    $PV_KIND = $kind;
    if (!preview_supported()) { http_response_code(404); exit; }
    $country = get_country($seg[0]);
    $subject = $country ? get_subject($seg[0], $seg[1]) : null;
    if (!$subject) { http_response_code(404); exit; }
    T(array($country['lang']));
    $country['standard'] = subject_standard($country, $seg[1]);
    $GLOBALS['PV_TR'] = $country['lang'] === 'tr';
    $GLOBALS['PV_TH'] = $country['lang'] === 'th';
    $GLOBALS['PV_CJK'] = $country['lang'] === 'zh-CN' ? 'sc' : (strpos($country['lang'], 'zh') === 0 ? 'tc' : ($country['lang'] === 'ko' ? 'kr' : ($country['lang'] === 'ja' ? 'jp' : '')));
    $paper = strtoupper($country['paper']);
    $foot = T('pv_foot');

    if (count($seg) === 4 && $seg[2] === 'topics') {                  // topic
        require_once __DIR__ . '/topics.php';
        $all = topics_for($seg[0], $seg[1]);
        $defs = topic_defs($seg[0], $seg[1]);
        if (!isset($all[$seg[3]])) { http_response_code(404); exit; }
        $units = $all[$seg[3]];
        preview_cache_check(json_encode(array_map(function ($u) { return $u['slug'] . $u['updated']; }, $units)));
        $name = topic_name($defs[$seg[3]], $seg[0]);
        $lines = array();
        foreach ($units as $u) $lines[] = array($u['short_title'], $u['grade_name']);
        pv_out($kind, array(
            'cta' => sprintf(T('pv_cta_topic'), count($units)),
            'label' => topic_range($units) . ' · ' . $country['standard'],
            'title' => sprintf(T('topic_h1'), $name),
            'chips' => array(sprintf(T('pv_skills'), count($units)), T('pv_lessons'), T('pv_keys')),
            'paper_title' => $name, 'paper_sub' => $subject['name'] . ' · ' . $country['name'],
            'lines' => $lines, 'mode' => 'list', 'foot' => $foot));
        exit;
    }

    $grade = get_grade($seg[0], $seg[1], $seg[2]);
    if (!$grade) { http_response_code(404); exit; }
    $country['standard'] = grade_standard($country, $grade);

    if (count($seg) === 3) {                                           // grade
        $units = list_units($seg[0], $seg[1], $seg[2]);
        if (!$units) { http_response_code(404); exit; }
        preview_cache_check(json_encode($units));
        $lines = array();
        foreach ($units as $u) $lines[] = array($u['short_title'], '');
        pv_out($kind, array(
            'cta' => sprintf(T('pv_cta_grade'), count($units)),
            'label' => $country['standard'] . ' · ' . $country['name'],
            'title' => gws($grade['name'], $subject['name']),
            'chips' => array(sprintf(T('pv_skills'), count($units)), T('pv_100each'), T('pv_keys')),
            'paper_title' => gs($grade['name'], $subject['name']), 'paper_sub' => sprintf(T('pv_skills'), count($units)),
            'lines' => $lines, 'mode' => 'list', 'foot' => $foot));
        exit;
    }

    $u = get_unit($seg[0], $seg[1], $seg[2], $seg[3]);                // one skill
    if (!$u) { http_response_code(404); exit; }
    preview_cache_check($u['updated'] . $u['title'] . $u['short_title']);
    $sets = json_decode($u['sets_json'], true);
    $lines = array();
    foreach (array_slice($sets, 1) as $set) {                          // practice sets, not the warm-up
        foreach ($set['items'] as $it) {
            $q = pv_text($it['q']);
            if ($q === '' || mb_strlen($q) > 120) continue;
            $ch = array();
            foreach ($it['c'] as $k => $cc) $ch[] = ($k + 1) . ') ' . pv_text($cc);
            $lines[] = array($q, implode('   ', $ch));
            if (count($lines) >= ($kind === 'pin' ? 10 : 6)) break 2;
        }
    }
    pv_out($kind, array(
        'label' => gs($grade['name'], $subject['name'])
                   . ($u['standard_code'] ? ' · ' . preg_replace('/^' . preg_quote($grade['name'], '/') . '\s*[:·]\s*/u', '', $u['standard_code']) : ''),
        'title' => $u['short_title'],
        'chips' => array(T('pv_lesson'), T('pv_100'), sprintf(T('pv_print'), $paper === 'LETTER' ? ($country['lang'] === 'es-MX' ? 'carta' : 'Letter') : $paper), T('pv_key')),
        'paper_title' => $u['short_title'], 'paper_sub' => sprintf(T('pv_practice'), $grade['name']),
        'lines' => $lines, 'mode' => 'quiz', 'foot' => $foot));
    exit;
}
