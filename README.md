# Thermal budget pattern

A pattern note and a small runnable reference demo for checking which queued tasks fit inside a thermal budget for one cycle when heat is limited. The pattern connects to Arthel, a space native compute concept and interactive prototype by Nirmeet Rao. Arthel processes satellite data close to its source, with sensor side computing and the ArthelOS runtime, for constrained power, thermal, and communication conditions.

## The problem

A thermal budget for one cycle can be spent only once, and heat from every cleared task counts against the same budget. A task counted twice spends the budget twice on paper and crowds out work that could have run. A task with no heat recorded cannot be judged against any budget at all. A task that would push the total past the budget cannot be cleared for that cycle, even when it fits on its own.

The fix is to check at intake, before any task runs. A task needs an identifier, a known workload, and a positive heat value. Accepted tasks are considered in queue order. Each cleared task adds its heat to the running total at once. A task that would pass the budget stays deferred for a later cycle, and a smaller later task that still fits can be cleared. The check itself executes nothing, so the plan stays a plan rather than an action.

## What the pattern requires

1. Every task carries an identifier, a workload, and a heat value.
2. Intake rejects a task with no identifier as a missing identifier and a repeated identifier as a duplicate item.
3. Intake rejects a task with no heat as a missing heat and a task whose heat is not positive as an invalid heat.
4. Intake rejects a task whose workload is outside the known set as an unknown workload.
5. The known workload list is held in one place, so every task is judged against the same set.
6. Accepted tasks are considered in queue order.
7. A task is cleared only when its heat keeps the running total at or under the budget.
8. Heat used by a cleared task is added at once, so no unit of budget is spent twice.
9. A task that would pass the budget is reported as deferred, with no partial clearing.
10. No task is executed by this check at any point.

## What the demo in this repository does

The demo folder contains a small reference demo in plain Python with no external packages and no network calls. It feeds 10 invented tasks into the check against a budget of 30. Six tasks are accepted, four are rejected for four named reasons, four tasks are cleared, and two tasks stay deferred. It reports heat used of 27 out of 30, and the actions executed count stays at zero. All of its built in checks pass.

The docs folder holds the pattern note: why checking happens before execution, why each unit of budget is spent once, and what the demo does and does not model.

## What this is not

This demo is not the Arthel product and it is not flight software. It works on invented tasks in memory only, reads no file from disk, and contacts no satellite or ground system. A real system would add the steps this demo does not model, such as live temperature readings, cooling behaviour, and an actual execution flow. None of those are modeled here. No metrics, users, or outcomes are claimed for Arthel.

## Links

1. Portfolio: https://nirmeetrao.com
2. GitHub: https://github.com/Zaczee77
3. LinkedIn: https://www.linkedin.com/in/nirmeet-rao
