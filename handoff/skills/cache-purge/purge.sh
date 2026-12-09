#!/usr/bin/env bash
# Purge regenerable Claude caches. Dry-run unless --apply is passed.
set -uo pipefail

APPLY=0
HOURS=24          # a scratchpad is "dead" if nothing inside was touched this recently
LOG_DAYS=7
SNAP_DAYS=3
TRANSCRIPT_DAYS=0 # 0 = never touch transcripts
INCLUDE_VM=0
PROJECT_PREFIX=""

usage() {
  cat <<'USAGE'
purge.sh [options]

  --apply               actually delete (default is dry-run)
  --hours N             scratchpad idle threshold, default 24
  --transcripts N       also delete session transcripts older than N days (default: never)
  --vm                  also delete the Cowork VM bundle (forces a multi-GB re-download)
  --project-temp PREFIX also delete stale $TEMP/PREFIX* dirs from leaked test runs
  --help
USAGE
}

while [ $# -gt 0 ]; do
  case "$1" in
    --apply) APPLY=1 ;;
    --hours) HOURS="$2"; shift ;;
    --transcripts) TRANSCRIPT_DAYS="$2"; shift ;;
    --vm) INCLUDE_VM=1 ;;
    --project-temp) PROJECT_PREFIX="$2"; shift ;;
    --help|-h) usage; exit 0 ;;
    *) echo "unknown option: $1" >&2; usage; exit 2 ;;
  esac
  shift
done

# Roots. Windows env vars if present, POSIX fallbacks otherwise.
to_posix() {                      # C:\Users\x -> /c/Users/x
  local p="${1//\//}"
  case "$p" in
    [A-Za-z]:/*) printf '/%s%s' "$(printf '%s' "${p:0:1}" | tr 'A-Z' 'a-z')" "${p:2}" ;;
    *) printf '%s' "$p" ;;
  esac
}
CLAUDE_HOME="$HOME/.claude"
TMP_ROOT="$(to_posix "${LOCALAPPDATA:-$HOME/AppData/Local}")/Temp"
APP_ROOT="$(to_posix "${APPDATA:-$HOME/AppData/Roaming}")/Claude"
CLAUDE_TMP="$TMP_ROOT/claude"

TOTAL=0
say() { printf '%s\n' "$*"; }

# Every deletion goes through here: refuses paths outside the known roots,
# refuses empty paths, and tallies bytes either way.
reap() {
  local path="$1" label="$2"
  [ -n "$path" ] || return 0
  [ -e "$path" ] || return 0
  case "$path" in
    "$CLAUDE_TMP"/*|"$APP_ROOT"/*|"$CLAUDE_HOME"/*|"$TMP_ROOT"/*) ;;
    *) say "  REFUSED (outside known roots): $path"; return 0 ;;
  esac
  # never, under any flag
  case "$path" in
    */memory|*/memory/*|*/skills|*/skills/*|*/plugins|*/plugins/*|*/todos/*) return 0 ;;
    */settings.json|*/settings.local.json|*/CLAUDE.md|*/.claude.json) return 0 ;;
  esac
  local bytes
  bytes=$(find "$path" -type f -printf '%s\n' 2>/dev/null | awk '{t+=$1} END {print t+0}')
  TOTAL=$((TOTAL + bytes))
  if [ "$APPLY" -eq 1 ]; then
    rm -rf "$path" 2>/dev/null
  fi
  printf '  %8.1f MB  %s\n' "$(echo "$bytes" | awk '{print $1/1048576}')" "$label"
}

say "### dead session scratchpads (idle > ${HOURS}h)"
if [ -d "$CLAUDE_TMP" ]; then
  for d in "$CLAUDE_TMP"/*/*/; do
    [ -d "$d" ] || continue
    # the live session writes constantly, so recency is the liveness test
    [ -n "$(find "$d" -newermt "$HOURS hours ago" 2>/dev/null | head -1)" ] && continue
    # and belt-and-braces if the harness told us who we are
    case "$d" in *"${CLAUDE_SESSION_ID:-__none__}"*) continue ;; esac
    reap "$d" "scratchpad $(basename "$(dirname "$d")")/$(basename "$d")"
  done
  while read -r f; do
    reap "$f" "loose $(basename "$f")"
  done < <(find "$CLAUDE_TMP" -maxdepth 1 -type f -mtime +1 2>/dev/null)
fi

say "### desktop app caches (Chromium regenerates these)"
for c in "Cache" "Code Cache" "GPUCache" "DawnGraphiteCache" "DawnWebGPUCache"; do
  reap "$APP_ROOT/$c" "$c"
done

say "### desktop logs older than ${LOG_DAYS}d"
while read -r f; do
  reap "$f" "logs/$(basename "$f")"
done < <(find "$APP_ROOT/logs" -type f -mtime +$LOG_DAYS 2>/dev/null)

say "### shell snapshots and session-env older than ${SNAP_DAYS}d"
while read -r f; do
  reap "$f" "snapshot $(basename "$f")"
done < <(find "$CLAUDE_HOME/shell-snapshots" -type f -mtime +$SNAP_DAYS 2>/dev/null)
while read -r d; do
  reap "$d" "session-env $(basename "$d")"
done < <(find "$CLAUDE_HOME/session-env" -mindepth 1 -maxdepth 1 -type d -mtime +$SNAP_DAYS 2>/dev/null)

say "### .claude.json backups (keeping newest 2)"
while read -r f; do
  reap "$f" "backup $(basename "$f")"
done < <(ls -1t "$CLAUDE_HOME"/backups/.claude.json.backup.* 2>/dev/null | tail -n +3)

if [ -n "$PROJECT_PREFIX" ]; then
  say "### leaked project temp dirs ($PROJECT_PREFIX*, idle > ${HOURS}h)"
  for d in "$TMP_ROOT/$PROJECT_PREFIX"*; do
    [ -d "$d" ] || continue
    [ -n "$(find "$d" -newermt "$HOURS hours ago" 2>/dev/null | head -1)" ] && continue
    reap "$d" "$(basename "$d")"
  done
fi

if [ "$TRANSCRIPT_DAYS" -gt 0 ]; then
  say "### session transcripts older than ${TRANSCRIPT_DAYS}d (resume/rewind history)"
  while read -r f; do
    reap "$f" "$(basename "$(dirname "$f")")/$(basename "$f")"
  done < <(find "$CLAUDE_HOME/projects" -name '*.jsonl' -mtime +$TRANSCRIPT_DAYS 2>/dev/null)
fi

if [ "$INCLUDE_VM" -eq 1 ]; then
  say "### Cowork VM bundle (re-downloads on next use)"
  reap "$APP_ROOT/vm_bundles/claudevm.bundle" "claudevm.bundle"
fi

say ""
if [ "$APPLY" -eq 1 ]; then
  printf 'reclaimed %.1f MB\n' "$(echo "$TOTAL" | awk '{print $1/1048576}')"
  date -u +%Y-%m-%dT%H:%M:%SZ > "$CLAUDE_HOME/.last-cache-purge"
else
  printf 'would reclaim %.1f MB (dry run, pass --apply to delete)\n' "$(echo "$TOTAL" | awk '{print $1/1048576}')"
fi
