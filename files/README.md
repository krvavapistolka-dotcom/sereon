# Sereon

Statická stránka sveta Sereon.

- `index.html` – celá stránka
- `content.json` – verejný obsah (len to, čo je zverejnené)

## Zapnutie
1. Nahraj oba súbory do koreňa repozitára `sereon`.
2. Settings → Pages → Deploy from a branch → `main` / `(root)`.

## Skryté časti – súkromný repozitár (odporúčané)
Verejný `content.json` obsahuje len zverejnené časti. Skryté časti sa ukladajú inam:
1. Vytvor na GitHube **súkromný** repozitár `sereon-private` (Private).
2. Pri vytváraní tokenu (Settings → Developer settings → Fine-grained tokens) vyber **oba** repozitáre
   (`sereon` aj `sereon-private`) a pre každý oprávnenie *Contents: Read and write*.
3. Po prihlásení uvidíš v lište „Skryté časti: súkromný repozitár ✓“.

Bez súkromného repozitára sa skryté časti uložia len v prehliadači, v ktorom ich upravuješ.

## Režim správcu
Tlačidlo **Správca** dole → vlož token. Klikni do textu a píš.
- Každá časť má prepínač **Verejné / Skryté**; celú stránku prepína tlačidlo „Stránka: …“.
- Nové stránky a časti sú pôvodne skryté.
- **Uložiť a publikovať** zapíše verejný obsah do `content.json` a plnú verziu do `sereon-private/draft.json`.
- Neuložené zmeny sa držia v prehliadači a po obnovení stránky sa vrátia.

Pozor: už zverejnený text zostáva v histórii commitov verejného repozitára aj po skrytí.
