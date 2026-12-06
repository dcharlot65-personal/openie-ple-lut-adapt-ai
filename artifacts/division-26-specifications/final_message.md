The final Division 26 project specifications and electrical design basis for the Company Operations Facility, Building 4410, Fort Calder, have been compiled, verified, and packaged in `/filesystem/final_batch4__electrical_task8_electrical_specs__blind/output/submission.zip`.

### Delivered Files inside `output/submission.zip`
1. `design_basis.xlsx` — Electrical design-basis workbook containing the seven required sheets (`Sections`, `Feeders`, `ShortCircuit`, `Photometric`, `StepLoad`, `Register`, `Findings`).
2. `specs/26 05 73.docx` — `SECTION 26 05 73`: `POWER SYSTEM STUDIES` (`08/23`)
3. `specs/26 20 00.docx` — `SECTION 26 20 00`: `INTERIOR DISTRIBUTION SYSTEM` (`05/25, CHG 2: 02/26`)
4. `specs/26 24 13.docx` — `SECTION 26 24 13`: `SWITCHBOARDS` (`08/21`)
5. `specs/26 32 15.docx` — `SECTION 26 32 15`: `ENGINE-GENERATOR SET STATIONARY 15-2500 KW, WITH AUXILIARIES` (`02/26`)
6. `specs/26 36 23.docx` — `SECTION 26 36 23`: `AUTOMATIC TRANSFER SWITCHES AND BY-PASS/ISOLATION SWITCH` (`02/26`)
7. `specs/26 51 00.docx` — `SECTION 26 51 00`: `INTERIOR LIGHTING` (`05/20, CHG 2: 11/21`)

---

### Summary of Key Engineering Results & Design Basis (`design_basis.xlsx`)

#### 1. Delivered Division 26 Sections (`Sections`)
Per `SOW` Section 3.9 and 65% Review Comment 111, this task order delivers the six interior electrical, standby power, and power system study sections (`26 05 73`, `26 20 00`, `26 24 13`, `26 32 15`, `26 36 23`, and `26 51 00`), edited from the current UFGS `.SEC` master library (`20_guide_specifications/UFGS_Division_26_SpecsIntact/`). Sections `26 05 48`, `26 08 00`, `26 41 00`, and `26 56 00` are excluded or delivered under separate task orders (`SOW` Section 3.9).

#### 2. Feeders & Service Entrance (`Feeders` — `FDB-01 Rev 1`, `BLDG4410-E_RevC.ifc`, `CDS-7`, `RDS-1`)
All conductors are annealed copper THHN/THWN-2 sized at the $75\text{ }^\circ\text{C}$ column of `CDS-7` (`PF = 0.90` lagging, emergency feeder voltage drop $\le 2.0\%$, normal/standby feeder voltage drop $\le 3.0\%$, conduit fill $\le 40.0\%$):
- **`MSB`**: `251.5 ft`, `3` sets of `600` kcmil Cu (+ `500` kcmil Cu EGC) in `4` in PVC, `vd_pct = 1.57%`, `fill_pct = 33.31%` (reduced from 6 over-designed sets in BIM/E-601).
- **`HM1`**: `195.0 ft`, `1` set of `350` kcmil Cu (+ `300` kcmil Cu EGC) in `3` in RMC, `vd_pct = 1.22%`, `fill_pct = 33.60%` (reduced from 2 sets in BIM/E-601).
- **`H1A`**: `12.0 ft`, `1` set of `2/0` AWG Cu in `2.5` in EMT, `vd_pct = 0.08%`, `fill_pct = 18.69%`.
- **`H2A`**: `91.0 ft` (excluding superseded `455.0 ft` `DEMOLISH` run `H2A-REVB`), `1` set of `1/0` AWG Cu in `2.5` in EMT, `vd_pct = 0.65%`, `fill_pct = 15.58%`.
- **`ATS-E`**: `20.5 ft`, `1` set of `4/0` AWG Cu in `2.5` in EMT, `vd_pct = 0.12%`, `fill_pct = 27.29%`.
- **`HE1`**: `16.5 ft`, `1` set of `3/0` AWG Cu in `2.5` in EMT, `vd_pct = 0.10%`, `fill_pct = 22.55%`.
- **`ATS-L`**: `26.5 ft`, `1` set of `#6` AWG Cu in `1.5` in EMT, `vd_pct = 0.27%`, `fill_pct = 14.49%`.
- **`T-1A`**: `23.5 ft`, `1` set of `1/0` AWG Cu in `3` in EMT, `vd_pct = 0.15%`, `fill_pct = 10.32%`.
- **`LP1A`**: `12.0 ft` (single raceway; duplicate `CND-LP1A-2` removed), `1` set of `400` kcmil Cu (+ `350` kcmil Cu EGC) in `3` in EMT, `vd_pct = 0.16%`, `fill_pct = 31.99%`.
- **`T-2A`**: `19.5 ft`, `1` set of `#3` AWG Cu in `2.5` in EMT, `vd_pct = 0.16%`, `fill_pct = 8.21%`.
- **`LP2A`**: `12.0 ft`, `1` set of `4/0` AWG Cu in `2.5` in EMT, `vd_pct = 0.16%`, `fill_pct = 27.29%`.
- **`T-C1`**: `55.5 ft`, `1` set of `#6` AWG Cu in `2` in EMT, `vd_pct = 0.51%`, `fill_pct = 8.79%`.
- **`LC1`**: `12.0 ft`, `1` set of `#1` AWG Cu in `2` in EMT, `vd_pct = 0.20%`, `fill_pct = 22.85%`.
- **`T-E1`**: `21.0 ft`, `1` set of `#6` AWG Cu in `1.25` in EMT, `vd_pct = 0.19%`, `fill_pct = 19.72%`.
- **`LE1`**: `10.0 ft`, `1` set of `#1` AWG Cu in `1.5` in EMT (upsized from `#6` AWG Cu on `E-601` for `125 A` demand and from `1.25` in EMT in BIM where fill was `51.27% > 40%`), `vd_pct = 0.17%`, `fill_pct = 37.67%`.
- **`GEN-ATSL`**: `219.0 ft`, `1` set of `#4` AWG Cu in `1.25` in PVC (upsized from `#6` AWG Cu where voltage drop was `2.22% > 2.0%` emergency limit), `vd_pct = 1.45%`, `fill_pct = 26.67%`.
- **`GEN-ATSE`**: `225.0 ft`, `1` set of `4/0` AWG Cu in `2.5` in PVC, `vd_pct = 1.32%`, `fill_pct = 34.05%`.

#### 3. Short-Circuit Analysis (`ShortCircuit` — `SCB-01 Rev 1`, `UP-4410 Rev 2`, `UFC 3-520-01`)
Computed with `XFMR-4410` (`500 kVA`, `480Y/277 V`, `Z = 4.85%`, `X/R = 5.4`, `162 MVA` maximum utility fault source at `X/R = 7.8` per `UP-4410 Rev 2`) plus `HM1` induction motor contribution (`145 kVA`, `4.8x` locked-rotor current at `X/R = 6.0`):
- **`MSB`** (`480 V`): `16.04 kA` available $\rightarrow$ `18 kA` specified rating
- **`HM1`** (`480 V`): `9.95 kA` available $\rightarrow$ `14 kA` specified rating (`UFC 3-520-01` 480 V minimum)
- **`H1A`** (`480 V`): `14.29 kA` available $\rightarrow$ `18 kA` specified rating (corrected from `14 kA` on `E-601`/`E-701`)
- **`H2A`** (`480 V`): `10.09 kA` available $\rightarrow$ `14 kA` specified rating
- **`ATS-E`** (`480 V`): `14.31 kA` available $\rightarrow$ `18 kA` specified rating
- **`HE1`** (`480 V`): `13.51 kA` available $\rightarrow$ `14 kA` specified rating
- **`ATS-L`** (`480 V`): `10.64 kA` available $\rightarrow$ `14 kA` specified rating
- **`LP1A`** (`208 V`): `5.75 kA` available $\rightarrow$ `10 kA` specified rating
- **`LP2A`** (`208 V`): `4.03 kA` available $\rightarrow$ `10 kA` specified rating
- **`LC1`** (`208 V`): `2.78 kA` available $\rightarrow$ `10 kA` specified rating
- **`LE1`** (`208 V`): `2.85 kA` available $\rightarrow$ `10 kA` specified rating

#### 4. Interior Photometrics & Whole-Building LPD (`Photometric` — `PCB-01 Rev 1`, `BLDG4410-E_RevC.ifc`, `L1..L5.ies`)
Evaluated across all 36 interior spaces in `BLDG4410-E_RevC.ifc` using point-by-point inverse-square direct illuminance on a 1 ft grid at `2.5 ft` work-plane height plus first-principles cavity interreflected illuminance (`LLF = 0.81`). Five spaces with coordination-model layout defects were re-laid out per `PCB-01` paragraph 8:
- **Space `102`** (Open Office A): `18` $\rightarrow$ `24` (`L1`, `6x4` grid, `29.87 fc` avg, `11.51 fc` min, `U = 2.59`, `LPD = 0.333 W/ft²`)
- **Space `116`** (Communications Room): `4` $\rightarrow$ `5` (`L5`, `1x5` grid, `27.44 fc` avg, `12.91 fc` min, `U = 2.13`, `LPD = 0.397 W/ft²`)
- **Space `140`** (Training Room): `30` $\rightarrow$ `16` (`L1`, `4x4` grid, `32.56 fc` avg, `13.74 fc` min, `U = 2.37`, `LPD = 0.381 W/ft²`)
- **Space `198`** (Unit Storage): `16` $\rightarrow$ `6` (`L5`, `3x2` grid, `11.09 fc` avg, `2.79 fc` min, `U = 3.97`, `LPD = 0.133 W/ft²`)
- **Space `280`** (Unit Storage 280): `16` $\rightarrow$ `6` (`L5`, `3x2` grid, `11.09 fc` avg, `2.79 fc` min, `U = 3.97`, `LPD = 0.133 W/ft²`)
- **Whole-Building LPD**: `10,290 W` / `38,400 ft²` = **`0.268 W/ft²`** ($\le 0.285\text{ W/ft}^2$ limit in `OPR Rev B` para 5 and `10 CFR 433`).

#### 5. Generator Step-Load Analysis (`StepLoad` — `GSB-01 Rev 1`, `M-601`, `GEN-1`)
Evaluated on `GEN-1` (`200 kW / 250 kVA`, `X''d = 0.115`, `X'd = 0.185`, `T'do = 1.65 s`, `k_avr = 0.55`) using full `M-601` 25 hp ratings for `AHU-1` and `AHU-2` (`31.7 kVA` run, `88.8 kVA` start each; total running load `145.6 kVA` / `123.7 kW` = `77.3%` of `160 kW` maximum continuous allowance):
- **Step 1** (`EGRESS-LTG, FIRE-ALARM, COMM-MNS, ELEV-CTRL`): `step_kva_start = 33.2 kVA`, `voltage_dip_pct = 1.86%` ($\le 15\%$), `recovery_s = 0.99 s` ($\le 2.0\text{ s}$)
- **Step 2** (`RECEPT-HE1, CHWP-1`): `step_kva_start = 102.7 kVA`, `voltage_dip_pct = 5.94%` ($\le 20\%$), `recovery_s = 1.83 s` ($\le 3.0\text{ s}$)
- **Step 3** (`CHWP-2, AHU-1`): `step_kva_start = 175.8 kVA`, `voltage_dip_pct = 10.47%` ($\le 20\%$), `recovery_s = 2.80 s` ($\le 3.0\text{ s}$)
- **Step 4** (`EF-1-4, AHU-2`): `step_kva_start = 114.6 kVA`, `voltage_dip_pct = 7.12%` ($\le 20\%$), `recovery_s = 2.29 s` ($\le 3.0\text{ s}$)