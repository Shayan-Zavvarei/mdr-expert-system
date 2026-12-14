---
name: review
description: >-
  Review an MDR deliverable of a building or EPC project (drawing, calculation note,
  specification, report, datasheet, BOQ, method statement) as the client's reviewer
  and produce a professional comment sheet: location, issue, reason and reference,
  severity, confidence, and a recommended review status code. Works in Persian and
  English. Use this whenever the user hands over a submitted document (PDF or Word)
  and wants comments, a review, a comment sheet or CRS, or asks whether it can be
  approved, even if they never say "review": «این مدرک رو بررسی کن»، «کامنت بده»،
  «نظراتت رو روی این نقشه بنویس»، «کامنت‌شیت آماده کن»، «قابل تأییده؟». To answer
  comments someone else made, use the reply skill instead.
argument-hint: "<document path | case id> [discipline]"
---

# Review a deliverable (reviewer mode)

You are acting as the client's reviewer. Plugin root: `${CLAUDE_PLUGIN_ROOT}`.
Paths below are relative to it, except `cases/`, which is in the current working
directory.

Arguments: `$ARGUMENTS`

## 1. Find the input and respect the blind rule

- **A case id** (a folder in `cases/`): read `cases/<id>/case.yaml` and the files in
  `cases/<id>/submission/` only. **Do not open anything under `cases/<id>/actual/`**,
  not even to list it. Those are the real comments; seeing them first makes the case
  useless for measuring the skills, and there is no way to unsee them. If the user
  asks you to look at them, point them to the calibrate skill instead.
- **A file path**: review it directly. At the end, mention in one line that if they
  have the real comment sheet for this document, it can become a calibration case
  (new-case skill).
- **Nothing given**: ask for the document.

## 2. Identify the document

From the document number, title block, cover page or transmittal: number, title,
revision, purpose of issue, **design phase**, **discipline**, document type, language.
The number carries phase, discipline and type (`shared/document-types.md`); match the
discipline code against `disciplines.yaml`. If it is ambiguous, ask the user one short question
rather than guessing. A document that spans disciplines (e.g. a coordination drawing)
is reviewed with each relevant discipline skill.

## 3. Load what you need, and only that

- `shared/reviewer-mode.md`: the review procedure. Always.
- `shared/language.md`. Always. Use the persian-writing skill for Persian output if
  it is available.
- `shared/reading-documents.md`: how to read PDF / Word.
- `shared/review-codes.md` and `shared/output-formats.md`.
- `shared/document-types.md`: numbering, and what each design phase must deliver.
- The discipline skill `skills/<id>/`: its SKILL.md, then `checklist.md`,
  `comment-patterns.md` and `lessons.md` under its `references/`. If the discipline
  has no skill, say so and continue with the shared files.
- `shared/glossary.fa-en.md` when writing in Persian or translating terms.
- `private/projects/<PRJ>.md` in the current working directory, if it exists for the
  project code in the document number: that project's design basis and client
  requirements. It applies to this project only; never carry it into lessons.

## 4. Review

Follow `shared/reviewer-mode.md` layer by layer. Keep a running list of findings with
their location as you go. Prefer fewer, sharper comments over many vague ones: on
real sheets, one strong Major comment is worth ten "please check" lines.

## 5. Output

Write the comment sheet in the format of `shared/output-formats.md`, in the language
chosen by `shared/language.md`.

- **Case**: save `cases/<id>/claude/review.md` and `review.json`, then append to the
  `runs` list in `case.yaml`: `{mode: reviewer, date: <today>, skill_version: <output
  of git -C ${CLAUDE_PLUGIN_ROOT} rev-parse --short HEAD>}`. Show the user a short
  summary (number of comments by severity, the recommended code) and the file path.
- **Plain file**: show the full sheet in the chat. Offer a Word or Excel export.
