<?php
declare(strict_types=1);

/**
 * Unwraps result URLs returned by Google, Bing and DuckDuckGo.
 * Returns an absolute HTTP(S) URL or an empty string for unsupported hrefs.
 */
function seed_live_unwrap_search_url(string $href): string
{
    $url = trim(html_entity_decode($href, ENT_QUOTES | ENT_HTML5, 'UTF-8'));
    if ($url === '') return '';

    $parts = parse_url($url);
    if (!is_array($parts)) return '';
    $host = strtolower((string)($parts['host'] ?? ''));
    $path = (string)($parts['path'] ?? '');
    $params = [];
    if (isset($parts['query'])) parse_str((string)$parts['query'], $params);

    if (($path === '/url' && preg_match('~(^|\\.)google\\.[a-z.]+$~i', $host))
        || str_starts_with($url, '/url?')) {
        $url = (string)($params['q'] ?? $params['url'] ?? '');
    } elseif (preg_match('~(^|\\.)bing\\.com$~i', $host) && str_ends_with($path, '/ck/a')) {
        $token = (string)($params['u'] ?? '');
        if (str_starts_with($token, 'a1')) {
            $encoded = strtr(substr($token, 2), '-_', '+/');
            $encoded .= str_repeat('=', (4 - strlen($encoded) % 4) % 4);
            $decoded = base64_decode($encoded, true);
            $token = is_string($decoded) ? $decoded : '';
        }
        $url = preg_match('~^https?://~i', $token) ? $token : '';
    } elseif (str_contains($url, 'duckduckgo.com/l/') || ($host === '' && $path === '/l/')) {
        $url = (string)($params['uddg'] ?? '');
    }

    $url = trim(html_entity_decode($url, ENT_QUOTES | ENT_HTML5, 'UTF-8'));
    if (str_starts_with($url, '//')) $url = 'https:' . $url;
    if (!preg_match('~^https?://~i', $url)) return '';
    $destinationHost = (string)parse_url($url, PHP_URL_HOST);
    if ($destinationHost === '') return '';
    return $url;
}
