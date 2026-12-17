# GEO施策は再現するか：論文の指標を簡易に再現する採点プログラム

記事：https://trillion-bank.jp/trillionbank/news/geo-paper-reproduction-procedure/ （2026-12-15）

## 問い

GEO論文（Aggarwalほか、KDD 2024、https://arxiv.org/html/2311.09735v3 ）の Position-Adjusted Word Count を、自社の質問と版の比較に使える形で計算できるか。

## 使うもの

- Python 3.13.18（標準ライブラリだけ）
- pawc.py：記事に載せた採点プログラム（日本語は文字数で数える簡易版）
- answers.json：架空の保冷バッグについての4文の回答3つ。出典3の文の位置だけを変えている（A 先頭・B 末尾・C なし）

## 実行

```
python3 -I pawc.py answers.json
```

## 記事で公開した結果

output.txt のとおり。同じ文でも回答の先頭にあると 39.6、末尾にあると 18.7。

## 注意

- AIのAPIは呼んでいません。回答は手で書いた架空のものです。
- 記事には回答の文そのものは載せていません。answers.json は、記事と同じ出力になるように 2026-12-17 に作り直した文です。
- 版を比べる手順（3版・質問の固定・数日くり返す・4つの状態で記録）は記事を見てください。
