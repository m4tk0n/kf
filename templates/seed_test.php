<?php
// Samostatné testování vyhledávání na vybraném zdroji.
?>
<section class="card seed-tool seed-test">
  <?php require __DIR__ . '/seed_nav.php'; ?>
  <form class="seed-test-form" id="seed-test-form" method="post" action="<?= e(url('seed/test/query')) ?>">
    <?= csrf_field() ?>
    <div class="seed-test-query-row">
      <input type="url" name="url" maxlength="2048" placeholder="Přímá URL, např. https://example.com" autocomplete="url">
      <span class="muted">Vyplněná URL má přednost před vyhledávacím dotazem.</span>
    </div>
    <fieldset class="seed-test-sources">
      <legend>Kam hledat</legend>
      <label><input type="radio" name="source" value="google" checked> Google</label>
      <label><input type="radio" name="source" value="bing"> Bing</label>
      <label><input type="radio" name="source" value="wiki"> Wiki</label>
      <label><input type="radio" name="source" value="bandzone"> Bandzone</label>
      <label><input type="radio" name="source" value="punkhudba"> hudbapunk.wz.cz</label>
      <label><input type="radio" name="source" value="festivaly"> festivaly.eu</label>
    </fieldset>
    <div class="seed-test-query-row">
      <input type="search" name="query" id="seed-test-query" maxlength="250" placeholder="Co chceš hledat?" autocomplete="off" required>
      <button class="btn" type="submit" id="seed-test-submit">Odeslat dotaz</button>
    </div>
  </form>
  <textarea class="seed-test-output" id="seed-test-output" readonly aria-label="Výsledek vyhledávání" placeholder="Výsledek vyhledávání se zobrazí zde."></textarea>
  <div class="seed-test-bottom">
    <span id="seed-test-status" role="status" aria-live="polite"></span>
    <div class="inline"><button class="btn" type="button" id="seed-test-copy">Kopírovat</button><button class="btn" type="button" id="seed-test-stop" disabled>Ukončit běh</button></div>
  </div>
</section>
