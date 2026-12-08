# Sereon

Statická stránka sveta Sereon.

- `index.html` – celá stránka
- `content.json` – verejný obsah (len viditeľné podstránky)

## Zapnutie
1. Nahraj oba súbory do koreňa repozitára `sereon`.
2. Settings → Pages → Deploy from a branch → `main` / `(root)`.

## Skryté podstránky – súkromný repozitár (odporúčané)
Verejný `content.json` obsahuje len viditeľné podstránky. Skryté sa ukladajú inam:
1. Vytvor na GitHube **súkromný** repozitár `sereon-private` (Private).
2. Pri vytváraní tokenu (Settings → Developer settings → Fine-grained tokens) vyber **oba** repozitáre
   (`sereon` aj `sereon-private`) a pre každý oprávnenie *Contents: Read and write*.
3. Po prihlásení uvidíš v lište „Skryté podstránky: súkromný repozitár ✓“.

Bez súkromného repozitára sa skryté podstránky uložia len v prehliadači, v ktorom ich upravuješ.

## Režim správcu
Tlačidlo **Správca** dole → vlož token. Vidíš všetky podstránky v menu (skryté s 🔒), klikni do textu a píš.
- Tlačidlo **Podstránka: …** prepína, či je podstránka pre návštevníkov viditeľná alebo skrytá.
- Nové podstránky sú pôvodne skryté.
- **Uložiť a publikovať** zapíše viditeľné podstránky do `content.json` a všetko do `sereon-private/draft.json`.
- Neuložené zmeny sa držia v prehliadači a po obnovení stránky sa vrátia.

Pozor: už zverejnený text zostáva v histórii commitov verejného repozitára aj po skrytí.

## Ďalšie podstránky (skryté)
Súbor `draft.json` obsahuje všetky témy sveta. Orgorit a Yo sú verejné, ostatné skryté.
Skryté podstránky nesmú byť v `index.html` ani v `content.json`, lebo tie sú verejné. Nahraj ich takto:
- **Súkromný repozitár:** nahraj `draft.json` do koreňa repozitára `sereon-private`. Po prihlásení ich uvidíš v menu s 🔒.
- **Bez súkromného repozitára:** v režime správcu klikni na **Nahrať ďalšie podstránky zo zálohy** a vyber `draft.json`.
Potom každú podstránku zverejníš tlačidlom **Zverejniť pre návštevníkov** a klikneš na **Uložiť a publikovať**.
