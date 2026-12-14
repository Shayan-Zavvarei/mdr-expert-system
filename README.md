# mdr-review

A Claude Code plugin with skills that work on the deliverables listed in the
**Master Document Register (MDR)** of building and EPC projects, from both sides:

- **review**: acts as the client's reviewer and writes a comment sheet for a submitted
  document.
- **reply**: acts as the contractor and answers the client's comments.

Both skills work in Persian and English. The plugin also contains the tools to make
them better over time: each review is compared with the **real** comment sheet for
the same document, and the differences become lessons in a specialist skill per MDR
phase.

## How the skills improve

Claude's model does not change. What improves is the knowledge in this repo: the
phase checklists, the comment and reply patterns, and the lessons. The loop:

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
phases.yaml              the MDR phases: the registry phase skills are built from
skills/
  review/                reviewer mode (comments on a document)
  reply/                 responder mode (answers to comments)
  calibrate/             compare with real sheets, score, propose lessons
  new-case/              create a calibration case
  new-phase/             add phases and generate their skills
  score/                 progress report
  phase-<id>/            one specialist knowledge skill per phase (generated)
shared/                  procedure and knowledge common to every phase
templates/phase-skill/   template a phase skill is generated from
scripts/                 extraction, case and phase scaffolding, scoring
eval/scores.csv          scores, numbers only
cases/                   real documents: local only, git-ignored
```

## Setup

Requirements: Claude Code, Python 3.10+, `pip install pyyaml pypdf`.

Working on the skills (calibration writes into this repo, so work from here):

```bash
cd design-review
claude --plugin-dir .
```

Skills are then available as `/mdr-review:review`, `/mdr-review:reply`,
`/mdr-review:calibrate`, `/mdr-review:new-case`, `/mdr-review:new-phase` and
`/mdr-review:score`. `review` and `reply` also start on their own when you hand Claude
a document and ask for comments or replies.

Using the skills from other projects, without editing them:

```
/plugin marketplace add <github-owner>/<repo>
/plugin install mdr-review@mdr-tools
```

## Typical session

```
/mdr-review:new-case <phase-id> STR  ~/docs/S-102_rev1.pdf  ~/docs/CRS_S-102.docx  ~/docs/reply_S-102.docx
# → created cases/<phase-id>-str-001

# new session
/mdr-review:review <phase-id>-str-001

# then
/mdr-review:calibrate <phase-id>-str-001
/mdr-review:score
```

## Confidentiality

Project documents and comment sheets are confidential. `cases/` is git-ignored and
must stay that way. Lessons are committed, so the calibrate skill writes them without
project names, client names, people's names, real document numbers or identifying
values.

## Status

- [x] Plugin skeleton, review / reply / calibrate procedure, scoring
- [ ] Real MDR phases in `phases.yaml` and their generated phase skills
- [ ] Real review status codes and discipline codes in `shared/`
- [ ] The company's comment sheet template in `shared/output-formats.md`
- [ ] First calibrated cases per discipline
