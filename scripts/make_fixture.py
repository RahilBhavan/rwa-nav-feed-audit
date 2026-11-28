"""Write the compact committed fixture that lets the published-count test run in a clean clone.

It records exactly what the full-history analysis and the Chronicle comparison consume, taken from the
pinned local captures. Run it only after the capture commands; `tests/test_feed_history.py` fails if the
committed file differs from what the captures produce."""
import json
import sys
from pathlib import Path
from unittest.mock import patch

import chronicle_check as chronicle
import feed_history as feed

FIXTURE = feed.ROOT / "tests/evidence/published-counts-fixture.json"


def build(chainlink_data, chronicle_data):
    captured = []
    real = feed.analyze

    def spy(*args, **kwargs):
        captured.append((args, kwargs))
        return real(*args, **kwargs)

    ustb = json.loads((feed.EVIDENCE / "ustb-capture.json").read_bytes())
    ref = json.loads((feed.EVIDENCE / "chronicle-capture.json").read_bytes())
    with patch.object(feed, "analyze", spy):
        feed.replay(chainlink_data, ustb)
    (rounds, labels, first, last, heartbeat), kwargs = captured[0]
    evidence = chronicle.replay_events(chronicle_data, ref)
    return dict(
        ustb=dict(rounds=[{k: r[k] for k in ("id", "updated_at", "visible_at", "answer") if k in r} for r in rounds],
                  labels={day.isoformat(): value for day, value in sorted(labels.items())},
                  first=first.isoformat(), last=last.isoformat(), heartbeat=heartbeat,
                  observed_through=kwargs["observed_through"]),
        chronicle={**{k: evidence[k] for k in ("block", "block_hash", "timestamp", "decimals")},
                   "router_activation": {k: evidence["router_activation"][k] for k in ("block", "timestamp")},
                   "events": [{k: e[k] for k in ("block", "timestamp", "value")} for e in evidence["events"]]},
    )


def render(fixture):
    return (json.dumps(fixture, sort_keys=True, separators=(",", ":")) + "\n").encode()


if __name__ == "__main__":
    FIXTURE.write_bytes(render(build(feed.ROOT / "data/ustb", feed.ROOT / "data/chronicle")))
    print(f"wrote {FIXTURE.relative_to(feed.ROOT)} ({FIXTURE.stat().st_size} bytes)", file=sys.stderr)
