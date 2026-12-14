---
name: new-phase
description: >-
  Add MDR phases to phases.yaml (from screenshots or descriptions of the user's real
  MDRs) and generate a specialist skill for each phase. Use when the user shares MDR
  phase information or asks to add, rename or set up a phase («فازها رو اضافه کن»،
  «این عکس‌های MDR رو ببین و فازها رو در بیار»).
argument-hint: "[phase id | screenshots]"
allowed-tools: Bash(python3 ${CLAUDE_PLUGIN_ROOT}/scripts/new_phase.py *)
---

# Add phases and generate phase skills

Plugin root: `${CLAUDE_PLUGIN_ROOT}`. Arguments: `$ARGUMENTS`

1. Read `phases.yaml` for the field meanings and the phases already there.
2. From the user's screenshots or description, draft one entry per phase. Take names,
   codes and order from the real MDRs, in both languages. Where the source does not
   say something (purpose, out of scope), leave a clear `TODO` rather than inventing
   it from general EPC knowledge: the user's company may draw the phase lines
   differently. Also note any discipline codes, document type codes or review status
   codes visible in the screenshots, and propose updates to `shared/disciplines.md`
   and `shared/review-codes.md`.
3. Show the drafted entries to the user and apply their corrections before writing.
4. Write them to `phases.yaml`, then run:

   ```bash
   python3 ${CLAUDE_PLUGIN_ROOT}/scripts/new_phase.py --all
   python3 ${CLAUDE_PLUGIN_ROOT}/scripts/new_phase.py --list
   ```

5. Tell the user which phase skills were created and that their checklists start
   empty: they fill up through calibration, or the user can describe what each phase
   must contain per discipline and you can write the first version of the checklists.
