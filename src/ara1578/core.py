
"""Shelf price vs checkout price checker. General information only, not legal advice."""
DISCLAIMER={"en":"General information and planning only — not legal advice. Rules vary by place and change over time; verify with official bodies and seek a qualified lawyer or public defender for your case.","pt":"Informação geral e planejamento apenas — não é aconselhamento jurídico. As regras variam por local e mudam com o tempo; verifique junto a órgãos oficiais e procure um advogado qualificado ou a defensoria pública para o seu caso.","es":"Solo información general y planificación — no es asesoramiento legal. Las reglas varían según el lugar y cambian con el tiempo; verifica con organismos oficiales y busca un abogado calificado o la defensoría pública para tu caso."}
def r2(x): return round(x+1e-9,2)
def analyze(data):
    items=data.get("items") or []
    if not items: raise ValueError("items must not be empty")
    rows=[];overcharge=0.0;paid=0.0;flagged=0
    for it in items:
        shelf=float(it["shelfPrice"]);checkout=float(it["checkoutPrice"]);qty=float(it.get("quantity",1))
        if shelf<0 or checkout<0 or qty<=0: raise ValueError(f"negative price or quantity for {it.get('name')}")
        flags=[];diff=r2((checkout-shelf)*qty)
        if checkout>shelf+0.001:
            flags.append("checkout_higher_than_shelf");overcharge+=diff
        expected=None
        if it.get("regularPrice") is not None and it.get("advertisedDiscountPct") is not None:
            expected=r2(float(it["regularPrice"])*(1-float(it["advertisedDiscountPct"])/100))
            if shelf>expected+0.01: flags.append("discount_not_as_advertised")
        if flags: flagged+=1
        paid+=checkout*qty
        rows.append({"name":it.get("name","item"),"shelfPrice":shelf,"checkoutPrice":checkout,"quantity":qty,
                     "difference":diff,"expectedDiscountPrice":expected,"flags":flags})
    overcharge=r2(overcharge);paid=r2(paid);store=data.get("store","Store")
    lines=[f"{store}: paid {paid:.2f} · overcharge {overcharge:.2f} · flagged items {flagged} of {len(items)}"]
    for row in rows:
        if "checkout_higher_than_shelf" in row["flags"]:
            lines.append(f"{row['name']}: shelf {row['shelfPrice']:.2f} vs checkout {row['checkoutPrice']:.2f} x{row['quantity']:g} = +{row['difference']:.2f} overcharge")
            break
    return {"agent":"ara1578","store":store,"referenceDate":data.get("referenceDate","2026-12-18"),
      "totalPaid":paid,"totalOvercharge":overcharge,"flaggedItems":flagged,"items":rows,
      "evidenceChecklist":["Photograph the shelf tag with the product and date visible","Keep the receipt showing the checkout price",
        "Ask the store to honour the shelf price and note the attendant name","If refused, complain to the consumer-protection body with both proofs"],
      "metrics":[{"label":"overcharge","value":overcharge},{"label":"flagged items","value":flagged},
                 {"label":"total paid","value":paid},{"label":"items checked","value":len(items)}],
      "lines":lines,"disclaimer":DISCLAIMER["en"]}
def demo_input():
    return {"store":"Mercado Fictício","referenceDate":"2026-12-18","items":[
      {"name":"Coffee 500g","shelfPrice":24.9,"checkoutPrice":27.9,"quantity":2},
      {"name":"Rice 5kg","shelfPrice":19.9,"checkoutPrice":19.9,"quantity":1,"regularPrice":24.9,"advertisedDiscountPct":20},
      {"name":"Olive oil 500ml","shelfPrice":39.9,"checkoutPrice":39.9,"quantity":1,"regularPrice":44.9,"advertisedDiscountPct":30},
      {"name":"Detergent","shelfPrice":12.5,"checkoutPrice":11.9,"quantity":3}]}
def chart_svg(result):
    metrics=result["metrics"];mx=max([1]+[m["value"] for m in metrics]);bars=""
    for i,m in enumerate(metrics):
        y=80+i*64;wd=m["value"]/mx*430
        bars+=(f'<text x="28" y="{y+20}" font-family="sans-serif" font-size="15" fill="#b9c4d6">{m["label"]}</text>'
               f'<rect x="190" y="{y}" width="{wd:.1f}" height="30" rx="8" fill="#facc15"/>'
               f'<text x="{200+wd:.1f}" y="{y+20}" font-family="sans-serif" font-size="16" fill="#fff">{m["value"]:g}</text>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 360"><rect width="720" height="360" fill="#0b0f17"/>'
            '<text x="28" y="42" font-family="sans-serif" font-size="24" fill="#fff">ARA 1578 — Consumer Price Watch Rights</text>'
            +bars+"</svg>\n")
