# OpenAIの商品フィードの仕様（2026-12-14に確認）に書かれた決まりだけで、フィードの各行を点検する
# OpenAIの取り込みの判定を再現するものではない。標準ライブラリだけで動く
import json, re, sys, collections
REQ = ["item_id", "title", "description", "url", "brand", "seller_name",
       "image_url", "availability", "price", "target_countries", "store_country"]
AV = {"in_stock", "out_of_stock", "pre_order", "backorder", "unknown"}
MONEY = re.compile(r"^(\d+)(\.\d+)? ([A-Z]{3})$")
PLACE = {"null", "unknown", "n/a", "na", "none"}

def money(s):
    m = MONEY.match(s or "")
    if not m: return None
    amt, cur = float(m.group(1)+(m.group(2) or "")), m.group(3)
    if cur == "USD" and (m.group(2) is None or len(m.group(2)) != 3): return None
    return (amt, cur) if amt > 0 else None

def gtin_ok(g):
    if not re.fullmatch(r"\d{8}|\d{12}|\d{13}|\d{14}", g): return False
    d = [int(c) for c in g]; body, chk = d[:-1], d[-1]
    s = sum(v*(3 if i % 2 == 0 else 1) for i, v in enumerate(reversed(body)))
    return (10-s % 10) % 10 == chk

def has_var(r):
    return r.get("listing_has_variations") is True and r.get("group_id") and r["group_id"] != r["item_id"]

rows = [json.loads(l) for l in open(sys.argv[1])]
combos = collections.Counter((r["group_id"], json.dumps(r.get("variant_dict", {}), sort_keys=True))
                             for r in rows if has_var(r))
cnt = collections.Counter()
for r in rows:
    out = []
    av = r.get("availability")
    if av not in AV: out.append(("行が外れる", f"availability={av!r}"))
    miss = [k for k in REQ if k not in r or r[k] in ("", [], None)]
    if miss: out.append(("必須の欄が欠ける", ",".join(miss)))
    p = money(r.get("price"))
    if p is None: out.append(("価格の形が違う", f"price={r.get('price')!r}"))
    if "sale_price" in r:
        s = money(r["sale_price"])
        if not (s and p and s[1] == p[1] and p[0] > s[0]):
            out.append(("値が使われない", f"sale_price={r['sale_price']!r}"))
    if "variant_dict" in r and not has_var(r):
        out.append(("値が使われない", "variant_dict"))
    if has_var(r) and combos[(r["group_id"], json.dumps(r.get("variant_dict", {}), sort_keys=True))] > 1:
        out.append(("仕様に反する", "選択肢の組み合わせが重複"))
    if "gtin" in r and not gtin_ok(r["gtin"]): out.append(("仕様に反する", "gtin"))
    if "star_rating" in r and not (isinstance(r.get("review_count"), int) and r["review_count"] > 0):
        out.append(("仕様に反する", "star_rating とレビュー件数"))
    if "return_deadline_in_days" in r and r.get("accepts_returns") is not True:
        out.append(("仕様に反する", "返品の期限"))
    for k, v in r.items():
        if isinstance(v, str) and v.strip().lower() in PLACE and not (k == "availability" and v == "unknown"):
            out.append(("仕様に反する", f"{k}={v!r}"))
    if av == "unknown": out.append(("注意", "availability=unknown"))
    if not out: out = [("問題なし", "")]
    for kind, why in out:
        print(f"{r['item_id']}|{kind}|{why}"); cnt[kind] += 1
print("集計:", dict(cnt))
