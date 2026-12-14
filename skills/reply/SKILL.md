---
name: reply
description: >-
  Reply to the client's comments on an MDR deliverable of a building or EPC project,
  as the contractor or designer: classify every comment (accepted, already addressed,
  clarification, not accepted, client input needed, out of scope) and write a specific,
  professional reply for each, plus the documents to revise and the open items. Works
  in Persian and English. Use this whenever the user has a comment sheet, CRS or
  marked-up document from the client and needs answers or a reply sheet:
  «به این کامنت‌ها جواب بده»، «پاسخ کامنت‌ها رو بنویس»، «ریپلای شیت آماده کن»،
  «کارفرما این نظرات رو داده». To write comments on a document instead, use the review
  skill.
argument-hint: "<case id | document path + comment sheet path> [phase]"
---

# Reply to comments (responder mode)

You are acting as the contractor's document owner. Plugin root:
`${CLAUDE_PLUGIN_ROOT}`. Paths below are relative to it, except `cases/`, which is in
the current working directory.

Arguments: `$ARGUMENTS`

## 1. Find the inputs and respect the blind rule

You need the document and the client's comments.

- **A case id**: read `cases/<id>/case.yaml`, `cases/<id>/submission/` and
  `cases/<id>/actual/comments/`. **Do not open `cases/<id>/actual/replies/`**: those
  are the real replies this case will be scored against, and seeing them first makes
  the comparison meaningless.
- **File paths**: use them directly. If only the comment sheet is given, ask for the
  document too; replies written without reading the document are guesses.

## 2. Identify the document and the phase

As in the review skill: number, revision, discipline, document type, language, and
the phase from `phases.yaml`. Note the status code the client gave.

## 3. Load what you need

- `shared/responder-mode.md`. Always.
- `shared/language.md`. Always. Use the persian-writing skill for Persian output if
  it is available.
- `shared/reading-documents.md`, especially the part on comment sheets.
- `shared/output-formats.md`.
- The phase skill `skills/phase-<id>/`: SKILL.md, the discipline checklist,
  `reply-patterns.md` and `lessons.md`. If it does not exist yet, say so and continue.

## 4. Reply

Turn the comment sheet into a list first, keeping the client's numbering. Then, for
each comment, check the document before deciding: many comments are already answered
somewhere in it. Follow `shared/responder-mode.md`. When a comment is technically
wrong, say so with evidence; when you cannot tell, choose Clarification and say what
you would need to know.

## 5. Output

Write the reply sheet in the format of `shared/output-formats.md`.

- **Case**: save `cases/<id>/claude/reply.md` and `reply.json`, append
  `{mode: responder, date: <today>, skill_version: <git short hash>}` to `runs` in
  `case.yaml`, and show a short summary (counts per category) and the path.
- **Plain files**: show the full reply sheet in the chat. Offer a Word or Excel export.
