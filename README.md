# Dockerfile-multi-stage-s-curis-
Ce Dockerfile décrit une image conteneurisée optimisée pour une application Node.js. Il adopte une architecture multi-stage pour réduire drastiquement la taille finale de l'image tout en améliorant la sécurité et la performance.

## Utilisation

Construire et lancer l'image :

```sh
docker build -t node-health-app .
docker run --rm -p 3000:3000 node-health-app
```

Le service répond avec un statut `200` sur `http://localhost:3000/health`.
