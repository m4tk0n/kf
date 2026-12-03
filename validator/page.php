<?php
// validator/page.php — rendered by the application's guarded seed/validator route.
/** @var array $validator */
$validator = is_array($validator ?? null) ? $validator : [];
$issues = (array)($validator['issues'] ?? []);
$labels = (array)($validator['labels'] ?? []);
$counts = (array)($validator['counts'] ?? []);
$severityLabels = ['critical' => 'Kritická', 'high' => 'Vysoká', 'medium' => 'Střední', 'low' => 'Nízká'];
$severityOrder = ['critical' => 0, 'high' => 1, 'medium' => 2, 'low' => 3];
usort($issues, static fn(array $a, array $b): int => ($severityOrder[$a['severity']] ?? 9) <=> ($severityOrder[$b['severity']] ?? 9));
?>
<section class="card seed-tool validator-tool" data-seed-validator>
  <?php require KF_ROOT . '/templates/seed_nav.php'; ?>
  <div class="validator-head">
    <h1><?= e(t('seed.menu.validator')) ?> <span class="muted">v0.1</span></h1>
    <span class="muted"><?= e((string)($validator['scanned_at'] ?? '')) ?></span>
  </div>
  <div class="validator-summary">
    <span><b><?= (int)($validator['files'] ?? 0) ?></b> souborů</span>
    <span><b><?= (int)($validator['entities']['band'] ?? 0) ?></b> kapel</span>
    <span><b><?= (int)($validator['entities']['venue'] ?? 0) ?></b> míst</span>
    <span><b><?= (int)($validator['entities']['event'] ?? 0) ?></b> akcí</span>
    <span><b><?= count($issues) ?></b> nálezů</span>
  </div>
  <div class="validator-controls">
    <div class="validator-control-head">
      <span>Filtr kontrol</span>
      <span class="validator-actions">
        <button type="button" class="validator-link" data-validator-all>Vše</button>
        <button type="button" class="validator-link" data-validator-none>Nic</button>
      </span>
    </div>
    <div class="validator-checks">
      <?php foreach ($labels as $key => $label): ?>
        <label class="validator-check">
          <input type="checkbox" value="<?= e((string)$key) ?>" checked data-validator-category>
          <span><?= e((string)$label) ?></span>
          <b><?= (int)($counts[$key] ?? 0) ?></b>
        </label>
      <?php endforeach; ?>
    </div>
  </div>
  <div class="validator-results-head">
    <strong>Nálezy <span class="muted" data-validator-visible><?= count($issues) ?></span></strong>
    <input type="search" class="validator-search" placeholder="Hledat v nálezech…" aria-label="Hledat v nálezech" data-validator-search>
  </div>
  <?php if (!$issues): ?>
    <p class="muted">Kontrola neobjevila žádné nálezy.</p>
  <?php else: ?>
    <div class="tablewrap">
      <table class="validator-table">
        <thead><tr><th>Stav</th><th>Kontrola</th><th>Soubor / pole</th><th>Popis</th></tr></thead>
        <tbody>
        <?php foreach ($issues as $issue): ?>
          <tr data-validator-row data-category="<?= e((string)$issue['category']) ?>" data-search="<?= e(mb_strtolower(implode(' ', [$issue['file'], $issue['field'], $issue['message'], $labels[$issue['category']] ?? '']))) ?>">
            <td><span class="validator-severity severity-<?= e((string)$issue['severity']) ?>"><?= e($severityLabels[$issue['severity']] ?? (string)$issue['severity']) ?></span></td>
            <td><?= e($labels[$issue['category']] ?? (string)$issue['category']) ?></td>
            <td><code><?= e((string)$issue['file']) ?></code><?php if ($issue['field'] !== ''): ?><div class="muted"><?= e((string)$issue['field']) ?></div><?php endif; ?></td>
            <td><?= e((string)$issue['message']) ?></td>
          </tr>
        <?php endforeach; ?>
        </tbody>
      </table>
    </div>
    <p class="muted validator-empty" hidden data-validator-empty>Žádný nález neodpovídá výběru.</p>
  <?php endif; ?>
  <p class="muted validator-foot">Zdroj: <?= e((string)($validator['base'] ?? 'data/seed-priprava/json')) ?> · automatická kontrola při otevření · pouze čtení</p>
</section>
