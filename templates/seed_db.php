<?php
// templates/seed_db.php
/** @var array $tables */
?>
<section class="card seed-tool">
  <?php require __DIR__ . '/seed_nav.php'; ?>
  <h1><?= e(t('seed.menu.db')) ?></h1>
  <div class="tablewrap"><table>
    <thead><tr><th>Tabulka</th><th>Řádků</th><th>Velikost KB</th><th>Poslední zápis</th><th>Update</th></tr></thead>
    <tbody><?php foreach ($tables as $table): ?>
      <tr>
        <td><?= e((string)$table['name']) ?><?= !$table['exists'] ? ' <span class="bad">chybí</span>' : '' ?></td>
        <td><?= $table['exists'] ? (int)$table['rows'] : '–' ?></td>
        <td><?= $table['exists'] ? e((string)$table['kb']) : '–' ?></td>
        <td><?= $table['last_write'] ? e(date('d.m.Y H:i:s', (int)$table['last_write'])) : '–' ?></td>
        <td><?= e((string)($table['updated'] ?? '–')) ?></td>
      </tr>
    <?php endforeach; ?></tbody>
  </table></div>
  <p class="muted">Velikost zahrnuje data i indexy. Poslední zápis vychází z časových sloupců; MySQL UPDATE_TIME může být u InnoDB nedostupný.</p>
</section>
