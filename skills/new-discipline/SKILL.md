---
name: new-discipline
description: >-
  Add or change a discipline in disciplines.yaml and generate its specialist skill
  (scope, governing codes, checklist, comment and reply patterns, lessons). Use when
  the user wants a new discipline or sub-discipline, renames one, or wants to write
  the first version of a discipline's checklist («یه دیسیپلین جدید اضافه کن»،
  «چک‌لیست سازه رو بنویس»).
argument-hint: "[discipline id | code]"
allowed-tools: Bash(python3 ${CLAUDE_PLUGIN_ROOT}/scripts/new_discipline.py *)
---

# Add a discipline and generate its skill

Plugin root: `${CLAUDE_PLUGIN_ROOT}`. Arguments: `$ARGUMENTS`

1. Read `disciplines.yaml` for the field meanings and the disciplines already there.
   Ids must not clash with the core skills (review, reply, calibrate, new-case,
   new-discipline, score).
2. Draft the entry with the user: names and code as the company writes them, scope,
   governing references. Where the user's material does not say something, leave a
   `TODO` rather than inventing it. Show the draft and apply their corrections.
3. Write it to `disciplines.yaml`, then run:

   ```bash
   python3 ${CLAUDE_PLUGIN_ROOT}/scripts/new_discipline.py --all
   python3 ${CLAUDE_PLUGIN_ROOT}/scripts/new_discipline.py --list
   ```

4. The generated `references/checklist.md` starts nearly empty. It fills up through
   calibration. If the user wants a first version now, write it from what they tell
   you about how their company reviews this discipline, and mark anything taken from
   general knowledge rather than from them with `<!-- general -->` so calibration can
   confirm or remove it later.

To change an existing discipline's scope or references, edit `skills/<id>/SKILL.md`
and `disciplines.yaml` directly; the script never overwrites an existing skill.
