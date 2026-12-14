---
name: phase-{{id}}
description: >-
  Specialist knowledge for the "{{name_en}}" ({{name_fa}}{{aliases_clause}}) phase of MDR deliverables
  on building projects: what each discipline must deliver at this phase, review
  checklists per discipline, how real reviewers comment and how real contractors reply
  in this phase, and lessons learned from real comment sheets. Use it whenever a
  document in this phase is being reviewed, commented on, or answered (بررسی مدرک،
  کامنت‌گذاری و پاسخ به کامنت‌ها در {{name_fa}}), together with the mdr-review review
  or reply skill.
---

# Phase: {{name_en}} ({{name_fa}})

**Purpose of the phase:** {{purpose}}

**Issue purposes in this phase:** {{issue_purposes}}

**Typical documents:** {{typical_documents}}

**Out of scope for this phase:** {{out_of_scope}}

The scope above decides what a reviewer may ask for. A comment that asks for
something out of scope here is noise, however correct it is technically; if it will
matter later, put it under "Notes for the next phase" instead.

## How to use this knowledge

This skill holds knowledge only. The procedure lives in the `review` skill (issuing
comments) and the `reply` skill (answering comments). When one of them is running
for a document in this phase, read:

1. `references/checklists/<discipline-code>.md` for the document's discipline.
   If it does not exist yet, work from the shared procedure and the references in
   `${CLAUDE_PLUGIN_ROOT}/shared/disciplines.md`, and say that this discipline has no
   checklist for this phase yet.
2. `references/comment-patterns.md` (reviewer mode) or
   `references/reply-patterns.md` (responder mode), to match how real people write
   in this phase.
3. `references/lessons.md`, the approved lessons from calibration. They come from
   real comment sheets and outrank general knowledge when they conflict.

## Files

```
references/
├── checklists/
│   ├── _template.md        copy this to start a new discipline checklist
│   └── <CODE>.md            one per discipline, e.g. STR.md, ARC.md
├── comment-patterns.md      real comment types and phrasing for this phase
├── reply-patterns.md        real reply types and phrasing for this phase
└── lessons.md               lessons from calibration (proposed and approved)
```
