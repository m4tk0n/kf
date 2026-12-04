<?php
// claude/seed/runner.php
declare(strict_types=1);

require_once __DIR__ . '/search.php';

function seed_live_log(int $job, string $level, string $message): void
{
    q('INSERT INTO ' . seed_table('seed_logs') . ' (job_id, level, message, created_at) VALUES (?, ?, ?, ?)',
        [$job, $level, '[JOB #' . $job . '] ' . mb_substr($message, 0, 3900), time()]);
}

function seed_live_resolve_url(string $base, string $location): string
{
    $location = trim($location);
    if ($location === '') return $base;
    if (preg_match('~^https?://~i', $location)) return $location;
    $p = parse_url($base);
    if (!is_array($p) || empty($p['scheme']) || empty($p['host'])) return $base;
    $origin = $p['scheme'] . '://' . $p['host'] . (isset($p['port']) ? ':' . $p['port'] : '');
    if (str_starts_with($location, '//')) return $p['scheme'] . ':' . $location;
    if (str_starts_with($location, '/')) return $origin . $location;
    $path = (string)($p['path'] ?? '/');
    return $origin . rtrim(substr($path, 0, (int)strrpos($path, '/') + 1), '/') . '/' . $location;
}

/**
 * Fetches one URL and returns body, final HTTP status and transport metrics.
 * Metadata contains the effective URL after redirects, downloaded byte count
 * and elapsed milliseconds. The third return value is additive for old callers.
 */
function seed_live_fetch(string $url, int $timeout = 8): array
{
    $meta = ['requested_url' => $url, 'final_url' => $url, 'size_bytes' => 0, 'duration_ms' => 0];
    $started = microtime(true);
    if (!preg_match('~^https?://~i', $url) || strlen($url) > 2048) {
        $meta['duration_ms'] = (int)round((microtime(true) - $started) * 1000);
        return ['', 0, $meta];
    }
    $host = strtolower((string)parse_url($url, PHP_URL_HOST));
    if ($host === '' || in_array($host, ['localhost', '127.0.0.1'], true)) {
        $meta['duration_ms'] = (int)round((microtime(true) - $started) * 1000);
        return ['', 0, $meta];
    }
    $headers = "User-Agent: Mozilla/5.0 (compatible; KF-Seed/1.0)\r\nAccept: text/html,application/xhtml+xml,*/*\r\n";
    if (function_exists('curl_init')) {
        $ch = curl_init($url);
        curl_setopt_array($ch, [
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_FOLLOWLOCATION => true,
            CURLOPT_MAXREDIRS => 3,
            CURLOPT_CONNECTTIMEOUT => 4,
            CURLOPT_TIMEOUT => $timeout,
            CURLOPT_USERAGENT => 'Mozilla/5.0 (compatible; KF-Seed/1.0)',
            CURLOPT_ENCODING => '',
            CURLOPT_HTTPHEADER => ['Accept: text/html,application/xhtml+xml,*/*']
        ]);
        $body = curl_exec($ch);
        $code = (int)curl_getinfo($ch, CURLINFO_HTTP_CODE);
        $effective = (string)curl_getinfo($ch, CURLINFO_EFFECTIVE_URL);
        $downloaded = defined('CURLINFO_SIZE_DOWNLOAD_T')
            ? (int)curl_getinfo($ch, CURLINFO_SIZE_DOWNLOAD_T)
            : (int)round((float)curl_getinfo($ch, CURLINFO_SIZE_DOWNLOAD));
        $elapsedMs = defined('CURLINFO_TOTAL_TIME_T')
            ? (int)round((float)curl_getinfo($ch, CURLINFO_TOTAL_TIME_T) / 1000)
            : (int)round((float)curl_getinfo($ch, CURLINFO_TOTAL_TIME) * 1000);
        curl_close($ch);
        $meta['final_url'] = $effective !== '' ? $effective : $url;
        $meta['size_bytes'] = max(0, $downloaded);
        $meta['duration_ms'] = max(0, $elapsedMs);
        return [is_string($body) ? mb_substr($body, 0, 2000000) : '', $code, $meta];
    }

    $ctx = stream_context_create(['http' => [
        'timeout' => $timeout,
        'ignore_errors' => true,
        'follow_location' => 1,
        'max_redirects' => 3,
        'header' => $headers
    ]]);
    $body = @file_get_contents($url, false, $ctx);
    $code = 0;
    foreach (($http_response_header ?? []) as $h) {
        if (preg_match('~^HTTP/\S+\s+(\d{3})~', $h, $m)) $code = (int)$m[1];
        if (stripos($h, 'Location:') === 0) {
            $meta['final_url'] = seed_live_resolve_url($meta['final_url'], trim(substr($h, 9)));
        }
    }
    $meta['size_bytes'] = is_string($body) ? strlen($body) : 0;
    $meta['duration_ms'] = (int)round((microtime(true) - $started) * 1000);
    return [is_string($body) ? mb_substr($body, 0, 2000000) : '', $code, $meta];
}

function seed_live_search(string $query): array
{
    // Hledání je otevřené napříč webem. Výsledkové URL nejprve rozbalíme
    // z přesměrování vyhledávačů a až potom odfiltrujeme jejich vlastní domény.
    $engines = [
        'Google' => 'https://www.google.com/search',
        'Bing' => (string)cfg('seed_research.search_endpoint', 'https://www.bing.com/search'),
        'DuckDuckGo' => 'https://html.duckduckgo.com/html/',
    ];
    $all = [];
    $stats = [];

    foreach ($engines as $engine => $endpoint) {
        [$html, $code, $fetchMeta] = seed_live_fetch(
            $endpoint . '?' . http_build_query(['q' => $query, 'num' => 10, 'count' => 10]),
            8
        );
        $hrefs = [];
        $title = '';
        if ($html !== '') {
            if (preg_match('~<title[^>]*>(.*?)</title>~is', $html, $titleMatch)) {
                $title = trim(html_entity_decode(strip_tags($titleMatch[1]), ENT_QUOTES | ENT_HTML5, 'UTF-8'));
            }
            if (class_exists(DOMDocument::class)) {
                $dom = new DOMDocument();
                $oldErrors = libxml_use_internal_errors(true);
                $dom->loadHTML('<?xml encoding="UTF-8">' . $html);
                libxml_clear_errors();
                libxml_use_internal_errors($oldErrors);
                $xp = new DOMXPath($dom);
                foreach ($xp->query('//a[@href]') ?: [] as $link) {
                    $hrefs[] = (string)$link->getAttribute('href');
                }
            }
            // Regex fallback is also used when DOM exists but returns no anchors.
            if (!$hrefs && preg_match_all("~<a\\b[^>]*\\bhref\\s*=\\s*(['\\\"])(.*?)\\1[^>]*>~is", $html, $matches)) {
                $hrefs = $matches[2];
            }
        }

        $links = [];
        $sampleHosts = [];
        $externalCount = 0;
        $blocked = $code === 202 || $code === 403 || $code === 429
            || preg_match('~captcha|unusual traffic|robot check|verify you are human|consent\\.google~i', $title . ' ' . substr($html, 0, 4000));

        if (!$blocked && $code === 200) {
            foreach ($hrefs as $href) {
                $url = trim(html_entity_decode((string)$href, ENT_QUOTES | ENT_HTML5, 'UTF-8'));
                if ($url === '') continue;

                $url = seed_live_unwrap_search_url($url);
                if ($url === '') continue;

                $host = strtolower((string)parse_url($url, PHP_URL_HOST));
                if ($host === ''
                    || preg_match('~(^|\\.)(google|bing|duckduckgo)\\.com$~i', $host)
                    || preg_match('~(^|\\.)google\\.[a-z.]+$~i', $host)) {
                    continue;
                }

                $externalCount++;
                if (!in_array($host, $sampleHosts, true) && count($sampleHosts) < 6) $sampleHosts[] = $host;
                $links[] = $url;
            }
        }

        $links = array_values(array_unique($links));
        $stats[] = $engine . ' HTTP ' . $code
            . ', finální URL ' . $fetchMeta['final_url']
            . ', ' . $fetchMeta['size_bytes'] . ' B'
            . ', ' . $fetchMeta['duration_ms'] . ' ms'
            . ', anchorů ' . count($hrefs)
            . ', externích ' . $externalCount
            . ', odkazů ' . count($links)
            . ', title ' . mb_substr($title, 0, 70)
            . ($blocked ? ', blokováno' : '')
            . ($sampleHosts ? ', domény ' . implode(',', $sampleHosts) : '');
        foreach ($links as $url) $all[] = $url;
    }

    return [array_slice(array_values(array_unique($all)), 0, 30), implode('; ', $stats)];
}

function seed_live_norm(string $s): string
{
    return mb_substr(mb_strtolower(preg_replace('/\s+/u', ' ', trim($s)) ?? trim($s)), 0, 255);
}

/**
 * Reuses or creates a verified city in the shared production cities table.
 * A country-scoped advisory lock prevents two seed workers creating the same city.
 */
function seed_live_city(int $job, string $cityName, ?string $countryCode): int
{
    static $cache = [];
    $cityName = trim(preg_replace('/\s+/u', ' ', $cityName) ?? $cityName);
    $cityName = mb_substr($cityName, 0, 100);
    $countryCode = is_string($countryCode) ? strtoupper(trim($countryCode)) : '';
    if ($cityName === '') return 0;
    if (!preg_match('/^[A-Z]{2}$/', $countryCode)) {
        seed_live_log($job, 'warning', 'Město nebylo vloženo: chybí jednoznačný ISO kód státu (' . $cityName . ').');
        return 0;
    }
    $countryId = (int)q('SELECT id FROM ' . tbl('countries') . ' WHERE iso2=? LIMIT 1', [$countryCode])->fetchColumn();
    if ($countryId < 1) {
        seed_live_log($job, 'warning', 'Město nebylo vloženo: neznámý stát ' . $countryCode . ' (' . $cityName . ').');
        return 0;
    }
    $ascii = function_exists('iconv') ? @iconv('UTF-8', 'ASCII//TRANSLIT//IGNORE', $cityName) : false;
    if (!is_string($ascii) || trim($ascii) === '') $ascii = $cityName;
    $ascii = mb_substr(trim(preg_replace('/\s+/u', ' ', $ascii) ?? $ascii), 0, 100);
    $cacheKey = $countryId . ':' . mb_strtolower($ascii);
    if (isset($cache[$cacheKey])) return $cache[$cacheKey];
    $lockName = 'kf_city_' . $countryId . '_' . substr(hash('sha256', mb_strtolower($ascii)), 0, 40);
    if ((int)q('SELECT GET_LOCK(?,5)', [$lockName])->fetchColumn() !== 1) {
        seed_live_log($job, 'warning', 'Město nebylo vloženo: nepodařilo se získat DB zámek (' . $cityName . ', ' . $countryCode . ').');
        return 0;
    }
    try {
        $matches = q(
            'SELECT id FROM ' . tbl('cities') . '
             WHERE country_id=? AND (name_ascii=? OR name COLLATE utf8mb4_unicode_ci = ? COLLATE utf8mb4_unicode_ci)
             ORDER BY CASE WHEN name=? THEN 0 ELSE 1 END, id LIMIT 2',
            [$countryId, $ascii, $cityName, $cityName]
        )->fetchAll();
        if ($matches) {
            $id = (int)$matches[0]['id'];
            if (count($matches) > 1) seed_live_log($job, 'warning', 'V tabulce cities už existuje více shod města ' . $cityName . ' (' . $countryCode . '); použito ID ' . $id . '.');
            $cache[$cacheKey] = $id;
            return $id;
        }
        q('INSERT INTO ' . tbl('cities') . ' (country_id, name, name_ascii) VALUES (?,?,?)', [$countryId, $cityName, $ascii]);
        $id = (int)db()->lastInsertId();
        if ($id < 1) throw new RuntimeException('Po vložení města nebylo vráceno jeho ID.');
        $cache[$cacheKey] = $id;
        seed_live_log($job, 'success', 'DB: nové ověřené město #' . $id . ' – ' . $cityName . ' (' . $countryCode . ').');
        return $id;
    } finally {
        q('SELECT RELEASE_LOCK(?)', [$lockName]);
    }
}

function seed_live_walk_jsonld(mixed $node, array &$out): void
{
    if (!is_array($node)) return;
    $type = $node['@type'] ?? ''; $types = is_array($type) ? $type : [$type];
    if (array_intersect(['Event', 'MusicEvent', 'Festival'], $types)) $out[] = $node;
    foreach ($node as $v) if (is_array($v)) {
        if (array_is_list($v)) foreach ($v as $child) seed_live_walk_jsonld($child, $out);
        else seed_live_walk_jsonld($v, $out);
    }
}

function seed_live_date(string $value): string
{
    if (preg_match('/(?<!\d)(20\d{2})-(\d{1,2})-(\d{1,2})(?!\d)/',$value,$m)) {
        return checkdate((int)$m[2],(int)$m[3],(int)$m[1]) ? sprintf('%04d-%02d-%02d',(int)$m[1],(int)$m[2],(int)$m[3]) : '';
    }
    if (preg_match('/(?<!\d)(\d{1,2})\.\s*(\d{1,2})\.\s*(20\d{2})(?!\d)/',$value,$m)) {
        return checkdate((int)$m[2],(int)$m[1],(int)$m[3]) ? sprintf('%04d-%02d-%02d',(int)$m[3],(int)$m[2],(int)$m[1]) : '';
    }
    return '';
}

function seed_live_country(string $value, ?string $fallback): ?string
{
    $v=mb_strtolower(trim($value));
    if(preg_match('/^[a-z]{2}$/i',$v)) return strtoupper($v);
    $map=['čr'=>'CZ','česko'=>'CZ','česká republika'=>'CZ','czechia'=>'CZ','czech republic'=>'CZ',
      'slovensko'=>'SK','slovenská republika'=>'SK','slovakia'=>'SK','německo'=>'DE','germany'=>'DE',
      'polsko'=>'PL','poland'=>'PL','rakousko'=>'AT','austria'=>'AT'];
    return $map[$v] ?? $fallback;
}

function seed_live_events(string $html, string $pageUrl, string $bandName, ?string $country): array
{
    $out=[];
    if(preg_match_all('~<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>~is',$html,$scripts)){
        foreach($scripts[1] as $json){
            $data=json_decode(html_entity_decode(trim($json),ENT_QUOTES|ENT_HTML5,'UTF-8'),true);
            $found=[]; if(is_array($data)) seed_live_walk_jsonld($data,$found);
            foreach($found as $ev) $out[]=$ev;
        }
    }
    if(!class_exists(DOMDocument::class)) return $out;
    $dom=new DOMDocument();$old=libxml_use_internal_errors(true);$dom->loadHTML('<?xml encoding="UTF-8">'.$html);libxml_clear_errors();libxml_use_internal_errors($old);
    $xp=new DOMXPath($dom);$host=strtolower((string)parse_url($pageUrl,PHP_URL_HOST));
    if(str_contains($host,'bandzone.cz')){
        foreach($xp->query('//time[@datetime or @data-date] | //*[@data-start-date]')?:[] as $node){
            $raw=$node->getAttribute('datetime')?:$node->getAttribute('data-date')?:$node->getAttribute('data-start-date');
            $date=seed_live_date($raw);if(!$date)continue;
            $box=$node;for($i=0;$i<5&&$box->parentNode;$i++){$box=$box->parentNode;}
            $anchors=$xp->query('.//a[@href]',$box);$best=null;$bestText='';
            foreach($anchors?:[] as $a){$txt=trim(preg_replace('/\s+/u',' ',$a->textContent));if(mb_strlen($txt)>mb_strlen($bestText)){$best=$a;$bestText=$txt;}}
            if(!$best)continue;
            $context=trim(preg_replace('/\s+/u',' ',$box->textContent));
            $combined=$bestText.' '.$context.' '.$best->getAttribute('title').' '.$best->getAttribute('data-title');
            if(mb_stripos($combined,$bandName)===false)continue;
            if(!preg_match('/,\s*([^,]{2,70}),\s*(ČR|Česko|Česká republika|Slovensko|Slovakia|Czechia)(?:\s|$)/iu',$combined,$m))continue;
            $city=trim($m[1]);$iso=seed_live_country($m[2],$country);if(!$city||!$iso)continue;
            $title=trim($best->getAttribute('title')?:$best->getAttribute('data-title')?:$bestText);
            $url=$best->getAttribute('href');if(!preg_match('~^https?://~i',$url))$url='https://bandzone.cz'.(str_starts_with($url,'/')?$url:'/'.$url);
            $out[]=['@type'=>'MusicEvent','name'=>$title?:$bandName,'startDate'=>$date,'endDate'=>$date,'url'=>$url,
              'location'=>['name'=>'','address'=>['addressLocality'=>$city,'addressCountry'=>$iso]]];
        }
    } elseif(str_contains($host,'darkzin.cz')){
        foreach($xp->query('//table//tr')?:[] as $row){
            $cells=$xp->query('./td|./th',$row);if(!$cells||$cells->length<4)continue;
            $date=seed_live_date($cells->item(0)->textContent);if(!$date)continue;
            $title=trim(preg_replace('/\s+/u',' ',$cells->item(1)->textContent));
            $venue=trim(preg_replace('/\s+/u',' ',$cells->item(2)->textContent));
            $city=trim(preg_replace('/\s+/u',' ',$cells->item(3)->textContent));
            $countryText=$cells->length>4?trim($cells->item(4)->textContent):'';
            $iso=seed_live_country($countryText,$country);if(!$title||!$city||!$iso)continue;
            $anchor=$xp->query('.//a[@href]',$cells->item(1))->item(0);
            $url=$anchor?$anchor->getAttribute('href'):$pageUrl;
            if(!preg_match('~^https?://~i',$url))$url='https://darkzin.cz/'.ltrim($url,'/');
            $out[]=['@type'=>str_contains(mb_strtolower($title),'fest')?'Festival':'MusicEvent','name'=>$title,
              'startDate'=>$date,'endDate'=>$date,'url'=>$url,
              'location'=>['name'=>$venue,'address'=>['addressLocality'=>$city,'addressCountry'=>$iso]]];
        }
    }
    return $out;
}

function seed_live_name(mixed $v): string
{
    return is_string($v) ? trim($v) : (is_array($v) ? trim((string)($v['name'] ?? '')) : '');
}

function seed_live_source(int $job, string $url, string $html, int $http): int
{
    $hash = hash('sha256', $url); $host = (string)parse_url($url, PHP_URL_HOST);
    $title = '';
    if (preg_match('~<title[^>]*>(.*?)</title>~is', $html, $m)) $title = trim(html_entity_decode(strip_tags($m[1]), ENT_QUOTES | ENT_HTML5, 'UTF-8'));
    q('INSERT IGNORE INTO ' . seed_table('seed_sources') . ' (job_id,url,url_hash,domain,title,source_type,accessed_at,http_status,content_hash,page_excerpt)
       VALUES (?,?,?,?,?,?,?,?,?,?)',
       [$job, mb_substr($url,0,2048), $hash, mb_substr($host,0,255), $title ?: null, 'web', time(), $http,
        $html !== '' ? hash('sha256',$html) : null, $html !== '' ? mb_substr(trim(strip_tags($html)),0,1800) : null]);
    return (int)q('SELECT id FROM ' . seed_table('seed_sources') . ' WHERE job_id=? AND url_hash=?',[$job,$hash])->fetchColumn();
}

function seed_live_band(int $job, string $name, ?string $country, ?int $genreId = null, ?string $cityName = null, ?string $cityCountry = null): int
{
    if ($name === '') return 0;
    $cityId = ($cityName !== null && trim($cityName) !== '' && $cityCountry !== null)
        ? seed_live_city($job, $cityName, $cityCountry)
        : 0;
    if ($genreId !== null && $genreId > 0) {
        $validGenre = q('SELECT id FROM ' . tbl('genres') . ' WHERE id=? LIMIT 1', [$genreId])->fetchColumn();
        if ($validGenre === false) $genreId = null;
    } else {
        $genreId = null;
    }
    $norm = seed_live_norm($name);
    $id = q('SELECT id FROM ' . seed_table('seed_bands') . ' WHERE name_normalized=? AND country_code <=> ? ORDER BY id LIMIT 1', [$norm, $country])->fetchColumn();
    if ($id !== false) {
        if ($genreId !== null) q('UPDATE ' . seed_table('seed_bands') . ' SET genre_id=COALESCE(genre_id,?) WHERE id=?', [$genreId, (int)$id]);
        if ($cityId > 0) q('UPDATE ' . seed_table('seed_bands') . ' SET city_id=COALESCE(city_id,?) WHERE id=?', [$cityId, (int)$id]);
        return (int)$id;
    }

    if ($country !== null && $country !== '') {
        $matched = q(
            'SELECT b.id FROM ' . tbl('bands') . ' b
             JOIN ' . tbl('cities') . ' c ON c.id=b.city_id
             JOIN ' . tbl('countries') . ' co ON co.id=c.country_id
             WHERE b.name=? AND co.iso2=? ORDER BY b.id LIMIT 1',
            [$name, $country]
        )->fetchColumn();
        $matchedId = $matched !== false ? (int)$matched : null;
    } else {
        $matches = q('SELECT id FROM ' . tbl('bands') . ' WHERE name=? ORDER BY id LIMIT 2', [$name])->fetchAll();
        $matchedId = count($matches) === 1 ? (int)$matches[0]['id'] : null;
    }
    q('INSERT INTO ' . seed_table('seed_bands') . ' (name,name_normalized,country_code,city_id,genre_id,confidence,status,matched_band_id,created_at) VALUES (?,?,?,?,?,?,?,?,?)',
      [mb_substr($name,0,255), $norm, $country, $cityId ?: null, $genreId, $matchedId ? 1.0 : 0.65, 'pending', $matchedId, time()]);
    $id = (int)db()->lastInsertId();
    seed_live_log($job, 'success', 'DB: uložen návrh kapely #' . $id . ($matchedId ? ' (existující #' . $matchedId . ')' : '') . ' – ' . $name);
    return $id;
}

function seed_live_save_event(int $job, int $source, array $ev, string $url, string $band, ?string $country, int $fromYear, int $toYear): bool
{
    $country = is_string($country) && preg_match('/^[A-Z]{2}$/i', $country) ? strtoupper($country) : null;
    $name = seed_live_name($ev['name'] ?? '');
    $start = (string)($ev['startDate'] ?? ''); $end = (string)($ev['endDate'] ?? $start);
    $from = preg_match('/^\d{4}-\d{2}-\d{2}/',$start) ? substr($start,0,10) : '';
    $to = preg_match('/^\d{4}-\d{2}-\d{2}/',$end) ? substr($end,0,10) : $from;
    if ($name === '' || !preg_match('/^\d{4}-\d{2}-\d{2}$/',$from) || !checkdate((int)substr($from,5,2),(int)substr($from,8,2),(int)substr($from,0,4))) return false;
    $year = (int)substr($from,0,4); if ($year < $fromYear || $year > $toYear) return false;
    if ($to === '' || $to < $from) $to = $from;
    $loc = $ev['location'] ?? []; $venueName = seed_live_name($loc);
    $city = is_array($loc) && is_array($loc['address'] ?? null) ? trim((string)($loc['address']['addressLocality'] ?? '')) : '';
    $addr = is_array($loc['address'] ?? null) ? $loc['address'] : [];
    $countryVal = $addr['addressCountry'] ?? $country;
    if (is_array($countryVal)) $countryVal = $countryVal['name'] ?? $country;
    $iso = is_string($countryVal) ? seed_live_country($countryVal, $country) : $country;
    if ($iso === null || !preg_match('/^[A-Z]{2}$/i', $iso)) $iso = $country;
    $iso = is_string($iso) ? strtoupper($iso) : null;
    $cityId = $city !== '' ? seed_live_city($job, $city, $iso) : 0;
    $venueId = 0;
    if ($venueName !== '') {
        $matchedId = null;
        $v = q('SELECT id FROM ' . seed_table('seed_venues') . ' WHERE name_normalized=? AND city <=> ? AND country_code <=> ? ORDER BY id LIMIT 1',
            [seed_live_norm($venueName), $city ?: null, $iso])->fetchColumn();
        if ($v !== false) {
            $venueId = (int)$v;
            if ($cityId > 0) q('UPDATE ' . seed_table('seed_venues') . ' SET city_id=COALESCE(city_id,?) WHERE id=?', [$cityId, $venueId]);
        } else {
            if ($cityId > 0) {
                $matched = q('SELECT v.id FROM ' . tbl('venues') . ' v WHERE v.name=? AND v.city_id=? ORDER BY v.id LIMIT 1', [$venueName, $cityId])->fetchColumn();
                $matchedId = $matched !== false ? (int)$matched : null;
            } elseif ($iso !== null && $iso !== '') {
                $matches = q(
                    'SELECT v.id FROM ' . tbl('venues') . ' v
                     JOIN ' . tbl('cities') . ' c ON c.id=v.city_id
                     JOIN ' . tbl('countries') . ' co ON co.id=c.country_id
                     WHERE v.name=? AND c.name=? AND co.iso2=? ORDER BY v.id LIMIT 2',
                    [$venueName, $city, $iso]
                )->fetchAll();
                $matchedId = count($matches) === 1 ? (int)$matches[0]['id'] : null;
            }
            $geo = is_array($loc['geo'] ?? null) ? $loc['geo'] : [];
            q('INSERT INTO ' . seed_table('seed_venues') . ' (name,name_normalized,country_code,city_id,city,address,latitude,longitude,confidence,status,matched_venue_id,created_at) VALUES (?,?,?,?,?,?,?,?,?,?,?,?)',
              [mb_substr($venueName,0,255), seed_live_norm($venueName), $iso, $cityId ?: null, $city ?: null,
               mb_substr((string)($addr['streetAddress'] ?? ''),0,255),
               isset($geo['latitude']) ? (float)$geo['latitude'] : null,
               isset($geo['longitude']) ? (float)$geo['longitude'] : null,
               $matchedId ? 1.0 : 0.65, 'pending', $matchedId, time()]);
            $venueId = (int)db()->lastInsertId();
            seed_live_log($job, 'success', 'DB: uložen návrh místa #' . $venueId . ($matchedId ? ' (existující #' . $matchedId . ')' : '') . ' – ' . $venueName);
        }
    }
    $existing = q('SELECT id FROM ' . seed_table('seed_events') . ' WHERE name=? AND date_from=? AND city <=> ? AND country_code <=> ? ORDER BY id LIMIT 1',
      [mb_substr($name,0,255), $from, $city ?: null, $iso])->fetchColumn();
    if ($existing !== false) {
        $eventId = (int)$existing;
        if ($venueId) q('UPDATE ' . seed_table('seed_events') . ' SET venue_id=COALESCE(venue_id,?) WHERE id=?', [$venueId, $eventId]);
        if ($cityId > 0) q('UPDATE ' . seed_table('seed_events') . ' SET city_id=COALESCE(city_id,?) WHERE id=?', [$cityId, $eventId]);
        seed_live_log($job, 'info', 'Duplicitní seed akce #' . $eventId . ' – připojen další zdroj: ' . $name);
    } else {
        $desc = trim(strip_tags((string)($ev['description'] ?? '')));
        $official = (string)($ev['url'] ?? $url);
        if (!filter_var($official, FILTER_VALIDATE_URL)) $official = $url;
        $cityName = $city ?: '';
        if ($cityId > 0) {
            $matches = q('SELECT e.id FROM ' . tbl('events') . ' e WHERE e.name=? AND e.date_from=? AND e.city_id=? ORDER BY e.id LIMIT 2',
                [mb_substr($name,0,160), $from, $cityId])->fetchAll();
        } else {
            $matches = q(
                'SELECT e.id FROM ' . tbl('events') . ' e
                 JOIN ' . tbl('cities') . ' c ON c.id=e.city_id
                 JOIN ' . tbl('countries') . ' co ON co.id=c.country_id
                 WHERE e.name=? AND e.date_from=? AND c.name=? AND (? IS NULL OR co.iso2=?)
                 ORDER BY e.id LIMIT 2',
                [mb_substr($name,0,160), $from, $cityName, $iso, $iso]
            )->fetchAll();
        }
        $matchedId = count($matches) === 1 ? (int)$matches[0]['id'] : null;
        $startTime = preg_match('/T(\\d{2}:\\d{2})(?::\\d{2})?/', $start, $tm) ? $tm[1] . ':00' : null;
        q('INSERT INTO ' . seed_table('seed_events') . ' (job_id,name,event_type,date_from,date_to,time_start,country_code,city_id,city,venue_id,description,official_url,confidence,status,matched_event_id,created_at)
          VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)',
          [$job, mb_substr($name,0,255), (str_contains(strtolower((string)($ev['@type'] ?? '')),'festival') ? 'festival' : 'concert'),
           $from, $to, $startTime, $iso, $cityId ?: null, $city ? mb_substr($city,0,150) : null, $venueId ?: null,
           $desc ? mb_substr($desc,0,5000) : null, mb_substr($official,0,1000), $matchedId ? 1.0 : 0.65,
           'pending', $matchedId, time()]);
        $eventId = (int)db()->lastInsertId();
        seed_live_log($job, 'success', 'DB: uložen návrh akce #' . $eventId . ($matchedId ? ' (existující #' . $matchedId . ')' : '') . ' – ' . $from . ' – ' . $name);
    }
    q('INSERT IGNORE INTO ' . seed_table('seed_source_links') . ' (source_id,event_id,field_name,evidence) VALUES (?,?,?,?)',[$source,$eventId,'event',$url]);
    $performers=$ev['performer'] ?? []; if (!is_array($performers)) $performers=[$performers];
    $bandIds=[]; $performerMeta=[];
    foreach ($performers as $p) {
        $n = seed_live_name($p);
        if ($n !== '') {
            $bandCountry = null;
            if (is_array($p) && preg_match('/^[A-Z]{2}$/i', (string)($p['country_iso2'] ?? ''))) {
                $bandCountry = strtoupper((string)$p['country_iso2']);
            } elseif (seed_live_norm($n) === seed_live_norm($band)) {
                $bandCountry = $country;
            }
            $genreId = is_array($p) && isset($p['genre_id']) ? (int)$p['genre_id'] : null;
            $bandCity = is_array($p) ? trim((string)($p['city'] ?? '')) : '';
            $bandCityCountry = is_array($p) && preg_match('/^[A-Z]{2}$/i', (string)($p['city_country_iso2'] ?? ''))
                ? strtoupper((string)$p['city_country_iso2']) : null;
            $bandId = seed_live_band($job, $n, $bandCountry, $genreId, $bandCity !== '' ? $bandCity : null, $bandCityCountry);
            $bandIds[] = $bandId;
            $playTime = is_array($p) ? trim((string)($p['time_play'] ?? '')) : '';
            if (!preg_match('/^\d{1,2}:\d{2}$/', $playTime)) $playTime = '';
            $performerMeta[$bandId] = [
                'role' => is_array($p) && !empty($p['role']) ? mb_substr((string)$p['role'], 0, 30) : 'performer',
                'sort_order' => is_array($p) ? max(0, (int)($p['sort_order'] ?? 0)) : 0,
                'time_play' => $playTime !== '' ? $playTime . ':00' : null,
            ];
        }
    }
    if (!$bandIds && $band!=='') $bandIds[]=seed_live_band($job,$band,$iso);
    foreach (array_unique(array_filter($bandIds)) as $bid) {
        $meta = $performerMeta[$bid] ?? ['role'=>'performer','sort_order'=>0,'time_play'=>null];
        q('INSERT INTO ' . seed_table('seed_event_bands') . ' (event_id,band_id,role,sort_order,time_play) VALUES (?,?,?,?,?)
           ON DUPLICATE KEY UPDATE time_play=COALESCE(VALUES(time_play),time_play)',
          [$eventId,$bid,$meta['role'],$meta['sort_order'],$meta['time_play']]);
        q('INSERT IGNORE INTO ' . seed_table('seed_source_links') . ' (source_id,band_id,field_name,evidence) VALUES (?,?,?,?)',[$source,$bid,'performer',$band]);
    }
    if ($venueId) q('INSERT IGNORE INTO ' . seed_table('seed_source_links') . ' (source_id,venue_id,field_name,evidence) VALUES (?,?,?,?)',[$source,$venueId,'location',$venueName]);
    return true;
}

function seed_process_step(int $jobId): never
{
    seed_admin_guard();
    header('Content-Type: application/json; charset=utf-8'); header('Cache-Control: no-store');
    foreach (['seed_jobs','seed_logs','seed_sources','seed_source_links','seed_events','seed_bands','seed_venues','seed_event_bands'] as $t)
        if (!seed_table_exists($t)) { http_response_code(503); echo json_encode(['error'=>'Seed DB není aktualizována. Spusť instalátor.']); exit; }
    $lock='kf_seed_'.$jobId;
    if ((int)q('SELECT GET_LOCK(?,0)',[$lock])->fetchColumn()!==1) { echo json_encode(['busy'=>true]); exit; }
    try {
        $job=q('SELECT * FROM '.seed_table('seed_jobs').' WHERE id=?',[$jobId])->fetch();
        if (!$job) { http_response_code(404); echo json_encode(['error'=>'Úloha nebyla nalezena.']); exit; }
        if (in_array($job['status'],['completed','error','cancelled'],true)) { echo json_encode(['done'=>true,'status'=>$job['status'],'message'=>(string)($job['error_message'] ?? '')]); exit; }
        $s=json_decode((string)($job['search_state'] ?? ''),true);
        if (!is_array($s)) $s=['qi'=>0,'urls'=>[],'seen'=>[],'events'=>0,'band'=>0];
        $name=(string)$job['band_name']; $country=$job['country_code']!==null?(string)$job['country_code']:null;
        $yf=(int)$job['year_from']; $yt=(int)$job['year_to']; $queries=[];
        for($y=$yf;$y<=$yt;$y++) {
            // Obecné dotazy bez site: omezení; relevantní weby vybírají vyhledávače.
            foreach (['koncerty','koncert','festival','turné','tour','gigs','live','vystoupení'] as $term) {
                $queries[]='"'.$name.'" '.$term.' '.$y;
            }
        }
        if (empty($s['band'])) {
            $matched=(int)(q('SELECT id FROM '.tbl('bands').' WHERE name COLLATE utf8mb4_unicode_ci=? ORDER BY id LIMIT 1',[$name])->fetchColumn() ?: 0);
            $s['band']=seed_live_band($jobId,$name,$country);
            if ($matched) q('UPDATE '.seed_table('seed_bands').' SET matched_band_id=? WHERE id=?',[$matched,$s['band']]);
            seed_live_log($jobId,'info','Začátek procházení '.$name.' · roky '.$yf.'–'.$yt);
            foreach (['https://www.bing.com/','https://html.duckduckgo.com/html/','https://www.google.com/','https://bandzone.cz/'] as $probe) {
                [$pb,$pc,$pm]=seed_live_fetch($probe,3);
                seed_live_log($jobId,$pc>=200&&$pc<400?'info':'warning','Test spojení: požadavek '.$probe.' → HTTP '.$pc.', finální URL '.$pm['final_url'].', '.$pm['size_bytes'].' B, '.$pm['duration_ms'].' ms');
            }
        }
        $message=''; $abort='';
        if (!$s['urls'] && $s['qi']<count($queries)) {
            $query=$queries[$s['qi']++]; seed_live_log($jobId,'info','Hledám: '.$query);
            [$links,$searchStats]=seed_live_search($query);
            foreach($links as $u) {
                if(empty($s['seen'][$u]) && !in_array($u,$s['urls'],true)) $s['urls'][]=$u;
            }
            $s['empty']=$links ? 0 : (int)($s['empty'] ?? 0)+1;
            $message='Vyhledávače: '.$searchStats.'. Celkem unikátních odkazů: '.count($links);
            if ((int)$s['empty']>=3 && !$s['seen'] && !$s['urls']) {
                $abort='Vyhledávače nevrátily žádné odkazy ve 3 dotazech za sebou ('.$searchStats.'). Server nemá odchozí přístup, nebo vyhledávače jeho požadavky blokují.';
            }
            q('UPDATE '.seed_table('seed_jobs').' SET search_iterations=?,started_at=COALESCE(started_at,?),status=? WHERE id=?',[$s['qi'],time(),'running',$jobId]);
            seed_live_log($jobId,'info',$message);
        } elseif ($s['urls']) {
            $url=array_shift($s['urls']); $s['seen'][$url]=1;
            seed_live_log($jobId,'info','Procházím: '.$url);
            [$html,$http,$fetchMeta]=seed_live_fetch($url);
            q('UPDATE '.seed_table('seed_jobs').' SET pages_visited=pages_visited+1 WHERE id=?',[$jobId]);
            $finalUrl=(string)$fetchMeta['final_url'];
            $source=seed_live_source($jobId,$finalUrl,$html,$http);
            seed_live_log($jobId,$http>=200&&$http<400?'info':'warning','Načtení URL: požadavek '.$url.' → HTTP '.$http.', finální URL '.$finalUrl.', '.$fetchMeta['size_bytes'].' B, '.$fetchMeta['duration_ms'].' ms. Zdroj #'.$source);
            $found=0;
            if ($html!=='' && $http>=200 && $http<400) {
                foreach(seed_live_events($html,$finalUrl,$name,$country) as $ev) if(seed_live_save_event($jobId,$source,$ev,$url,$name,$country,$yf,$yt)) $found++;
            }
            if($found) { $s['events']+=$found; q('UPDATE '.seed_table('seed_jobs').' SET events_found=events_found+? WHERE id=?',[$found,$jobId]); }
            seed_live_log($jobId,'info','Strukturované události: '.$found);
            $message='Zpracována stránka: '.$url;
        }
        $done=$abort!=='' || (!$s['urls'] && $s['qi']>=count($queries));
        $final=$abort!=='' ? 'error' : 'completed';
        q('UPDATE '.seed_table('seed_jobs').' SET search_state=?,status=?,error_message=?,finished_at=? WHERE id=?',
          [json_encode($s,JSON_UNESCAPED_UNICODE|JSON_UNESCAPED_SLASHES),$done?$final:'running',$abort!==''?$abort:null,$done?time():null,$jobId]);
        if($abort!=='') { seed_live_log($jobId,'error',$abort); $message=$abort; }
        elseif($done) seed_live_log($jobId,(int)$s['events']>0?'success':'warning','Dokončeno. Stránek: '.count($s['seen']).', nalezených akcí: '.(int)$s['events'].'.');
        $logs=q('SELECT id,level,message,created_at FROM '.seed_table('seed_logs').' WHERE job_id=? ORDER BY id DESC LIMIT 100',[$jobId])->fetchAll();
        echo json_encode(['done'=>$done,'status'=>$done?$final:'running','message'=>$message,'queries_done'=>$s['qi'],'queries_total'=>count($queries),
          'pages'=>count($s['seen']),'events'=>$s['events'],'logs'=>array_reverse($logs)],JSON_UNESCAPED_UNICODE|JSON_UNESCAPED_SLASHES);
        exit;
    } catch(Throwable $e) {
        q('UPDATE '.seed_table('seed_jobs').' SET status=?,error_message=?,finished_at=? WHERE id=?',['error',mb_substr($e->getMessage(),0,3500),time(),$jobId]);
        seed_live_log($jobId,'error','Chyba: '.$e->getMessage());
        http_response_code(500); echo json_encode(['error'=>'Seed proces selhal: '.$e->getMessage()]); exit;
    } finally { q('SELECT RELEASE_LOCK(?)',[$lock]); }
}
