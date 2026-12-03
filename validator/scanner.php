<?php
// validator/scanner.php — read-only validation of the seed-preparation JSON tree.
declare(strict_types=1);

function kfv_add(array &$issues, string $category, string $severity, string $file, string $field, string $message): void
{
    $issues[] = [
        'category' => $category,
        'severity' => $severity,
        'file' => $file,
        'field' => $field,
        'message' => $message,
    ];
}

function kfv_empty(mixed $value): bool
{
    return $value === null || $value === '' || $value === [];
}

function kfv_date_valid(mixed $value): bool
{
    if (!is_string($value)) return false;
    if (preg_match('/^xxxx-xx-xx$/i', $value)) return true;
    if (preg_match('/^\d{4}-xx-xx$/i', $value)) return true;
    if (preg_match('/^(\d{4})-(\d{2})-xx$/i', $value, $m)) {
        return (int)$m[2] >= 1 && (int)$m[2] <= 12;
    }
    if (!preg_match('/^\d{4}-\d{2}-\d{2}$/', $value)) return false;
    [$y, $m, $d] = array_map('intval', explode('-', $value));
    return checkdate($m, $d, $y);
}

function kfv_scan(): array
{
    $base = KF_ROOT . '/data/seed-priprava/json';
    $realBase = realpath($base);
    $issues = [];
    $entities = ['band' => [], 'venue' => [], 'event' => []];
    $records = [];
    $indexFiles = [];
    $sourceFiles = [];
    $filesChecked = 0;

    if ($realBase === false || !is_dir($realBase)) {
        kfv_add($issues, 'structure', 'critical', 'data/seed-priprava/json', '', 'Adresář přípravného JSON katalogu nebyl nalezen.');
        return ['issues' => $issues, 'files' => 0, 'entities' => ['band' => 0, 'venue' => 0, 'event' => 0], 'base' => 'data/seed-priprava/json'];
    }

    $iterator = new RecursiveIteratorIterator(
        new RecursiveDirectoryIterator($realBase, FilesystemIterator::SKIP_DOTS)
    );

    foreach ($iterator as $item) {
        if (!$item->isFile() || strtolower($item->getExtension()) !== 'json') continue;
        $absolute = $item->getPathname();
        $relative = str_replace(DIRECTORY_SEPARATOR, '/', substr($absolute, strlen($realBase) + 1));
        if (str_starts_with($relative, '_examples/')) continue;

        $filesChecked++;
        $raw = @file_get_contents($absolute);
        if (!is_string($raw)) {
            kfv_add($issues, 'structure', 'critical', $relative, '', 'Soubor nelze přečíst.');
            continue;
        }
        $data = json_decode($raw, true);
        if (json_last_error() !== JSON_ERROR_NONE) {
            kfv_add($issues, 'structure', 'critical', $relative, '', 'Neplatný JSON: ' . json_last_error_msg());
            continue;
        }
        if (!is_array($data)) {
            kfv_add($issues, 'structure', 'critical', $relative, '', 'Kořen JSON musí být objekt nebo pole.');
            continue;
        }

        $top = explode('/', $relative, 2)[0];
        if (in_array($top, ['band', 'venue', 'event'], true)) {
            $type = $top;
            if (($data['type'] ?? null) !== $type) {
                kfv_add($issues, 'structure', 'high', $relative, 'type', 'Typ záznamu neodpovídá složce ' . $type . '.');
            }
            $id = is_string($data['id'] ?? null) ? trim($data['id']) : '';
            if (!preg_match('/^\d{6}$/', $id)) {
                kfv_add($issues, 'structure', 'critical', $relative, 'id', 'ID musí být text přesně šesti číslic.');
            } elseif (isset($entities[$type][$id])) {
                kfv_add($issues, 'duplicates', 'critical', $relative, 'id', 'ID ' . $id . ' je duplicitní; první výskyt: ' . $entities[$type][$id]['file']);
                kfv_add($issues, 'duplicates', 'critical', $entities[$type][$id]['file'], 'id', 'ID ' . $id . ' je duplicitní také v souboru ' . $relative . '.');
            } else {
                $entities[$type][$id] = ['file' => $relative, 'data' => $data];
            }

            $records[] = ['type' => $type, 'id' => $id, 'file' => $relative, 'data' => $data];
            $filenameId = null;
            if ($type === 'event' && preg_match('/^(?:\d{4}|xxxx)-(?:\d{2}|xx)-(?:\d{2}|xx)_(\d{6})_/', basename($relative), $m)) {
                $filenameId = $m[1];
            } elseif (in_array($type, ['band', 'venue'], true) && preg_match('/^(\d{6})_/', basename($relative), $m)) {
                $filenameId = $m[1];
            }
            if ($filenameId !== null && $id !== '' && $filenameId !== $id) {
                kfv_add($issues, 'structure', 'high', $relative, 'id', 'ID v názvu souboru (' . $filenameId . ') neodpovídá ID v JSON (' . $id . ').');
            }

            if ($type === 'band') {
                foreach (['name', 'country', 'genres', 'description', 'discography', 'sources'] as $field) {
                    if (kfv_empty($data[$field] ?? null)) {
                        kfv_add($issues, 'bands', $field === 'name' ? 'critical' : 'medium', $relative, $field, 'Kapela nemá vyplněné pole ' . $field . '.');
                    }
                }
                if (!is_array($data['genres'] ?? null)) {
                    kfv_add($issues, 'bands', 'medium', $relative, 'genres', 'Žánry musí být pole.');
                }
                if (!is_array($data['description'] ?? null) || empty($data['description']['text'])) {
                    kfv_add($issues, 'bands', 'medium', $relative, 'description', 'Popis kapely musí obsahovat neprázdné description.text.');
                }
            } elseif ($type === 'venue') {
                foreach (['name', 'city', 'country', 'sources'] as $field) {
                    if (kfv_empty($data[$field] ?? null)) {
                        kfv_add($issues, 'venues', $field === 'name' ? 'critical' : 'medium', $relative, $field, 'Místo nemá vyplněné pole ' . $field . '.');
                    }
                }
                if (isset($data['description']) && !is_string($data['description']) && !is_array($data['description'])) {
                    kfv_add($issues, 'venues', 'low', $relative, 'description', 'Popis místa má nepodporovaný datový typ.');
                }
            } else {
                foreach (['title', 'date', 'country', 'city', 'venue_id', 'lineup', 'sources'] as $field) {
                    if (kfv_empty($data[$field] ?? null)) {
                        kfv_add($issues, 'events', in_array($field, ['title', 'date'] , true) ? 'critical' : 'medium', $relative, $field, 'Akce nemá vyplněné pole ' . $field . '.');
                    }
                }
                if (!is_array($data['lineup'] ?? null)) {
                    kfv_add($issues, 'events', 'high', $relative, 'lineup', 'Line-up musí být pole účinkujících.');
                }
            }
        } elseif ($top === 'index') {
            $indexFiles[] = ['file' => $relative, 'data' => $data];
        } elseif ($top === 'source') {
            $sourceFiles[] = ['file' => $relative, 'data' => $data];
        }
    }

    // Vazby Event -> Venue a Event -> Band používají výhradně ID.
    $eventBandIds = [];
    foreach ($entities['event'] as $eventId => $entry) {
        $event = $entry['data'];
        $file = $entry['file'];
        $date = $event['date'] ?? $event['start_date'] ?? null;
        $endDate = $event['end_date'] ?? null;
        if ($date !== null && !kfv_date_valid($date)) {
            kfv_add($issues, 'dates', 'high', $file, 'date', 'Datum akce nemá platný formát YYYY-MM-DD.');
        }
        if ($endDate !== null && !kfv_date_valid($endDate)) {
            kfv_add($issues, 'dates', 'high', $file, 'end_date', 'Konec akce nemá platný formát YYYY-MM-DD.');
        }
        if (is_string($date) && is_string($endDate)
            && preg_match('/^\d{4}-\d{2}-\d{2}$/', $date)
            && preg_match('/^\d{4}-\d{2}-\d{2}$/', $endDate)
            && kfv_date_valid($date) && kfv_date_valid($endDate) && $endDate < $date) {
            kfv_add($issues, 'dates', 'high', $file, 'end_date', 'Konec akce předchází jejímu začátku.');
        }

        $venueId = trim((string)($event['venue_id'] ?? ''));
        if ($venueId !== '' && !isset($entities['venue'][$venueId])) {
            kfv_add($issues, 'links', 'high', $file, 'venue_id', 'Odkaz na neexistující venue ID ' . $venueId . '.');
        }

        $lineup = $event['lineup'] ?? [];
        if (is_array($lineup)) {
            foreach ($lineup as $i => $act) {
                if (!is_array($act)) {
                    kfv_add($issues, 'links', 'high', $file, 'lineup.' . $i, 'Položka line-upu musí být objekt.');
                    continue;
                }
                $bandId = trim((string)($act['band_id'] ?? ''));
                if ($bandId === '') continue; // Neprofilovaný účinkující může mít pouze jméno.
                if (!isset($entities['band'][$bandId])) {
                    kfv_add($issues, 'links', 'high', $file, 'lineup.' . $i . '.band_id', 'Odkaz na neexistující kapelu ID ' . $bandId . '.');
                } else {
                    $eventBandIds[$bandId][] = $eventId;
                }
            }
        }
    }

    // Indexy: cílový soubor, typ a ID musí odpovídat; každý profil má být indexován právě jednou.
    $tourIds = [];
    $tourStopsById = [];
    $indexedIds = ['band' => [], 'venue' => [], 'event' => []];
    foreach ($indexFiles as $index) {
        $file = $index['file'];
        $data = $index['data'];
        if (basename($file) === 'indext.json') {
            $list = array_is_list($data) ? $data : [];
            foreach ($list as $i => $tour) {
                if (!is_array($tour)) {
                    kfv_add($issues, 'tours', 'high', $file, (string)$i, 'Záznam turné musí být objekt.');
                    continue;
                }
                $tourId = trim((string)($tour['id'] ?? ''));
                if (!preg_match('/^\d{6}$/', $tourId)) {
                    kfv_add($issues, 'tours', 'critical', $file, $i . '.id', 'Turné musí mít šestimístné textové ID.');
                } elseif (isset($tourIds[$tourId])) {
                    kfv_add($issues, 'duplicates', 'critical', $file, $i . '.id', 'ID turné ' . $tourId . ' je duplicitní.');
                } else {
                    $tourIds[$tourId] = true;
                }
                $stops = $tour['stops'] ?? [];
                $tourStopsById[$tourId] = is_array($stops) ? array_map('strval', $stops) : [];
                foreach ($tourStopsById[$tourId] as $stopId) {
                    if (!isset($entities['event'][$stopId])) {
                        kfv_add($issues, 'tours', 'high', $file, $i . '.stops', 'Turné odkazuje na neexistující akci ID ' . $stopId . '.');
                    } elseif ((string)($entities['event'][$stopId]['data']['tour_id'] ?? '') !== $tourId) {
                        kfv_add($issues, 'tours', 'high', $file, $i . '.stops', 'Zpětná vazba event.tour_id neodpovídá turné ' . $tourId . '.');
                    }
                }
                if (empty($tour['name']) || empty($stops)) {
                    kfv_add($issues, 'tours', 'medium', $file, (string)$i, 'Turné nemá název nebo seznam zastávek.');
                }
            }
            continue;
        }

        $name = basename($file);
        $indexType = str_starts_with($name, 'indexb_') ? 'band' : (str_starts_with($name, 'indexv_') ? 'venue' : (str_starts_with($name, 'indexe_') ? 'event' : ''));
        if ($indexType === '') continue;
        $expectedType = ['band' => 'band_index', 'venue' => 'venue_index', 'event' => 'event_index'][$indexType];
        if (($data['type'] ?? null) !== $expectedType) {
            kfv_add($issues, 'indexes', 'high', $file, 'type', 'Typ indexu neodpovídá názvu souboru.');
        }
        foreach ((array)($data['items'] ?? []) as $i => $row) {
            if (!is_array($row)) {
                kfv_add($issues, 'indexes', 'high', $file, 'items.' . $i, 'Položka indexu nemá platnou strukturu.');
                continue;
            }
            $target = trim((string)($row['file'] ?? ''));
            $id = trim((string)($row['id'] ?? ''));
            if ($id !== '') {
                if (isset($indexedIds[$indexType][$id])) {
                    kfv_add($issues, 'duplicates', 'high', $file, 'items.' . $i . '.id', 'ID ' . $id . ' je v indexech uvedeno více než jednou.');
                }
                $indexedIds[$indexType][$id] = true;
            }
            if ($target === '' || str_contains($target, '..') || str_starts_with($target, '/')) {
                kfv_add($issues, 'indexes', 'critical', $file, 'items.' . $i . '.file', 'Neplatná nebo chybějící relativní cesta v indexu.');
                continue;
            }
            $targetAbs = realpath($realBase . '/' . $target);
            if ($targetAbs === false || !str_starts_with($targetAbs, $realBase . DIRECTORY_SEPARATOR)) {
                kfv_add($issues, 'indexes', 'high', $file, 'items.' . $i . '.file', 'Index odkazuje na neexistující soubor: ' . $target);
                continue;
            }
            $targetData = json_decode((string)@file_get_contents($targetAbs), true);
            if (!is_array($targetData) || (string)($targetData['id'] ?? '') !== $id || ($targetData['type'] ?? null) !== $indexType) {
                kfv_add($issues, 'indexes', 'high', $file, 'items.' . $i . '.id', 'ID nebo typ indexu neodpovídá cílovému souboru: ' . $target);
            }
        }
    }

    foreach ($entities as $type => $rows) {
        foreach ($rows as $id => $entry) {
            if (!isset($indexedIds[$type][$id])) {
                kfv_add($issues, 'indexes', 'high', $entry['file'], 'id', 'Záznam ID ' . $id . ' chybí v odpovídajícím centrálním indexu.');
            }
        }
    }

    foreach ($entities['event'] as $eventId => $entry) {
        $tourId = trim((string)($entry['data']['tour_id'] ?? ''));
        if ($tourId !== '' && !isset($tourIds[$tourId])) {
            kfv_add($issues, 'tours', 'high', $entry['file'], 'tour_id', 'Akce odkazuje na neexistující turné ID ' . $tourId . ' v index/indext.json.');
        } elseif ($tourId !== '' && !in_array((string)$eventId, $tourStopsById[$tourId] ?? [], true)) {
            kfv_add($issues, 'tours', 'high', $entry['file'], 'tour_id', 'Akce není uvedena v stops[] svého turné.');
        }
    }

    // Source záznamy: vazby používají entity_type + ID; pole key se nevyžaduje.
    foreach ($sourceFiles as $sourceFile) {
        $sourceRows = array_is_list($sourceFile['data']) ? $sourceFile['data'] : [$sourceFile['data']];
        foreach ($sourceRows as $i => $source) {
            $sourcePath = $sourceFile['file'];
            if (!is_array($source)) {
                kfv_add($issues, 'sources', 'high', $sourcePath, (string)$i, 'Source záznam musí být objekt.');
                continue;
            }
            $folderType = explode('/', $sourcePath)[1] ?? '';
            if (!in_array($folderType, ['band', 'venue', 'event'], true) || ($source['type'] ?? null) !== $folderType) {
                kfv_add($issues, 'sources', 'high', $sourcePath, $i . '.type', 'Typ source záznamu neodpovídá jeho adresáři.');
            }
            if (empty($source['url']) || !filter_var($source['url'], FILTER_VALIDATE_URL)) {
                kfv_add($issues, 'sources', 'high', $sourcePath, $i . '.url', 'Source nemá platnou URL.');
            }
            $links = $source['links'] ?? [];
            if (!is_array($links) || !$links) {
                kfv_add($issues, 'sources', 'medium', $sourcePath, $i . '.links', 'Source nemá žádnou doloženou vazbu na entitu.');
                continue;
            }
            foreach ($links as $j => $link) {
                if (!is_array($link)) {
                    kfv_add($issues, 'sources', 'high', $sourcePath, 'links.' . $i . '.' . $j, 'Vazba zdroje musí být objekt.');
                    continue;
                }
                $kind = trim((string)($link['entity_type'] ?? ''));
                $id = trim((string)($link['id'] ?? ''));
                $exists = $kind === 'tour' ? isset($tourIds[$id]) : (isset($entities[$kind]) && isset($entities[$kind][$id]));
                if (!in_array($kind, ['band', 'venue', 'event', 'tour'], true) || !preg_match('/^\d{6}$/', $id) || !$exists) {
                    kfv_add($issues, 'sources', 'high', $sourcePath, 'links.' . $i . '.' . $j, 'Source odkazuje na neexistující nebo neplatnou entitu přes entity_type + ID.');
                }
                if (empty($link['fields']) || !is_array($link['fields'])) {
                    kfv_add($issues, 'sources', 'medium', $sourcePath, 'links.' . $i . '.' . $j . '.fields', 'Vazbě zdroje chybí pole fields.');
                }
            }
        }
    }

    // Reference sources[] v profilech se ověřují přes URL, nikoli přes pole key.
    foreach ($records as $record) {
        $sources = $record['data']['sources'] ?? [];
        if (!is_array($sources) || !$sources) {
            kfv_add($issues, 'sources', 'medium', $record['file'], 'sources', 'Záznam nemá připojený zdroj.');
            continue;
        }
        foreach ($sources as $i => $source) {
            if (!is_array($source) || empty($source['url']) || !filter_var($source['url'], FILTER_VALIDATE_URL)) {
                kfv_add($issues, 'sources', 'low', $record['file'], 'sources.' . $i, 'Reference zdroje nemá platnou URL.');
            }
        }
    }

    if ($filesChecked === 0) {
        kfv_add($issues, 'structure', 'medium', 'data/seed-priprava/json', '', 'V katalogu nejsou žádné ostré JSON záznamy mimo _examples/. Ukázkové soubory se záměrně nekontrolují.');
    }

    foreach ($entities['band'] as $bandId => $entry) {
        if (empty($eventBandIds[$bandId])) {
            kfv_add($issues, 'gaps', 'low', $entry['file'], 'id', 'Kapela zatím není propojena s žádnou evidovanou akcí.');
        }
    }

    $names = [];
    foreach ($records as $record) {
        $name = trim((string)($record['data']['name'] ?? $record['data']['title'] ?? ''));
        if ($name === '') continue;
        $normalized = mb_strtolower(preg_replace('/\s+/u', ' ', $name));
        $names[$record['type'] . ':' . $normalized][] = $record;
    }
    foreach ($names as $group) {
        if (count($group) < 2) continue;
        foreach (array_slice($group, 1) as $record) {
            $first = $group[0];
            kfv_add($issues, 'duplicates', 'low', $record['file'], 'name', 'Stejný název jako ' . $first['file'] . '; ověřit, zda nejde o odlišné identity.');
        }
    }

    $overview = [];
    foreach ($records as $record) {
        $data = $record['data'];
        $overview[] = [
            'type' => $record['type'],
            'id' => $record['id'],
            'name' => (string)($data['name'] ?? $data['title'] ?? ''),
            'date' => (string)($data['date'] ?? $data['start_date'] ?? ''),
            'city' => (string)($data['city'] ?? ''),
            'file' => $record['file'],
        ];
    }

    return [
        'issues' => $issues,
        'files' => $filesChecked,
        'entities' => ['band' => count($entities['band']), 'venue' => count($entities['venue']), 'event' => count($entities['event'])],
        'overview' => $overview,
        'base' => 'data/seed-priprava/json',
        'scanned_at' => date('Y-m-d H:i:s'),
    ];
}
