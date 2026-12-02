"""Capture and replay the Spiko USTBL Ethereum Chainlink NAV proxy through the shared metrics core."""
import argparse
import json
import sys
import time
from datetime import date
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(Path(__file__).resolve().parent) not in sys.path:
    sys.path.insert(0, str(Path(__file__).resolve().parent))

import feed_history as fh
from issuer_history import EVIDENCE, check, read_source
from ustb_metrics import DAY, ET, analyze

FIXTURE = EVIDENCE / "spiko-ustbl-fixture.json"
CAPTURE = ROOT / "data" / "spiko-ustbl" / "capture.json"
PROXY = "0x477e363c51ab0c4d13b22cd6b57d56d4a3cb7abe"
ISSUER_URL = "https://public-api.spiko.io/v0/net-asset-values/USTBL?startDay=2024-05-13&endDay=2026-11-26"
HEARTBEAT = 97_200
DECIMALS = 6
LAST = date(2026, 11, 26)
CUTOFF = 1_795_750_391  # timestamp of pinned Ethereum block 26,503,879


def spiko_labels(raw, last=LAST):
    """Parse Spiko's operating-day NAV JSON and forward-fill calendar days through `last`."""
    rows = json.loads(raw)
    by_day = {}
    for row in rows:
        day = date.fromisoformat(row["day"][:10])
        if day > last:
            continue
        check(row["amount"]["currency"] == "USD", "expected USD currency for USTBL")
        value = int(Decimal(row["amount"]["value"]) * 10**DECIMALS)
        check(value > 0, f"invalid USTBL NAV on {day}")
        check(day not in by_day, f"duplicate USTBL NAV on {day}")
        by_day[day] = value
    check(bool(by_day), "empty Spiko USTBL series")
    labels = {}
    current = min(by_day)
    previous = None
    while current <= last:
        if current in by_day:
            previous = by_day[current]
        labels[current] = previous
        current += DAY
    return labels


def multicall_proxy(url, proxy, ids, block=fh.BLOCK):
    items, offsets = [], []
    offset = 32 * len(ids)
    for rid in ids:
        calldata = fh.call(proxy, "getRoundData", rid, block=block)[1][0]["data"][2:]
        item = fh.word(int(proxy, 16)) + fh.word(64) + fh.word(len(calldata) // 2) + calldata.ljust(128, "0")
        offsets.append(fh.word(offset))
        items.append(item)
        offset += len(item) // 2
    data = "0xbce38bd7" + fh.word(0) + fh.word(64) + fh.word(len(ids)) + "".join(offsets + items)
    payload, = fh.rpc_batch(url, [("eth_call", [{"to": fh.MULTICALL, "data": data}, hex(block)])])
    raw = bytes.fromhex(payload.removeprefix("0x"))

    def num(index):
        check(index >= 0 and index + 32 <= len(raw), "truncated multicall ABI response")
        return int.from_bytes(raw[index:index + 32], "big")

    base = num(0) + 32
    count = num(num(0))
    check(count == len(ids), "unexpected multicall result count")
    out = []
    for i in range(count):
        tuple_start = base + num(base + 32 * i)
        ok = bool(num(tuple_start))
        bytes_start = tuple_start + num(tuple_start + 32)
        blen = num(bytes_start)
        bdata = raw[bytes_start + 32:bytes_start + 32 + blen]
        out.append((ok, "0x" + bdata.hex()))
    return out


def capture(rpc_url=fh.RPC, output=CAPTURE):
    block_data, = fh.rpc_batch(rpc_url, [("eth_getBlockByNumber", [hex(fh.BLOCK), False])])
    check(block_data["hash"] == fh.BLOCK_HASH, "pinned Ethereum block hash mismatch")
    cutoff = int(block_data["timestamp"], 16)
    res = fh.rpc_batch(rpc_url, [
        fh.call(PROXY, "decimals"),
        fh.call(PROXY, "description"),
        fh.call(PROXY, "phaseId"),
        fh.call(PROXY, "latestRoundData"),
    ])
    check(fh.words(res[0], 1)[0] == DECIMALS, "unexpected USTBL decimals")
    check(fh.description(res[1]) == "USTBL NAV", "unexpected USTBL feed description")
    phase = fh.words(res[2], 1)[0]
    latest_id = fh.words(res[3], 5)[0]
    check(phase == 1 and (latest_id >> 64) == 1, "unexpected USTBL phase")
    max_round = latest_id & ((1 << 64) - 1)
    rounds = []
    for start in range(1, max_round + 1, 100):
        ids = [(1 << 64) | i for i in range(start, min(start + 100, max_round + 1))]
        for rid, (ok, data) in zip(ids, multicall_proxy(rpc_url, PROXY, ids)):
            check(ok, f"USTBL round {rid} reverted")
            rounds.append(fh.decode_round(data, rid, cutoff))
        time.sleep(0.1)
    labels = spiko_labels(read_source(ISSUER_URL, fh.USER_AGENT), LAST)
    first = fh.utc(rounds[0]["updated_at"]).date()
    payload = {
        "product": "USTBL",
        "issuer": "Spiko",
        "feed_name": "USTBL NAV",
        "proxy": PROXY,
        "por_source": "Fund Administrator",
        "decimals": DECIMALS,
        "heartbeat": HEARTBEAT,
        "block": fh.BLOCK,
        "block_hash": fh.BLOCK_HASH,
        "observed_through": cutoff,
        "issuer_url": ISSUER_URL,
        "first": first.isoformat(),
        "last": LAST.isoformat(),
        "labels": {d.isoformat(): v for d, v in sorted(labels.items())},
        "rounds": rounds,
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("x") as stream:
        stream.write(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    return payload


def replay(fixture_path=FIXTURE):
    fixture = json.loads(Path(fixture_path).read_bytes())
    labels = {date.fromisoformat(day): value for day, value in fixture["labels"].items()}
    first = date.fromisoformat(fixture["first"])
    last = date.fromisoformat(fixture["last"])
    result = analyze(
        fixture["rounds"], labels, first, last, fixture["heartbeat"],
        observed_through=fixture["observed_through"],
    )
    summary = result["summary"]
    same_day_et = sum(
        1 for r in result["rounds"]
        if r["changed"] and r["label"] is not None and r["posting_date_et"] == r["label"]
    )
    return {
        "product": fixture["product"],
        "issuer": fixture["issuer"],
        "feed_name": fixture["feed_name"],
        "proxy": fixture["proxy"],
        "por_source": fixture["por_source"],
        "block": fixture["block"],
        "summary": summary,
        "same_day_et_changed_rounds": same_day_et,
        "unseen_labels": [row for row in result["delivery"] if row["status"] == "unseen"],
        "next_change_labels": [row for row in result["delivery"] if row["status"] == "next_change"],
        "unknown_labels": [row for row in result["delivery"] if row["status"] == "unknown"],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", nargs="?", choices=("replay", "capture"), default="replay")
    parser.add_argument("--rpc", default=fh.RPC)
    parser.add_argument("--fixture", type=Path)
    args = parser.parse_args()
    fixture = args.fixture
    if args.action == "capture":
        fixture = fixture or CAPTURE
        if fixture.exists():
            parser.error("capture requires a new fixture path")
        capture(args.rpc, fixture)
    report = replay(fixture or FIXTURE)
    print(json.dumps(report, indent=2, default=str))


if __name__ == "__main__":
    main()
