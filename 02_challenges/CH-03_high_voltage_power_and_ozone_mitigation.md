# CH-03: High-Voltage Power and Ozone Mitigation

## Problem Statement

EAD ionic-wind thrusters require `20 to 40 kV DC` power conversion at minimal mass. Corona discharge ionizes oxygen into ozone (`O_3`) and nitrogen oxides (`NOx`), creates RF-EMI, and introduces lethal shock and stored-capacitor hazards.

## Current State

Clock 1 baseline: lightweight DC-DC boost converters exist in academic EAD prototypes (such as MIT's 2018 onboard 40 kV system). Workplace ozone limits are governed by OSHA PEL `0.1 ppm` **8-hour TWA** (`0.2 mg/m^3`, 29 CFR 1910.1000 Table Z-1) and NIOSH REL `0.1 ppm` ceiling.

## Target Goal

Clock 2 goal: document a safe, mass-budgeted `20 to 40 kV` benchtop supply spec with integrated activated-carbon ozone scrubbing, NOx/EMI shielding, and continuous electrochemical ozone logging (Board #67 P1).

## Null-Test & Safety Gate

Mandatory physical interlocks: current-limited PSU, automated bleed/discharge resistor, grounding wand checklist, insulated enclosure with lid switch, shock/arc PPE, and continuous ozone logging confirming `< 0.1 ppm` 8-hr TWA in the test zone. Confirm HV cable routing does not induce Lorentz bias on `CH-02` balances.

## How to Contribute

Review the Board #67 safety interlock spec, share open HV converter topologies, or add verifiable ozone-scrubber airflow calculations.
