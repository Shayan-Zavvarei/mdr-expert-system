# Writing lessons

A lesson turns one difference between Claude's output and the real sheet into a
change that improves *future* reviews. Most of the value of calibration is decided
here: a lesson that is too specific only memorizes this case, and one that is too
vague changes nothing.

## The generalization test

Before proposing a lesson, ask: **would this help on a different document of the same
type, in a different project, for a different client?**

- Too specific: "In the Tehran tower project, sheet S-102 had column C3 wrong."
- Too vague: "Check the structural drawings more carefully."
- Right: "Structural plans: cross-check every column size on the plans against the
  column schedule. Mismatches between the two are a frequent Major comment."

If the honest answer is "only for this client", it is still worth keeping, but as a
`reviewer-habit` lesson tagged with an anonymous client label (Client-A, Client-B),
never the client's name.

## Where each kind of lesson goes

| Lesson is about                                  | Put it in                                              |
|--------------------------------------------------|--------------------------------------------------------|
| A check to perform                               | `references/checklist.md` of the discipline skill       |
| How real reviewers phrase a type of comment      | `references/comment-patterns.md` of the discipline skill |
| How real contractors phrase a type of reply      | `references/reply-patterns.md` of the discipline skill  |
| A client's or reviewer's habit, status-code habit | `references/lessons.md` of the discipline skill        |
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

Lessons are committed to GitHub. They must never contain project names, client names,
people's names, addresses, real document numbers, or numbers that identify a design.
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
