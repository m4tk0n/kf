<?php
// templates/seed_log.php
/** @var array|null $job @var array $logs @var bool $logs_exists @var int $job_id */
?>
<section class="card seed-tool seed-live-log" data-seed-live-log
  data-endpoint="<?= e(url('seed/process')) ?>" data-job-id="<?= (int)$job_id ?>">
  <?php require __DIR__ . '/seed_nav.php'; ?>
  <h1><?= e(t('seed.menu.log')) ?></h1>
  <?php if (!$logs_exists): ?>
    <p class="muted">Chybí tabulka logů nebo migrace samostatného seed procesu. Spusť aktualizaci v instalátoru.</p>
    <a href="<?= e(url('claude/seed/install/')) ?>"><?= e(t('seed.menu.install')) ?></a>
  <?php elseif (!$job): ?>
    <p class="muted">Zatím nebylo spuštěno žádné procházení.</p>
    <a href="<?= e(url('seed/run')) ?>">Spustit procházení</a>
  <?php else: ?>
    <h2><?= e((string)$job['band_name']) ?> · <?= (int)$job['year_from'] ?>–<?= (int)$job['year_to'] ?></h2>
    <p class="muted">Úloha #<?= (int)$job['id'] ?><?= !empty($job['country_code']) ? ' · ' . e((string)$job['country_code']) : '' ?></p>
    <p class="seed-live-status" data-seed-live-status data-state="<?= e((string)$job['status']) ?>"><?= e((string)$job['status']) ?></p>
    <p class="muted" data-seed-live-stats>Hledání <?= (int)$job['search_iterations'] ?> · stránky <?= (int)$job['pages_visited'] ?> · akce <?= (int)$job['events_found'] ?></p>
    <h2>Průběh hledání a procházení</h2>
    <div class="seed-live-entries" data-seed-live-entries aria-live="polite">
      <?php foreach ($logs as $log): ?>
        <div class="seed-live-line seed-live-<?= e((string)$log['level']) ?>">
          <time><?= e(date('H:i:s', (int)$log['created_at'])) ?></time>
          <span><?= e(preg_replace('/^\[JOB #\d+\]\s*/', '', (string)$log['message'])) ?></span>
        </div>
      <?php endforeach; ?>
    </div>
    <?php if (!empty($job['error_message'])): ?><p class="bad"><?= e((string)$job['error_message']) ?></p><?php endif; ?>
    <?php if ((string)$job['status'] === 'error'): ?>
      <form method="post" action="<?= e(url('seed/retry')) ?>" class="seed-retry-form">
        <?= csrf_field() ?>
        <input type="hidden" name="id" value="<?= (int)$job['id'] ?>">
        <button class="btn" type="submit">Znovu spustit se zachováním dosavadního výzkumu</button>
      </form>
    <?php endif; ?>
    <p><a href="<?= e(url('seed/db')) ?>">Zobrazit zapsaná data v seed DB</a> · <a href="<?= e(url('seed/history')) ?>">Historie úloh</a></p>
    <?php if (in_array((string)$job['status'], ['queued', 'running'], true)): ?>
      <form method="post" action="<?= e(url('seed/stop')) ?>" class="seed-stop-form" data-seed-stop-form>
        <?= csrf_field() ?>
        <input type="hidden" name="id" value="<?= (int)$job['id'] ?>">
        <button class="btn seed-stop-button" type="submit">Ukončit běh</button>
      </form>
    <?php endif; ?>
  <?php endif; ?>
</section>
<style>
.seed-live-status{font-weight:700}
.seed-live-status[data-state="completed"],.seed-live-success{color:#53d99a}
.seed-live-status[data-state="error"],.seed-live-error{color:#ff795d}
.seed-live-entries{max-height:55vh;overflow:auto;border:1px solid var(--line);border-radius:6px;padding:5px}
.seed-live-line{display:grid;grid-template-columns:58px minmax(0,1fr);gap:7px;padding:3px 1px;border-bottom:1px solid var(--line)}
.seed-live-line time{color:var(--muted)}
.seed-live-warning{color:#d6a64b}
.seed-stop-form{display:flex;justify-content:flex-end;margin-top:18px;padding-top:12px;border-top:1px solid var(--line)}
.seed-stop-button{background:#9b382e;color:#fff;border-color:#9b382e}
.seed-stop-button:disabled{opacity:.65;cursor:wait}
</style>
<script src="<?= e(asset('js/seed-log.js')) ?>" defer></script>

<!-- Seed run stop control is intentionally placed at the bottom of the live log. -->
