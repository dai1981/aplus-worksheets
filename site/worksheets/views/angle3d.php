<?php
/* Angles in 3D ($A3 = angle3d($seg[0])) */
$country = get_country($seg[0]);
$subject = $country ? get_subject($seg[0], $seg[1]) : null;
if (!$subject) not_found();
T(array($country['lang']));
$path = angle3d_path($seg[0]);
$ui = $A3['js']['ui'];
$crumbs = array(array(T('worksheets'), ''), array($country['name'], $seg[0] . '/'), array($subject['name'], $seg[0] . '/' . $seg[1] . '/'), array($A3['h1'], $path));
page_head(array('lang' => $country['lang'], 'hreflang' => $country['hreflang'], 'title' => $A3['title'] . ' | ' . SITE_NAME, 'desc' => $A3['desc'], 'canonical' => $path, 'sheet' => true,
                'image' => 'assets/a3/' . $seg[0] . '-og.jpg', 'body_class' => 'ws-page a3-page',
                'head' => '<link rel="stylesheet" href="' . url('assets/angle3d.css') . '?v=' . ANGLE3D_VER . "\">\n"));
site_header($crumbs);
?>
<main class="sn-wrap">
<h1><?= h($A3['h1']) ?></h1>
<p class="a3-lead"><?= h($A3['lead']) ?></p>
<section class="a3" id="a3" aria-label="<?= h($A3['h1']) ?>">
  <div class="a3-g" id="a3g"></div>
  <div class="a3-s" id="a3s"></div>
  <div class="a3-st" id="a3stage"><canvas id="a3cv"></canvas><div id="a3labs" aria-hidden="true"></div>
    <div class="a3-v"><button type="button" id="a3v1"><?= h($ui['tilt']) ?></button><button type="button" id="a3v2"><?= h($ui['top']) ?></button><button type="button" id="a3v3"><?= h($ui['front']) ?></button><button type="button" id="a3full"><?= h($ui['full']) ?></button></div>
    <div class="a3-h" id="a3hint"><?= h($ui['drag']) ?></div>
    <div id="a3load"><?= h($ui['load']) ?> …</div></div>
  <div class="a3-r"><div id="a3big"></div><p id="a3msg" aria-live="polite"></p></div>
  <div id="a3ui"></div>
</section>
<ul class="a3-keys"><?php foreach ($A3['keys'] as $k): ?><li><b><?= h($k[1]) ?></b><span><?= h($k[0]) ?></span></li><?php endforeach; ?></ul>
<nav class="a3-toc" aria-label="<?= h($A3['toc']) ?>"><b><?= h($A3['toc']) ?></b><ul><?php foreach ($A3['sec'] as $s): ?><li><a href="#<?= h($s[0]) ?>"><?= $s[1] ?></a></li><?php endforeach; ?></ul></nav>
<article class="a3-tx">
<?= str_replace('{img}', url('assets/a3/'), $A3['body']) ?>

<h2><?= h($A3['links_h']) ?></h2>
<ul class="a3-links"><?php foreach ($A3['links'] as $l): ?><li><a href="<?= url($seg[0] . '/' . $seg[1] . '/' . $l[1] . '/') ?>"><?= h($l[0]) ?></a></li><?php endforeach; ?></ul>
<h2><?= h($A3['faq_h']) ?></h2>
<?php foreach ($A3['faq'] as $f): ?><details class="hm-faq" open><summary><?= h($f[0]) ?></summary><p><?= h($f[1]) ?></p></details>
<?php endforeach; ?>
</article>
</main>
<script>window.A3=<?= json_encode($A3['js'], JSON_UNESCAPED_UNICODE | JSON_HEX_TAG) ?>;</script>
<script src="<?= url('assets/angle3d.js') ?>?v=<?= ANGLE3D_VER ?>" defer></script>
<?php
$faq = array();
foreach ($A3['faq'] as $f) $faq[] = array('@type' => 'Question', 'name' => $f[0], 'acceptedAnswer' => array('@type' => 'Answer', 'text' => $f[1]));
echo jsonld(array('@context' => 'https://schema.org', '@type' => array('LearningResource', 'WebApplication'), 'name' => $A3['h1'], 'url' => abs_url($path), 'description' => $A3['desc'], 'inLanguage' => $country['lang'],
    'learningResourceType' => 'Simulation', 'interactivityType' => 'active', 'teaches' => $A3['teaches'], 'educationalLevel' => $A3['level'], 'educationalAlignment' => array('@type' => 'AlignmentObject', 'alignmentType' => 'teaches', 'educationalFramework' => subject_standard($country, $seg[1])),
    'applicationCategory' => 'EducationalApplication', 'operatingSystem' => 'Web', 'browserRequirements' => 'WebGL', 'isAccessibleForFree' => true, 'dateModified' => ANGLE3D_UPDATED, 'publisher' => array('@type' => 'Organization', 'name' => SITE_NAME, 'url' => SITE_HOME)));
echo jsonld(array('@context' => 'https://schema.org', '@type' => 'FAQPage', 'mainEntity' => $faq)), breadcrumb_ld($crumbs);
site_footer($country['lang'], false);
?>
</body>
</html>
