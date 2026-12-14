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
| CD   | Conceptual Design   | طراحی مفهومی      | The concept and main options per discipline; feasibility                   | One concept report (RP) per discipline     |
| BD   | Basic Design        | طراحی پایه        | Main systems and dimensions, design criteria, preliminary sizing           | Basic design report (RP), schematic diagrams (DIA), preliminary model/drawings (DWG) |
| DD   | Detail Design       | طراحی تفصیلی      | Everything needed to build, coordinated between disciplines                | Plans, elevations, sections, details (DWG), calculation notes (CAL), schedules, MTO, final model |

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
| AFD  | Approved for Design (meaning to be confirmed) | An approved concept that the next phase builds on |
| IFC  | Issued for Construction          | Everything needed to build, coordinated with other disciplines |
| AFC  | Approved for Construction        | Final, approved issue; normally no further comments            |

The revision number (00, 01, 02 ...) counts submissions. A document at Rev 02 or higher
has a comment history: read the previous comment sheets and check that every earlier
comment was closed.
