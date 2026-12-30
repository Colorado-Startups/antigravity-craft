#!/usr/bin/env python3
"""YBCO/REBCO 77 K flux-pinning pressure and atmospheric MHD Lorentz-lift reality check.

Standard-library only. Explicitly flags gravitational shielding as unproven in
physics today.

Usage:
  python3 03_hardware/cryo_mhd/ybco_mhd_reality_check.py --dry-run
"""

from __future__ import annotations

import argparse
import json
import math
import sys

MU_0 = 4.0e-7 * math.pi  # H/m (vacuum permeability)
G_0 = 9.80665  # m/s^2


def magnetic_pressure_pa(b_field_t: float) -> float:
    if b_field_t < 0.0:
        raise ValueError("Magnetic field B must be non-negative.")
    return (b_field_t ** 2) / (2.0 * MU_0)


def ybco_flux_pinning_check(b_field_t: float, disk_area_m2: float) -> dict[str, object]:
    pressure_pa = magnetic_pressure_pa(b_field_t)
    peak_force_n = pressure_pa * disk_area_m2
    return {
        "b_field_t": b_field_t,
        "disk_area_m2": disk_area_m2,
        "ideal_magnetic_pressure_pa": round(pressure_pa, 2),
        "ideal_magnetic_pressure_kpa": round(pressure_pa / 1000.0, 3),
        "ideal_peak_force_n": round(peak_force_n, 2),
        "ideal_peak_lift_mass_kg": round(peak_force_n / G_0, 3),
        "mechanism": "electromagnetic_flux_pinning_against_local_field",
        "gravitational_shielding_status": "unproven_in_physics_today",
        "cryo_safety_note": "77 K LN2 requires O2-depletion sensing, ventilation, and unsealed pressure relief.",
    }


def mhd_lorentz_power_floor(
    target_mass_kg: float,
    b_field_t: float,
    conductivity_s_per_m: float,
    plasma_volume_m3: float,
    label: str,
) -> dict[str, object]:
    if target_mass_kg <= 0.0 or b_field_t <= 0.0 or conductivity_s_per_m <= 0.0 or plasma_volume_m3 <= 0.0:
        raise ValueError("All MHD parameters must be positive.")

    force_n = target_mass_kg * G_0
    # F = J * B * V => J = F / (B * V)
    current_density_a_m2 = force_n / (b_field_t * plasma_volume_m3)
    # P_joule = (J^2 / sigma) * V = F^2 / (sigma * B^2 * V)
    joule_power_w = (current_density_a_m2 ** 2 / conductivity_s_per_m) * plasma_volume_m3
    t_over_p_n_per_kw = (force_n / joule_power_w) * 1000.0 if joule_power_w > 0.0 else 0.0

    return {
        "case": label,
        "target_mass_kg": target_mass_kg,
        "required_lift_n": round(force_n, 2),
        "b_field_t": b_field_t,
        "conductivity_s_per_m": conductivity_s_per_m,
        "plasma_volume_m3": plasma_volume_m3,
        "required_current_density_a_m2": round(current_density_a_m2, 3),
        "joule_heating_power_floor_w": float(f"{joule_power_w:.4e}"),
        "joule_heating_power_floor_mw": float(f"{joule_power_w / 1e6:.4e}"),
        "max_thrust_to_power_n_per_kw": float(f"{t_over_p_n_per_kw:.4e}"),
        "note": "Lower bound only: excludes ionization energy, electrode losses, magnet mass, and cryocooler power.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="YBCO/REBCO 77 K and atmospheric MHD reality check.")
    parser.add_argument("--dry-run", action="store_true", help="Print stdlib baseline reality-check report.")
    args = parser.parse_args()

    # Benchtop 50 mm diameter YBCO disk (~0.00196 m^2) at 0.5 T and 1.0 T
    bench_area = math.pi * (0.025 ** 2)
    payload = {
        "status": "ok",
        "mode": "dry-run" if args.dry_run else "baseline",
        "gravitational_shielding_status": "unproven_in_physics_today",
        "failed_claims_note": "Podkletnov spinning-superconductor gravity shielding failed independent replication.",
        "ybco_77k_cases": [
            ybco_flux_pinning_check(0.5, bench_area),
            ybco_flux_pinning_check(1.0, bench_area),
        ],
        "mhd_lorentz_lift_cases": [
            mhd_lorentz_power_floor(
                target_mass_kg=1000.0,
                b_field_t=2.0,
                conductivity_s_per_m=1.0e-12,
                plasma_volume_m3=10.0,
                label="un-ionized_air_extreme_lower_bound",
            ),
            mhd_lorentz_power_floor(
                target_mass_kg=1000.0,
                b_field_t=5.0,
                conductivity_s_per_m=1.0,
                plasma_volume_m3=10.0,
                label="optimistic_1Sm_plasma_5T_coil_floor",
            ),
            mhd_lorentz_power_floor(
                target_mass_kg=1000.0,
                b_field_t=10.0,
                conductivity_s_per_m=10.0,
                plasma_volume_m3=20.0,
                label="clock3_horizon_10Sm_10T_floor",
            ),
        ],
    }
    print(json.dumps(payload, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
