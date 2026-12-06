#!/usr/bin/env python3
"""
Self-contained IFC4 model generator for Data Hall dc_model (hall_seed000_d000).
Rebuilds the complete coordination background and routes the three overhead MEP
services (Telecom Cable Tray CT-01, Power Busway BW-01, Chilled Water Pipe CHW-01)
clash-free and code-compliant from the seven-sheet drawing set.
"""

import json
import os
import sys
import numpy as np
import ifcopenshell
import ifcopenshell.api


# ---------------------------------------------------------------------------
# 1. Exact Verified Geometry & Schedule Data from Sheets A-101..F-101
# ---------------------------------------------------------------------------

# Row definitions: (Row ID, Y_center_mm, Facing, C1_X_centers_mm, N1_X_centers_mm, CRAH_X_centers_mm)
ROW_DEFS = [
    (
        "A",
        3000.0,
        "SOUTH",
        [
            2100.0, 2700.0, 3300.0, 3900.0, 5100.0, 5700.0, 6300.0,
            7700.0, 8300.0, 8900.0, 11700.0, 12300.0, 12900.0, 13500.0,
            14100.0, 14700.0, 16500.0, 17100.0, 17700.0, 18300.0, 18900.0,
        ],
        [7000.0],
        [4500.0, 9500.0, 15900.0],
    ),
    (
        "B",
        6000.0,
        "NORTH",
        [
            2100.0, 2700.0, 3300.0, 3900.0, 5100.0, 5700.0, 6300.0,
            6900.0, 7500.0, 11700.0, 12300.0, 12900.0, 13500.0, 14100.0,
            14700.0, 15300.0, 17100.0, 17700.0, 18300.0, 18900.0, 19500.0,
        ],
        [8200.0, 9000.0],
        [4500.0, 9700.0, 16500.0],
    ),
    (
        "C",
        8400.0,
        "SOUTH",
        [
            2100.0, 2700.0, 3300.0, 4500.0, 5100.0, 5700.0, 6300.0,
            6900.0, 7500.0, 12500.0, 13100.0, 13700.0, 14300.0, 16100.0,
            17900.0, 18500.0, 19100.0,
        ],
        [11800.0],
        [3900.0, 9300.0, 14900.0],
    ),
    (
        "D",
        11400.0,
        "NORTH",
        [
            2100.0, 2700.0, 3300.0, 3900.0, 5100.0, 5700.0, 6300.0,
            8500.0, 9100.0, 11700.0, 12300.0, 12900.0, 13500.0, 14100.0,
            14700.0, 15300.0, 17100.0, 17700.0, 18300.0, 18900.0, 19500.0,
        ],
        [7000.0, 7800.0],
        [4500.0, 9700.0, 16500.0],
    ),
    (
        "E",
        13800.0,
        "SOUTH",
        [
            2100.0, 2700.0, 3300.0, 3900.0, 5100.0, 5700.0, 6300.0,
            6900.0, 7500.0, 8900.0, 11700.0, 12300.0, 12900.0, 13500.0,
            14100.0, 14700.0, 16500.0, 17100.0, 17700.0, 18300.0, 18900.0,
        ],
        [8200.0],
        [4500.0, 9500.0, 15900.0],
    ),
    (
        "F",
        16800.0,
        "NORTH",
        [
            2100.0, 2700.0, 3300.0, 3900.0, 5100.0, 5700.0, 6300.0,
            6900.0, 7500.0, 13300.0, 13900.0, 14500.0, 15100.0, 15700.0,
            18100.0, 18700.0, 19300.0, 19900.0,
        ],
        [11800.0, 12600.0],
        [4500.0, 9300.0, 17500.0],
    ),
]

# Structural Columns (3 x 2 grid at 8400 mm spacing, 600 x 600 x 3600 mm)
COLUMN_CENTERS = [
    (8400.0, 8400.0),
    (16800.0, 8400.0),
    (25200.0, 8400.0),
    (8400.0, 16800.0),
    (16800.0, 16800.0),
    (25200.0, 16800.0),
]

# 4 South-Perimeter CRAH Units (1800 W x 900 D x 2000 H mm, Facing NORTH)
SOUTH_CRAHS = [
    ("CRAH-S1", 1500.0, 450.0, "NORTH"),
    ("CRAH-S2", 9900.0, 450.0, "NORTH"),
    ("CRAH-S3", 17700.0, 450.0, "NORTH"),
    ("CRAH-S4", 26100.0, 450.0, "NORTH"),
]

# 6 PDU Units (750 W x 800 D x 1800 H mm, 225 kVA)
PDUS = [
    ("PDU-01", 21375.0, 2800.0, "SOUTH"),
    ("PDU-02", 21975.0, 6200.0, "NORTH"),
    ("PDU-03", 21575.0, 8200.0, "SOUTH"),
    ("PDU-04", 21975.0, 11600.0, "NORTH"),
    ("PDU-05", 21375.0, 13600.0, "SOUTH"),
    ("PDU-06", 22375.0, 17000.0, "NORTH"),
]

# 2 Cold Aisle Containment Roof Panels (18000 W x 1200 D x 50 H mm at Z = 2000..2050 mm)
CONTAINMENTS = [
    ("CAC-BC", 10800.0, 7200.0, 2000.0, 18000.0, 1200.0, 50.0),
    ("CAC-DE", 10800.0, 12600.0, 2000.0, 18000.0, 1200.0, 50.0),
]

# Sprinkler Grids (150 x 150 x 200 H mm extruded in +Z from deflector elevation)
CEILING_SPRINKLER_X = [1500.0, 4500.0, 7500.0, 10500.0, 13500.0, 16500.0, 19500.0, 22500.0, 25500.0]
CEILING_SPRINKLER_Y = [1500.0, 4500.0, 7500.0, 10500.0, 13500.0, 16500.0, 19500.0]
CEILING_SPRINKLER_Z = 3140.0

AISLE_SPRINKLER_X = [2400.0, 4800.0, 7200.0, 9600.0, 12000.0, 14400.0, 16800.0, 19200.0]
AISLE_SPRINKLER_Y = [7200.0, 12600.0]
AISLE_SPRINKLER_Z = 1950.0


# ---------------------------------------------------------------------------
# 2. Overhead MEP Service Route Definitions (Clash-Free, Connected, Optimal)
# ---------------------------------------------------------------------------
# All three services enter at the West wall (X = 0, Y = 9900 mm) and occupy
# three mutually disjoint overhead Z-tiers above Z = +2600 mm:
#
#   - Telecom Cable Tray (CT-01): 600.0 W x 100.0 H mm
#     Centerline Z = +2650.0 mm (Z = 2600.0 .. 2700.0 mm)
#
#   - Chilled Water Pipe (CHW-01): 219.1 W x 219.1 H mm (168.3 mm OD + 2x25.4 mm insulation)
#     Centerline Z = +2850.0 mm (Z = 2740.45 .. 2959.55 mm)
#
#   - Power Busway (BW-01): 150.0 W x 300.0 H mm
#     Centerline Z = +3155.0 mm (Z = 3005.0 .. 3305.0 mm)
#
# Each segment is specified as:
#   (name, axis, start_mm, end_mm, fixed_ortho_mm, z_center_mm, width_mm, height_mm)
# where:
#   - if axis == "X": runs along X from start_mm to end_mm at Y = fixed_ortho_mm
#   - if axis == "Y": runs along Y from start_mm to end_mm at X = fixed_ortho_mm
# Adjacent perpendicular segments overlap by exactly 1.0 mm (<= 2.0 mm clash tolerance)
# to guarantee 100% solid & centerline connectivity with zero hard clashes.

CT_W, CT_H, CT_Z = 600.0, 100.0, 2650.0
CT_SEGMENTS = [
    # Entry from West wall (X = 0, Y = 9900) -> jog at X = 300 -> Row C corridor Y = 9050 -> Spine X = 3000
    ("CT-01-ENTRY-EW1", "X", 0.0, 600.0, 9900.0, CT_Z, CT_W, CT_H),
    ("CT-01-ENTRY-NS",  "Y", 8750.0, 9601.0, 300.0, CT_Z, CT_W, CT_H),
    ("CT-01-ENTRY-EW2", "X", 599.0, 2701.0, 9050.0, CT_Z, CT_W, CT_H),
    # Main North-South Spine at X = 3000.0 mm (exact midpoint between X_ceil = 1500 and 4500)
    ("CT-01-SPINE-NS",  "Y", 2700.0, 18300.0, 3000.0, CT_Z, CT_W, CT_H),
    # Six East-West Row Branches along mid-grid corridors Y = 3000, 6000, 9050, 12000, 15000, 18000
    ("CT-01-ROW-A",     "X", 3299.0, 19200.0, 3000.0, CT_Z, CT_W, CT_H),
    ("CT-01-ROW-B",     "X", 3299.0, 19800.0, 6000.0, CT_Z, CT_W, CT_H),
    ("CT-01-ROW-C",     "X", 3299.0, 19400.0, 9050.0, CT_Z, CT_W, CT_H),
    ("CT-01-ROW-D",     "X", 3299.0, 19800.0, 12000.0, CT_Z, CT_W, CT_H),
    ("CT-01-ROW-E",     "X", 3299.0, 19200.0, 15000.0, CT_Z, CT_W, CT_H),
    ("CT-01-ROW-F",     "X", 3299.0, 20200.0, 18000.0, CT_Z, CT_W, CT_H),
]

BW_W, BW_H, BW_Z = 150.0, 300.0, 3155.0
BW_SEGMENTS = [
    # Entry from West wall (X = 0, Y = 9900) -> jog at X = 150 -> Row C corridor Y = 9750 -> Spine X = 2300
    ("BW-01-ENTRY-EW1", "X", 0.0, 225.0, 9900.0, BW_Z, BW_W, BW_H),
    ("BW-01-ENTRY-NS",  "Y", 9675.0, 9826.0, 150.0, BW_Z, BW_W, BW_H),
    ("BW-01-ENTRY-EW2", "X", 224.0, 2226.0, 9750.0, BW_Z, BW_W, BW_H),
    # Main North-South Spine at X = 2300.0 mm (700 mm West of CT-01 spine -> 325 mm XY clear gap + 305 mm Z clear gap)
    ("BW-01-SPINE-NS",  "Y", 2225.0, 17375.0, 2300.0, BW_Z, BW_W, BW_H),
    # Six East-West Row Branches offset 700 mm from CT-01 branches (325 mm XY clear gap + 305 mm Z clear gap)
    ("BW-01-ROW-A",     "X", 2374.0, 19200.0, 2300.0, BW_Z, BW_W, BW_H),
    ("BW-01-ROW-B",     "X", 2374.0, 19800.0, 5300.0, BW_Z, BW_W, BW_H),
    ("BW-01-ROW-C",     "X", 2374.0, 19400.0, 9750.0, BW_Z, BW_W, BW_H),
    ("BW-01-ROW-D",     "X", 2374.0, 19800.0, 11300.0, BW_Z, BW_W, BW_H),
    ("BW-01-ROW-E",     "X", 2374.0, 19200.0, 14300.0, BW_Z, BW_W, BW_H),
    ("BW-01-ROW-F",     "X", 2374.0, 20200.0, 17300.0, BW_Z, BW_W, BW_H),
]

CHW_W, CHW_H, CHW_Z = 219.1, 219.1, 2850.0
CHW_R = CHW_W / 2.0  # 109.55 mm half-width including 25.4 mm insulation
CHW_SEGMENTS = [
    # Entry from West wall (X = 0, Y = 9900) -> jog at X = 300 -> Row C corridor Y = 9000 -> Spine X = 3000
    ("CHW-01-ENTRY-EW1", "X", 0.0, 300.0 + CHW_R, 9900.0, CHW_Z, CHW_W, CHW_H),
    ("CHW-01-ENTRY-NS",  "Y", 9000.0 - CHW_R, 9900.0 - CHW_R + 1.0, 300.0, CHW_Z, CHW_W, CHW_H),
    ("CHW-01-ENTRY-EW2", "X", 300.0 + CHW_R - 1.0, 3000.0 - CHW_R + 1.0, 9000.0, CHW_Z, CHW_W, CHW_H),
    # Main North-South Spine at X = 3000.0 mm from South-Perimeter CRAH header (Y = 450) to Row F (Y = 18000)
    ("CHW-01-SPINE-NS",  "Y", 450.0 - CHW_R, 18000.0 + CHW_R, 3000.0, CHW_Z, CHW_W, CHW_H),
    # South-Perimeter CRAH Header at Y = 450.0 mm serving CRAH-S1 (X=1500, within 1500 mm of X=3000) through CRAH-S4 (X=26100)
    ("CHW-01-SOUTH-W",   "X", 1500.0, 3000.0 - CHW_R + 1.0, 450.0, CHW_Z, CHW_W, CHW_H),
    ("CHW-01-SOUTH-E",   "X", 3000.0 + CHW_R - 1.0, 26100.0, 450.0, CHW_Z, CHW_W, CHW_H),
    # Six East-West Row Branches along Y = 3000, 6000, 9000, 12000, 15000, 18000 (serving all rows & 18 in-row CRAHs)
    ("CHW-01-ROW-A",     "X", 3000.0 + CHW_R - 1.0, 19200.0, 3000.0, CHW_Z, CHW_W, CHW_H),
    ("CHW-01-ROW-B",     "X", 3000.0 + CHW_R - 1.0, 19800.0, 6000.0, CHW_Z, CHW_W, CHW_H),
    ("CHW-01-ROW-C",     "X", 3000.0 + CHW_R - 1.0, 19400.0, 9000.0, CHW_Z, CHW_W, CHW_H),
    ("CHW-01-ROW-D",     "X", 3000.0 + CHW_R - 1.0, 19800.0, 12000.0, CHW_Z, CHW_W, CHW_H),
    ("CHW-01-ROW-E",     "X", 3000.0 + CHW_R - 1.0, 19200.0, 15000.0, CHW_Z, CHW_W, CHW_H),
    ("CHW-01-ROW-F",     "X", 3000.0 + CHW_R - 1.0, 20200.0, 18000.0, CHW_Z, CHW_W, CHW_H),
]


# ---------------------------------------------------------------------------
# 3. Geometry & Property Helper Functions
# ---------------------------------------------------------------------------

def create_closed_profile(f, dx_mm: float, dy_mm: float, profile_name: str = None):
    """Create a 2D IfcArbitraryClosedProfileDef centered at (0, 0) using 2D points only."""
    hx = float(dx_mm) / 2.0
    hy = float(dy_mm) / 2.0
    coords = [(-hx, -hy), (hx, -hy), (hx, hy), (-hx, hy)]
    pts = [f.create_entity("IfcCartesianPoint", Coordinates=c) for c in coords]
    pts.append(pts[0])
    poly = f.create_entity("IfcPolyline", Points=pts)
    return f.create_entity(
        "IfcArbitraryClosedProfileDef",
        ProfileType="AREA",
        ProfileName=profile_name,
        OuterCurve=poly,
    )


def assign_extruded_solid(f, body_ctx, element, profile, depth_mm: float, z_offset_mm: float = 0.0):
    """Assign an IfcExtrudedAreaSolid extruded in local +Z by depth_mm."""
    loc = f.create_entity("IfcCartesianPoint", Coordinates=(0.0, 0.0, float(z_offset_mm)))
    axis = f.create_entity("IfcDirection", DirectionRatios=(0.0, 0.0, 1.0))
    ref_dir = f.create_entity("IfcDirection", DirectionRatios=(1.0, 0.0, 0.0))
    pos = f.create_entity("IfcAxis2Placement3D", Location=loc, Axis=axis, RefDirection=ref_dir)
    ext_dir = f.create_entity("IfcDirection", DirectionRatios=(0.0, 0.0, 1.0))
    solid = f.create_entity(
        "IfcExtrudedAreaSolid",
        SweptArea=profile,
        Position=pos,
        ExtrudedDirection=ext_dir,
        Depth=float(depth_mm),
    )
    rep = f.create_entity(
        "IfcShapeRepresentation",
        ContextOfItems=body_ctx,
        RepresentationIdentifier="Body",
        RepresentationType="SweptSolid",
        Items=[solid],
    )
    element.Representation = f.create_entity("IfcProductDefinitionShape", Representations=[rep])


def place_background_element(f, element, x_mm: float, y_mm: float, z_mm: float, facing: str = "NORTH"):
    """
    Place a background element at (x_mm, y_mm, z_mm) with facing rotation about its footprint center.
    NOTE: ifcopenshell.api.run('geometry.edit_object_placement') expects matrix translations in METRES
    (is_si=True by default) and converts them to project units (millimetres) in the IFC file.
    """
    m = np.eye(4, dtype=float)
    if facing == "SOUTH":
        # 180-degree rotation about Z axis so local +Y points South (-Y in hall)
        m[0, 0] = -1.0
        m[1, 1] = -1.0
    elif facing == "EAST":
        m[0, 0] = 0.0
        m[0, 1] = 1.0
        m[1, 0] = -1.0
        m[1, 1] = 0.0
    elif facing == "WEST":
        m[0, 0] = 0.0
        m[0, 1] = -1.0
        m[1, 0] = 1.0
        m[1, 1] = 0.0
    m[0, 3] = float(x_mm) / 1000.0
    m[1, 3] = float(y_mm) / 1000.0
    m[2, 3] = float(z_mm) / 1000.0
    ifcopenshell.api.run("geometry.edit_object_placement", f, product=element, matrix=m)


def place_route_segment(
    f,
    body_ctx,
    storey,
    ifc_class: str,
    predefined_type: str,
    object_type: str,
    name: str,
    axis: str,
    start_mm: float,
    end_mm: float,
    fixed_ortho_mm: float,
    z_center_mm: float,
    width_mm: float,
    height_mm: float,
    pset_name: str,
    pset_props: dict,
):
    """
    Create and place a straight axis-aligned overhead route segment.
    Placed at its centerline elevation z_center_mm (with solid spanning [z_center - H/2, z_center + H/2])
    and extruded in +Z from -H/2 to +H/2 so its placement Z is the exact service centerline elevation
    and its 2D profile is strictly 2D.
    """
    el = ifcopenshell.api.run(
        "root.create_entity",
        f,
        ifc_class=ifc_class,
        predefined_type=predefined_type,
        name=name,
    )
    el.ObjectType = object_type
    ifcopenshell.api.run("spatial.assign_container", f, relating_structure=storey, products=[el])

    length_mm = abs(float(end_mm) - float(start_mm))
    mid_mm = 0.5 * (float(start_mm) + float(end_mm))
    if axis == "X":
        x_c, y_c = mid_mm, float(fixed_ortho_mm)
        dx, dy = length_mm, float(width_mm)
    else:
        x_c, y_c = float(fixed_ortho_mm), mid_mm
        dx, dy = float(width_mm), length_mm

    place_background_element(f, el, x_c, y_c, z_center_mm, facing="NORTH")
    prof = create_closed_profile(f, dx, dy, profile_name=f"{object_type}_{int(width_mm)}x{int(height_mm)}")
    assign_extruded_solid(f, body_ctx, el, prof, depth_mm=height_mm, z_offset_mm=-0.5 * float(height_mm))

    pset = ifcopenshell.api.run("pset.add_pset", f, product=el, name=pset_name)
    ifcopenshell.api.run("pset.edit_pset", f, pset=pset, properties=pset_props)
    return el


# ---------------------------------------------------------------------------
# 4. Complete Model Builder
# ---------------------------------------------------------------------------

def build_model(output_ifc_path: str):
    f = ifcopenshell.api.run("project.create_file", version="IFC4")

    # Project & Millimetre Units
    project = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcProject", name="dc_model_hall_seed000_d000")
    length_unit = ifcopenshell.api.run("unit.add_si_unit", f, unit_type="LENGTHUNIT", prefix="MILLI")
    area_unit = ifcopenshell.api.run("unit.add_si_unit", f, unit_type="AREAUNIT")
    volume_unit = ifcopenshell.api.run("unit.add_si_unit", f, unit_type="VOLUMEUNIT")
    ifcopenshell.api.run("unit.assign_unit", f, units=[length_unit, area_unit, volume_unit])

    # Geometric Representation Contexts
    model_ctx = ifcopenshell.api.run("context.add_context", f, context_type="Model")
    body_ctx = ifcopenshell.api.run(
        "context.add_context",
        f,
        context_type="Model",
        context_identifier="Body",
        target_view="MODEL_VIEW",
        parent=model_ctx,
    )

    # Prescribed Spatial Hierarchy: IfcProject -> IfcSite -> IfcBuilding -> IfcBuildingStorey ("Data Hall")
    site = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcSite", name="Site")
    building = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcBuilding", name="Data Center Building")
    storey = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcBuildingStorey", name="Data Hall")
    storey.Elevation = 0.0

    ifcopenshell.api.run("aggregate.assign_object", f, relating_object=project, products=[site])
    ifcopenshell.api.run("aggregate.assign_object", f, relating_object=site, products=[building])
    ifcopenshell.api.run("aggregate.assign_object", f, relating_object=building, products=[storey])

    for sp in (site, building, storey):
        ifcopenshell.api.run("geometry.edit_object_placement", f, product=sp, matrix=np.eye(4, dtype=float))

    # Shared 2D Profiles for Repeated Background Elements
    prof_slab = create_closed_profile(f, 27000.0, 21000.0, "AccessFloorProfile")
    prof_col = create_closed_profile(f, 600.0, 600.0, "ColumnProfile_600x600")
    prof_c1 = create_closed_profile(f, 600.0, 1200.0, "RackProfile_C1_600x1200")
    prof_n1 = create_closed_profile(f, 800.0, 1200.0, "RackProfile_N1_800x1200")
    prof_crah_inrow = create_closed_profile(f, 600.0, 1200.0, "CRAH_InRow_600x1200")
    prof_crah_south = create_closed_profile(f, 1800.0, 900.0, "CRAH_South_1800x900")
    prof_pdu = create_closed_profile(f, 750.0, 800.0, "PDU_750x800")
    prof_cac = create_closed_profile(f, 18000.0, 1200.0, "CAC_Roof_18000x1200")
    prof_sprinkler = create_closed_profile(f, 150.0, 150.0, "Sprinkler_150x150")

    # 1. Access Floor Slab (27000 x 21000 x 35 mm, base at Z = -35 mm, top at Z = 0 mm)
    slab = ifcopenshell.api.run(
        "root.create_entity", f, ifc_class="IfcSlab", predefined_type="BASESLAB", name="Access Floor"
    )
    slab.ObjectType = "AccessFloor"
    ifcopenshell.api.run("spatial.assign_container", f, relating_structure=storey, products=[slab])
    place_background_element(f, slab, 13500.0, 10500.0, -35.0, "NORTH")
    assign_extruded_solid(f, body_ctx, slab, prof_slab, depth_mm=35.0)

    # 2. Structural Columns (6 units, 600 x 600 x 3600 mm, Z = 0..3600 mm)
    for idx, (cx, cy) in enumerate(COLUMN_CENTERS, start=1):
        col = ifcopenshell.api.run(
            "root.create_entity", f, ifc_class="IfcColumn", predefined_type="COLUMN", name=f"COL-{idx:02d}"
        )
        col.ObjectType = "Column"
        ifcopenshell.api.run("spatial.assign_container", f, relating_structure=storey, products=[col])
        place_background_element(f, col, cx, cy, 0.0, "NORTH")
        assign_extruded_solid(f, body_ctx, col, prof_col, depth_mm=3600.0)

    # 3. Server Racks (128 units: 119 C1 + 9 N1) & 18 In-Row CRAHs across Rows A-F
    for row_id, y_mm, facing, c1_xs, n1_xs, crah_xs in ROW_DEFS:
        # Combine C1 and N1 racks sorted West-to-East for clean naming
        racks_in_row = [(x, "C1") for x in c1_xs] + [(x, "N1") for x in n1_xs]
        racks_in_row.sort(key=lambda item: item[0])

        for r_idx, (rx, r_type) in enumerate(racks_in_row, start=1):
            rack = ifcopenshell.api.run(
                "root.create_entity",
                f,
                ifc_class="IfcFurniture",
                predefined_type="USERDEFINED",
                name=f"RACK-{row_id}-{r_idx:02d}-{r_type}",
            )
            rack.ObjectType = "Rack"
            ifcopenshell.api.run("spatial.assign_container", f, relating_structure=storey, products=[rack])
            place_background_element(f, rack, rx, y_mm, 0.0, facing=facing)
            assign_extruded_solid(f, body_ctx, rack, prof_c1 if r_type == "C1" else prof_n1, depth_mm=2000.0)

            pset = ifcopenshell.api.run("pset.add_pset", f, product=rack, name="Pset_DCM_Rack")
            ifcopenshell.api.run(
                "pset.edit_pset",
                f,
                pset=pset,
                properties={
                    "RackRow": row_id,
                    "PowerCapacity_kW": 8.0,
                    "Facing": facing,
                },
            )

        for c_idx, cx in enumerate(crah_xs, start=1):
            crah = ifcopenshell.api.run(
                "root.create_entity",
                f,
                ifc_class="IfcUnitaryEquipment",
                predefined_type="AIRCONDITIONINGUNIT",
                name=f"CRAH-{row_id}-{c_idx:02d}",
            )
            crah.ObjectType = "CRAH"
            ifcopenshell.api.run("spatial.assign_container", f, relating_structure=storey, products=[crah])
            place_background_element(f, crah, cx, y_mm, 0.0, facing=facing)
            assign_extruded_solid(f, body_ctx, crah, prof_crah_inrow, depth_mm=2000.0)

            pset = ifcopenshell.api.run("pset.add_pset", f, product=crah, name="Pset_DCM_CRAH")
            ifcopenshell.api.run(
                "pset.edit_pset",
                f,
                pset=pset,
                properties={
                    "CoolingCapacity_kW": 50.0,
                    "Airflow_m3h": 11000.0,
                    "Facing": facing,
                },
            )

    # 4. South-Perimeter CRAH Units (4 units, 1800 W x 900 D x 2000 H mm, Facing NORTH)
    for c_name, cx, cy, facing in SOUTH_CRAHS:
        crah = ifcopenshell.api.run(
            "root.create_entity",
            f,
            ifc_class="IfcUnitaryEquipment",
            predefined_type="AIRCONDITIONINGUNIT",
            name=c_name,
        )
        crah.ObjectType = "CRAH"
        ifcopenshell.api.run("spatial.assign_container", f, relating_structure=storey, products=[crah])
        place_background_element(f, crah, cx, cy, 0.0, facing=facing)
        assign_extruded_solid(f, body_ctx, crah, prof_crah_south, depth_mm=2000.0)

        pset = ifcopenshell.api.run("pset.add_pset", f, product=crah, name="Pset_DCM_CRAH")
        ifcopenshell.api.run(
            "pset.edit_pset",
            f,
            pset=pset,
            properties={
                "CoolingCapacity_kW": 100.0,
                "Airflow_m3h": 20000.0,
                "Facing": facing,
            },
        )

    # 5. PDU Units (6 units, 750 W x 800 D x 1800 H mm, 225 kVA)
    for p_name, px, py, facing in PDUS:
        pdu = ifcopenshell.api.run(
            "root.create_entity",
            f,
            ifc_class="IfcElectricDistributionBoard",
            predefined_type="DISTRIBUTIONBOARD",
            name=p_name,
        )
        pdu.ObjectType = "PDU"
        ifcopenshell.api.run("spatial.assign_container", f, relating_structure=storey, products=[pdu])
        place_background_element(f, pdu, px, py, 0.0, facing=facing)
        assign_extruded_solid(f, body_ctx, pdu, prof_pdu, depth_mm=1800.0)

        pset = ifcopenshell.api.run("pset.add_pset", f, product=pdu, name="Pset_DCM_PDU")
        ifcopenshell.api.run(
            "pset.edit_pset",
            f,
            pset=pset,
            properties={
                "Rating_kVA": 225.0,
                "Facing": facing,
            },
        )

    # 6. Cold Aisle Containment Roof Panels (2 units, 18000 x 1200 x 50 mm at Z = 2000..2050 mm)
    for cac_name, cx, cy, cz, _w, _d, h_mm in CONTAINMENTS:
        cac = ifcopenshell.api.run(
            "root.create_entity",
            f,
            ifc_class="IfcBuildingElementProxy",
            predefined_type="USERDEFINED",
            name=cac_name,
        )
        cac.ObjectType = "ColdAisleContainment"
        ifcopenshell.api.run("spatial.assign_container", f, relating_structure=storey, products=[cac])
        place_background_element(f, cac, cx, cy, cz, facing="NORTH")
        assign_extruded_solid(f, body_ctx, cac, prof_cac, depth_mm=h_mm)

    # 7. Sprinkler Heads (63 Ceiling Heads at Z = 3140..3340 mm + 16 In-Aisle Heads at Z = 1950..2150 mm)
    s_idx = 1
    for sy in CEILING_SPRINKLER_Y:
        for sx in CEILING_SPRINKLER_X:
            sp = ifcopenshell.api.run(
                "root.create_entity",
                f,
                ifc_class="IfcFireSuppressionTerminal",
                predefined_type="SPRINKLER",
                name=f"SPR-CEIL-{s_idx:02d}",
            )
            sp.ObjectType = "Sprinkler"
            ifcopenshell.api.run("spatial.assign_container", f, relating_structure=storey, products=[sp])
            place_background_element(f, sp, sx, sy, CEILING_SPRINKLER_Z, facing="NORTH")
            assign_extruded_solid(f, body_ctx, sp, prof_sprinkler, depth_mm=200.0)
            s_idx += 1

    a_idx = 1
    for sy in AISLE_SPRINKLER_Y:
        for sx in AISLE_SPRINKLER_X:
            sp = ifcopenshell.api.run(
                "root.create_entity",
                f,
                ifc_class="IfcFireSuppressionTerminal",
                predefined_type="SPRINKLER",
                name=f"SPR-AISLE-{a_idx:02d}",
            )
            sp.ObjectType = "Sprinkler"
            ifcopenshell.api.run("spatial.assign_container", f, relating_structure=storey, products=[sp])
            place_background_element(f, sp, sx, sy, AISLE_SPRINKLER_Z, facing="NORTH")
            assign_extruded_solid(f, body_ctx, sp, prof_sprinkler, depth_mm=200.0)
            a_idx += 1

    # 8. Overhead MEP Services & Systems
    sys_ct = ifcopenshell.api.run("system.add_system", f, ifc_class="IfcDistributionSystem")
    sys_ct.Name = "CT-01"
    sys_ct.PredefinedType = "DATA"
    sys_ct.Description = "Telecom Cable Tray Network (600x100 mm)"

    sys_bw = ifcopenshell.api.run("system.add_system", f, ifc_class="IfcDistributionSystem")
    sys_bw.Name = "BW-01"
    sys_bw.PredefinedType = "ELECTRICAL"
    sys_bw.Description = "Power Busway Network (150x300 mm, 800A)"

    sys_chw = ifcopenshell.api.run("system.add_system", f, ifc_class="IfcDistributionSystem")
    sys_chw.Name = "CHW-01"
    sys_chw.PredefinedType = "CHILLEDWATER"
    sys_chw.Description = "Chilled Water Pipe Network (DN150 168.3 mm OD + 25.4 mm Insulation = 219.1x219.1 mm)"

    ct_elems = []
    for seg_name, axis, s_mm, e_mm, ortho_mm, z_c, w_mm, h_mm in CT_SEGMENTS:
        el = place_route_segment(
            f,
            body_ctx,
            storey,
            ifc_class="IfcCableCarrierSegment",
            predefined_type="CABLETRAYSEGMENT",
            object_type="CableTray",
            name=seg_name,
            axis=axis,
            start_mm=s_mm,
            end_mm=e_mm,
            fixed_ortho_mm=ortho_mm,
            z_center_mm=z_c,
            width_mm=w_mm,
            height_mm=h_mm,
            pset_name="Pset_DCM_CableTray",
            pset_props={
                "ServiceType": "Telecom",
                "SystemName": "CT-01",
                "Width_mm": 600.0,
                "Height_mm": 100.0,
                "CenterlineElevation_mm": float(z_c),
            },
        )
        ct_elems.append(el)
    ifcopenshell.api.run("system.assign_system", f, products=ct_elems, system=sys_ct)

    bw_elems = []
    for seg_name, axis, s_mm, e_mm, ortho_mm, z_c, w_mm, h_mm in BW_SEGMENTS:
        el = place_route_segment(
            f,
            body_ctx,
            storey,
            ifc_class="IfcCableCarrierSegment",
            predefined_type="CABLETRUNKINGSEGMENT",
            object_type="Busway",
            name=seg_name,
            axis=axis,
            start_mm=s_mm,
            end_mm=e_mm,
            fixed_ortho_mm=ortho_mm,
            z_center_mm=z_c,
            width_mm=w_mm,
            height_mm=h_mm,
            pset_name="Pset_DCM_Busway",
            pset_props={
                "ServiceType": "PowerBusway",
                "SystemName": "BW-01",
                "Rating_A": 800.0,
                "Width_mm": 150.0,
                "Height_mm": 300.0,
                "CenterlineElevation_mm": float(z_c),
            },
        )
        bw_elems.append(el)
    ifcopenshell.api.run("system.assign_system", f, products=bw_elems, system=sys_bw)

    chw_elems = []
    for seg_name, axis, s_mm, e_mm, ortho_mm, z_c, w_mm, h_mm in CHW_SEGMENTS:
        el = place_route_segment(
            f,
            body_ctx,
            storey,
            ifc_class="IfcPipeSegment",
            predefined_type="RIGIDSEGMENT",
            object_type="ChilledWaterPipe",
            name=seg_name,
            axis=axis,
            start_mm=s_mm,
            end_mm=e_mm,
            fixed_ortho_mm=ortho_mm,
            z_center_mm=z_c,
            width_mm=w_mm,
            height_mm=h_mm,
            pset_name="Pset_DCM_ChilledWaterPipe",
            pset_props={
                "ServiceType": "ChilledWater",
                "SystemName": "CHW-01",
                "NominalDiameter_mm": 150.0,
                "OuterDiameter_mm": 168.3,
                "InsulationThickness_mm": 25.4,
                "OverallWidth_mm": 219.1,
                "OverallHeight_mm": 219.1,
                "CenterlineElevation_mm": float(z_c),
            },
        )
        chw_elems.append(el)
    ifcopenshell.api.run("system.assign_system", f, products=chw_elems, system=sys_chw)

    # Atomic write to output_ifc_path
    os.makedirs(os.path.dirname(os.path.abspath(output_ifc_path)), exist_ok=True)
    tmp_path = output_ifc_path + ".tmp"
    f.write(tmp_path)
    os.replace(tmp_path, output_ifc_path)

    # Write reconciliation log side-file next to output_ifc_path
    reconciliation_path = os.path.join(os.path.dirname(os.path.abspath(output_ifc_path)), "reconciliation.json")
    write_reconciliation_log(reconciliation_path)


def write_reconciliation_log(reconciliation_path: str):
    log_data = {
        "project": "dc_model__hall_seed000_d000__mep_routing",
        "coordinate_system": {
            "origin": "South-West corner of finished floor at (X=0, Y=0, Z=0)",
            "axes": {"+X": "East (0..27000 mm)", "+Y": "North (0..21000 mm)", "+Z": "Up (-600..+3600 mm)"},
            "project_length_unit": "MILLIMETRE",
            "placement_translation_unit": "METRE (converted to mm by ifcopenshell edit_object_placement)",
        },
        "reconciled_notes": [
            {
                "sheet": "A-101",
                "parameter": "Data Hall Footprint & Tile Grid",
                "value": "27000 x 21000 mm (45 x 35 tiles at 600 x 600 mm)",
                "application": "IfcSlab (BASESLAB) modelled as 27000 x 21000 x 35 mm at Z = -35..0 mm, centered at (13500, 10500, -35).",
            },
            {
                "sheet": "A-101 / A-601",
                "parameter": "Server Rack Schedule & Facing",
                "value": "128 racks total (119 Type C1 600x1200x2000 mm, 9 Type N1 800x1200x2000 mm, 8.0 kW) across Rows A..F; Rows A, C, E face SOUTH (180 deg rotation); Rows B, D, F face NORTH (0 deg rotation)",
                "application": "Modelled 128 IfcFurniture (USERDEFINED, ObjectType='Rack') elements with Pset_DCM_Rack and exact facing rotations about footprint center.",
            },
            {
                "sheet": "A-101 / A-601 / M-101",
                "parameter": "CRAH Schedule & Locations",
                "value": "18 in-row CRAHs (600x1200x2000 mm, 50 kW, 11000 m3/h) + 4 South-perimeter CRAHs (1800x900x2000 mm, 100 kW, 20000 m3/h, Facing NORTH at X=1500, 9900, 17700, 26100; Y=450 mm)",
                "application": "Modelled 22 IfcUnitaryEquipment elements with Pset_DCM_CRAH and routed CHW-01 header along Y=450 mm and all 6 rows.",
            },
            {
                "sheet": "A-101 / A-601 / E-101",
                "parameter": "PDU Schedule & Dedicated Space",
                "value": "6 PDUs (750x800x1800 mm, 225 kVA) at East end of rows (X=21375..22375 mm); no foreign (CHW) pipes in 1800 mm dedicated space above PDU or 1800x1000 mm front working space",
                "application": "Modelled 6 IfcElectricDistributionBoard elements with Pset_DCM_PDU; terminated CHW row branches at X <= 20200 mm (>= 800 mm West of all PDUs) and routed South CHW header at Y=450 mm (1950 mm South of PDU-01).",
            },
            {
                "sheet": "A-101 / A-601 / M-101",
                "parameter": "Structural Columns",
                "value": "6 columns (600x600x3600 mm, full clear height Z=0..3600 mm) on 3x2 grid at X=8400, 16800, 25200 mm and Y=8400, 16800 mm",
                "application": "Modelled 6 IfcColumn elements; routed Row C and Row F service branches along Y=9000..9750 mm and Y=17300..18000 mm to bypass all columns with zero clashes.",
            },
            {
                "sheet": "A-301 / A-602",
                "parameter": "Cold Aisle Containment (CAC)",
                "value": "2 enclosed cold aisles (CAC-BC at Y=7200 mm, CAC-DE at Y=12600 mm), 50 mm roof panel at Z=2000..2050 mm spanning X=1800..19800 mm (18000 x 1200 x 50 mm)",
                "application": "Modelled 2 IfcBuildingElementProxy (ObjectType='ColdAisleContainment') roof panels at Z=2000..2050 mm.",
            },
            {
                "sheet": "A-301 / A-602 / M-101 / E-101",
                "parameter": "Overhead Service Sizes, Insulation & Minimum Headroom",
                "value": "Minimum headroom Z >= +2600 mm; CT-01 = 600x100 mm; BW-01 = 150x300 mm; CHW-01 = 168.3 mm OD + 25.4 mm insulation on all sides = 219.1x219.1 mm bounding box",
                "application": "Assigned disjoint overhead Z-tiers above +2600 mm: CT-01 at Z_center=+2650 mm (2600..2700 mm), CHW-01 at Z_center=+2850 mm (2740.45..2959.55 mm), BW-01 at Z_center=+3155 mm (3005..3305 mm).",
            },
            {
                "sheet": "E-101 / A-301 / A-602",
                "parameter": "Telecom Cable Tray to Power Busway Separation",
                "value": "Minimum 300 mm clear separation on at least one axis wherever parallel or crossing",
                "application": "Maintained 305.0 mm clear vertical (Z) separation everywhere (CT-01 top at 2700 mm, BW-01 bottom at 3005 mm) AND 325.0 mm clear horizontal (X/Y) separation on all parallel spine and row runs.",
            },
            {
                "sheet": "F-101 / A-301",
                "parameter": "Sprinkler Grid, 460 mm Deflector Clearance & NFPA 13 3xW Obstruction Rule",
                "value": "63 ceiling heads (9x7 grid at 3000 mm spacing, X=1500..25500, Y=1500..19500, Z=3140..3340 mm) + 16 in-aisle heads (8x2 grid at X=2400..19200, Y=7200 & 12600, Z=1950..2150 mm); 460 mm clearance below deflectors and 3xW horizontal offset within 450 mm vertical zone",
                "application": "Modelled all 79 IfcFireSuppressionTerminal (SPRINKLER) elements; aligned main spine at X=3000 mm and row corridors at midpoints between ceiling sprinkler rows so no service ever passes below a sprinkler head, CT-01 centerline is 490 mm (>460 mm) below ceiling deflectors, and BW-01/CHW-01 maintain >= 3xW horizontal offset from all ceiling heads.",
            },
        ],
    }
    tmp_json = reconciliation_path + ".tmp"
    with open(tmp_json, "w", encoding="utf-8") as fp:
        json.dump(log_data, fp, indent=2)
    os.replace(tmp_json, reconciliation_path)


if __name__ == "__main__":
    out_path = sys.argv[1] if len(sys.argv) > 1 else os.path.join("output", "model.ifc")
    build_model(out_path)
