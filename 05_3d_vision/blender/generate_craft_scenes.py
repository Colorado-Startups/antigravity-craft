#!/usr/bin/env python3
"""Headless Blender scene generator for Antigravity Craft tiers.

Builds procedural #001970 ink-floor (sRGB converted to linear RGB) assemblies
with Red Rocks glow (#FD7276), State Red (#C3002F), Violet Deep (#5636D6), and
Gold Deep (#8A6212) accents for:
  - benchtop_core (180 x 180 x 120 mm open cage + EAD grid + torsion bay + YBCO bay)
  - personal_silent_craft (1 to 2 person tandem-ducted acoustic-metamaterial VTOL)
  - regional_field_craft (Clock 3 wingless lifting-body concept, unproven theory)

Run stdlib validation (CI default):
  python3 05_3d_vision/blender/generate_craft_scenes.py --dry-run

Run in headless Blender (cloud runner or local Blender 4.x):
  blender --background --python 05_3d_vision/blender/generate_craft_scenes.py -- --out build/
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

PALETTE = {
    "ink_floor": "#001970",
    "ground": "#F6F7FB",
    "red_rocks": "#FD7276",
    "state_red": "#C3002F",
    "violet_deep": "#5636D6",
    "gold_deep": "#8A6212",
}

# (scale_xyz_meters, component_count, clock_label)
SCENE_SPECS: dict[str, dict[str, object]] = {
    "benchtop_core": {
        "scale_m": (0.18, 0.18, 0.12),
        "ead_wire_pairs": 4,
        "clock": "Clock 1/2",
    },
    "personal_silent_craft": {
        "scale_m": (3.2, 2.6, 1.45),
        "duct_count": 2,
        "clock": "Clock 2/3",
    },
    "regional_field_craft": {
        "scale_m": (9.0, 9.0, 2.6),
        "mhd_coil_rings": 2,
        "clock": "Clock 3 (unproven theory)",
    },
}


def srgb_to_linear(channel: float) -> float:
    if channel <= 0.04045:
        return channel / 12.92
    return ((channel + 0.055) / 1.055) ** 2.4


def hex_to_linear_rgba(hex_color: str) -> tuple[float, float, float, float]:
    h = hex_color.lstrip("#")
    return (
        srgb_to_linear(int(h[0:2], 16) / 255.0),
        srgb_to_linear(int(h[2:4], 16) / 255.0),
        srgb_to_linear(int(h[4:6], 16) / 255.0),
        1.0,
    )


def validate_scenes() -> list[str]:
    errs: list[str] = []
    expected = {"benchtop_core", "personal_silent_craft", "regional_field_craft"}
    if set(SCENE_SPECS.keys()) != expected:
        errs.append(f"SCENE_SPECS keys mismatch: {sorted(SCENE_SPECS.keys())}")
    for name, spec in SCENE_SPECS.items():
        scale = spec.get("scale_m")
        if not isinstance(scale, tuple) or len(scale) != 3 or any(d <= 0.0 for d in scale):
            errs.append(f"{name}: scale_m must be a 3-tuple of positive meters")
    if PALETTE["ink_floor"].upper() != "#001970":
        errs.append("ink_floor must remain #001970 per Brand v6.1.0")
    return errs


def build_blender_scenes(out_dir: Path) -> list[str]:
    import bpy  # imported lazily so --dry-run stays stdlib-only

    out_dir.mkdir(parents=True, exist_ok=True)
    exported: list[str] = []

    def make_mat(name: str, hex_c: str, metallic: float = 0.0, rough: float = 0.28, emission: float = 0.0):
        mat = bpy.data.materials.new(name=name)
        mat.use_nodes = True
        bsdf = mat.node_tree.nodes.get("Principled BSDF")
        rgba = hex_to_linear_rgba(hex_c)
        bsdf.inputs["Base Color"].default_value = rgba
        bsdf.inputs["Metallic"].default_value = metallic
        bsdf.inputs["Roughness"].default_value = rough
        if emission > 0.0 and "Emission Color" in bsdf.inputs:
            bsdf.inputs["Emission Color"].default_value = rgba
            bsdf.inputs["Emission Strength"].default_value = emission
        return mat

    # 1. benchtop_core
    bpy.ops.wm.read_factory_settings(use_empty=True)
    ink = make_mat("InkFloor", PALETTE["ink_floor"], metallic=0.72, rough=0.32)
    red_rocks = make_mat("RedRocksGlow", PALETTE["red_rocks"], emission=2.8)
    violet = make_mat("VioletDeep", PALETTE["violet_deep"], emission=2.5)
    gold = make_mat("GoldDeep", PALETTE["gold_deep"], metallic=0.65, rough=0.28)
    w, d, h = SCENE_SPECS["benchtop_core"]["scale_m"]

    # Corner posts for open 180 x 180 x 120 mm cage
    for sx in (-1.0, 1.0):
        for sy in (-1.0, 1.0):
            bpy.ops.mesh.primitive_cube_add(size=1.0, location=(sx * (w / 2 - 0.005), sy * (d / 2 - 0.005), h / 2))
            post = bpy.context.active_object
            post.scale = (0.01, 0.01, h)
            post.data.materials.append(ink)

    # EAD emitter-collector rails
    pairs = int(SCENE_SPECS["benchtop_core"]["ead_wire_pairs"])
    for i in range(pairs):
        y = -0.055 + i * (0.11 / max(pairs - 1, 1))
        bpy.ops.mesh.primitive_cylinder_add(radius=0.0025, depth=w - 0.024, location=(0.0, y, h * 0.78), rotation=(0.0, 1.5708, 0.0))
        bpy.context.active_object.data.materials.append(red_rocks)

    # Suspended torsion balance beam
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, 0.0, h * 0.45))
    beam = bpy.context.active_object
    beam.scale = (w * 0.74, 0.012, 0.008)
    beam.data.materials.append(gold)

    # YBCO 77 K cryo bay cylinder
    bpy.ops.mesh.primitive_cylinder_add(radius=0.032, depth=0.024, location=(0.0, 0.0, 0.022))
    bpy.context.active_object.data.materials.append(violet)

    glb_core = out_dir / "benchtop_core.glb"
    bpy.ops.export_scene.gltf(filepath=str(glb_core), export_format="GLB")
    exported.append(str(glb_core))

    # 2. personal_silent_craft
    bpy.ops.wm.read_factory_settings(use_empty=True)
    ink = make_mat("InkFloor", PALETTE["ink_floor"], metallic=0.68, rough=0.28)
    red_rocks = make_mat("RedRocksGlow", PALETTE["red_rocks"], emission=2.6)
    violet = make_mat("VioletDeep", PALETTE["violet_deep"], emission=2.2)

    bpy.ops.mesh.primitive_uv_sphere_add(radius=1.0, location=(0.0, 0.0, 0.72))
    canopy = bpy.context.active_object
    canopy.scale = (0.72, 1.18, 0.56)
    canopy.data.materials.append(ink)

    for sy in (-1.05, 1.05):
        bpy.ops.mesh.primitive_torus_add(major_radius=0.82, minor_radius=0.18, location=(0.0, sy, 0.48))
        bpy.context.active_object.data.materials.append(violet)
        bpy.ops.mesh.primitive_torus_add(major_radius=0.92, minor_radius=0.04, location=(0.0, sy, 0.62))
        bpy.context.active_object.data.materials.append(red_rocks)

    glb_personal = out_dir / "personal_silent_craft.glb"
    bpy.ops.export_scene.gltf(filepath=str(glb_personal), export_format="GLB")
    exported.append(str(glb_personal))

    # 3. regional_field_craft (Clock 3 unproven theory)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    ink = make_mat("InkFloor", PALETTE["ink_floor"], metallic=0.75, rough=0.25)
    red_rocks = make_mat("RedRocksGlow", PALETTE["red_rocks"], emission=2.8)
    violet = make_mat("VioletDeep", PALETTE["violet_deep"], emission=2.8)
    gold = make_mat("GoldDeep", PALETTE["gold_deep"], metallic=0.7, rough=0.26)

    bpy.ops.mesh.primitive_uv_sphere_add(radius=1.0, location=(0.0, 0.0, 1.2))
    shell = bpy.context.active_object
    shell.scale = (4.5, 4.5, 0.75)
    shell.data.materials.append(ink)

    bpy.ops.mesh.primitive_torus_add(major_radius=3.55, minor_radius=0.18, location=(0.0, 0.0, 1.05))
    bpy.context.active_object.data.materials.append(red_rocks)
    bpy.ops.mesh.primitive_torus_add(major_radius=2.35, minor_radius=0.15, location=(0.0, 0.0, 1.55))
    bpy.context.active_object.data.materials.append(violet)
    bpy.ops.mesh.primitive_cylinder_add(radius=1.45, depth=0.65, location=(0.0, 0.0, 0.72))
    bpy.context.active_object.data.materials.append(gold)

    glb_regional = out_dir / "regional_field_craft.glb"
    bpy.ops.export_scene.gltf(filepath=str(glb_regional), export_format="GLB")
    exported.append(str(glb_regional))

    return exported


def main() -> int:
    raw_argv = sys.argv
    if "--" in raw_argv:
        raw_argv = raw_argv[raw_argv.index("--") + 1 :]
    else:
        raw_argv = raw_argv[1:]

    parser = argparse.ArgumentParser(description="Validate or export headless Blender Antigravity Craft scenes.")
    parser.add_argument("--dry-run", action="store_true", help="Validate palette and scenes without Blender.")
    parser.add_argument("--out", type=Path, default=Path("build"), help="Output directory for GLB exports.")
    args = parser.parse_args(raw_argv)

    errs = validate_scenes()
    if errs:
        for e in errs:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1

    if args.dry_run:
        print(
            json.dumps(
                {
                    "status": "ok",
                    "mode": "dry-run",
                    "gravitational_shielding_status": "unproven_in_physics_today",
                    "palette": PALETTE,
                    "linear_ink_floor": hex_to_linear_rgba(PALETTE["ink_floor"]),
                    "scenes": SCENE_SPECS,
                },
                indent=2,
            )
        )
        return 0

    exported = build_blender_scenes(args.out)
    print(json.dumps({"status": "ok", "mode": "build", "files": exported}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
