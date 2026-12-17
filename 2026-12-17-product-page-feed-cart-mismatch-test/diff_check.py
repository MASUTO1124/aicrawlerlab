# 商品ページ・フィード・カートの価格・在庫・送料を比べる（標準ライブラリだけ）
import json, re, sys, collections
page = {r["sku"]: r for r in json.load(open("page.json"))}
feed = {r["item_id"]: r for r in map(json.loads, open("feed.jsonl"))}
cart = {r["sku"]: r for r in json.load(open("cart.json"))}

def page_money(s):  # "$1,036.00" -> (1036.0,"USD")、"Free" -> 0
    if s is None: return None
    if s.strip().lower() == "free": return (0.0, "USD")
    m = re.fullmatch(r"\$([\d,]+(?:\.\d+)?)", s.strip())
    return (float(m.group(1).replace(",", "")), "USD") if m else "条件付き"
def feed_money(s):  # "24.00 USD"
    if s is None: return None
    m = re.fullmatch(r"(\d+(?:\.\d+)?) ([A-Z]{3})", s); return (float(m.group(1)), m.group(2)) if m else None
def feed_ship(s):  # "US::Standard:5.00 USD"
    return feed_money(s.split(":", 3)[3]) if s else None
AV_PAGE = {"in stock": "買える", "only 2 left": "買える", "out of stock": "買えない", "pre-order": "予約"}
AV_FEED = {"in_stock": "買える", "backorder": "買える", "out_of_stock": "買えない", "pre_order": "予約", "unknown": "不明"}

cnt = collections.Counter(); bad = set()
for s in sorted(page):
    p, f, c = page[s], feed[s], cart[s]
    out = []
    # 価格
    pp, fp, cp = page_money(p["price"]), feed_money(f["price"]), (c["unit_price"], "USD")
    if pp is None: out.append(("価格", "ページのHTMLに価格が無い"))
    elif fp and fp[1] != "USD": out.append(("価格", f"フィードの通貨が{fp[1]}"))
    else:
        vals = {"ページ": pp[0], "フィード": fp[0], "カート": cp[0]}
        if len(set(vals.values())) > 1: out.append(("価格", str(vals)))
    # 在庫（意味に直してから比べる）
    ap = AV_PAGE.get(p["availability"].lower(), "不明"); af = AV_FEED.get(f["availability"], "不明")
    ac = "買える" if c["purchasable"] else "買えない"
    if ap == "予約" and af == "予約":
        if not c["purchasable"]: out.append(("在庫", "予約なのにカートに入らない"))
    elif len({ap, af, ac}) > 1: out.append(("在庫", f"ページ={ap} フィード={af} カート={ac}"))
    # 送料
    ps = page_money(p["shipping"]); fs = feed_ship(f.get("shipping")); cs = c["shipping_fee"]
    if fs is None: out.append(("送料", "フィードに送料の欄が無い"))
    elif ps == "条件付き":
        if fs[0] != cs: out.append(("送料", f"フィード={fs[0]} カート={cs}"))
        else: out.append(("注意", "ページは条件付き送料の表示。単品ではフィード・カートと一致"))
    elif len({ps[0], fs[0], cs}) > 1: out.append(("送料", f"ページ={ps[0]} フィード={fs[0]} カート={cs}"))
    for kind, why in out:
        print(f"{s}|{kind}|{why}"); cnt[kind] += 1
        if kind != "注意": bad.add(s)
print("集計:", dict(cnt))
print("ずれのある商品:", len(bad), "/", len(page))
