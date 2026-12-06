# PLAN: Lang trainer — a fast track to a language's syntax — done

Status (v0.4.0): all steps are in. 40 drills pass in C, C++, Python and Rust (`make test`), compiler warnings free. The tkinter window was checked statically only (no tkinter on the build machine).

## Goal

A second capsule on the ribbon, **◉ Lang trainer**, next to **◉ Proficiency**. It teaches the syntax of one of the four languages quickly: short drills, each built on one construct, all open from the start.

Unlike Proficiency (150 questions, learn to program), Lang trainer assumes the learner can program and needs the syntax of a new language, or wants the syntax before the problems.

## Design

- **Same machinery as the capsule.** `trainer.TRACKS` holds the tracks (`capsule`, `lang`); the capsule functions take the track (default `capsule`) and every question carries `p["track"]`. Progress is kept under `progress.json["lang"]`, code under `work/lang/<language>/`. CLI: `trainer.py lang ...`. Web: `/api/lang/...`. GTK and tkinter: a second ribbon button.
- **No chain.** `TRACKS["lang"]["chain"]` is false, so every drill is open. The solution still opens after the first check.
- **One drill = one construct.** The Learn section (per language) shows the construct on a different example; the task makes the learner use it, with the same tests for every language.
- **40 drills, 8 modules of 5:** values and output, control flow, functions, strings, lists and arrays, maps and sets, custom types, idioms and errors. Where a language has no such feature (maps and sets in C) the Learn section shows the usual replacement.

## Steps

1. Track plumbing in `trainer.py` and the `lang` CLI command.
2. The 40 drills in `problems/lang/` (statement, tests, Learn ×4, solutions ×4).
3. `selftest.py` runs them, and checks that lang progress is separate and every drill is open.
4. Web app, GTK window and tkinter window: second ribbon button.
5. README, version 0.4.0.
