The roof deck design package for **DC-2 Helena Data Centre — Building A** has been completed, verified across all ten design scenarios (`S01`–`S10`), and written to:

* **Deliverable Path:** `/filesystem/final_batch4__structural_task7_roof_deck_design__blind/output/submission.zip`
  * `deck_design.xlsx` (`Zones`, `DesignBasis`, `Drifts`, `CalcSummary`, `Diaphragm`, `BOM`)
  * `roof_deck_plan.dxf` (`S-DECK-ZONE`, `S-DECK-TEXT`, `S-FRAMING`, `S-OPENING`, plus structural framing/grid layers)
  * `constraint_register.xlsx` (`Register` sheet with 54 verified governing requirement entries)
  * `design_basis.md` (engineering narrative of governing documents, loads, diaphragm analysis, and zoning optimization)

---

### Key Engineering Results

1. **Governing Document Hierarchy & Procurement (`T-118`, `DC2-A-STR Rev C`, `EOR-DC-RD-01 Rev 2`, `OBD-DC2-A Rev A`):**
   - Geometry of record is taken from the coordinated IFC model **`DC2-A-STR_Roof_Structure_Model_RevC.ifc`** and current drawings **`S-101 Rev 3`**, **`A-201 Rev C`**, and **`M-401 Rev C`**, superseding `A-201 Rev B` (which showed screen wall `SCR-N` in an earlier location) and `EOR-DC-RD-01 Rev 1`.
   - Framed roof openings `RO-1` ($[96, 108] \times [48, 60]\text{ ft}$), `RO-2` ($[132, 144] \times [120, 132]\text{ ft}$), and `RO-3` ($[180, 210] \times [60, 84]\text{ ft}$) are framed out and excluded from the deck zones per **29 CFR 1926.754(e)(3)** and **`EOR-DC-RD-01 Rev 2` Clause 10.4.2**, leaving $42,192\text{ sf}$ ($1,172$ cells of $6\text{ ft} \times 6\text{ ft}$) of decked roof area.
   - Per **`OBD-DC2-A Rev A` Section 5** and **`Deck_Stock_Availability_2026-07.xlsx`**, 16 ga deck requires a 14-week mill order exceeding the 9-week release-to-site limit and is excluded; 22 ga (2 weeks) and 18 ga (4 weeks) are available ex-stock.

2. **Design Basis (`DesignBasis` & `Drifts` Sheets):**
   - **Snow & Live Loads:** $p_g = 63.0\text{ psf}$ (`SNOW-2026-014 Rev 0`), $C_e = 0.90$, $C_t = 1.0$, $I_s = 1.10 \implies p_f = 43.66\text{ psf}$, $\gamma = 22.19\text{ pcf}$, $h_b = 1.968\text{ ft}$; unreduced roof live load $L_r = 20.0\text{ psf}$ (**UFC 3-301-01 Table E-1** & **`EOR-DC-RD-01 Rev 2` Clause 4.2**, $A_t = 18\text{ sq ft} \le 200\text{ sq ft}$).
   - **Governing Snow Drifts (`Drifts` Sheet):**
     - `MEP-PH-1` Face `W`: $p_d = 104.28\text{ psf}$, $x \in [60.0, 41.20]\text{ ft}$
     - `SCR-N` Face `S`: $p_d = 98.17\text{ psf}$, $y \in [162.0, 144.30]\text{ ft}$
     - `PARAPET` Face `N`: $p_d = 34.01\text{ psf}$, $y \in [180.0, 167.74]\text{ ft}$
     - `RTU-1` Face `E`: $p_d = 98.17\text{ psf}$, $x \in [36.0, 53.70]\text{ ft}$
   - **Wind & Seismic Parameters:** $q_h = 29.93\text{ psf}$ ($V = 115\text{ mph}$, Exposure C, $h = 32\text{ ft}$), C&C edge width $a = 12.8\text{ ft}$, $V_{wx} = 118.0\text{ kip}$, $V_{wy} = 152.0\text{ kip}$; $S_{DS} = 0.44$, $I_e = 1.25$, $R = 3.25$, $w_{px} = 18.0 + 0.20(43.659) = 26.73\text{ psf}$, $F_{px} = 195.43\text{ kip}$, and diaphragm classification `SEMI-RIGID`.

3. **Zoning Schedule & Demand/Capacity Summary (`Zones` & `CalcSummary` Sheets — 4 Zones, 14 Rectangles, 2 Gages, 3 Patterns):**
   - **`Z1` (`22 ga`, `36/7`, `SCREW-10`, `3`/span — 1 rectangle, $6,840\text{ sf}$):** Governing scenario `S04` ($D/C = 0.8009$); shear $304.75 / 496.30\text{ plf}$, gravity $84.90 / 106.00\text{ psf}$, net uplift $26.81 / 57.94\text{ psf}$.
   - **`Z2` (`22 ga`, `36/9`, `SCREW-10`, `3`/span — 3 rectangles, $8,928\text{ sf}$):** Governing scenario `S04` ($D/C = 0.9765$); shear $523.86 / 569.80\text{ plf}$, gravity $103.51 / 106.00\text{ psf}$, net uplift $68.71 / 74.50\text{ psf}$.
   - **`Z3` (`18 ga`, `36/7`, `SCREW-10`, `3`/span — 7 rectangles, $13,248\text{ sf}$):** Governing scenario `S02` ($D/C = 0.9093$); shear $615.41 / 742.70\text{ plf}$, gravity $160.94 / 177.00\text{ psf}$, net uplift $67.90 / 93.14\text{ psf}$.
   - **`Z4` (`18 ga`, `36/9`, `SCREW-10`, `5`/span — 3 rectangles, $13,176\text{ sf}$):** Governing scenario `S04` ($D/C = 0.8881$); shear $938.29 / 1,225.70\text{ plf}$, gravity $157.20 / 177.00\text{ psf}$, net uplift $94.90 / 119.75\text{ psf}$.

4. **Semi-Rigid Diaphragm Response (`Diaphragm` Sheet) & BOM (`BOM` Sheet):**
   - **`S05` (Wind X):** $q_{\max} = 362.36\text{ plf}$, $\delta_{\max} = 0.514\text{ in}$, chord $= 10.89\text{ kip}$, collector $= 14.65\text{ kip}$ (`SEMI-RIGID`)
   - **`S06` (Wind Y):** $q_{\max} = 716.31\text{ plf}$, $\delta_{\max} = 1.072\text{ in}$, chord $= 27.78\text{ kip}$, collector $= 16.99\text{ kip}$ (`SEMI-RIGID`)
   - **`S07` (Seismic X):** $q_{\max} = 606.35\text{ plf}$, $\delta_{\max} = 0.862\text{ in}$, chord $= 18.20\text{ kip}$, collector $= 27.94\text{ kip}$ (`SEMI-RIGID`)
   - **`S08` (Seismic Y):** $q_{\max} = 938.29\text{ plf}$, $\delta_{\max} = 1.397\text{ in} \le 1.60\text{ in}$, chord $= 35.85\text{ kip} \le 38.0\text{ kip}$, collector $= 22.55\text{ kip}$ (`SEMI-RIGID`)
   - **`S10` (Seismic X, $\Omega_0 = 2.0$):** $q_{\max} = 606.35\text{ plf}$, $\delta_{\max} = 0.862\text{ in}$, chord $= 18.20\text{ kip}$, amplified collector $= 55.89\text{ kip} \le 58.0\text{ kip}$ (`SEMI-RIGID`)
   - **BOM & Installed Cost:** $15,768\text{ sf}$ of 22 ga deck, $26,424\text{ sf}$ of 18 ga deck, $18,864\text{ ea}$ support fasteners (`HX-12`), and $8,496\text{ ea}$ sidelap connectors (`SCREW-10`), for a total installed cost of **$221,163.28** ($200,123.28 direct material/fasteners + $21,040.00 indirect set-up).