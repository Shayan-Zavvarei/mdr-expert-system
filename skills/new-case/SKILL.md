---
name: new-case
description: >-
  Create a calibration case from a submitted MDR document and its real comment and
  reply sheets, so the skills can later be scored against reality. Use when the user
  wants to add a document with its real comments for training or calibration
  («یه کیس جدید بساز»، «این مدرک و کامنت‌هاش رو اضافه کن برای آموزش»).
argument-hint: "<discipline> [submission file] [comment sheet] [reply sheet]"
allowed-tools: Bash(python3 ${CLAUDE_PLUGIN_ROOT}/scripts/new_case.py *)
---

# Create a calibration case

Plugin root: `${CLAUDE_PLUGIN_ROOT}`. Arguments: `$ARGUMENTS`

If the user has an MDL history export and wants to know which rounds to use, run
`python3 ${CLAUDE_PLUGIN_ROOT}/scripts/mdl_history.py "<export>.xlsx" --out
private/mdl/case-candidates.md` and help them choose: prefer COM / REJ rounds, spread
across different documents, plus a few APP rounds to test over-commenting.

Files usually wait in `private/inbox/<document number>/<transmittal number>/`, one
subfolder per row of the document's history. Use the MDL history to pair them into
rounds: the designer's transmittal → `--submission`, the reviewer's comment
transmittal after it → `--comments`, the designer's next transmittal → `--replies`.
Tell the two apart by the sender in the number and by the MDL, never by opening the
comment files.

1. Work out from the arguments and the user's message: the discipline (id, code or
   alias from `disciplines.yaml`), design phase, document type, POI, revision,
   project, and which
   file is the submission, which is the client's comment sheet, which is the
   contractor's reply sheet. If a file's role is unclear, ask: do not open the comment
   or reply files to find out, because that would break the blind rule for this case.
   Judge from the file names only.
2. Run:

   ```bash
   python3 ${CLAUDE_PLUGIN_ROOT}/scripts/new_case.py --discipline <CODE> \
     --design-phase <CD|BD|DD> --doc-type <TYPE> --poi <IFA|IFC> --rev <NN> \
     --project "<name>" --submission <file> --comments <file> --replies <file>
   ```

   Add `--move` when the files come from `private/inbox/`: disk space is tight, so files
   are moved, never duplicated. Remove inbox folders left empty afterwards.
   `--holdout auto` (the default) makes every fifth case of a discipline a holdout case.
3. Tell the user the case id, whether it is a holdout, and the next step: open a
   **new session** and run the review (and/or reply) skill on the case id, then
   calibrate it.

The `cases/` folder is git-ignored: real documents never leave this machine. Say this
if the user asks about pushing the repo.
