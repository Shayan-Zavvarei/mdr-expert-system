# cases/

Every folder in here except this README is git-ignored. Real documents and comment
sheets are confidential: they stay on this machine and never go to GitHub.

Create a case with:

```bash
python3 scripts/new_case.py --discipline <code> [--design-phase CD|BD|DD] [--doc-type <type>] [--poi IFA] [--rev 01] [--project <name>]
```

## Layout of one case

```
cases/<case-id>/
├── case.yaml          metadata: discipline, design phase, doc type, POI, rev, project, holdout
├── submission/        the document as it was submitted (PDF / Word)
├── actual/
│   ├── comments/      the real comment sheet (CRS) or marked-up PDF from the client
│   └── replies/       the real reply sheet from the contractor
├── claude/
│   ├── review.md      Claude's blind comments   (reviewer mode)
│   └── reply.md       Claude's blind replies    (responder mode)
└── calibration.md     comparison report written by /calibrate
```

## The blind rule

What Claude may read depends on the mode:

| Mode       | May read                            | Must not read before writing output |
|------------|-------------------------------------|-------------------------------------|
| reviewer   | `submission/`                       | `actual/` (all of it)               |
| responder  | `submission/`, `actual/comments/`   | `actual/replies/`                   |

`/calibrate` refuses to run until the matching file in `claude/` exists. Without this
rule the scores mean nothing, because Claude would be grading itself against an answer
key it has already seen.

## Holdout cases

Mark about one case in five as `holdout: true`. Holdout cases are scored but never
used to write lessons. They show whether the skills are really improving or only
memorizing the cases they were taught from.

The skills are meant for future projects, so the strongest test is a project they
never learned from. When cases from a second project arrive, keep a few of its
documents entirely as holdout (`--holdout yes`) before writing any lesson from it.
