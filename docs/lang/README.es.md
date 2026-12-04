# Dockerfile multi-stage seguro para Node.js

**Pruébalo primero, instálalo después.** Un clic, nada que instalar: GitHub construye tres imágenes y muestra los números reales.

[🇬🇧 English](../../README.md) · [🇨🇳 中文](README.zh.md) · [🇪🇸 Español](README.es.md) · [🇮🇳 हिन्दी](README.hi.md) · [🇧🇷 Português](README.pt.md) · [🇷🇺 Русский](README.ru.md) · [🇯🇵 日本語](README.ja.md) · [🇫🇷 Français](README.fr.md) · [🇩🇪 Deutsch](README.de.md) · [🇰🇷 한국어](README.ko.md)

> Solo la [versión en inglés](../../README.md) es la de referencia.

## 1. Probar (30 segundos, sin instalar)

1. Abre la pestaña **Actions** de este repositorio.
2. Elige **launchtest** en la lista de la izquierda.
3. Pulsa **Run workflow**, abre la ejecución terminada y lee el **Summary**.

También puedes comentar `/launchtest` en una issue (solo propietario, miembros y colaboradores).

### Resultado (ejecución real del 4 dic. 2026)

| Imagen | Tamaño | Se ejecuta como | npm dentro |
|---|---:|---:|:---:|
| Una sola etapa clásica, `node:26` | 426 MB | root (UID 0) | sí |
| Una sola etapa, `node:26-alpine` | 61 MB | root (UID 0) | sí |
| **Este repositorio** | **60 MB** | **usuario sin privilegios (UID 1001)** | **no** |

- **Peso:** 366 MB ahorrados (85 %) frente a la imagen clásica. Frente a Alpine de una etapa la ganancia es solo de ~1 MB: Alpine es lo que reduce la imagen, no el multi-stage.
- **Seguridad:** el proceso no es root, se elimina el gestor de paquetes, los scripts de instalación están desactivados y `tini` gestiona las señales.
- Cada ejecución mide de nuevo; tus cifras pueden variar ligeramente.

## 2. Instalar y usar

Necesitas Docker.

```sh
git clone https://github.com/dysmeles/Dockerfile-multi-stage-s-curis-.git
cd Dockerfile-multi-stage-s-curis-
docker build -t node-health-app .
docker run --rm -p 3000:3000 node-health-app
```

La app de ejemplo responde en `http://localhost:3000/health`. Para tu propia app, sustituye `src/server.js` y el script `build` de `package.json`.

## 3. Contenido

| Etapa | Función |
|---|---|
| `deps` | Instala solo dependencias de producción, con scripts desactivados |
| `build` | Instala dependencias de desarrollo y compila en `dist/` |
| `runtime` | Copia el resultado, elimina npm y yarn, se ejecuta como el usuario `nodejs` |

## 4. Límites

- La app de ejemplo es minúscula a propósito; una app real pesa más.
- Reduce el riesgo pero no garantiza la seguridad: analiza tu imagen final y mantén actualizadas las imágenes base.
- Problemas de seguridad: consulta [SECURITY.md](../../SECURITY.md).

## Licencia

[PolyForm Strict 1.0.0](../../LICENSE): gratis para uso personal y no comercial. **No puedes distribuirlo ni hacer cambios u obras derivadas.** El uso comercial requiere una licencia aparte del autor: abre una issue.

Nota: GitHub permite a cualquiera hacer fork de un repositorio público según sus términos; la licencia sigue aplicándose al uso del fork.
