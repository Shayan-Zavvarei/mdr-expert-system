# Mechanical (مکانیک (تأسیسات مکانیکی)) review checklist

Each line is one check a reviewer performs. Lines added from calibration carry the
case id in a trailing comment, e.g. `<!-- me-004 -->`. Lines written from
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

Design conditions and loads
- [ ] Indoor design conditions (temperature, RH) stated per main space <!-- me-001 -->
- [ ] Cooling and heating load breakdown (per space or system) behind each chiller and boiler capacity <!-- me-001 -->
- [ ] Boiler capacity agrees with the heat load; DHW load shown separately from space heating <!-- me-001 -->
- [ ] DHW calculation shown, on a peak-hour basis <!-- me-001 -->
- [ ] Every assumed input has a stated basis (cooking surface area, meal count, occupancy, per-unit rates) <!-- me-001 -->

Air side
- [ ] Hood exhaust checked against the Mabhas 14 hood tables (current edition with amendments) <!-- me-001 -->
- [ ] General exhaust by ACH: the assumed room height agrees with architecture; ceiling void is enough for ducts <!-- me-001 -->
- [ ] Exhaust for every space that needs it, including staff locker and changing rooms <!-- me-001 -->
- [ ] Air balance table (supply, fresh, exhaust) for the main spaces, with each space's pressure and the basis of the pressure differentials <!-- me-001 -->
- [ ] Energy recovery on fresh air considered technically and economically where fresh air is large <!-- me-001 -->

Water and fire
- [ ] Water use calculation and domestic tank capacity <!-- me-001 -->
- [ ] Domestic and fire tanks: shared or separate; if shared, fire reserve and usable volume stated separately; tank location and size on the layout <!-- me-001 -->
- [ ] Fire water storage duration × pump flow = stated volume <!-- me-001 -->
- [ ] Sprinklers provided where the local fire authority's rules require them <!-- me-001 -->
- [ ] Grease trap capacity with its calculation basis <!-- me-001 -->

### Detail Design (DD)

- [ ] 

## By document type

### Drawings and models (DWG)

- [ ] 

### Diagrams (DIA)

Go space by space (dining, kitchen, cold rooms, stores, toilets, locker rooms, plant rooms) and check that each shows every system it needs:
- [ ] Cold rooms and freezers: refrigeration system, drawings and specs (or who provides them) <!-- me-002 -->
- [ ] Every space with fresh-air supply has an exhaust or relief path shown (dining halls included) <!-- me-002 -->
- [ ] Fire: sprinklers in public spaces and plant rooms, extinguishers and hose cabinets drawn <!-- me-002 -->
- [ ] Calculations behind the schedules are submitted; if not, one blanket comment asking for them <!-- me-002 -->
- [ ] Schedules agree with the report and with the plans (capacities, flows, motor kW) <!-- general -->
- [ ] Flow or riser diagrams for the plant room, chilled and hot water, water supply, drainage and fire <!-- general -->

### Reports (RP)

- [ ] 

### Calculation notes (CAL)

- [ ] 

### Material take-off (MTO)

- [ ] 

## Interfaces with other disciplines

- [ ] Electrical: load list of mechanical equipment, by item, for the electrical design <!-- me-001 -->
- [ ] Architecture: room heights, ceiling voids, plant room, tank and chiller locations <!-- me-001 -->

## Frequent real comments

(Comment types that appear again and again in real sheets. Move them here from
lessons.md once confirmed.)

- 
