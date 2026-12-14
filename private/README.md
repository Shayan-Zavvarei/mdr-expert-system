# private/

Everything in here except this README is git-ignored: MDL exports, candidate lists
and files waiting to become cases. It never goes to GitHub.

```
private/
├── mdl/      MDL history exports (.xlsx) and the candidate lists made from them
└── inbox/    files downloaded from the correspondence system, one folder per round,
              before new-case turns them into cases/<id>/
```

Find candidate rounds in an MDL history export:

```bash
python3 scripts/mdl_history.py "private/mdl/<export>.xlsx" --out private/mdl/case-candidates.md
```

One inbox folder per round:

```
private/inbox/<DISC>-<NNNN>-r<rev>/
├── submission/   attachments of the transmittal that submitted the document
├── comments/     attachments of the comment transmittal (comment sheet / letter)
└── next/         attachments of the next transmittal: the revised document and the
                  reply to the comments, if there is one
```
