"""Single-line mutation probe for the audit's published numbers.

Applies each mutant to a scratch copy, runs the unit suite and reports killed or SURVIVED. Group `r5` is the
17 mutants the round-five reviewer applied. Group `x` adds further published-number rules.
Usage: python3 scripts/mutation_probe.py   (exits 1 if any mutant survives)"""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
C, U, R = "scripts/chronicle_check.py", "scripts/ustb_metrics.py", "scripts/render_chart.py"
# (name, file, old text, new text, group)
MUTANTS = [
 ("heartbeat > to >=", U, "r[\"gap_seconds\"] > heartbeat", "r[\"gap_seconds\"] >= heartbeat", "r5"),
 ("friday_to_monday +3 to +2 days", U, "r[\"label\"] + 3*DAY", "r[\"label\"] + 2*DAY", "r5"),
 ("paired_without_successor = len(paired)", C, "paired_without_successor=len(paired)-len(finalized)", "paired_without_successor=len(paired)", "r5"),
 ("weekday_steps < 5 to <= 5", U, "weekday_steps=sum(d.weekday() < 5", "weekday_steps=sum(d.weekday() <= 5", "r5"),
 ("chart highlight width +80 to +60", R, "12 * len(claim) + 80", "12 * len(claim) + 60", "r5"),
 ("post_activation > to >=", C, "e[\"block\"] > activation[\"block\"]]", "e[\"block\"] >= activation[\"block\"]]", "r5"),
 ("pre_activation_events < to <=", C, "e[\"block\"] < activation[\"block\"] for", "e[\"block\"] <= activation[\"block\"] for", "r5"),
 ("near value also for unknown", C, "near = near_value(post_activation, raw, label, successor) if status == \"unseen\" else None", "near = near_value(post_activation, raw, label, successor) if status in (\"unseen\", \"unknown\") else None", "r5"),
 ("activation day min instead of max", C, "first = max(entered.date()", "first = min(entered.date()", "r5"),
 ("chronicle right_censored >= to >", C, "(post is None and successor >= through_et)", "(post is None and successor > through_et)", "r5"),
 ("near window start <= to <", C, "if label <= posted.date() <= successor and abs", "if label < posted.date() <= successor and abs", "r5"),
 ("near bound <= to <", C, "abs(difference) <= NEAR_VALUE_BP:\n            return", "abs(difference) < NEAR_VALUE_BP:\n            return", "r5"),
 ("NEAR_VALUE_BP 0.1 to 0.2", C, "NEAR_VALUE_BP = Decimal(\"0.1\")", "NEAR_VALUE_BP = Decimal(\"0.2\")", "r5"),
 ("ambiguous_rounds > 1 to >= 1", U, "len(r[\"candidate_label_starts\"]) > 1 for r in cohort", "len(r[\"candidate_label_starts\"]) >= 1 for r in cohort", "r5"),
 ("issuer values without 10^12 scale", C, "issuer_values = {row[\"answer\"] * scale", "issuer_values = {row[\"answer\"]", "r5"),
 ("ties count(0) to count(1)", C, "differences.count(0)", "differences.count(1)", "r5"),
 ("repeat-value threshold > 1 to > 2", C, "occurrence_counts[row[\"answer\"]] > 1", "occurrence_counts[row[\"answer\"]] > 2", "r5"),
 # additional
 ("single-session test: weekday() < 5 to <= 5", U, "return day.weekday() < 5 and day not in NYSE_CLOSED", "return day.weekday() <= 5 and day not in NYSE_CLOSED", "x"),
 ("next_change offset sign", U, "return \"next_change\" if offset == 0 else \"after\" if offset > 0 else \"before\"", "return \"next_change\" if offset == 0 else \"before\" if offset > 0 else \"after\"", "x"),
 ("unseen needs successor < through", U, "successor < through_et:\n        return \"unseen\"", "successor <= through_et:\n        return \"unseen\"", "x"),
 ("weekend_rounds_et >= 5 to > 5", U, "weekend_rounds_et=sum(r[\"posting_date_et\"].weekday() >= 5", "weekend_rounds_et=sum(r[\"posting_date_et\"].weekday() > 5", "x"),
 ("changed_posted_on_nyse_closure dropped", U, "r[\"posting_date_et\"] in NYSE_CLOSED", "False", "x"),
 ("posted_on_next_nyse_session_date ==  to !=", U, "posted_on_next_nyse_session_date=et_day == next_session", "posted_on_next_nyse_session_date=et_day != next_session", "x"),
 ("friday weekday 4 to 3", U, "r[\"label\"].weekday() == 4 and", "r[\"label\"].weekday() == 3 and", "x"),
 ("month_end one session == 1 to >= 1", U, "r[\"first_post\"][\"nyse_sessions\"] == 1", "r[\"first_post\"][\"nyse_sessions\"] >= 1", "x"),
 ("chronicle earlier d < 0 to <= 0", C, "chronicle_earlier=sum(d < 0", "chronicle_earlier=sum(d <= 0", "x"),
 ("chronicle later d > 0 to >= 0", C, "chronicle_later=sum(d > 0", "chronicle_later=sum(d >= 0", "x"),
 ("nearest grace window +3 to +2 days", C, "NEAREST_GRACE_DAYS = 3", "NEAREST_GRACE_DAYS = 2", "x"),
 ("nearest picks farthest", C, "if best is None or abs(difference) < abs(best[0])", "if best is None or abs(difference) > abs(best[0])", "x"),
 ("nearest inside_window <= to <", C, "inside_window=posted.date() <= successor", "inside_window=posted.date() < successor", "x"),
 # round-six survivors
 ("largest_interval max to min", U, "largest_interval = max(intervals, key=lambda r: r[\"gap_seconds\"], default=None)",
  "largest_interval = min(intervals, key=lambda r: r[\"gap_seconds\"], default=None)", "r6"),
 ("describe quantile drops interpolation", U,
  "return values[low] + (values[min(low+1, len(values)-1)] - values[low]) * (index - low)",
  "return values[low]", "r6"),
 ("daily weekend weekday >= 5 to > 5", U, "kind=(\"weekend\" if day.weekday() >= 5 else",
  "kind=(\"weekend\" if day.weekday() > 5 else", "r6"),
 ("observed_through > to >=", U, "if updated.timestamp() > observed_through:",
  "if updated.timestamp() >= observed_through:", "r6"),
 ("interval proxy-phase check removed", U,
  "if previous and row[\"id\"] >> 64 == previous[\"id\"] >> 64 else None)",
  "if previous else None)", "r6"),
]



def main(repo=ROOT):
    repo = Path(repo)
    results = []
    for name, rel, old, new, group in MUTANTS:
        source = (repo / rel).read_text()
        if old not in source:
            results.append((name, group, "n/a"))
            continue
        with tempfile.TemporaryDirectory(prefix="mutant-") as tmp:
            work = Path(tmp) / "repo"
            shutil.copytree(repo, work, ignore=shutil.ignore_patterns("data", ".git", "__pycache__"))
            if (repo / "data").exists():
                (work / "data").symlink_to((repo / "data").resolve())
            (work / rel).write_text(source.replace(old, new, 1))
            run = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests"],
                                 cwd=work, capture_output=True, text=True)
            results.append((name, group, "killed" if run.returncode else "SURVIVED"))
    for group in ("r5", "x", "r6"):
        rows = [r for r in results if r[1] == group and r[2] != "n/a"]
        print(f"group {group}: killed {sum(r[2] == 'killed' for r in rows)}/{len(rows)}")
    for name, group, status in results:
        print(f"{status:9} {group:3} {name}")
    return int(any(r[2] != "killed" for r in results))


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:]))
