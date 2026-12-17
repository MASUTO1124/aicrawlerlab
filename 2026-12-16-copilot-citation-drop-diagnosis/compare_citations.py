"""ページ別の引用数を2期間で比べ、減り方が「一部のページに集中」か「全体に広い」かを分ける
使い方: python3 compare_citations.py 前.csv 今.csv
Bing Webmaster Tools から書き出したファイルを使うときは、列名を url と citations に合わせる"""
import csv, sys
def load(p):
    with open(p, newline="") as f:
        return {r["url"]: int(r["citations"]) for r in csv.DictReader(f)}
before, after = load(sys.argv[1]), load(sys.argv[2])
urls = sorted(set(before) | set(after))
tb, ta = sum(before.values()), sum(after.values())
drop = tb - ta
print(f"合計 前:{tb} 今:{ta} 差:{-drop}")
print(f"引用されたページ数 前:{sum(1 for v in before.values() if v>0)} 今:{sum(1 for v in after.values() if v>0)}")
losses = sorted(((before.get(u, 0)-after.get(u, 0), u) for u in urls), reverse=True)
losses = [(d, u) for d, u in losses if d > 0]
cum = 0; top = []
for d, u in losses:
    cum += d; top.append((u, d))
    if drop > 0 and cum >= drop*0.8: break
print(f"減った分の8割を占めるページ: {len(top)} / {len(urls)}")
for u, d in top:
    print(f" {u} -{d} (前 {before.get(u,0)} → 今 {after.get(u,0)})")
share = len(top)/len(urls)
print("判定:", "一部のページに集中 → ページごとに URL検査・変更履歴を確かめる" if share <= 0.34 else "全体に広い → robots.txt・WAF・サイト全体の設定と、質問の需要の変化を先に確かめる")
