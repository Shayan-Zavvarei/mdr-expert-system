# Writing lessons

A lesson turns one difference between Claude's output and the real sheet into a
change that improves *future* reviews. Most of the value of calibration is decided
here: a lesson that is too specific only memorizes this case, and one that is too
vague changes nothing.

## Whose knowledge this is

The reviewing company is the user's own company. The skills are meant to review
documents of **any future project, from any designer**, the way this company's
reviewers do. So each difference found in calibration falls into one of three kinds:

| Kind              | Example                                                        | What to do                                   |
|-------------------|----------------------------------------------------------------|----------------------------------------------|
| House practice    | "Our reviewers always ask for the design criteria table on the first sheet" | Keep: it is exactly what the skills should learn. Write it as a general rule. |
| Designer-specific | "This designer always forgets the revision cloud"              | Generalize to what any designer may get wrong ("check revision clouds match the revision table"), or drop it. Never name the designer. |
| Project-specific  | "This project's client wants 20% spare capacity in panels"     | Not a lesson. Put it in `private/projects/<PRJ>.md` (git-ignored); the review skill reads it for that project only. |

## The generalization test

Before proposing a lesson, ask: **would this help on a different document of the same
type, in a different project, from a different designer?**

- Too specific: "In the Tehran tower project, sheet S-102 had column C3 wrong."
- Too vague: "Check the structural drawings more carefully."
- Right: "Structural plans: cross-check every column size on the plans against the
  column schedule. Mismatches between the two are a frequent Major comment."

If the honest answer is "only for this project", it belongs in the project notes, not
in the skill.

## Where each kind of lesson goes

| Lesson is about                                  | Put it in                                              |
|--------------------------------------------------|--------------------------------------------------------|
| A check to perform                               | `references/checklist.md` of the discipline skill       |
| How real reviewers phrase a type of comment      | `references/comment-patterns.md` of the discipline skill |
| How real contractors phrase a type of reply      | `references/reply-patterns.md` of the discipline skill  |
| A house practice or status-code habit            | `references/lessons.md` of the discipline skill        |
| A fact about one project                         | `private/projects/<PRJ>.md` (never committed)           |
| Something true for every discipline              | the matching file in `shared/`                          |
| A term pair                                      | `shared/glossary.fa-en.md`                              |

## Lesson format (for lessons.md)

```markdown
### L-<CODE>-<nnn>: <one-line rule>
- Applies to: <design phase> / <document type> (or "all")
- Rule: <what to do, in the imperative>
- Why: <the reason a reviewer cares>
- Evidence: <case ids>  · Seen: <n> times · Status: proposed | approved
```

Checklist items and patterns do not need this header: add a short line, and add the
case id in a trailing HTML comment (`<!-- str-004 -->`) so its origin is traceable.

## Confidentiality

Lessons are committed to GitHub. They must never contain project names, company names
(designers or clients), people's names, addresses, real document or transmittal
numbers, or numbers that identify a design.
Use generic placeholders ("column X", "sheet S-1xx"). Calibration reports in
`cases/` may contain specifics, because cases are never committed.

## Keeping the skills lean

- Before adding, search the discipline skill's files for an existing line that already covers it.
  If one exists, raise its "Seen" count or sharpen it instead of adding a duplicate.
- A proposed lesson seen in only one case stays `proposed`. Promote it after a second
  case confirms it, or when the user approves it outright.
- When `lessons.md` passes about 150 lines, fold the approved lessons into the
  checklists and patterns, and delete them from `lessons.md`.
- Never write lessons from holdout cases. They exist to measure, not to teach.
