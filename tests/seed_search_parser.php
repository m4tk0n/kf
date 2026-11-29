<?php
declare(strict_types=1);

require_once __DIR__ . '/../claude/seed/search.php';

$cases = [
    'Google absolute redirect' => [
        'https://www.google.com/url?q=' . rawurlencode('https://example.org/vision-days-2020'),
        'https://example.org/vision-days-2020',
    ],
    'Google relative redirect' => [
        '/url?url=' . rawurlencode('https://example.org/event'),
        'https://example.org/event',
    ],
    'DuckDuckGo redirect' => [
        'https://duckduckgo.com/l/?uddg=' . rawurlencode('https://example.org/gig'),
        'https://example.org/gig',
    ],
    'DuckDuckGo relative redirect' => [
        '/l/?uddg=' . rawurlencode('https://example.org/relative-gig'),
        'https://example.org/relative-gig',
    ],
    'Bing base64url redirect' => [
        'https://www.bing.com/ck/a?u=' . rawurlencode(
            'a1' . rtrim(strtr(base64_encode('https://example.org/concert'), '+/', '-_'), '=')
        ),
        'https://example.org/concert',
    ],
    'Direct result URL' => [
        'https://example.org/direct',
        'https://example.org/direct',
    ],
    'Reject non-web URL' => ['javascript:alert(1)', ''],
];

$failed = 0;
foreach ($cases as $name => [$input, $expected]) {
    $actual = seed_live_unwrap_search_url($input);
    if ($actual !== $expected) {
        fwrite(STDERR, "FAIL {$name}: expected {$expected}, got {$actual}\n");
        $failed++;
    } else {
        echo "OK {$name}\n";
    }
}
if ($failed > 0) exit(1);
echo "All search URL decoder tests passed.\n";
