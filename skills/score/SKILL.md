---
name: score
description: >-
  Report how well the MDR review and reply skills match real comment sheets, by
  discipline, design phase, document type or purpose of issue, with holdout and training cases separated and
  the trend across skill versions. Use when the user asks how the skills are doing
  («امتیازها رو نشون بده»، «پیشرفت اسکیل‌ها چطوره؟»).
argument-hint: "[discipline|design_phase|doc_type|poi]"
allowed-tools: Bash(python3 ${CLAUDE_PLUGIN_ROOT}/scripts/score.py *)
---

# Score report

Run, with the grouping from the arguments (default `discipline`):

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/scripts/score.py report --by <discipline|design_phase|doc_type|poi>
```

Arguments: `$ARGUMENTS`

Show the tables, then a short reading in the user's language:

- Lead with the **holdout** numbers. They are the honest measure; training-case
  numbers rise just from lessons written on those same cases.
- `recall_inferable` is the main reviewer metric; `precision` shows over-commenting.
- Point out groups with too few cases to trust (fewer than about five), and the
  discipline, phase or document type that would gain most from more cases.
