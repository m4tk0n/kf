# Historické změny seed databáze

Tato složka obsahuje pouze původní úpravy logů a běhového checkpointu (`001_seed_logs.sql`, `002_seed_live_runner.sql`).

Nové sloupce a vazby seed entit se definují přímo v základních souborech `claude/seed/sql/`; instalátor zároveň bezpečně doplňuje chybějící referenční sloupce do již existujících tabulek. Samostatné soubory 003–005 byly sloučeny do základních definic a odstraněny.
