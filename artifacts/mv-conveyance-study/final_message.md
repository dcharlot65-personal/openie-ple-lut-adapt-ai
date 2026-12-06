I have completed the 13.8 kV conveyance study for **Pacific Crest Space Force Annex** (Solicitation `FA4610-26-R-0031`, Amendment `0002`) and written the final deliverable package to:

- **`/filesystem/final_batch4__electrical_task12_conveyance_study__blind/output/submission.zip`**
  - **`conveyance_study.xlsx`** (at the zip root — all 11 template sheets populated, including live Excel formulas in `Alternatives` and `LaborRates`)
  - **`conveyance_study_report.md`** (at the zip root — complete engineering and cost report for items `C01`–`C07`)

---

### Summary of Key Results

#### 1. Recommended Conveyance Designs & Cost Roll-Up (`Items` Sheet)

| Item | Circuit Description | Rec. Type | Cable Size (AWG/kcmil) | Parallel Sets | OH Cond. (ACSR) | Design Current (A) | Ampacity / Set (A) | Route Length (ft) | Total Project Cost ($) | Cost / LF ($/LF) |
|---|---|---|---:|---:|---|---:|---:|---:|---:|---:|
| **`C01`** | `SS-1` (`52-F1`) $\rightarrow$ `MB-1` (`MSG-A`) | **`CEDB`** | `500` | `2` | — | `640` | `331.55` | `841.25` | **`$407,271.29`** | **`$484.13`** |
| **`C02`** | `SS-1` (`52-F2`) $\rightarrow$ `MB-1` (`MSG-B`) | **`CEDB`** | `500` | `2` | — | `560` | `331.55` | `1,086.12` | **`$550,958.67`** | **`$507.27`** |
| **`C03`** | `SS-1` (`52-F3`) $\rightarrow$ `CUP-1` (`SWG-C1`) | **`CEDB`** | `500` | `1` | — | `400` | `466.10` | `359.76` | **`$80,161.62`** | **`$222.82`** |
| **`C04`** | `CUP-1` (`52-CF2`) $\rightarrow$ `LS-2` (`TX-LS2`) | **`CEDB`** | `250` | `1` | — | `60` | `330.48` | `1,168.60` | **`$313,200.11`** | **`$268.01`** |
| **`C05`** | `MB-1` `MSG-A` (`52-A3`) $\rightarrow$ `USS-A1` | **`RMC`** | `500` | `1` | — | `200` | `240.00` | `414.00` | **`$119,875.43`** | **`$289.55`** |
| **`C06`** | `SS-1` (`52-F4`) $\rightarrow$ `GH-1` (`TX-GH1`) | **`OH`** | `250` | `1` | `1/0` | `40` | `196.00` | `1,849.36` | **`$113,731.53`** | **`$61.50`** |
| **`C07`** | `CUP-1` (`52-CF1`) $\rightarrow$ `W-3` (`TX-W3`) | **`CEDB`** | `250` | `1` | — | `120` | `330.48` | `705.00` | **`$252,338.12`** | **`$357.93`** |

---

#### 2. Labor, Equipment, Material, and Markup Basis (`LaborRates`, `EquipmentRates`, `Markups`)

- **Wage Determination (`CA20260022 Mod 5`, `2026-08-06`, per `29 CFR 1.6(c)(3)(i)`):**
  - `LINEMAN` (`ELEC1245-001`): `$70.16` base + `20.39%` burden + `$24.71` fringe = **`$109.1656/hr`**
  - `EQSPEC` (`ELEC1245-001`): `$53.30` base + `20.39%` burden + `$22.26` fringe = **`$86.4279/hr`**
  - `GROUNDMAN` (`ELEC1245-001`): `$40.76` base + `20.39%` burden + `$21.76` fringe = **`$70.8310/hr`**
  - `ELECTRICIAN` (`ELEC0011-004`): `$60.80` base + `15.77%` burden + `$31.59` fringe = **`$101.9782/hr`**
  - `SPLICER_IN` (`ELEC0011-004`, `+5%` over JIW): `$63.84` base + `15.77%` burden + `$31.59` fringe = **`$105.4976/hr`**
  - `LAB1` (`LABO0300-003`): `$46.48` base + `19.00%` burden + `$25.95` fringe = **`$81.2612/hr`**
  - `LAB3` (`LABO0300-003`): `$47.58` base + `19.00%` burden + `$25.95` fringe = **`$82.5702/hr`**
  - `LAB4` (`LABO0300-003`): `$49.13` base + `19.00%` burden + `$25.95` fringe = **`$84.4147/hr`**
  - `PUMPOP` (`ENGI0012-024`): `$63.40` base + `19.00%` burden + `$33.20` fringe = **`$108.6460/hr`**
- **Equipment Rates (`EP 1110-1-8 Vol. 7 Reg. 7` fuel-adjusted to `$4.38/gal` diesel, `$5.12/gal` gasoline + `Rental Quote RQ-2608-09`):**
  - `H25CA040`: **`$58.68/hr`** | `T30DW022`: **`$14.61/hr`** | `L50CA001`: **`$30.98/hr`** | `C10BO003`: **`$2.90/hr`** | `C80TE008`: **`$61.06/hr`** | `P50WC002`: **`$3.85/hr`** | `RNT-PULL-UG`: **`$48.50/hr`** | `RNT-TENS-OH`: **`$62.00/hr`** | `RNT-DIGGER`: **`$94.00/hr`** | `RNT-SAW-18`: **`$19.50/hr`**
- **Material & Markups (`Supplier Quote Q-2608-114`, `BLS PPI WPU102603`, `RFP 3.6`, `UFC 3-740-05`, `UFS 3-701-01 Table 4-2`):**
  - Conductor/cable PPI escalation multiplier (`WPU102603`, Aug 2026 final `494.096` / Jul 2026 base `482.612`): **`1.023796`**
  - `jooh_pct` = **`9.5`**, `hooh_pct` = **`6.0`**, `profit_pct` = **`7.95`**, `bond_rate_pct` = **`0.7357`**, `escalation_factor` = **`1.019385`**, `contingency_pct` = **`5.0`**, `sioh_pct` = **`5.7`**, `area_cost_factor_applied` = **`1`**, `wage_determination` = **`CA20260022 Mod 5`**.

---

#### 3. Government-Furnished Document Findings Reported (`Findings` Sheet)

1. **`FND-01` (`E-001 Rev B` vs. `Protective Device Settings Schedule Rev D`):** `E-001` lists feeder `52-F3` (`C03`) CT/pickup as `300 A`, whereas the higher-precedence `Protective Device Settings Schedule Rev D` specifies **`400 A`** (`PCSFA-IEDS Rev 3 1.3`).
2. **`FND-02` (`C-101 Rev 4` vs. `SUE-24-0117`):** `SUE-24-0117` locates an unplotted `8 in` telecom concrete-encased ductbank **`T-2`** (`top at 3.0 ft BGS`) from `(350, 320)` to `(520, 620)` (`crossed by C02`), and shows `G-4` top of pipe at **`2.5 ft` BGS** (`vs. 3.5 ft note on C-101`, crossed by `C03`).
3. **`FND-03` (`C-101 Rev 4` vs. `TS-24-0117`):** `TS-24-0117` identifies a retained `14 in` DBH Coast Live Oak **`T-208`** at `(170, 395)` (`CRZ = 14 ft`) omitted from `C-101`, and marks `T-205 (830, 740)` as dead/removed prior to construction (`CRZ = 0 ft`).
4. **`FND-04` (`GEO-24-0117 Table 2` vs. Boring Logs `B-07.csv` & `B-10.csv`):** `Table 2` erroneously summarizes `B-7` and `B-10` as OSHA `Type B`, contradicting the narrative and boring logs (`SP`/`SM` sand with perched groundwater at `4.0 ft` in `B-7` and `3.0 ft` in `B-10`, which is OSHA **`Type C`** under `29 CFR 1926 Subpart P Appendix A`).
5. **`FND-05` (`SUB-33 71 02-07` vs. `TD-15AL-133`):** The approved cable submittal transcription lists `#2 AWG` compact Al (`OD 0.91 in`) instead of `250 kcmil` (`OD 1.23 in`) and `0.955` instead of `0.935` for the `LF = 85%`, `2`-circuit, `rho = 120` multiplier.
6. **`FND-06` (`Attachment J-3 Mod 2` vs. `DOL Mod 5`):** `Mod 5` (`2026-08-06`, `12 days` before the `2026-08-18` proposal due date) governs under `29 CFR 1.6(c)(3)(i)` (`>= 10 days`), increasing `ELEC0011-004` Journeyman Electrician base rate from `$58.40` to **`$60.80/hr`** (`Splicer $63.84/hr`).
7. **`FND-07` (`Government Estimate Template` vs. `UFC 3-740-05`):** The template note multiplies locally priced costs by `ACF = 1.16`, violating `UFC 3-740-05 Section 3-2` (`area_cost_factor_applied = 1`).
8. **`FND-08` (`BLS_PPI_WPU102603_2024-2026.json`):** The JSON file includes decoy copper series `WPU10260332` and a preliminary `(P)` Sep 2026 entry (`499.800`) for `WPU102603`; per `Supplier Quote Q-2608-114 Note 2`, the final Aug 2026 value (`494.096`) of `WPU102603` governs.
9. **`FND-09` (`RFP Amd 0001` vs. `RFP Amd 0002`):** Superseded `Amd 0001` (`risk = 0.60`, `JOOH = 8.0%`) in `00_RFP/superseded/` is replaced by `Amd 0002` (`risk = 0.85`, `JOOH = 9.5%`).
10. **`FND-10` (`PCSFA-IEDS Rev 2` vs. `PCSFA-IEDS Rev 3`):** Archived `Rev 2` (`2023-11-15`) in `01_Criteria/archive/` is superseded by `Rev 3` (`2026-05-01`).