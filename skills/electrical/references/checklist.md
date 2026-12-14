# Electrical (برق (تأسیسات برقی)) review checklist

Each line is one check a reviewer performs. Lines added from calibration carry the
case id in a trailing comment, e.g. `<!-- el-004 -->`. Lines written from
general knowledge rather than from real comment sheets carry `<!-- general -->`, so
calibration can confirm or remove them.

## Every document

- [ ] Number, title, revision and POI agree with the MDR entry and the title block
- [ ] Every comment of the previous revision is incorporated or answered

## By design phase

What this discipline must deliver in each phase (see `shared/document-types.md`).
A comment that asks for something from a later phase is noise.

### Conceptual Design (CD)

- [ ] 

### Basic Design (BD)

- [ ] Earth electrode type and number of earth pits stated; the client prefers a woven copper basket (سبد مسی بافته) to a copper plate <!-- el-001 -->
- [ ] Generator: indoor or outdoor stated; if outdoor, soundproof canopy, battery charger and heater are specified <!-- el-001 -->
- [ ] Generator fuel: day tank plus a buried storage tank (مخزن دفنی), with capacity <!-- el-001 -->
- [ ] Load estimate (installed and demand load per board or use), with stated assumptions <!-- general -->
- [ ] Preliminary sizing of supply, generator, UPS and transformer (if any), each tied to the load estimate <!-- general -->
- [ ] Preliminary single-line diagram or distribution structure, including the emergency and UPS supply <!-- general -->
- [ ] Space for main boards, generator, UPS and the IT rack agreed with architecture <!-- general -->
- [ ] Lightning protection: risk assessment and protection level <!-- general -->

### Detail Design (DD)

- [ ] 

## By document type

### Drawings and models (DWG)

- [ ] 

### Diagrams (DIA)

- [ ] 

### Reports (RP)

- [ ] Fire alarm and emergency circuits use fire-resistant cable (IEC 60331), not merely flame-retardant <!-- general -->
- [ ] Software, standards and design values are named the same way throughout <!-- general -->
- [ ] Tables and sections the text refers to actually exist <!-- general -->

### Calculation notes (CAL)

- [ ] 

### Material take-off (MTO)

- [ ] 

## Interfaces with other disciplines

- [ ] Mechanical: industrial kitchen exhaust and hood fans have power, control and, where needed, emergency supply <!-- el-001 -->
- [ ] Mechanical: chillers, air handlers, cold rooms and freezers appear in the load estimate <!-- general -->
- [ ] Architecture: electrical room, generator yard and fuel tank locations <!-- general -->

## Frequent real comments

(Comment types that appear again and again in real sheets. Move them here from
lessons.md once confirmed.)

- (none confirmed yet; candidates in lessons.md)
