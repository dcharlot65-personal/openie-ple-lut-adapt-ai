The phased data-center campus 3D BIM model has been designed, verified against all 17 binding requirements in the Development Standards and Conditions of Approval (`brief_document`) and the IFC4 contract (`docs/ifc_contract.md`), and written to:

- **Deliverable Path**: `/app/files/frontier__DCBim__p6_002/submission/model.ifc`

### Summary of Campus Design & Key Results

#### 1. Building Program & 3D Extruded Footprints (`IfcBuilding` + `DCD_Layout`)
| `LayoutId` | `LayoutType` | `Phase` | Footprint Coordinates `(x, y)` [m] | Footprint Area [m²] | Aspect Ratio | Height [m] | Storeys (`Elevation` [m]) | `GrossFloorAreaM2` [m²] |
|---|---|---|---|---|---|---|---|---|
| `DH_P1` | `data_hall` | 1 | `rect(106, 21, 182, 81)` | 4,560.0 (`>= 4,500`) | 1.27 (`<= 2.5`) | 9.0 | 2 (`0.0, 4.5`) | 9,120.0 (`>= 7,200`) |
| `DH_P2` | `data_hall` | 2 | `rect(92, 192, 168, 252)` | 4,560.0 (`>= 4,500`) | 1.27 (`<= 2.5`) | 9.0 | 2 (`0.0, 4.5`) | 9,120.0 (`>= 7,200`) |
| `SUB` | `substation` | 1 | `rect(192, 169, 245, 189)` | 1,060.0 (`>= 1,000`) | 2.65 | 5.4 | 1 (`0.0`) | 1,060.0 |
| `CTP` | `cooling_plant` | 1 | `rect(198, 196, 243, 214.5)` | 832.5 (`>= 800`) | 2.43 | 3.5 | 1 (`0.0`) | 832.5 |
| `GEN` | `generator_yard` | 1 | `rect(198, 243.5, 231, 260)` | 544.5 (`>= 500`) | 2.00 | 3.5 | 1 (`0.0`) | 544.5 |
| `BRM` | `berm` | 1 | `[(189,190.5),(246,190.5),(246,194.5),(195,194.5),(195,261),(189,261)]` | 627.0 (`>= 300`) | 1.24 | 5.4 | 1 (`0.0`) | 627.0 |
| `RET` | `stormwater_retention` | 1 | `rect(20, 21, 68, 71)` | 2,400.0 (`>= 100`) | 1.04 | 0.0 (`z=-0.3..0.0`) | 1 (`0.0`) | 2,400.0 |

#### 2. Networks & Connectivity Graph (`IfcSite` -> `DCD_Networks`)
- **Road Network**:
  - `road_p1` (`phase: 1`, `width_m: 6.0`): `[[184.0, 0.0], [184.0, 235.0]]` (`235.00 m`), entering from a single curb cut at `(184.0, 0.0)` on the south frontage (`frontage_edge: [0]`) and running through the upland corridor between `WET1` (`24.0 m` clearance) and `WET2` (`16.0 m` clearance) within `18.0 m` of all occupied and hazardous buildings (`DH_P1: 2.0 m`, `SUB: 8.0 m`, `CTP: 14.0 m`, `GEN: 16.38 m`, `DH_P2: 16.0 m`).
  - `road_p2` (`phase: 2`, `width_m: 6.0`): `[[184.0, 222.0], [176.0, 222.0]]` (`8.00 m`), providing direct Phase 2 branch access (`8.0 m` to `DH_P2`).
- **Medium-Voltage (`mv_power`) Network & Graph**:
  - `mv_util` (`phase: 1`): `[[320.0, 195.0], [246.0, 168.0], [191.0, 168.0]]` (`133.78 m`, `0.0 m` from utility entry and `1.41 m <= 5.0 m` from `SUB`).
  - `mv_p1` (`phase: 1`): `[[191.0, 168.0], [182.0, 82.0], [168.0, 82.0]]` (`100.47 m`, `1.00 m <= 5.0 m` from `DH_P1`).
  - `mv_p2` (`phase: 2`): `[[191.0, 168.0], [169.0, 192.0]]` (`32.56 m`, `1.00 m <= 5.0 m` from `DH_P2`).
  - All utility segments are completely disjoint (`distance >= 1.00 m`) from all building footprints across all phases.

#### 3. Verification of All 17 Binding Requirements
1. **Program & Placement (1.0 / A.1 / A.3)**: All 7 buildings present with required footprints and aspect ratios; `DH_P1` in the southern area (`y <= 81`) and `DH_P2` in the northern area (`y >= 192`).
2. **Height Cap (2.2 / A.4)**: Max building height is `9.0 m <= 13.8 m`.
3. **Storeys, GFA & Floor-to-Floor Height (A.1 / A.3 / A.5)**: `GFA = footprint_area * storeys`; floor-to-floor heights (`4.5 m`, `5.4 m`, `3.5 m`) all within `[3.2, 5.5] m`.
4. **Lot-Line Setback (2.3)**: Minimum setback across all buildings is `19.0 m >= 18.0 m` (`20.0 m` for non-exempt buildings).
5. **Lot Coverage (2.5)**: Building footprints (excluding `RET` and `BRM`) total `6,997.0 m²` (`7.81% <= 15.1%`) in Phase 1 and `11,557.0 m²` (`12.90% <= 15.1%`) in Phase 1+2.
6. **Fire Apparatus Access Road (3.1 / Schedule C)**: Continuous `6.0 m`-wide road network from the entrance within `18.0 m` of all occupied/hazardous structures (`max distance = 16.38 m <= 18.0 m`).
7. **Hazardous-Use Separation (3.2 / Schedule B)**: `GEN` (`Class H-1`) is separated by `>= 29.0 m >= 28.0 m` from all occupied structures (`29.0 m` to `CTP`, `30.0 m` to `DH_P2`, `54.5 m` to `SUB`, `163.3 m` to `DH_P1`).
8. **Designated Frontage Entrance (3.3 / 8.4)**: Single vehicular entrance at `(184.0, 0.0)` on the south frontage (`y = 0`); no secondary curb cuts.
9. **Wetland `WET2` Exclusion & Buffer (4.1)**: Minimum clearance to `WET2` is `9.00 m >= 8.0 m` for all buildings and `16.00 m >= 8.0 m` for roads.
10. **Wetland `WET1` Exclusion & Buffer (4.4)**: Minimum clearance to `WET1` is `9.00 m >= 8.0 m` for all buildings and `24.00 m >= 8.0 m` for roads.
11. **Stormwater Retention Sizing (4.2)**: `RET` area (`2,400.0 m²`) is `28.55% >= 11.8%` of Phase 1 impervious area (`8,407.0 m²`) and `18.44% >= 11.8%` of total impervious area (`13,015.0 m²`).
12. **Acoustic Limit at Receptors (5.1 / A.6)**: Both `GEN` (`106.0 dB`) and `CTP` (`100.0 dB`) have their 3D sightlines to `R1 = (-25, 140)` and `R2 = (160, -30)` intercepted by `BRM` (`5.4 m` height) and `SUB` (`5.4 m` height), providing `10 dB` insertion loss; cumulative sound level is `37.96 dB(A)` at `R1` and `38.92 dB(A)` at `R2` in Phase 1, and `38.34 dB(A)` at `R1` and `38.93 dB(A)` at `R2` in Phase 1+2 (`<= 42.35 dB(A)`).
13. **Visual Screening of Generator Yard (5.2 / A.2)**: `GEN` (`3.5 m` height) is 100% visually screened in 3D from both `R1` and `R2` (viewer eye height `1.7 m`) by `BRM` (`5.4 m` height) and `SUB` (`5.4 m` height).
14. **MV Distribution & Connectivity Graph (6.2 / 6.3 / 8.1 / 8.2 / 8.3)**: Continuous MV distribution from `[320, 195]` through `SUB` to `DH_P1` and `DH_P2`, with all segment lengths `>= 14.0 m >= 0.5 m`, join tolerance `0.0 m <= 2.0 m`, endpoint distances `<= 1.41 m <= 5.0 m`, and routing length (`234.24 m` in Phase 1; `266.80 m` in Phase 1+2) exceeding the straight-line distance to the furthest served building (`227.40 m` to `DH_P1` centroid).
15. **Total Design-to-Cost Cap (6.4)**: Total weighted network length = `1.0 × 266.80 + 0.3 × 243.00 = 339.70 <= 473.0` (and `115.0` below `reference_cost = 454.7`).
16. **Phase 1 Design-to-Cost Cap (7.1)**: Phase 1 weighted network length = `1.0 × 234.24 + 0.3 × 235.00 = 304.74 <= 314.0`.
17. **Phasing Standalone Compliance & Non-Interference (7.3 / 7.4 / 7.5)**: Phase 1 standalone satisfies all requirements independently, and zero utility segments pass beneath or touch any building footprint.