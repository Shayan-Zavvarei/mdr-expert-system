# mdr-review

A Claude Code plugin with skills that work on the deliverables listed in the
**Master Document Register (MDR)** of building and EPC projects, from both sides:

- **review**: acts as the client's reviewer and writes a comment sheet for a submitted
  document.
- **reply**: acts as the contractor and answers the client's comments.

Both skills work in Persian and English. The plugin also contains the tools to make
them better over time: each review is compared with the **real** comment sheet for
the same document, and the differences become lessons in a specialist skill per
discipline: Architectural, Structure, Mechanical and Electrical.

## How the skills improve

Claude's model does not change. What improves is the knowledge in this repo: the
discipline checklists, the comment and reply patterns, and the lessons. The loop:

```
1. new-case    put a real submitted document and its real comment/reply sheets in cases/
2. review      (new session) Claude writes its comments without seeing the real ones
   reply       (new session) Claude replies without seeing the real replies
3. calibrate   compare with the real sheet, score, propose lessons; you approve them
4. score       watch the numbers on holdout cases go up
```

Two rules keep the numbers honest:

- **Blind:** Claude must write its output before it sees the real sheet. Run review
  or reply in a fresh session, and calibrate afterwards.
- **Holdout:** about one case in five (set automatically) is only ever scored, never
  used to write lessons. Holdout scores show real progress; training scores rise just
  because lessons were written from those same cases.

## Layout

```
.claude-plugin/          plugin and marketplace manifests
disciplines.yaml         the disciplines: the registry discipline skills are built from
skills/
  review/                reviewer mode (comments on a document)
  reply/                 responder mode (answers to comments)
  calibrate/             compare with real sheets, score, propose lessons
  new-case/              create a calibration case
  new-discipline/        add a discipline and generate its skill
  score/                 progress report
  architectural/         specialist knowledge per discipline (generated, then grown
  structural/              by calibration): scope, codes, checklist, comment and
  mechanical/              reply patterns, lessons
  electrical/
shared/                  procedure and knowledge common to every discipline
templates/discipline-skill/  template a discipline skill is generated from
scripts/                 extraction, MDL history, case and discipline scaffolding, scoring
eval/scores.csv          scores, numbers only
cases/                   real documents: local only, git-ignored
private/                 MDL exports, candidate lists, inbox: local only, git-ignored
```

## Setup

Requirements: Claude Code, Python 3.10+, `pip install pyyaml pypdf openpyxl`.

Working on the skills (calibration writes into this repo, so work from here):

```bash
cd design-review
claude --plugin-dir .
```

Skills are then available as `/mdr-review:review`, `/mdr-review:reply`,
`/mdr-review:calibrate`, `/mdr-review:new-case`, `/mdr-review:new-discipline` and
`/mdr-review:score`. `review` and `reply` also start on their own when you hand Claude
a document and ask for comments or replies.

Using the skills from other projects, without editing them:

```
/plugin marketplace add <github-owner>/<repo>
/plugin install mdr-review@mdr-tools
```

## Typical session

```
/mdr-review:new-case STR  ~/mdr-inbox/case1/submission.pdf  ~/mdr-inbox/case1/comments.pdf  ~/mdr-inbox/case1/reply.pdf
# → created cases/str-001

# new session
/mdr-review:review str-001

# then
/mdr-review:calibrate str-001
/mdr-review:score
```

## Confidentiality

Project documents and comment sheets are confidential. `cases/` is git-ignored and
must stay that way. Lessons are committed, so the calibrate skill writes them without
project names, client names, people's names, real document numbers or identifying
values.

## Status

- [x] Plugin skeleton, review / reply / calibrate procedure, scoring
- [x] Four discipline skills: Architectural, Structure, Mechanical, Electrical
- [ ] Real review status codes in `shared/review-codes.md` and document type codes in
      `shared/document-types.md`
- [ ] The company's comment sheet template in `shared/output-formats.md`
- [ ] First calibrated cases per discipline
- [ ] First version of each discipline checklist
