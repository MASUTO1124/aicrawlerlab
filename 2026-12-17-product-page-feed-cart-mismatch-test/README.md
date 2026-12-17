# 商品ページ・フィード・カートの値はどこでずれるか

記事：https://trillion-bank.jp/trillionbank/news/product-page-feed-cart-mismatch-test/ （2026-12-17）

## 問い

同じ商品について、商品ページ・商品フィード・カートの価格・在庫・送料は、どこでずれやすいか。比べる前に値をそろえるかどうかで、結果はどう変わるか。

## 使うもの

- Python 3.13.18（標準ライブラリだけ）
- make_data.py：架空の店 Example Goods の30商品を page.json・feed.jsonl・cart.json に書き出す（記事に載せたもの）
- diff_check.py：値をそろえてから3つを比べる
- naive.py：値をそろえず、ページとフィードを書かれた文字のまま比べる

## 実行

```
python3 make_data.py
python3 diff_check.py
python3 naive.py
```

## 記事で公開した結果

output_diff_check.txt・output_naive.txt のとおり。ずれのある商品は 13 / 30。文字のまま比べると9商品を違うと判定し、うち3つは意味が同じだった。

## 注意

- 価格はドル建ての架空の値で、当社や実在の店の価格ではありません。
- 実際の店のデータや、AIでの表示は測っていません。
