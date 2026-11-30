# docker-isdb-scanner

## 概要

ISDB デジタル放送チャンネルスキャン用の [ISDBScanner](https://github.com/tsukumijima/ISDBScanner) Docker イメージです。

| コンポーネント | 説明 |
|--------------|------|
| [ISDBScanner](https://github.com/tsukumijima/ISDBScanner) | ISDB デジタル放送チャンネルスキャナー |
| [recisdb-rs](https://github.com/kazuki0824/recisdb-rs) | B-CAS カードリーダー / TS ストリームデコーダー |

## イメージ

GHCR で `linux/amd64` と `linux/arm64` 向けに公開しています。

```sh
docker pull ghcr.io/longkey1/isdb-scanner:latest
```

## 使い方

デバイスファイルや出力ディレクトリを必要に応じてマウントしてください。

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

## タグと更新

- `latest` は最新の公開イメージです。
- `<isdb-scanner-version>-latest` はその ISDBScanner 版向けの最新イメージです。
- `1.3.3-recisdb-1.3.2` のようなタグで、アプリと依存の組み合わせを指定できます。

週に1回程度、ISDBScanner と recisdb-rs の安定版リリース履歴を確認します。ISDBScanner `1.3.3` と recisdb-rs `1.3.2` の組み合わせを起点に、両アーキテクチャ向けの配布ファイルが揃ったリリースを公開日時順にたどり、未公開の組み合わせを GHCR に追加します。公開済みの組み合わせタグは再ビルドの対象外です。

補完が済むと、アプリの版に変更がない場合も最新のベースイメージと Debian パッケージで再ビルドし、`latest` と最新の ISDBScanner バージョンの `<isdb-scanner-version>-latest` を更新します。Actions タブから手動でも同じ処理を実行できます。

現在の版は[公開タグ](https://github.com/users/longkey1/packages/container/package/isdb-scanner)、更新結果は[実行履歴](https://github.com/longkey1/docker-isdb-scanner/actions/workflows/build_and_push_image.yml)で確認できます。


## 手動リリース

GitHub Release から公開するときは、リポジトリルートのファイルで指定したバージョンを使います。

| ファイル | 対象 |
|---------|------|
| `.isdb-scanner-version` | ISDBScanner のリリースバージョン |
| `.recisdb-rs-version` | recisdb-rs のリリースバージョン |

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

Debian のメジャー更新は Dependabot が PR を作り、amd64・arm64 のビルドと動作確認が成功するとマージされます。

## ローカルビルド

Debian のベースイメージは `.base-image/Dockerfile` で指定します。

```sh
docker build --build-arg BASE_IMAGE="$(sed -n 's/^FROM //p' .base-image/Dockerfile)" \
  --build-arg ISDB_SCANNER_VERSION="$(cat .isdb-scanner-version)" \
  --build-arg RECISDB_RS_VERSION="$(cat .recisdb-rs-version)" -t isdb-scanner .
```
