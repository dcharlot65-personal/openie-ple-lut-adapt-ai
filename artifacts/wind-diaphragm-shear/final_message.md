The delegated lateral design submittal package for **Building A2** at the Northern Divide Data Campus (Lewis and Clark County, Montana) has been generated, verified, and written to:

- **`/filesystem/final_batch4__structural_task5_wind_diaphragm_shear__blind/output/submission.zip`**

containing the five required deliverables:
1. **`lateral_schedule.xlsx`** — all nine required worksheets (`DeckZones`, `ChordSchedule`, `Piers`, `ShearWalls`, `Diaphragm`, `Chords`, `Drift`, `Convergence`, `Cost`) populated at mesh refinement level `L2` ($H = 5.0\text{ ft}$).
2. **`diaphragm_plan.dxf`** — plan drawing in building grid feet ($X$ east, $Y$ north, origin at SW corner) containing all seven required layers (`S-DIAP-SHEAR`, `S-DIAP-ZONE`, `S-WALL-REAC`, `S-CHRD`, `S-COLL`, `S-ANNO-TEXT`, `S-GRID`), explicitly depicting and labelling both `TRANSVERSE` and `LONGITUDINAL` directions and stating on the drawing face that all shown loads are `ASD`.
3. **`constraint_register.xlsx`** — worksheet `Register` (`document, clause, requirement, value, units, items`) indexing 59 rows across the active governing documents in the corpus with zero citations to superseded or other-building documents.
4. **`calculations.pdf`** — 5-page $8\frac{1}{2}\times 11\text{ in}$ portrait calculation package covering wind velocity pressure & patch take-off, precast pier stiffnesses, Verification Example `VE-1` benchmark verification (`EOR-NDDC-A2-S01 Rev 2` Cl. 9.8), mesh convergence (`L1`, `L2`, `L3`), deck zone checks, chord/collector checks, connection checks (`E1`, `B1`, `T1`), drift checks, and installed cost breakdown.
5. **`design_basis.md`** — design basis narrative containing the two required tables (`Spec 01 33 00` Cl. 1.6) and prose resolution of every document conflict.

---

### Key Engineering Results

- **Governing Wind & Site Parameters (`NDDC-AHJ-014`, `EOR-NDDC-A2-S01 Rev 2`, `WT-2026-07`, `TS-2026-02`, `ALTA-2025-77`)**:
  - Risk Category III, $V = 115\text{ mph}$ (3-s gust), Exposure C, $K_d = 0.85$, $K_{zt} = 1.19$, finished floor elevation $z_g = 3,940.0\text{ ft}$ NAVD 88 ($K_e = 0.8671$), ASD factor $0.6W$ ($0.6D + 0.6W$ for panel overturning).
  - Velocity pressures: $q_h(28.0\text{ ft}) = 28.43\text{ psf}$, typical parapet $q_p(31.0\text{ ft}) = 29.05\text{ psf}$, north mechanical screen wall $q_p(36.0\text{ ft}) = 29.98\text{ psf}$ (`SR-2026-118` Cl. 5.2, panels `N108–N111`).
- **As-Built Pier Take-Off (`NDDC-A2_Federated_Model_2026.ifc`, `SR-2026-118`, `PC-S02 Rev 2`)**:
  - 63 precast panels ($f'_c = 5,000\text{ psi}$, $E_c = 4,030\text{ ksi}$, $G = 1,612\text{ ksi}$, $h = 28.0\text{ ft}$) and 11 openings across wall lines `S`, `E`, `N1`, `W`, `N2`, `E2`.
  - Field-cut opening in panel `S14` ($s = 194.5\text{ ft}$ to $202.5\text{ ft}$) leaves a $2.5\text{ ft}$ west leg ($k = 5.7029\text{ kip/in}$, retained) and a $1.5\text{ ft}$ east leg ($< 2.0\text{ ft}$, neglected per Cl. 5.4), giving **73 active piers**.
- **2D Orthotropic Q4 Membrane Analysis & Convergence (`EOR-NDDC-A2-S01 Rev 2` Cl. 9)**:
  - Exact agreement with Verification Example `VE-1` (`240` elements / `273` nodes, $10.00\text{ kips}$ reactions, $185.2\text{ plf}$ max unit shear, $2.57\text{ kips}$ max chord force, $0.1669\text{ in}$ max displacement).
  - Mesh convergence on Building A2: key reaction on wall line `W` in scenario `W01` is $68.187\text{ kips}$ (`L1`), $68.423\text{ kips}$ (`L2`), and $68.462\text{ kips}$ (`L3`), a $0.06\%$ change between `L2` and `L3` ($\le 5\%$ limit).
  - Governing shear wall reactions at `L2`: `S` = $61.363\text{ kips}$ (`W07`), `E` = $51.404\text{ kips}$ (`W10`), `N1` = $49.144\text{ kips}$ (`W07`), `W` = $68.423\text{ kips}$ (`W01`), `N2` = $18.234\text{ kips}$ (`W03`), `E2` = $47.498\text{ kips}$ (`W01`).
- **Deck, Chord/Collector, Connection, Drift & Cost Summary**:
  - **Roof Deck (`CDS-B36`)**: 3 distinct deck types ($\le 4$ limit): `D22-36/4-2` in `Z21, Z22, Z23, Z31, Z42` ($17,400\text{ sf}$, with $G' = 20.47\text{ kip/in}$ in `Z22` for $4\text{ ft}$ span), `D22-36/7-2` in `Z12, Z32` ($6,800\text{ sf}$), and `D22-36/7-4` in `Z11, Z13, Z33, Z41, Z43` ($15,400\text{ sf}$) — **$138,516.00**.
  - **Chords & Collectors (`KRS-CH`)**: `PL4x3/8` on `C-S`, `PL12x3/4` on `C-E2`, and `PL3x3/8` on `C-N1, C-N2, C-E, C-W, K-N2, K-E2, O-S, O-N, O-W, O-E` ($6,354.60\text{ lb}$ at $\$2.85/\text{lb}$) — **$18,110.62**.
  - **Connections (`KRS-CN`)**: 139 Type `E1` embeds ($\$25,715.00$), 17 Type `T1` tie-downs ($\$41,650.00$), and all 63 panels within Type `B1` base shear capacity (max $13.83\text{ kips} \le 14.00\text{ kips}$ on `E201`).
  - **Serviceability (`OBD-NDDC-A2` Cl. 4.4, `EOR-NDDC-A2-S01` Cl. 8)**: Max relative diaphragm deflection is $0.2836\text{ in}$ ($X$) and $0.5233\text{ in}$ ($Y$), both $\le 0.55\text{ in}$.
  - **Total Installed Cost**: **$223,991.62** ($\le \$310,000$ cap).