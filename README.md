# The Bowland Assay Library

**293 completed auction results for independent watchmaking, every one traceable to the page it
was read from.** Free, open, and published with its own mistakes attached.

Compiled by [Bowland Assay](https://bowlandmarque.com), which holds no stock, takes no
commission, and never acts for both sides of a sale.

---

## What this is

Two auction houses, six sales, 50 makers, 293 lots. Each row carries the house, the sale, the
lot number, the published estimate, what it sold for, the currency as printed, and a URL to the
lot.

| | |
|---|---|
| `data/results_phillips.csv` | Phillips, five sales, New York / Geneva / Hong Kong |
| `data/results_christies.csv` | Christie's, one sale, New York |
| `FINDINGS.md` | Nineteen findings, including the ones that turned out to be wrong |
| `SOURCES.md` | External datasets, who publishes them, and how far they can be trusted |
| `validate.py` | Eleven checks. Run it. It has refused our own work. |

```
python validate.py
```

## What it is not

**It is not a price guide**, and no figure in it is a valuation. A sale price is one
transaction: the underbidder's limit plus one increment. An estimate is not a valuation either —
it is the auction house's own marketing instrument.

**It is not complete.** Published auction results silently omit the lots that did not sell. We
established this by counting lot numbers against stated lot counts, and it holds at both houses:
Phillips omitted lots 909, 1054, 1099 and 1124 in one sale and 124, 131, 146 and 210 in another;
Christie's omitted 9, 109 and 122. ⚠ **Every multiple in this file is therefore biased upward,
and no sell-through rate can honestly be computed from it.**

**It is not neutral about auction houses, because the data is not.** See Finding R15.

---

## Three things in here worth your time

### The multiple measures the house, not the watch

Same six weeks, same makers, same basis:

| | Lots | Median result vs high estimate | Sold below high estimate |
|---|---|---|---|
| Phillips | 110 | **1.78×** | 11% |
| Christie's | 29 | **1.15×** | 31% |

It holds controlling for maker — F.P. Journe at 2.51× against 1.54×, A. Lange & Söhne at 1.22×
against 1.12×. **Phillips estimates low and Christie's estimates close.** "Beat the estimate" is
meaningless without naming the house, so nothing in this file pools multiples across houses.

### The higher multiple can be the lower price

A. Lange & Söhne Lange 1 Tourbillon, ref. 704.025, a limited edition of 150. Two of those 150
sold in New York in the same week, three days apart:

| | Estimate | Sold | Multiple |
|---|---|---|---|
| Phillips, lot 14 (no. 85 of 150) | $70,000–140,000 | **$228,600** | 1.63× |
| Christie's, lot 17 (no. 127 of 150) | $50,000–70,000 | **$179,200** | **2.56×** |

Rank those two by how far they beat their estimates and you pick the one that sold for $49,400
less. Neither house has any reason to show you the pair.

### A finding we published and then killed, in under two hours

Finding R10 reported that Voutilainen results sat in a tight band of 3.58× to 4.50× across five
lots, and called it the most actionable line in the Library. Six more results arrived the same
evening. **The range is now 2.38× to 7.67× across eleven lots, with no pattern.**

R10 remains in `FINDINGS.md`, marked dead, with the data that killed it. ⇒ That is the point of
publishing findings rather than conclusions.

---

## Our own mistakes, listed

Five faults were found in this data on the day it was built, and all five are written up in
`FINDINGS.md` rather than quietly corrected:

1. **Model codes filed as references.** F.P. Journe sellers write model codes; they are not
   references, and grouping on them is wrong.
2. **A bracelet read as a price outlier.** A 382% spread on one Lange reference turned out to be
   gold-bracelet versions of the same watch mixed in with the rest.
3. **Five model names inferred, not read.** A lot recorded as an Odysseus was an 1815 Flyback
   Chronograph. Spotted from a photograph of the page.
4. **A regex of ours that required a three-letter currency prefix**, so a first pass reported
   every Hong Kong lot as having no price.
5. **A column shift on import**, caught by `validate.py`, which reported 87 errors and refused
   the commit.

> **The rule earned from them, and the first rule of this Library:
> if it is not printed on the page, it does not go in the file. "Probably" is not a source.**

---

## Scope

Independent and high watchmaking. We do not cover Rolex, Patek Philippe or Audemars Piguet
beyond what a sale happens to contain, because those markets are already well served — a Rolex
Datejust 126300 had 194 public sales in eight months and a published median anyone can read for
nothing.

The makers here were not chosen from a list. **They were taken from the catalogues**, which is
why they include Otsuka Lotec, Oscillon, Kikuchi Nakagawa, Christian Klings, Yosuke Sekiguchi,
Ondrej Berkus, Genus, Dürstein and Cie and others that appear on no published index of the
market.

🔑 The largest free dataset of what watches actually sell for contains **five** independent
references in 809. That absence is the reason this file exists.

---

## Licence and citation

Published under [CC BY 4.0](LICENSE). Use it, build on it, sell work based on it. Attribute it:

> The Bowland Assay Library, https://github.com/bovairdnick/bowland-assay-library

The underlying figures are facts published by the auction houses themselves, and each row cites
the page it came from. Go and check them. **If you find an error, open an issue and it will be
published as one.**
