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

## Všetky témy sú na stránke
`content.json` aj `index.html` obsahujú všetkých 12 podstránok ako verejné. V režime správcu si ktorúkoľvek skryješ
tlačidlom **Skryť pred návštevníkmi** a klikneš na **Uložiť a publikovať**. Skrytá podstránka zmizne z menu aj z verejného `content.json`
a v správcovi ju vidíš s 🔒, môžeš ju kedykoľvek znova zverejniť.

Pozor: v `index.html` zostáva zabudovaná záložná kópia všetkých podstránok (použije sa len ak sa `content.json` nenačíta)
a v histórii GitHubu zostane aj starší zverejnený text. Ak by niečo malo byť naozaj tajné, napíš mi a záložnú kópiu odstránim.
