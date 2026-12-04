# Node.js 向けの安全なマルチステージ Dockerfile

**まず試して、あとでインストール。** ワンクリック、インストール不要。GitHub が 3 つのイメージをビルドして実測値を表示します。

[🇬🇧 English](../../README.md) · [🇨🇳 中文](README.zh.md) · [🇪🇸 Español](README.es.md) · [🇮🇳 हिन्दी](README.hi.md) · [🇧🇷 Português](README.pt.md) · [🇷🇺 Русский](README.ru.md) · [🇯🇵 日本語](README.ja.md) · [🇫🇷 Français](README.fr.md) · [🇩🇪 Deutsch](README.de.md) · [🇰🇷 한국어](README.ko.md)

> 正本は[英語版](../../README.md)のみです。

## 1. 試す（30 秒、インストール不要）

1. このリポジトリの **Actions** タブを開きます。
2. 左の一覧から **launchtest** を選びます。
3. **Run workflow** をクリックし、完了した実行を開いて **Summary** を読みます。

issue に `/launchtest` とコメントしても実行できます（オーナー、メンバー、コラボレーターのみ）。

### 結果（2026 年 12 月 4 日の実際の実行）

| イメージ | サイズ | 実行ユーザー | npm 同梱 |
|---|---:|---:|:---:|
| 従来の単一ステージ、`node:26` | 426 MB | root（UID 0） | あり |
| 単一ステージ、`node:26-alpine` | 61 MB | root（UID 0） | あり |
| **このリポジトリ** | **60 MB** | **非特権ユーザー（UID 1001）** | **なし** |

- **サイズ：** 従来のイメージと比べて 366 MB 削減（85%）。単一ステージの Alpine と比べた差は約 1 MB だけです。小さくしているのは Alpine であり、マルチステージではありません。
- **セキュリティ：** プロセスは root で動かず、パッケージマネージャーは削除、インストールスクリプトは無効、シグナルは `tini` が処理します。
- 実行のたびに再計測します。数値は多少異なる場合があります。

## 2. インストールと使い方

Docker が必要です。

```sh
git clone https://github.com/dysmeles/Dockerfile-multi-stage-s-curis-.git
cd Dockerfile-multi-stage-s-curis-
docker build -t node-health-app .
docker run --rm -p 3000:3000 node-health-app
```

サンプルアプリは `http://localhost:3000/health` で応答します。自分のアプリに使うには `src/server.js` と `package.json` の `build` スクリプトを置き換えてください。

## 3. 内容

| ステージ | 役割 |
|---|---|
| `deps` | 本番依存関係のみをインストール（スクリプト無効） |
| `build` | 開発依存関係をインストールして `dist/` にビルド |
| `runtime` | 成果物をコピーし、npm と yarn を削除して、ユーザー `nodejs` で実行 |

## 4. 制限

- サンプルアプリは意図的に極小です。実際のアプリはもっと大きくなります。
- リスクを下げますが、安全を保証するものではありません。最終イメージをスキャンし、ベースイメージを最新に保ってください。
- セキュリティ上の問題：[SECURITY.md](../../SECURITY.md) を参照。

## ライセンス

[PolyForm Strict 1.0.0](../../LICENSE)：個人および非商用は無料。**再配布、変更、二次的著作物の作成は禁止です。** 商用利用には作者との別途ライセンスが必要です。issue でご連絡ください。

注：GitHub の利用規約により誰でも公開リポジトリをフォークできます。フォークの利用にもライセンスは適用されます。
