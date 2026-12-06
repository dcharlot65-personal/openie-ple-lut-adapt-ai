### Deliverable Summary

The turnover package for the Tull Creek Data Hall Process Cooling Water (PCW) pre-operational cleaning, flushing, passivation, and final fill campaign has been delivered to:

- **`/filesystem/final_batch4__mechanical_task5_pcw_flush_mop__blind/output/submission.zip`**

containing the seven required files:
1. **`flush_plan.csv`** — Stage-by-stage hydraulic, volume, displacement, water-source (`MAKEUP` and `CASCADE_FROM:<circuit>`), effluent routing (`SEWER`, `HAUL`, `NONE`), equipment bypass/strainer protection, and `RETAIN_AND_TOP_UP` turnover plan for circuits `C1` through `C8`.
2. **`chemistry_plan.csv`** — Chemical dosing schedule across `CHEM_CLEAN`, `PASSIVATE`, and `FINAL_FILL` for all eight circuits referenced to full system volume $V_s$, with active concentrations, product quantities, whole package counts, target pH bands, 14-day hold durations, and governing clauses (`VD-06 Rev B`, `UFC 3-230-13`, `Section 23 25 16`).
3. **`acceptance_matrix.csv`** — Complete turnover log verification matrix across all four acceptance gates (`INITIAL_FLUSH`, `DRAIN_RINSE`, `PASSIVATE`, `FINAL_FILL`) and circuit sample points (`SP-101`, `SP-201`, `SP-202`, `SP-301`, `SP-302`, `SP-401`, `SP-501`, `SP-601`).
4. **`schedule.csv`** — Resource-levelled commissioning schedule (`start_h`, `finish_h`, `predecessor_ids`, `skid_id`, `crew_id`, `water_draw_gal`) satisfying all milestone deadlines (`TM-1` at `144 h`, `TM-2` at `528 h`, `TM-3` at `1,056 h`, `TM-4` at `1,128 h`), cascade precedences (`RFI-014`), skid availability (`FS-1200-A` at `t >= 48 h`), and daily construction water limits (`SW-01` and `SI-04`).
5. **`resources.json`** — Complete resource accounting object (`skid_assignment`, `water_profile`, `discharge_profile`, `power_check`, `chemical_orders`, and `cost` with `total_usd`).
6. **`constraint_register.csv`** — Comprehensive register of applied requirements (`id, document, clause, requirement, value, items_bound`) citing only governing, adopted project documents and standards (`Section 23 25 16 Rev 2`, `Section 23 21 16 Rev 1`, `Section 01 91 13 Rev 1`, `UFC 3-230-13`, `29 CFR 1910.1200`, `SW-01..04`, `SI-04`, `VD-03`, `VD-04`, `VD-06 Rev B`, `CX-01..02`, `RFI-014`, `RFI-022`, `RFI-031`) and excluding all superseded/draft/non-adopted documents.
7. **`MOP.md`** — Method of Procedure and Engineering Design Basis detailing circuit boundaries, hydraulic/electrical verification, governing constraints and fractional margins `(limit - achieved) / limit` for each circuit, chemistry selection, cascade rinsing, resolution of document conflicts and defects, and the OSHA `29 CFR 1910.1200` Hazard Communication safety plan.

---

### Key Verified Engineering Results

| Circuit | Tie-In (Breaker) | Assigned Skid(s) | Gov. Seg (`ID`) | Flow $Q$ at $5.00\text{ fps}$ (GPM) | $\text{Re}$ ($68^\circ\text{F}$) | $H_{\text{req}}$ / $H_{\text{avail}}$ (ft w.c.) | Flush Vol $V_f$ (gal) | System Vol $V_s$ (gal) | Rinse Passes $n_r$ | Treatment Programme |
|---|---|---|---|---|---|---|---|---|---|---|
| **C1** | `TIE-01` (125 A) | `FS-1200-A` (1) | `1001` (`11.938"`) | `1,744.50` | `491,085` | `64.93` / `89.26` | `32,983.40` | `32,983.40` | `7` | Molybdate (`CL-100`, `PD-45`, `MO-500`) |
| **C2** | `TIE-02` (100 A) | `FS-1200-A` (1) | `2001` (`7.981"`) | `779.26` | `328,268` | `92.30` / `130.91` | `5,596.03` | `7,946.03` | `7` | Molybdate (`CL-100`, `PD-45`, `MO-500`) |
| **C3** | `TIE-03` (100 A) | `FS-600-A+FS-600-B` (2) | `2014` (`8.625"`) | `909.68` | `354,756` | `100.78` / `101.10` | `6,203.19` | `8,553.19` | `7` | Molybdate (`CL-100`, `PD-45`, `MO-500`) |
| **C4** | `TIE-04` (60 A) | `FS-600-A` (1) | `3001` (`6.065"`) | `449.94` | `249,461` | `94.09` / `101.82` | `5,956.64` | `8,536.64` | `9` | Molybdate-Azole (`CL-100`, `PD-45`, `MO-500`, `TA-90`) |
| **C5** | `TIE-05` (100 A) | `FS-1200-A` (1) | `3021` (`6.065"`) | `449.94` | `249,461` | `102.77` / `150.30` | `6,405.83` | `8,985.83` | `9` | Molybdate-Azole (`CL-100`, `PD-45`, `MO-500`, `TA-90`) |
| **C6** | `TIE-06` (60 A) | `FS-600-B` (1) | `4001` (`6.065"`) | `449.94` | `249,461` | `80.26` / `101.82` | `4,227.15` | `5,677.15` | `9` | Polysilicate-Azole (`CL-210`, `PD-45`, `PS-330`, `TA-90`) |
| **C7** | `TIE-07` (60 A) | `FS-600-A` (1) | `5001` (`5.047"`) | `311.57` | `207,588` | `87.31` / `119.09` | `4,085.96` | `6,035.96` | `9` | Molybdate-Azole (`CL-100`, `PD-45`, `MO-500`, `TA-90`) |
| **C8** | `TIE-08` (60 A) | `FS-600-B` (1) | `6001` (`4.026"`) | `198.26` | `165,592` | `92.63` / `128.56` | `5,790.75` | `5,790.75` | `6` | Polysilicate (`CL-210`, `PD-45`, `PS-330`) |

- **Hydrostatic Testing (`127.5 psig`, `2.0 h`):** Performed on `C3` (missing `TR-0414`), `C5` (untested), `C6` (untested), and `C7` (missing `TR-0418`); accepted on record for `C1` (`TR-0412`), `C2` (`TR-0413`), `C4` (`TR-0415`), and `C8` (`TR-0419`).
- **Cascade Rinse Chain:** `C1 -> C5 -> C3 -> C4 -> C8 -> C2 -> C6 -> C7` (non-increasing $V_f$ order, saving `38,265.55 gal` of makeup water and sewer effluent).
- **Water & Effluent Balance:** `672,717.54 gal` total makeup water drawn (`0.00 gal` trucked water); `539,925.14 gal` discharged to `SEWER` ($\le 540,000.00\text{ gal}$ permit cap, fractional margin `0.000139`); `48,283.45 gal` routed to `HAUL`; `84,508.95 gal` retained in `C1..C8` at turnover (`RETAIN_AND_TOP_UP`). Peak sewer discharge flow regulated to `320.0 GPM <= 350.0 GPM`.++++-] Tardigrade=]!}