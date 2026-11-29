<?php
// claude/seed/runner.php
declare(strict_types=1);

function seed_live_log(int $job, string $level, string $message): void
{
    q('INSERT INTO ' . seed_table('seed_logs') . ' (job_id, level, message, created_at) VALUES (?, ?, ?, ?)',
        [$job, $level, '[JOB #' . $job . '] ' . mb_substr($message, 0, 3900), time()]);
}

function seed_live_fetch(string $url, int $timeout = 8): array
{
    if (!preg_match('~^https?://~i', $url) || strlen($url) > 2048) return ['', 0];
    $host = strtolower((string)parse_url($url, PHP_URL_HOST));
    if ($host === '' || in_array($host, ['localhost', '127.0.0.1'], true)) return ['', 0];
    $headers = "User-Agent: Mozilla/5.0 (compatible; KF-Seed/1.0)\r\nAccept: text/html,application/xhtml+xml,*/*\r\n";
    if (function_exists('curl_init')) {
        $ch = curl_init($url);
        curl_setopt_array($ch, [CURLOPT_RETURNTRANSFER => true, CURLOPT_FOLLOWLOCATION => true, CURLOPT_MAXREDIRS => 3,
            CURLOPT_CONNECTTIMEOUT => 4, CURLOPT_TIMEOUT => $timeout, CURLOPT_USERAGENT => 'Mozilla/5.0 (compatible; KF-Seed/1.0)',
            CURLOPT_ENCODING => '', CURLOPT_HTTPHEADER => ['Accept: text/html,application/xhtml+xml,*/*']]);
        $body = curl_exec($ch); $code = (int)curl_getinfo($ch, CURLINFO_HTTP_CODE); curl_close($ch);
        return [is_string($body) ? mb_substr($body, 0, 2000000) : '', $code];
    }
    $ctx = stream_context_create(['http' => ['timeout' => $timeout, 'ignore_errors' => true, 'header' => $headers]]);
    $body = @file_get_contents($url, false, $ctx); $code = 0;
    foreach (($http_response_header ?? []) as $h) if (preg_match('~^HTTP/\S+\s+(\d{3})~', $h, $m)) $code = (int)$m[1];
    return [is_string($body) ? mb_substr($body, 0, 2000000) : '', $code];
}

function seed_live_search(string $query): array
{
    $endpoint = (string)cfg('seed_research.search_endpoint', 'https://www.bing.com/search');
    [$html, $code] = seed_live_fetch($endpoint . '?' . http_build_query(['q' => $query, 'count' => 10]), 12);
    $links = [];
    if ($html !== '' && class_exists(DOMDocument::class)) {
        $dom = new DOMDocument(); $old = libxml_use_internal_errors(true); $dom->loadHTML('<?xml encoding="UTF-8">' . $html);
        libxml_clear_errors(); libxml_use_internal_errors($old);
        $xp = new DOMXPath($dom);
        foreach ($xp->query('//li[contains(@class,"b_algo")]//h2/a[@href]') ?: [] as $a) {
            $u = trim((string)$a->getAttribute('href'));
            if (preg_match('~^https?://~i', $u) && !str_contains((string)parse_url($u, PHP_URL_HOST), 'bing.com')) $links[] = $u;
        }
    }
    if (!$links && preg_match_all('~<h2[^>]*>\s*<a[^>]+href=["\'](https?://[^"\']+)~i', $html, $m)) $links = $m[1];
    return [array_slice(array_values(array_unique($links)), 0, 8), $code];
}

function seed_live_norm(string $s): string
{
    return mb_substr(mb_strtolower(preg_replace('/\s+/u', ' ', trim($s)) ?? trim($s)), 0, 255);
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

function seed_live_events(string $html): array
{
    $out = [];
    if (preg_match_all('~<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>~is', $html, $m)) {
        foreach ($m[1] as $json) {
            $data = json_decode(html_entity_decode(trim($json), ENT_QUOTES | ENT_HTML5, 'UTF-8'), true);
            if (is_array($data)) seed_live_walk_jsonld($data, $out);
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

function seed_live_band(int $job, string $name, ?string $country): int
{
    if ($name === '') return 0; $norm = seed_live_norm($name);
    $id = q('SELECT id FROM ' . seed_table('seed_bands') . ' WHERE name_normalized=? AND country_code <=> ? ORDER BY id LIMIT 1',[$norm,$country])->fetchColumn();
    if ($id !== false) return (int)$id;
    q('INSERT INTO ' . seed_table('seed_bands') . ' (name,name_normalized,country_code,confidence,status,created_at) VALUES (?,?,?,?,?,?)',
      [mb_substr($name,0,255),$norm,$country,0.65,'pending',time()]);
    $id = (int)db()->lastInsertId(); seed_live_log($job,'success','DB: uložena kapela #'.$id.' – '.$name); return $id;
}

function seed_live_save_event(int $job, int $source, array $ev, string $url, string $band, ?string $country, int $fromYear, int $toYear): bool
{
    $name = seed_live_name($ev['name'] ?? '');
    $start = (string)($ev['startDate'] ?? ''); $end = (string)($ev['endDate'] ?? $start);
    $from = preg_match('/^\d{4}-\d{2}-\d{2}/',$start) ? substr($start,0,10) : '';
    $to = preg_match('/^\d{4}-\d{2}-\d{2}/',$end) ? substr($end,0,10) : $from;
    if ($name === '' || !preg_match('/^\d{4}-\d{2}-\d{2}$/',$from) || !checkdate((int)substr($from,5,2),(int)substr($from,8,2),(int)substr($from,0,4))) return false;
    $year = (int)substr($from,0,4); if ($year < $fromYear || $year > $toYear) return false;
    if ($to === '' || $to < $from) $to = $from;
    $loc = $ev['location'] ?? []; $venueName = seed_live_name($loc);
    $city = is_array($loc) && is_array($loc['address'] ?? null) ? (string)($loc['address']['addressLocality'] ?? '') : '';
    $venueId = 0;
    if ($venueName !== '') {
        $v = q('SELECT id FROM ' . seed_table('seed_venues') . ' WHERE name_normalized=? AND city <=> ? ORDER BY id LIMIT 1',[seed_live_norm($venueName),$city ?: null])->fetchColumn();
        if ($v !== false) $venueId = (int)$v;
        else {
            $addr = is_array($loc['address'] ?? null) ? $loc['address'] : [];
            $countryVal = $addr['addressCountry'] ?? $country;
            if (is_array($countryVal)) $countryVal = $countryVal['name'] ?? $country;
            $iso = is_string($countryVal) && preg_match('/^[A-Z]{2}$/i',$countryVal) ? strtoupper($countryVal) : $country;
            q('INSERT INTO ' . seed_table('seed_venues') . ' (name,name_normalized,country_code,city,address,confidence,status,created_at) VALUES (?,?,?,?,?,?,?,?)',
              [mb_substr($venueName,0,255),seed_live_norm($venueName),$iso,$city ?: null,mb_substr((string)($addr['streetAddress'] ?? ''),0,255),0.65,'pending',time()]);
            $venueId=(int)db()->lastInsertId(); seed_live_log($job,'success','DB: uloženo místo #'.$venueId.' – '.$venueName);
        }
    }
    $existing = q('SELECT id FROM ' . seed_table('seed_events') . ' WHERE name=? AND date_from=? AND city <=> ? ORDER BY id LIMIT 1',
      [mb_substr($name,0,255),$from,$city ?: null])->fetchColumn();
    if ($existing !== false) {
        $eventId=(int)$existing; seed_live_log($job,'info','Duplicitní akce #'.$eventId.' – připojen další zdroj: '.$name);
    } else {
        $desc=trim(strip_tags((string)($ev['description'] ?? ''))); $official=(string)($ev['url'] ?? $url);
        if (!filter_var($official,FILTER_VALIDATE_URL)) $official=$url;
        q('INSERT INTO ' . seed_table('seed_events') . ' (job_id,name,event_type,date_from,date_to,country_code,city,venue_id,description,official_url,confidence,status,created_at)
          VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)',
          [$job,mb_substr($name,0,255),'concert',$from,$to,$country,$city ? mb_substr($city,0,150) : null,$venueId ?: null,
           $desc ? mb_substr($desc,0,5000) : null,mb_substr($official,0,1000),0.65,'pending',time()]);
        $eventId=(int)db()->lastInsertId(); seed_live_log($job,'success','DB: uložena akce #'.$eventId.' – '.$from.' – '.$name);
    }
    q('INSERT IGNORE INTO ' . seed_table('seed_source_links') . ' (source_id,event_id,field_name,evidence) VALUES (?,?,?,?)',[$source,$eventId,'event',$url]);
    $performers=$ev['performer'] ?? []; if (!is_array($performers)) $performers=[$performers];
    $bandIds=[];
    foreach ($performers as $p) { $n=seed_live_name($p); if ($n!=='') $bandIds[]=seed_live_band($job,$n,$country); }
    if (!$bandIds && $band!=='') $bandIds[]=seed_live_band($job,$band,$country);
    foreach (array_unique(array_filter($bandIds)) as $bid) {
        q('INSERT IGNORE INTO ' . seed_table('seed_event_bands') . ' (event_id,band_id,role,sort_order) VALUES (?,?,?,?)',[$eventId,$bid,'performer',0]);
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
        if (in_array($job['status'],['completed','error'],true)) { echo json_encode(['done'=>true,'status'=>$job['status']]); exit; }
        $s=json_decode((string)($job['search_state'] ?? ''),true);
        if (!is_array($s)) $s=['qi'=>0,'urls'=>[],'seen'=>[],'events'=>0,'band'=>0];
        $name=(string)$job['band_name']; $country=$job['country_code']!==null?(string)$job['country_code']:null;
        $yf=(int)$job['year_from']; $yt=(int)$job['year_to']; $queries=[];
        for($y=$yf;$y<=$yt;$y++) {
            $queries[]='"'.$name.'" koncert '.$y;
            $queries[]='site:bandzone.cz "'.$name.'" '.$y.' koncert';
            $queries[]='site:darkzin.cz "'.$name.'" '.$y;
            $queries[]='site:festivaly.eu "'.$name.'" '.$y;
        }
        if (empty($s['band'])) {
            $matched=(int)(q('SELECT id FROM '.tbl('bands').' WHERE name COLLATE utf8mb4_unicode_ci=? ORDER BY id LIMIT 1',[$name])->fetchColumn() ?: 0);
            $s['band']=seed_live_band($jobId,$name,$country);
            if ($matched) q('UPDATE '.seed_table('seed_bands').' SET matched_band_id=? WHERE id=?',[$matched,$s['band']]);
            seed_live_log($jobId,'info','Začátek procházení '.$name.' · roky '.$yf.'–'.$yt);
        }
        $message='';
        if (!$s['urls'] && $s['qi']<count($queries)) {
            $query=$queries[$s['qi']++]; seed_live_log($jobId,'info','Hledám: '.$query);
            [$links,$http]=seed_live_search($query);
            foreach($links as $u) if(empty($s['seen'][$u])) $s['urls'][]=$u;
            $message='Vyhledávání HTTP '.$http.', nalezeno odkazů: '.count($links);
            q('UPDATE '.seed_table('seed_jobs').' SET search_iterations=?,started_at=COALESCE(started_at,?),status=? WHERE id=?',[$s['qi'],time(),'running',$jobId]);
            seed_live_log($jobId,'info',$message);
        } elseif ($s['urls']) {
            $url=array_shift($s['urls']); $s['seen'][$url]=1;
            seed_live_log($jobId,'info','Procházím: '.$url);
            [$html,$http]=seed_live_fetch($url);
            q('UPDATE '.seed_table('seed_jobs').' SET pages_visited=pages_visited+1 WHERE id=?',[$jobId]);
            $source=seed_live_source($jobId,$url,$html,$http);
            seed_live_log($jobId,$http>=200&&$http<400?'info':'warning','Zdroj #'.$source.' HTTP '.$http.' – '.$url);
            $found=0;
            if ($html!=='' && $http>=200 && $http<400) {
                foreach(seed_live_events($html) as $ev) if(seed_live_save_event($jobId,$source,$ev,$url,$name,$country,$yf,$yt)) $found++;
            }
            if($found) { $s['events']+=$found; q('UPDATE '.seed_table('seed_jobs').' SET events_found=events_found+? WHERE id=?',[$found,$jobId]); }
            seed_live_log($jobId,'info','Strukturované události: '.$found);
            $message='Zpracována stránka: '.$url;
        }
        $done=!$s['urls'] && $s['qi']>=count($queries);
        q('UPDATE '.seed_table('seed_jobs').' SET search_state=?,status=?,finished_at=? WHERE id=?',
          [json_encode($s,JSON_UNESCAPED_UNICODE|JSON_UNESCAPED_SLASHES),$done?'completed':'running',$done?time():null,$jobId]);
        if($done) seed_live_log($jobId,'success','Dokončeno. Stránek: '.count($s['seen']).', nalezených akcí: '.(int)$s['events'].'.');
        $logs=q('SELECT id,level,message,created_at FROM '.seed_table('seed_logs').' WHERE job_id=? ORDER BY id DESC LIMIT 100',[$jobId])->fetchAll();
        echo json_encode(['done'=>$done,'status'=>$done?'completed':'running','message'=>$message,'queries_done'=>$s['qi'],'queries_total'=>count($queries),
          'pages'=>count($s['seen']),'events'=>$s['events'],'logs'=>array_reverse($logs)],JSON_UNESCAPED_UNICODE|JSON_UNESCAPED_SLASHES);
        exit;
    } catch(Throwable $e) {
        q('UPDATE '.seed_table('seed_jobs').' SET status=?,error_message=?,finished_at=? WHERE id=?',['error',mb_substr($e->getMessage(),0,3500),time(),$jobId]);
        seed_live_log($jobId,'error','Chyba: '.$e->getMessage());
        http_response_code(500); echo json_encode(['error'=>'Seed proces selhal: '.$e->getMessage()]); exit;
    } finally { q('SELECT RELEASE_LOCK(?)',[$lock]); }
}
