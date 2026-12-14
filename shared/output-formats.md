# Output formats

Default output is Markdown, saved to the case folder when there is one
(`cases/<id>/claude/review.md` or `reply.md`) and shown in chat otherwise. Export to
Word or Excel only when the user asks; use the docx / xlsx skills for the file and
the persian-writing skill for any Persian content (RTL layout, fonts, ZWNJ).

If the project has its own comment sheet template, match its columns and order
instead of these. Put a copy of it in `shared/` once known.

## Reviewer mode: comment sheet

```markdown
# Comment sheet: <document no.> Rev <rev>

| Field             | Value                          |
|-------------------|--------------------------------|
| Document title    |                                |
| Design phase      | CD / BD / DD                   |
| Discipline        |                                |
| Document type     |                                |
| Purpose of issue  | IFA / IFC / AFC                |
| Language          | fa / en                        |
| Recommended code  | <code from review-codes.md>    |
| Reason for code   | <one sentence>                 |

| No. | Location | Comment | Reference | Severity | Confidence |
|-----|----------|---------|-----------|----------|------------|
| 1   | S-102, grid C/3 | ... | Mabhas 9, §... (verify clause) | Major | High |

## Notes for the next phase
- (things that are not comments now but will matter later; optional)
```

Column meanings:
- **Location**: sheet, page, section, table or grid. Precise enough to find it in
  ten seconds.
- **Reference**: code, standard, contract clause, design basis section or other
  document. Leave empty rather than inventing one.
- **Severity**: Major / Minor / Clarification / Editorial (see reviewer-mode.md).
- **Confidence**: High / Medium / Low.

## Responder mode: reply sheet

```markdown
# Reply sheet: <document no.> Rev <rev>

| No. | Client comment (short) | Category | Reply | Affected location |
|-----|------------------------|----------|-------|-------------------|
| 1   | ...                    | Accepted | ...   | S-301, Rev 2      |

## Documents to revise
- ...

## Open items for the client
- ...
```

Keep the client's comment numbering exactly as in their sheet, so each reply can be
matched to its comment without guessing.

## Machine-readable copy

Calibration compares Claude's output with the real sheet item by item. When saving
to a case folder, also save the table as `review.json` / `reply.json`:

```json
{
  "document": {"no": "", "rev": "", "design_phase": "", "discipline": "", "doc_type": "", "poi": "", "language": "fa"},
  "recommended_code": "",
  "items": [
    {"no": 1, "location": "", "text": "", "reference": "", "severity": "Major", "confidence": "High"}
  ]
}
```

For replies, each item has `no`, `comment`, `category`, `reply`, `location`.
