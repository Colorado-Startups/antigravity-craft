#!/usr/bin/env python3
"""Parametric mechanical CAD starter for Antigravity Craft (build123d).

Defines the shared 180 x 180 x 120 mm Open Propulsion & Null-Test Lab Core
(Combined Benchtop Kit v1) plus full-scale envelopes for:
  - benchtop_core (Clock 1/2, buildable lab core)
  - personal_silent_craft (Clock 2/3, 1 to 2 person ducted metamaterial VTOL)
  - regional_field_craft (Clock 3, unproven horizon lifting-body concept)

All dimensions are millimeters and represent community v0.1 design goals.
Large craft envelopes export as scaled desktop reference models in build123d
while preserving exact full-scale metadata.

Run stdlib validation (CI default):
  python3 03_hardware/mechanical_cad/craft_chassis.py --dry-run

Run STEP/STL export (cloud runner or local build123d env):
  python3 03_hardware/mechanical_cad/craft_chassis.py --out build/
"""

from __future__ import annotations

import argparse
import importlib.metadata
import json
import sys
from dataclasses import asdict, dataclass
from pathlib import Path


@dataclass(frozen=True)
class CraftEnvelope:
    name: str
    clock: str
    width_mm: float
    depth_mm: float
    height_mm: float
    wall_mm: float
    export_scale: float
    subsystems: tuple[str, ...]
    safety_note: str


LAB_CORE = CraftEnvelope(
    name="benchtop_core",
    clock="Clock 1/2",
    width_mm=180.0,
    depth_mm=180.0,
    height_mm=120.0,
    wall_mm=4.0,
    export_scale=1.0,
    subsystems=(
        "ead_emitter_collector_grid",
        "faraday_torsion_balance_bay",
        "ybco_77k_cryo_bay",
        "hv_interlock_bus",
    ),
    safety_note="Requires 20-40 kV HV interlock, OSHA 0.1 ppm O3 ventilation, and unsealed LN2 relief vent.",
)

ENVELOPES: tuple[CraftEnvelope, ...] = (
    LAB_CORE,
    CraftEnvelope(
        name="personal_silent_craft",
        clock="Clock 2/3",
        width_mm=3200.0,
        depth_mm=2600.0,
        height_mm=1450.0,
        wall_mm=25.0,
        export_scale=0.05,
        subsystems=(
            "tandem_acoustic_metamaterial_ducts",
            "ead_plasma_flow_control_rails",
            "enclosed_two_seat_canopy",
            "core_lab_payload_bay",
        ),
        safety_note="Crewed powered-lift concept subject to 14 CFR Part 194 / SFAR No. 120; uncrewed tests under Part 107.",
    ),
    CraftEnvelope(
        name="regional_field_craft",
        clock="Clock 3 (unproven theory)",
        width_mm=9000.0,
        depth_mm=9000.0,
        height_mm=2600.0,
        wall_mm=40.0,
        export_scale=0.02,
        subsystems=(
            "toroidal_mhd_coil_rings",
            "flux_pinning_cryostat_bay",
            "wingless_lifting_body_shell",
            "core_telemetry_bay",
        ),
        safety_note="Horizon concept only. True gravitational shielding is unproven in physics today.",
    ),
)


def validate_specs() -> list[str]:
    errs: list[str] = []
    if (LAB_CORE.width_mm, LAB_CORE.depth_mm, LAB_CORE.height_mm) != (180.0, 180.0, 120.0):
        errs.append("benchtop_core must remain 180 x 180 x 120 mm shared lab core")

    for env in ENVELOPES:
        if env.width_mm <= 0.0 or env.depth_mm <= 0.0 or env.height_mm <= 0.0:
            errs.append(f"{env.name}: dimensions must be positive")
        if env.wall_mm <= 0.0 or env.wall_mm * 2.0 >= min(env.width_mm, env.depth_mm, env.height_mm):
            errs.append(f"{env.name}: invalid wall thickness {env.wall_mm} mm")
        if not (0.0 < env.export_scale <= 1.0):
            errs.append(f"{env.name}: export_scale must be in (0, 1]")
        if len(env.subsystems) < 2:
            errs.append(f"{env.name}: must define at least 2 subsystems")

        inner_w = env.width_mm - 2.0 * env.wall_mm
        inner_d = env.depth_mm - 2.0 * env.wall_mm
        inner_h = env.height_mm - 2.0 * env.wall_mm
        if env.name != LAB_CORE.name:
            if inner_w < LAB_CORE.width_mm or inner_d < LAB_CORE.depth_mm or inner_h < LAB_CORE.height_mm:
                errs.append(f"{env.name}: inner bay cannot accommodate 180 x 180 x 120 mm lab core")
    return errs


def build_cad(out_dir: Path) -> dict[str, object]:
    import build123d as bd  # imported lazily so --dry-run stays stdlib-only

    bd_version = importlib.metadata.version("build123d")
    out_dir.mkdir(parents=True, exist_ok=True)
    exported: list[str] = []
    solids: list[dict[str, object]] = []

    def _validate_and_export(name: str, part: object) -> None:
        if not bool(getattr(part, "is_valid", False)):
            raise RuntimeError(f"{name}: exported B-Rep solid is invalid")
        vol = float(getattr(part, "volume", 0.0))
        if vol <= 0.0:
            raise RuntimeError(f"{name}: exported B-Rep solid has non-positive volume ({vol})")
        step_path = out_dir / f"{name}.step"
        stl_path = out_dir / f"{name}.stl"
        bd.export_step(part, str(step_path))
        bd.export_stl(part, str(stl_path))
        if step_path.stat().st_size <= 0 or stl_path.stat().st_size <= 0:
            raise RuntimeError(f"{name}: exported STEP or STL file is empty")
        exported.extend([str(step_path), str(stl_path)])
        solids.append(
            {
                "name": name,
                "is_valid": True,
                "volume_mm3": round(vol, 2),
                "step_bytes": step_path.stat().st_size,
                "stl_bytes": stl_path.stat().st_size,
            }
        )

    # 1. Shared 180 x 180 x 120 mm open cage (1:1 scale)
    s = LAB_CORE
    with bd.BuildPart() as cage:
        bd.Box(s.width_mm, s.depth_mm, s.height_mm)
        bd.Box(s.width_mm - 16.0, s.depth_mm + 2.0, s.height_mm - 16.0, mode=bd.Mode.SUBTRACT)
        bd.Box(s.width_mm + 2.0, s.depth_mm - 16.0, s.height_mm - 16.0, mode=bd.Mode.SUBTRACT)
        # Central Faraday torsion-balance bridge shelf (lower third)
        with bd.Locations((0.0, 0.0, -s.height_mm * 0.2)):
            bd.Box(s.width_mm - 16.0, s.depth_mm - 16.0, s.wall_mm)
        # YBCO cryo bay pocket centered below the bridge
        with bd.Locations((0.0, 0.0, -s.height_mm * 0.36)):
            bd.Cylinder(radius=32.0, height=22.0)
    _validate_and_export(s.name, cage.part)

    # 2. Personal Silent Craft (1:20 desktop reference envelope)
    ps = ENVELOPES[1]
    sc = ps.export_scale
    with bd.BuildPart() as personal:
        # Central canopy fuselage block
        bd.Box(ps.width_mm * sc * 0.42, ps.depth_mm * sc * 0.88, ps.height_mm * sc * 0.58)
        # Tandem acoustic-metamaterial duct housings (front and rear)
        for sy in (-1.0, 1.0):
            with bd.Locations((0.0, sy * ps.depth_mm * sc * 0.34, -ps.height_mm * sc * 0.14)):
                bd.Cylinder(radius=ps.width_mm * sc * 0.34, height=ps.height_mm * sc * 0.28)
                bd.Cylinder(
                    radius=ps.width_mm * sc * 0.26,
                    height=ps.height_mm * sc * 0.32,
                    mode=bd.Mode.SUBTRACT,
                )
    _validate_and_export(ps.name, personal.part)

    # 3. Regional Field Craft (1:50 desktop reference envelope, Clock 3 horizon)
    rf = ENVELOPES[2]
    rs = rf.export_scale
    with bd.BuildPart() as regional:
        bd.Cylinder(radius=rf.width_mm * rs * 0.5, height=rf.height_mm * rs * 0.36)
        with bd.Locations((0.0, 0.0, rf.height_mm * rs * 0.2)):
            bd.Cylinder(radius=rf.width_mm * rs * 0.28, height=rf.height_mm * rs * 0.26)
        # Lower toroidal cryostat / MHD bay recess
        with bd.Locations((0.0, 0.0, -rf.height_mm * rs * 0.16)):
            bd.Cylinder(radius=rf.width_mm * rs * 0.22, height=rf.height_mm * rs * 0.16, mode=bd.Mode.SUBTRACT)
    _validate_and_export(rf.name, regional.part)

    return {"build123d_version": bd_version, "files": exported, "solids": solids}


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate or export parametric Antigravity Craft CAD.")
    parser.add_argument("--dry-run", action="store_true", help="Validate dimensions without build123d.")
    parser.add_argument("--out", type=Path, default=Path("build"), help="Output directory for STEP/STL.")
    args = parser.parse_args()

    errs = validate_specs()
    if errs:
        for e in errs:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1

    if args.dry_run:
        payload = {
            "status": "ok",
            "mode": "dry-run",
            "gravitational_shielding_status": "unproven_in_physics_today",
            "lab_core": asdict(LAB_CORE),
            "envelopes": [asdict(e) for e in ENVELOPES],
        }
        print(json.dumps(payload, indent=2))
        return 0

    result = build_cad(args.out)
    print(json.dumps({"status": "ok", "mode": "build", **result}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
