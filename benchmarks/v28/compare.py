"""Rebuild comparisons from the anonymous ballots and randomized first readings."""
import json
from pathlib import Path
from statistics import mean

import blind

HERE = Path(__file__).resolve().parent


def summarize():
    rows = blind.evaluate(HERE / "blind")["results"]
    groups = json.loads((HERE / "controls/groups.json").read_text())
    result = {}
    old = ["g1", "g2", "g3"]
    for role, weights in blind.WEIGHTS.items():
        def avg(keys, i):
            return mean(rows[k][role]["components"][i] for k in keys)

        def score(keys):
            return mean(rows[k][role]["mean"] for k in keys)

        stats = result[role] = dict(old=score(old), current=score(["mvp"]),
                                   delta=score(["mvp"]) - score(old),
                                   old_components=[avg(old, i) for i in range(len(weights))],
                                   new_components=rows["mvp"][role]["components"])
        if role == "QC":
            continue
        for group in ("free", "guided"):
            keys = ["x" + str(i) for i, v in enumerate(groups, 1) if v == group]
            stats[group] = dict(keys=keys, level=avg(keys, 0), weighted=score(keys))
            if group == "free":
                stats["including_full"] = dict(level=avg(keys + ["mvp"], 0), weighted=avg(keys + ["mvp"], 0) * weights[0] / 4)
        for k in ("old", "current"):
            first = weights[0] * stats["old_components" if k == "old" else "new_components"][0] / 4
            stats[k + "_first"] = first
            stats[k + "_later"] = stats[k] - first
    return result


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
