:orphan:

================
AWS SDK for Java
================

Download
========

`Java <https://aws.amazon.com/jp/developers/getting-started/java/>`_

.. code-block:: shell

    $ git clone https://github.com/awslabs/aws-java-sample.git

    $ vim ~/.aws/credentials

    $ cat ~/.aws/credentials
    [default]

    aws_access_key_id = YOUR_ACCESS_KEY_ID

    aws_secret_access_key = YOUR_SECRET_ACCESS_KEY

    $ mvn clean compile exec:java


.. code-block:: shell

    ❯ mvn  exec:java
    [INFO] Scanning for projects...
    [INFO]
    [INFO] ------------------------------------------------------------------------
    [INFO] Building aws-java-sample 1.0
    [INFO] ------------------------------------------------------------------------
    [INFO]
    [INFO] >>> exec-maven-plugin:1.2.1:java (default-cli) > validate @ aws-java-sample >>>
    [INFO]
    [INFO] <<< exec-maven-plugin:1.2.1:java (default-cli) < validate @ aws-java-sample <<<
    [INFO]
    [INFO] --- exec-maven-plugin:1.2.1:java (default-cli) @ aws-java-sample ---
    ===========================================
    Getting Started with Amazon S3
    ===========================================

    Creating bucket my-first-s3-bucket-fa8375c2-a751-47f9-9616-014b7249cf24

    Listing buckets
    - igudas
    - my-first-s3-bucket-fa8375c2-a751-47f9-9616-014b7249cf24

    Uploading a new object to S3 from a file

    Downloading an object
    Content-Type: text/plain
    abcdefghijklmnopqrstuvwxyz
    01234567890112345678901234
    !@#$%^&*()-=[]{};':',.<>/?
    01234567890112345678901234
    abcdefghijklmnopqrstuvwxyz

    Listing objects
    - MyObjectKey  (size = 135)

    Deleting an object

    Deleting bucket my-first-s3-bucket-fa8375c2-a751-47f9-9616-014b7249cf24

    [INFO] ------------------------------------------------------------------------
    [INFO] BUILD SUCCESS
    [INFO] ------------------------------------------------------------------------
    [INFO] Total time: 9.467 s
    [INFO] Finished at: 2016-12-28T20:06:13+09:00
    [INFO] Final Memory: 13M/208M
    [INFO] ------------------------------------------------------------------------
    >>> elapsed time 11s


SDKとJava
==========

- `Overview (AWS SDK for Java - 1.11.72) <http://docs.aws.amazon.com/AWSJavaSDK/latest/javadoc/index.html>`_
- `Jarファイルメモ(Hishidama's java-archive Memo) <http://www.ne.jp/asahi/hishidama/home/tech/java/jar.html>`_
- `【AWSの基本を学ぶ】AWS SDKを利用してみよう！【S3 コンストラクタ編】 ｜ Developers.IO <http://dev.classmethod.jp/cloud/aws/aws-sdk-s3-constructor/>`_
- .. raw:: html

     <del>テックノート – Amazon AWS SDK(Java)を知るためにサンプルプログラムを読もう &lt;http&#58;//javatechnology.net/other/amazon-aws-sdk-sampl/&gt;</del>

- .. raw:: html

     <del>テックノート – Amazon S3 へファイルをアップロードする方法(Java編) &lt;http&#58;//javatechnology.net/other/amazon-s3-fileupload/&gt;</del>

Proxy
=====

- `rhelmer/caching-s3-proxy: provides an unauthenticated plain HTTP frontend for public and private S3 buckets, and caches on the filesystem using LRU <https://github.com/rhelmer/caching-s3-proxy>`_
- .. raw:: html

     <del>azavea/docker-s3-proxy-cache: A proof of concept HTTP caching proxy for requests against Amazon S3. &lt;https&#58;//github.com/azavea/docker-s3-proxy-cache&gt;</del>

  これ有力そう。
- `Nginx S3/Unicorn Proxy with backend keep alive <https://gist.github.com/mikhailov/9639593>`_
- .. raw:: html

     <del>Fungoing Labs: Amazon S3のファイルを国内VPS（nginx）にキャッシュして配布 &lt;http&#58;//fungoing.blogspot.jp/2010/12/amazon-s3vpsnginx.html&gt;</del>

- `coopernurse/nginx-s3-proxy: nginx compiled with aws-auth support, suitable for S3 reverse proxy usage <https://github.com/coopernurse/nginx-s3-proxy>`_
- `anomalizer/ngx_aws_auth: nginx module to proxy to authenticated AWS services <https://github.com/anomalizer/ngx_aws_auth>`_
- .. raw:: html

     <del>Monosnap + S3 + proxy cache のスクリーンショット環境 - 9mのパソコン日記 &lt;https&#58;//blog.kksg.net/posts/monosnap-s3-proxy-cache&gt;</del>

- .. raw:: html

     <del>Amazon S3の利用料節約を考えてみる | QK &lt;http&#58;//www.s-quad.com/wordpress/?p=1776&gt;</del>

swagger
-------

- .. raw:: html

     <del>How to using NGINX caching proxy with S3 « The Wowza Guru &lt;http&#58;//thewowza.guru/how-to-using-nginx-caching-proxy-with-s3/&gt;</del>
- `Amazon S3 プロキシとしてのサンプル API の Swagger 定義 - Amazon API Gateway <http://docs.aws.amazon.com/ja_jp/apigateway/latest/developerguide/api-as-s3-proxy-export-swagger-with-extensions.html>`_
