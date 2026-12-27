# Pattern note: check the budget before spending it

## Why checking happens before execution

Heat is spent as work runs, and it cannot be unspent inside the same cycle. Checking identifier, workload, heat, and fit ahead of execution puts the decision where it costs nothing, and leaves the cycle itself for work that has already been cleared.

## Why queue order is kept

The check considers accepted tasks in the order they were queued. A task that would pass the budget is deferred rather than dropped, and a smaller later task that still fits can be cleared in the same cycle. Deferral preserves the queue for the next cycle instead of forcing a choice between running everything and running nothing past the first large task.

## Why each unit of budget is spent once

A budget check only means something when clearing updates the running total at once. The demo keeps one running total and admits a task only when its full heat keeps that total at or under the budget. A task that would pass the budget stays deferred whole, so the plan never reports a clearing the cycle cannot absorb.

## Why a rejected task is never cleared

A task with no identifier cannot be tracked, and a task with a repeated identifier would be counted twice. A task with no heat, or a heat that is not positive, cannot be judged against any budget. A task with a workload nobody defined cannot be placed in the known set. Naming the reason for each rejection lets the source fix the record and resubmit it, instead of the gap surfacing later as a missing result.

## Why the check executes nothing

Checking is a separate step from execution. Running work has its own constraints and its own confirmation. Keeping the actions executed count at zero makes that boundary explicit and keeps a planning demo from standing in for an execution flow it does not model.

## What the demo models

1. A task list with identifiers, workloads, and heat values.
2. A single thermal budget for one cycle.
3. A known workload list held in one place.
4. Intake checks for identifier presence, duplicates, heat presence, positive heat, and known workload.
5. Queue order consideration of accepted tasks.
6. Clearing into the budget while the running total allows it.
7. A deferred list for tasks that fit a later cycle.
8. A count of actions executed, which stays at zero.

## What the demo does not model

1. Real temperature readings. The demo uses invented heat values in memory only.
2. Cooling or recovery. The demo models one cycle only.
3. An execution flow. The demo executes nothing and schedules nothing.
4. Flight rules. The demo encodes no mission or safety requirement.

## Grounding

The pattern connects to Arthel, a space native compute concept and interactive prototype by Nirmeet Rao, processing satellite data close to its source with sensor side computing and the ArthelOS runtime for constrained power, thermal, and communication conditions. No metrics, users, or outcomes are claimed for Arthel. The demo is framed as a reference demo only, and the tasks, workloads, and heat values in the demo are invented for illustration.
