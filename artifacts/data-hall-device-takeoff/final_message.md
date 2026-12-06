### Deliverable Summary

The complete deliverable package is written to:
- `/filesystem/final_batch4__electrical_task17_ec_0205_d100__blind/output/submission.zip`

It contains the five required files in the root of the archive:
1. `takeoff.csv` — Device takeoff across all 17 scheduled type marks (`R1`–`R8`, `J1`, `P1`, `F1`–`F6`, `D1`) in `E-001` legend order (`type_mark,description,quantity`), including zero-quantity scheduled types (`R8`, `F5`, `F6`).
2. `locations.csv` — Aggregated counts (`sheet,type_mark,grid_bay,condition,count`) by drawing sheet (`E-201`–`E-204`, `E-211`, `E-231`–`E-233`), structural grid bay (`A1`–`C3`), and installation condition (`DRY-STUD`, `DRY-MASONRY`, `RATED-2HR`, `DAMP`, `EMERGENCY`, `IG`, `CEILING`, `ACCESS-FLOOR`).
3. `bom.csv` — Complete priced bill of materials (`line_item,description,for_type_mark,condition,quantity,unit,unit_price,extended_price`), pairing each `(for_type_mark, condition)` attribution row with its `(PURCHASE)/(STOCK)` summary row per catalogue item, priced on required work quantity (`Q_req`) at the tier earned by `Q_req` and purchased in whole cartons covering the 5% (`>= 1`) owner spare stock (`Q_buy = ceil(max(Q_req + 1, ceil(1.05 * Q_req)) / carton_qty) * carton_qty`).
4. `register.csv` — Constraint and compliance register mapping every requirement in `takeoff_criteria_manual.md` (`C1`–`C10`), `owner_procurement_requirements.md`, specifications (`26 05 33`, `26 27 26`, `28 31 00`), and addenda (`ADD-01`, `ADD-02`) to the governing clause and applied value.
5. `basis.md` — Narrative basis of estimate documenting the drawing authority hierarchy (`ADD-01` and `ADD-02` governing over `Rev 1` of `E-201` and `E-211`), enlarged-plan (`E-231`–`E-233`) and match-line deduplication, keyed-note geometry censuses (`<1>`–`<4>`), unresolved non-legend symbols (`U-1` on `E-202` and `U-2` on `E-211`), condition assignment rules, assembly selections, while-in-use cover catalogue omission note, spare/carton calculations, and basket total.

---

### Key Verified Findings & Rules Applied

- **Governing Issues & Addenda (`C6`)**:
  - `ADD-01` (2025-11-18) governs over `E-211` (Rev 1, 2025-11-14): adds 2 ceiling smoke detectors (`F4`, `CEILING`) in grid bay `B2`.
  - `ADD-02` (2025-11-21) governs over `E-201` (Rev 1, 2025-11-14): deletes 2 standard duplex receptacles (`R1`, `DRY-STUD`) on the west wall in grid bay `A1` and replaces 4 Twist-Lock receptacles (`R5`, `IG`) in grid bay `B1` with 4 quad receptacles (`R2`).
- **Keyed Note Censuses (`C5`)**:
  - **Keynote `<1>`**: 1 wall strobe (`F2`) per structural column bay on the North and South walls (`WN`, `WS`, Partition `P2` = `DRY-MASONRY`) = **6** devices (`A1, A2, A3, C1, C2, C3`).
  - **Keynote `<2>`**: 1 weather-resistant GFCI duplex receptacle (`R3`, `DRY-STUD`) within 7.6 m of each in-contract CRAH unit (`4` perimeter `CRAH-01..04` + `12` in-row `CRAH-A01..F02` = **16** devices; the 12 dashed future units `CRAH-A03..F04` are excluded as `"NOT IN CONTRACT"` per `A-101`, `M-101`, and `A-601`). As required, the missing catalogue while-in-use hood is documented in `basis.md` with no BOM line carried.
  - **Keynote `<3>`**: 1 access-floor box (`R7`, `ACCESS-FLOOR`) at each PDU (`PDU-01..06` on `E-101` / `A-601`) = **6** devices (`2` in `A3`, `3` in `B3` on `E-202`; `1` in `C3` on `E-204`).
  - **Keynote `<4>`**: 1 wall strobe (`F2`) at each of the 4 exit doors on `A-102` (`D-01` in `P-R1` [`RATED-2HR`, `A1`], `D-02` in `P-R1` [`RATED-2HR`, `C1`], `D-03` in `WE` [`DRY-STUD`, `B3`], `D-04` in `WW` [`DRY-STUD`, `A1`]) = **4** devices on `E-211`.
- **Unresolved Symbols (`C7`)**:
  - Excluded from `takeoff.csv`, `locations.csv`, and `bom.csv`, and documented in `basis.md`: `U-1` on `E-202` (Bay `B3`, pixel `(1115, 761)`) and `U-2` on `E-211` (Bay `B2`, pixel `(2045, 1665)`).