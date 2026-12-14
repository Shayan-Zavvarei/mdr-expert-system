# Document numbers, design phases, types and purposes of issue

Taken from the company's real MDRs. Company and project codes are deliberately left
generic here, because this file is committed.

## Document number

```
<ORG>-<PRJ>-<PHASE>-<DISC>-<TYPE>-<NNNN>
e.g.  XXX-YY-DD-ST-DWG-1004
```

| Field   | Meaning                                                                 |
|---------|-------------------------------------------------------------------------|
| ORG     | Originator company code                                                 |
| PRJ     | Project code                                                            |
| PHASE   | Design phase: `CD`, `BD`, `DD` (below)                                   |
| DISC    | Discipline: `AR`, `ST`, `ME`, `EL` (see `disciplines.yaml`)              |
| TYPE    | Document type (below)                                                    |
| NNNN    | Serial number                                                           |

Read the phase, discipline and type from the number first; the title block confirms them.

## How a review round travels

Transmittals are numbered `T-<FROM>-<TO>-<PRJ>-<NNN>`, and each review round is two of them:

1. The **originator** (the designer) sends a revision of the document in a transmittal
   with a POI (IFC, IFA, AFD, AFC ...).
2. The **reviewer** sends back a comment transmittal with a status (APP, COM, REJ,
   Stamped as AFC) and the comments as attachments.
3. The originator's next transmittal carries the revised document and, usually, the
   replies to the previous comments.

The MDL history export lists these events per document in order;
`scripts/mdl_history.py` turns it into a list of rounds.

## Design phases

The same document type is reviewed very differently in each phase: a missing
construction detail is a Major comment in DD and noise in CD.

| Code | Phase (en)          | فاز (fa)          | What the phase must settle                                                 | Typical documents                          |
|------|---------------------|-------------------|----------------------------------------------------------------------------|--------------------------------------------|
| CD   | Conceptual Design   | طراحی مفهومی (فاز صفر) | The concept and main options per discipline; feasibility                   | One concept report (RP) per discipline     |
| BD   | Basic Design        | طراحی پایه (فاز یک) | Main systems and dimensions, design criteria, preliminary sizing           | Basic design report (RP), schematic diagrams (DIA), preliminary model/drawings (DWG) |
| DD   | Detail Design       | طراحی تفصیلی (فاز دو) | Everything needed to build, coordinated between disciplines                | Plans, elevations, sections, details (DWG), calculation notes (CAL), schedules, MTO, final model |

Comments that belong to a later phase go under "Notes for the next phase" in the
comment sheet, not in the comments table.

## Document types

| Code | Type (en)                                | نوع مدرک (fa)                         |
|------|------------------------------------------|---------------------------------------|
| DWG  | Drawing, also used for models (Revit/structural model) | نقشه، مدل                  |
| DIA  | Diagram (schematic, riser, single-line)  | دیاگرام / نقشه‌ی شماتیک                |
| RP   | Report (design report, concept report)   | گزارش                                 |
| CAL  | Calculation note                         | دفترچه‌ی محاسبات                      |
| MTO  | Material take-off / materials list       | لیست مصالح / متره                     |

Add new codes here as they appear in real document numbers.

## Purpose of issue (POI)

| Code | Meaning                          | What the reviewer may expect                                  |
|------|----------------------------------|---------------------------------------------------------------|
| IFA  | Issued for Approval              | A complete design for its phase; open points must be listed    |
| AFD  | Approved for Design (probable; to be confirmed) | An approved concept that the next phase builds on |
| IFC  | Issued for Construction          | Everything needed to build, coordinated with other disciplines |
| AFC  | Approved for Construction        | Final, approved issue; normally no further comments            |

The revision number (00, 01, 02 ...) counts submissions. A document at Rev 02 or higher
has a comment history: read the previous comment sheets and check that every earlier
comment was closed.

## Persian phase names

Iranian practice names the design phases فاز صفر (CD), فاز یک (BD) and فاز دو (DD).
A Basic Design report that says details "will be given in phase two" is deferring to
Detail Design, which is normal; one that calls itself a phase-zero report is
mislabelled. Do not mistake «فاز یک» in a BD document for a later phase.

## Comment sheets are MDR documents

The client's comment sheet has its own number, with discipline `PM` and type `CS`
(e.g. `XXX-YY-BD-PM-CS-NNNN`). Its revision follows the reviewed document's round.

## Re-issue after approval

After APP, the designer re-issues the document at the next revision with POI `AFD`
(after a CD review) or `AFC` (after BD/DD), and the client stamps it. The technical
content stays the same. The cover and title block are replaced with the client's
template, and the document number is corrected. This is why number and title-block
errors are not raised as comments. <!-- el-002 -->

## Read the previous phase's report

The client reviews a phase report against the approved report of the phase before it.
Ask the user for that report (for a BD report, the approved CD report of the same
discipline) and check two things:
- Decisions and values the earlier report set (design conditions, pressure regimes,
  system choices) are carried forward. One that was dropped is a comment.
- The report is not just the earlier report under a new number. Content that did not
  move forward is a phase-completeness comment.
<!-- el-001, el-002, me-001 -->
