# 2026年10〜12月の開発記録

2026年10月から12月11日までの公開 GitHub の活動から、SQL 整形、Todo アプリ、ライブラリの公開、自分のサイトの運用で行った変更を振り返る。

## Trino のフォーマッターに HiveQL を追加

Trino 向けの SQL フォーマッターに、`--dialect hive` で選べる HiveQL モードを追加した。Hive の文法から ANTLR でパーサーを生成し、入力の字句を保持しながら構文に沿って改行とインデントを決める。`LATERAL VIEW` やパーティション付きの `INSERT OVERWRITE` をテストし、既存の Trino API やコマンドの挙動も回帰テストで確認した。 [HiveQL 対応](https://github.com/yuokada/trino-query-formatter/pull/104) · [Trino の互換性テスト](https://github.com/yuokada/trino-query-formatter/pull/107)

標準入出力では、入力が閉じられる前に、整形できた文から順に出力する。文の区切りには Hive の字句解析器を使うので、文字列やコメントの中のセミコロンを区切りと誤認しない。ファイルに出力する場合は、すべての文を整形できた時点で出力先を開く。入力の途中でエラーが起きたときに、既存の出力ファイルを途中までの結果で上書きしないためだ。 [標準入出力の変更](https://github.com/yuokada/trino-query-formatter/pull/109)

## Todo アプリを自然言語で操作

Quarkus と React の Todo アプリに、自然言語で一覧の確認や追加・更新・削除ができるチャットを追加した。モデルが使う操作を LangChain4j の型付きツールとして定義し、Todo の読み書きは既存の `TodoService` に任せた。OpenAI と Gemini のどちらを使うかはサーバー側で設定し、API キーもサーバー側で管理する。 [Todo エージェントの実装](https://github.com/yuokada/quarkus-react-todo-app/pull/513)

## Maven Central の公開設定を修正

`jvm-memcached-tool` では、Maven 3.10.0 で発生した Central Portal への公開失敗を調べた。専用のサーバー ID を用意し、公開用の認証情報とスナップショットリポジトリを同じ ID に紐づけた。Maven が認証情報の送信先を制限する仕組みを有効にしたまま、公開先と認証情報の対応を明示した。 [問題の記録](https://github.com/yuokada/jvm-memcached-tool/issues/169) · [公開設定の修正](https://github.com/yuokada/jvm-memcached-tool/pull/170)

## このサイトの公開を GitHub Actions へ移行

ローカルと CI の Sphinx ビルドを Python 3.14 と `uv.lock` に揃え、GitHub Actions の成果物を GitHub Pages に直接公開する構成に切り替えた。公開用成果物の中に従来の `/build/html/` を残し、改名前のページや本文を削除したページには案内先を設けた。切り替え後は、公開中の旧 HTML のパス20件と、トップページを含むリダイレクト6件を確認した。 [移行 PR](https://github.com/yuokada/yuokada.github.com/pull/100) · [初回のデプロイ](https://github.com/yuokada/yuokada.github.com/actions/runs/48803885544)
