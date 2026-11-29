<?php
// templates/seed_log.php
/** @var array $logs @var bool $logs_exists */
?>
<section class="card seed-tool">
  <?php require __DIR__ . '/seed_nav.php'; ?>
  <h1><?= e(t('seed.menu.log')) ?></h1>
  <?php if (!$logs_exists): ?>
    <p class="muted">Tabulka logů zatím není vytvořena. Spusť aktualizaci v instalátoru seed databáze.</p>
    <a href="<?= e(url('claude/seed/install/')) ?>"><?= e(t('seed.menu.install')) ?></a>
  <?php elseif (!$logs): ?>
    <p class="muted">V databázi zatím nejsou žádné záznamy AI workeru.</p>
  <?php else: ?>
    <div class="tablewrap"><table>
      <thead><tr><th>ID</th><th>Čas</th><th>Úroveň</th><th>Zpráva AI workeru</th></tr></thead>
      <tbody><?php foreach ($logs as $log): ?>
        <tr>
          <td><?= (int)$log['id'] ?></td>
          <td><?= e(date('d.m. H:i:s', (int)$log['created_at'])) ?></td>
          <td class="<?= (string)$log['level'] === 'error' ? 'bad' : 'muted' ?>"><?= e((string)$log['level']) ?></td>
          <td><?= nl2br(e((string)$log['message'])) ?></td>
        </tr>
      <?php endforeach; ?></tbody>
    </table></div>
  <?php endif; ?>
</section>
