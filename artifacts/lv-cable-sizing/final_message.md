The low-voltage wire, equipment grounding conductor, raceway, and duct-bank schedule package for Building 4210 (Project P-4210, Naval Support Activity Whitmore Ridge) has been engineered, verified, and written to:

- **`/filesystem/electrical__lv_cable_sizing__blind/output/submission.zip`**

containing the five required top-level deliverables:
1. **`wire_schedule.csv`** — 32-circuit low-voltage wire schedule (`B-01` through `B-18`, `F-01` through `F-13`, and `SE-1`) with all 27 required columns.
2. **`E-621_wire_schedule.dxf`** — Contract drawing Sheet E-621 containing the project title block (`PROJECT P-4210`, `SHEET E-621`), abbreviation legend, and full 32-circuit schedule matching `wire_schedule.csv`.
3. **`calc_book.xlsx`** — Calculation workbook containing `front_sheet` (18 design parameters with provenance and rejected native soil resistivity), `duct_assignment` (11 duct-set assignments across `DB-1` and `DB-2`), and `cost_ledger` (itemized material, labor, `-6%` volume discount, and `Total` row).
4. **`design_basis.md`** — Engineering narrative opening with the required structured JSON block (`codes_of_record`, `environment`, `sources`, `voltage_drop`, `cost`, `duct_assignment`, `mutual_heating_rise_k`) followed by the full Basis of Design narrative.
5. **`constraint_register.xlsx`** — 76-row code-compliance matrix tracing each requirement to its governing document and clause and explicitly recording the non-governing status of `NSA-WR_EDS-26_electrical_design_standard_rev2_SUPERSEDED.pdf`, `E-601_one_line_REV_A_SUPERSEDED.pdf`, and `Meridian_Cable_building_wire_datasheet.pdf`.

### Key Engineering Results
- **Codes of Record & Precedence**: Engineered to **NFPA 70 (2023 Edition)** and **IBC (2024 Edition)** as adopted by **UFC 1-200-01** (1 Sep 2022, Change 4 of 17 Dec 2024), **UFC 3-501-01**, **UFC 3-520-01**, and **NSA-WR EDS-26 Rev 4** (12 Jun 2026), with the most restrictive requirement governing in case of conflict.
- **Environmental Parameters**:
  - Outdoor design dry-bulb: **`42 °C`** (`106.8 °F = 41.56 °C` max of `DLY-TMAX-NORMAL` from NOAA Station `USW00003145`, rounded up per `M-501-C` and `EDS-26 Rev 4` 5.4.1).
  - Roof cable tray `CT-R1` ambient: **`46 °C`** (`42 °C + 4 K`), solar irradiance **`1030 W/m²`** (`\alpha_s = 0.6`, `h = 14.0\text{ W/(m}^2\cdot\text{K)}`, `k_t = 1 + 0.06(18 - 3) = 1.90`).
  - Undisturbed earth ambient at duct depth: **`27.45 °C`** (`24.45 °C` annual mean of `DLY-TAVG-NORMAL` + `3 K`).
  - Thermal resistivities: **`0.60 K·m/W`** fluidised thermal backfill (`0.95 K·m/W` native sandy clay loam rejected) and **`0.55 K·m/W`** concrete encasement (`GEO-4210-T`).
  - Interior raceway ambients (`M-501-C`): **`45 °C`** in Mechanical Room 121 and Fire Pump Room 105 (`F-01`, `F-03`, `B-11..B-15`) and **`40 °C`** in ceiling cavities and Building 4212 shop (`B-01..B-10`, `B-16..B-18`, `F-02`, `F-06`, `F-07`, `F-09`, `F-11`).
- **Service Entrance & Duct-Bank Assignment**:
  - `SE-1` is sized to the **`2000 A` main bus** of `MSB-1` (`EDS-26 Rev 4` 2.2) using **6 sets of `500 kcmil CU`** (`4/0 CU` EGC) in `DB-1` ducts **`D1, D2, D5, D6, D9, D10`** (`348.11 A/set`, `2088.66 A` total).
  - Of the 12 ducts in `DB-1`, `D11` and `D12` are reserved (`10` available); leaving column 3 (`D3, D7`) empty as a thermal buffer allows `F-10` in **`D4, D8`** to use **`2 sets of 500 kcmil AL`** (`#1 AWG CU` EGC, `302.25 A/set`, `604.50 A >= 600 A`) under a maximum mutual-heating rise of **`31.09 K`**.
  - In `DB-2` (`E4` reserved, `3` ducts available), `F-05` uses **`3 sets of 600 kcmil AL`** (`250 kcmil CU` proportionally upsized EGC) in **`E1, E2, E3`**.
- **Voltage-Drop Budget & Standardisation**:
  - Counted from `T-1` secondary terminals without reset at `K-13` or `DP-3`: feeder chains spend `1.0434%` (`SE-1`), `2.5752%` (`MCC-1`), `2.7703%` (`LP-1`), `2.5811%` (`DP-3`), and `2.7774%` (`ATS-1`) (all `<= 3.0%`); all branch/equipment drops are `<= 2.3469%` (`<= 3.0%`); and maximum cumulative drop is **`4.9280%`** at `B-17` (`<= 5.0%`). Fire-pump feeder `F-03` cumulative drop is `1.3386%` running (`<= 5.0%`) and `2.0554%` at locked rotor (`<= 15.0%`).
  - Exactly **5 distinct phase sizes `>= 1/0 AWG`** are used (`4/0, 300 kcmil, 400 kcmil, 500 kcmil, 600 kcmil`), and roof tray `CT-R1` total cable OD sum is **`12.206 in`** (`10.116 in` phase only `<= 16.2 in`).
- **Installed Package Cost**:
  - Total conductor length is **`39,228 ft`** (`>= 38,000 ft`), earning the `-6%` volume discount.
  - **Conductors (net of -6% discount)**: `$92,523.98` (`$69,963.18` material + `$22,560.80` labor)
  - **Terminations**: `$9,601.70` (`$5,100.92` material + `$4,500.78` labor)
  - **Raceways**: `$47,589.60` (`$21,406.08` material + `$26,183.52` labor)
  - **Total Installed Cost (`total_usd`)**: **`$149,715.28`** (`$96,470.18` material + `$53,245.10` labor)