# Copilotの引用が急に減ったら：ページ別の減り方の集中度を測る

記事：https://trillion-bank.jp/trillionbank/news/copilot-citation-drop-diagnosis/ （2026-12-16）

## 問い

Bing Webmaster Tools の AIパフォーマンスで引用が減ったとき、ページ別の引用数から「一部のページに集中」か「全体に広い」かを分けられるか。

## 使うもの

- Python 3.13.18（標準ライブラリだけ）
- compare_citations.py：記事に載せた比較のプログラム。減った分の8割を占めるページが全体の3分の1以下なら「集中」とする（当社が置いた仮の線で、Bingの基準ではない）
- data/before.csv・scene_a_after.csv・scene_b_after.csv：架空のサイトの12ページの引用数（場面A：3ページだけ大きく減る、場面B：全ページが同じ割合で減る）

## 実行

```
python3 compare_citations.py data/before.csv data/scene_a_after.csv
python3 compare_citations.py data/before.csv data/scene_b_after.csv
```

Bing Webmaster Tools から書き出したファイルで使うときは、列名を url と citations に合わせてください。

## 記事で公開した結果

output_scene_a.txt・output_scene_b.txt のとおり。合計の減り方はほぼ同じ（78と83）でも、場面Aは3ページ、場面Bは7ページで減った分の8割を占める。

## 注意

- データはすべて架空です。記事に出てこなかった5ページ（/guide/llms-txt/ など）の名前と数は、記事と同じ出力になるように 2026-12-17 に補ったものです。
- 当社サイトや取引先のサイトの数字は使っていません。
