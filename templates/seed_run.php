<?php
// templates/seed_run.php
/** @var bool $seed_installed @var int $year_from @var int $year_to */
?>
<section class="card seed-tool seed-run">
  <?php require __DIR__ . '/seed_nav.php'; ?>
  <h1><?= e(t('seed.menu.run')) ?></h1>
  <?php if (!$seed_installed): ?>
    <p class="muted"><?= e(t('seed_history.not_installed')) ?></p>
    <a class="btn" href="<?= e(url('claude/seed/install/')) ?>"><?= e(t('db.installer')) ?></a>
  <?php else: ?>
    <form method="post" action="<?= e(url('seed/run')) ?>" class="stack" data-seed-run-form>
      <?= csrf_field() ?>
      <label><?= e(t('seed.run.kind')) ?>
        <select name="kind">
          <option value="band" selected><?= e(t('seed.run.bands')) ?></option>
          <option value="event" disabled><?= e(t('seed.run.events')) ?> (<?= e(t('seed.run.soon')) ?>)</option>
          <option value="venue" disabled><?= e(t('seed.run.venues')) ?> (<?= e(t('seed.run.soon')) ?>)</option>
          <option value="tour" disabled><?= e(t('seed.run.tours')) ?> (<?= e(t('seed.run.soon')) ?>)</option>
        </select>
      </label>
      <label><?= e(t('seed.run.band')) ?>
        <input type="search" name="band_query" maxlength="120" autocomplete="off" required
          placeholder="<?= e(t('seed.run.band_placeholder')) ?>"
          data-seed-band-input data-suggest-url="<?= e(url('seed/suggest')) ?>">
        <input type="hidden" name="band_id" value="" data-seed-band-id>
        <input type="hidden" name="band_source" value="" data-seed-band-source>
        <div class="autocomplete-list" data-seed-band-results role="listbox" hidden></div>
        <span class="muted" data-seed-band-selected></span>
      </label>
      <div class="seed-years">
        <label><?= e(t('seed.run.year_from')) ?>
          <input type="number" name="year_from" min="1900" max="<?= (int)$year_to ?>" value="<?= (int)$year_from ?>" required>
        </label>
        <label><?= e(t('seed.run.year_to')) ?>
          <input type="number" name="year_to" min="1900" max="<?= (int)$year_to ?>" value="<?= (int)$year_to ?>" required>
        </label>
      </div>
      <p class="muted">Po spuštění se ihned otevře živý log. Výsledky se zapisují pouze do seed databáze.</p>
      <button class="btn" type="submit" data-seed-run-submit disabled><?= e(t('seed.run.submit')) ?></button>
    </form>
  <?php endif; ?>
</section>
<style>
.seed-run .seed-years{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.seed-run [data-seed-band-results]{position:relative;z-index:5;max-height:240px;overflow:auto}
.seed-run .seed-suggest-item{display:flex;width:100%;justify-content:space-between;gap:8px;text-align:left;padding:7px 9px;border:0;border-bottom:1px solid var(--line);background:var(--surface);color:var(--text);cursor:pointer}
.seed-run .seed-suggest-item:hover{background:var(--surface-3)}
.seed-run .seed-suggest-meta{color:var(--muted);white-space:nowrap}
</style>
<script src="<?= e(asset('js/seed-run.js')) ?>" defer></script>
