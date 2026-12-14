# Reading the documents

Scripts below are in `scripts/` under the plugin root.

## PDF

- Read the PDF directly, in page ranges for long files. Drawings carry most of their
  content as graphics, so look at the pages, not only the extracted text.
- If page images are not available (no poppler on the machine), render drawing pages
  yourself with `python3 scripts/pdf_render.py`:
  - `info FILE.pdf` lists the sheets and their sizes.
  - `render FILE.pdf PAGE OUT.png --width 2000 --crop x0,y0,x1,y1` draws a sheet or a
    part of it (fractions of the sheet, origin top-left), about 3 s per A1 sheet.
    Start with the title strip of every sheet (e.g. `--crop 0.905,0.765,1,0.81`) to
    list the sheets, then render schedules and the plans that matter, cropping into
    tables and congested areas.
  - `words FILE.pdf PAGE` lists real text with positions (usually only the title
    block; CAD text is often drawn as outlines and shows only in the render).
  <!-- me-002 -->
- Persian PDFs often extract as broken text (reversed or disconnected letters,
  wrong characters). Scanned PDFs have no text layer at all. In both cases read the
  pages as images and say that you did.
- Reviewer markup lives in annotations: `python3 scripts/extract.py comments FILE.pdf`.
  Clouds, arrows and hand-drawn marks have no text; look at the page to read them.

## AutoCAD drawings (.dwg)

Drawings are often transmitted as DWG. They cannot be read directly. In order of
preference:

1. A PDF plot of the same revision. It is usually in the same transmittal; if not, ask
   the user for one, since a plot shows exactly what the designer issued.
2. Convert with LibreDWG (`~/.local/bin/dwg2dxf`), then read it with
   `python3 scripts/dxf_tool.py summary|text|frames|render`. This is a fallback only.
   On the first real case, an AutoCAD 2013 (AC1027) drawing, LibreDWG lost the whole
   model space. Its Persian notes were in a legacy Farsi font encoding, so they came
   out as Latin gibberish. Check `summary` for an empty model space before trusting
   a conversion.

Say in the output which source was used. When only a DWG exists, ask the user for a
PDF plot of all its layouts.

## Excel (.xls, old binary format)

`xlrd` is not installed. Read the cells with `python3 scripts/xls_read.py FILE.xls`
(`--sheet N` for one sheet). It prints `Sheet!A1 = value` for text, numbers and the
cached results of formulas. For .xlsx, use openpyxl. <!-- st-004 -->

## Analysis models (ETABS .EDB, SAFE .FDB)

These are compressed binary files and cannot be read here. The only readable part is a
tiny thumbnail. Say so in the review's "limitation" line. Then ask for the outputs the
checklist names, or for the text exports (ETABS .e2k, SAFE .f2k) of the same model. <!-- st-004 -->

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

## Persian PDF text is not proof

Text that pypdf extracts from a Persian PDF can swap letters (e.g. ن read as ق),
reverse multi-digit numbers and reorder words. Before writing a typo or a wrong-number
comment from extracted text, check the same passage in the Word original or a page
image. If neither is available, leave the comment out. <!-- el-001 -->

## Content stored as images

Word and PDF reports often hold tables, climate data and the table of contents as
pictures or fields, so text extraction shows an empty heading. Before calling a table
"missing", check whether the file has images at that point (`word/media/` in a .docx,
or a picture on the PDF page). If you cannot see it, ask; do not comment. <!-- me-001 -->
