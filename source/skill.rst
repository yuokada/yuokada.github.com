==========
技術スキル
==========

2026年12月時点。Java と Quarkus を使った API・CLI の開発、Trino を中心としたデータ処理、GitHub Actions によるテストと配布に取り組んでいます。時系列での実績は :doc:`github-activity` にまとめています。

.. _language:

アプリケーション開発
====================

Java・Quarkus
-------------

REST API、CLI、Quarkus 拡張を開発しています。Todo アプリでは REST API と保存先の接続、Memcached 向けツールではキー取得やダンプのコマンドと接続処理を実装しました。Fluentd 向けの Quarkus 拡張では、接続状態を確認する SmallRye Health の readiness チェックを追加しました。 `Todo アプリ <https://github.com/yuokada/quarkus-react-todo-app/pull/340>`_ · `Memcached 向け CLI <https://github.com/yuokada/jvm-memcached-tool/pull/114>`_ · `Fluentd の readiness チェック <https://github.com/yuokada/quarkus-fluency-fluentd/pull/32>`_

JavaScript・TypeScript・React
-----------------------------

Quarkus と組み合わせた Todo アプリや個人サイトの画面を作っています。React では、日本語 IME の変換中に検索が更新されないよう入力処理を調整したほか、Todo アプリにチャットパネルを追加しました。 `日本語入力の修正 <https://github.com/yuokada/nogi-psyllium/pull/13>`_ · `Todo チャット <https://github.com/yuokada/quarkus-react-todo-app/pull/513>`_

AI を使ったアプリケーション連携
--------------------------------

LangChain4j を使い、自然言語で Todo を検索・追加・更新・削除できる機能を実装しました。操作は型付きツールから既存のサービスを呼び出す構成にし、OpenAI と Gemini をサーバー側の設定で切り替えられるようにしました。 `Todo エージェントの実装 <https://github.com/yuokada/quarkus-react-todo-app/pull/513>`_

.. _go:

.. _python:

Go・Python によるツール開発
---------------------------

Go では BigQuery JDBC ドライバーを取得・展開する CLI を開発し、Treasure Data の Go クライアントの CI にも変更を加えました。Python では HTTP 監視やサイトのビルドを扱い、uv による依存関係管理と Python 3 系の開発環境を整備しています。 `Go 製クローラー <https://github.com/yuokada/bqjdbc-crawler/pull/11>`_ · `Go クライアントの CI <https://github.com/treasure-data/td-client-go/pull/55>`_ · `Python 3.14 のビルド環境 <https://github.com/yuokada/yuokada.github.com/pull/100>`_

.. _midleware:

SQL・データ処理
===============

Trino・HiveQL・ANTLR
------------------------

Trino の MySQL コネクターへ集約処理のプッシュダウンを追加しました。個人の SQL フォーマッターでは Trino SQL の整形と解析を実装し、ANTLR で HiveQL に対応しました。コメントの保持、差分表示、標準入出力での文単位の整形も扱っています。 `Trino の集約プッシュダウン <https://github.com/trinodb/trino/pull/4428>`_ · `HiveQL 対応 <https://github.com/yuokada/trino-query-formatter/pull/104>`_ · `HiveQL のストリーム処理 <https://github.com/yuokada/trino-query-formatter/pull/109>`_

.. _mysql:

.. _redis:

データベース・ストレージ
------------------------

MySQL では、業務でレプリケーションの構築、InnoDB のチューニング、RANGE パーティショニングを使った設計を経験しました。個人開発では Redis の非同期処理を扱い、DynamoDB Local と Memcached を Testcontainers で起動して、アプリケーションとの接続を検証しています。HackMD 向け CLI では Couchbase Lite を使った索引の保存先を設定できるようにしました。 `Redis の非同期処理 <https://github.com/yuokada/quarkus-react-todo-app/pull/325>`_ · `DynamoDB の統合テスト <https://github.com/yuokada/quarkus-react-todo-app/pull/340>`_ · `Memcached の統合テスト <https://github.com/yuokada/jvm-memcached-tool/pull/112>`_ · `Couchbase Lite の設定 <https://github.com/yuokada/hackmdio-java/pull/8>`_

データ連携・ファイル形式
------------------------

Embulk の入力・出力プラグインを開発・保守し、JSON の処理やビルド設定を見直しました。Apache ORC の Java ツールには、データの先頭から指定した行数を表示する ``data --lines`` オプションを追加しました。 `Embulk の JSON 処理 <https://github.com/yuokada/embulk-input-randomj/pull/41>`_ · `ORC の表示オプション <https://github.com/apache/orc/pull/660>`_

.. _devtool:

.. _git:

テスト・ビルド・配布
====================

テストでは JUnit、Testcontainers、WireMock、ArchUnit を使っています。外部サービスへのリクエストや接続、コードの依存関係など、確認したい対象に合わせてテストを分けています。 `WireMock による API テスト <https://github.com/yuokada/hackmd-client-java/pull/10>`_ · `ArchUnit による依存関係の検証 <https://github.com/yuokada/jvm-memcached-tool/pull/117>`_

ビルドでは Maven、Gradle、uv、mise を使い、GitHub Actions でテスト・成果物の生成・公開を自動化しています。Java ライブラリでは Maven Central の公開設定を整備し、このサイトでは Sphinx と MyST を使った GitHub Pages の公開パイプラインを構築しました。 `mise によるランタイム管理 <https://github.com/yuokada/quarkus-react-todo-app/pull/458>`_ · `Maven Central の公開設定 <https://github.com/yuokada/jvm-memcached-tool/pull/170>`_ · `GitHub Pages の公開移行 <https://github.com/yuokada/yuokada.github.com/pull/100>`_

クラウド・インフラ
==================

AWS Lambda のサンプルを Quarkus で作り、SAM と CloudFormation のテンプレートを CI で検証するようにしました。Packer と Ansible でイメージを作成するワークフローや、Docker イメージのビルド・公開にも取り組んでいます。個人開発では Shell、Dockerfile、HCL も使っています。 `Lambda テンプレート検証 <https://github.com/yuokada/quarkus-hello-lambda/pull/90>`_ · `Packer と Ansible <https://github.com/y-leisures/golden-image/pull/6>`_ · `Docker イメージの公開 <https://github.com/y-leisures/docker-nginx/pull/6>`_

.. _php:

.. _perl:

.. _nginx:

.. _cassandra:

.. _subversion:

これまでの経験
==============

PHP での業務開発、Perl でのデータ解析やモジュール開発、Nginx を使った Redmine の運用を経験しました。Git へ移る前は Subversion の ``svn externals`` などを使っていました。Cassandra は試用したことがあります。初期の経緯は :doc:`pg_history` にまとめています。
