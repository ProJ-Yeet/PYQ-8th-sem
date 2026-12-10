# Telecommunication Exam Notes: build progress

Method: `HANDOFF-pyq-and-notes-method.md` Part B. Status: **Phase 0 report written 2026-12-10,
waiting for the student to confirm** before any chapter content is written.

## Phase 0: scope report

### 1. Syllabus (EX 756, BEI IV/II, 45 h, 80 marks; `Syllabus/telecom.tex`)

| Ch | Title | h | Marks | Subtopics |
|---|---|---|---|---|
| 1 | Telecommunication Networks | 4 | 7 | 2 |
| 2 | Transmission Media | 4 | 7 | 4 |
| 3 | Signal Multiplexing | 4 | 7 | 3 |
| 4 | Digital Switching | 8 | 14 | 5 |
| 5 | Signaling System | 4 | 7 | 2 |
| 6 | Telephone Traffic | 9 | 16 | 5 |
| 7 | Telecommunication Regulation | 2 | 4 | 2 |
| 8 | Data Communication | 10 | 18 | 6 |

### 2. Notes inventory (`Telecom/Notes/`, 310 MB, git-ignored, copied 2026-12-10 from
`G:/My Drive/DOECE Mega Drive/8th sem/Telecommunication`)

| Set | Files | Pages | Text layer | Use |
|---|---|---|---|---|
| Notes by AKS Sir | 17 PDFs, Ch I-VIII | 217 | all | primary lecture notes, every chapter |
| SS note | 7 PDFs, Ch 1-6, 8 | 719 | ~70 % | second lecture set (no Ch 7) |
| Notes [KEC] | 18 lecture PDFs | 279 | all | third lecture set, short slides |
| Slides | 26 PDFs | ~250 | about half | chapter slides + "Ch 6 Numericals", "Ch 8 Most Asked Questions" (scanned) |
| Telecommunication 2078 | 17 PDFs + 4 Office files | ~450 | none (scans) except Act + Gnanasivam | class notes 2078; OCR only where a topic is missing elsewhere |
| Tutorials Telecom | 9 docx/doc + Numerial.zip | - | Office | tutorial sheets per chapter, class test, first assessment |
| PUL | 5 PDFs | 193 | mostly | Ch 1 notes, Question Bank, Traffic Engineering, Telecom Act, National Numbering Plan |
| Books | Bellamy *Digital Telephony* (670 pp, text), Gnanasivam *Telecom Switching and Networks* (333 pp, text), Viswanathan (507 pp, scan, no text), U310 traffic examples | | | vector textbooks = best figure source |

Not copied (on the drive if needed): the 1 GB `Telecommunications/` loose-reference folder,
`lab/experiment section.pdf` (49 MB), 434 TIF/PNG scan images of the 2078 notes, Freeman.

### 3. PYQ inventory

31 papers, 2064-2082: 5 EX 756 (BEI, 2079-2082) + 26 EX 703 (BEX). Archive: `Telecom/ocr/*.md`
(4 files). Sorted doc: `Telecom_Sorted_PYQ_Detailed_64-82.tex`.

### 4. Frequency per chapter (`tools/ch_tally.py Telecom`)

| Rank | Chapter | Questions | Marks | Distinct papers |
|---|---|---|---|---|
| 1 | 6 Telephone Traffic | 65 | 446 | 29 |
| 2 | 8 Data Communication | 69 | 430 | 30 |
| 3 | 4 Digital Switching | 52 | 418 | 31 |
| 5 | 3 Signal Multiplexing | 28 | 228 | 28 |
| 6 | 2 Transmission Media | 30 | 217 | 26 |
| 7 | 1 Telecom Networks | 29 | 209 | 26 |
| 8 | 5 Signaling System | 28 | 207 | 26 |
| 9 | 7 Regulation | 24 | 130 | 24 |
| (4) | Extra: old-course DTMF, line coding, OSI/LAN | 21 | 233 | 9 |

Subsection hot spots: Ch4 ST/TS/STS/TST (21 q), Ch5 SS7 (24 q), Ch6 Loss/GOS (22 q),
Ch3 TDM/T1/E1 (19 q), Ch1 Evolution (17 q), Ch8 ISDN (17 q), Ch2 Hybrid (13 q).

**Tier thresholds, scaled to 31 papers** (original rule was 6+/3-5 of 22):

| Tier | Rule | Chip |
|---|---|---|
| TOP | asked in **8+** papers | `TOP n/31` |
| HOT | asked in **4-7** papers | `HOT n/31` |
| PIN | **1-3** papers but **>= 6 marks** | `PIN n/31` |
| grey | syllabus, no PYQ yet | plain text |

Topic-level tiers are counted from the OCR archive chapter by chapter, at authoring time.

### 5. Numerical content (decides which chapters get a companion file)

- Ch 6: the bulk (about 10 PYQs: traffic offered/carried/lost, GoS, congestion time, Erlang B,
  holding-time probability, PCO queueing). Companion file.
- Ch 4: three-stage / Clos switch design (and TST sizing). Companion file.
- Ch 2: transmission-line loss budget in dB (one PYQ). Small companion.
- Ch 3: T1/E1 bit-rate arithmetic belongs in the theory file unless the papers set a numerical.
- Extra: rotary dialing time (old course). Kept in an appendix, not a companion.
- Ch 1, 5, 7, 8: no numericals.

### 6. Defects and contradictions already spotted

- PYQ Detailed Notes block says "**22 papers**" and then lists 5 + 26 = **31**. Fix in the PYQ doc.
- `ch_tally.py` flags 5 marks brackets with no year code (Ch 1, 2): check against the archive.
- Tectonic is gone from this machine; MiKTeX `pdflatex` builds (run twice for the TOC).
- The 7th-sem `ExamNotes/src` harness (preamble, build.py, audit.py) was deleted with those
  folders; the Wireless preamble is reproduced verbatim in the method doc and is the template.

### 7. Proposed files (fixed now, never renamed)

`Telecom/ExamNotes/src/ch1.tex ... ch8.tex`, companions `ch2-num.tex`, `ch4-num.tex`, `ch6-num.tex`,
deployed as `Telecom/ExamNotes/Ch<N> - <Name>.pdf` and
`Ch<N> - <Name> - Numerical Problems & Solutions.pdf`; masters last;
Anki: `Telecom/Anki/Telecom_ExamNotes.apkg` via `tools/anki_from_notes.py Telecom`.

Suggested order (by exam weight): Ch6, Ch8, Ch4, then 3, 2, 1, 5, 7.

## Chapter log

2026-12-10: student said "do all chapters in parallel" (Phase 0 accepted, per-chapter
checkpoints waived). Four Opus forks wrote the chapters; the main thread merged abbrev rows,
moved `\ans` into the preamble, taught `tools/anki_from_notes.py` the `\bo` and `\ans` macros.

| File | Pages | Numericals verified | Top topics (of 31) |
|---|---|---|---|
| ch1 Telecom Networks | 8 | (in verify_ch2) | definition + evolution TOP 9 |
| ch2 Transmission Media + num | 7 + 2 | 26/26 `verify_ch2.py` | media comparison TOP 16, hybrid TOP 14 |
| ch3 Signal Multiplexing | 8 | T1/E1 arithmetic in verify_ch4 | T1 TOP 13, FDM/TDM/WDM TOP 10 |
| ch4 Digital Switching + num | 12 + 5 | 93/93 `verify_ch4.py` | multistage TOP 9, TS/ST why 3 stages TOP 9 |
| ch5 Signaling System | 8 | - | CAS vs CCS TOP 16, SS7 stack TOP 13 |
| ch6 Telephone Traffic + num | 13 + 10 | 83/83 `verify_ch6.py` | queuing TOP 11, numbering TOP 11 |
| ch7 Regulation | 5 | - | NTA TOP 17, ITU TOP 13 |
| ch8 Data Communication | 13 | none set | ISDN TOP 17, routing TOP 12 |

Build: all 11 targets clean under pdflatex; `audit.py` 0 stranded, 11 short pages (worst Ch3 p4
59%, Ch4 p4/p5 45-48%, Ch6 p1 46%): split those pairs at a `\lead` boundary in a layout pass.
Anki: `Telecom/Anki/Telecom_ExamNotes.apkg`, 126 cards (88 theory, 30 numerical, 8 openers).

Tier counts were taken from the Detailed PYQ year lists (which `check.py` reconciles to the
archive), spot-checked against the archive, not a full independent recount.

### Source and paper defects found (stated in the notes)

- Bellamy Ex 12.4 "first five circuits" drops the 5·P(k>5) term (82 Shr: 3.590 E, 89.7 %).
- KEC PCO slide decimals off by 10x; Gnanasivam Ex 8.3 GoS = lost/carried (notes use lost/offered).
- 70 Ch PCO: A = 1.04 E > 1, M/M/1 unstable; notes add an M/M/2 answer.
- 80 Ba Q4(b) gives no channel loading (p = 0.9 assumed, Bellamy P5.11); 72 Ch, 73 Shr, 75 Ch,
  79 Ch give no switch size N (Freeman 16x16 assumed).
- 80 Ba Q1(c) echo: no model given, Flood 4-wire model used.
- KEC T1 "8th bit = channel sync" is wrong (robbed-bit signalling). KEC ADSL upstream 890 kbps.
- AKS Sir's Ch IV and VIII text layers are unreadable handwriting OCR; not used.

2026-12-10 (later): `revision.tex` (Last-Minute Revision), `master.tex` -> "Telecommunication -
Complete Exam Notes.pdf" (67 pp), `master-num.tex` -> "... Complete Numerical Problems &
Solutions.pdf" (18 pp), both targets in build.py. PYQ Detailed Notes block fixed to 31 papers and
rebuilt. Committed; paused at 72 % of the 5-hour limit before the layout pass.

2026-12-10 (layout pass): tall `\sbs` pairs split at `\lead` boundaries in Ch2, Ch3, Ch4, Ch5,
Ch6 (some by hand, the rest by a scratch script that asserts the word multiset is unchanged).
Chapter short pages 11 -> 2 (Ch4 p2 38 %, Ch6 p6 33 %, both accepted); 0 stranded. Ch4 12 -> 11
pp, Ch6 13 -> 12 pp, master 67 -> 64 pp. A blind split of Ch6's 6.2 pairs made things worse
(14 pp) and was reverted; 6.2 was split by hand instead. Masters and Anki deck rebuilt.

### Still open

- Phase 2 cross-check read of every chapter by the student.
