# Language rules (Persian / English)

The documents, the comment sheets and the replies on these projects come in Persian,
English or a mix. Every skill in this plugin works in both.

## Which language to write in

1. If the user asks for a language, use it.
2. Reviewer mode: write comments in the language of the submitted document. If the
   project's comment sheet template is in another language, follow the template.
3. Responder mode: reply in the language of the client's comment sheet, comment by
   comment. A comment written in English gets an English reply, even in a Persian sheet.
4. Talk to the user in the language they write to you in.

## What always stays in Latin script

Document numbers, sheet numbers, revision codes, tag numbers, grid labels, code and
standard names in their official form (ASHRAE, NFPA, ACI), clause numbers and units
(kN, mm, kW). These get copied between documents and searched for. A translated or
re-digited identifier no longer matches the original.

Numbers that are quoted from the document keep the digits the document uses, so they
can be found. For other numbers in Persian prose, follow the convention of the
project's existing comment sheets; if there are none, use Persian digits.

## Writing Persian

Use the `persian-writing` skill for Persian output when it is available. The minimum,
if it is not:

- Formal administrative register (رسمی-اداری), but plain: «است» not «می‌باشد»; short
  sentences; no «لازم به ذکر است»، «در راستای»، «از اهمیت ویژه‌ای برخوردار است».
- Comments use the passive imperative that Iranian reviewers use: «اصلاح شود»،
  «ارائه گردد» or «ارائه شود»، «بررسی و اعلام شود»، «مطابقت داده شود».
- Replies use: «پذیرفته شد؛ ... اصلاح می‌شود»، «در ... لحاظ شده است»، «با توجه به ...
  تغییری لازم نیست».
- Orthography: ZWNJ (نیم‌فاصله) in می‌شود، ستون‌ها، طبقه‌ی; Persian ی and ک, never
  Arabic `ي` and `ك`; Persian punctuation ، ؛ ؟ «»; no em dashes.
- Do not start a Persian line or table cell with a Latin word: the line renders
  left-to-right. Write «شیت S-102: ...» rather than «S-102: ...».

## Mixed-language documents

Technical terms often appear in English inside Persian text (e.g. «ضریب Importance»).
Keep the term as the document has it; do not translate it in one comment and leave it
in another. `glossary.fa-en.md` lists the preferred pairs. When you meet a term that
is not there and that the project uses consistently, propose adding it during
calibration.
