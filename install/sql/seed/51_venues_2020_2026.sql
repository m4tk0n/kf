-- Výzkum míst, kde v letech 2020–2026 vystupovaly české a slovenské kapely.
-- Zdroje koncertních záznamů: Innersphere, Nahum, Purnama; adresy a kontakty z oficiálních webů a městských/regionálních katalogů.
-- Historické adresy Melodky jsou samostatné provozovny; období je uvedeno v description.
-- GPS je WGS84 ve formátu "zeměpisná šířka, zeměpisná délka". Neověřené údaje zůstávají NULL.
-- Země se odvozuje přes cities.country_id -> countries.iso2.

DROP TEMPORARY TABLE IF EXISTS kf_seed_venues_2020_2026;
CREATE TEMPORARY TABLE kf_seed_venues_2020_2026 (
  name VARCHAR(120) NOT NULL,
  city VARCHAR(120) NOT NULL,
  country CHAR(2) NOT NULL,
  address VARCHAR(255) NULL,
  gps VARCHAR(50) NULL,
  phone VARCHAR(50) NULL,
  url VARCHAR(255) NULL,
  description TEXT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

INSERT INTO kf_seed_venues_2020_2026
(name, city, country, address, gps, phone, url, description)
VALUES
('Melodka', 'Brno', 'CZ', 'Kounicova 685/20', NULL, NULL, 'https://www.melodka.cz', 'Původní provozovna. Klub zde fungoval do konce roku 2023.'),
('Melodka', 'Brno', 'CZ', 'Palackého třída 148', NULL, NULL, 'https://www.melodka.cz', 'Dočasná provozovna od ledna 2024 do října 2025.'),
('Melodka', 'Brno', 'CZ', 'Pisárecká 525/7a', '49.1913998, 16.5649554', '+420 733 669 731', 'https://www.melodka.cz', NULL),
('Modrá Vopice', 'Praha', 'CZ', 'Roh ulic Spojovací a K Žižkovu', '50.099397, 14.493744', NULL, 'https://www.modravopice.cz', NULL),
('Barrák Music Club', 'Ostrava', 'CZ', 'Fügnerova 595/1', NULL, '+420 732 263 084', 'https://www.barrak-club.cz', NULL),
('Divadlo pod Lampou', 'Plzeň', 'CZ', 'Havířská 11', NULL, '+420 378 037 800', 'https://podlampou.cz', NULL),
('Hudební klub Vrátnice', 'Rožnov pod Radhoštěm', 'CZ', '1. máje 1000', '49.4618392, 18.1295161', '+420 733 610 600', 'https://www.vratnice.com', NULL),
('Kotelna', 'Litomyšl', 'CZ', 'Kpt. Jaroše 1129', NULL, '+420 776 278 519', 'https://www.mckotelna.cz', NULL),
('Tyjátr', 'Svitavy', 'CZ', 'Purkyňova 250/17', NULL, '+420 728 738 854', 'https://tyjatrklub.cz', NULL),
('Hard Cafe', 'Karviná', 'CZ', 'Třída Těreškovové 2232/26', NULL, '+420 736 470 026', 'https://hardcafe.cz', NULL),
('Kulisárna Chomutov', 'Chomutov', 'CZ', 'B. Němcové', NULL, '+420 608 926 122', 'https://bandzone.cz/klub/kulisarnachomutov', NULL),
('Nároďák', 'Jaroměř', 'CZ', 'Národní 54', NULL, '+420 739 119 796', 'https://www.narodakjaromer.cz', NULL),
('Club Ponorka', 'Pardubice', 'CZ', 'Jiráskova 29', NULL, '+420 603 260 359', 'https://rcponorka.cz', NULL),
('H-Club', 'Šumperk', 'CZ', 'Rooseveltova 17', NULL, '+420 777 017 097', 'https://www.h-club.eu', NULL),
('Bunkr Rock Club', 'Liberec', 'CZ', 'Tržní náměstí 1385/8', '50.774139, 15.060444', '+420 724 248 081', 'https://bunkrliberec.cz', NULL),
('Rockle Klub', 'České Budějovice', 'CZ', 'Na Sadech 18', '48.9769254, 14.4780321', '+420 722 059 811', NULL, NULL),
('Willax Club', 'Mladá Boleslav', 'CZ', 'Havlíčkova 1307', NULL, NULL, 'https://ukvakose.cz', 'Na koncertních plakátech se objevuje také označení Willax Klub Heineken.'),
('Futurum Music Bar', 'Praha', 'CZ', 'Zborovská 7', NULL, '+420 257 328 571', 'https://futurum.musicbar.cz', NULL),
('Kabinet MÚZ', 'Brno', 'CZ', 'Sukova 49/4', NULL, NULL, 'https://www.kabinetmuz.cz', NULL),
('Falcon Club', 'Klatovy', 'CZ', 'Kpt. Jaroše 118', NULL, '+420 721 611 816', 'https://falconclub.cz', NULL),
('Frankie Rock Club', 'Nitra', 'SK', 'Mostná 42', '48.3151412, 18.0895657', '+421 911 640 520', 'https://www.frankierock.sk', NULL),
('Randal Club', 'Bratislava', 'SK', 'Karpatská 3089/2', NULL, '+421 2 5262 1936', 'https://www.randalclub.eu', NULL),
('Smer Klub 77', 'Žilina', 'SK', 'Romualda Zaymusa 72/8', '49.221554, 18.740007', '+421 940 191 994', 'https://www.smer77.sk', NULL),
('RC Mlyn', 'Vrútky', 'SK', 'Matušovičovský rad 5652', NULL, '+421 905 233 666', 'https://rcmlyn.sk', NULL),
('Rock Fabric', 'Poprad', 'SK', 'Podtatranská 149/7', '49.0565657, 20.2868908', '+421 911 111 453', NULL, NULL),
('Slezskoostravský hrad', 'Ostrava', 'CZ', 'Hradní 1', NULL, '+420 724 150 034', 'https://www.slezskoostravskyhrad.cz', NULL),
('Autokemp Brodský', 'Červený Kostelec', 'CZ', 'U Brodského 1042', '50.4654502, 16.1016313', '+420 498 100 402', 'https://www.campbrodsky.cz', NULL),
('Pevnost Josefov – festivalový areál', 'Jaroměř', 'CZ', '5. května', '50.340428, 15.935361', NULL, 'https://brutalassault.cz', NULL),
('Explosiv', 'Graz', 'AT', 'Bahnhofgürtel 55a', '47.077617, 15.417778', '+43 676 347 8024', 'https://www.explosiv.at', NULL),
('Der Cult', 'Nürnberg', 'DE', 'Dooser Straße 60', NULL, '+49 172 695 3036', 'https://www.der-cult.de', NULL),
('Met-Bar', 'Lenzburg', 'CH', 'Niederlenzerstrasse 29', NULL, NULL, 'https://www.metbar.ch', NULL),
('Metal Cave', 'Warszawa', 'PL', 'Jana Olbrachta 46', NULL, '+48 502 422 266', 'https://metalcave.pl', NULL),
('Hell', 'Diest', 'BE', 'Nijverheidslaan 7', NULL, NULL, 'https://www.helldiest.com', NULL),
('Bannermans', 'Edinburgh', 'GB', '212 Cowgate', NULL, '+44 131 556 3254', 'https://www.bannermanslive.co.uk', NULL),
('Ivory Blacks', 'Glasgow', 'GB', '56 Oswald Street', NULL, NULL, 'https://ivoryblacks.com', NULL),
('Alte Mälzerei', 'Regensburg', 'DE', 'Galgenbergstraße 20', NULL, '+49 941 788810', 'https://www.alte-maelzerei.de', NULL),
('Rockclub Nordbayern', 'Selb', 'DE', 'Vielitz 37', NULL, '+49 170 4837560', 'https://rockclub-nordbayern.de', NULL),
('Yorkshireman', 'Sheffield', 'GB', '10 Arundel Gate', NULL, NULL, NULL, NULL),
('The Dev', 'London', 'GB', '33 Kentish Town Road', NULL, NULL, NULL, NULL),
('Trillians Rock Bar', 'Newcastle upon Tyne', 'GB', '3 Princess Square', NULL, '+44 7710 095238', 'https://trilliansnewcastle.co.uk', NULL),
('Asgaard', 'Gent', 'BE', 'Driebeekstraat 3', NULL, NULL, 'https://www.grimmgent.com', NULL),
('Hedon', 'Zwolle', 'NL', 'Burgemeester Drijbersingel 7', NULL, '+31 38 452 7229', 'https://hedon-zwolle.nl', NULL),
('DVG Club', 'Kortrijk', 'BE', 'Weggevoerdenlaan 5', NULL, NULL, NULL, NULL),
('p.m.k.', 'Innsbruck', 'AT', 'Viaduktbogen 19-20', NULL, '+43 512 908049', 'https://alt.pmk.or.at', NULL),
('Dürer Kert', 'Budapest', 'HU', 'Öböl utca 1', '47.4600214, 19.0573803', NULL, 'https://durerkert.com', NULL),
('Club Nautilus', 'Hodonín', 'CZ', 'Národní třída 263/6', '48.8500849, 17.1278089', '+420 736 403 230', 'https://www.clubnautilus.cz', 'Klub ukončil činnost v dubnu 2026; poslední koncerty se konaly 25. 4. 2026.'),
('Kofola Music Club', 'Krnov', 'CZ', 'Bruntálská 72', '50.0857506, 17.6716270', '+420 603 302 939', 'https://www.kofolamusicclub.cz', NULL),
('Mlýnice', 'Jeseník', 'CZ', 'Lipovská 1337/19a', NULL, '+420 607 686 286', 'https://www.mlynice.eu', NULL),
('Klub Mír', 'Uherské Hradiště', 'CZ', 'náměstí Míru 765', '49.0674094, 17.4668903', '+420 776 882 405', 'https://www.klubmir.cz', NULL),
('Česká 1', 'Kutná Hora', 'CZ', 'Česká 983', NULL, '+420 775 100 070', 'https://www.facebook.com/Ceska1KH', NULL),
('M-klub', 'Valašské Meziříčí', 'CZ', 'Komenského 67/1', NULL, '+420 607 029 949', 'https://mklub.kzvalmez.cz', NULL),
('Rock Depo', 'Velké Meziříčí', 'CZ', 'Novosady 1132/36', NULL, NULL, 'https://www.facebook.com/Rock-Depo', 'Koncert kapely Innersphere doložen 9. 2. 2024; provozovna je nyní označena jako neaktivní.'),
('Woko klub', 'Jablonec nad Nisou', 'CZ', 'Podzimní 686/21', NULL, '+420 775 507 177', 'https://www.wokoklub.cz', NULL)
('Collosseum Club', 'Košice', 'SK', 'Vrátna 639/70', '48.720165, 21.25385', NULL, 'http://www.collosseum.sk', NULL),
('Music Club JIŽÁK', 'Praha', 'CZ', 'Matúškova 831/1', '50.0372422, 14.5151219', '+420 735 168 111', 'https://www.musicclubjizak.cz', NULL),
('Nová Pekáreň', 'Nitra', 'SK', 'Rázusova 2', '48.299595, 18.08145', '+421 905 321 143', 'https://www.novapekaren.sk', NULL),
('Fajtův kopec', 'Velké Meziříčí', 'CZ', 'Fajtův kopec 1741', '49.3600982, 16.0261804', NULL, 'https://www.fajtfest.com', NULL),
('Letní parket Ostrov', 'Týnec nad Labem', 'CZ', 'Bělohorská', '50.037685, 15.3524038', NULL, NULL, NULL),
('Areál bývalého koupaliště Tachov', 'Tachov', 'CZ', 'U Náhonu 1411', '49.7967151, 12.6272254', NULL, NULL, NULL),
('Výstaviště Zahrada Čech', 'Litoměřice', 'CZ', 'Na Vinici 948/13', '50.5350736, 14.1520984', '+420 416 732 805', 'https://www.mkz-ltm.cz/zahradacech', NULL)

-- Doplnění měst, která v aktuálním seznamu cities ještě nejsou.
INSERT IGNORE INTO `{prefix}cities` (country_id, name, name_ascii)
SELECT co.id, src.city, src.name_ascii
FROM (
  SELECT 'Rožnov pod Radhoštěm' AS city, 'Roznov pod Radhostem' AS name_ascii, 'CZ' AS country
  UNION ALL SELECT 'Karviná', 'Karvina', 'CZ'
  UNION ALL SELECT 'Šumperk', 'Sumperk', 'CZ'
  UNION ALL SELECT 'Mladá Boleslav', 'Mlada Boleslav', 'CZ'
  UNION ALL SELECT 'Klatovy', 'Klatovy', 'CZ'
  UNION ALL SELECT 'Teplice', 'Teplice', 'CZ'
  UNION ALL SELECT 'Pardubice', 'Pardubice', 'CZ'
  UNION ALL SELECT 'Červený Kostelec', 'Cerveny Kostelec', 'CZ'
  UNION ALL SELECT 'Graz', 'Graz', 'AT'
  UNION ALL SELECT 'Nürnberg', 'Nurnberg', 'DE'
  UNION ALL SELECT 'Lenzburg', 'Lenzburg', 'CH'
  UNION ALL SELECT 'Warszawa', 'Warszawa', 'PL'
  UNION ALL SELECT 'Diest', 'Diest', 'BE'
  UNION ALL SELECT 'Edinburgh', 'Edinburgh', 'GB'
  UNION ALL SELECT 'Glasgow', 'Glasgow', 'GB'
  UNION ALL SELECT 'Regensburg', 'Regensburg', 'DE'
  UNION ALL SELECT 'Selb', 'Selb', 'DE'
  UNION ALL SELECT 'Sheffield', 'Sheffield', 'GB'
  UNION ALL SELECT 'Newcastle upon Tyne', 'Newcastle upon Tyne', 'GB'
  UNION ALL SELECT 'London', 'London', 'GB'
  UNION ALL SELECT 'Gent', 'Gent', 'BE'
  UNION ALL SELECT 'Zwolle', 'Zwolle', 'NL'
  UNION ALL SELECT 'Kortrijk', 'Kortrijk', 'BE'
  UNION ALL SELECT 'Innsbruck', 'Innsbruck', 'AT'
  UNION ALL SELECT 'Budapest', 'Budapest', 'HU'
  UNION ALL SELECT 'Krnov', 'Krnov', 'CZ'
  UNION ALL SELECT 'Jeseník', 'Jesenik', 'CZ'
  UNION ALL SELECT 'Kutná Hora', 'Kutna Hora', 'CZ'
  UNION ALL SELECT 'Velké Meziříčí', 'Velke Mezirici', 'CZ'
  UNION ALL SELECT 'Jablonec nad Nisou', 'Jablonec nad Nisou', 'CZ'
  UNION ALL SELECT 'Týnec nad Labem', 'Tynec nad Labem', 'CZ'
  UNION ALL SELECT 'Tachov', 'Tachov', 'CZ'
) AS src
JOIN `{prefix}countries` co ON co.iso2 = src.country;

-- Aktualizace doplňujících údajů u záznamů, které již existují v předchozím seedu.
UPDATE `{prefix}venues` v
JOIN `{prefix}cities` c ON c.id = v.city_id
JOIN `{prefix}countries` co ON co.id = c.country_id
JOIN kf_seed_venues_2020_2026 src
  ON src.name = v.name AND src.city = c.name AND src.country = co.iso2
  AND (src.address <=> v.address)
SET
  v.gps = COALESCE(src.gps, v.gps),
  v.phone = COALESCE(src.phone, v.phone),
  v.url = COALESCE(src.url, v.url),
  v.description = COALESCE(src.description, v.description);

-- Vložení nových fyzických provozoven. Stejný klub na jiné adrese je samostatný záznam.
INSERT INTO `{prefix}venues`
(name, city_id, address, gps, phone, url, description, created_at)
SELECT src.name, c.id, src.address, src.gps, src.phone, src.url, src.description, UNIX_TIMESTAMP()
FROM kf_seed_venues_2020_2026 src
JOIN `{prefix}countries` co ON co.iso2 = src.country
JOIN `{prefix}cities` c ON c.country_id = co.id AND c.name = src.city
WHERE NOT EXISTS (
  SELECT 1 FROM `{prefix}venues` existing
  WHERE existing.name = src.name AND existing.city_id = c.id
    AND (existing.address <=> src.address)
);

DROP TEMPORARY TABLE IF EXISTS kf_seed_venues_2020_2026;
