# docker-isdb-scanner

ISDB デジタル放送チャンネルスキャン用の [ISDBScanner](https://github.com/tsukumijima/ISDBScanner) Docker イメージです。

## 含まれるコンポーネント

| コンポーネント | 手動リリース時の固定バージョン | 説明 |
|--------------|----------|------|
| [ISDBScanner](https://github.com/tsukumijima/ISDBScanner) | 1.3.3 | ISDB デジタル放送チャンネルスキャナー |
| [recisdb-rs](https://github.com/kazuki0824/recisdb-rs) | 1.3.2 | B-CAS カードリーダー / TS ストリームデコーダー |

## イメージ

GitHub Container Registry で公開しています:

```
ghcr.io/longkey1/isdb-scanner:latest
ghcr.io/longkey1/isdb-scanner:<isdb-scanner-version>-latest
ghcr.io/longkey1/isdb-scanner:<tag>
```

`<tag>` は定期公開では依存バージョンの組み合わせ（例 `1.3.3-recisdb-1.3.2`）、GitHub Release からの公開ではリリースタグ（例 `1.3.3-1`）です。

対応プラットフォーム: `linux/amd64`, `linux/arm64`

## バージョン管理

毎週日曜 00:00 JST に、ISDBScanner と recisdb-rs の安定版リリース履歴を確認します。ISDBScanner `1.3.3` と recisdb-rs `1.3.2` の組み合わせを起点に、両アーキテクチャ向けの配布ファイルが揃ったリリースを公開日時順にたどり、未公開の組み合わせを GHCR に追加します。公開済みの組み合わせタグは再ビルドの対象外です。

補完が完了すると、`latest` と最新の ISDBScanner バージョンの `<isdb-scanner-version>-latest` を更新します。Actions タブから手動でも同じ処理を実行できます。

GitHub Release から公開するときは、リポジトリルートのファイルで指定したバージョンを使います。

| ファイル | 対象 |
|---------|------|
| `.isdb-scanner-version` | ISDBScanner のリリースバージョン |
| `.recisdb-rs-version` | recisdb-rs のリリースバージョン |

## 使い方

デバイスファイルや出力ディレクトリを必要に応じてマウントしてください:

```yaml
services:
  isdb-scanner:
    image: ghcr.io/longkey1/isdb-scanner:latest
    devices:
      - /dev/bus/usb:/dev/bus/usb
    volumes:
      - ./output:/work
    environment:
      - LOCAL_UID=1000
      - LOCAL_GID=1000
```

## ビルド

GitHub Release の公開をトリガーに、GitHub Actions がイメージをビルドして GHCR へ公開します。

タグのフォーマット: `<isdb-scanner-version>-<build-number>`（例: `1.3.3-1`）

新規リリース:

```bash
make release dryrun=false
```

既存タグの再リリース:

```bash
make re-release dryrun=false           # 最新タグを再リリース
make re-release tag=1.3.3-1 dryrun=false  # 指定タグを再リリース
```
