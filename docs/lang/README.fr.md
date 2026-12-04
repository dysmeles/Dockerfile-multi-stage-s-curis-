# Dockerfile multi-stage sécurisé pour Node.js

**Essayez d'abord, installez ensuite.** Un clic, rien à installer : GitHub construit trois images et affiche les vrais chiffres.

[🇬🇧 English](../../README.md) · [🇨🇳 中文](README.zh.md) · [🇪🇸 Español](README.es.md) · [🇮🇳 हिन्दी](README.hi.md) · [🇧🇷 Português](README.pt.md) · [🇷🇺 Русский](README.ru.md) · [🇯🇵 日本語](README.ja.md) · [🇫🇷 Français](README.fr.md) · [🇩🇪 Deutsch](README.de.md) · [🇰🇷 한국어](README.ko.md)

> Version anglaise : seule la [version anglaise](../../README.md) fait foi.

## 1. Tester (30 secondes, sans installation)

1. Ouvrez l'onglet **Actions** de ce dépôt.
2. Choisissez **launchtest** dans la liste de gauche.
3. Cliquez sur **Run workflow**, ouvrez l'exécution terminée et lisez le **Summary**.

Vous pouvez aussi commenter `/launchtest` sur une issue (propriétaire, membres et collaborateurs uniquement).

### Résultat (exécution réelle du 4 déc. 2026)

| Image | Taille | Tourne en tant que | npm dedans |
|---|---:|---:|:---:|
| Mono-étage classique, `node:26` | 426 MB | root (UID 0) | oui |
| Mono-étage, `node:26-alpine` | 61 MB | root (UID 0) | oui |
| **Ce dépôt** | **60 MB** | **utilisateur non privilégié (UID 1001)** | **non** |

- **Poids :** 366 Mo économisés (85 %) par rapport à l'image classique. Face à l'Alpine mono-étage, le gain n'est que d'environ 1 Mo : c'est Alpine qui allège l'image, pas le multi-stage.
- **Sécurité :** le processus n'est pas root, le gestionnaire de paquets est supprimé, les scripts d'installation sont désactivés et `tini` gère les signaux.
- Chaque exécution mesure à nouveau ; vos chiffres peuvent différer légèrement.

## 2. Installer et utiliser

Docker est nécessaire.

```sh
git clone https://github.com/dysmeles/Dockerfile-multi-stage-s-curis-.git
cd Dockerfile-multi-stage-s-curis-
docker build -t node-health-app .
docker run --rm -p 3000:3000 node-health-app
```

L'application d'exemple répond sur `http://localhost:3000/health`. Pour votre propre application, remplacez `src/server.js` et le script `build` de `package.json`.

## 3. Contenu

| Étape | Rôle |
|---|---|
| `deps` | Installe uniquement les dépendances de production, scripts désactivés |
| `build` | Installe les dépendances de développement et construit dans `dist/` |
| `runtime` | Copie le résultat, retire npm et yarn, tourne sous l'utilisateur `nodejs` |

## 4. Limites

- L'application d'exemple est volontairement minuscule ; une vraie application pèse plus.
- Cela réduit le risque mais ne garantit pas la sécurité : analysez votre image finale et mettez à jour les images de base.
- Failles de sécurité : voir [SECURITY.md](../../SECURITY.md).

## Licence

[PolyForm Strict 1.0.0](../../LICENSE) : gratuit pour un usage personnel et non commercial. **Il est interdit de le distribuer ou d'en faire des modifications ou œuvres dérivées.** Un usage commercial nécessite une licence séparée de l'auteur : ouvrez une issue.

Remarque : GitHub permet à chacun de forker un dépôt public selon ses conditions d'utilisation ; la licence s'applique toujours à l'usage du fork.
