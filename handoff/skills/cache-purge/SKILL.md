---
name: cache-purge
description: "Reclaim disk space taken by Claude Code and Claude Desktop caches - dead session scratchpads, Chromium caches, stale logs, shell snapshots, and optionally session transcripts, the Cowork VM image, or leaked project test temp dirs. Use when the user mentions Claude using too much disk, cache buildup, a full drive, or asks to clean up / purge / free space."
---

# /cache-purge

Deletes the regenerable parts of Claude's on-disk state and leaves everything irreplaceable alone.

## Usage

```
/cache-purge                        # dry run: show what would go, delete nothing
/cache-purge --apply                # delete the safe tier
/cache-purge --apply --transcripts 7   # also drop session history older than 7 days
/cache-purge --apply --vm           # also drop the Cowork VM image (multi-GB re-download)
/cache-purge --apply --project-temp ut_   # also drop leaked $TEMP/ut_* test dirs
```

Run it as:

```bash
bash ~/.claude/skills/cache-purge/purge.sh --apply
```

**Always dry-run first and show the user the numbers.** The script deletes nothing without `--apply`.

## What it clears by default

| Target | Why it is safe |
|---|---|
| `$TEMP/claude/<project>/<session>/` idle > 24h | Per-session scratchpads. Dead sessions never read them again. |
| `$TEMP/claude/cache-break-state-*.json` | Per-session cache bookkeeping. |
| `%APPDATA%/Claude/{Cache,Code Cache,GPUCache,Dawn*Cache}` | Chromium HTTP and compiled-JS caches. Rebuilt on next launch. |
| `%APPDATA%/Claude/logs/*` older than 7d | Diagnostic logs. |
| `~/.claude/shell-snapshots` older than 3d | Snapshots of shell env per session. |
| `~/.claude/session-env/<uuid>` older than 3d | Per-session env dirs. These pile up fast, hundreds of them. |
| `~/.claude/backups/.claude.json.backup.*` | Keeps the newest 2. |

## What it never touches

`~/.claude/projects/**/memory/` (auto-memory), `~/.claude/skills/`, `~/.claude/plugins/`,
`settings.json`, `CLAUDE.md`, `~/.claude.json`, `~/.claude/todos/`, and the installed
`%APPDATA%/Claude/claude-code/<version>` runtime. The `reap` helper hard-refuses these
paths and refuses anything outside the four known roots, so a bad flag cannot escape.

## Opt-in tiers, ask before using

These are real losses, not cache. Confirm with the user first, with the size named.

- `--transcripts N` deletes `~/.claude/projects/**/*.jsonl` older than N days. This is
  session history: `--resume`, `/rewind` and transcript search stop working for those
  sessions. Memory `.md` files sit in the same tree and are not matched by the glob.
- `--vm` deletes `%APPDATA%/Claude/vm_bundles/claudevm.bundle`, the Linux image for
  Cowork and local agent mode. Typically 9-10 GB. Next use re-downloads all of it.
- `--project-temp PREFIX` deletes stale `$TEMP/PREFIX*` directories. Aimed at projects
  whose tests call `tempfile.mkdtemp()` without cleanup. Verify the prefix belongs to
  the project before running it, and check nothing else on the machine shares it.

## Liveness

A scratchpad counts as dead only if no file inside it changed in the last 24 hours
(`--hours N` to adjust). A running session writes constantly, so recency is a more
reliable liveness signal than a PID list, which cannot be mapped back to session IDs on
Windows. `$CLAUDE_SESSION_ID` is also skipped explicitly when the harness sets it.

## Automating it

The script is idempotent and safe to run unattended in its default tier. To have it run
weekly, add a hook or a scheduled task that calls:

```bash
bash ~/.claude/skills/cache-purge/purge.sh --apply
```

It stamps `~/.claude/.last-cache-purge` on each apply, so a wrapper can skip a run that
already happened recently. Do not automate `--vm` or `--transcripts`; those need a human.

## Reading the output

Each line is `<MB>  <what>`, and the last line totals it. In a dry run the total reads
"would reclaim". If a path prints `REFUSED`, the script blocked a deletion outside its
known roots, which means a flag or an env var is wrong. Investigate rather than forcing it.
