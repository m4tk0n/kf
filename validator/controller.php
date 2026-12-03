<?php
// validator/controller.php
declare(strict_types=1);

require_once __DIR__ . '/scanner.php';

function kfv_page_data(): array
{
    $scan = kfv_scan();
    $labels = [
        'structure' => 'JSON a struktura',
        'bands' => 'Kapely',
        'venues' => 'Místa',
        'events' => 'Akce',
        'links' => 'Vazby',
        'tours' => 'Turné',
        'sources' => 'Zdroje',
        'duplicates' => 'Duplicity',
        'indexes' => 'Indexy a ID',
        'dates' => 'Data',
        'gaps' => 'Výzkumné mezery',
    ];
    $counts = array_fill_keys(array_keys($labels), 0);
    foreach ($scan['issues'] as $issue) {
        if (isset($counts[$issue['category']])) {
            $counts[$issue['category']]++;
        }
    }
    $scan['labels'] = $labels;
    $scan['counts'] = $counts;
    $scan['total'] = count($scan['issues']);
    return $scan;
}
