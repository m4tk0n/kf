<?php
// Soukromá navigace seed nástrojů; všechny stránky používají kompaktní typografii.
$seedActive = (string)($section ?? 'seed/history');
$seedLinks = [
    'seed/history' => t('menu.seed_history'),
    'seed/run' => t('seed.menu.run'),
    'seed/log' => t('seed.menu.log'),
    'seed/review' => t('seed.menu.review'),
    // The validator is part of the private seed-tool navigation.
    'seed/validator' => t('seed.menu.validator'),
    'seed/db' => t('seed.menu.db'),
];
?>
<style>
.seed-tool,.seed-tool *{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace!important;font-size:11px!important;line-height:1.45}
.seed-tool{overflow-wrap:anywhere}
.seed-tool h1{line-height:1.45;margin:0 0 7px}
.seed-tool h2{margin:9px 0 4px}
.seed-tool p{margin:4px 0}
.seed-tool .seed-nav{display:flex;flex-wrap:wrap;gap:4px;margin:0 0 9px}
.seed-tool .seed-nav a{display:inline-flex;align-items:center;min-height:22px;padding:2px 6px;border:1px solid var(--line);border-radius:5px;background:var(--surface);color:var(--muted)}
.seed-tool .seed-nav a.active{background:var(--surface-3);border-color:var(--concert);color:var(--text)}
.seed-tool .tablewrap{overflow-x:auto}
.seed-tool table{width:100%;border-collapse:collapse;line-height:1.45}
.seed-tool th,.seed-tool td{padding:3px 4px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}
.seed-tool th{color:var(--muted);font-weight:600;white-space:nowrap}
.seed-tool .muted{color:var(--muted)}
.seed-tool .ok{color:#53d99a}
.seed-tool .bad{color:#ff795d}
.seed-tool .seed-counts{display:flex;flex-wrap:wrap;gap:5px;margin:5px 0}
.seed-tool .seed-counts span{padding:3px 5px;border:1px solid var(--line);border-radius:5px}
.seed-tool code{font-size:11px}
</style>
<nav class="seed-nav" aria-label="Seed nástroje">
<?php foreach ($seedLinks as $href => $label): ?>
  <a class="<?= $seedActive === $href ? 'active' : '' ?>" href="<?= e(url($href)) ?>"><?= e($label) ?></a>
<?php endforeach; ?>
<a href="<?= e(url('claude/seed/install/')) ?>"><?= e(t('seed.menu.install')) ?></a>
<a class="<?= $seedActive === 'seed/test' ? 'active' : '' ?>" href="<?= e(url('seed/test')) ?>"><?= e(t('seed.menu.test')) ?></a>
</nav>
