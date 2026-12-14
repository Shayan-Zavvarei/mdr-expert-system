---
name: new-case
description: >-
  Create a calibration case from a submitted MDR document and its real comment and
  reply sheets, so the skills can later be scored against reality. Use when the user
  wants to add a document with its real comments for training or calibration
  («یه کیس جدید بساز»، «این مدرک و کامنت‌هاش رو اضافه کن برای آموزش»).
argument-hint: "<phase> <discipline> [submission file] [comment sheet] [reply sheet]"
allowed-tools: Bash(python3 ${CLAUDE_PLUGIN_ROOT}/scripts/new_case.py *)
---

# Create a calibration case

Plugin root: `${CLAUDE_PLUGIN_ROOT}`. Arguments: `$ARGUMENTS`

1. Work out from the arguments and the user's message: phase id (must be in
   `phases.yaml`), discipline code (`shared/disciplines.md`), document type, and which
   file is the submission, which is the client's comment sheet, which is the
   contractor's reply sheet. If a file's role is unclear, ask: do not open the comment
   or reply files to find out, because that would break the blind rule for this case.
   Judge from the file names only.
2. Run:

   ```bash
   python3 ${CLAUDE_PLUGIN_ROOT}/scripts/new_case.py --phase <id> --discipline <CODE> \
     --doc-type <TYPE> --submission <file> --comments <file> --replies <file>
   ```

   `--holdout auto` (the default) makes every fifth case of a phase a holdout case.
3. Tell the user the case id, whether it is a holdout, and the next step: open a
   **new session** and run the review (and/or reply) skill on the case id, then
   calibrate it.

The `cases/` folder is git-ignored: real documents never leave this machine. Say this
if the user asks about pushing the repo.
