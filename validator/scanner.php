<?php
// validator/scanner.php — read-only validation of the seed-preparation JSON tree.
declare(strict_types=1);

/**
 * Read-only kontrola přípravného JSON katalogu.
 * V0.1: načítá data při každém otevření stránky, nic nezapisuje.
 */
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
    if (!is_string($value)) {
        return false;
    }
    if (preg_match('/^\d{4}-xx-xx$/i', $value)) {
        return true;
    }
    if (preg_match('/^(\d{4})-(\d{2})-xx$/i', $value, $match)) {
        return (int)$match[2] >= 1 && (int)$match[2] <= 12;
    }
    if (!preg_match('/^\d{4}-\d{2}-\d{2}$/', $value)) {
        return false;
    }
    [$y, $m, $d] = array_map('intval', explode('-', $value));
    return checkdate($m, $d, $y);
}

function kfv_scan(): array
{
    $base = KF_ROOT . '/data/seed-priprava/json';
    $realBase = realpath($base);
    $issues = [];
    $entities = ['band' => [], 'venue' => [], 'event' => []];
    $entityKeys = ['band' => [], 'venue' => [], 'event' => []];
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
        if (!$item->isFile() || strtolower($item->getExtension()) !== 'json') {
            continue;
        }
        $absolute = $item->getPathname();
        $relative = str_replace(DIRECTORY_SEPARATOR, '/', substr($absolute, strlen($realBase) + 1));
        if (str_starts_with($relative, '_examples/')) {
            continue;
        }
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
            $id = trim((string)($data['id'] ?? ''));
            $key = trim((string)($data['key'] ?? ''));
            if (!preg_match('/^\\d{6}$/', $id)) {
                kfv_add($issues, 'structure', 'critical', $relative, 'id', 'ID musí být text přesně šesti číslic.');
            } else {
                if (isset($entities[$type][$id])) {
                    kfv_add($issues, 'duplicates', 'critical', $relative, 'id', 'ID ' . $id . ' je duplicitní; první výskyt: ' . $entities[$type][$id]['file']);
                    kfv_add($issues, 'duplicates', 'critical', $entities[$type][$id]['file'], 'id', 'ID ' . $id . ' je duplicitní také v souboru ' . $relative . '.');
                } else {
                    $entities[$type][$id] = ['file' => $relative, 'data' => $data];
                }
            }
            if ($key === '') {
                kfv_add($issues, 'structure', 'critical', $relative, 'key', 'Chybí stabilní textový key.');
            } elseif (isset($entityKeys[$type][$key])) {
                kfv_add($issues, 'duplicates', 'critical', $relative, 'key', 'Key ' . $key . ' je duplicitní; první výskyt: ID ' . $entityKeys[$type][$key]);
            } else {
                $entityKeys[$type][$key] = $id;
            }
            $records[] = ['type' => $type, 'id' => $id, 'key' => $key, 'file' => $relative, 'data' => $data];
            $filenameId = null;
            if ($type === 'event' && preg_match('/^\\d{4}-(?:\\d{2}|xx)-(?:\\d{2}|xx)_(\\d+)_/i', basename($relative), $match)) {
                $filenameId = $match[1];
            } elseif (in_array($type, ['band', 'venue'], true) && preg_match('/^(\\d+)_/', basename($relative), $match)) {
                $filenameId = $match[1];
            }
            if ($filenameId !== null && $id !== '' && $filenameId !== $id) {
                kfv_add($issues, 'structure', 'high', $relative, 'id', 'ID v názvu souboru (' . $filenameId . ') neodpovídá ID uvnitř JSON (' . $id . ').');
            }

            if ($type === 'band') {
                foreach (['name', 'country_code', 'genres', 'description', 'discography', 'sources'] as $field) {
                    if (kfv_empty($data[$field] ?? null)) {
                        kfv_add($issues, 'bands', $field === 'name' ? 'critical' : 'medium', $relative, $field, 'Kapela nemá vyplněné pole ' . $field . '.');
                    }
                }
                if (!is_array($data['description'] ?? null) || empty($data['description']['text'])) {
                    kfv_add($issues, 'bands', 'medium', $relative, 'description.text', 'Chybí text profilu kapely podle datového vzoru.');
                }
            } elseif ($type === 'venue') {
                foreach (['name', 'city', 'country_code', 'sources'] as $field) {
                    if (kfv_empty($data[$field] ?? null)) {
                        kfv_add($issues, 'venues', $field === 'name' ? 'critical' : 'medium', $relative, $field, 'Místo nemá vyplněné pole ' . $field . '.');
                    }
                }
                if (!is_array($data['description'] ?? null) || empty($data['description']['text'])) {
                    kfv_add($issues, 'venues', 'low', $relative, 'description.text', 'Chybí popis místa podle datového vzoru.');
                }
            } else {
                foreach (['name', 'date', 'city', 'country_code', 'venue_key', 'bands', 'sources'] as $field) {
                    if (kfv_empty($data[$field] ?? null)) {
                        kfv_add($issues, 'events', $field === 'name' ? 'critical' : 'medium', $relative, $field, 'Akce nemá vyplněné pole ' . $field . '.');
                    }
                }
                if (empty($data['venue_id'])) {
                    kfv_add($issues, 'events', 'medium', $relative, 'venue_id', 'Akce nemá přiřazené konkrétní místo ID.');
                }
                if (!is_array($data['description'] ?? null) || empty($data['description']['text'])) {
                    kfv_add($issues, 'events', 'low', $relative, 'description.text', 'Akce nemá popis ve struktuře podle datového vzoru.');
                }
            }
        } elseif ($top === 'index') {
            $indexFiles[] = ['file' => $relative, 'data' => $data];
        } elseif ($top === 'source') {
            $sourceFiles[] = ['file' => $relative, 'data' => $data];
        }
    }

    // Kontrola vazeb Event -> kapely / místo a chronologie.
    $eventBandIds = [];
    foreach ($entities['event'] as $eventId => $entry) {
        $event = $entry['data'];
        $file = $entry['file'];
        $from = $event['date_from'] ?? $event['date'] ?? null;
        $to = $event['date_to'] ?? null;
        if ($from !== null && !kfv_date_valid($from)) {
            kfv_add($issues, 'dates', 'high', $file, 'date_from', 'Datum začátku nemá platný formát YYYY-MM-DD.');
        }
        if ($to !== null && !kfv_date_valid($to)) {
            kfv_add($issues, 'dates', 'high', $file, 'date_to', 'Datum konce nemá platný formát YYYY-MM-DD.');
        }
        if (is_string($from) && is_string($to)
            && preg_match('/^\d{4}-\d{2}-\d{2}$/', $from)
            && preg_match('/^\d{4}-\d{2}-\d{2}$/', $to)
            && kfv_date_valid($from) && kfv_date_valid($to) && $to < $from) {
            kfv_add($issues, 'dates', 'high', $file, 'date_to', 'Konec akce předchází jejímu začátku.');
        }
        $venueKey = trim((string)($event['venue_key'] ?? ''));
        if ($venueKey === '') {
            kfv_add($issues, 'links', 'medium', $file, 'venue_key', 'Akce nemá přiřazené stabilní key konkrétního místa.');
        } elseif (!isset($entityKeys['venue'][$venueKey])) {
            kfv_add($issues, 'links', 'high', $file, 'venue_key', 'Odkaz na neexistující místo key ' . $venueKey . '.');
        } elseif (!empty($event['venue_id']) && (string)$event['venue_id'] !== (string)$entityKeys['venue'][$venueKey]) {
            kfv_add($issues, 'links', 'high', $file, 'venue_id', 'venue_id neodpovídá místu určenému pomocí venue_key.');
        }
        $bands = $event['bands'] ?? [];
        if (!is_array($bands) || !$bands) {
            kfv_add($issues, 'links', 'high', $file, 'bands', 'Akce nemá žádné účinkující.');
            continue;
        }
        foreach ($bands as $i => $band) {
            $bandKey = is_array($band) ? trim((string)($band['band_key'] ?? '')) : '';
            $bandId = is_array($band) ? trim((string)($band['id'] ?? '')) : '';
            if ($bandKey === '') {
                kfv_add($issues, 'links', 'high', $file, 'bands.' . $i . '.band_key', 'Účinkující nemá band_key podle datového vzoru.');
            } elseif (!isset($entityKeys['band'][$bandKey])) {
                kfv_add($issues, 'links', 'high', $file, 'bands.' . $i . '.band_key', 'Odkaz na neexistující kapelu key ' . $bandKey . '.');
            } else {
                $resolvedId = (string)$entityKeys['band'][$bandKey];
                if ($bandId === '' || $bandId !== $resolvedId) {
                    kfv_add($issues, 'links', 'high', $file, 'bands.' . $i . '.id', 'ID účinkující kapely neodpovídá band_key.');
                }
                $eventBandIds[$resolvedId][] = $eventId;
            }
        }
    }

    // Indexy kapel, míst a akcí: každá položka musí mířit na existující soubor a stejné ID.
    $tourIds = [];
    $tourStopsById = [];
    $indexedIds = ['band' => [], 'venue' => [], 'event' => []];
    foreach ($indexFiles as $index) {
        $file = $index['file'];
        $data = $index['data'];
        if (basename($file) === 'indext.json') {
            $list = array_is_list($data) ? $data : [];
            foreach ($list as $i => $tour) {
                $tourId = trim((string)($tour['id'] ?? ''));
                if (!preg_match('/^\\d{6}$/', $tourId)) {
                    kfv_add($issues, 'tours', 'critical', $file, $i . '.id', 'Turné musí mít šestimístné textové ID.');
                } elseif (in_array($tourId, $tourIds, true)) {
                    kfv_add($issues, 'duplicates', 'critical', $file, $i . '.id', 'ID turné ' . $tourId . ' je duplicitní.');
                } else {
                    $tourIds[] = $tourId;
                }
                $tourStopsById[$tourId] = array_map('strval', (array)($tour['stops'] ?? []));
                foreach ((array)($tour['stops'] ?? []) as $stopId) {
                    if (!isset($entities['event'][(string)$stopId])) {
                        kfv_add($issues, 'tours', 'high', $file, $i . '.stops', 'Turné ' . ($tourId ?: '(bez ID)') . ' odkazuje na neexistující akci ID ' . (string)$stopId . '.');
                    } elseif ((string)($entities['event'][(string)$stopId]['data']['tour_id'] ?? '') !== $tourId) {
                        kfv_add($issues, 'tours', 'high', $file, $i . '.stops', 'Zpětná vazba event.tour_id neodpovídá turné ' . $tourId . '.');
                    }
                }
                if (empty($tour['name']) || empty($tour['stops'])) {
                    kfv_add($issues, 'tours', 'medium', $file, (string)$i, 'Turné nemá název nebo seznam zastávek.');
                }
            }
            continue;
        }
        $indexType = str_starts_with(basename($file), 'indexb_') ? 'band' : (str_starts_with(basename($file), 'indexv_') ? 'venue' : (str_starts_with(basename($file), 'indexe_') ? 'event' : ''));
        foreach ((array)($data['items'] ?? []) as $i => $row) {
            if (!is_array($row)) {
                kfv_add($issues, 'indexes', 'high', $file, 'items.' . $i, 'Položka indexu nemá platnou strukturu.');
                continue;
            }
            $target = trim((string)($row['file'] ?? ''));
            $id = trim((string)($row['id'] ?? ''));
            if ($indexType !== '' && $id !== '') {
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
            if (!is_array($targetData) || (string)($targetData['id'] ?? '') !== $id) {
                kfv_add($issues, 'indexes', 'high', $file, 'items.' . $i . '.id', 'ID indexu neodpovídá cílovému souboru: ' . $target);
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
        if ($tourId !== '' && !in_array($tourId, $tourIds, true)) {
            kfv_add($issues, 'tours', 'high', $entry['file'], 'tour_id', 'Akce odkazuje na neexistující turné ID ' . $tourId . ' v index/indext.json.');
        } elseif ($tourId !== '' && !in_array((string)$eventId, $tourStopsById[$tourId] ?? [], true)) {
            kfv_add($issues, 'tours', 'high', $entry['file'], 'tour_id', 'Akce není uvedena v stops[] svého turné.');
        }
    }

    // Zdroje: zdrojové profily musí mít záznamy a odkazy na existující entity.
    foreach ($records as $record) {
        $sources = $record['data']['sources'] ?? [];
        if (!$sources) {
            kfv_add($issues, 'sources', 'medium', $record['file'], 'sources', 'Záznam nemá připojený zdroj.');
        } elseif (is_array($sources)) {
            foreach ($sources as $i => $source) {
                if (!is_array($source) || empty($source['url'])) {
                    kfv_add($issues, 'sources', 'low', $record['file'], 'sources.' . $i, 'Zdroj nemá URL.');
                }
            }
        }
    }
    $sourceKeys = [];
    foreach ($sourceFiles as $sourceFile) {
        $sourceRows = array_is_list($sourceFile['data']) ? $sourceFile['data'] : [$sourceFile['data']];
        foreach ($sourceRows as $i => $source) {
            $sourcePath = $sourceFile['file'];
            if (!is_array($source)) {
                kfv_add($issues, 'sources', 'high', $sourcePath, (string)$i, 'Source záznam musí být objekt.');
                continue;
            }
            if (($source['type'] ?? null) !== 'source') {
                kfv_add($issues, 'sources', 'high', $sourcePath, $i . '.type', 'Source záznam musí mít type "source".');
            }
            $sourceKey = trim((string)($source['key'] ?? ''));
            if ($sourceKey === '') {
                kfv_add($issues, 'sources', 'critical', $sourcePath, $i . '.key', 'Source nemá stabilní textový key.');
            } elseif (isset($sourceKeys[$sourceKey])) {
                kfv_add($issues, 'duplicates', 'critical', $sourcePath, $i . '.key', 'Source key ' . $sourceKey . ' je duplicitní; první výskyt: ' . $sourceKeys[$sourceKey] . '.');
            } else {
                $sourceKeys[$sourceKey] = $sourcePath;
            }
            if (empty($source['url'])) {
                kfv_add($issues, 'sources', 'high', $sourcePath, $i . '.url', 'Source nemá URL.');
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
                $key = trim((string)($link['entity_key'] ?? ''));
                if (!in_array($kind, ['band', 'venue', 'event'], true) || $key === '') {
                    kfv_add($issues, 'sources', 'high', $sourcePath, 'links.' . $i . '.' . $j, 'Zdrojová vazba musí obsahovat platné entity_type a entity_key.');
                } elseif (!isset($entityKeys[$kind][$key])) {
                    kfv_add($issues, 'sources', 'high', $sourcePath, 'links.' . $i . '.' . $j, 'Zdroj odkazuje na neexistující ' . $kind . ' key ' . $key . '.');
                }
                if (empty($link['field_name']) || empty($link['evidence'])) {
                    kfv_add($issues, 'sources', 'medium', $sourcePath, 'links.' . $i . '.' . $j, 'Vazbě zdroje chybí field_name nebo evidence.');
                }
            }
        }
    }

    if ($filesChecked === 0) {
        kfv_add($issues, 'structure', 'medium', 'data/seed-priprava/json', '', 'V katalogu nejsou žádné ostré JSON záznamy mimo _examples/. Ukázkové soubory se záměrně nekontrolují.');
    }

    // Výzkumné mezery: kapely bez jediné evidované koncertní vazby.
    foreach ($entities['band'] as $bandId => $entry) {
        if (empty($eventBandIds[$bandId])) {
            kfv_add($issues, 'gaps', 'low', $entry['file'], 'id', 'Kapela zatím není propojena s žádnou evidovanou akcí.');
        }
    }

    // Stejné přesné názvy jsou pouze kandidáti ke kontrole, nikoli automatická duplicita.
    $names = [];
    foreach ($records as $record) {
        $name = trim((string)($record['data']['name'] ?? ''));
        if ($name === '') continue;
        $key = mb_strtolower(preg_replace('/\s+/u', ' ', $name));
        $names[$record['type'] . ':' . $key][] = $record;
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
            'date' => (string)($data['date_from'] ?? $data['date'] ?? $data['start_date'] ?? ''),
            'city' => (string)($data['city'] ?? ''),
            'file' => $record['file'],
        ];
    }

    $counts = ['band' => count($entities['band']), 'venue' => count($entities['venue']), 'event' => count($entities['event'])];
    return [
        'issues' => $issues,
        'files' => $filesChecked,
        'entities' => $counts,
        'overview' => $overview,
        'base' => 'data/seed-priprava/json',
        'scanned_at' => date('Y-m-d H:i:s'),
    ];
}
