# External sources — what we hold, where it came from, and how far to trust it

The Library has two trust grades and they are never mixed in one figure.

| Grade | Meaning |
|---|---|
| **verified** | Read off a named page by us, with the URL in the row. Re-checkable by anyone. |
| **aggregate** | Taken from someone else's published dataset. Licensed, attributed, and **not traceable to a lot page.** |

Everything in `results_phillips.csv` and `results_christies.csv` is **verified**.
Everything in this folder is **aggregate**.

---

## Mazalgo Watch Auction Market Index — 2026 Q2

- **File:** `mazalgo-watch-auction-index-2026-q2.csv`
- **Retrieved:** 15 December 2026, from https://mazalgo.com/reports/watch-auction-index
- **Licence:** CC BY 4.0. Attribution required, in this exact form:
  *"Mazalgo Watch Auction Market Index, https://mazalgo.com/reports/watch-auction-index"*
- **Stated coverage:** 8,175 verified auction sales, 2025-10-06 to 2026-06-01, across the
  1,000 most-traded references.

### What the file actually contains

**809 rows, and they are not sales.** Each row is one reference with three or more sales,
summarised: brand, model, reference, number of auctions, velocity per month, median, min, max,
trend, papers %, box %. The 7,793 individual sales behind those 809 rows are **not** in the
file.

⚠ The index page says 8,175 sales and the About page says "19,000+ auction records". These are
three different figures for three different things. **Quote none of them as the size of this
file.** The file is 809 reference-level summaries covering 7,793 sales.

### Who publishes it, and why that matters

From Mazalgo's own pages, quoted because it decides how the data is held:

- **"Mazalgo is a watch trading workbench for luxury watch dealers and traders."** It sells a
  supervised AI agent that prepares market briefs and drafts outreach for traders.
- Its data streams include a **WhatsApp dealer-group bridge**, the eBay Browse API, and
  Reddit/WatchUSeek forum scans every 15–30 minutes — **mixed in with auction records.**
- On how the reports are made: the numbers are computed from source data, but the narrative is
  **drafted by AI**, and **"No person reads each one line by line before it publishes."**
- They state the limit themselves: **"Informational, not trading advice."**

**This does not disqualify the data.** The numbers are computed from collected sources, the
licence is clean, and the publisher is open about the method — which is more than most. It
decides three things:

1. It is **aggregate**, never **verified**. No row of it is traceable to a lot page.
2. A figure from it is **never** published beside a verified figure as though they were the
   same kind of fact.
3. ⚠ It is a **dealer-facing** product. Dealer-facing data is not neutral about dealers. Where
   it and our own reading disagree, we re-read the page. We do not split the difference.

### What is in it, by brand

| | References | Sales |
|---|---|---|
| Rolex | 192 | 3,536 |
| Omega | 194 | 1,393 |
| Tudor | 60 | 1,090 |
| Breitling | 100 | 561 |
| Panerai | 61 | 307 |
| Cartier | 38 | 178 |
| IWC | 34 | 163 |
| *the other 22 brands* | 130 | 565 |

**Rolex, Omega and Tudor are 6,019 of 7,793 sales — 77%.**

🔑 **Independent references in the entire file: five.** MB&F M.A.D. 1, M.A.D 2 and M.A.D.1S,
one Audemars Piguet Millenary, one H. Moser Pioneer. Nothing from F.P. Journe, A. Lange &
Söhne, Greubel Forsey, De Bethune, Laurent Ferrier, Voutilainen, Akrivia, Philippe Dufour,
Richard Mille or any of the other makers the Library covers.

⇒ That is the finding, and it did not need the data — only the file listing. **The free,
well-made, widely-cited dataset of what watches actually sell for contains almost nothing about
the watches this firm is asked about.** The independents are absent not because anyone excluded
them, but because the index covers the *most-traded* references and independents do not trade
often enough to qualify.

> The market with the best public data is the one where an independent read is worth least.
> The market with none is where a buyer is most exposed. They are not the same market.

### One figure worth keeping

**Median spread from lowest to highest sale, across all 809 references with 3+ sales: 32%.**
Quartiles at 20% and 54%. Maximum 500%.

Our own ask layer found a 17% median spread across repeated A. Lange & Söhne references.

⚠ **These two numbers are not comparable and must never be printed as a pair without this
caveat.** Mazalgo's is *sold* prices for one reference spread over eight months, in which the
market itself moved. Ours is *asking* prices for one reference at a single moment. They measure
different things. What can be said is that both are large, and that neither supports the idea
that a reference has "a price".
