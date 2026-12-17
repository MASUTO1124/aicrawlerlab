# 架空の商品フィード30行をOpenAIの仕様で点検

記事：https://trillion-bank.jp/trillionbank/news/openai-product-feed-spec-test/ （2026-12-14）

## 問い

よくある書き間違いを入れた架空の商品フィードを、OpenAIが公開する商品フィードの仕様（https://developers.openai.com/commerce/specs/feed 、2026-12-14に確認）に書かれた決まりだけで点検すると、どの行が外れ、どの値が使われないか。

## 使うもの

- Python 3.13.18（標準ライブラリだけ）
- make_feed.py：架空の店 Example Goods（example.com）の30行を feed.jsonl に書き出す。記事の表のとおりに EG-013〜030 へ手を入れる
- check_feed.py：記事に載せた点検のプログラム

## 実行

```
python3 make_feed.py
python3 check_feed.py feed.jsonl
```

## 記事で公開した結果

output.txt のとおり。集計は 問題なし13・行が外れる3・値が使われない5・必須の欄が欠ける2・価格の形が違う2・仕様に反する6・注意1（1行に複数当てはまるため合計は30を超える）。

## 注意

- 記事にはフィードの各行そのものは載せていません。make_feed.py は記事の表をもとに 2026-12-17 に作り直したもので、商品名・説明文・GTINの元の番号などは記事のときと違います。点検の結果（output.txt）は記事と同じになることを確かめています。
- OpenAIに実際に取り込んだときの判定や、ChatGPTでの表示は測っていません。仕様は更新される可能性があります。
