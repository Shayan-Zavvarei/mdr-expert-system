---
name: calibrate
description: >-
  Compare Claude's blind review or reply for a calibration case with the real comment
  sheet or reply sheet, score it, and propose lessons that improve the discipline skills.
  Run it only when the user asks to calibrate, compare or score a case
  («مقایسه کن»، «کالیبره کن»، «با جواب واقعی مقایسه کن»).
argument-hint: "<case id> [reviewer|responder]"
disable-model-invocation: true
---

# Calibrate a case against the real sheet

Plugin root: `${CLAUDE_PLUGIN_ROOT}`. Cases are in `cases/` of the current working
directory. Arguments: `$ARGUMENTS`

The aim is to make the discipline skills better on documents they have **not** seen. Every
step below protects that aim: the blind check makes the score honest, the user's
confirmation keeps Claude from grading itself generously, and the generalization test
keeps lessons from memorizing one case.

## 0. Check where lessons will be written

Lessons are edits to the plugin's own files. Run `git -C ${CLAUDE_PLUGIN_ROOT} status`.
If the plugin root is not a git working copy (for example an installed copy in the
plugin cache), stop: tell the user to run Claude from the repo folder with
`claude --plugin-dir .`, otherwise their lessons would be lost on the next update.

## 1. Check the blind output exists

Mode: from the arguments, otherwise whichever of `claude/review.json` (reviewer) and
`claude/reply.json` (responder) exists; if both, ask. If the needed file is missing,
stop and tell the user to run the review or reply skill on the case first, **in a
fresh session**. Never write the blind output now: after this step you will have seen
the answers.

## 2. Read the real sheet

Reviewer mode: `actual/comments/`. Responder mode: `actual/replies/` (the client's
comments are already in `actual/comments/`). Follow
`shared/reading-documents.md`. Save the normalized list as
`cases/<id>/actual/normalized.json` (same item fields as `shared/output-formats.md`)
and show the user the count, so they can say if something was missed in extraction.

## 3. Compare

Read `references/rubric.md` and label every item. Write `cases/<id>/calibration.md`:

1. A table: real item → Claude item → label → reason (for missed / partial).
2. Claude's unmatched items with the label you *propose* (valid-extra / invalid /
   trivial).
3. The metrics.
4. Three to five sentences on the pattern: what kind of thing this skill misses and
   what kind of thing it over-reports.

## 4. Ask the user to confirm

Before scoring, show the user the labels that need human judgment: proposed
valid-extra / invalid / trivial, not-inferable reasons, and responder `better`
claims. Apply their corrections. Then write `cases/<id>/calibration.json` (format in
the docstring of `scripts/score.py`). Add `"skill_version"`, copied from the matching
`runs` entry in `case.yaml`: the score belongs to the version that wrote the review,
not to the version you are running now. Then run:

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/scripts/score.py add cases/<id>/calibration.json
```

## 5. Propose lessons (skip for holdout cases)

If `case.yaml` says `holdout: true`, stop after scoring and say why: holdout cases
measure progress and must not teach the skills.

Otherwise read `references/lesson-writing.md`, then propose lessons from the missed,
partial and invalid items. For each: the target file, the exact line to add or change,
and the case id. Search the target first, so you raise the "Seen" count of an
existing lesson instead of adding a duplicate. If the discipline has no skill yet,
propose adding it to `disciplines.yaml` and generating it with the new-discipline
skill.

Also look at the open assumptions in `shared/` (marked "to be confirmed", e.g. the
meaning of POI `AFD` or status `COM`). If this case's real documents settle one,
propose the correction with the case id as evidence.

Show all proposals together and apply only the ones the user approves. Afterwards,
list the changed files and suggest a commit message. Do not commit unless asked.

## 6. Free the disk space

Disk space is tight. Once the score is recorded and the lessons are applied (or
declined), delete the case's source documents: everything under `submission/` and
`actual/` except `actual/normalized.json`. Keep `case.yaml`, `claude/`,
`calibration.md` and `calibration.json`, which are small and are the case's record.
Tell the user in one line what was deleted.

## 7. Remind about the next run

Re-reviewing this same case now would not be blind. To check that the lessons helped,
review a **different** case of the same discipline in a new session.
