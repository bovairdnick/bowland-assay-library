# The results layer — what a result is, and what it is not

Started 15 December 2026. First source: Phillips in Association with Bacs & Russo.

File: `results_phillips.csv`. 40 lots, all from **The New York Watch Auction: XV**,
New York, 5–6 December 2026, sale code NY080226. Every row carries a permanent lot URL.

---

## What the two numbers actually tell us

This is the governing rule of the layer. Everything below depends on it.

**An estimate is not a valuation.** It is the house's marketing instrument, agreed with the
consignor and set to attract bidders. A low estimate draws a crowd; a crowd makes a price. So
when a lot sells at four times its high estimate, the first thing that tells you is **that the
estimate was low**. It is a fact about the auction house, not about the watch.

**A sale price is one transaction, not a market.** An auction price is the underbidder's limit
plus one increment — it is what the *second* most determined person in the room would pay. Two
bidders make a hammer. Two bidders are not a market.

**And the figure Phillips publishes is not the hammer.** "Sold For" is the total including
buyer's premium: what the buyer paid out, not what the seller received. Every row in this file
records `price_basis = total incl buyers premium`, because calling it a hammer price would be
wrong and because the difference is the house's fee.

So a result is a better fact than an ask — it is a completed transaction with a citable record
— but it is a fact about one watch, one room, one day. It is not a price list.

> **A sale price is a fact. An asking price is an advertisement. A bid is neither.**
> And an estimate is an advertisement too — the house's, not the seller's.

---

## Finding R1 — the estimates on this sale were low, and consistently so

37 of the 40 in-scope lots carried a conventional estimate range. Against the **high** end:

| Maker | n | Median multiple | Range |
|---|---|---|---|
| Akrivia | 1 | **7.02×** | — |
| Voutilainen | 2 | **4.39×** | 4.29× – 4.50× |
| F.P. Journe | 21 | **2.54×** | 1.43× – 5.85× |
| A. Lange & Söhne | 10 | **1.66×** | 0.80× – 3.30× |
| Greubel Forsey | 3 | **1.51×** | 1.02× – 1.97× |
| **All in scope** | **37** | **2.30×** | 0.80× – 7.02× |

**Thirty-five of thirty-seven lots sold above the high estimate.** The median lot sold at 2.3
times the top of its own published range.

Read that the right way round. It does not say these watches doubled in value. It says that if
you had walked into this sale having budgeted to the high estimate — which is what the catalogue
invites you to do — **you would have lost on thirty-five lots out of thirty-seven.**

That is the usable finding, and it is worth more than any single price in the file: at this
house, on these makers, the published estimate is not a guide to what you will have to pay.

## Finding R2 — Voutilainen twice, four and a half times over

| Lot | Watch | Estimate | Sold | Multiple |
|---|---|---|---|---|
| 6 | Voutilainen Retrograde Date, ref. 217 QRS | $120,000 – 240,000 | **$1,079,500** | **4.50×** |
| 107 | Voutilainen Vingt-8 | $100,000 – 200,000 | **$857,250** | **4.29×** |

Two lots, two sessions, within 0.21× of each other. The consistency is the interesting part —
one lot at 4.5× is a bidding war, two at 4.3× and 4.5× is a house that has not caught up with a
maker.

And the thing that makes it matter for this firm: **Voutilainen cannot be bought on Chrono24.**
There is no brand page. The 1,230-row ask layer contains not one Voutilainen and not one
Akrivia. For these two makers the auction room is not a comparison — it is the only market with
a published price at all.

**Two lots is not a pattern.** n=2 is written here so that nobody reads it as one. The Hong Kong
and Geneva sales will say whether it holds.

## Finding R3 — the two that did not beat the estimate were both Lange, and both small

| Lot | Watch | Estimate | Sold | Multiple |
|---|---|---|---|---|
| 13 | Little Lange 1 Soirée, ref. 813.044 | $30,000 – 60,000 | $48,260 | 0.80× |
| 39 | Little Lange 1 Moon Phase "Gold Flux", ref. 182.886 | $30,000 – 60,000 | $53,340 | 0.89× |

Both Little Lange 1. Both at the bottom of the sale by value. In a room that paid seven times
the estimate for a pièce unique, the ordinary, available, serially-produced thing sold inside
its range. That is what a functioning market looks like at the bottom and a thin one at the top.

## Finding R4 — the catalogue describes the watch; the listing describes the advertisement

Lot 39 is reference **182.886**. The ask layer holds two listings of the same reference:
£51,755 and £54,104, both United States, recorded 15 December — ten days after the sale.

The Phillips lot page states, in labelled fields: year circa 2022, movement no. 151'623, case
no. 254'791, material **18K white gold and diamonds**, calibre L121.2, 44 jewels, 36.8mm,
accessories itemised, and *property of the original owner*.

Neither Chrono24 listing mentions diamonds, in either direction.

The reference is shared. Whether the object is shared cannot be established from the listings.
This is the same trap as Finding 13 in the ask layer — same reference, different watch — and it
is the reason the two layers are never averaged together.

## Finding R5 — the sell-through is 196 of 196, which cannot be taken at face value

Every one of the 196 lots in this sale displays a "Sold For". Not one shows a withdrawal, a
pass, or a bought-in lot.

A 100% sell-through on a 196-lot sale would be remarkable. The likelier explanation is that the
results page displays only the lots that sold, and the unsolds are simply absent from it.

**Which of those is true is not yet established, and until it is, no sell-through rate is
published from this layer.** An auction's failures are as informative as its successes — a lot
that did not sell tells you the reserve was above the market — and a source that hides them
flatters every maker in it.

The Hong Kong XXIII and Geneva XXIV sales settle this: if those also show every lot sold, it is
display policy, not performance.

---

## What this layer must do next

1. **Hong Kong XXIII** (21–22 Nov 2026, `HK080426`) and **Geneva XXIV** (7–8 Nov 2026,
   `CH080426`) — the same six makers plus Voutilainen and Akrivia, same schema.
2. Settle Finding R5.
3. Go back far enough to get a *second observation of the same reference* at the same house.
   One result is a fact; two results are a trend; the ask layer can then be read against both.
4. Then Christie's, Sotheby's, Antiquorum, Bonhams.

## Currency

Every figure in `results_phillips.csv` is **USD, as published by the house**. Nothing has been
converted. The ask layer is in GBP. The two are not compared in this file, because a conversion
needs a rate and a date, and inventing either would be the same fault this Library exists to
correct. When a comparison is published it will state the rate and where it came from.

---

# Hong Kong XXIII added — 86 lots, two sales

**The Hong Kong Watch Auction: XXIII**, 21–22 November 2026, sale code `HK080426`. 325 lots
offered, 46 in scope. Figures in **HKD as published**; nothing converted.

| Maker | Lots now in the file |
|---|---|
| F.P. Journe | 42 |
| A. Lange & Söhne | 28 |
| De Bethune | 5 |
| Greubel Forsey | 4 |
| Voutilainen | 3 |
| MB&F | 2 |
| Akrivia | 1 |
| Laurent Ferrier | 1 |

## Finding R5, resolved — the results page is curated, and the gaps prove it

The Hong Kong sale runs from lot **801 to lot 1129**. That is 329 lot numbers. The page says
**325 lots** and lists 325.

Four numbers are simply absent from the sequence: **909, 1054, 1099 and 1124.** Not shown as
withdrawn, not shown as unsold — not present at all.

So the earlier worry is settled, and the answer is the uncomfortable one. **This is not a record
of a sale. It is a record of the lots that sold.** Anything withdrawn before the hammer, and
quite possibly anything that failed to reach its reserve, is deleted from the page rather than
marked on it.

That has three consequences, and they are now rules of this layer:

1. **No sell-through rate is ever published from this source.** 196 of 196 in New York and 325
   of 325 in Hong Kong are not performance figures. They are a display policy.
2. **Every multiple in this file is survivorship-biased upward.** The lots that failed are not
   in the denominator. "Median 1.78× over high estimate" means *of the lots that sold*, and must
   be written that way every time.
3. **A missing lot number is itself a datum.** Four watches were catalogued for Hong Kong and
   are not in the result. Printed catalogues and saved listings would say which. Worth getting.

## Finding R6 — Voutilainen, three times, two continents, two currencies

| Sale | Lot | Watch | Estimate high | Sold | Multiple |
|---|---|---|---|---|---|
| New York XV | 6 | Retrograde Date, ref. 217 QRS | $240,000 | $1,079,500 | **4.50×** |
| New York XV | 107 | Vingt-8 | $200,000 | $857,250 | **4.29×** |
| Hong Kong XXIII | 855 | Vingt-8, "Possibly Unique" | HK$2,500,000 | HK$8,953,500 | **3.58×** |

Three lots. Two sale rooms six thousand miles apart, three weeks apart, in different currencies.
**3.58×, 4.29×, 4.50×.**

n=3 is still small and is written as n=3. But the consistency across two markets is now harder
to dismiss than one hot lot was: this is a house whose estimates for one maker are reliably and
substantially under what the room pays.

And the firm's own interest in it: **Voutilainen has no Chrono24 brand page.** The 1,230-row ask
layer contains none. For a buyer, the auction room is the only published price that exists —
which makes the gap between estimate and result the only guidance available, and makes it
dangerous to budget from the catalogue.

## Finding R7 — the makers rank, and the ranking is not about the watches

80 in-scope lots with a conventional estimate range, across both sales, **of the lots that sold**:

| Maker | n | Median | Lowest | Highest |
|---|---|---|---|---|
| Akrivia | 1 | 7.02× | — | — |
| Voutilainen | 3 | **4.29×** | 3.58× | 4.50× |
| F.P. Journe | 36 | 2.34× | 1.19× | 5.86× |
| De Bethune | 5 | 1.48× | 0.99× | 2.70× |
| Greubel Forsey | 4 | 1.42× | 1.02× | 1.97× |
| Laurent Ferrier | 1 | 1.39× | — | — |
| A. Lange & Söhne | 28 | 1.27× | 0.64× | 3.30× |
| MB&F | 2 | 0.87× | 0.68× | 1.06× |
| **All** | **80** | **1.78×** | 0.64× | 7.02× |

Ten of eighty sold below the high estimate. Thirty-three of eighty sold at more than double it.

**The table measures Phillips, not the watches.** It says where the house's estimates track the
room and where they do not. Lange, the most heavily traded and most thoroughly referenced maker
in the file, is estimated most accurately — median 1.27×. Voutilainen, which has no public
market at all, is estimated worst. That is not a coincidence and it is the whole thesis of this
Library in one line: **estimates are accurate where public data exists, and wrong where it does
not.**

## Finding R8 — the Zeitwerk 140.032, measured both ways

The single best pairing in the Library, because it is the same reference in both layers.

| | |
|---|---|
| Ask layer, 15 Dec 2026 | **18 listings. £50,825 – £71,657. A 41% spread** |
| Phillips Hong Kong XXIII lot 1108, 21 Nov 2026 | estimate HK$250,000 – 450,000 |
| Result | **HK$406,400 — 0.90× high, inside the band** |

No currency conversion is needed to read this, because the point is dispersion, not level.
**Eighteen sellers cannot agree on one reference to within 41%. One room, given one example and
a published band, settled it inside the band.**

A conversion would let the two be compared on level as well, and that is worth doing — but it
needs a rate and a date, stated. It is not done here.

## What is still missing

- **Geneva XXIV** (`CH080426`, 7–8 November 2026) — the third of the three recent watch sales.
- A **second result for the same reference at the same house**, which needs older sales.
- The four missing Hong Kong lot numbers, from a catalogue rather than the results page.
- A sourced FX rate and date, so the two layers can be compared on level.

---

# Geneva XXIV added — three sales, 117 lots, the layer is now worth reading

**The Geneva Watch Auction: XXIV**, 7–8 November 2026, `CH080426`. 217 lots offered, 31 in
scope. Figures in **CHF as published**.

## Finding R9 — the Geneva numbering reconciles exactly, and confirms R5

Geneva runs lot 1 to lot 220, and the page says 217 lots.

- **Four numbers are absent:** 124, 131, 146, 210.
- **One extra exists:** 179A, a sub-lettered lot.

220 − 4 + 1 = **217.** Exact.

So the pattern holds across all three sales. The results page carries the lots that sold and
silently drops the rest. In New York the lot numbers happened to run clean so nothing showed;
in Hong Kong four gaps appeared; in Geneva four gaps and a sub-lot. **Only the arithmetic
reveals it, and only because the lot numbers are sequential.**

One further quirk, recorded because it is the single exception found in 738 lots read across
three sales: **Geneva lot 189, an Audemars Piguet estimated at CHF1,000–2,000, displays "Sold"
with no figure beside it.** Every other lot in all three sales shows a number. One lot sold for
an amount the house did not print.

## Finding R10 — Voutilainen, five times, three cities, three currencies

| Sale | Lot | Watch | Estimate high | Sold | Multiple |
|---|---|---|---|---|---|
| New York XV | 6 | Retrograde Date, ref. 217 QRS | $240,000 | $1,079,500 | **4.50×** |
| New York XV | 107 | Vingt-8 | $200,000 | $857,250 | **4.29×** |
| Geneva XXIV | 149 | Vingt-8 "Unique" | CHF160,000 | CHF635,000 | **3.97×** |
| Geneva XXIV | 216 | Vingt-8 Inversé "Unique" | CHF400,000 | CHF1,524,000 | **3.81×** |
| Hong Kong XXIII | 855 | Vingt-8 "Possibly Unique" | HK$2,500,000 | HK$8,953,500 | **3.58×** |

**Five lots. Three cities. Three currencies. Every one between 3.58× and 4.50×.**

The whole band is 0.92× wide. No other maker in the file is anything like this consistent —
Journe runs 1.19× to 7.68×, Lange 0.64× to 3.30×. Voutilainen does not vary.

n=5 is small and is still written as n=5. But five results inside a band that tight, across
three markets, is no longer one hot room. **Phillips estimates Voutilainen at roughly a quarter
of what Voutilainen fetches, and does so reliably.**

For a buyer this is the most directly actionable line in the Library: **if you intend to bid on
a Voutilainen at this house, the catalogue estimate is not your budget.** On this evidence you
need something close to four times the top of it.

And it remains the maker with no Chrono24 brand page at all — so the catalogue estimate is the
only published number a private buyer would ever see, and it is the one that misleads.

## Finding R11 — Greubel Forsey is the best-behaved market in the file

Seven lots across all three sales:

| Multiple | Sale | Lot | Watch | Estimate | Sold |
|---|---|---|---|---|---|
| 1.97× | New York | 159 | Double Balancier Convexe | $100–200,000 | $393,700 |
| 1.63× | Geneva | 33 | Double Tourbillon 30° Vision | CHF70–140,000 | CHF228,600 |
| 1.53× | Geneva | 215 | Invention Piece 3 | CHF120–240,000 | CHF368,300 |
| 1.51× | New York | 73 | Tourbillon 24 Secondes Vision | $80–160,000 | $241,300 |
| 1.34× | Hong Kong | 1106 | GMT Balancier Convexe | HK$1,020–1,800,000 | HK$2,413,000 |
| 1.02× | New York | 105 | Tourbillon 24 Secondes Contemporain | $100–200,000 | $203,200 |
| **0.87×** | Geneva | 162 | Balancier S | CHF80–160,000 | **CHF139,700** |

Median **1.51×**, and the whole range is 0.87× to 1.97× — the tightest of any maker in the file
with more than two lots, Lange included.

**One Greubel Forsey sold below its estimate and none sold at double it.** Against Journe at
2.51× median and a 7.68× top, this is a market where the house's estimate and the room broadly
agree.

That is useful in both directions, and it is the kind of statement only a firm with no stock
will make: **a Greubel Forsey estimate is roughly trustworthy and a Voutilainen estimate is
not.** Neither sentence is a judgement about the watches.

## Finding R12 — the same watch, in two rooms, three weeks apart

Where one model appears in more than one of the three sales, the house's own results differ:

| Watch | Sale A | Sale B |
|---|---|---|
| Journe Chronomètre Souverain "Nacre" | Geneva, CHF317,500 | New York, $431,800 |
| Journe Chronomètre Holland & Holland | Geneva, CHF520,700 | Hong Kong, HK$4,445,000 |
| Journe Élégante 48 | Geneva, CHF165,100 | Hong Kong, HK$1,270,000 |
| Journe Chronomètre Bleu | New York, $254,000 | Hong Kong, HK$1,524,000 |
| Laurent Ferrier Square Micro-Rotor | Geneva, CHF53,340 | Hong Kong, HK$304,800 |
| Lange Datograph Perpetual Tourbillon | Geneva, CHF279,400 (740.036FE) | New York, $469,900 (740.056FE) |

**This is the second observation the Library was always going to need, and it arrived early.**
These pairs are not yet comparable on level — that needs a sourced exchange rate and a date,
which is not done — but they are the same house, the same six weeks, and materially different
figures. Where a watch sells matters.

That is a finding worth the whole exercise, and it is the one a private buyer can least easily
reach on their own.

## The in-scope file now

| Maker | Lots | Median vs high estimate | Range |
|---|---|---|---|
| Akrivia | 1 | 7.02× | — |
| Voutilainen | 5 | **3.97×** | 3.58× – 4.50× |
| F.P. Journe | 48 | 2.51× | 1.19× – 7.68× |
| Greubel Forsey | 7 | 1.51× | 0.87× – 1.97× |
| De Bethune | 9 | 1.48× | 0.99× – 2.70× |
| Laurent Ferrier | 2 | 1.36× | 1.33× – 1.39× |
| A. Lange & Söhne | 35 | 1.22× | 0.64× – 3.30× |
| MB&F | 2 | 0.87× | 0.68× – 1.06× |
| **All (110 with a range)** | **117** | **1.78×** | 0.64× – 7.68× |

**Twelve of 110 sold below the high estimate — of the lots that sold.** R5 applies to every
figure in this table.

## Two things in this file to verify before anything is published from them

1. **Geneva lot 103**, F.P. Journe Octa Sport Automatique Réserve, model code **ARS2/AR2**,
   CHF35,000–70,000, sold **CHF152,400**. That model code also appears in a live private-client enquiry held outside this repository. The dial,
   case material and year are not established from the browse page. **Open the lot page before
   any comparison is drawn.** Same code is not the same watch — Finding 13 of the ask layer.
2. **Geneva lot 171**, Lange Odysseus Titanium "N°2", ref. **363.117**, estimated
   CHF30,000–60,000. The ask layer records three listings at 363.117 between £155,265 and
   £175,170. Those two cannot both be right. **Re-read the three ask rows.** The likeliest
   explanation is a reference mis-transcribed from a listing title, which would be the third
   such fault found — and would be written up like the other two.

---

## Finding R13 — a hypothesis tested and not supported: Greubel Forsey age against result

**The question, put on 15 December 2026:** are the early Greubel Forseys — the ones made
before the firm increased production — the ones that outperform?

It is a good question and it is testable, because every Phillips lot page carries a **case
number** and Greubel Forsey case numbers run sequentially. Seven lots across the three sales:

| Year | Case no. | Model | Result vs high estimate |
|---|---|---|---|
| 2006 | **00584** | Double Tourbillon 30° Vision, N°34 of 144 | 1.63× |
| 2010 | 01'781 | Invention Piece 3, N°07/11 | 1.53× |
| 2013 | 07/33 | Tourbillon 24 Secondes Contemporain | 1.02× |
| 2018 | 04'159 | Tourbillon 24 Secondes Vision, No. 25 | 1.51× |
| 2022 | 05'095 | Balancier S, 1 of 18 | **0.87×** |
| 2024 | 06'250 | Double Balancier Convexe, black carbon | **1.97×** |
| 2026 | 06'802 | GMT Balancier Convexe, 22 of 22 | 1.34× |

**Correlation between year and multiple: −0.06.** That is no relationship at all.

The three oldest average 1.39×. The three newest average 1.39×. The highest multiple in the
group is the 2024 carbon piece and the lowest is the 2022 titanium one — both modern.

**The hypothesis is not supported by this sample, and is not refuted by it either.** n=7 across
five different models cannot separate era from model, metal, complication or edition size. What
it can do is stop the claim being made as though it were established.

### Two things worth keeping from the exercise

**The case numbers are a real production record and they are now in the file.** 584 in 2006,
6,802 in 2026 — the sequence is the firm's own output, running in order, published by the
auction house on every lot page. No listing anywhere carries this. It is exactly the sort of
fact that is hard to establish and that nobody independent is establishing.

**Every future Greubel Forsey result now extends the test.** The column exists, seven points are
in it, and the question has a published answer that will improve. That is the Library working:
a question asked, a test run, a null result recorded rather than buried, and the apparatus left
behind so the next seven lots say more than these seven could.

⚠ **This finding is the template for how the Library answers a hypothesis.** Not "interesting
idea" and not "yes, early ones do better." A table, a number, and a plain statement of what the
sample can and cannot carry.

---

# Christie's added — and the most important finding in the Library so far

**Important Watches**, New York, 4 December 2026, sale 24504, 127 lots, published sale total
USD 29,413,880. Twenty-nine lots in scope. Figures in **USD as published**. Christie's
"Price realised" includes the buyer's premium, the same basis as Phillips "Sold For".

Two things Christie's does that Phillips does not, both of which make it the better source:

1. **The catalogue subtitle carries reference, movement number, case number and year on the
   browse page.** No lot page needed. This is the identity data the ask layer lacks.
2. **Christie's publishes a sale total.** Phillips does not.

## ⚠ Finding R14 — five model names in this file were mine, not Christie's

The first version of the Christie's rows was written by inferring model names from reference
families instead of reading the catalogue subtitle.

**It was spotted from a screenshot of the page:** lot 87, which I had recorded as an Odysseus,
is an **1815 Flyback Chronograph**. Reading the subtitles properly then found four more:

| Lot | What I wrote | What the catalogue says |
|---|---|---|
| 87 | Odysseus | **1815 Flyback Chronograph** |
| 30 | Chronomètre à Résonance | **LineSport Chronographe Rattrapante** |
| 52 | Répétition Souveraine | **Chronomètre à Résonance** |
| 53 | Octa | **Chronomètre Optimum** |
| 68 | unspecified | **Octa Réserve de Marche** |

Reading rather than inferring also produced three facts that change how rows are used:

- **Lot 130 is a clock**, a Pendulette Réveil Souveraine, not a wristwatch. Excluded from
  wristwatch comparisons, like the Luftwaffe observation watch in the ask layer.
- **Lot 46 is an Only Watch charity piece**, movement TMZ 1/1. Charity lots do not price like
  ordinary lots. **Flagged, and not pooled into the Voutilainen series.**
- **Lot 41 carries case no. 00630 and is dated 2012**, while Phillips Geneva lot 33 carries case
  no. 00584 and is dated 2006. Forty-six cases apart across six years, against 936 cases across
  the four years from 2018 to 2022. **This breaks the clean reading of case numbers as a single
  production sequence in R13** — there are probably parallel sequences per model line. R13's
  null result stands; its "the sequence is the firm's own output, running in order" does not,
  and is withdrawn.

**This is the third inference fault found in the Library in one day**, after model codes read as
references and a Wellendorff bracelet read as a price outlier. All three have the same shape:
**a field filled in from what the data probably means instead of what it says.** The rule earned
from them is now the Library's first rule.

> ⚠ **If it is not printed on the page, it does not go in the file. "Probably" is not a source.**

## 🔑 Finding R15 — the multiple measures the auction house, not the watch

Same six weeks. Same makers. Same basis — total including premium against the published high
estimate.

| | Lots | Median | Sold below high estimate |
|---|---|---|---|
| **Phillips** (3 sales) | 110 | **1.78×** | 12 — **11%** |
| **Christie's** (1 sale) | 29 | **1.15×** | 9 — **31%** |

Controlling for maker, the gap holds:

| Maker | Phillips | Christie's |
|---|---|---|
| F.P. Journe | 2.51× (n=48) | **1.54×** (n=9) |
| A. Lange & Söhne | 1.22× (n=35) | **1.12×** (n=6) |

🔑 **Phillips estimates low and Christie's estimates close.** That is a statement about two
businesses, not about watches, and it falsifies the most natural reading of Finding R1.

R1 said: 35 of 37 New York lots beat their high estimate, so the estimates were low. True — but
only of **Phillips's** estimates. A buyer who learned "auction estimates run low, budget well
above them" from the Phillips data and then bid at Christie's would be using the wrong rule in a
room where nearly a third of lots failed to reach their high estimate.

⇒ **"Above estimate" is meaningless without naming the house.** Every multiple in this Library
is now reported with its house attached, and multiples from different houses are never pooled
into one figure.

That rule costs us the headline number. The headline number was wrong.

## Finding R16 — the independent market is a tenth of the room

Christie's Important Watches, by maker, as catalogued:

| | Lots | Share |
|---|---|---|
| Patek Philippe (all forms) | 53 | 42% |
| Rolex | 16 | 13% |
| Audemars Piguet | 8 | 6% |
| Cartier | 8 | 6% |
| **The big three alone** | **77** | **61%** |
| Everything in our scope | 29 | 23% |

Of those 29, **nine are makers the Library did not previously cover**: Ferdinand Berthoud,
Richard Mille (×3), Bovet, Jacob & Co. And three more appeared at Phillips Geneva — **Roger
Smith** (CHF914,400), **Dino Falcone**, **Roger Dubuis** — plus De Grisogono and a Harry
Winston Opus co-signed with Journe.

**Four sales produced nine makers we do not cover.** The scope is not a finished list and should
never have been written as one. The right method is the one that produced this table: **read the
sales and let the catalogues name the universe.**

## Finding R17 — the lot-number gaps appear at Christie's too

Christie's runs lot 1 to lot 130 and lists 127. **Lots 9, 109 and 122 are absent.**

The Phillips finding R5 was derived from one house. It now holds at two, with no overlap in
systems, catalogue software or staff. **Published auction results omit unsold lots silently, as
a matter of industry practice rather than one house's habit.** Every sell-through figure in the
Library remains unpublishable, and every multiple remains survivorship-biased upward.

## Finding R18 — the worst result in the Library

**Lot 99. Jacob & Co Astronomia Solar Bitcoin, number 17 of 25, 2024.** Estimated
USD 90,000–180,000. Sold for **USD 83,200** — below the low estimate, at **0.46× the high**.

It is the only lot in 139 results that failed to reach its low estimate, and the second-worst is
not close.

The Library does not say why, because the Library does not know why, and one lot is one lot. It
records the figure and moves on. ⇒ That restraint is the whole discipline: **the temptation to
write a sentence about a Bitcoin watch is exactly the kind of sentence this firm does not
write.**

---

## 🔑 Finding R19 — one reference, one edition, one city, one week, two houses

**A. Lange & Söhne Lange 1 Tourbillon, ref. 704.025, a limited edition of 150 pieces.**
Two of those 150 were sold in New York in the first week of December 2026, by two houses, three
days apart.

| | Phillips, 5–6 Dec, lot 14 | Christie's, 4 Dec, lot 17 |
|---|---|---|
| Edition number | **85** of 150 | **127** of 150 |
| Year | 2001 | 2000 |
| Movement no. | 16'091 | 16'170 |
| Case no. | 129'335 | 129'377 |
| Provenance | formerly collection of **Jean Todt** | none stated |
| **Estimate** | **$70,000 – 140,000** | **$50,000 – 70,000** |
| **Sold** | **$228,600** | **$179,200** |
| Multiple of high estimate | 1.63× | **2.56×** |

Two case numbers forty-two apart. The same watch, in any sense a buyer cares about.

### Three things follow, and the third is the business

**1. Phillips estimated the same reference at twice Christie's.** High estimate $140,000 against
$70,000. This is R15 reduced to a single pair: the estimate is the house's instrument, and the
two houses were pointing it in different directions in the same week.

**2. The higher multiple is the lower price.** Christie's lot "beat its estimate" by 2.56× and
sold for **$49,400 less** than the Phillips lot that managed only 1.63×.

🔑 **A buyer ranking these two watches by how far they beat their estimates would choose the
cheaper-selling one and believe it was the stronger result.** The multiple measures the
estimate. It does not measure the watch, and it does not measure the market.

**3. The difference that might be real is the one nobody quoted.** The Phillips watch carried a
named former owner. Whether Jean Todt's ownership is worth the $49,400 is not established here —
n=2, different edition numbers, different rooms, and the provenance was not priced separately by
anyone. ⚠ **It is recorded as an open question, not an answer.** What can be said is that it is
the only stated difference between the two lots, and that it was missed on the first pass of
this file.

### What this cost to find, and what it is worth

Nothing in that table required access, a subscription, or a contact. It required reading two
public lot pages carefully and noticing that one reference appeared twice.

⇒ It is also unquotable from either house alone. Phillips's own page shows a strong result.
Christie's own page shows a stronger multiple. **Only the pair shows that the multiple is
backwards**, and neither house has any reason to put the pair in front of a buyer.

> That is the whole case for an independent record: not better data than the houses have — the
> same data, read across them, by someone with nothing to sell in either room.
