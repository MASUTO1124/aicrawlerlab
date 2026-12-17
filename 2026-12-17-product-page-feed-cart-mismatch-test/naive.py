# 比べる前に値をそろえず、書かれた文字のまま比べた場合
import json
page = {r["sku"]: r for r in json.load(open("page.json"))}
feed = {r["item_id"]: r for r in map(json.loads, open("feed.jsonl"))}
flag = []
for s in sorted(page):
    p, f = page[s], feed[s]
    pp = (p["price"] or "").replace("$", "")
    fp = f["price"].split(" ")[0]
    if pp != fp or p["availability"].lower().replace(" ", "_") != f["availability"]: flag.append(s)
print("文字のまま比べて違う商品:", len(flag), flag)
