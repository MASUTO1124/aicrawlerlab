# 架空の店 Example Goods の30商品を、商品ページ・フィード・カートの3つで作る
import json
skus = [f"EG-{i:03d}" for i in range(1, 31)]
page, feed, cart = [], [], []
for i, s in enumerate(skus, 1):
    base = f"{20+i}.00"
    p = {"sku": s, "price": f"${base}", "availability": "In stock", "shipping": "$5.00"}
    f = {"item_id": s, "price": f"{base} USD", "availability": "in_stock", "shipping": "US::Standard:5.00 USD"}
    c = {"sku": s, "unit_price": float(base), "purchasable": True, "shipping_fee": 5.00}
    page.append(p); feed.append(f); cart.append(c)
def P(s): return page[int(s[3:])-1]
def F(s): return feed[int(s[3:])-1]
def C(s): return cart[int(s[3:])-1]
# --- ずれを入れる（EG-001〜012 は手を入れない） ---
F("EG-013")["price"] = "30.00 USD"  # 値上げ後、フィードだけ古い
P("EG-014")["price"] = "$27.20"; C("EG-014")["unit_price"] = 27.20  # セール中、フィードは通常価格
F("EG-015")["price"] = "38.00 USD"; P("EG-015")["price"] = "$38.00"  # カートだけ古い価格
P("EG-016")["price"] = "$1,036.00"; F("EG-016")["price"] = "1036.00 USD"; C("EG-016")["unit_price"] = 1036.00  # 書き方が違うだけ
P("EG-017")["price"] = None  # 価格を後から画面に出すため、最初のHTMLに無い
P("EG-018")["availability"] = "Out of stock"; C("EG-018")["purchasable"] = False  # 売り切れ、フィードは在庫あり
F("EG-019")["availability"] = "out_of_stock"  # 入荷済み、フィードだけ売り切れのまま
P("EG-020")["availability"] = "Only 2 left"  # 言い方が違うだけ（在庫あり）
P("EG-021")["availability"] = "Pre-order"; F("EG-021")["availability"] = "pre_order"; C("EG-021")["purchasable"] = False  # 予約なのにカートに入らない
C("EG-022")["purchasable"] = False  # ページとフィードは在庫あり、カートは買えない
P("EG-023")["shipping"] = "Free"; C("EG-023")["shipping_fee"] = 0.0  # 送料無料、フィードは5ドル
C("EG-024")["shipping_fee"] = 8.00  # カートだけ送料が高い
P("EG-025")["shipping"] = "Free over $50"  # 条件付き無料、この商品単品では5ドル
F("EG-026")["shipping"] = "US::Standard:5 USD"  # 書き方の違い（小数なし）
P("EG-027")["price"] = "$29.00"; F("EG-027")["availability"] = "out_of_stock"; C("EG-027")["shipping_fee"] = 7.00  # 3つ全部ずれ
P("EG-028")["price"] = "$48.00"; F("EG-028")["price"] = "48.00 USD"; C("EG-028")["unit_price"] = 48.00  # 3つとも変更済み（ずれなし）
F("EG-029")["price"] = "49.00 CAD"  # 通貨が違う
del F("EG-030")["shipping"]  # フィードに送料の欄が無い
json.dump(page, open("page.json", "w"), indent=1)
open("feed.jsonl", "w").write("\n".join(json.dumps(x) for x in feed) + "\n")
json.dump(cart, open("cart.json", "w"), indent=1)
