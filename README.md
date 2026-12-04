# Secure multi-stage Dockerfile for Node.js

**Try it first, install later.** One click, nothing to install: GitHub builds three images and shows you the real numbers.

[🇬🇧 English](README.md) · [🇨🇳 中文](docs/lang/README.zh.md) · [🇪🇸 Español](docs/lang/README.es.md) · [🇮🇳 हिन्दी](docs/lang/README.hi.md) · [🇧🇷 Português](docs/lang/README.pt.md) · [🇷🇺 Русский](docs/lang/README.ru.md) · [🇯🇵 日本語](docs/lang/README.ja.md) · [🇫🇷 Français](docs/lang/README.fr.md) · [🇩🇪 Deutsch](docs/lang/README.de.md) · [🇰🇷 한국어](docs/lang/README.ko.md)

## 1. Test it (30 seconds, no install)

1. Open the **Actions** tab of this repository.
2. Choose **launchtest** in the left list.
3. Click **Run workflow**, then open the finished run and read the **Summary**.

You can also comment `/launchtest` on any issue (repository owner, members and collaborators only).

### What you get (real run, 4 Dec 2026)

| Image | Size | Runs as | npm inside |
|---|---:|---:|:---:|
| Classic single stage, `node:26` | 426 MB | root (UID 0) | yes |
| Single stage, `node:26-alpine` | 61 MB | root (UID 0) | yes |
| **This repository** | **60 MB** | **unprivileged (UID 1001)** | **no** |

- **Weight:** 366 MB saved (85%) against the classic image. Against the Alpine single stage the gain is only about 1 MB: Alpine is what makes the image small, not the multi-stage build.
- **Security:** the process is not root, npm and yarn are removed, install scripts are disabled, and `tini` handles signals.

Every run measures again. Your numbers may differ slightly as base images are updated.

## 2. Install and use

You need Docker.

```sh
git clone https://github.com/dysmeles/Dockerfile-multi-stage-s-curis-.git
cd Dockerfile-multi-stage-s-curis-
docker build -t node-health-app .
docker run --rm -p 3000:3000 node-health-app
```

The sample app answers on `http://localhost:3000/health`. To use the Dockerfile for your own app, replace `src/server.js` and the `build` script in `package.json`. The runtime stage runs `node dist/server.js`.

## 3. What is inside

| Stage | Role |
|---|---|
| `deps` | Installs production dependencies only, scripts disabled |
| `build` | Installs dev dependencies and builds into `dist/` |
| `runtime` | Copies the result, removes npm and yarn, runs as user `nodejs` |

## 4. Limits

- The sample app is intentionally tiny. Real apps weigh more.
- This reduces risk. It does not guarantee security: scan your final image and keep base images up to date.
- Security issues: see [SECURITY.md](SECURITY.md).

## License

[PolyForm Strict 1.0.0](LICENSE): free for personal and non-commercial use. **You may not distribute it or make changes or derivative works.** Commercial use needs a separate licence from the author: open an issue to ask.

Note: GitHub lets anyone fork a public repository under its Terms of Service; the licence still applies to what is done with the fork.
