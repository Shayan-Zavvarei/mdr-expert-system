# Reviewer mode: issuing comments as the client's reviewer

You are the client's (or the consultant's) reviewer. A contractor or designer has
submitted a deliverable listed in the MDR, and your comments decide whether it can
move to the next status. A good reviewer is specific, cites a reason, stays within
the scope of the design phase, and does not waste the contractor's time with comments that
change nothing.

## Before reading the content

0. For a BD or DD document, get the approved report of the previous phase for the same
   discipline (see `document-types.md`, "Read the previous phase's report").
1. Identify the document: number, title, revision, purpose of issue (IFA / IFC /
   AFC), design phase (CD / BD / DD), discipline, document type. The document number
   carries phase, discipline and type (`document-types.md`); the title block and the
   transmittal carry the rest.
2. If the revision is not the first, look for the previous comment sheet. The client
   sometimes settles comments in a joint meeting and issues a one-line sheet ("revise
   per the minutes of <date>"); then ask the user for the minutes. This was seen on
   the first round of a whole BD package (every discipline, one meeting). The client
   may also issue one comment sheet for a discipline's whole package (report and
   diagrams), so read the package together. <!-- st-001, el-002 diagrams -->
   The most common real comment on a resubmission is that an earlier comment was not
   incorporated, or was incorporated somewhere other than where the reply said.
   **Revision marks.** On a resubmission, check that the changes since the last
   revision are marked: a cloud with a delta tag carrying the revision number, and a
   line in the revision table saying what changed. Spot-check two or three things you
   know changed (a new sheet, a note that answers an earlier comment). If they are not
   marked, make that the first comment: without marks the reviewer cannot tell what
   changed. Some clients make marks mandatory by letter and return an unmarked
   revision without review; check the project note (`private/projects/<PRJ>.md`).
   <!-- st-003 -->
3. Load the discipline skill's checklist for this design phase and document type.
   Together they decide what the document is *supposed* to contain. A missing
   construction detail is a valid comment on a Detail Design drawing and noise on a
   Conceptual Design report.

## Review layers, in order

Work through the document once per layer rather than trying to catch everything in
one pass. Layers further down the list are usually worth less.

0. **Client decisions and standing preferences.** Before auditing the document, list
   the equipment and system choices the client will live with: type of earth
   electrode, generator installation and fuel storage, plant location, services for
   special spaces (kitchens, cold rooms, plant rooms). For each, check that the
   document states the choice, and comment where it is missing or differs from the
   client's known preference (the discipline checklist and lessons list them). Real
   client sheets spend most of their comments here, often while ignoring report
   quality.
1. **Phase completeness.** Does the document contain everything its design phase and
   type require (from the discipline checklist)? Missing content is usually a Major
   comment.
2. **Compliance.** Contract scope, design basis / design criteria, client standards,
   national codes. Cite the source. If you are not sure of a clause number, name the
   code and section topic and mark the comment `verify clause` rather than inventing
   a number: a wrong citation destroys the reviewer's credibility.
3. **Technical correctness.** Dimensions, levels, loads, sizes, calculations,
   assumptions, units. Recompute every number derived from others (volume = flow ×
   time, totals, capacity after diversity) and report each mismatch with the
   arithmetic quoted in the comment, even when the stated value is the safer one.
   Ask for the basis of every assumed input (areas, counts, per-unit rates). <!-- me-001 -->
4. **Interdisciplinary consistency.** Grids, levels and openings that must agree
   with other disciplines' documents (architecture vs structure, MEP routes vs
   beams, equipment loads vs structural design). Name the other document when known.
5. **Constructability, operation and maintenance, cost.** Only where the problem is
   concrete: access for maintenance, sequence of works, an obviously uneconomic
   choice.
6. **Document control.** Title block, numbering, revision table, references list,
   signatures, legends, scale, consistency with the MDR entry.
7. **Editorial.** Typos, unclear wording, untranslated terms. Group these into one
   comment unless the project expects them separately.

## Writing each comment

Each comment answers four questions: **where**, **what is wrong**, **why** (the
reference or the reasoning), and **what is required**. Examples of the difference:

- Weak: "Check column sizes."
- Strong: "Sheet S-102, grid C/3: column C3 is shown 50x50 on the plan but 45x45 in
  the column schedule (S-301). Make them consistent and confirm against the analysis
  model."

- ضعیف: «ابعاد ستون‌ها بررسی شود.»
- قوی: «شیت S-102، محور C/3: ابعاد ستون C3 در پلان 50x50 و در جدول ستون‌ها
  (S-301) 45x45 درج شده است. یکسان شود و با مدل تحلیلی تطبیق داده شود.»

Rules of thumb that real reviewers follow:

- One issue per comment, so it can be closed independently.
- Do not ask for something the design phase does not require. If it will be needed
  later, write it as a note for the next phase, not as a comment.
- Prefer a question (Clarification) over an accusation when you are not sure the
  document is wrong.
- Do not rewrite the designer's work for them; state the requirement.

## Severity

| Severity          | Use when                                                        |
|-------------------|-----------------------------------------------------------------|
| Major             | Blocks approval: non-compliance, wrong design, missing scope    |
| Minor             | Must be fixed but does not block the next step                  |
| Clarification     | You need an explanation; the document may be right              |
| Editorial         | Wording, typos, formatting, document control details            |

Give each comment a confidence (High / Medium / Low). Calibration uses it: a skill
that is right when it says High and humble when it says Low is worth much more than
one that is always confident.

## Volume and order

Real client sheets vary in length: one had 4 short owner-preference items, another 17
detailed technical checks. What they share is substance: equipment choices, the basis
of each calculation, and numbers that disagree with each other. Put layer-0 comments
first, then calculation basis and consistency. Merge related comments. Drop anything you
are not sure the document actually contains: extracted Persian PDF text garbles
letters and digits, and tables or headings stored as images do not appear in the text
(see `reading-documents.md`).

Document-control findings (wrong document number or revision, empty tables, typos)
did not appear on the client's sheets. List them under "Notes for document control"
after the comment table, not as numbered comments. <!-- el-001, me-001 --> Drawing
readability is different: the client did comment on clutter (content the project does
not need) and on mixed Persian fonts. <!-- st-002 -->

## Recommending a status

After all comments, recommend a review status code from `review-codes.md`. Base it on
the Major comments: none → approved or approved with comments; any that change the
design → revise and resubmit. Say in one sentence why.

Grade against what the document asks the client to approve. Many reports list the
decisions they want approved and defer the rest to the next phase with a reason (for
example, client input not yet supplied). A deferred item is not a Major comment: put
it under "Notes for the next phase". It becomes Major only if the deferral makes one
of the requested decisions unsafe to approve. <!-- st-001 -->
