# Lessons: Structure (سازه)

Lessons from calibration against real comment and reply sheets. Format and rules:
`skills/calibrate/references/lesson-writing.md` under the plugin root.

Approved lessons outrank general knowledge. Proposed lessons are hints: use them,
but do not let them override what the document plainly shows.

## Approved

(none yet)

## Proposed

### L-ST-001: In a BD structural report, approve the decisions requested; note the deferrals
- Applies to: BD / RP
- Rule: Check the decisions the report asks the client to approve (system, column grid, levels, framing pattern). Items it defers with a reason, such as the foundation awaiting a soil report or the final member and connection checks, go to "Notes for the next phase", not to Major comments.
- Why: The client approved such a report with no comments, although the ductility class, load table and column checks were still open.
- Evidence: st-001 · Seen: 1 time · Status: proposed

### L-ST-002: Check DD drawings against what was already agreed
- Applies to: DD / DWG
- Rule: Before reviewing details, list the decisions of the approved previous-phase report and the project letters (connection type, fabrication approach, system). Check that the drawings follow each one.
- Why: The client's main DD comment was that the drawings used welded details, although bolted site connections had been agreed and were written in the BD report.
- Evidence: st-002 · Seen: 1 time · Status: proposed

### L-ST-003: Ask the reason for unusual geometry, and remove what is not needed
- Applies to: DD / DWG
- Rule: Look for rotated columns, extended columns and odd pedestals, and ask for the reason. Ask to delete content that the site does not need (e.g. shoring with no neighbours).
- Why: Two client comments asked "why is this here?", and one asked to simplify the drawings.
- Evidence: st-002 · Seen: 1 time · Status: proposed


### L-ST-004: Check revision marks before reviewing a resubmission
- Applies to: all phases / DWG, CAL (any revision after the first)
- Rule: Spot-check that the changes since the last revision are clouded and tagged with the revision number, and that the revision table says what changed. If they are not, make "apply revision marks" the first comment. Whether the client also returns the document unreviewed is project practice: see the project note.
- Why: A client returned a resubmitted DD drawing set unreviewed for this alone. In the sheets examined, only one change was clouded, and the revision table had no description column.
- Evidence: st-003 (not scored: the letter answered an earlier copy of the same revision) · Seen: 1 time · Status: proposed

### L-ST-005: Review a model the way the client does: by its outputs
- Applies to: DD / DWG (model files), CAL
- Rule: When ETABS/SAFE files are the deliverable, the client opens them and checks foundation and model outputs (soil pressure under service combinations against the geotechnical allowable, punching, design strips, minimum reinforcement, nonlinear foundation analysis), and compares members with the drawings. If the files cannot be opened, ask for those outputs one by one rather than only for "a report".
- Why: All 8 real comments on a model submission came from the opened model and the drawings. Claude, unable to open the files, matched one of them only partly.
- Evidence: st-004 · Seen: 1 time · Status: proposed
