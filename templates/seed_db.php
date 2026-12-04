<?php
// templates/seed_db.php
/** @var array $tables @var array $recent */
?>
<section class="card seed-tool">
  <?php require __DIR__ . '/seed_nav.php'; ?>
  <h1><?= e(t('seed.menu.db')) ?></h1>
  <p class="muted">* Prefix tabulek: kf_seed_</p>
  <div class="tablewrap"><table>
    <thead><tr><th>Tabulka</th><th>Řádků</th><th>KB</th><th>Zápis</th><th>Update</th></tr></thead>
    <tbody><?php foreach ($tables as $table): ?>
      <tr>
        <td><?= e(str_starts_with((string)$table['name'], 'kf_seed_') ? substr((string)$table['name'], 8) : (string)$table['name']) ?><?= !$table['exists'] ? ' <span class="bad">chybí</span>' : '' ?></td>
        <td><?= $table['exists'] ? (int)$table['rows'] : '–' ?></td>
        <td><?= $table['exists'] ? e((string)$table['kb']) : '–' ?></td>
        <td><?= $table['last_write'] ? e(date('d.m.Y', (int)$table['last_write'])) . '<br>' . e(date('H:i:s', (int)$table['last_write'])) : '–' ?></td>
        <td><?= e((string)($table['updated'] ?? '–')) ?></td>
      </tr>
    <?php endforeach; ?></tbody>
  </table></div>
  <?php foreach (['seed_events'=>'Poslední nalezené akce','seed_bands'=>'Poslední nalezené kapely','seed_venues'=>'Poslední nalezená místa','seed_sources'=>'Poslední procházené zdroje'] as $suffix=>$heading): ?>
    <?php if (!empty($recent[$suffix])): ?>
      <h2><?= e($heading) ?></h2>
      <div class="tablewrap"><table><thead><tr><th>ID</th><th>Záznam</th><th>Detail</th></tr></thead><tbody>
      <?php foreach ($recent[$suffix] as $item): ?>
        <tr><td><?= (int)$item['id'] ?></td><td><?= e((string)$item['title']) ?></td><td><?= e((string)($item['detail'] ?? '')) ?></td></tr>
      <?php endforeach; ?>
      </tbody></table></div>
    <?php endif; ?>
  <?php endforeach; ?>
  <p class="muted">Velikost zahrnuje data i indexy. Poslední zápis vychází z časových sloupců; MySQL UPDATE_TIME může být u InnoDB nedostupný.</p>
</section>
