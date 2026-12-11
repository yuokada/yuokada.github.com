# GitHub での開発と OSS への貢献

2020年1月から2026年12月11日までの公開 GitHub の履歴から、ソフトウェアの機能追加や運用の改善につながった変更を年ごとに振り返る。各項目のリンクから、当時の議論や実装を確認できる。

それ以前の記録は {doc}`pg_history` にまとめている。

## 2020年

当時の PrestoSQL（現在の Trino）の MySQL コネクターに、集約処理のプッシュダウンを追加した。対象の集約を MySQL 側で実行できるようにする変更で、コネクターがクエリのどの部分を接続先に任せられるかに関わる。 [Trino PR #4428](https://github.com/trinodb/trino/pull/4428) · [プロジェクト名の変更](https://trino.io/blog/2020/12/27/announcing-trino.html)

```{toctree}
:maxdepth: 1

development/2020-q1
development/2020-q2
development/2020-q3
development/2020-q4
```

## 2021年

Trino Python クライアントで Python 3.10 対応を進め、Apache ORC の Java ツールでは `data --lines` で先頭から指定した行数を確認できるようにした。HTTP リクエストを扱う Treasure Data の Java クライアントでは、リトライ間隔にばらつきを持たせる方式にも対応した。 [Trino Python クライアント PR #120](https://github.com/trinodb/trino-python-client/pull/120) · [Apache ORC PR #660](https://github.com/apache/orc/pull/660) · [Treasure Data Java クライアント PR #169](https://github.com/treasure-data/td-client-java/pull/169)

```{toctree}
:maxdepth: 1

development/2021-q1
development/2021-q2
development/2021-q3
development/2021-q4
```

## 2022年

Datafaker に日本のパスポート番号のテストデータ生成を追加し、日本語ロケールのデータも拡充した。開発ツールでは、asdf の TFLint プラグインが ARM64 環境で動くようにした。 [Datafaker PR #328](https://github.com/datafaker-net/datafaker/pull/328) · [Datafaker PR #345](https://github.com/datafaker-net/datafaker/pull/345) · [asdf-tflint PR #2](https://github.com/skyzyx/asdf-tflint/pull/2)

```{toctree}
:maxdepth: 1

development/2022-q1
development/2022-q2
development/2022-q3
development/2022-q4
```

## 2023年

HTTP 監視ツールに SQLite による稼働履歴の保存と Slack 通知を追加した。また、Trino の SQL フォーマッターでは CI を Travis CI から GitHub Actions に移した。 [HTTP 監視ツール PR #61](https://github.com/y-leisures/http_check-monitor/pull/61) · [HTTP 監視ツール PR #63](https://github.com/y-leisures/http_check-monitor/pull/63) · [Trino Query Formatter PR #11](https://github.com/kokosing/trino-query-formatter/pull/11)

```{toctree}
:maxdepth: 1

development/2023-q1
development/2023-q2
development/2023-q3
development/2023-q4
```

## 2024年

`jvm-memcached-tool` を Quarkus アプリケーションへ移行し、ダンプ用のコマンドを追加した。自分のリポジトリで開発している Trino Query Formatter には、整形に加えて SQL の解析コマンドを実装した。 [Quarkus への移行](https://github.com/yuokada/jvm-memcached-tool/pull/29) · [ダンプコマンド](https://github.com/yuokada/jvm-memcached-tool/pull/33) · [SQL の解析コマンド](https://github.com/yuokada/trino-query-formatter/pull/7)

```{toctree}
:maxdepth: 1

development/2024-q1
development/2024-q2
development/2024-q3
development/2024-q4
```

## 2025年

`jvm-memcached-tool` のパッケージ構成を見直し、Memcached との接続を Testcontainers で検証するテストと、パッケージの依存関係を ArchUnit で検証するテストを追加した。このサイトでは Python の依存関係管理を Poetry から uv に移し、Sphinx で Markdown を使えるようにした。 [構成の見直し](https://github.com/yuokada/jvm-memcached-tool/pull/108) · [接続テスト](https://github.com/yuokada/jvm-memcached-tool/pull/112) · [依存関係のテスト](https://github.com/yuokada/jvm-memcached-tool/pull/117) · [uv への移行](https://github.com/yuokada/yuokada.github.com/pull/63) · [MyST の導入](https://github.com/yuokada/yuokada.github.com/pull/64)

```{toctree}
:maxdepth: 1

development/2025-q1
development/2025-q2
development/2025-q3
development/2025-q4
```

## 2026年

Trino Query Formatter では SQL のコメントを保持する整形に対応し、ファイルを書き換えずに整形の要否や差分を確認できるコマンドを追加した。HackMD を扱う Java 製 CLI では、ノートの索引作成と検索を追加した。 [コメントの保持と整形チェック](https://github.com/yuokada/trino-query-formatter/pull/48) · [整形前後の差分表示](https://github.com/yuokada/trino-query-formatter/pull/53) · [HackMD の索引作成と検索](https://github.com/yuokada/hackmdio-java/pull/5)

秋以降の HiveQL 対応やこのサイトの公開移行は、{doc}`development-2026-autumn` にまとめた。

```{toctree}
:maxdepth: 1

development/2026-q1
development/2026-q2
development/2026-q3
development-2026-autumn
```

## 個人開発で使っている技術

公開プロジェクトのほか、個人の非公開リポジトリでは Java、Python、JavaScript、TypeScript、Go、Shell を使っている。コンテナ用の Dockerfile や、インフラ設定用の HCL を扱うリポジトリもある。
