# Sicheres Multi-Stage-Dockerfile für Node.js

**Erst testen, dann installieren.** Ein Klick, nichts zu installieren: GitHub baut drei Images und zeigt die echten Zahlen.

[🇬🇧 English](../../README.md) · [🇨🇳 中文](README.zh.md) · [🇪🇸 Español](README.es.md) · [🇮🇳 हिन्दी](README.hi.md) · [🇧🇷 Português](README.pt.md) · [🇷🇺 Русский](README.ru.md) · [🇯🇵 日本語](README.ja.md) · [🇫🇷 Français](README.fr.md) · [🇩🇪 Deutsch](README.de.md) · [🇰🇷 한국어](README.ko.md)

> Maßgeblich ist nur die [englische Version](../../README.md).

## 1. Testen (30 Sekunden, ohne Installation)

1. Öffne den Tab **Actions** dieses Repositorys.
2. Wähle links **launchtest**.
3. Klicke **Run workflow**, öffne den fertigen Lauf und lies die **Summary**.

Du kannst auch `/launchtest` in einem Issue kommentieren (nur Eigentümer, Mitglieder und Mitwirkende).

### Ergebnis (echter Lauf vom 4. Dez. 2026)

| Image | Größe | Läuft als | npm enthalten |
|---|---:|---:|:---:|
| Klassisch einstufig, `node:26` | 426 MB | root (UID 0) | ja |
| Einstufig, `node:26-alpine` | 61 MB | root (UID 0) | ja |
| **Dieses Repository** | **60 MB** | **unprivilegierter Benutzer (UID 1001)** | **nein** |

- **Gewicht:** 366 MB gespart (85 %) gegenüber dem klassischen Image. Gegenüber einstufigem Alpine beträgt der Gewinn nur ca. 1 MB: Alpine macht das Image klein, nicht Multi-Stage.
- **Sicherheit:** Der Prozess läuft nicht als root, der Paketmanager ist entfernt, Installationsskripte sind deaktiviert und `tini` verarbeitet Signale.
- Jeder Lauf misst neu; deine Zahlen können leicht abweichen.

## 2. Installieren und nutzen

Du brauchst Docker.

```sh
git clone https://github.com/dysmeles/Dockerfile-multi-stage-s-curis-.git
cd Dockerfile-multi-stage-s-curis-
docker build -t node-health-app .
docker run --rm -p 3000:3000 node-health-app
```

Die Beispiel-App antwortet unter `http://localhost:3000/health`. Für deine eigene App ersetze `src/server.js` und das `build`-Skript in `package.json`.

## 3. Inhalt

| Stufe | Aufgabe |
|---|---|
| `deps` | Installiert nur Produktions-Abhängigkeiten, Skripte deaktiviert |
| `build` | Installiert Entwicklungs-Abhängigkeiten und baut nach `dist/` |
| `runtime` | Kopiert das Ergebnis, entfernt npm und yarn, läuft als Benutzer `nodejs` |

## 4. Grenzen

- Die Beispiel-App ist absichtlich winzig; echte Apps sind größer.
- Das senkt das Risiko, garantiert aber keine Sicherheit: Scanne dein finales Image und halte Basis-Images aktuell.
- Sicherheitslücken: siehe [SECURITY.md](../../SECURITY.md).

## Lizenz

[PolyForm Strict 1.0.0](../../LICENSE): kostenlos für private und nicht kommerzielle Nutzung. **Weitergabe sowie Änderungen oder abgeleitete Werke sind nicht erlaubt.** Kommerzielle Nutzung erfordert eine separate Lizenz des Autors: Eröffne ein Issue.

Hinweis: GitHub erlaubt jedem, ein öffentliches Repository gemäß seinen Nutzungsbedingungen zu forken; die Lizenz gilt weiterhin für die Nutzung des Forks.
