# Demo: thermal budget check

A small reference demo in plain Python. It needs no external packages, makes no network calls, and reads no file from disk. Every task, workload, and heat value in it is invented for illustration.

## How to run it

Run this command from the demo folder:

    python3 thermal_demo.py

## What it does

1. It receives 10 invented tasks, each with an identifier, a workload, and a heat value, against a budget of 30.
2. Intake rejects a duplicate item, a missing identifier, a missing heat, and an unknown workload, which leaves 6 accepted tasks.
3. It considers accepted tasks in queue order against the running total.
4. It clears task 1, task 2, task 3, and task 6, with heat used of 27 out of 30.
5. It reports task 4 and task 5 as deferred for a later cycle. It executes no task, and the actions executed count stays at zero.

## Expected result

Six tasks are accepted and four are rejected, one for each named reason. Four tasks are cleared and two tasks are deferred. The script ends by printing that all checks passed, and it raises an error instead if any built in check fails.

## What it is not

This is a reference demo of a pattern, not the Arthel product and not flight software. It processes no real satellite data, reads no live feed, models no cooling, and executes nothing on any system.
