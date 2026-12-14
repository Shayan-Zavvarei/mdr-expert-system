# private/

Everything in here except this README is git-ignored: MDL exports, candidate lists
and files waiting to become cases. It never goes to GitHub.

```
private/
├── mdl/      MDL history exports (.xlsx) and the candidate lists made from them
├── projects/ one note per project code (<PRJ>.md): design basis, client requirements,
│             anything true for that project only. Read by review and reply.
└── inbox/    files downloaded from the correspondence system, one folder per round,
              before new-case turns them into cases/<id>/
```

Find candidate rounds in an MDL history export:

```bash
python3 scripts/mdl_history.py "private/mdl/<export>.xlsx" --out private/mdl/case-candidates.md
```

One inbox folder per document, one subfolder per row of its history (the transmittal
or comment number, exactly as the correspondence system shows it):

```
private/inbox/<document number>/
├── T-DES-CLI-PRJ-010/   submission: the document revision (from the designer)
├── T-CLI-DES-PRJ-021/   comments: the reviewer's comment transmittal
└── T-DES-CLI-PRJ-038/   next revision, usually with the replies
```

Which subfolder is a submission and which is a comment follows from the sender in the
number and from the MDL history, so cases can be built without opening the comments.
