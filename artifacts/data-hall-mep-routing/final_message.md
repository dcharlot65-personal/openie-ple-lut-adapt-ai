### Summary of Delivered Files & Key Results

#### 1. Delivered Files
- **`/app/files/dc_model__hall_seed000_d000__mep_routing/output/solution.py`** (`34,504 bytes`): Self-contained, deterministic Python script using `ifcopenshell==0.8.4` and `numpy` that builds the complete IFC4 coordination model from baked-in drawing literals and writes the output IFC4 model to `sys.argv[1]` (default `output/model.ifc`), along with the drawing reconciliation log (`output/reconciliation.json`). Runs headless in `~1.3 s` (`< 300 s` limit).
- **`/app/files/dc_model__hall_seed000_d000__mep_routing/output/model.ifc`** (`265,638 bytes`): Complete IFC4 coordination model containing all `236` background elements and `32` overhead MEP route segments across the three distribution systems (`CT-01`, `BW-01`, `CHW-01`), validated with `ifcopenshell.validate(..., express_rules=True)` (**`0` errors**).
- **`/app/files/dc_model__hall_seed000_d000__mep_routing/output/reconciliation.json`** (`4,716 bytes`): Drawing-note reconciliation log documenting the coordinate datum, dimensions, clearances, and code constraints extracted from sheets `A-101`, `A-301`, `A-601`, `A-602`, `M-101`, `E-101`, and `F-101` and how each was applied.

---

#### 2. Coordination Background Summary (`236` Elements)
- **Spatial Hierarchy & Units**: `IfcProject` (`MILLIMETRE` length unit) $\rightarrow$ `IfcSite` $\rightarrow$ `IfcBuilding` $\rightarrow$ `IfcBuildingStorey` (`"Data Hall"`, `Elevation = 0.0`), with origin `(0, 0, 0)` at the South-West corner of the finished floor (`+X` East `0..27000 mm`, `+Y` North `0..21000 mm`, `+Z` Up `-600..+3600 mm`) and 2D profile points only.
- **Access Floor (`1` `IfcSlab`, `PredefinedType="BASESLAB"`)**: `27000 × 21000 × 35 mm` at `Z = -35..0 mm`.
- **Structural Columns (`6` `IfcColumn`)**: `600 × 600 × 3600 mm` (`Z = 0..+3600 mm`) on a `3 × 2` grid at `X in [8400, 16800, 25200] mm`, `Y in [8400, 16800] mm`.
- **Server Racks (`128` `IfcFurniture`, `PredefinedType="USERDEFINED"`, `ObjectType="Rack"`)**: `119` Type `C1` (`600 × 1200 × 2000 mm`) and `9` Type `N1` (`800 × 1200 × 2000 mm`) across Rows `A–F` (`Y = 3000, 6000, 8400, 11400, 13800, 16800 mm`), with `Pset_DCM_Rack` (`RackRow`, `PowerCapacity_kW = 8.0`, `Facing = "SOUTH"` on Rows A, C, E and `"NORTH"` on Rows B, D, F).
- **CRAH Units (`22` `IfcUnitaryEquipment`, `ObjectType="CRAH"`)**: `18` in-row units (`600 × 1200 × 2000 mm`, `50 kW`, `11000 m³/h`) + `4` South-perimeter units (`CRAH-S1..S4`, `1800 × 900 × 2000 mm`, `100 kW`, `20000 m³/h`, `Facing = "NORTH"` at `X = 1500, 9900, 17700, 26100 mm; Y = 450 mm`) with `Pset_DCM_CRAH`.
- **PDU Units (`6` `IfcElectricDistributionBoard`, `ObjectType="PDU"`)**: `PDU-01..PDU-06` (`750 × 800 × 1800 mm`, `225 kVA`) at the East end of Rows `A–F` with `Pset_DCM_PDU`.
- **Cold Aisle Containment (`2` `IfcBuildingElementProxy`, `ObjectType="ColdAisleContainment"`)**: `CAC-BC` (`Y = 7200 mm`) and `CAC-DE` (`Y = 12600 mm`) roof panels (`18000 × 1200 × 50 mm` at `Z = 2000..2050 mm`).
- **Sprinkler Grid (`79` `IfcFireSuppressionTerminal`, `PredefinedType="SPRINKLER"`)**: `63` ceiling heads (`9 × 7` grid at `3000 mm` spacing, `X = 1500..25500 mm, Y = 1500..19500 mm, Z = 3140..3340 mm`) and `16` in-aisle heads (`8 × 2` grid beneath `CAC-BC` and `CAC-DE` at `X = 2400..19200 mm, Y = 7200 & 12600 mm, Z = 1950..2150 mm`).

---

#### 3. Overhead MEP Routing & Verification Results (`32` Segments)
| Service System | IFC Class / PredefinedType | Cross-Section (`W × H`) | Centerline Tier `Z` (`Z` Band) | Segments | Total Length | Row Coverage (`A–F`) |
|---|---|---|---|---|---|---|
| **`CT-01`** (Telecom Tray) | `IfcCableCarrierSegment` / `CABLETRAYSEGMENT` | `600.0 × 100.0 mm` | `+2650.0 mm` (`2600.0..2700.0 mm`) | `10` (`10/10` connected) | `116.96 m` | `91.3% – 100.0%` |
| **`CHW-01`** (Chilled Water) | `IfcPipeSegment` / `RIGIDSEGMENT` | `219.1 × 219.1 mm` (`168.3` OD + `2×25.4` insul.) | `+2850.0 mm` (`2740.45..2959.55 mm`) | `12` (`12/12` connected) | `144.89 m` | `92.4% – 100.0%` |
| **`BW-01`** (Power Busway) | `IfcCableCarrierSegment` / `CABLETRUNKINGSEGMENT` | `150.0 × 300.0 mm` | `+3155.0 mm` (`3005.0..3305.0 mm`) | `10` (`10/10` connected) | `120.88 m` | `96.7% – 100.0%` |

- **Clash Verification**: **`0` hard clashes (`> 2.0 mm` overlap)** between any route segment and any background element or other route segment (`1.000 mm` controlled joint overlap at segment connections).
- **Connectivity & Coverage**: All three services originate at the West wall entry `(X = 0, Y = 9900 mm)`, form single connected networks (`10/10`, `12/12`, `10/10`), cover **`91.3%–100.0%` (`>= 80%`)** of every rack row within `<= 1350 mm` (`<= 2500 mm`), and `CHW-01` passes within **`<= 1090.5 mm` (`<= 2500 mm`)** of all `22` CRAHs (including `0.0 mm` directly above `CRAH-S1..S4`).
- **Code Compliance & Diagnostics**:
  - **Headroom**: `100%` of route segments are in the overhead plenum (`Z_min = +2600.0 mm >= +2600.0 mm`; `0.0 m` in the clear-height band `0..2600 mm` and `0.0 m` below finished floor).
  - **Sprinkler Clearances**: Spine (`X = 3000 mm` / `2300 mm`) and row corridors (`Y = 3000, 6000, 9000..9750, 12000, 15000, 18000 mm`) run between the ceiling sprinkler rows (`Y = 1500..19500 mm`), so zero segments pass below any sprinkler head; `CT-01` centerline is `490.0 mm` (`> 460 mm`) below the ceiling deflectors (`Z = +3140 mm`), and `BW-01`/`CHW-01` maintain `>= 600.0 mm` and `>= 865.5 mm` (`>= 3 × W`) horizontal clearance from all ceiling heads.
  - **Tray–Busway Separation**: **`305.0 mm >= 300.0 mm`** clear vertical (`Z`) face-to-face separation everywhere (`505.0 mm` centerline separation), plus **`325.0 mm >= 300.0 mm`** clear horizontal (`X`/`Y`) face-to-face separation along all parallel spine and row runs.
  - **PDU Dedicated Space**: **`0` CHW pipes** above any PDU (`>= 1621.4 mm` horizontal clearance to the nearest PDU).