<?php
// validator/page.php — standalone read-only seed catalog overview.
$validator = is_array($validator ?? null) ? $validator : [];
$issues = (array)($validator['issues'] ?? []);
$overview = (array)($validator['overview'] ?? []);
$entities = (array)($validator['entities'] ?? []);
$typeLabels = ['band' => 'Kapely', 'event' => 'Akce', 'venue' => 'Místa'];
$severityLabels = ['critical' => 'Kritická', 'high' => 'Vysoká', 'medium' => 'Střední', 'low' => 'Nízká'];
$severityOrder = ['critical' => 0, 'high' => 1, 'medium' => 2, 'low' => 3];
usort($issues, static fn(array $a, array $b): int => ($severityOrder[$a['severity']] ?? 9) <=> ($severityOrder[$b['severity']] ?? 9));
?>
<section class="validator-tool" data-seed-validator>
  <div class="validator-head">
    <div><a class="validator-back" href="<?= e(url('')) ?>">← Zpět</a><h1><?= e(t('seed.menu.validator')) ?></h1></div>
    <span class="muted"><?= e((string)($validator['scanned_at'] ?? '')) ?></span>
  </div>

  <div class="validator-type-select" aria-label="Zobrazit v přehledu">
    <span class="validator-type-title">Zobrazit v přehledu</span>
    <?php foreach (['band' => 'Kapely', 'event' => 'Akce', 'venue' => 'Místa'] as $type => $label): ?>
      <label class="validator-type-check">
        <input type="checkbox" value="<?= e($type) ?>" checked data-validator-type>
        <span><?= e($label) ?></span>
        <b><?= (int)($entities[$type] ?? 0) ?></b>
      </label>
    <?php endforeach; ?>
  </div>

  <div class="validator-overview-head">
    <strong>Přehled záznamů</strong>
    <span class="muted"><b data-validator-visible><?= count($overview) ?></b> / <?= count($overview) ?></span>
  </div>

  <?php if (!$overview): ?>
    <p class="validator-empty-state">V katalogu zatím nejsou žádné záznamy. Ukázkové soubory se zde nezobrazují.</p>
  <?php else: ?>
    <div class="validator-overview-list" data-validator-list>
      <?php foreach ($overview as $item): ?>
        <?php $type = (string)($item['type'] ?? ''); ?>
        <article class="validator-record" data-validator-record data-type="<?= e($type) ?>">
          <div class="validator-record-main">
            <span class="validator-record-type"><?= e($typeLabels[$type] ?? $type) ?></span>
            <strong><?= e((string)($item['name'] ?? '(bez názvu)')) ?></strong>
            <span class="validator-record-id">#<?= e((string)($item['id'] ?? '')) ?></span>
          </div>
          <div class="validator-record-meta">
            <?php if (!empty($item['date'])): ?><span><?= e((string)$item['date']) ?></span><?php endif; ?>
            <?php if (!empty($item['city'])): ?><span><?= e((string)$item['city']) ?></span><?php endif; ?>
            <code><?= e((string)($item['file'] ?? '')) ?></code>
          </div>
        </article>
      <?php endforeach; ?>
    </div>
    <p class="validator-empty-state" hidden data-validator-empty>Pro zvolený typ nejsou žádné záznamy.</p>
  <?php endif; ?>

  <details class="validator-issues">
    <summary>Kontrolní nálezy <span><?= count($issues) ?></span></summary>
    <?php if (!$issues): ?>
      <p class="muted">Kontrola neobjevila žádné nálezy.</p>
    <?php else: ?>
      <ul class="validator-issue-list">
        <?php foreach ($issues as $issue): ?>
          <li>
            <span class="validator-severity severity-<?= e((string)($issue['severity'] ?? 'low')) ?>"><?= e($severityLabels[$issue['severity']] ?? (string)$issue['severity']) ?></span>
            <strong><?= e((string)($issue['message'] ?? '')) ?></strong>
            <small><code><?= e((string)($issue['file'] ?? '')) ?></code><?php if (!empty($issue['field'])): ?> · <?= e((string)$issue['field']) ?><?php endif; ?></small>
          </li>
        <?php endforeach; ?>
      </ul>
    <?php endif; ?>
  </details>
  <p class="muted validator-foot">Zdroj: <?= e((string)($validator['base'] ?? 'data/seed-priprava/json')) ?> · automatická kontrola při otevření · pouze čtení</p>
</section>
