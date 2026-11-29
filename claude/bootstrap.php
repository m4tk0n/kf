<?php
// claude/bootstrap.php
declare(strict_types=1);

/*
 * Samostatný vstup projektu /claude/, který sdílí základní konfiguraci K&F.
 * KF_ROOT, .env, config.php, databáze a společné moduly jsou v nadřazeném /_kf/.
 * Vlastní AI import zůstává odděleně v /_kf/claude/src/.
 */

$kfRoot = dirname(__DIR__);
require_once $kfRoot . '/bootstrap.php';

// AI moduly nejsou součástí hlavního bootstrapu K&F.
require_once __DIR__ . '/src/ai_import.php';
require_once __DIR__ . '/src/api_ai.php';
require_once __DIR__ . '/src/api_seed.php';

unset($kfRoot);
