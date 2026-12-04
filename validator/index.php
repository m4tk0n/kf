<?php
declare(strict_types=1);

// Přímá adresa /validator/ používá stejné přihlášení a stejné rozložení jako route aplikace.
require_once dirname(__DIR__) . '/bootstrap.php';
send_security_headers(true);
route_validator();
