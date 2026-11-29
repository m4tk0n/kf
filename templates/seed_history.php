<?php
// templates/seed_history.php
declare(strict_types=1);
/** @var array $jobs @var bool $table_exists */
?>
<section class="card seed-tool">
  <?php require __DIR__ . '/seed_nav.php'; ?>
  <h1><?= e(t('menu.seed_history')) ?></h1>
  <?php if (!$table_exists): ?>
    <p class="muted"><?= e(t('seed_history.not_installed')) ?></p>
    <a class="btn" href="<?= e(url('claude/seed/install/')) ?>"><?= e(t('db.installer')) ?></a>
  <?php elseif (!$jobs): ?>
    <p class="muted"><?= e(t('seed_history.empty')) ?></p>
  <?php else: ?>
    <div class="tablewrap">
      <table class="grid">
        <thead><tr>
          <th>ID</th>
          <th><?= e(t('seed_history.band')) ?></th>
          <th><?= e(t('seed_history.period')) ?></th>
          <th><?= e(t('seed_history.status')) ?></th>
          <th><?= e(t('seed_history.progress')) ?></th>
          <th><?= e(t('seed_history.created')) ?></th>
        </tr></thead>
        <tbody>
        <?php foreach ($jobs as $job): ?>
          <tr>
            <td><?= (int)$job['id'] ?></td>
            <td><?= e((string)$job['band_name']) ?><?= !empty($job['country_code']) ? ' <span class="muted">(' . e((string)$job['country_code']) . ')</span>' : '' ?></td>
            <td><?= (int)$job['year_from'] ?>–<?= (int)$job['year_to'] ?></td>
            <td><?= e((string)$job['status']) ?></td>
            <td><?= (int)$job['events_found'] ?> / <?= (int)$job['events_verified'] ?> <span class="muted">· <?= (int)$job['pages_visited'] ?> <?= e(t('seed_history.pages')) ?></span></td>
            <td><?= $job['created_at'] ? e(date('Y-m-d H:i', (int)$job['created_at'])) : '–' ?></td>
          </tr>
          <?php if (!empty($job['error_message'])): ?>
            <tr><td colspan="6"><span class="muted"><?= e((string)$job['error_message']) ?></span></td></tr>
          <?php endif; ?>
        <?php endforeach; ?>
        </tbody>
      </table>
    </div>
  <?php endif; ?>
</section>
