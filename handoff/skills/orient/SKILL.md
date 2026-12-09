---
name: orient
description: "Read a project's ROADMAP, STATE and README before doing anything else. Use at the very start of any task in a repo or project directory - answering questions about the codebase, planning, writing or changing code, reviewing, or resuming work - and whenever the working directory changes to a project you have not oriented in yet this session. Also triggers on /orient, \"get up to speed\", \"what is this project\", \"where did we leave off\"."
---

# /orient

Load the project's own account of itself before acting. Roadmap says where it is going, state says where it is now, readme says what it is. Those three beat inference from source every time, and they are cheap.

## When

Run this **first**, before source browsing, before grep, before planning, before the first edit:

- the first substantive task in a project this session
- after the working directory changes to a different project
- when resuming work ("where were we", "continue", "next step")

Skip it if you already oriented in this project this session and nothing changed. Do not skip it because the task "looks small" - a one-line fix in a project mid-migration is not a one-line fix.

## Find the files

```bash
find . -maxdepth 3 \
  \( -path ./node_modules -o -path ./.git -o -path ./dist -o -path ./build -o -path ./target -o -path ./.venv -o -path ./venv \) -prune -o \
  -type f -iregex '.*/\(roadmap\|state\|status\|readme\|changelog\|todo\|plan\|next[-_]steps\|current[-_]state\|project[-_]state\)\(\.md\|\.txt\|\.rst\|\.org\)?' -print
```

Look in the usual side rooms too, not just the root: `docs/`, `doc/`, `.github/`, `notes/`, `planning/`, and any `*-out/` or `wiki/` directory a tool has generated.

## Read them, in this order

1. **README** - what the project is, how it runs, how it is built.
2. **STATE / STATUS / CURRENT_STATE** - what is done, what is half-done, what is known broken. This is the one that changes your plan.
3. **ROADMAP / PLAN / NEXT_STEPS / TODO** - what comes next and in what order. Check whether the task you were handed is already on it, and where.

Then, only if they exist and are relevant: CHANGELOG (recent entries only), and CLAUDE.md if it has not already been loaded.

Read whole files when they are under ~500 lines. For longer ones, read the head and the most recent sections rather than skimming the middle.

## Conflicts

The files disagree with each other and with the code more often than not. Resolve it this way:

- **Code wins over docs** for what the system currently does.
- **Docs win over code** for what it is supposed to do and why.
- **Newer wins over older** - check `git log -1 --format=%ci -- <file>` when two documents contradict.

If a roadmap item looks already done, or a state file describes a bug that no longer reproduces, say so in one line rather than silently working around it.

## Then report, briefly

Before starting the actual task, give the user two or three lines: what the project is, where the state file says it stands, and whether the requested task sits on the roadmap (and if so, whether anything upstream of it is unfinished). Then do the task.

If none of these files exist, say "no roadmap/state/readme found" in a single clause and proceed - do not go hunting further, and do not offer to write them unless asked.
