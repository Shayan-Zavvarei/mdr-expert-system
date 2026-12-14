# Structure (سازه) review checklist

Each line is one check a reviewer performs. Lines added from calibration carry the
case id in a trailing comment, e.g. `<!-- st-004 -->`. Lines written from
general knowledge rather than from real comment sheets carry `<!-- general -->`, so
calibration can confirm or remove them.

## Every document

- [ ] Number, title, revision and POI agree with the MDR entry and the title block
- [ ] Every comment of the previous revision is incorporated or answered
- [ ] Resubmission: changes are clouded with a delta tag, and the revision table says what changed; if not, that is the first comment <!-- st-003 -->

## By design phase

What this discipline must deliver in each phase (see `shared/document-types.md`).
A comment that asks for something from a later phase is noise.

### Conceptual Design (CD)

- [ ] 

### Basic Design (BD)

What the client approves at this phase (st-001):
- [ ] Structural system (lateral and floor) with the reason for the choice <!-- st-001 -->
- [ ] Column grid and its fit with architecture <!-- st-001 -->
- [ ] Structural levels vs finished architectural levels <!-- st-001 -->
- [ ] Framing pattern of each floor <!-- st-001 -->
- [ ] Open items listed, each with what it waits for (e.g. a soil report) <!-- st-001 -->

Worth a note, not a Major comment, when explicitly deferred:
- [ ] Ductility class, response factor and seismic parameters <!-- general -->
- [ ] Load table (dead, live and equipment loads per use) <!-- general -->
- [ ] Numerical column, drift and torsion checks <!-- general -->

### Detail Design (DD)

- [ ] Drawings follow what the previous phase and letters agreed (e.g. bolted site connections, shop fabrication); a change is a Major comment <!-- st-002 -->
- [ ] Bolted connections: bolt grade and size, holes, edge distances, details for every connection type <!-- st-002 -->
- [ ] Lift pits: floor plates, earth plate and bonding details <!-- st-002 -->
- [ ] Unusual geometry (rotated columns, extended columns, pedestals) has a stated reason <!-- st-002 -->
- [ ] Openings in the composite deck: trimming members and execution details <!-- st-002 -->
- [ ] Architectural elements that need structure (canopies, stairs, signage) are designed and shown <!-- st-002 -->
- [ ] Nothing the project does not need (e.g. excavation shoring where there are no neighbours); one Persian font and style throughout <!-- st-002 -->
- [ ] Calculation note and model files submitted with the drawings <!-- general -->
- [ ] Foundation not issued on assumed soil parameters; the geotechnical report of this site is the basis <!-- st-002, st-003 -->
- [ ] Typical details are sized for this project, not left "to be determined by size and load" (e.g. lift shaft frames) <!-- st-003 -->

## By document type

### Drawings and models (DWG)

- [ ] Fillet weld sizes within the limits for the thinner part (e.g. no 8 mm fillet on a 6 mm plate); minimum sizes per thickness <!-- st-004 -->
- [ ] Base plates and footings checked against pits and trenches (lift pit, sumps) for clashes <!-- st-004 -->
- [ ] Members in the model match the drawings (joists, their spacing dimensioned) <!-- st-004 -->

**Model files (ETABS / SAFE) submitted as a document.** The client opens the model
and checks it. If you cannot open it, do not stop at "no report": ask for each output
below by name, or for the text exports (.e2k / .f2k), which can be read. <!-- st-004 -->
- [ ] Foundation (SAFE): service load combinations for soil pressure defined, and pressures checked against the allowable value of the site's geotechnical report
- [ ] Foundation: nonlinear (no-tension soil / uplift) analysis is the design basis
- [ ] Foundation: punching shear checked in the model, results presented
- [ ] Foundation: design strips defined over the whole foundation extent
- [ ] Foundation: minimum longitudinal reinforcement satisfied
- [ ] Seismic spreadsheet: periods are the model's (not placeholders); drift coefficients recomputed from them <!-- st-004 -->

### Diagrams (DIA)

- [ ] 

### Reports (RP)

- [ ] 

### Calculation notes (CAL)

- [ ] One value for each seismic input throughout (importance factor, soil type, R/Cd per system); recompute C = ABI/R and compare with base shear / weight <!-- st-003 -->
- [ ] Modal mass participation table (90%), not only direction factors; attached outputs (torsion, drift) come from the same model as the note <!-- st-003 -->
- [ ] 

### Material take-off (MTO)

- [ ] 

## Interfaces with other disciplines

- [ ] (what must agree with which other discipline's documents)

## Frequent real comments

(Comment types that appear again and again in real sheets. Move them here from
lessons.md once confirmed.)

- 
