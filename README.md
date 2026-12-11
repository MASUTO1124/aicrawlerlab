# AiCrawlerLab. 再現できる検証

AiCrawlerLab.（株式会社Trillion Bank）が trillion-bank.jp で公開した検証の、コードと結果を置く場所です。
どの検証も、同じ手順で読者が同じ結果を出せることを目指しています。

## 決まり

- 使うのは架空のデータと公開資料だけです。お客様・取引先のデータ、サイトのアクセスの生の記録は置きません。
- 数字は「実測」「公表値（出典）」「推定」「予定」を分けて書きます。
- 各検証のフォルダに、実行の手順、使った版、記事で公開した結果を置きます。

## 検証の一覧

| 日付 | 検証 | 記事 | 使うもの |
|---|---|---|---|
| 2026-12-03 | [AIエージェントの購買制約を検証（架空の注文条件1万件）](2026-12-03-ai-agent-purchase-guardrails-simulation/) | [記事](https://trillion-bank.jp/trillionbank/news/ai-agent-purchase-guardrails-simulation/) | Python 標準ライブラリ |
| 2026-12-11 | [robots.txtにAIボットの組を足すと「*」の禁止は効くのか](2026-12-11-robots-txt-ai-bot-group-wildcard-test/) | [記事](https://trillion-bank.jp/trillionbank/news/robots-txt-ai-bot-group-wildcard-test/) | Python 標準ライブラリ、google/robotstxt |

## 誤りを見つけたら

記事のお問い合わせ窓口からお知らせください。

## ライセンス

コードと結果は [MIT ライセンス](LICENSE) で公開しています。記事の本文は trillion-bank.jp のものです。
