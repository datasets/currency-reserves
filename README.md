The world's central banks hold more Canadian dollars than Chinese renminbi: 2.5% of their reserves against 2.1% in late 2026. This dataset gives the currency make-up of the foreign exchange reserves held by the world's central banks every quarter since 1999, as shares and in US dollars, from the IMF's survey of Currency Composition of Official Foreign Exchange Reserves (COFER). It is updated monthly.

## What stands out

- **The dollar's share has fallen by 15 points.** It was 71% of the world's reserves in early 1999 and 56% in the third quarter of 2026, its lowest in the series. Dollar reserves still total about $7.4 trillion of $13.1 trillion.
- **The euro and the renminbi have barely gained.** The euro holds 21%, up from 18% in 1999 and below its 2009 peak of 24%; China's renminbi holds 2%, below its 2021-22 peak of about 2.9%.
- **The shift has gone to smaller currencies.** Currencies other than the dollar, euro, yen, pound and Swiss franc made up 2% of reserves in 1999 and 13% in 2026: the Canadian and Australian dollars (2.5% and 2.4%), the renminbi (2.1%) and a long tail of others.

## Data

- `data/currency-shares.csv`: each quarter's share of world reserves held in the US dollar, euro, renminbi, yen, pound, Canadian dollar, Australian dollar, Swiss franc and other currencies, in percent.
- `data/reserves.csv`: the same in billions of US dollars, with total reserves and the share whose currency composition the IMF estimated.

The renminbi has been shown separately since the end of 2016 and the Canadian and Australian dollars since the end of 2012; before that they are in "other".

## Method and caveats

Central banks report the currency composition of their reserves to the IMF confidentially, and the IMF publishes only world and group totals. Shares move with exchange rates as well as with central banks' choices: when the dollar strengthens, its share rises even if nobody buys dollars. In its current edition the IMF estimates the currency composition of reserves whose holders do not report it (about 10% of reserves in 2025-26), so shares cover all reserves from 2000 and differ somewhat from older editions, which covered only reported ("allocated") reserves; in 1999 part of reserves remains unallocated, so the 1999 amounts cover only reported reserves (about 77% of the total) and jump at the start of 2000; compare shares, not amounts, across that point. Gold is not included.

## Source and licence

International Monetary Fund, [Currency Composition of Official Foreign Exchange Reserves (COFER)](https://data.imf.org/en/datasets/IMF.STA:COFER), from the IMF SDMX API, retrieved 19 December 2026 and archived in `archive/`.

Terms: the IMF's [Special Terms for Statistical Data](https://www.imf.org/en/About/copyright-and-terms) let users "download, extract, copy, create derivative works, publish, distribute, and use Data obtained from IMF Sites", provided the data "appear accurately with attribution to the IMF as the source" and are not intentionally altered in ways that affect their nature or accuracy; anyone passing the data on should make reasonable efforts to pass these terms on too (please do), anyone selling it as a standalone product must tell buyers it is free from the IMF, and other commercial reuse needs a request to copyright@imf.org. Source: International Monetary Fund, Currency Composition of Official Foreign Exchange Reserves (COFER). Changes made here: world quarterly series selected, shares rounded to two decimals and amounts converted to billions of US dollars.

## Upkeep

Living, updated monthly. The IMF releases COFER quarterly, about three months after each quarter ends; a GitHub Action (`.github/workflows/update.yml`) checks on the 3rd of each month (`scripts/fetch.sh`), rebuilds the CSVs (`scripts/build.py`) and commits them when they change, after a data check.
