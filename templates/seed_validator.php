<?php
// templates/seed_validator.php
/** @var array $checks */
?>
<section class="card seed-tool">
  <?php require __DIR__ . '/seed_nav.php'; ?>
  <h1><?= e(t('seed.menu.validator')) ?></h1>
  <?php if (!$checks): ?>
    <p class="muted">Není dostupná žádná seed tabulka ke kontrole.</p>
  <?php else: ?>
    <div class="tablewrap"><table>
      <thead><tr><th>Kontrola</th><th>Nálezů</th><th>Stav</th></tr></thead>
      <tbody><?php foreach ($checks as $check): ?>
        <tr>
          <td><?= e((string)$check['name']) ?></td>
          <td><?= (int)$check['count'] ?></td>
          <td class="<?= (int)$check['count'] === 0 ? 'ok' : 'bad' ?>"><?= (int)$check['count'] === 0 ? 'OK' : 'ZKONTROLOVAT' ?></td>
        </tr>
      <?php endforeach; ?></tbody>
    </table></div>
  <?php endif; ?>
  <p class="muted">Validator pouze čte data. Nic neopravuje ani nemaže.</p>
</section>
