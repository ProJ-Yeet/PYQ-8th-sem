---
name: usage-guard
description: Watch the 5-hour plan limit while working and stop cleanly before it runs out. At 70% used, bring the work to a stable state and pause; past 80%, hard stop unless the task is nearly finished. Use at the start of any multi-step task (coding, refactors, test runs, releases, research), before each major step, and whenever the user says "continue" or "resume" after a pause. Also triggers on /usage-guard.
---

# Usage guard

Keeps a session from burning through the 5-hour limit mid-change. The goal is
that whenever work stops, it stops in a state the user (or a later session) can
pick up without untangling a half-done edit.

## Reading the number

Call `mcp__ccd_session_mgmt__get_usage` (load it with ToolSearch
`select:mcp__ccd_session_mgmt__get_usage` if it is deferred). Use the window
labelled **"5-hour limit"**: its `percentUsed` and `resetsIn`.

- `status: "not_applicable"` (API key, Bedrock, Vertex, gateway): plan limits do
  not apply. Say so once and work normally.
- `status: "unavailable"`, or the tool does not exist (plain CLI, not the
  desktop app): say once that the guard cannot read usage in this session, and
  work normally. Do not guess a percentage.

## When to check

- At the start of the task, before the first edit.
- Before each major step: a new file or module, a test suite run, a build, a
  subagent launch, a release step.
- After any subagent or long command returns.
- At least every ~10 tool calls in between.
- When the user says continue/resume after a pause.

Checks are cheap (one small tool call). Do not skip them to save time.

## The thresholds

| 5-hour used | What to do |
|---|---|
| under 70% | Work normally. |
| 70% to 79% | **Reach a stable state, then pause.** Finish only the step in hand, do not start a new one. |
| 80% or more, not near completion | **Hard stop.** Stop now, after at most the one tool call needed to avoid leaving a file broken. |
| 80% or more, near completion | Finish, then stop. Re-check before every remaining call. |

**Near completion** means the whole task is done except a small, known tail:
roughly three tool calls or fewer, such as one small edit plus its verification,
or a final commit. If the remaining work is uncertain, open-ended, or needs a
test run or build to find out, it is **not** near completion.

## Reaching a stable state (the 70% pause)

A stable state is one where nothing is half-applied:

1. Finish the edit in progress so every touched file is syntactically whole.
   Do not start the next file.
2. If a quick check already exists for what was just changed (a single test, a
   lint, a compile), run it only if it is small. Skip full suites and builds.
3. Do not start new subagents. Let running ones finish; do not send them more work.
4. Do not commit, push or release unless the user's task was exactly that and
   it is the step in hand.
5. Write the pause report (below) and end the turn.

## Hard stop (80%+)

Stop at once. The only permitted call is one that undoes or completes a
half-written edit so the tree is not left broken. Then write the pause report,
marking anything that is left inconsistent (a file edited but not its callers,
a test not yet run).

## Pause report

End the turn with a short report in chat:

- **Paused at N% of the 5-hour limit** (resets in X).
- **Done:** what is finished and verified.
- **In a stable state?** yes, or exactly what is not.
- **Next step:** the single concrete action to take on resume, with file paths.
- **Left after that:** the remaining steps, briefly.

Do not write this to a project file unless the project has its own handoff or
state document convention and the user's instructions call for keeping it
current.

## Resuming

When the user says continue after a pause:

- Check usage again. If the window has reset (or usage is back under 70%),
  pick up from the "Next step" in the pause report.
- If it is still at or above 70% and has not reset, say so with the number and
  the reset time, and ask whether to go on anyway. An explicit "go on anyway"
  lifts the 70% pause for this task only; the 80% hard stop still applies unless
  the user explicitly lifts that too.
