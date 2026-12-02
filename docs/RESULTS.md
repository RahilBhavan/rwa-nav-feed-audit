# NAV feed audit results

**How quickly did Chainlink post Superstate’s USTB NAV?** It delivered **588 of 601 values on the next date Superstate’s labelled NAV changed**, usually around **9:10 a.m. New York time**. Four appeared a day after that date, eight were unseen at the pin, and one appeared onchain without a finalized successor date in the issuer history. The next NAV change is a date-based proxy for the valuation schedule. The actual strike and publication times are unknown. [Inputs and clocks](METHOD.md#join-clocks-and-denominators) · [Source register](SOURCES.md#ustb)

![Timeline of Chainlink’s Ethereum delivery for 601 Superstate USTB value changes. 588 posted on the next issuer value-change date, four posted a day after, eight were unseen at the pin, and one has unknown timing.](ustb-gap.svg)

## Full history and coverage

The Ethereum pin is block **26,503,879**, November 27, 2026 at 03:33:11 UTC. Chainlink round counts extend through November 26 UTC. The last date available in Superstate’s official NAV field at the original capture was **November 24**, so label and daily measures stop there. Chainlink’s directory attributes its feed to the **Asset Manager API** and lists **Superstate** as auditor. Exact agreement measures delivery of a shared source.

| Check | Full history from Jun 27, 2024 | Review window from Sep 27, 2025 |
| --- | ---: | ---: |
| Active observations matching any issuer value exactly | 889 / 889 | 430 / 430 |
| Distinct issuer values observed by the pin | 593 / 601 | 289 / 289 |
| In-scope UTC dates with daily comparisons | 881 | 424 |
| Matched changed rounds | 593 | 289 |
| Posted on the next issuer value-change date | 588 | 287 |
| No following finalized issuer change for the matched round | 1 | 1 |
| Posted on the literal next NYSE session date | 582 | 284 |
| Exactly one NYSE session elapsed through posting date | 584 | 284 |
| Exactly two NYSE sessions elapsed | 8 | 5 |
| Zero NYSE sessions elapsed | 1 | 0 |

The digest covers 1,057 consecutive API date labels from January 3, 2024 through November 24, 2026. Later dates returned $11.291441 as a forward fill, including November 28 in a November 27 request. The narrower issuer cohort from September 29, 2025 contains 288 distinct values on 422 labels, all observed by the pin. The review round window starts on September 27 and includes the September 25 carry and the change from the September 26 label first posted September 29. That last change is included in review round timing and outside the review label-start cohort.

At the pin, contiguous lookup yielded 46 phase 1 and 874 phase 2 rounds. The crossover left 40 phase 1 and 849 phase 2 rounds active. All 920 stored rounds match an issuer value, including 31 inactive rounds excluded from the delivery figures. The eight unseen values were first labelled July 26, August 7, August 16, August 28, September 30, October 15 and December 4 in 2024, and August 13 in 2025. Each had a following issuer change and chain follow-up beyond that date. **None of the eight appears in any of the 920 stored rounds**, including the 31 on inactive aggregators. The cause of the omissions and any delivery after the pin are unknown. [Proxy reconstruction](METHOD.md#study-pair-and-cutoff)

| Issuer label period | Next change date | One day after | Unseen at pin | No finalized successor | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| Jun 27–Dec 31, 2024 | 118 | 3 | 7 | 0 | 128 |
| Jan 1, 2025–Nov 24, 2026 | 470 | 1 | 1 | 1 | 473 |

Seven of the eight unseen values and three of the four day-after posts came from 2024 labels. The replay computes these cohorts from the spell-start dates.

## Update timing and intervals

| Measure | Full history | Review round window |
| --- | ---: | ---: |
| Median hours since 00:00 UTC of the matched label, changed rounds | 37.33 h | 37.81 h |
| 90th percentile, changed rounds | 85.26 h | 85.70 h |
| Maximum, changed rounds | 110.18 h | 110.18 h |
| Median New York local time, changed rounds | 09:09:47 ET | 09:10:47 ET |
| Same-phase intervals with both endpoints inside the window | 887 | 429 |
| Median interval | 86,412 s | 86,412 s |
| Intervals over the published 95,400 s heartbeat | 283 | 132 |
| Longest observed interval | 95,484 s | 95,484 s |
| Median / 90th percentile absolute gap to previous UTC label at in-scope rounds | 0 / 1.19 bp | 0 / 1.01 bp |

These four changes posted one calendar day after the next issuer value-change date. Both Saturday posts occurred after one NYSE session had elapsed and both fail the literal next-session-date test.

| Issuer label | Next issuer change | Posting time in New York |
| --- | --- | --- |
| 2024-08-01 | Aug 2 | Sat Aug 3, 09:09:23 EDT |
| 2024-08-27 | Aug 28 | Thu Aug 29, 09:09:47 EDT |
| 2024-10-31 | Nov 1 | Sat Nov 2, 09:09:35 EDT |
| 2026-10-30 | Nov 2 | Tue Nov 3, 07:10:23 EST |

Six further NYSE-date exceptions posted on the next issuer **value-change** date. Superstate labels carry the prior value across Columbus Day (Oct 14, 2024, Oct 13, 2025 and Oct 12, 2026) and Veterans Day (Nov 11 in each year). SIFMA recommends full bond-market closures on those days. NYSE counts each as a session. Equal labels alone leave open whether the fund struck an unchanged NAV. Conversely, the Jan 8, 2025 value posted the next issuer value-change date, Jan 9 at 09:08:47 EST, when NYSE had a special closure and SIFMA recommended an early close. November 24, 2026’s value posted November 25 at 09:13:47 EST. It meets the NYSE test and is unclassified on the issuer proxy. [Business-day references](SOURCES.md#business-day-references)

The longest date-to-chain case was the Friday, February 13, 2026 label. It posted Tuesday, February 17 at 14:10:47 UTC (09:10:47 EST) after the Monday NYSE holiday. The review window contained 51 Monday posts out of 58 Friday-labelled changes. Its 122 weekend rounds all repeated the previous answer. The 121 in-window intervals ending on weekend rounds range from 95,400 to 95,472 seconds. The full-history interval maximum of 95,484 seconds occurred twice, ending March 15, 2025 at 15:40:11 UTC and October 13, 2025 at 20:42:23 UTC. The 84-second difference from the captured directory heartbeat gives no evidence of a particular trigger or service breach. New York conversions use daylight saving time, including 13:15:35 UTC → 09:15:35 EDT in October and 12:10:23 UTC → 07:10:23 EST in November. [Timing definitions](METHOD.md#join-clocks-and-denominators)

## Daily gaps

This comparison pairs the feed at **23:59:59 UTC** with the same-date issuer label from the later capture. Given the observed forward fills, that final labelled value may still have been unpublished at the sampling instant. These gaps measure retrospective differences to dated values. The data cannot establish stale prices against a contemporaneously available issuer NAV.

| Case | USD/share onchain | USD/share issuer label | Signed gap |
| --- | ---: | ---: | ---: |
| Jul 29, 2024, largest full-history UTC-close gap | 10.290755 | 10.296792 | −5.8630 bp |
| Aug 31–Sep 2, 2024, Labor Day weekend and holiday | 10.343571 | 10.349578 | −5.8041 bp |
| Oct 14, 2025, largest UTC-close gap in the review window | 10.852878 | 10.857540 | −4.2938 bp |
| Nov 11, 2025, Veterans Day | 10.884770 | 10.888154 | −3.1080 bp |
| Oct 3–4, 2026, weekend example | 11.231053 | 11.232233 | −1.0505 bp |

Each row is `10,000 × (onchain − issuer) / issuer`. On July 29, the feed held July 25’s $10.290755. July 26’s $10.295283 was one of the eight unseen values. The July 29 label exceeds the feed by $0.006037, comprising $0.004528 from July 25 to 26 and $0.001509 from July 26 to 29. This arithmetic establishes the role of the missing intermediate value in the comparison. Labor Day was the largest UTC-close holiday gap under both the federal and NYSE definitions.

On Veterans Day 2025, the 16:40:47 UTC update retained the November 7 NAV. The November 11 issuer label carried the November 10 NAV. That NAV first posted November 12 at 14:10:35 UTC (09:10:35 EST), on the next issuer value-change date. November 11 also had the review window’s largest absolute gap to the previous UTC label at a round. On October 3–4, 2026 the feed held Thursday’s value and the issuer series carried Friday’s. Friday’s NAV posted Monday, October 5 at 13:15:35 UTC (09:15:35 EDT), on the next issuer value-change date. The largest weekend UTC-close gap in the review window was −1.9839 bp, first observed November 29, 2025. [Weekend and holiday inputs](SOURCES.md#ustb)

## Month-end

Of 29 completed NYSE month-ends in scope, 28 had an observed value from a spell that began on the month-end label. **26 of those 28** posted on the literal next NYSE session date. Exactly one session elapsed before 27 of the 28, including the Thursday October 31, 2024 value that posted Saturday. The September 30, 2024 value was unseen through the pin. The October 30, 2026 value posted after two sessions. In the later window, the **September 30, 2026 $11.229908 NAV posted October 1 at 13:17:35 UTC** (09:17:35 EDT), 37.29 hours from 00:00 UTC of its label. [Month-end method](METHOD.md#join-clocks-and-denominators)

## Chronicle comparison

Across **340 shared issuer NAV values** labelled July 16, 2025 through November 24, 2026, Chainlink posted **337** on the next issuer NAV change date and the Chronicle router’s consumer posted **236**. The two feeds were observed through the same Ethereum block. This comparison starts the day after router activation. It measures consumer writes across the full router window. Chronicle’s Chainlink-compatible adapter was deployed later, on April 10, 2026. [Method](METHOD.md#chronicle-comparison) · [Contract records](SOURCES.md#chronicle-ustb)

| Delivery against the next issuer NAV change date | Chainlink | Chronicle consumer |
| --- | ---: | ---: |
| On the date | 337 | 236 |
| Before the date | 0 | 3 |
| After the date | 1 | 7 |
| Exact value unseen at the pin | 1 | 93 |
| Unknown date classification | 1 | 1 |
| Total shared labels | 340 | 340 |
| Median New York posting time across the same 246 pairs with finalized successors | 09:10:47 | 11:32:29 |

Chronicle posted earlier for 81 of the 246 pairs and later for 165, with a median paired difference of **2 hours 23 minutes later**. November 24’s value reached both feeds on November 25. Its successor is outside the pinned issuer series, so it is excluded from the paired timing summary and stays unknown in the date counts. No shared label was left-censored at activation. An unseen value means the exact issuer amount did not appear by the pin. Other writes can still occur in that period.

| Shared label period | Labels | Chainlink on date / unseen | Chronicle on date / unseen | Chronicle unseen with a near value |
| --- | ---: | ---: | ---: | ---: |
| Jul 16–Dec 31, 2025 | 116 | 115 / 1 | 31 / 82 | 0 of 82 |
| Jan 1–Nov 24, 2026 | 224 | 222 / 0 | 205 / 11 | 3 of 11 |

**The 2026 window is the like-for-like comparison:** 222 against 205 on the date, and 0 against 11 unseen. The 2025 labels mostly measure when Chronicle’s consumer began carrying the NAV. Eighty-two of the 93 unseen labels are 2025 labels (July 16 to November 18, 2025). Before November 11, 2025 (UTC) the consumer wrote 216 values, none equal to any of the 601 USTB labels. They range from $6.16 to $11.73 and 171 of them have two decimals or fewer, so they do not track the NAV.

Exact match stays the primary rule. A **near value** is a Chronicle write within 0.1 bp of an unseen label’s NAV, posted from the label date through the successor date (New York time). Three of the eleven unseen 2026 values have one. Eight do not. For each, `python3 scripts/chronicle_check.py replay` prints the nearest write (smallest absolute difference) from the label date to three days after the successor date under `chronicle_unseen_nearest_writes`. Those writes are 0.940 to 1.013 bp from the NAV, about one day of accrual, which fits a skipped label day. Four were posted inside the window (Jan 16, Jan 23, Feb 6 and Feb 13, each 0.94 to 1.01 bp below the NAV). Four were posted after the successor date (Jan 8, Feb 2, Feb 17 and Aug 26, each 0.94 to 0.97 bp above it). Inside the window alone, Feb 2 has only a write 2.84 bp below the NAV and Feb 17 has none. The 0.94 to 1.01 bp range therefore needs the three-day extension. None of the 82 unseen 2025 labels has a near value by this rule.

| Label | Issuer NAV | Chronicle write | Difference | Chronicle posted (ET) | Successor date |
| --- | ---: | ---: | ---: | --- | --- |
| Oct 16, 2026 | 11.247678 | 11.247684 | +0.005 bp | Oct 19, 10:00:11 | Oct 19 |
| Oct 30, 2026 | 11.263157 | 11.263072 | −0.075 bp | Nov 2, 03:37:35 | Nov 2 |
| Nov 4, 2026 | 11.268694 | 11.268726 | +0.028 bp | Nov 5, 02:26:35 | Nov 5 |

These three look like a precision or revision difference rather than a missed delivery, but the source trail does not establish the cause. The replay reports them as `chronicle_unseen_near_values`.

The difference was concentrated in 2025. None of the 76 NAV values first labelled July 16 through October 31, 2025 appeared exactly in Chronicle’s consumer by the pin. The consumer did record values during that period. Its first write, on July 18 at 13:31:11 UTC, carried $6.16. The first exact match in the log history was $10.888154 on November 11, 2025 at 09:13:23 UTC. Over the full deployment-to-pin history, **655 of 877** events matched a finalized issuer value exactly, including repeated writes. The source trail does not identify the schedule, operating intent or value basis for the unmatched early writes.

The complete consumer stream is pinned to **22,926,094–26,503,879**. Blockscout v2’s 38 pages and a separate keyless Ethereum `eth_getLogs` sweep across 358 contiguous ranges agreed on all 877 events. Each was checked against its transaction receipt and block header. [Capture evidence](../tests/evidence/chronicle-capture.json) · [Replay commands](METHOD.md#replay-and-verification)

## Other products

### Second measured pair: Spiko USTBL (Ethereum Chainlink)

Running the same `ustb_metrics.analyze()` core on **Spiko USTBL** (Chainlink SmartData `USTBL NAV` proxy `0x477e363c51Ab0C4D13B22CD6B57D56d4a3Cb7Abe`, `porSource: Fund Administrator`, 97,200 s heartbeat) against Spiko’s public daily NAV API (`public-api.spiko.io/v0/net-asset-values/USTBL`) at the same Ethereum cutoff block **26,503,879** shows that USTB’s “next NAV-change date, ~9:10 a.m. ET” schedule does **not** generalize across tokenized Treasury funds (`python3 scripts/spiko_ustbl.py`).

| Measure (through block 26,503,879) | Superstate USTB (Chainlink) | Spiko USTBL (Chainlink) |
| --- | ---: | ---: |
| Chainlink `porSource` | Asset Manager API | Fund Administrator |
| Label span covered | Jun 27, 2024–Nov 24, 2026 | Dec 3, 2024–Nov 26, 2026 |
| Active rounds matching an issuer value | 889 / 889 | 820 / 820 |
| Distinct issuer values observed by pin | 593 / 601 | 487 / 490 |
| Posted **before** next NAV-change date (same-day ET) | 0 | 479 |
| Posted **on** next NAV-change date | 588 | 4 |
| Posted **after** next NAV-change date | 4 | 0 |
| Unseen at pin | 8 | 3 |
| Unknown classification | 1 | 4 |
| Median hours since 00:00 UTC of matched label | 37.33 h | 15.56 h |
| Median New York posting time (changed rounds) | 09:09:47 ET | 11:14:34 ET |

Spiko USTBL delivers **479 of 490** distinct NAV labels **same-day** (before the next issuer NAV-change date, median **15.56 h** after 00:00 UTC of the label date, around **11:15 a.m. ET** / 16:15–17:15 UTC; 90th percentile 17.14 h), compared with USTB’s T+1 next-morning delivery (37.33 h, ~9:10 a.m. ET). Only four Spiko labels posted on the next NAV-change date (`2026-02-06`, `2026-02-19`, `2026-08-06`, `2026-10-21`), and the three unseen values (`2026-10-16`, `2026-10-19`, `2026-10-20`) form a single contiguous three-session gap immediately before `2026-10-21` posted on October 22. Of the 480 changed rounds first seen on their own ET date, 479 belong to the before-next-change cohort. The additional final round lacks an observed successor. The four `unknown` labels are the initial Dec 3, 2024 round (`changed=False`), two Dec 2024 Sunday-dated API labels (`2024-12-08`, `2024-12-15`) whose exact values had already been posted onchain the preceding Friday, and the final Nov 25, 2026 value whose next change fell after the cutoff.

### Other screened products

| Product | Comparable evidence and limit |
| --- | --- |
| BUIDL | BNY documents class-specific NAV onchain, and launch materials state a $1 target. The reviewed offchain materials did not contain dated valuations for a matching share class. [Sources](SOURCES.md#buidl) |
| USTB | Public dated NAV/share and a matched Ethereum primary feed. The Chronicle comparison covers all shared labels after router activation. Other wrappers, providers and networks are outside the measured scope. [Full history](#full-history-and-coverage) · [Chronicle comparison](#chronicle-comparison) |
| USYC | The API indexes its own onchain price reports. A comparison against its parent feed would reuse the same reports. [Sources](SOURCES.md#usyc) |
| OUSG | Administrator statements support a return check. The checked fund-wide accounts do not expose a corresponding per-token denominator. [Return cross-check](#ousg-return-cross-check) |
| USDY | Ondo USDY LLC reports publish accrued USD/token note principal. The old USDY oracle can be evaluated retrospectively at matched timestamps, subject to the range and clock limits below. [Note principal](#usdy-note-principal) |
| BENJI | Franklin files daily FOBXX market-based NAV per share. No matched BENJI Ethereum Chainlink feed was identified in the checked directory. [Filing availability](#benji-filing-availability) |

The initial dated issuer fund NAV screen admitted USTB and BENJI, **2 of 6**. Including USDY LLC’s distinct accrued principal benchmark gives **3 of 6** dated per-unit references. Offline issuer replay derives these selections from the evidence properties. Live mode reports complete fetched row counts and their date bounds. [Source eligibility](METHOD.md#other-product-references)

### BENJI filing availability

Franklin’s September and October 2026 Form N-MFP3 Item B.6 includes 21 and 22 daily close observations, respectively, all at **$1.0000** per share at reporting precision. The September filing was accepted October 6 at **15:46:56 EDT** and the October filing November 6 at **11:20:09 EST**. Both were accepted six calendar dates after report month-end. October’s acceptance was seven calendar dates after the last valuation label, October 30. These are SEC acceptance offsets, so an earlier public availability time for the valuations remains unknown. A generic-client probe of the September index and XML returned HTTP 403. The acceptance times were separately checked on the publicly rendered index pages. [Filing indices and XML](SOURCES.md#benji)

### OUSG return cross-check

The November document table yielded 14 one-day Ondo I LP account statements through November 25, with dates from November 6 to 25. No earlier November statement appeared in the table snapshot. The minimum, median and maximum absolute residual between derived accounting and chart returns were **0.00000720**, **0.00002232** and **0.01428620 bp**. Thirteen of 14 were within **0.000071 bp**. On November 24, the accounting return was 0.86268802 bp and the chart return 0.84840182 bp. That deviation and the absence of unit-level administrator values leave the chart’s exact lineage open.

For example, on November 23 the formula uses `10,000 × 105,379.91 / (342,831,549.04 + 716,651.64 − 999,978.97)`, giving **3.07635256 bp**. The chart’s November 23 and 24 midnight UTC buckets give `10,000 × (117.373629 / 117.337532 − 1)`, or **3.07633878 bp**. The downloadable evidence receipt lists each statement’s public URL, UTC fetch time and SHA-256. The replay computes every residual directly from the PDFs. [Paired return method](METHOD.md#other-product-references) · [Capture receipt](../tests/evidence/ousg-capture.json)

### USDY note principal

The table compares four May 2025 Ondo USDY LLC **Section C Reference Token** principal figures with the legacy Dynamic Rate Oracle’s `getPrice()` at each report date’s last Ethereum block at or before 23:59:59 UTC. The later retrospective `getPriceHistorical()` computation at study block 26,503,879 returns identical integers for all four dates. The oracle matches all four reports at six-decimal precision, with a largest absolute unrounded difference of **0.00340 bp** relative to the note principal. The report’s end-of-day timezone and publication time remain unknown. [Addresses, reports and contract source](SOURCES.md#usdy)

| Report date | Ethereum block | Report USD/token | Legacy oracle USD/token |
| --- | ---: | ---: | ---: |
| May 2, 2025 | 22,399,543 | 1.088693 | 1.08869325 |
| May 5, 2025 | 22,420,967 | 1.089066 | 1.08906575 |
| May 6, 2025 | 22,428,091 | 1.089190 | 1.08918995 |
| May 9, 2025 | 22,449,297 | 1.089563 | 1.08956263 |

The oracle integers use 18 decimals. To recover the signed difference use `10,000 × (oracle − note) / note`, then compare the oracle rounded to six decimals with the report. These are same-issuer pricing checks against accrued note principal.
