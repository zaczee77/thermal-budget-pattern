"""Thermal budget check reference demo.

Plain Python, no external packages, no network calls.
Every task, workload, and heat value below is invented for illustration.
This checks a plan only and executes no task.
"""


KNOWN_WORKLOADS = ["imaging", "processing", "idle"]

THERMAL_BUDGET = 30

SAMPLE_TASKS = [
    {"id": "task 1", "workload": "imaging", "heat": 12},
    {"id": "task 2", "workload": "processing", "heat": 10},
    {"id": "task 3", "workload": "idle", "heat": 3},
    {"id": "task 4", "workload": "imaging", "heat": 9},
    {"id": "task 5", "workload": "processing", "heat": 8},
    {"id": "task 6", "workload": "idle", "heat": 2},
    {"id": "task 6", "workload": "idle", "heat": 2},
    {"id": "", "workload": "imaging", "heat": 5},
    {"id": "task 9", "workload": "routine", "heat": None},
    {"id": "task 10", "workload": "unknown", "heat": 5},
]


def check(tasks, budget):
    accepted = []
    rejections = []
    seen_ids = set()

    for task in tasks:
        task_id = task.get("id", "")
        if not task_id:
            rejections.append("missing identifier")
            continue
        if task_id in seen_ids:
            rejections.append("duplicate item")
            continue
        heat = task.get("heat")
        if heat is None:
            rejections.append("missing heat")
            continue
        if heat <= 0:
            rejections.append("invalid heat")
            continue
        workload = task.get("workload", "")
        if workload not in KNOWN_WORKLOADS:
            rejections.append("unknown workload")
            continue
        seen_ids.add(task_id)
        accepted.append(task)

    cleared = []
    deferred = []
    heat_used = 0

    for task in accepted:
        if heat_used + task["heat"] <= budget:
            cleared.append(task["id"])
            heat_used += task["heat"]
        else:
            deferred.append(task["id"])

    return {
        "received": len(tasks),
        "accepted": len(accepted),
        "rejections": sorted(rejections),
        "cleared": cleared,
        "deferred": sorted(deferred),
        "heat_used": heat_used,
        "budget": budget,
        "actions_executed": 0,
    }


def main():
    result = check(SAMPLE_TASKS, THERMAL_BUDGET)

    print("Thermal budget check reference demo")
    print("All sample tasks, workloads, and heat values are invented.")
    print(f"Tasks received: {result['received']}")
    print(f"Tasks accepted: {result['accepted']}")
    print(f"Rejection reasons: {', '.join(result['rejections'])}")
    print(f"Cleared for this cycle: {', '.join(result['cleared'])}")
    print(f"Deferred to a later cycle: {', '.join(result['deferred'])}")
    print(f"Heat used: {result['heat_used']} of {result['budget']}")
    print(f"Actions executed: {result['actions_executed']}")

    assert result["received"] == 10
    assert result["accepted"] == 6
    assert result["rejections"] == [
        "duplicate item",
        "missing heat",
        "missing identifier",
        "unknown workload",
    ]
    assert result["cleared"] == ["task 1", "task 2", "task 3", "task 6"]
    assert result["deferred"] == ["task 4", "task 5"]
    assert result["heat_used"] == 27
    assert result["budget"] == 30
    assert result["actions_executed"] == 0

    print("All checks passed.")


if __name__ == "__main__":
    main()
