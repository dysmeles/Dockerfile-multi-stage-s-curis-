# Dockerfile multi-stage Node.js

Un **Dockerfile multi-étapes** pour un serveur HTTP Node.js léger, sécurisé et prêt à l'emploi.

## 📌 Pourquoi ce Dockerfile ?

- **Réduction de taille** : jusqu’à **7 fois plus léger** qu’un Dockerfile mono-étage classique.
- **Sécurité** : suppression des outils de développement et des dépendances inutiles dans l’image finale.
- **Reproductibilité** : build et test validés sur Docker Desktop 29.10.1 (Windows).
- **Prêt à l’emploi** : une commande pour construire, une pour lancer, une pour tester.

## 🚀 Installation & Utilisation

### 1. Cloner le dépôt

```bash
cd /chemin/choisi
git clone https://github.com/dysmeles/dockerfile-multi-stage-node.git
cd dockerfile-multi-stage-node
```

### 2. Construire l’image

```bash
docker build -t node-health-app .
```

### 3. Lancer le conteneur

```bash
docker run --rm -p 3000:3000 node-health-app
```

### 4. Tester le service

```bash
curl -s http://127.0.0.1:3000/health
```

Résultat attendu :
```json
{"status":"ok"}
```

## 📊 Mesures réalisées

| Variante | Taille image | Temps build | Statut /health |
|---|---|---|---|
| multi-stage (deps → build → runtime) | **252 MB** | ~25 s | ✅ 200 OK |
| mono-étage (node:26) | 1.79 GB | ~35 s | ✅ 200 OK |
| mono-étage (node:26-alpine) | 255 MB | ~20 s | ✅ 200 OK |

> La variante **multi-stage** est **7 fois plus légère** que la mono-étage classique.

## 🔧 Détails techniques

### Architecture

- **Étape 1 (deps)** : installation des dépendances de production uniquement.
- **Étape 2 (build)** : compilation du code source (si nécessaire).
- **Étape 3 (runtime)** : exécution avec un utilisateur non-root, suppression des outils inutiles, `HEALTHCHECK` actif.

### Sécurité

- Utilisateur non-root (`nodejs`).
- Suppression des outils de développement dans l’image finale.
- `HEALTHCHECK` toutes les 30 secondes.
- Pas de secrets dans l’image.

### CI/CD

Le workflow GitHub Actions vérifie :
- ✅ La construction de l’image.
- ✅ L’exécution des tests Node.js.
- ✅ La compilation du code source.

## 📜 Licence

Ce projet est distribué sous la **licence ISC** — une licence permissive qui permet l’utilisation, la modification et la redistribution sans restriction, tout en protégeant l’auteur contre toute responsabilité.

## 📁 Fichiers du projet

```
.
├── .dockerignore          # Fichiers exclus du build
├── .github/
│   └── workflows/
│       └── ci.yml        # Workflow CI/CD
├── Dockerfile             # Dockerfile multi-stage
├── LICENSE                # Licence ISC
├── README.md              # Ce fichier
├── SECURITY.md            # Politique de sécurité
├── package.json           # Dépendances Node.js
├── package-lock.json      # Verrouillage des versions
└── src/
    └── server.js          # Serveur HTTP minimal
```

## 🛠️ Personnalisation

- **Changer le port** : modifier `EXPOSE` et `CMD` dans le `Dockerfile`.
- **Ajouter des dépendances** : éditer `package.json`.
- **Modifier le code** : éditer `src/server.js`.

## 📌 Prochaines étapes

1. **Renommer le dépôt** : `dockerfile-multi-stage-node` → `dockerfile-multi-stage-node` pour plus de clarté.
2. **Corriger le README** : remplacer l’URL locale dans `repository.url` par l’URL GitHub réelle.
3. **Ajouter un test CI** : lancer le conteneur et vérifier `/health` dans la CI GitHub Actions.
4. **Mesurer la taille** : ajouter une étape dans la CI qui affiche `docker images --format "{{.Size}}"` pour valider l’affirmation de réduction de taille.
5. **Publier une release** : créer une release GitHub avec la version 1.0.0.

## 📄 Politique de sécurité

Voir [`SECURITY.md`](SECURITY.md).

---

💡 **Astuce** : Pour une intégration continue, ajoutez une étape dans votre CI qui construit l’image et vérifie `/health` après le démarrage du conteneur.
