# 架空の店 Example Goods（example.com）の商品フィード30行を作る（記事の表のとおり）
import json

def gtin13(body12):
    s = sum(int(c)*(3 if i % 2 == 0 else 1) for i, c in enumerate(reversed(body12)))
    return body12 + str((10 - s % 10) % 10)

rows = []
for i in range(1, 31):
    iid = f"EG-{i:03d}"
    rows.append({"item_id": iid, "title": f"Example item {i}", "description": f"A fictional product {i} for testing.",
                 "url": f"https://example.com/products/{iid.lower()}", "brand": "Example Goods",
                 "seller_name": "Example Goods", "image_url": f"https://example.com/images/{iid.lower()}.jpg",
                 "availability": "in_stock", "price": "24.00 USD", "target_countries": ["US"], "store_country": "US"})
R = {r["item_id"]: r for r in rows}
del R["EG-013"]["availability"]                                   # 在庫の欄を書かない
R["EG-014"]["availability"] = "limited"                           # 決まっていない値
R["EG-015"]["availability"] = "In Stock"                          # 大文字・空白
R["EG-016"]["availability"] = "unknown"                           # 決まった値の unknown
R["EG-017"]["sale_price"] = "30.00 USD"                           # 通常価格より高い
R["EG-018"]["sale_price"] = "24.00 USD"                           # 通常価格と同じ
R["EG-019"]["sale_price"] = "18.00 CAD"                           # 別の通貨
R["EG-020"]["sale_price"] = "18.00 USD"                           # 正しい（比べる用）
R["EG-021"]["price"] = "1,200.00 USD"                             # 桁区切り
R["EG-022"]["price"] = "24 usd"                                   # 小数なし・小文字
R["EG-023"].update(group_id="EG-023", listing_has_variations=True, variant_dict={"color": "red"})  # group_id が item_id と同じ
R["EG-024"].update(group_id="EG-G24", variant_dict={"color": "blue"})                              # listing_has_variations なし
for k in ("EG-025", "EG-026"):
    R[k].update(group_id="EG-G25", listing_has_variations=True, variant_dict={"color": "white"})   # 同じ組で同じ色
good = gtin13("490000000001")
R["EG-027"]["gtin"] = good[:-1] + str((int(good[-1]) + 1) % 10)   # チェックディジットが合わない
R["EG-028"].update(star_rating="4.50", review_count=0)            # レビュー0件で評価あり
R["EG-029"].update(accepts_returns=False, return_deadline_in_days=30)  # 返品不可で期限あり
del R["EG-030"]["seller_name"]; R["EG-030"]["mpn"] = "n/a"        # seller_name なし・mpn が仮置き
open("feed.jsonl", "w").write("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n")
