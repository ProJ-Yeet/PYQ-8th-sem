# PYQ Sorted Chapterwise
### For 8th Semester BEI (IOE)

This is a collection of **Past Year Questions (PYQ)** of the Institute of Engineering (IOE), Tribhuvan University, sorted chapter-wise by syllabus topic, for the BEI 8th semester (Year IV, Part II, 2076 curriculum). The 7th-semester collection lives in [ProJ-Yeet/PYQ-7th-sem](https://github.com/ProJ-Yeet/PYQ-7th-sem).

## Coverage

| Subject | Code | Papers | Span |
|---|---|---|---|
| Energy, Environment and Society | EX 757 (BEI); EX 701 (old BEX/BCT) | 29 (5 + 24) | 2069–2083 |
| Engineering Professional Practice | CE 752 | 29 | 2064–2082 |
| Telecommunication | EX 756 (BEI); EX 703 (old BEX) | 31 (5 + 26) | 2064–2082 |
| Information Systems | CT 751 | 25 | 2065–2082 |
| Big Data Technologies (Elective II) | CT 765 07 | 18 | 2071–2082 |
| Multimedia System (Elective III) | CT 785 03 | 15 | 2071–2082 |
| Softwarization (Elective I) | — | 0 | syllabus only; no past paper found anywhere |

## Structure

Each subject folder contains:
- `*_Sorted_PYQ_Detailed_<yy>-<yy>.tex` / `.pdf` — every past question, chapter-wise, in full (nothing abbreviated)
- `*_Sorted_PYQ_Concise_<yy>-<yy>.tex` / `.pdf` — the same content compressed to keyword form, marks shown once per value, for quick revision
- the scanned question papers the compilations were built from
- `ocr/` — a verbatim transcription of every scanned paper, one archive per scan, with each paper's marks reconciled to its Full Marks

`Syllabus/` holds each subject's syllabus as LaTeX. The authority for all of them is the official TU curriculum, `Syllabus/TU_BEI_Curriculum_official_2026-12-11.pdf` ([source](https://portal.tu.edu.np/downloads/BEICurriculum-YearItoIV_2026_12_11_10_39_53.pdf)); each file's header says how it compares.

## Exam notes

All four core subjects (Energy, Environment and Society; Engineering Professional Practice; Telecommunication; Information Systems) also have full exam notes in `<Subject>/ExamNotes/`: one PDF per syllabus chapter, a combined `Complete Exam Notes` PDF ending in a Last-Minute Revision page, sources in `ExamNotes/src/`, and an Anki deck in `<Subject>/Anki/`. Every question carries a tier chip (how many past papers asked it) and its year codes.

## Notes

- Questions are grouped by syllabus subsection, not by year. Each document's own Notes block says which papers it uses and how they are marked.
- **Bold** = Regular exam, plain = Back exam.
- EES and Telecom were moved from BEX/BCT Year IV Part I to BEI Year IV Part II with new codes (EX 757, EX 756). Both documents are sorted by the BEI syllabus; the BEI papers' codes are set in `monospace` and listed first in each topic, and the old-course papers are kept because most topics overlap. Topics only the old course asked are in each document's last chapter, **Extra**.
- Month abbreviations: Ba = Baishakh, Jth = Jestha, Asa = Ashad, Shr = Shrawan, Bh = Bhadra, Ash = Ashwin, Ka = Kartik, Mng = Mangsir, Po = Poush, Ma = Magh, Ch = Chaitra.
- Where a source paper is itself defective — a rubric that does not add up, a paper printing 78 marks out of 80 — the document records it as printed and says so.
- Sources: the DOECE Mega Drive, a Civil-faculty student drive (EPP), ioenotes (Multimedia), and the [digitalnce.com IOE question page](https://digitalnce.com/ioe_questions/?p=question), which supplied every paper from 2076 onwards.
- Built with MiKTeX `pdflatex` (run twice for the table of contents).

## Method

The method these documents follow, and the tools that check them, are described in [`HANDOFF.md`](HANDOFF.md) and [`HANDOFF-pyq-and-notes-method.md`](HANDOFF-pyq-and-notes-method.md), written for the 7th-semester set. `tools/check.py` checks each Detailed document's structure and per-paper question counts; `tools/concise_cov.py` reconciles each Concise against its Detailed.
