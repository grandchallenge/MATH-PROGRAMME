"""Retrospective exact-byte factor context replay of Arena 005, not a new cohort."""
import argparse
import collections
import gzip
import hashlib
import json
import math
import zlib

SOURCE_SHA = "536e551f21019d1190ca95f365f5ba6cd0ee5449b3995e8e9f90b97ab42b6160"


def wire(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False).encode("utf-8") + b"\n"


def keys(views):
    return [wire(view) for view in views]


def replay(trace):
    totals = collections.Counter()
    prev = []
    prevkeys = {}
    old_compute = {}
    for t, row in enumerate(trace):
        q = row["setup"]
        assert q["type"] == "setup" and set(q) == {"type", "n", "unary", "factors"}
        views = q["factors"]
        # Refs refer only to the immediate predecessor's ordered view table.
        entries = [prevkeys.get(key, view) for view, key in zip(views, keys(views))]
        message = {"type": "setup-delta", "base": t-1, "version": t,
                   "n": q["n"], "unary": q["unary"], "factors": entries}
        payload = wire(message)
        full = wire(q)
        decoded = json.loads(payload)
        assert decoded["base"] == t-1 and decoded["version"] == t
        reconstructed = {"type": "setup", "n": decoded["n"], "unary": decoded["unary"],
                         "factors": [prev[v] if type(v) is int else v
                                     for v in decoded["factors"]]}
        assert wire(reconstructed) == full
        # A bounded one-round cache for singleton factor values, keyed by
        # exact argument bits as round-trip JSON; local mask indices irrelevant.
        # Include the evaluated sum, not merely d, to preserve signed-zero
        # behavior in the existing owner expression.
        compute = {}
        for ids, ds, z, w in views:
            for i in range(len(ids)):
                displacement = sum(d for j, d in enumerate(ds) if j == i)
                arg = wire([z, w, displacement])
                def lc(x):
                    return abs(x)+math.log1p(math.exp(-2*abs(x)))-math.log(2)
                value = w*(lc(z)-lc(z+displacement))
                totals["singleton_evals_uncached"] += 1
                totals["singleton_evals_prev_hit"] += arg in old_compute
                if arg in old_compute:
                    assert wire(old_compute[arg]) == wire(value)
                compute[arg] = value
        # Full and delta are both compared with per-message zlib level 6;
        # neither compressed codec was used in the original owner process.
        totals["rounds"] += 1
        totals["views"] += len(views)
        totals["view_refs"] += sum(type(v) is int for v in entries)
        totals["full_bytes"] += len(full)
        totals["delta_bytes"] += len(payload)
        totals["full_zlib_bytes"] += len(zlib.compress(full, 6))
        totals["delta_zlib_bytes"] += len(zlib.compress(payload, 6))
        # Choice framing: one byte distinguishing full and delta per round,
        # select using length only. Not actual pipe traffic.
        totals["adaptive_bytes"] += 1 + min(len(full), len(payload))
        totals["adaptive_zlib_bytes"] += 1 + min(
            len(zlib.compress(full, 6)), len(zlib.compress(payload, 6)))
        prev = views
        prevkeys = {key: i for i, key in enumerate(keys(views))}
        old_compute = compute
    return dict(totals)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("source")
    args = p.parse_args()
    raw = gzip.decompress(open(args.source, "rb").read())
    assert hashlib.sha256(raw).hexdigest() == SOURCE_SHA
    report = json.loads(raw)
    assert report["complete"]
    groups = {}
    for f in report["fixtures"]:
        spec = f["spec"]
        if spec["mode"] != "bound":
            groups.setdefault((spec["case"], spec["seed"]), []).append(f)
    assert len(groups) == 6
    rows = []
    total = collections.Counter()
    for (case, seed), fs in sorted(groups.items()):
        assert {f["spec"]["mode"] for f in fs} == {"full","group","interval","diff"}
        trace = fs[0]["result"]["trace"]
        assert len(trace) == 16
        assert all(f["result"]["trace"] == trace for f in fs)
        result = replay(trace)
        total.update(result)
        rows.append({"case":case,"seed":seed,**result})
    print(json.dumps({"source_sha256":SOURCE_SHA,"distinct_trajectories":len(rows),
                      "replay":rows,"total":dict(total),
                      "scope":"retrospective setup encoding and singleton cache opportunities only"},
                     sort_keys=True,indent=2))

if __name__ == "__main__":
    main()
