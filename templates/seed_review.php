<?php
// templates/seed_review.php
/** @var array $counts @var array $records */
?>
<section class="card seed-tool">
  <?php require __DIR__ . '/seed_nav.php'; ?>
  <h1><?= e(t('seed.menu.review')) ?></h1>
  <div class="seed-counts">
    <?php foreach (['seed_events' => 'Akce', 'seed_bands' => 'Kapely', 'seed_venues' => 'Místa', 'seed_tours' => 'Turné'] as $key => $label): ?>
      <span><?= e($label) ?>: <strong><?= $counts[$key] === null ? '–' : (int)$counts[$key] ?></strong></span>
    <?php endforeach; ?>
  </div>
  <?php if (!$records): ?>
    <p class="muted">Žádné seed záznamy nečekají na schválení.</p>
  <?php else: ?>
    <div class="tablewrap"><table>
      <thead><tr><th>Typ</th><th>ID</th><th>Název</th><th>Datum akce</th><th>Vloženo</th></tr></thead>
      <tbody><?php foreach ($records as $record): ?>
        <tr>
          <td><?= e((string)$record['kind']) ?></td>
          <td><?= (int)$record['id'] ?></td>
          <td><?= e((string)$record['title']) ?></td>
          <td><?= e((string)($record['item_date'] ?? '–')) ?></td>
          <td><?= e(date('d.m. H:i', (int)$record['created_at'])) ?></td>
        </tr>
      <?php endforeach; ?></tbody>
    </table></div>
  <?php endif; ?>
  <p class="muted">Tato stránka zatím zobrazuje frontu pending záznamů. Schválení a přenos do produkce bude samostatný krok.</p>
</section>
