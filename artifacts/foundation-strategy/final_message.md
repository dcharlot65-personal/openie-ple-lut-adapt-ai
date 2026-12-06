The Phase 1 foundation design and ground-improvement optimization package for the **Cattail Run Data Campus (`CR-P1` … `CR-P6`)** has been completed, verified, and written to:

* **`/filesystem/dc_structural__foundation_strategy__blind/output/submission.zip`**

### 1. Archive Contents (at Root of `output/submission.zip`)
1. **`foundation_geometry.json`** — Complete Revit BIM parameter file conforming to `AV-CR-2604_BIM_parameter_standard.md` (Rev. 2) for all 6 pads and 36 foundations (`F1`–`F5` isolated column footings and `W1` continuous shear-wall footing per pad).
2. **`ground_improvement_plan.json`** — Rammed aggregate pier (RAP) ground-improvement programme conforming to the BIM parameter standard (`stress_concentration_ratio_ns = 10.0`, `pier_diameter_in = 30`, `rigs_mobilised = 2`, `mobilisation_cost_usd = 80000.0`, `rig_assignments`, `modulus_tests`, and per-pad `stiffness_modulus_pci`, `treatment_depth_ft`, and `total_pier_lf`).
3. **`foundation_schedule.xlsx`** — 36-row foundation schedule populated on `AV-CR-2604_foundation_schedule_TEMPLATE.xlsx` in exact agreement with `foundation_geometry.json`.
4. **`foundation_feasibility_matrix.md`** — Pad-by-pad and foundation-by-foundation feasibility and cost optimization matrix comparing unimproved spread footings (`SPREAD`) against RAP-supported spread footings (`IMPROVED_SPREAD`), including all bearing, total/differential settlement, shear-wall stability, concrete durability, and reinforcement checks.
5. **`constraint_register.xlsx`** — 60-row requirement register populated on `constraint_register_template.xlsx` covering all 22 HARD and 10 SOFT requirement families with exact document, section, table, and equation citations, plus explicit `SET_ASIDE` resolutions for all 8 cancelled/superseded/inapplicable documents.
6. **`design_basis.md`** — Design basis opening with the required fenced ` ```json ` summary block followed by the complete engineering narrative.

---

### 2. Key Engineering Results & Campus Programme Summary

* **Frost Protection & Bearing Depth**:
  * Nearest NOAA/NCEI station: **`USC00444909 LINCOLN, VA`** (`39.1156°N, 77.7169°W`).
  * Governing **`1981-2010`** 100-year return-period air-freezing index: **`556 °F-days`** ($> 500\text{ °F-days}$ threshold per Loudoun County AHJ Amendment Letter `LC-BD-26-0774` Amendment 3 and `RFI-007`) $\implies$ **`frost_depth_in = 42 in`** (`3.5 ft`).
  * Superseded `1951-1980` product (`416 °F-days` $\to 30\text{ in}$) set aside. All 36 foundations across all 6 pads are founded at **`bearing_depth_in = 42 in`** in **`Stratum I`**, eliminating construction dewatering across the entire campus (`dewatering_days = 0`).

* **Pad-by-Pad Strategy, Durability, Governing Constraints & Costs**:

| Pad ID | Building (UFC 3-220-01 Table 2-3 Class) | Bearing FS | Governing $\text{SO}_4$ / Exposure Classes | Concrete ($f'_c$ / max $w/cm$) | Governing Constraint | `SPREAD` Cost (USD) | `IMPROVED_SPREAD` Direct Cost (USD) | Selected Decision | Selected Direct Cost (USD) |
|---|---|---:|---|---|---|---|---:|---:|---|---:|
| **`CR-P1`** | Data Hall 1 (`Light Industrial, Public`) | 3.5 | `0.14%` (`F1, S1, W1, C1`) | `4000 psi` / `0.50` | `BEARING` | $310,665.25 | $80,920.72 | **`IMPROVED_SPREAD`** | **$80,920.72** |
| **`CR-P2`** | Data Hall 2 (`Light Industrial, Public`) | 3.5 | `0.23%` (`F1, S2, W1, C1`) | `4500 psi` / `0.45` | `BEARING` | $353,595.82 | $87,446.43 | **`IMPROVED_SPREAD`** | **$87,446.43** |
| **`CR-P3`** | Electrical Yard Building (`Light Industrial, Public`) | 3.5 | `0.07%` (`F1, S0, W1, C1`) | `4000 psi` / `0.50` | `SETTLEMENT` | $31,458.69 | $54,343.60 | **`SPREAD`** | **$31,458.69** |
| **`CR-P4`** | Admin & Operations Building (`Apartments, Office`) | 3.0 | `0.11%` (`F1, S1, W1, C1`) | `4000 psi` / `0.50` | `BEARING` | $58,913.93 | $45,462.78 | **`IMPROVED_SPREAD`** | **$45,462.78** |
| **`CR-P5`** | Logistics & Spares Warehouse (`Warehouse`) | 2.5 | `0.05%` (`F3, S0, W1, C1`) | `5000 psi` / `0.40` | `BEARING` | $17,380.55 | $35,901.08 | **`SPREAD`** | **$17,380.55** |
| **`CR-P6`** | Data Hall 3 (`Light Industrial, Public`) | 3.5 | `0.26%` (`F1, S2, W1, C1`) | `4500 psi` / `0.45` | `BEARING` | $390,298.15 | $84,254.15 | **`IMPROVED_SPREAD`** | **$84,254.15** |

* **Ground-Improvement & Campus Mobilisation Programme**:
  * **Improved Pads (`4`)**: `["CR-P1", "CR-P2", "CR-P4", "CR-P6"]` (`745 LF`, `771 LF`, `416 LF`, and `763 LF` of 30-in diameter rammed aggregate piers; pad treatment depths `9 ft`, `10 ft`, `8 ft`, and `11 ft`; 1 modulus verification test per improved pad).
  * **Rigs Mobilised (`2`)**: `RIG-1` serves `["CR-P1", "CR-P2"]` and `RIG-2` serves `["CR-P4", "CR-P6"]` at `$40,000/rig` = **`$80,000.00`** mobilisation cost.
  * **Total Optimized Campus Programme Cost**: **`$426,923.32`** (`$346,923.32` direct pad costs + `$80,000.00` rig mobilisation).