# Sereon

Statická stránka sveta Sereon.

- `index.html` – celá stránka
- `content.json` – všetok obsah (upravuje sa cez režim správcu alebo ručne)

## Zapnutie
1. Nahraj oba súbory do koreňa repozitára.
2. Settings → Pages → Deploy from a branch → `main` / `(root)`.

## Režim správcu (grafické úpravy priamo na stránke)
Tlačidlo **Správca** dole → vlož GitHub fine-grained token len pre repozitár `sereon` s oprávnením *Contents: Read and write*
(GitHub → Settings → Developer settings → Fine-grained tokens).

Potom klikni priamo do nadpisu alebo textu a píš. Lišta dole ponúka tučné, kurzívu, nadpis, odrážky, odkaz,
novú stránku, presun v menu a zmazanie. Názov stránky (vľavo hore) sa upravuje kliknutím.
Tlačidlo **Uložiť do GitHubu** zapíše zmeny ako commit do `content.json`.

## Discord widget
Na Discord serveri zapni Server Settings → Widget.
