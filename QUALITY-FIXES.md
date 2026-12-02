# Quality round 8 fixes

Addressed all agent-owned gaps from the round-6 `QUALITY.json` review (`reviewed_head`: `7dfeb97aaf64113e0e93404f2fe4fa5bb34d38a8`). No USTB headline numbers or `QUALITY.json` scores were changed.

| Gap | Dimension | Owner | Commit | Summary |
| --- | --- | --- | --- | --- |
| 1 | code | agent | `4c779bf` | Expanded `test_published_counts_replay_exactly_from_the_committed_fixture` in `tests/test_feed_history.py` to assert full and window `changed_label_hours` p50/p90, `interval_seconds` p50/max (95,484 s), `max_interval_ending_utc`, `abs_previous_utc_label_gap_bp` p50/p90, and `daily_close_by_kind` weekend `n` and `max_abs`. Added synthetic `analyze()` test covering exact `observed_through` inclusion and cross-phase interval suppression. Added all 5 mutants as group `r6` in `scripts/mutation_probe.py` (35/35 killed). |
| 2 | usefulness | agent | `4c779bf` | Added a second measured fund pair using the same `ustb_metrics.analyze()` core: **Spiko USTBL** (Chainlink `USTBL NAV` proxy `0x477e363c...`, `porSource: Fund Administrator`) vs Spiko's public daily NAV API at the same study cutoff block 26,503,879 (`scripts/spiko_ustbl.py`, `tests/evidence/spiko-ustbl-fixture.json`). Result: 820/820 rounds match exactly; 479 of 490 labels posted **same-day** before the next NAV-change date (median 15.56 h, ~11:15 a.m. ET; 4 on next change date, 3 unseen, 4 unknown), demonstrating that USTB's T+1 ~9:10 a.m. ET schedule does not generalize across funds. Reported beside USTB in `README.md`, `docs/RESULTS.md`, and `docs/SOURCES.md`. |

Non-agent gaps skipped:
- `reproducibility` (owner: `time`): post-2026-11-30 issuer revision recapture check awaits Rahil / post-cutoff workflow.
- `evidence` (owner: `rahil`): optional bounded morning polling window of Superstate's financials endpoint requires Rahil's authorization.
