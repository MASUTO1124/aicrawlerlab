# robots.txtにAIボットの組を足すと「*」の禁止は効くのか

記事：https://trillion-bank.jp/trillionbank/news/robots-txt-ai-bot-group-wildcard-test/ （2026-12-11）

## 問い

`User-agent: *` の組の下に `User-agent: GPTBot` などの組を足したとき、GPTBot に「*」の組の禁止は引き継がれるか。

## 使うもの

- Python 3.13.18 の urllib.robotparser
- Google の robots.txt 読み取りプログラム https://github.com/google/robotstxt （記事では 2026-12-11 に取得、最終コミット 2026-04-01。付属の手順どおり CMake で組み立て、コマンド robots を使用）
- cases/A.txt〜G.txt：架空のサイト example.com の架空の robots.txt 7通り

## 実行

```
python3 run.py ./robots
```

./robots は Google のプログラムを組み立ててできたコマンドの場所です。

## 記事で公開した結果（2026-12-11 実行）

| 設定 | ボット | パス | Python | Google |
|---|---|---|---|---|
| A | GPTBot | /private/a.html | allow | allow |
| A | GPTBot | /drafts/a.html | disallow | disallow |
| A | ExampleBot | /private/a.html | disallow | disallow |
| B | ClaudeBot | /private/a.html | allow | allow |
| B | ClaudeBot | /drafts/a.html | disallow | disallow |
| C | GPTBot | /drafts/a.html | disallow | disallow |
| C | GPTBot | /members/a.html | disallow | disallow |
| D | GPTBot | /drafts/a.html | disallow | disallow |
| E | ExampleBot | /docs/public/a.html | allow | allow |
| E | ExampleBot | /docs/a.html | disallow | disallow |
| F | ExampleBot | /files/a.pdf | disallow | disallow |
| F | ExampleBot | /files/a.pdf?v=2 | allow | allow |
| G | ClaudeBot | /index.html | disallow | allow |
| G | ClaudeBot | /private/a.html | disallow | disallow |

14の問い合わせのうち13で同じ判定でした。分かれたのは G（ボット名を短く書いた場合）だけです。

## この検証の限り

2つの読み取りプログラムが架空の robots.txt をどう判定するかを調べたものです。各社のクローラーの実際の動きは測っていません。
