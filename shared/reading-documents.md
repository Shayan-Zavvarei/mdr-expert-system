# Reading the documents

Scripts below are in `scripts/` under the plugin root.

## PDF

- Read the PDF directly, in page ranges for long files. Drawings carry most of their
  content as graphics, so look at the pages, not only the extracted text.
- Persian PDFs often extract as broken text (reversed or disconnected letters,
  wrong characters). Scanned PDFs have no text layer at all. In both cases read the
  pages as images and say that you did.
- Reviewer markup lives in annotations: `python3 scripts/extract.py comments FILE.pdf`.
  Clouds, arrows and hand-drawn marks have no text; look at the page to read them.

## Word (.docx)

- Body text with tables in order: `python3 scripts/extract.py text FILE.docx`.
- Comments, with the text they are anchored to, and tracked changes:
  `python3 scripts/extract.py comments FILE.docx`.
- Old `.doc` files must be converted to `.docx` first (for example with LibreOffice:
  `soffice --headless --convert-to docx FILE.doc`). If that is not possible, ask the
  user for a `.docx` or PDF copy.
- If the docx skill is available, use it for anything the script does not cover
  (images inside the document, complex layouts).

## Where comments and replies are

In this company's flow the reviewer's comments arrive as the attachments of a comment
transmittal, and the designer's replies arrive with the **next** revision, in the
following transmittal from the designer (see `document-types.md`). A reply may be a
separate reply sheet, a column added to the comment sheet, or a letter.

## Comment sheets

A comment sheet (CRS) usually comes as a table in Word or Excel, sometimes as a
marked-up PDF. Wherever it comes from, turn it into one list with, per comment: the
number exactly as on the sheet, the location, the text, the severity or code if
given, and the reviewer's name or discipline if given. Keep the original wording;
do not summarize the client's comments.

## Large documents

Work section by section (or sheet by sheet) and keep running notes, rather than
reading everything first and commenting from memory. Note the page or sheet of every
finding as you go: the location column is the part reviewers check first.
