# Calibration rubric

How to compare Claude's blind output with the real comment sheet or reply sheet,
item by item, so that scores mean the same thing from one case to the next.

## Reviewer mode: matching comments

Go through the **real** comments one by one and find the best match among Claude's:

| Label        | When                                                                              |
|--------------|-----------------------------------------------------------------------------------|
| matched      | Same issue at the same (or obviously equivalent) location. Wording may differ.     |
| partial      | Same location or topic, but Claude's comment is weaker, vaguer or half the issue.  |
| missed       | Claude has nothing for it.                                                        |

For every **missed** or **partial** real comment, also give a reason. The reasons
decide what to change in the skills:

| Reason          | Meaning                                                                | Goes to            |
|-----------------|------------------------------------------------------------------------|--------------------|
| checklist-gap   | A check that belongs in the discipline checklist was not there               | checklist          |
| knowledge-gap   | A code requirement or technical rule Claude did not apply               | checklist / lesson |
| house-practice  | How the reviewing company always reviews: its standards and preferences, beyond the codes | checklist / lessons.md |
| missed-in-doc   | The information was in the document; Claude read past it                | review procedure   |
| project-specific| Depends on this project's design basis, contract or client requirements | `private/projects/<PRJ>.md`; counts as not-inferable unless that file already said it |
| not-inferable   | Needs information Claude did not have (other documents, site visits, meetings, earlier correspondence) | nothing; excluded from the second recall |

Then go through **Claude's** comments that matched nothing:

| Label        | When                                                                    |
|--------------|-------------------------------------------------------------------------|
| valid-extra  | A correct, useful comment the real reviewer did not make                |
| invalid      | Wrong, beyond the design phase, unsupported, or a fabricated reference       |
| trivial      | Correct but not worth a reviewer's time                                 |

Claude only *proposes* valid-extra / invalid / trivial. The user decides, because the
real reviewer missing something is common and Claude is biased toward judging its
own comments valid. Ask the user to confirm these labels before scoring.

### Reviewer metrics

- **recall** = (matched + 0.5 × partial) / real comments
- **recall_inferable** = same, with not-inferable comments removed from the denominator
- **precision** = (matched + partial + valid-extra) / Claude comments
- **major_recall** = recall computed over real Major comments only (if the real sheet
  marks severity, otherwise skip)
- **code_match** = 1 if the recommended status code equals the real one, else 0

recall_inferable is the number to watch: it is what the skills can actually learn.

## Responder mode: comparing replies

For each client comment, compare Claude's reply with the real one:

| Field             | Values                                                                 |
|-------------------|------------------------------------------------------------------------|
| decision_match    | yes / no: same category (accepted / not accepted / clarified / …)      |
| substance         | same / better / worse / different: the technical content of the reply  |
| specificity       | 1–3: did the reply say exactly what changes and where?                  |

A real reply is not automatically the best possible reply. If Claude's is better
(more specific, technically sounder), mark `better` and say why; the user confirms.

### Responder metrics

- **decision_agreement** = decision_match yes / comments
- **substance_ok** = (same + better) / comments
- **mean_specificity** of Claude's replies

## Recording the scores

Append one row per case to `eval/scores.csv` with `scripts/score.py add`. The row
holds only numbers and ids, never document content, so the file can be committed.
