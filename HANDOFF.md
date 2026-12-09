# Handoff: PYQ Sorted Chapterwise (IOE 7th semester)

This is the front door for anyone taking over or replicating this project. It tells you
what exists, where everything comes from, how to set up the same toolchain and Claude Code
environment, and every rule the work follows. The full method (preambles, layout law,
build/audit scripts) lives in `HANDOFF-pyq-and-notes-method.md`; this file points into it
rather than repeating it.

**Read in this order:** this file, then `CLAUDE.md` (the operating rules Claude loads every
session), then `HANDOFF-pyq-and-notes-method.md` (the full spec). Where the method file and
`CLAUDE.md` disagree, `CLAUDE.md` is newer and wins. One known case: method §1 says the
scans have no text layer; golden rule 2 below says most of them do.

---

## 1. What the project is

Past exam questions (PYQ) of IOE, Tribhuvan University, 7th semester (BEI / BCT / BEX),
re-sorted from year order into syllabus-chapter order, plus full exam notes written to be
answered from directly. Inputs are scanned question papers. Everything is LaTeX, built
with Tectonic.

Two deliverables per subject. **A comes first; B is counted off A.**

| | Deliverable | Files |
|---|---|---|
| **A** | Sorted PYQ | `<Subject>_Sorted_PYQ_Detailed_<span>.tex/.pdf` (every question, in full) and `..._Concise_<span>.tex/.pdf` (keywords, marks in brackets) |
| **B** | Exam Notes | `<Subject>/ExamNotes/`: one PDF per chapter, a "Solved Problems" companion per chapter with numericals, two combined masters, sources under `src/` |
| | Anki deck | `<Subject>/Anki/<Subject>_ExamNotes.apkg`, generated from the notes sources |

### Subjects and coverage (as of 2026-10-22)

| Subject | Codes | Papers | Span | PYQ docs | Exam notes | Anki |
|---|---|---|---|---|---|---|
| Artificial Intelligence | CT653 / CT710 / CT78506 | 26 + 7 + 8 = 41 | 2069–2082 | done | done, 7 chapters | done |
| DSAP | CT704 / EX753 | 27 + 17 = 45 (incl. 2082 Ba) | 2066–2082 | done | done | done (`.tsv` stale) |
| Organization & Management | ME708 | 29 | 2065–2082 | done | done | done |
| RF & Microwave | EX752 / EX716 | 24 | 2069–2082 | done | done | done |
| Wireless Communication | EX751 / EX715 | 23 (incl. 2082 Ba) | 2070–2082 | done | done, 8 ch + 5 numerical | done, 177 cards (`.tsv` stale) |
| Data Mining (Elective I) | CT72502 / CT725 | 23 | 2069–2082 | done | done, 7 ch, step figures on 73/74 numericals | done, 224 cards |

Git history: 193 commits, 2026-08-16 to 2026-10-03. The README's "two subjects have
notes" line is out of date; all six now do.

---

## 2. Links and sources

| What | Where |
|---|---|
| **This repo** | https://github.com/ProJ-Yeet/PYQ-7th-sem (branch `master`) |
| Old sorted PYQs, 5th sem (the house-style reference) | https://github.com/waraunika/PYQ-5th-sem |
| Old sorted PYQs, 6th sem | https://github.com/waraunika/PYQ-6th-sem |
| BEI 2076 syllabus in LaTeX (`semester/sem7/` is upstream of our `Syllabus/`) | https://github.com/waraunika/BEI-Syllabus |
| 7th-sem lecture notes | https://github.com/waraunika/Note-7thsem |
| PYQ web app (electronics) | https://github.com/waraunika/PYQ-Collection |
| Tectonic (LaTeX engine) | https://tectonic-typesetting.github.io/ |
| Karpathy coding guidelines (Claude plugin) | https://github.com/multica-ai/andrej-karpathy-skills |
| Official Claude plugin marketplace | https://github.com/anthropics/claude-plugins-official |
| notebooklm-py (behind the `notebooklm` skill) | https://github.com/teng-lin/notebooklm-py |

Two notes on the upstream repos. `Syllabus/dsap.tex` was edited here and
`Syllabus/el-data-mining.tex` exists only here, so this repo is the authority for those
two; the other six syllabus files are byte-identical to `BEI-Syllabus/semester/sem7/`.
Fetch single files from upstream with
`https://raw.githubusercontent.com/waraunika/<repo>/main/<path>` rather than cloning
everything.

### What is not in git, and why

These are deliberately git-ignored (`.gitignore` lists them). The receiver has to get them
separately from the owner, or rebuild them.

- `New PYQ/` — the staging scans (`AI.pdf`, `DSAP.pdf`, `WC.pdf`, `OM.pdf`, `RF.pdf`,
  `DM4.1BCT.pdf`, and the `*4.1bei*.pdf` subsets). Once merged, each subject's source scan is
  tracked in its own folder, so these are only needed to redo a merge.
- `<Subject>/Notes/` and `<Subject>/Books/` — lecture slides and textbooks (~650 MB,
  copyrighted). Needed to write or re-crop notes figures (`figs.py`, `figs_books.py`).
- `<Subject>/ocr/notes_text/` and similar — extracted textbook text. Copyrighted; build
  input only, **never commit it**.
- `handoff-current.txt` and `<Subject>/NOTES-BUILD-PROGRESS.md` — internal session logs.
  Section 9 below summarises what they say is still open.
- `*.exe` — the Tectonic binary. Download your own (section 3).
- `ocr_raw/`, `*/Anki/_media/`, LaTeX aux files — build intermediates.

---

## 3. Setup

### Toolchain

- **Tectonic**, single binary, no admin rights. The repo's build commands expect it at
  `Data Mining/ExamNotes/src/tectonic.exe`; put your download there or adjust the path.
  One run resolves the table of contents.
- **Python 3** with: `pymupdf` (imported as `fitz`), `Pillow`, `numpy`,
  `rapidocr_onnxruntime` (OCR without a system binary), `genanki` (Anki decks),
  `python-pptx`. On Windows, `pywin32` plus Microsoft Office reads legacy `.ppt`/`.doc`
  lecture files through COM.

  ```bash
  pip install pymupdf pillow numpy rapidocr_onnxruntime genanki python-pptx
  ```

- **Git**. The project was built on Windows 11 with Git Bash and PowerShell; folder names
  with spaces (`Data Mining`, `O&M`) must be quoted in every command.

### Build a document

```bash
cd <Subject> && "../Data Mining/ExamNotes/src/tectonic.exe" -X compile <file>.tex
```

Compile from the folder that owns `images/`. For exam notes, use the subject's harness:

```bash
cd "<Subject>/ExamNotes/src" && python verify.py && python build.py <target> && python audit.py
```

### Claude Code environment

The work was done with Claude Code (desktop app, Code tab). To reproduce the same setup:

**Project-level, already in the repo** (nothing to install, it loads when you open the folder):

- `CLAUDE.md` — golden rules, model routing, build, LaTeX traps, conventions.
- `.claude/agents/` — five subagents, each with a machine-checkable exit test:

  | Agent | Model | Job |
  |---|---|---|
  | `pyq-scout` | haiku | retrieval and tallying: find a question in the OCR archives, count year codes, git hygiene; returns quotes and tables, never decisions |
  | `pyq-extract` | sonnet | transcribe scanned pages into an OCR archive; marks must reconcile to 80 |
  | `pyq-latex` | sonnet | chase a build error to a clean compile, clear `audit.py` findings; never changes wording |
  | `pyq-figure` | sonnet | add crop specs to `figs.py`, review the contact sheet; never redraws |
  | `pyq-crosscheck` | sonnet | resolve a `check.py`/`concise_cov.py` mismatch: quote found, or absence proven |

- `.claude/settings.json` — a SessionEnd hook that runs
  `python tools/session_meter.py --ledger`, which appends delegation costs to
  `tools/agent-ledger.tsv` and rewrites `AGENTS-LEDGER.md`.

**User-level, install yourself** (these live in `~/.claude/`, not in the repo):

| Item | Type | How to get it | Used for |
|---|---|---|---|
| `orient` | skill | copy `handoff/skills/orient/` to `~/.claude/skills/` | reads README/state files before any task |
| `usage-guard` | skill | copy `handoff/skills/usage-guard/` | pauses at 70 % of the 5-hour plan limit, hard stop at 80 % (needs the desktop app to read usage) |
| `cache-purge` | skill | copy `handoff/skills/cache-purge/` | optional; frees disk used by Claude caches |
| `andrej-karpathy-skills` | plugin | add marketplace `multica-ai/andrej-karpathy-skills`, install `andrej-karpathy-skills` | coding guidelines (section 5.3) |
| `pyright-lsp` | plugin | from `anthropics/claude-plugins-official` | Python type checking in the editor |
| `graphify` | skill | PyPI package `graphifyy` (`pip install graphifyy`), then its skill | optional; knowledge graph of a folder. Not used by the build |
| `notebooklm` | skill | `pip install "notebooklm-py[browser]"`, see its GitHub | optional; NotebookLM automation. Not used by the build |

In a Claude Code terminal, plugins install with:

```bash
claude plugin marketplace add multica-ai/andrej-karpathy-skills
```

then `/plugin install andrej-karpathy-skills@karpathy-skills`.

Then add this to your own `~/.claude/CLAUDE.md` so the global rules apply (section 5.3
has the coding guidelines in full):

```markdown
# usage-guard
- **usage-guard** (`~/.claude/skills/usage-guard/SKILL.md`) - always on, in every project.
  Load it at the start of any multi-step task: check the 5-hour limit before each major
  step; at 70% reach a stable state and pause, at 80%+ hard stop unless nearly finished.
```

---

## 4. Repo map

```
CLAUDE.md                          operating rules Claude loads every session
HANDOFF.md                         this file
HANDOFF-pyq-and-notes-method.md    full method spec, 27 sections (written for the AI)
NOTES-COVERAGE-GAPS.md             exam-notes coverage audit and its three passes
AGENTS-LEDGER.md                   per-agent cost ledger (regenerated by session_meter.py)
README.md                          public description, conventions, coverage table
.claude/agents/  .claude/settings.json
handoff/skills/                    copies of the user-level skills (section 3)
Syllabus/<subject>.tex             the printed syllabus, typed up; the spine of everything
tools/                             shared scripts (below)
<Subject>/
  <source-scan>.pdf                INPUT: scanned question papers
  <Subject>_Sorted_PYQ_{Detailed,Concise}_<span>.tex/.pdf
  images/                          figures cropped from the scans
  ocr/<scan>_OCR.md                verbatim transcription of every paper (the real source)
  ExamNotes/                       chapter PDFs and masters
    src/                           ch*.tex, preamble, build.py, verify.py, audit.py, figs.py
  Anki/                            .apkg + .tsv
```

### `tools/`

| Script | Does |
|---|---|
| `ocr_page.py` | RapidOCR a page or a cropped band: `python tools/ocr_page.py "New PYQ/AI.pdf" 19-26 --out ocr_raw/ai`, `--crop 0.30 0.42 --zoom 4.0` |
| `check.py` | per-paper question count in the archive vs year-code count in the `.tex` |
| `ai_qcount.py`, `dsap_qcount.py` | the same, keyed on (code, year, month) where a year code alone collides |
| `concise_cov.py`, `concise_where.py` | reconcile Concise vs Detailed marks per chapter, both ways (`--all`) |
| `ch_tally.py` | tier counts per chapter |
| `anki_from_notes.py` | build the Anki deck from `ExamNotes/src/ch*.tex` (`--report` to parse only) |
| `notes_text_dump.py`, `ppt_export.py` | extract lecture decks to text / images |
| `num_split.py`, `pyq_question.py`, `ai_dupcheck.py` | numerical grouping, question lookup, duplicate check |
| `route.py` | prints the model-routing lanes; pass a task description for a suggestion |
| `session_meter.py` | cost meter (`--ledger`, `--all`, `--report`) |

---

## 5. The rules

### 5.1 Golden rules (from `CLAUDE.md`; each one is a measured cost driver)

1. **Never read a source scan as an image when `<Subject>/ocr/*_OCR.md` covers it.** The
   archives are complete and verbatim for all six subjects. Re-render only to crop a figure
   or where the archive flags a line as uncertain.
2. **Check for a text layer first.**
   `python -c "import fitz; print(repr(fitz.open('X.pdf')[0].get_text()[:80]))"`.
   Every `New PYQ/*.pdf` has a sloppy machine text layer; only `Wireless/EX-715_81-70.pdf`
   and `DSAP/CT-704_69-81.pdf` have none. Use `get_text('text', sort=True)`, then
   **reconcile every paper's marks against Full Marks 80**. **An empty page is not a blank
   page**: check ink coverage (a question page is about 1.4 % dark pixels at 36 dpi, a dark
   unreadable scan 4.8–5 %, a blank sheet near 0). Two whole 2082 Baishakh papers were lost
   for months this way.
3. **No text layer and no archive: run `tools/ocr_page.py` first**, not your eyes. About 700
   text tokens a page instead of ~2,500 image tokens. Image-check only the bands it got
   wrong (subscripts, stacked fractions, faint scans, figures).
4. **Write the OCR archive one paper at a time, as you go.** Never batch transcriptions in
   context to write later; a context reset destroys them.
5. **Never read a whole source PDF; never read `BEI IV-I(1).pdf`.** Identify papers with a
   header contact sheet (top ~20 % of six pages in one PNG).
6. **The page index lies. Confirm every paper from its own printed header.** Real cases: a
   DSP paper where Wireless belonged, a sheet printing the wrong programme, `Ash` written
   for `Asa`, AI's two different "2072 Magh" papers told apart only by course code, a phone
   screenshot whose viewer title bar named the wrong month. When a subject has two scans,
   diff them page by page.
7. **No truncation in a Detailed document.** `grep` for `\dots`, `\ldots`, `\cdots`, `...`
   before shipping: must be empty. Data tables are typeset, not cropped as images.
8. **Count questions per paper before calling a subject done** (`check.py`; `ai_qcount.py`
   for AI). Caught real omissions four times. Concise documents are checked against the
   Detailed with `concise_cov.py`, then read bullet against subsection by hand, because the
   tool cannot see a marks value on the wrong bullet.
9. **Bash heredocs on Windows mangle backslashes.** Write any file containing LaTeX or a
   regex with a file-write tool. In Python helpers build backslashes from `chr(92)`.
10. **Rebuild, verify, then commit sources and PDFs together.**

### 5.2 Model routing (from `CLAUDE.md` and `tools/route.py`)

Cheapest lane that can prove its own result:

- **script** (no model): `build.py`, `verify.py`, `audit.py`, `check.py`,
  `anki_from_notes.py`, a `fitz` census. Using a model where a script answers is the most
  expensive mistake.
- **haiku** (`pyq-scout`): retrieval and tallying.
- **sonnet** (`pyq-extract`, `pyq-latex`, `pyq-figure`, `pyq-crosscheck`): bounded work
  behind an exit test (marks sum to 80, clean build, `audit.py` at zero, non-blank crop,
  quote found or absence proven).
- **opus**: chapter prose, numerical answers, frequency tiers, defect diagnosis, house
  style, every word the student reads. **Authoring stays on the strongest model**: a weaker
  model's RF Ch1 draft built cleanly and still cited papers with no Ch1 question, had tier
  chips contradicting their own year lists, and carried a physics error.

Rule of thumb: **delegate work a script can prove correct; keep work only a reader can
judge.**

### 5.3 Coding guidelines (global, every project)

From github.com/multica-ai/andrej-karpathy-skills (MIT). Project rules win where they
disagree.

1. **Think before coding.** State assumptions; if several readings exist, present them; if
   unclear, stop and ask; push back when a simpler approach exists.
2. **Simplicity first.** Minimum code for the problem; no speculative features,
   abstractions or configurability.
3. **Surgical changes.** Touch only what the request needs; match existing style; mention
   unrelated dead code rather than deleting it; clean up only what your change orphaned.
4. **Goal-driven execution.** Define success criteria and loop until verified; each step
   gets its check.

### 5.4 Conventions

- **Bold** = Regular exam, plain = Back exam. A header reading "Regular / Back" counts as
  Regular.
- A second course code is marked `\texttt{}`. Which code gets the monospace differs by
  subject (RF and Wireless mark the newer code; DSAP marks the older EX753), so each
  document states its choice in its Notes block. AI has three codes: CT653 plain, CT710
  monospace, CT78506 italic. `77 Ch` and `\textit{77 Ch}` are different papers.
- Months: Ba, Jth, **Asa (Ashad)**, Shr, Bh, **Ash (Ashwin)**, Ka, Mng, Po, Ma, Ch. Ash and
  Asa are different months.
- Filenames carry the year span once extended: `Wireless_Sorted_PYQ_Detailed_70-82.pdf`.
- A defective source paper (missing table, reversed inequality, 7 entries for an 8-point
  DFT) is reproduced **as printed, with a note**, never silently corrected.

### 5.5 Exam-notes rules (method §10–§21, condensed)

- **Phase 0: scope report, then stop** and get it confirmed before writing any content.
- **One chapter at a time, checkpoint with the student after each.**
- Every topic carries the years it was asked and a **tier badge counted from the OCR
  archive**, out of that subject's whole paper count.
- Every numerical opens with the **verbatim `asked` block**, then shows every step.
  `verify.py` independently recomputes every published answer and asserts it.
- Anything researched or added beyond the lecture notes is marked `[verified/added]`.
  Zero-PYQ syllabus topics are still written, and labelled.
- **Figures are cropped from sources, never redrawn** (no TikZ reconstructions). Every
  figure-less topic and graph-shaped numerical gets one (§17a); numericals get a step
  figure, one panel per step, decisive panel framed KEY STEP (§17b).
- House style (§16): no `---` em-dash separators, plain direct prose answerable in an exam.
- **Pagination law** (§21): `audit.py` must report 0 stranded headings. Use `\Needspace`,
  not `\needspace`; `\qhold` between band and answer; `\penalty0` before a standalone
  `\vspace`. Splitting a tall pair is content work. The column model (§20) is settled: do
  not "optimise" it.
- Anki decks are **generated, never hand-written**; read the `UNHANDLED MACROS` line.

### 5.6 LaTeX traps that each cost a build

- `\lb` expands to `\\`: illegal right after `\end{center}` and after a blank line. Check
  with `grep -B1 '\lb' file.tex` (no empty line above any hit).
- A bare `°` in math is silently dropped; write `^\circ`.
- `\usepackage{inconsolata}` is fatal under Tectonic; `beramono` fails silently; use `lmtt`.
- Literal ✓/✗ render as tofu; use `\checkmark` / `\xmark`.
- `tabularx` and `minipage` cannot break across a page; `\par` before a table after prose.
- Do not "simplify" the expl3 `\bo{}` macro.
- A PDF open in a viewer locks it on Windows; `build.py` then fails or deploys stale.
- A figure rendering as a solid black box is a palette image that lost its lookup table:
  rebuild it from the page's embedded images.
- A tag that wraps across lines needs `\mbox`, not a non-breaking space (`check.py` needs a
  literal space to count it).

### 5.7 Git discipline

- Order: `verify.py` → `build.py` → `audit.py` → `git status --short` → add the changed
  sources **and** PDFs by name → commit naming the subject and change.
- **Never `git add -A`.** It once swept in a 51 MB `tectonic.exe` and a commercial
  textbook's extracted text, and history had to be rewritten.
- Never commit copyrighted extracted text, binaries, or internal logs. Never `--no-verify`.
- The author is the student; match the trailers already in `git log`.

---

## 6. Workflow for a new subject (method §27)

1. Type the syllabus into `Syllabus/<subject>.tex`.
2. Text-layer census, header contact sheet, confirm every paper from its header.
3. Transcribe every paper into `ocr/<scan>_OCR.md`, one paper at a time, marks reconciled to 80.
4. Detailed PYQ document in syllabus order, no truncation. `check.py` to zero.
5. Concise from the Detailed; `concise_cov.py` to zero; read it by hand.
6. Build, commit sources and PDFs together.
7. Notes Phase 0 scope report; **wait for confirmation**.
8. Chapter by chapter: content, PYQ mapping, numerical companion, checkpoint each.
9. Coverage passes (`NOTES-COVERAGE-GAPS.md`), `verify.py` all-pass, `audit.py` 0 stranded.
10. Abbreviation chart, last-minute revision section, masters, Anki deck, final build, commit.

Definitions of done: method §9 (Part A) and §26 (Part B).

---

## 7. Measuring cost

```bash
python tools/session_meter.py              # the session that just ended
python tools/session_meter.py --all        # whole-history baseline
python tools/session_meter.py --report     # per-agent keep/stop verdict (needs 3+ runs)
```

It reports **net saved** (Opus-equivalent tokens after the delegate's own spend),
**displaced** (tool output kept out of the main window) and **repairs** (main-thread
rewrites of a subagent's files; a delegation that needed repairs saved nothing).

---

## 8. Known open items

From the internal log (`handoff-current.txt`, not in git), as of its last entries:

- **Step figures (§17b)** are done for AI (ch2, ch6) and all of Data Mining. Wireless,
  RF-Microwave, DSAP and O&M numericals have only their §17a graph figures.
- **RF-Microwave em-dash sweep**: ch1, ch2 and ch2-num still carry about 350 `---`
  separators the house style bans. Waiting on the owner's decision.
- **Anki `.tsv` drift**: Wireless's and DSAP's committed `.tsv` files are stale against
  `tools/anki_from_notes.py`; rebuild them.
- **AI layout gap work**: 0 stranded headings but many short pages (pairs at 45–56 % of
  `\textheight`), mostly in the masters. Cosmetic.
- **Missing source figures**: RF 2.9 (microstrip stub layout) and AI 7.10 (Vauquois
  triangle) have no local source to crop from.
- **README** still says only two subjects have notes; all six do.
- Degree signs: `CLAUDE.md` records RF-Microwave dropping `°` for its history; the other
  subjects have not been checked for it (section 5.6).

---

## 9. Getting started

```bash
git clone https://github.com/ProJ-Yeet/PYQ-7th-sem.git
```

Then install the toolchain (section 3), copy `handoff/skills/*` into `~/.claude/skills/`,
install the plugins, open the folder in Claude Code and ask it to read `HANDOFF.md`,
`CLAUDE.md` and `HANDOFF-pyq-and-notes-method.md` before doing anything. Build one subject
end to end (for example Wireless: Detailed, Concise, notes, Anki) to prove the toolchain
before changing anything.
