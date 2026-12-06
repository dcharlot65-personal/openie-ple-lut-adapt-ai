The final deliverable package has been generated, verified, and written to:

- **`/filesystem/final_batch4__mechanical_task3_ct_heat_lcc__blind/output/submission.zip`**

### Delivered Files Inside `output/submission.zip`
1. **`CT_SCHEDULE_CUP.dxf`**, **`CT_SCHEDULE_ANNEX.dxf`**, **`CT_SCHEDULE_LAB.dxf`** — Cooling tower schedules (`M-CTWR-SCHD`), roof support frame plan footprints (`M-CTWR-PLAN`) in the plan coordinates (feet) of `M-401 Revision C`, and title blocks (`G-TBLK`, Revision C).
2. **`CT_CALC_CUP.xlsx`**, **`CT_CALC_ANNEX.xlsx`**, **`CT_CALC_LAB.xlsx`** — Five-sheet calculation workbooks (`DesignPoint`, `OffDesign` with 180 scenario bins summing to 8,760 hours/yr, `WaterBalance`, `Energy`, and `LifeCycleCost`).
3. **`constraint_register.csv`** — 118-row requirement register citing only active, adopted project documents and clauses.
4. **`design_basis.md`** — Engineering design basis recording the governing criteria, conflict resolutions, calculation methods, margins, and governing constraints per plant.

---

### Summary of Key Results

#### 1. Conflict Resolutions (`DC-02` Paragraph 9.1)
- `CONFLICT 1: ADOPTED UFC 3-410-01 2-4.2.4 | SET ASIDE PBS-P100 5.3.1` (`DesignWetBulb_F = 80.0 °F` from 1.0% annual WB `75.0 °F + 5.0 °F`; failure-case `RedundancyWetBulb_F = 81.0 °F` per `PBS-P100 5.1.3` from 0.4% annual WB `76.0 °F + 5.0 °F`; `DryBulb996_F = 41.0 °F > 32.0 °F` so `BASINHEATER = NO`).
- `CONFLICT 2: ADOPTED UFM 3-230-13 1-2 | SET ASIDE UFC 3-230-13 1-1` (`UFM 3-230-13` (5 Feb 2026) and `WT-01` govern circulating water chemistry and Practical Scaling Index `PSI >= 5.60`).
- `CONFLICT 3: ADOPTED M-401 Revision C | SET ASIDE M-401 Revision B` (`M-401 Revision C` governs roof equipment zones and outdoor air intake locations).

#### 2. Plant Designs, Performance, Life-Cycle Cost, and Governing Constraints
| Parameter | `CUP` | `ANNEX` | `LAB` |
|---|---|---|---|
| **Selected Model & Cell Count** | `4 x CTX-0600-S` | `4 x CTX-0600-S` | `3 x CTX-0900-H` |
| **Design Flow (`GPMTOTAL` / per cell)** | `1,800.0 gpm` (`450.0 gpm`) | `1,800.0 gpm` (`450.0 gpm`) | `2,025.0 gpm` (`675.0 gpm`) |
| **Fan Motor / Eliminator / Material** | `20 hp` (`91.7%` TEFC 6-pole) / `DE-2` (`0.002%`) / `SS-304` | `20 hp` (`91.7%` TEFC 6-pole) / `DE-2` (`0.002%`) / `SS-304` | `20 hp` (`91.7%` TEFC 6-pole) / `DE-2` (`0.002%`) / `SS-304` |
| **Reset Schedule (`CWSMIN` / `CWSOFFSET`)** | `67.0 °F` / `11.0 °F` | `79.5 °F` / `11.8 °F` | `58.0 °F` / `9.0 °F` |
| **Achieved Design `CWS_F` / `CWR_F`** | `85.36 °F` / `98.02 °F` | `85.69 °F` / `99.38 °F` | `85.99 °F` / `100.58 °F` |
| **Achieved Design `Range_F` / `Approach_F`** | `12.66 °F` / `5.36 °F` | `13.68 °F` / `5.69 °F` | `14.60 °F` / `5.99 °F` |
| **Scheduled `CWSDESIGN` / `APPROACHDESIGN`** | `86.00 °F` / `6.00 °F` | `86.50 °F` / `6.50 °F` | `86.80 °F` / `6.80 °F` |
| **Redundancy Capacity vs. Block Load** | `897.72 tons` (`>= 820.0 tons`) | `928.08 tons` (`>= 880.0 tons`) | `1,182.27 tons` (`>= 1,070.0 tons`) |
| **Cycles of Concentration (`COC` / `MaxAllowableCOC`)** | `4.14` / `4.1421` (`PSI = 5.6004`) | `4.00` / `4.0009` (`PSI = 5.6002`) | `3.87` / `3.8795` (`PSI = 5.6019`) |
| **Annual Makeup (`SATURATED-EXIT`) vs. Allocation** | `9,652.93 kgal` (`<= 10,300 kgal`) | `12,575.38 kgal` (`<= 12,600 kgal`) | `16,939.47 kgal` (`<= 17,400 kgal`) |
| **Annual Plant Energy (`AnnualPlantEnergy_kWh`)** | `2,130,932.41 kWh` | `3,598,736.82 kWh` | `3,171,367.23 kWh` |
| **Peak Coincident Demand vs. MCC Spare** | `513.05 kW` (`<= 528.00 kW`) | `571.88 kW` (`<= 590.00 kW`) | `635.12 kW` (`<= 641.14 kW`) |
| **Initial Investment (`Investment_USD`)** | `$786,200.00` | `$786,200.00` | `$926,220.00` |
| **Life-Cycle Cost (`LCC_USD`)** | `$5,648,090.97` | `$7,644,266.58` | `$7,771,569.90` |
| **Basic Design LCC (`BasicDesignLCC_USD`)** | `$5,893,250.42` | `$7,903,855.92` | `$8,065,450.49` |
| **Life-Cycle Net Savings (`NetSavings_USD`)** | **`$245,159.45`** | **`$259,589.34`** | **`$293,880.59`** |
| **Governing Constraint (Relative Margin)** | `structural capacity (0.0250)` | `water allocation (0.0020)` | `electrical capacity (0.0094)` |