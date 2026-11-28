# Quality review, round 6

- Rubric version 1. Reviewer: claude-opus-5-5 (builder: a different model family). Reviewed head `7dfeb97aaf64113e0e93404f2fe4fa5bb34d38a8` (clean, equal to origin/main). Reviewed at 2026-11-28T21:22:57Z.
- Scope: wrote only `QUALITY.json` and this file. Heavy runs went through the workload gate. Network reads: one fresh-clone `feed_history.py capture`.

**Overall 8/10 (rounds 3, 5, 8, 8, 8, 8).** Every round-five gap is closed: the builder's probe kills all 30 mutants, the published-count test runs from a committed fixture in a clean clone, and the nearest-write range is printed and honestly qualified. Seven dimensions reach 9 or 10. Code stays at 8 for the same reason as round five, in a different place: the timing table under the counts is untested, and three of my fresh mutants change printed RESULTS figures with every test green.

| Dimension | R5 | R6 | One-line reason |
| --- | ---: | ---: | --- |
| Answer | 10 | 10 | Unchanged and accurate. |
| Evidence | 9 | 10 | Nearest-write values are printed by a command and RESULTS states the window they need. |
| Reproducibility | 10 | 10 | Fresh clone: live capture, replay 588/4/8/1, chart `--check` passed; fixture test runs. |
| Usefulness | 9 | 9 | One fund on one chain; a screened second pair could be measured now. |
| Completeness | 10 | 10 | Brief delivered. |
| Documentation | 9 | 10 | ROADMAP, STATE, README and HANDOFF agree with the code and each other. |
| Post kit | 10 | 10 | Four one-claim text drafts, each linked to RESULTS. Design approval is Rahil's. |
| Code | 8 | 8 | 8/13 fresh mutants killed; three survivors change printed timing figures (longest interval, quantiles, weekend gaps). |
| **Overall (lowest)** | **8** | **8** | |

## What I ran

| Check | Result |
| --- | --- |
| Fresh clone `python3 -m unittest discover -s tests -v` | 45 tests, 1 skipped, OK; published-count test ran from the 169 KB fixture |
| `scripts/mutation_probe.py` (TMPDIR on disk) | 30/30 killed, exit 0 |
| Fresh clone `issuer_history.py`, `feed_history.py capture`, `replay`, `render_chart.py --check` | all exit 0; delivery statuses after 4, next_change 588, unknown 1, unseen 8 |
| Authorized checkout `chronicle_check.py replay` | nearest writes for the eight 2026 labels match RESULTS (values in QUALITY.json) |

## Fresh mutants (13, ustb_metrics.py, clean-clone suite, each reverted; tree clean)

8 killed: repeat-spell start, ambiguous-candidate label, successor completeness, changed requirement for on-date status, end-of-day bisect, first-interval exclusion, month-end detection, period split. Survivors: largest interval min (printed), quantile interpolation (printed), weekend kind (printed), observed_through boundary, proxy-phase interval check. A first pass showed a false survivor from a stale bytecode cache; all results here are from runs with bytecode disabled.

## Round-5 gaps

| Gap | Status |
| --- | --- |
| Code: published-number mutants | Closed (30/30) |
| Code: published-count test skipped in clean clone | Closed |
| Evidence: nearest-write range | Closed |
| Documentation: ROADMAP and link text | Closed |
| Reproducibility: post-Nov-30 recapture (time) | Open, not scored |
| Evidence: publication-time polling (Rahil) | Open, not scored |

## Remaining agent fixes

1. Code: pin the RESULTS timing table (quantiles, longest interval, weekend and holiday gaps) in the fixture test; add the observed_through and proxy-phase edge cases.
2. Usefulness: measure one more screened pair (for example BENJI/FOBXX) with the same core.

Rahil: chart and draft approval, posting, optional EDGAR identity and polling window.

---

# Quality review, round 5

- Rubric version: 1
- Reviewer: claude-opus-5-5. The builder was GPT-6.2 Sol, so the reviewer comes from a different model family. Fresh pass; every check was rerun.
- Reviewed head: `fee39ee118be95fb7673f3650568bc28ac821c41` (clean tree, equal to `origin/main`). It contains the repair commit `acc0a14` and a planning-only `ROADMAP.md` commit.
- Reviewed at: 2026-11-28T20:02:41Z
- Scope: wrote only `QUALITY.json` and this file. No network captures; I replayed the committed and locally pinned captures. Runs went through the workload gate. No rate limit was hit.

**Overall 8/10 (rounds: 3, 5, 8, 8, 8).** All five agent-owned round-four gaps are closed. The README now leads with the like-for-like 2026 window and explains Chronicle's 2025 non-NAV writes. Near values are a separate tested category. The chart title is now the claim. The specific mutants from round four are killed. Code still sets the cap. In a fresh probe of the older summary rules, two single-line mutants change numbers printed in RESULTS (the 283/132 heartbeat row and "51 Monday posts out of 58 Friday-labelled changes") and every test stays green. The new published-count test is also skipped in any clean clone.

| Dimension | R4 | R5 | One-line reason |
| --- | ---: | ---: | --- |
| Answer | 9 | 10 | The H1 is the question, the first paragraph gives the plain answer, and the Chronicle comparison now leads with 2026 (222 vs 205, 0 vs 11) and says what the 2025 labels measure. |
| Evidence | 9 | 9 | Near values are listed with both values and tested. Every number I rechecked matches. One prose range ("0.94 to 1.01 bp" for the eight skipped labels) is not printed by any command, and it does not hold for Feb 2 or Feb 17 inside the stated window. |
| Reproducibility | 10 | 10 | 39/39 tests pass on 3.14.8 and 3.10 with captures present (38 + 1 skipped in a clean clone). Every offline replay exits 0. The Chronicle replay SHA-256 `86c024ff…` and SVG `a4a9248a…` match HANDOFF. `render --check` passes. The post-Nov-30 recheck waits on time. |
| Usefulness | 9 | 9 | Same scope; the like-for-like window and near-value split make the Chronicle comparison citable. Only one issuer and feed pair qualifies today. |
| Completeness | 10 | 10 | Brief (reshaped) delivered; nothing half-built. |
| Documentation | 9 | 9 | STATE and HANDOFF are current and role-named. ROADMAP's "Current state" still lists the round-four gaps as open and proposes fixing them. The README and docs/README link text still says "round-four". |
| Post kit | 9 | 10 | Claim title, 20 visible words, 588/4/8/1 marks, render check and receipt hashes agree. The drafts are text-only, one claim each, and linked. Design approval stays with Rahil. |
| Code | 8 | 8 | 10 of 17 fresh mutants survive. Two change published RESULTS numbers and one changes printed replay output. The published-count test only runs where the ignored captures exist. |
| **Overall (lowest)** | **8** | **8** | |

## What the reviewer ran

| Check | Result |
| --- | --- |
| `python3 -m unittest discover -s tests`, clean clone (3.14.8) | 39 run, OK, 1 skipped (`test_published_counts_replay_exactly_from_the_pinned_captures`: captures are git-ignored) |
| Same suite with pinned captures present (3.14.8 and 3.10 via uv) | 39/39 OK |
| `feed_history.py replay`, `chronicle_check.py replay`, `issuer_history.py`, `report_checks.py replay`, `render_chart.py … --check` | All exit 0. The Chronicle replay SHA-256 `86c024ff6793…` matches HANDOFF, and `docs/ustb-gap.svg` regenerated byte-identical (`a4a9248add98…`). |
| Independent script over `data/chronicle/events.json` and the Chainlink delivery rows (not the project's compare code) | 877 events, 655 exact. Before Nov 11, 2025 UTC: 216 writes, $6.16 to $11.73, 171 with two decimals or fewer, 0 equal to any label. 2026: Chainlink 222 on date; Chronicle 205 on date, 11 with no exact value. Near values Oct 16 +0.005, Oct 30 −0.075 and Nov 4 +0.028 bp, all posted on the successor date. These match README and RESULTS. |
| Nearest-write check for the other eight 2026 unseen labels | Six are about −0.94 to −1.01 bp inside the window. Feb 2: −2.84 bp inside the window (10.975524 held on Feb 2 and Feb 3) and +0.97 bp on Feb 4. Feb 17: no write in the window, and the nearest is +0.94 bp on Feb 19. |

## Mutation probe (17 single-line mutants, each reverted, scratch copy)

Killed (7): near-value window start `<=`→`<`, the 0.1 bp bound `<=`→`<`, `NEAR_VALUE_BP` 0.1→0.2, `ambiguous_rounds` `>1`→`>=1`, and three round-four survivors rerun in a clean clone: issuer values without the 10¹² scale, ties counted as `count(1)`, and the repeat-value threshold `>1`→`>2`.

Survived (10):
- **Published numbers change:** `interval_over_heartbeat` `>`→`>=` (RESULTS heartbeat row 283/132 → 291/137) and `friday_to_monday` `+3*DAY`→`+2*DAY` (51 → 0; full history 105 → 0).
- **Printed output changes:** `paired_without_successor=len(paired)` (1 → 247) and `weekday_steps` `<5`→`<=5` (one-step rounds 274 → 223).
- **Chart bytes change:** the title highlight width `+80`→`+60`. The suite misses it; only the README's `render --check` catches it.
- **Equivalent on pinned data (untested rules):** `post_activation` `>`→`>=`, `pre_activation_events` `<`→`<=`, near values also computed for `unknown`, `min` instead of `max` for the activation day, and the Chronicle `right_censored` `>=`→`>`.

## Round-4 gaps

| Gap | Status |
| --- | --- |
| Code: published 655/877 and six untested Chronicle rules | Closed (round-four survivors now killed; new survivors elsewhere) |
| Evidence: README leads with 2026, 2025 non-NAV caveat | Closed |
| Evidence: near-value category | Closed |
| Post kit: chart title as claim | Closed |
| Documentation: "Astra", stale STATE/HANDOFF | Closed (ROADMAP is a new stale point) |
| Reproducibility: post-revision recapture | Open (time) |
| Evidence: publication-time polling | Open (Rahil, optional) |

## Remaining gaps

Agent:
1. Test `interval_over_heartbeat` at exactly 95,400 s, `friday_to_monday`, `paired_without_successor` and `weekday_steps`, and byte-check the chart inside the suite.
2. Make the published-count test run in a clean clone from a small committed fixture, or document that it needs the captures.
3. Print the nearest write for each unseen label, or reword the "0.94 to 1.01 bp" sentence to what was measured.
4. Bring ROADMAP "Current state" and the README and docs/README review links up to date.

Time: the recapture after November 30. Rahil: chart and draft approval, posting, the optional EDGAR identity and the optional polling window. Details are in `QUALITY.json`.

---

# Quality review, round 4

- Rubric version: 1
- Reviewer: claude-opus-5-5. The builder was GPT-6.2 Sol, so the reviewer comes from a different model family. Fresh pass; every check was rerun.
- Reviewed head: `4cd7c98ef18aa9ad44bcb25a89f7c7d61b581849`, clean tree, equal to `origin/main`. The research commit is `c1916c2`; `4cd7c98` changes only records.
- Reviewed at: 2026-11-28T19:05:55Z
- Scope: wrote only `QUALITY.json` and this file. Network reads were one block header and one `latestRoundData` at the pin through keyless RPC. I did not rerun the full Chainlink or Chronicle captures; I replayed the committed captures. Runs went through the workload gate.

**Overall 8/10 (rounds: 3, 5, 8, 8).** The big round-three gaps are closed: the Chronicle comparison now covers the consumer's full history with a second log sweep, the by-period split is reported, and absence from all 920 stored rounds is checked. Code sets the score. The new Chronicle comparison code has untested rules, and one single-line mutant silently changes a published number. Two evidence points also need agent work: how the README frames Chronicle's 2025 "unseen" values, and the near-matches counted as unseen in 2026.

| Dimension | R3 | R4 | One-line reason |
| --- | ---: | ---: | --- |
| Answer | 8 | 9 | H1 is the question and the first paragraph answers it (588 of 601, about 9:10 a.m., seven of eight unseen from 2024). The README's Chronicle line (337 vs 236; 1 vs 93 unseen) misleads without the 2025 caveat. |
| Evidence | 9 | 9 | Absence from all 920 rounds and the second log sweep close round three. New: 82 of Chronicle's 93 unseen labels fall in a period when its consumer carried no USTB NAV, and three 2026 "unseen" values were followed by values within 0.08 bp. |
| Reproducibility | 10 | 10 | 34/34 tests on 3.14 and 3.10; offline replays exit 0; Chronicle replay SHA-256 `2482b61c…` and SVG SHA-256 `29ad83e6…` match HANDOFF; the pinned block hash and `latestRoundData` answer 11,291,441 match live. |
| Usefulness | 8 | 9 | Full-history Chronicle comparison, by-period reliability and named prior art. The like-for-like comparison window is not the one the README leads with. |
| Completeness | 9 | 10 | Chronicle pair delivered over its full public history. The post-November-30 issuer recheck waits on time. |
| Documentation | 9 | 9 | jq, current-review links and HANDOFF title fixed. STATE and HANDOFF credit "Astra" without explanation and open with the round-four retry. |
| Post kit | 8 | 9 | Draft 1 gives the full outcome; chart labels fixed. The chart title is still "Chainlink USTB". |
| Code | 9 | 8 | Capture failure paths and after/before statuses are now tested. 7 of my 12 mutants survive; one changes the published "655 of 877" count with no failing test. |
| **Overall (lowest)** | **8** | **8** | |

## What the reviewer ran

| Check | Result |
| --- | --- |
| `python3 -m unittest discover -s tests` (3.14.8, 3.10) | 34/34 OK on both |
| `issuer_history.py`, `feed_history.py replay`, `render_chart.py … --check`, `chronicle_check.py replay`, `report_checks.py replay` | All exit 0. Chainlink 588 / 4 / 8 / 1; unseen absent from all stored rounds = 8; 920 rounds all matching. Chronicle 337 / 236 on date, 1 / 93 unseen, medians 33,047 s (09:10:47) and 41,549 s (11:32:29), 81 earlier, 165 later, median difference 8,586 s, 655 of 877 exact events. |
| Digests | Chronicle replay `2482b61ca285…` and SVG `29ad83e6124f…` match HANDOFF; events `ordered_log_sha256` `25b4e94eb3dd…` matches the committed receipt (358 ranges). |
| Live keyless reads at block 26,503,879 | Block hash `0x4763fd00…6249f` matches; proxy `latestRoundData` answer 11,291,441 = the November 24 NAV $11.291441. |
| Chronicle unseen check (my script over `data/chronicle/events.json`) | Before November 11, 2025: 216 writes, all two-decimal, ranging $6.16–$11.73; only 12 equal a recent label rounded to cents. 2026: eight unseen labels have an adjacent-day value (about ±1 bp); three were followed by near values: Oct 16 (+0.005 bp), Oct 30 (−0.076 bp), Nov 4 (+0.028 bp). |

## Mutation probe (12 single-line mutants, reverted)

Killed (5): after/before swapped, period split moved by a day, left-censoring disabled, NYSE session count from the label day, `changed` true for the first round.
Survived (7). Of these, one changes published output: dropping the 10¹² scale on issuer values changes `exact_matching_events` (RESULTS: 655 of 877). Six leave both replay outputs byte-identical (untested rules): unseen cutoff `<`→`<=`, spell start after a label gap, repeat-value ambiguity `>1`→`>2`, earlier-than-label ambiguity boundary, ties counted as earlier, and the complete-label guard on `next_changes`.

## Round-3 gaps

| Gap | Status |
| --- | --- |
| Answer: plain first line | Closed |
| Usefulness: 12-day Chronicle sample | Closed |
| Usefulness: by-period, prior art | Closed |
| Evidence: absence from all rounds; Chronicle completeness | Closed |
| Post kit: draft 1, chart labels and title | Partly (title unchanged) |
| Completeness: Chronicle pair | Closed |
| Code: Chronicle failure paths; after status | Closed (new survivors) |
| Documentation: stale labels, jq | Closed |
| Reproducibility: post-revision recapture | Open (time) |
| Evidence: publication-time polling | Open (Rahil, optional) |

## Remaining gaps

Agent: (1) test `exact_matching_events` and the six untested rules; (2) lead the README comparison with the like-for-like 2026 window and state that the 2025 consumer writes were not NAV values; (3) separate near values from skipped labels in the Chronicle unseen count; (4) make the chart title a claim; (5) update STATE/HANDOFF and explain or drop "Astra". Time: recapture after November 30. Rahil: chart and draft approval, posting, optional EDGAR identity and polling window. Details in `QUALITY.json`.

---

# Quality review, round 3

This is an independent review under rubric v1 of commit `75fe51c317caf3f9c73029339983f5a048b80213`, carried out on 2026-11-27 UTC. The reviewer wrote none of the reviewed code or documents. The commit history does not record which model built the project. The dashboard owner should confirm that the builder came from a different model family, as the rubric requires. Scores and gaps are also recorded in [`QUALITY.json`](../QUALITY.json).

**Overall: 8/10.** Answer, usefulness and the post kit share the cap. Previous rounds scored 3/10 and 5/10. Every round 2 defect is fixed. The headline is now true and is the strongest count the evidence supports. The forward-filled labels are cut at the official NAV date. The chart is honest. The drafts no longer invite a staleness reading. An independent recomputation from raw inputs reproduced every headline number exactly. Three things keep the project from a 9:

- The README does not answer the question in plain words.
- The Chronicle cross-check uses 12 days of a public history that runs to about 16 months.
- The results never say that 7 of the 8 skipped values fall in the first six months.

| Dimension | Score | Reason |
| --- | ---: | --- |
| Answer | 8 | The headline is correct, unhedged and not overclaimed. It does not pass the 10-second test, because the question is never stated and the H1 uses the coined term "next issuer value-change date". The plain answer, about 09:10 New York time on the next valuation morning, appears further down. |
| Evidence | 9 | Every number checked traces to replay output or a cited source. The five layers stay separate, and each limit sits next to its claim. Two gaps are minor. RESULTS can state that the 8 unseen values appear in none of the 920 stored rounds. Chronicle completeness rests on one third-party index. |
| Reproducibility | 10 | A fresh clone reproduced both pinned chain hashes, the normalized issuer digest and the exact chart bytes, even though the live financials bytes differed. The Chronicle, OUSG and live issuer replays also passed. Tests pass on Python 3.10 and 3.14. The only open item waits on time: a recapture after the issuer revises late-November labels. |
| Usefulness | 8 | The project measures delivery on real data, lists the skipped values and checks fidelity exactly. That goes beyond NavBridge's simulated data and the vendor's heartbeat setting. Three things are missing. The results do not show that reliability improved after 2024. The comparison with a second oracle is too small to rank the feeds, although enough history is public. The README never names the prior art. |
| Completeness | 9 | The reshaped brief is delivered: the availability gate, then the USTB study across weekends, holidays, month-end, heartbeat, deviation, a chart and review. The Chronicle pair covers only a short sample of its public history. |
| Documentation | 9 | The documents agree with the code and with each other on every number checked. Some labels are stale ("Round 2" link text, the HANDOFF title). Prior art is missing from the README. `jq` is used in METHOD but not listed. |
| Post kit | 8 | The chart passes its automated checks. Drafts 2 to 4 are accurate and each makes one claim. Draft 1 drops the 8 values that never posted, and its wording is hard to parse. The chart title "Chainlink USTB" states no point. The lone "Superstate" label at bottom left reads as an orphan word. |
| Code | 9 | The tests are behavioural and cover the round 2 gaps: Saturday posts, Columbus Day, the digest staying fixed under live revision, the 23:59:59 boundary and a tampered reference. Chronicle capture verification has no failure-path tests. The `after` status from `analyze()` is never asserted directly. |

## What the reviewer ran

All commands ran in a fresh clone at the reviewed head, in a scratch directory outside the repository. Captures ran through the host workload scheduler and used public, keyless endpoints only.

- **Tests.** `python3 -m unittest discover -s tests`: **25/25 pass** on Python 3.14.8 and 3.10.
- **USTB capture.** `python3 scripts/feed_history.py capture` from public dRPC at 05:05 UTC, then `replay`, then `render_chart.py … --check`. All three exited 0.
  - The chain hash `da192d93…` and the normalized label hash `f71f3296…` matched the pinned references.
  - The live financials bytes differed from the pinned snapshot but still reported `official.nav_date = 2026-11-24`.
  - The SVG SHA-256 is `4e7a2a20…5b97452`, matching the post receipt.
- **Independent recomputation.** A separate script read the raw `chain.json` and `issuer.json` without the project's metrics code. It rebuilt the active stream: phase 1 rounds 1–40, then phase 2 from round 26 at the switch-block time. It then classified every value spell from June 27, 2024 to November 24, 2026. Results:
  - 1,057 labels, 889 active rounds (40 in phase 1), and 889 of 889 matching an issuer value.
  - 601 spell starts: 588 posted on the next change date, 4 one day after, 8 unseen and 1 unknown.
  - 582 posted on the literal next NYSE session date. Sessions elapsed were {0: 1, 1: 584, 2: 8}.
  - The four late labels (2024-08-01, 2024-08-27, 2024-10-31, 2026-10-30) and the eight unseen dates were identical to RESULTS.
- **Secondary USTB figures.** The review-window column, timing table, intervals, daily-gap rows, the July 29 arithmetic, the month-end counts (29/28/26/27) and the September 30 example all match the replay.
- **Chronicle.** `python3 scripts/chronicle_check.py capture`, then `replay`: 25 events. All seven paired time differences match the RESULTS table, from +1,176 s to −11,100 s.
- **OUSG.** `python3 scripts/report_checks.py capture`, then `replay`: 14 pairs, and every PDF and chart byte check passed. The minimum, median and maximum residuals are 0.0000072, 0.0000223 and 0.0142862 bp, with 13 of 14 at or below 0.000071 bp. These match RESULTS.
- **Issuer history.** `python3 scripts/issuer_history.py` (offline) and `--live`: the gate is {USTB, BENJI} 2/6 and the benchmarks are {USTB, USDY, BENJI} 3/6. The live run skipped EDGAR because no authorized SEC identity was set, and it marked verification incomplete, as documented.
- **Not rerun.** The USDY oracle check needs the issuer's 277 MB archive. `report_checks.py` is unchanged since round 2, which reproduced it.
- **Chart.** The SVG was rendered at 342, 680 and 1360 px. Labels do not collide. Mark counts are 588, 4, 8 and 1.
- **Chronicle history check.** One keyless Blockscout v2 read at block 23,500,000 confirmed that the Chronicle consumer emitted `Poked` events in September 2025.
- **Privacy.** A scan of the tracked files found no machine paths, personal contacts or keys.

## Findings

### 1. The answer needs a plain-language first line (answer, agent)

The README's H1 reads "588 of 593 matched changes posted on the next issuer value-change date". It is exact, but a stranger has to decode "issuer value-change date" and work out the question. The evidence supports a plainer answer: Chainlink's Ethereum USTB feed posted each Superstate NAV on the next valuation morning, at a median of 09:09:47 ET, for 588 of 601 values. Four posted a day late, 8 never posted and 1 is too recent to classify. The coined term can become the definition beneath that answer. Using 601 as the denominator also puts the skipped values into the headline claim, instead of leaving them in the next sentence.

### 2. Reliability changed after 2024 (usefulness, agent)

Grouping the replay's delivery statuses by label year gives:

| Labels | On next change date | One day late | Unseen | Unknown | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| Jun 27 – Dec 31, 2024 | 118 | 3 | 7 | 0 | 128 |
| Jan 1, 2025 – Nov 24, 2026 | 470 | 1 | 1 | 1 | 473 |

An integrator would care most about this split. The repository does not report it. Compute it in `ustb_metrics.analyze`, add a test and show it in RESULTS.

### 3. The Chronicle comparison can cover its full public history (usefulness and completeness, agent)

The capture's own router check shows the Chronicle consumer has been the router target since block 22,926,115 (July 2025), and Blockscout serves its `Poked` events from at least September 2025. The comparison stops at 7 values because `consumer_logs` walks at most four index pages. RESULTS correctly says the sample supports no ranking. Paging the full history, with paced requests and the existing per-log inclusion checks, would turn the anecdote into a two-oracle delivery comparison covering about 340 values. Few other public studies offer that.

### 4. Evidence refinements (evidence, agent)

- None of the 8 unseen values appears in any of the 920 stored rounds, including the 31 rounds on inactive aggregators. RESULTS can say so, with a replay field and a test, instead of stopping at "cause unknown".
- Chronicle event discovery depends on the Blockscout index. RPC checks confirm that each listed log was included in a block, but nothing confirms that no log was missed. Cross-check with chunked `eth_getLogs` calls or a second index.

### 5. Chart and drafts (post kit, agent; design approval is Rahil's)

- **Draft 1.** It reports 588 of 593 without the 8 values that never posted. Rewrite it as one claim over 601 values that names the skipped ones. Drafts 2 (the Friday NAV), 3 (Veterans Day) and 4 (September month-end) are accurate line by line against the replay.
- **Chart.** The title "Chainlink USTB" is a label, not a point. Use a claim of 20 words or fewer. Relabel the orphaned "Superstate" as "Superstate label date". Rename "Unseen" and "Unknown" so they read differently at a glance, for example "Never posted" and "Too recent". Rerun `render --check` and preflight, then update the hashes in `post-review.json` and HANDOFF.

### 6. Code (code, agent)

Add failure-path tests for Chronicle capture verification:

- a mismatched block hash or timestamp;
- a log missing from its receipt;
- index pages that overflow the page limit;
- a router switch from a nonzero address;
- an adapter end state that differs from the last event.

Add an `analyze()` case that asserts the `after` status and the one-day offset.

### 7. Documentation (documentation, agent)

Update the README and docs/README link text to "current quality review". Retitle HANDOFF for the round that implements these fixes. Add a prior-art sentence to the README, and list `jq` as an optional tool.

## What holds up

- **Exact fidelity.** All 920 stored and all 889 active answers equal an issuer value. The phase crossover is verified on chain at blocks 20,464,406 and 20,464,407.
- **Cutoff.** The cutoff is the earlier of the last complete UTC date and the official NAV date. The digest stays fixed across live revisions, which both a regression test and this round's fresh capture confirm. November 24's post is correctly left unclassified.
- **Two date tests.** The NYSE-date test and the issuer value-change test are reported separately, with exact definitions. The Saturday posts and bond-market holiday carries are named.
- **Daily-gap caveat.** The daily gaps are presented as retrospective, never as staleness against a NAV that was public at the time.
- **Other products.** The BENJI filing clocks, OUSG residuals and USDY oracle agreement keep their own definitions and limits.

## Items that do not lower the score

- **Time.** After 2026-11-30, rerun the clean-clone capture, replay and chart byte check once Superstate finalizes its late-November NAVs. Record the result in HANDOFF.
- **Rahil.** Four decisions remain:
  - design approval of the chart and draft texts;
  - whether and when to post;
  - optional live EDGAR verification with a genuine organizational `SEC_USER_AGENT`;
  - an optional single polling window to measure when Superstate publishes its NAV.

## Score history

| Round | Head | Overall |
| --- | --- | ---: |
| 1 | unrecorded (pre-release local revision) | 3 |
| 2 | `9752755` | 5 |
| 3 | `75fe51c` | 8 |

Orchestrator confirmation: GPT-6.2 Sol built the scientific slices. Each quality review ran as a fresh Claude Opus 5.5 task.
