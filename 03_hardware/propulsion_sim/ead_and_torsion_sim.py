#!/usr/bin/env python3
"""1D EAD ionic-wind model, torsion-balance null-test error budget, and safety checks.

Standard-library only. Computes:
  1. 1D electroaerodynamic (EAD) thrust-to-power (T/P = 1 / v_i) with a
     Mott-Gurney space-charge current check. Explicitly returns 0.0 N in vacuum.
  2. Faraday-shielded torsion-balance null-test systematic error budget in
     microNewtons (thermal drift, Earth-field Lorentz cable torque, residual gas,
     and seismic noise) with the 5x detection threshold from the Null-Test Standard.
  3. Mandatory HV (20 to 40 kV DC), OSHA/NIOSH ozone (0.1 ppm), and 77 K LN2
     oxygen-depletion / unsealed-vessel safety interlock checks.

Usage:
  python3 03_hardware/propulsion_sim/ead_and_torsion_sim.py --dry-run
  python3 03_hardware/propulsion_sim/ead_and_torsion_sim.py --self-test
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from dataclasses import asdict, dataclass

EPSILON_0 = 8.854187817e-12  # F/m
DEFAULT_ION_MOBILITY_AIR = 2.0e-4  # m^2 / (V*s), positive ions in STP air
EARTH_B_FIELD_T = 50.0e-6  # Tesla (~50 uT typical mid-latitude magnitude)
OSHA_O3_TWA_PPM = 0.1  # 29 CFR 1910.1000 Table Z-1, 8-hour TWA
NIOSH_O3_CEILING_PPM = 0.1  # NIOSH REL ceiling
VACUUM_CUTOFF_PA = 1.0  # Below 1 Pa treated as vacuum cutoff for ionic wind


@dataclass(frozen=True)
class EadInputs:
    voltage_v: float = 30_000.0
    gap_m: float = 0.05
    current_a: float = 0.0005
    effective_area_m2: float = 0.025
    ion_mobility_m2_vs: float = DEFAULT_ION_MOBILITY_AIR
    ambient_pressure_pa: float = 101_325.0


@dataclass(frozen=True)
class TorsionInputs:
    thermal_drift_un: float = 1.2
    feed_wire_current_a: float = 0.0005
    unshielded_wire_length_m: float = 0.15
    residual_gas_un: float = 0.6
    seismic_noise_un: float = 0.8
    b_earth_t: float = EARTH_B_FIELD_T


@dataclass(frozen=True)
class SafetyInputs:
    voltage_kv: float = 30.0
    enclosure_interlocked: bool = True
    current_limited: bool = True
    bleed_resistor_installed: bool = True
    grounding_wand_ready: bool = True
    ozone_ppm_measured: float = 0.02
    active_ventilation_or_scrubber: bool = True
    ozone_logger_enabled: bool = True
    ln2_present: bool = True
    o2_sensor_enabled: bool = True
    room_ventilation_enabled: bool = True
    ln2_pressure_relief_open: bool = True
    ln2_vessel_sealed: bool = False


def simulate_ead(inp: EadInputs) -> dict[str, object]:
    if inp.voltage_v <= 0.0 or inp.gap_m <= 0.0 or inp.current_a < 0.0 or inp.effective_area_m2 <= 0.0:
        raise ValueError("EAD voltage, gap, and area must be positive; current must be non-negative.")

    e_field_v_per_m = inp.voltage_v / inp.gap_m
    drift_velocity_m_s = inp.ion_mobility_m2_vs * e_field_v_per_m
    power_w = inp.voltage_v * inp.current_a

    # Mott-Gurney space-charge-limited current density: J = (9/8) * eps0 * mu * V^2 / d^3
    j_mg_a_per_m2 = (9.0 / 8.0) * EPSILON_0 * inp.ion_mobility_m2_vs * (inp.voltage_v ** 2) / (inp.gap_m ** 3)
    i_mg_a = j_mg_a_per_m2 * inp.effective_area_m2
    mg_ratio = inp.current_a / i_mg_a if i_mg_a > 0.0 else 0.0

    in_vacuum = inp.ambient_pressure_pa <= VACUUM_CUTOFF_PA
    if in_vacuum:
        thrust_n = 0.0
        t_over_p_n_per_w = 0.0
        t_over_p_n_per_kw = 0.0
        vacuum_note = "Zero ionic-wind thrust in vacuum: EAD pushes against neutral air molecules."
    else:
        # Ideal 1D momentum transfer: T/P = 1 / v_i
        t_over_p_n_per_w = 1.0 / drift_velocity_m_s
        thrust_n = power_w * t_over_p_n_per_w
        t_over_p_n_per_kw = t_over_p_n_per_w * 1000.0
        vacuum_note = "Ambient-air regime: thrust scales with neutral gas momentum exchange."

    return {
        "inputs": asdict(inp),
        "in_vacuum": in_vacuum,
        "electric_field_v_per_m": round(e_field_v_per_m, 2),
        "ion_drift_velocity_m_s": round(drift_velocity_m_s, 3),
        "electrical_power_w": round(power_w, 4),
        "thrust_n": round(thrust_n, 6),
        "thrust_mn": round(thrust_n * 1000.0, 4),
        "thrust_to_power_n_per_kw": round(t_over_p_n_per_kw, 3),
        "mott_gurney_limit_a": round(i_mg_a, 6),
        "current_to_mott_gurney_ratio": round(mg_ratio, 4),
        "exceeds_mott_gurney_1d": mg_ratio > 1.0,
        "note": vacuum_note,
    }


def torsion_error_budget(inp: TorsionInputs) -> dict[str, object]:
    lorentz_wire_un = inp.feed_wire_current_a * inp.unshielded_wire_length_m * inp.b_earth_t * 1e6
    components = {
        "thermal_drift_un": round(inp.thermal_drift_un, 4),
        "lorentz_wire_torque_un": round(lorentz_wire_un, 4),
        "residual_gas_un": round(inp.residual_gas_un, 4),
        "seismic_noise_un": round(inp.seismic_noise_un, 4),
    }
    combined_1sigma_un = math.sqrt(sum(v * v for v in components.values()))
    threshold_5sigma_un = 5.0 * combined_1sigma_un

    return {
        "inputs": asdict(inp),
        "components_un": components,
        "combined_1sigma_un": round(combined_1sigma_un, 4),
        "min_detectable_5x_un": round(threshold_5sigma_un, 4),
        "passes_null_gate_check": lambda signal_un: abs(signal_un) >= threshold_5sigma_un,
    }


def check_safety_interlocks(inp: SafetyInputs) -> dict[str, object]:
    violations: list[str] = []

    if 20.0 <= inp.voltage_kv <= 40.0 or inp.voltage_kv > 40.0:
        if not inp.enclosure_interlocked:
            violations.append("HV interlock required for >= 20 kV DC operation.")
        if not inp.current_limited:
            violations.append("Current-limited HV supply required.")
        if not inp.bleed_resistor_installed:
            violations.append("Automated bleed/discharge resistor required.")
        if not inp.grounding_wand_ready:
            violations.append("Grounding wand procedure required before access.")

    if inp.ozone_ppm_measured >= OSHA_O3_TWA_PPM or inp.ozone_ppm_measured >= NIOSH_O3_CEILING_PPM:
        violations.append(
            f"Ozone {inp.ozone_ppm_measured} ppm meets/exceeds OSHA 8-hr TWA ({OSHA_O3_TWA_PPM} ppm) "
            f"/ NIOSH ceiling ({NIOSH_O3_CEILING_PPM} ppm)."
        )
    if not inp.active_ventilation_or_scrubber:
        violations.append("Active ventilation or activated-carbon ozone scrubbing required.")
    if not inp.ozone_logger_enabled:
        violations.append("Continuous electrochemical ozone logger required.")

    if inp.ln2_present:
        if not inp.o2_sensor_enabled:
            violations.append("O2-depletion sensor required whenever 77 K LN2 is present.")
        if not inp.room_ventilation_enabled:
            violations.append("Room ventilation required whenever 77 K LN2 is present.")
        if not inp.ln2_pressure_relief_open:
            violations.append("Open pressure-relief vent required on LN2 vessel.")
        if inp.ln2_vessel_sealed:
            violations.append("CRITICAL: Never seal an LN2 vessel.")

    return {
        "inputs": asdict(inp),
        "osha_o3_twa_ppm": OSHA_O3_TWA_PPM,
        "niosh_o3_ceiling_ppm": NIOSH_O3_CEILING_PPM,
        "pass": len(violations) == 0,
        "violations": violations,
    }


def _serializable_budget(inp: TorsionInputs) -> dict[str, object]:
    b = torsion_error_budget(inp)
    b.pop("passes_null_gate_check", None)
    return b


def self_test() -> int:
    errors: list[str] = []

    # 1. Ambient EAD T/P = 1 / v_i identity
    amb = simulate_ead(EadInputs(voltage_v=30_000.0, gap_m=0.05, current_a=0.0005, ambient_pressure_pa=101_325.0))
    expected_tp_kw = 1000.0 / (DEFAULT_ION_MOBILITY_AIR * (30_000.0 / 0.05))
    if abs(amb["thrust_to_power_n_per_kw"] - round(expected_tp_kw, 3)) > 1e-3:
        errors.append(f"T/P mismatch: got {amb['thrust_to_power_n_per_kw']}, expected {expected_tp_kw:.3f}")
    if amb["thrust_n"] <= 0.0:
        errors.append("Ambient air EAD should produce positive thrust.")

    # 2. Explicit 0.0 N in vacuum invariant
    vac = simulate_ead(EadInputs(voltage_v=30_000.0, gap_m=0.05, current_a=0.0005, ambient_pressure_pa=0.0))
    if vac["thrust_n"] != 0.0 or not vac["in_vacuum"] or vac["thrust_to_power_n_per_kw"] != 0.0:
        errors.append(f"Vacuum test failed: {vac}")

    # 3. Mott-Gurney V^2 / d^3 scaling check
    e1 = simulate_ead(EadInputs(voltage_v=20_000.0, gap_m=0.05))
    e2 = simulate_ead(EadInputs(voltage_v=40_000.0, gap_m=0.05))
    ratio = e2["mott_gurney_limit_a"] / e1["mott_gurney_limit_a"]
    if abs(ratio - 4.0) > 0.02:
        errors.append(f"Mott-Gurney V^2 scaling check failed: ratio={ratio:.4f}")

    # 4. Torsion balance quadrature & 5x threshold
    tb = torsion_error_budget(
        TorsionInputs(
            thermal_drift_un=3.0,
            feed_wire_current_a=0.0,
            unshielded_wire_length_m=0.0,
            residual_gas_un=0.0,
            seismic_noise_un=4.0,
        )
    )
    if abs(tb["combined_1sigma_un"] - 5.0) > 1e-4 or abs(tb["min_detectable_5x_un"] - 25.0) > 1e-4:
        errors.append(f"Torsion quadrature check failed: {tb}")
    if tb["passes_null_gate_check"](24.9) or not tb["passes_null_gate_check"](25.0):
        errors.append("5x threshold check failed.")

    # 5. Safety interlock checks
    safe = check_safety_interlocks(SafetyInputs())
    if not safe["pass"]:
        errors.append(f"Baseline safety config failed: {safe['violations']}")

    unsafe = check_safety_interlocks(
        SafetyInputs(
            enclosure_interlocked=False,
            ozone_ppm_measured=0.12,
            ln2_vessel_sealed=True,
        )
    )
    if unsafe["pass"] or len(unsafe["violations"]) < 3:
        errors.append(f"Unsafe config did not trigger expected violations: {unsafe}")

    if errors:
        for e in errors:
            print(f"self-test: FAIL: {e}", file=sys.stderr)
        return 1
    print("self-test: PASS (EAD 1/v_i, vacuum 0.0 N, Mott-Gurney V^2, torsion 5x budget, HV/O3/LN2 gates)")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="EAD ionic-wind, torsion-balance, and safety interlock simulator.")
    parser.add_argument("--dry-run", action="store_true", help="Print baseline ambient, vacuum, torsion, and safety report.")
    parser.add_argument("--self-test", action="store_true", help="Run stdlib verification checks.")
    args = parser.parse_args()

    if args.self_test:
        return self_test()

    report = {
        "status": "ok",
        "mode": "dry-run" if args.dry_run else "baseline",
        "gravitational_shielding_status": "unproven_in_physics_today",
        "ead_ambient_air": simulate_ead(EadInputs()),
        "ead_high_vacuum": simulate_ead(EadInputs(ambient_pressure_pa=0.01)),
        "torsion_balance_budget": _serializable_budget(TorsionInputs()),
        "safety_interlocks": check_safety_interlocks(SafetyInputs()),
    }
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
