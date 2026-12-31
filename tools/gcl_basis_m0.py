"""GCL-BASIS-M0-A. Exhaustive finite control. Python 3.9+, standard library."""
from collections import deque
from itertools import combinations
import json


def apply(state, move):
    return tuple(state[i] for i in move)


def paths(start, moves, limit):
    seen = {start: ()}
    queue = deque([start])
    while queue:
        x = queue.popleft()
        if len(seen[x]) >= limit:
            continue
        for move in moves:
            y = apply(x, move)
            if y not in seen:
                seen[y] = seen[x] + (move,)
                queue.append(y)
    return seen


def minimize(observed, depth):
    start = tuple(range(len(next(iter(observed)))))
    candidates = sorted(observed - {start})
    for k in range(1, len(candidates) + 1):
        if sum(k ** i for i in range(depth + 1)) < len(observed):
            continue
        winners = [b for b in combinations(candidates, k)
                   if paths(start, b, depth).keys() == observed]
        if winners:
            return winners
    raise ValueError("no covering dictionary")


def check(condition):
    if not condition:
        raise ValueError("control mismatch")


def experiment():
    worlds = {
        "C6": ((1, 2, 3, 4, 5, 0),),
        "D4": ((1, 2, 3, 0), (0, 3, 2, 1)),
        "S4": ((1, 0, 2, 3), (0, 2, 1, 3), (0, 1, 3, 2)),
    }
    rows = []
    for name, hidden in worlds.items():
        n = len(hidden[0])
        start = tuple(range(n))
        raw = paths(start, hidden, 24)
        observed = set(raw)
        size = len(observed)
        check(size == {"C6": 6, "D4": 8, "S4": 24}[name])
        labels = tuple("violet"[:n])
        expected = set(paths(labels, hidden, size))
        for depth in (1, 2, 3, size - 1):
            winners = minimize(observed, depth)
            k = len(winners[0])
            costs = []
            for moves in winners:
                plans = paths(labels, moves, depth)
                check(plans.keys() == expected)
                for target, plan in plans.items():
                    # Replay via explicit destination assignments.
                    state = list(labels)
                    for op in plan:
                        old = state.copy()
                        for j, src in enumerate(op):
                            state[j] = old[src]
                    check(tuple(state) == target)
                costs.append(max(sum(len(raw[m]) for m in p)
                                 for p in plans.values()))
            if depth == 1:
                check(k == size - 1 and len(winners) == 1)
            if depth == size - 1:
                check(k == (1 if name == "C6" else 2))
                check(len(winners) > 1)
            rows.append([name, depth, k, len(winners), min(costs), max(costs)])
    return rows


if __name__ == "__main__":
    print(json.dumps(experiment()))
