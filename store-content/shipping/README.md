# Shipping weights and box sizes (28 Sep 2026)

`product-weights.csv` has a shipping weight, packed box size and shipping method for every variant in the store (1,691 variants, 1,539 of them live). `estimate_weights.py` builds it from a Shopify product export.

## Where the numbers come from
None of our suppliers publish shipping weights. Roberts Designs, Bathroom City (MELA) and Eternity Tiles were all checked. So every weight is an estimate. Sizes come from the product description or title where they are given (vanity width, bath length, basin dimensions, trim length, blade diameter, pack count). The weight then follows from the material. The `basis` column says which source was used for each row.

Check a few against real parcels. The ones most worth weighing are vanities, baths, shower screens, mirrors and tile cutters.

## Columns
- `weight_kg`: packed weight of one unit. Tiles are per m².
- `box_cm`: packed box, longest side first.
- `cubic_kg`: Australia Post cubic weight (L×W×H ÷ 4000). Couriers charge the higher of this and the real weight.
- `ship_by`: `auspost` if it fits a MyPost Business parcel (22 kg, 105 cm longest side, 0.25 m³), otherwise `freight`. Tiles are always freight.
- `in_shopify`: whether the weight has been entered on the Shopify variant.

## Summary (live variants)
| Ship by | Variants | What |
| --- | --- | --- |
| auspost | 956 | tapware, accessories, silicone, grout up to 10 kg, tools, spacers, blades, basins, sinks up to 770 mm, most mirrors, tile cutters up to 84 cm, 1 m trims, linear drains up to 900 mm |
| freight | 583 | 3 m and 2.5 m trims, tiles, vanities, baths, toilets, shower screens, tallboys, mirror cabinets over 22 kg, large mirrors, cutters 95 cm and up, Kera Cut/Lift, Baron mixers, linear drains 1200 mm+ |

156 live variants are in "Local delivery or pickup - large items" but fit Australia Post: basins, kitchen sinks, mirrors, grout, niche boxes, floor wastes, freestanding bath mixers/spouts and small tile cutters. These can be sold Australia-wide once they move to a parcel shipping profile. Ceramic and glass items are marked fragile.

3 m trims are light (under 4 kg) but too long for Australia Post, so they need a courier that takes long parcels. Until then they are Perth delivery or pickup.

## Status
Weights are entered in Shopify for all 1,691 variants (checked against a fresh Shopify export on 28 Sep 2026: all match). They don't change what customers pay until calculated shipping rates are turned on.

## Australia Post parcels profile (28 Sep 2026)
New delivery profile **"Australia Post parcels - bulky items"** (gid://shopify/DeliveryProfile/94542069823), zone Australia (all states), rate = live Australia Post MyPost Business prices from the connected account, all services, no handling fee.

184 variants (156 live) moved into it from "Local delivery or pickup - large items": basins, kitchen sinks, mirrors, LED mirrors, small mirror cabinets, grout, niche boxes, floor wastes and linear drains up to 900 mm, freestanding bath mixers/spouts, tile cutters up to 84 cm and small Sigma parts. Pickup and Perth local delivery still apply (they are set on the location).

Small items stay in the General profile ($20 under $100, free from $100). A mixed cart pays both: the small-item rate plus the Australia Post price for the bulky item.

Parcel Post and Express Post were switched on for this rate on 28 Sep 2026 (the rate had no services selected).

### Storefront test (28 Sep 2026, cart shipping-rate lookup)
| Cart | Address | Rates returned |
| --- | --- | --- |
| Silicone $17.40 | Maddington 6109 | Standard $20, Local Delivery $130 |
| Basin mixer $259 | Sydney 2000 | Free shipping |
| Basin $315 | Sydney 2000 / Darwin 0800 | none |
| Basin $315 | Maddington 6109 | Local Delivery $130 |
| Silicone + basin | Melbourne 3000 | none |

Australia Post returns no rates for any item in the profile, even a 0.35 kg primer, so the cause is the account setup, not the weights. The likely causes are no default package in Shopify, or a MyPost Business connection that isn't finished. Until that's fixed, these items still sell as pickup or Perth delivery only, the same as before the move.

Update, same day: the owner set a $100 minimum on both local delivery zones (30 km $130, 50 km $180) and made "Tile box 60x45x30" (0.5 kg) the default package. They also connected their own MyPost Business account, which Shopify added as a new carrier service ("Australia Post MyPost Business (own account)"). The profile's rate was moved to that service, with Parcel Post and Express Post on.

Retest: the $17.40 cart now shows only Standard $20. Australia Post still returns no rates for any item in the profile. Check that rate calculation is turned on for the Australia Post carrier account in Shopify admin (Carrier accounts → Australia Post → Calculate rates).

## Backup Australia Post prices (28 Sep 2026)
Australia Post live rates still return nothing, so the "Australia Post parcels - bulky items" profile now also has fixed prices by cart weight (bulky items only, Australia-wide):

| Weight of bulky items in cart | Price |
| --- | --- |
| up to 2.99 kg | $25 |
| 3 to 4.99 kg | $39 |
| 5 to 9.99 kg | $79 |
| 10 to 22 kg | $99 |
| 22.01 to 44 kg (2-3 boxes) | $179 |

These items are light but bulky: a basin weighs about 8 kg, but its box is charged by Australia Post as 15 to 26 kg (cubic weight). So the prices are set to cover the cubic charge to far zones such as Darwin. Over 44 kg there is no rate, and the customer has to contact the shop.

When Australia Post live rates start working, customers will see both. Then delete these five fixed rates, or keep them and remove the live rate.

Retest after adding them (cart shipping-rate lookup):
| Cart | Address | Rates |
| --- | --- | --- |
| Silicone $17.40 | Maddington 6109 | Standard $20 |
| Basin mixer $259 | Sydney 2000 | Free |
| Basin 8.3 kg | Sydney 2000 / Darwin 0800 | Australia Post $79 |
| Basin 8.3 kg | Maddington 6109 | Australia Post $79, Local Delivery $130 |
| Silicone + basin | Melbourne 3000 | $79 |
| Primer 0.35 kg | Sydney 2000 | Australia Post $25 |
| 3 basins | Brisbane 4000 | Australia Post $179 |
| Vanity (freight item) | Sydney 2000 | none (pickup / Perth delivery only) |

## Update 5 Oct 2026
- **Labels work.** The owner's MyPost Business account is connected in Shopify (Carrier accounts → Australia Post). From an order, **Create shipping label** shows live Parcel Post and Express Post prices from that account. Postage is billed to MyPost Business, and tracking is emailed to the customer automatically.
- **Use the right box.** The first label for order #1001 (6 small items, 4.65 kg, Perth → Brisbane) quoted Parcel Post at $102.05 and Express Post at $368.95. That was because it used the default "Tile box 60x45x30", which Australia Post charges as 20.25 kg cubic weight. The owner added and saved a **30x25x20 small box** (0.1 kg empty, 3.75 kg cubic) for small orders. Next step: make it the default package (Settings → Shipping and delivery → Saved packages), so labels don't start from the tile box.
- **Checkout still shows the fixed backup prices only.** Retest (cart shipping-rate lookup): MELA ARCH basin to Sydney 2000 and to Brisbane 4069 both returned only "Australia Post tracked parcel $79". Live Australia Post prices work for labels but not at checkout. On the Basic plan, carrier-calculated rates at checkout usually need a paid add-on or a higher plan. Keep the fixed weight prices until then.
- Order #1001's $0 shipping is correct: it's over $100, so it got the General profile's free-shipping rate.

## Fix 5 Oct 2026 (afternoon): interstate checkout had no shipping option
Earlier today free shipping over $100 was made WA-only. That left the General profile's "Rest of Australia" zone (ACT, NSW, NT, QLD, SA, TAS, VIC) with only the Australia Post live rate, which returns nothing at checkout on the Basic plan. So **any cart with a small item going outside WA could not check out.**

Owner's rule from today: **free delivery only on orders of $1,000 or more**, everywhere. Small-item delivery should stay reasonable.

General profile (small items) now:

| Zone | Rate | Condition |
| --- | --- | --- |
| Western Australia | Standard shipping $20 | order $0 to $999.99 |
| Western Australia | Free shipping (orders $1000+) | order $1,000+ |
| Rest of Australia | Australia Post tracked parcel $20 | up to 2.99 kg |
| Rest of Australia | Australia Post tracked parcel $30 | 3 to 4.99 kg |
| Rest of Australia | Australia Post tracked parcel $45 | 5 to 9.99 kg |
| Rest of Australia | Australia Post tracked parcel $69 | 10 to 22 kg |
| Rest of Australia | Australia Post tracked parcels (2 boxes) $119 | 22.01 to 44 kg |
| Rest of Australia | Australia Post tracked parcels (3-4 boxes) $199 | 44.01 to 100 kg |
| Rest of Australia | Free shipping (orders $1000+) | order $1,000+ |

The Australia Post live rate (+$3 fee) is still on in Rest of Australia. It shows nothing on the Basic plan, but it will appear next to the fixed prices if live checkout rates are ever enabled.

Unchanged: the bulky-items profile (Australia Post $25 to $179 by weight, no free shipping), and large items (pickup or Perth local delivery only). A mixed cart pays the small-item rate plus the bulky-item rate.

**Still to do:** the theme and SEO text says "free shipping over $100" in about 20 places (header bar, homepage, FAQs, product perks, delivery page, collection SEO text, shipping policy, "Finish it right" campaign graphics). It needs changing to the $1,000 rule.

## International shipping live (5 Oct 2026)
The draft market **"International – Phase 1"** (NZ, US, UK, UAE) was switched to **Active**. Prices are in AUD. Australian GST is taken off at checkout (exports are GST-free), and the customer pays any import duties or taxes on delivery.

**Small items only** (General profile). Bulky items (basins, mirrors) and large items (tiles, vanities, baths) have no international rate, so overseas customers can't check out with them. They need to contact the shop for a quote.

Sent with the owner's MyPost Business account (Australia Post International, tracked). Create the label from the order as for domestic orders, and fill in the customs description and value on the label.

| Packed weight | New Zealand | US, UK, UAE |
| --- | --- | --- |
| up to 0.99 kg | $35 | $55 |
| 1 to 1.99 kg | $49 | $85 |
| 2 to 4.99 kg | $85 | $159 |
| 5 to 10 kg | $149 | $279 |

Over 10 kg: no rate, contact the shop. No free international shipping.

Check the first few real labels against these prices and adjust if Australia Post costs more. To add a country: add it to the market (Settings → Markets) and to one of the two international zones in the General profile.

## Live Australia Post rates removed from checkout (5 Oct 2026, evening)
The live Australia Post rate started showing at checkout next to the fixed prices. It used the default "Tile box 60x45x30", so a Brisbane (4069) order showed Parcel Post $105.05 and Express $371.95 next to the fixed $45. The carrier rate was deleted from the General profile (Rest of Australia) and from the bulky-items profile. Checkout now shows only the fixed prices. Labels still come from the MyPost Business carrier account, which is a separate setting. Make the 30x25x20 small box the default package so label prices are right.

## Same rates for WA, free over $1,000 everywhere, wording updated (5 Oct 2026, night)
- **WA zone** now uses the same weight prices as the rest of Australia ($20 / $30 / $45 / $69 / $119 / $199), free from $1,000. The old $20 flat rate is gone.
- **Bulky items profile** also got "Free shipping (orders $1000+)", so "free over $1,000" is true for basins and mirrors too. Shopify checks the price condition on the items in each profile, so a mixed cart only gets free shipping on a profile whose items alone total $1,000+.
- **Theme wording** ("free over $100" → "from $20, free over $1,000", "no international" → NZ/US/UK/UAE small items) was uploaded to the unpublished theme "ETS 2026 – Restored (5 Oct)" (header bar, trust strip, homepage cards and FAQ, delivery page, FAQs page, trade FAQ, product perks, product page FAQ, collection ticker). It goes live when the owner publishes that theme.
- **Live store data updated directly:** SEO descriptions of 66 products and 9 collections, the descriptions of 5 tapware collections, and the Delivery & Pickup and FAQs page bodies.
- **Shipping policy:** the app has no `write_legal_policies` access, so the new text is in `store-content/policies/shipping-policy.html`. Paste it in at Settings → Policies → Shipping policy.
- Not changed: the "Finish it right" campaign graphics still say "free shipping over $100 (WA)". They need redoing before they're posted.

## International prices lowered (5 Oct 2026, late)
A UK test cart (2 pull-out sink mixers, 3 kg each = 6 kg) was charged A$279 (£150) by the old 5–10 kg band. The international bands were too padded and too coarse, so they now go up in smaller steps:

| Packed weight | New Zealand | US, UK, UAE |
| --- | --- | --- |
| up to 0.99 kg | $29 | $45 |
| 1 to 1.99 kg | $39 | $65 |
| 2 to 2.99 kg | $49 | $85 |
| 3 to 4.99 kg | $65 | $119 |
| 5 to 6.99 kg | $85 | $149 |
| 7 to 10 kg | $109 | $189 |

The same 6 kg UK cart now pays A$149 (~£75). Check the first real international labels against these prices.

Shipping weights for tapware are estimates (kitchen mixers 2.4–3 kg). Weighing a packed pull-out mixer would let checkout use the real weight.

The theme (now published as "ETS 2026 – Restored (5 Oct)") still says "from $35" for international in two places: the delivery page "Where we deliver" panel (`sections/ets-standard-page.liquid`) and the delivery FAQ (`templates/page.delivery.json`). The repo copies say "from $29", but theme writes to the live theme are blocked. Fix in the theme editor (Delivery page FAQ) or through a draft copy of the theme. The Delivery & Pickup page body and the shipping policy text already say $29.

## Live Australia Post rates and ShipX (5 Oct 2026, later)
Superseded on 6 Oct: ShipX was cancelled and box sizes now live in the `shipping.box_size` metafield (see below). Kept for history.

The owner changed shipping to one profile (General) with live Australia Post MyPost Business rates for Australia (Parcel Post, Express Post) and NZ/US/UK/UAE (International Standard, Express). No fixed prices and no free shipping. Perth local delivery ($75 near, $180 further, about $200 minimum) and pickup are on. Checkout prices every cart in the default 30x25x20 box, so bulky items are undercharged (basin to Sydney $43.70).

ShipX – Shipping Rates & Rules (Premium trial) is installed to price each item in its own box. ShipX can't use MyPost Business rates, so it uses the Australia Post Postage Assessment Calculator (PAC, retail prices; synced). Dimensions live inside ShipX (ShipX → Products, or ··· → Import product dimensions), not in Shopify metafields.

`shipx-dimensions-master.csv`: box size (cm) and weight (kg) for all 1,572 live variants, from `product-weights.csv`; 47 newer tile variants use an estimated 62x62x8 tile box. Map it onto ShipX's exported CSV and import.

Planned ShipX rates: Australia and Global scenarios using PAC, conditions per unit for ALL products: weight ≤ 22 kg and length ≤ 105 cm; no handling fee, no fallback. Once ShipX rates show at checkout, remove Shopify's own Australia Post rate from the General profile, then update the site's delivery wording (it still says "from $20, free over $1,000" in many places).

## Checkout test (5 Oct 2026, 11:25 pm Perth) — from the marketing session
Live Shopify settings at the time: only the **General profile** exists, and its only rates are two carrier
services: "Australia Post MyPost Business (own account)" and "Shipx - Shipping Rates & Rules (via app)". The
fixed weight prices, the bulky-items profile and the large-items profile are no longer there.

Storefront cart rate lookup (`/cart/shipping_rates.json`, postcode + state only):

| Cart | Maddington 6109 | Joondalup 6027 | Broome 6725 | Sydney 2000 | Darwin 0800 |
| --- | --- | --- | --- | --- | --- |
| Paper holder $46, nipper $30.55, FLOVA mixer $189, SURI mirror $189 | none | none | none | none | none |
| Shower set x3 $1,236, ARCH basin $299, tiles 10 m², PADDY 750, BRITTANY 1200 | Local Delivery $54 | Local Delivery $128 | none | none | none |

So right now small items (tapware, accessories, tools, mirrors) have **no delivery option at all** (pickup only),
nothing ships interstate, and Perth local delivery shows $54 / $128 (the policy says $130 within 30 km and $180
within 50 km). Carrier rates may need a full street address; the site's bot check then blocked further tests,
so re-test a real checkout with a full address once Shipx rules are set. Until rates show, social posts only
promise free pickup in Maddington and "delivery options at checkout".

## Owner: "we do global now" (6 Oct 2026)
Live delivery settings now: one General profile, zone "Global" (AU, NZ, US, GB, AE), only rate = Shipx app, for all
products including tiles. Still out of date on the live site: header bar and FAQs ("Tiles are Perth metro only"),
Delivery & Pickup page ("Tiles are not shipped outside Perth"), shipping policy ("We do not ship internationally",
"free over $100"). Social posts now avoid Perth-only wording and quote no shipping prices until a real checkout
test confirms the Shipx rates.

### Second pass: every product checked, box sizes in Shopify (6 Oct 2026)
- All 254 Roberts products were checked one by one against their robertsdesigns.com.au page. Where Roberts gives a size
  (sponges, pads, shelves, suction cups, stair trims, niche boxes, linear drains, mixers) the box follows it. Spacer and
  wedge bags/buckets now have a box per pack size instead of one size for all.
- 118 rows revised; 57 weights changed in Shopify (Sigma handles 0.9 → 0.6 kg, measuring bars 2 → 1.5 kg, sponges and
  Siri pads 0.25 → 0.1–0.2 kg, suction cups, brass trims 18.5/22.5 mm, switches, chalk, tape measure, splash trowel).
- **Box size is now stored on every live Roberts variant in Shopify**: metafield `shipping.box_size` ("Box size
  (packed)", e.g. "35 x 15 x 8 cm"), shown under each variant in admin. 925 variants.
- 12 variants in the old CSV no longer exist in Shopify (Flange 50mm Socket Weld, Recessed Flange Adapter, Retro Cove
  Joiner, Sigma 90NE bar and 8 Sigma spare parts). They were dropped from both CSVs.

### Live checkout test (Shipx app, 6 Oct 2026, cart rate lookup)
| Item (weight) | Perth 6109 | Sydney 2000 | Darwin 0800 |
| --- | --- | --- | --- |
| Smoothtex 250ml (0.35 kg) | | Parcel Post $11.70, Express $15.20 | |
| Smoothtex 1L, Siri epoxy kit, Sigma laser, 20L bucket, 2kg grout (1.2–2.3 kg) | $24.45 / $32.95 | $24.45 / $32.95 | $24.45 / $32.95 |
| Maxisil grout 5 kg and 10 kg | none | none | none |
| Sigma support arm (1.8 kg) | none | | |
| Sigma measuring bar (2 kg) | Local Delivery $75 | none | none |
| Baron E120 (90 kg), Sigma table (60 kg) | Local Delivery $75 | none | none |

Shipx returns the same price to every state, nothing for grout 5–10 kg (even in Perth), and only Perth delivery for
some light parcels. Its rules are set inside the Shipx app (not reachable through the Shopify API). Testing stopped
when the site's bot check kicked in.

### FedEx for anything Australia Post can't take (owner, 6 Oct 2026)
Every item over Australia Post's limits (105 cm or 22 kg) now goes by FedEx. FedEx's own parcel limit is 68 kg,
274 cm long and 330 cm length + girth (FedEx AU service guide), so the 3 m trims (305 cm box) and the big machines need
FedEx freight, not a FedEx parcel. `roberts-shipping-2026-10-06.csv` has a `carrier` column: Australia Post 545 variants,
FedEx parcel 39, FedEx freight 341 (mostly 3 m trim colours/sizes). Products are tagged `ship-fedex` (44) and
`ship-fedex-freight` (26); `SHIPX-SETUP.md` rule 1 covers them.

### Overseas = FedEx International only (owner, 6 Oct 2026)
NZ, US, UK and UAE orders go by FedEx International, not Australia Post. The 5 Oct overseas price table stays as the
fixed fallback in Shipx (rule 5 in `SHIPX-SETUP.md`); live FedEx rates are better if Shipx can connect the FedEx account.
Australia Post stays for domestic parcels. Dangerous goods and FedEx-freight items have no overseas rate.

### Change of plan: Australia Post only (owner, 6 Oct 2026, later)
No FedEx for now (the FedEx account number couldn't be found). Parcels: Australia Post in Australia and Australia Post
International overseas. Anything Australia Post can't take is Perth delivery / pickup only. The `ship-fedex` and
`ship-fedex-freight` tags were removed; 39 products got `ship-local-only` (every `ship-long` / `ship-freight` product
except the 5 linear drains, which also have parcel sizes). The record's `carrier` column and the shipping policy are
back to Australia Post. `SHIPX-SETUP.md` was rewritten for this.

## Every other product — weights, box sizes and tags (6 Oct 2026)
Owner asked for every product, Bathroom City (MELA) included, to be set up the same way as Roberts before the Shipx
rules go in. `other_products_shipping.py` reads a full catalogue export and covers the 252 products that had no
`ship-` tag (191 MELA, 48 tiles, 13 BAT / Panther / RLA / Click), 760 variants:

- Weight: every variant already had one; Shopify's weight is kept and the estimate is only used for the box.
- Box: `shipping.box_size` metafield set on all 760 variants (from the size in the title / variant / description).
- Tags: 152 `ship-parcel`, 100 `ship-local-only` (all tiles, vanities, baths, toilets, screens, sinks, tallboy,
  big mirror cabinets), 58 `ship-bulky`, 1 `ship-dangerous-goods` (BAT SynSafe Acid).
- Mixed products (small sizes fit Australia Post, big ones don't) are not tagged local-only; their big SKUs are in
  SHIPX-SETUP.md step 3 (VERA / VINA 1200+ mirrors, PORTER cabinets, SynSafe Acid 20 L).
- Record: `other-products-shipping-2026-10-06.csv` (per variant) and `other-products-shipping-tags.csv`.

Store totals now: 506 products, 367 `ship-parcel`, 139 `ship-local-only`, 73 `ship-bulky`, 5 `ship-dangerous-goods`.
Nothing was published; MELA products stay draft.

## ShipX set up and products published (6 Oct 2026)
Owner entered 5 ShipX scenarios (SHIPX-CLICK-BY-CLICK.md). Storefront rate checks:

| Cart | Result |
| --- | --- |
| Spacers 0.25 kg → Sydney | Australia Post Standard $15 |
| SynSafe Acid 1.4 kg → Melbourne | Australia Post Parcel Post (road) $20 |
| RLA additive 5.8 kg → Darwin | Australia Post Standard $39 |
| Tile → Perth 6000 | Perth Local Delivery $130 |
| Tile → Sydney | no rate (pickup only) |
| 4 handles $1,257 → Melbourne | Australia Post Standard $0 |
| Spacers → Auckland | Australia Post International (shown as USD 21 in the NZ market currency) |
| Spacers → New York / London | Australia POst International $45 (typo in rate name) |
| Acid → Auckland | no rate |

Published 329 products (`published-2026-10-06.txt`): the 138 Roberts products and all 191 MELA products.
40 drafts left untouched: $0 prices (BAT/Panther trowels, caulking gun, Panther and Roberts turbo blades), Baron
parts all priced $372.95 (looks copied), and older Sigma/Baron/Roberts drafts that may duplicate live products.

## Moved off ShipX to Shopify's built-in shipping (6 Oct 2026)
Owner is cancelling ShipX (~$30/month). The same rules are now in Shopify shipping profiles:

| Profile | Variants | Rates |
| --- | --- | --- |
| General profile | everything else | Australia: Australia Post Standard by weight $15/$20/$29/$39/$59/$109/$179 (to 100 kg) + "Free shipping (orders $1,000+)". New Zealand: $29–$109 to 10 kg. US, UK, UAE: $45–$189 to 10 kg |
| Dangerous goods (road only) | 7 (Maxisil primers, SynSafe 1 L / 5 L) | Australia only: Parcel Post (road) by weight + free over $1,000 |
| Perth only (local delivery / pickup) | 645 (every non-parcel variant: tiles, vanities, baths, 3 m trims, big Sigma/Baron, long drains, big mirrors/cabinets, 20 L acid) | no shipping zones, so only Shopify Local delivery / Local pickup |

Variant lists: `shopify-profile-variants-2026-10-06.json`. Checkout tests after the switch: spacers Sydney $15,
acid Melbourne $20 road, 5.8 kg Darwin $39, $1,257 cart free (+ $20 option), Auckland $29, New York $45; tile,
3 m trim and acid-to-NZ get no shipping rate (pickup / local delivery only). Local delivery ($130 / $180 zones) is a
Shopify location setting the API can't read; the owner should confirm it's on.
The ShipX carrier rate was removed from the General profile.

## New overseas prices and freight quotes (6 Oct 2026)
Overseas rates were below Australia Post's retail cost (1 Sep 2026 guide; UAE is Zone 5 "Rest of World").
New rates = retail Standard International + about $5 packaging, up to 20 kg, one zone per country:

| Up to | NZ | US | UK | UAE |
| --- | --- | --- | --- | --- |
| 1 kg | 34 | 49 | 54 | 69 |
| 2 kg | 49 | 79 | 84 | 104 |
| 3 kg | 59 | 94 | 104 | 129 |
| 5 kg | 79 | 124 | 139 | 179 |
| 7 kg | 99 | 159 | 174 | 229 |
| 10 kg | 129 | 204 | 229 | 299 |
| 15 kg | 184 | 284 | 319 | 419 |
| 20 kg | 234 | 364 | 409 | 539 |

"Freight quote - we'll email you the delivery price" ($0) added for: Australia over 100 kg, overseas over 20 kg, and
the whole Perth-only profile (Australia zone, "outside Perth metro"). Dangerous goods and Perth-only items still
can't go overseas. Tested: UK 1 mixer $84, 10 mixers $319, 15 mixers quote; NZ $49; US $79; UAE $104; tile to
Sydney quote; tile + spacers to Sydney one combined "Shipping $15".

### Charging a freight quote (owner)
1. Order comes in with "Freight quote". Book/price the freight.
2. Orders → open the order → Edit → Add custom item "Freight" with the price → Update order → Send invoice.
3. Dispatch once the invoice is paid. If the customer declines: More actions → Cancel order → refund in full.
Later the same day: freight quote also added overseas (NZ, US, UK, UAE) for the Perth-only profile (tiles, large
items) and the Dangerous goods profile (acids, primers; needs a DG-licensed forwarder), plus DG Australia over 100 kg.
Tested: tile to UK / NZ and acid to NZ / US show the quote option; acid to Melbourne still $20 road.

## Free shipping ended (17 Oct 2026)
Owner's rule: **no free shipping or free delivery at any order value.** Free pickup in Maddington stays.
- Deleted the four free rates: General profile "Free standard shipping (orders $150+)" (outside WA) and
  "Free standard shipping (WA orders $100+)"; Dangerous goods "Free Parcel Post road shipping (orders $150+)"
  and "(WA orders $100+)". Every zone keeps its paid Australia Post weight rates and the freight-quote rate over 100 kg.
- Deactivated the FREEPOST code (free standard post on abandoned orders).
- The WA zone names still read "free ... over $100". Zone names are admin-only, so they were left as is.
- Wording removed from the theme (unpublished copy "ETS 2026 – No free shipping (draft)"), shipping policy,
  pages, product and collection SEO text, and the ets-* agent rules.

## Shipping rates for every country (2 Nov 2026)
Owner opened the International market to all countries. Rates in the General profile now follow Australia Post's
five international zones (zone list: auspost.com.au/business/shipping/parcels/international-sending/zones; prices:
International Post Charges Easy Guide, 1 July 2026). Same method as before: retail Standard + about $5 packaging,
up to 20 kg, then "Freight quote" ($0).

| Zone | Shopify zone | Countries | Up to 1 / 2 / 3 / 5 / 7 / 10 / 15 / 20 kg |
| --- | --- | --- | --- |
| 1 | New Zealand (unchanged) | NZ | 34 / 49 / 59 / 79 / 99 / 129 / 184 / 234 |
| 2 | Asia Pacific (new) | 39 countries: China, Hong Kong, Japan, Korea, Taiwan, Singapore, Malaysia, Thailand, Vietnam, Indonesia, Philippines, India, Pakistan, Sri Lanka, Nepal, Bangladesh, Pacific islands | 49 / 74 / 84 / 114 / 144 / 179 / 249 / 314 |
| 3 | United States & Canada (was United States) | US, Canada, US Minor Outlying Islands | 49 / 79 / 94 / 124 / 159 / 204 / 284 / 364 |
| 4 | UK & Europe (was United Kingdom) | UK plus 39 countries: all of western, northern and central Europe, Russia, Ukraine, Türkiye, Brazil, South Africa | 54 / 84 / 104 / 139 / 174 / 229 / 319 / 409 |
| 5 | Rest of world incl. UAE (was United Arab Emirates, now Shopify "rest of world") | everything else: Middle East, Africa, Central and South America, Caribbean, Baltics, central Asia | 69 / 104 / 129 / 179 / 229 / 299 / 419 / 539 |

Dangerous goods and Perth-only profiles: their "Overseas (freight quote)" zones were changed to Shopify "rest of world",
so acids, primers, tiles and large items show only the freight-quote option in every country.

Not done: Christmas Island, Cocos Islands and Norfolk Island are separate countries in Shopify and fall into the
rest-of-world zone, so they get Zone 5 prices instead of domestic. Add them to "Australia (outside WA)" if an order
ever comes from there. The International market list also shows "Australia" as a region; check Settings → Markets.

### Markets check (2 Nov 2026)
When the owner added every country to the International market, Australia went in too. Shopify then nested the
Australia market under International, and Australia inherited International's "add taxes at checkout" rule: a $4.00
GST-inclusive item calculated as $4.40 for a Sydney address. Fixed by removing Australia from the International
market's regions. Australia is a top-level market again (AUD, GST included, $4.00 total). International: every other
country, prices in the customer's local currency, no GST, duties paid on delivery, "All Products" catalog, no price list.

### Overseas prices +3% (2 Nov 2026)
Shopify turned on Bancontact, Bizum, MB WAY and Satispay (EU local payment methods, 1.4% to 3.4% + 30c). Checkout cannot
surcharge by payment method, so the owner chose a blanket 3% on the International market instead: price list
"International +3% (payment fees)" (gid://shopify/PriceList/17246912575) on the market's "All Products" catalog,
percentage increase 3, then Shopify's local-currency conversion and rounding on top. Australia unchanged.
To change the percentage: Settings → Markets → International → Products and pricing.
