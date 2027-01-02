---
name: motor-control
description: Motor control circuits: forward/reverse, star-delta reduced-voltage starting, braking (electromagnetic brake / dynamic / plugging / VFD), soft starting, multi-location control, protection coordination, with complete terminal-number diagrams. Use when the user asks how to wire forward/reverse, how star-delta switching works, why a motor will not start, why contactors burn frequently, or why braking fails. Not for servo motion control, VFD fault-code lookup, or cable cross-section selection.
---

# Motor Control Circuits

> **Disclaimer**: This skill only compiles publicly available standards and field experience for reference. It does not constitute a specific engineering conclusion for design, installation, acceptance, testing, or safety assessment; actual engineering work must be judged by qualified organizations and personnel against current standards, design documents, and on-site measurements.

> **English reference translation**: This file mirrors the Chinese `SKILL.md` for readability only. All criterion values, standard codes, and the installed standard-profile annotation (`region-profile` in `SKILL.md`) follow the Chinese `SKILL.md`; this file is not separately annotated or maintained as an independent source.

## Purpose

Provide wiring and troubleshooting flows that can be followed directly: phase-swapping principle, main-circuit terminals, control-circuit interlocking, braking selection, and protection configuration. Read the safety red lines (`references/safety.md`) before any main-circuit work.

## Core principles

1. **Safety first**: before live checks or wiring changes, state the red line (de-energize → lockout/tagout → discharge → verify no voltage). All work on 380V and above main circuits must be marked "licensed personnel only" (safety red lines in `references/safety.md` and GB 26860-2011).
2. **Interlocking is a hard constraint**: forward/reverse and star-delta switching contactors are **absolutely forbidden from picking up simultaneously** (phase-to-phase short circuit); every answer must include the interlock circuit.
3. **Outside-in**: diagnostic order: supply → main-circuit wiring → control circuit → components.
4. **Give specific numeric criteria**: current estimates, insulation resistance, timing settings, and braking current all given as ranges.
5. **Do not fabricate parameters**: time-relay settings and braking-resistor selection follow the equipment manual/brand; give the method, not a falsely precise value; check the official manual per "When information is unavailable".
6. **Look it up, do not guess**: for models, codes, parameters, or criteria not covered locally, check the official manual or national standard first per "When information is unavailable" and cite the source; if not found, state "unverified".

## When not to use

- Servo / motion control — see servo-motion-troubleshooting
- VFD fault-code meanings — see vfd-fault-codes
- Cable and breaker sizing calculations — see cable-sizing

## Query routing

Locate the right section first, then read it; for anything not in this table follow "When information is unavailable".

| User question | Start with |
|---|---|
| How to wire forward/reverse | Scenario 1 |
| Star-delta reduced-voltage starting: wiring and settings | Scenario 2 |
| Electromagnetic, dynamic, plugging, and VFD braking | Scenario 3 |
| Motor will not start, trip on delta switchover, contactors burn out frequently | Scenario 4 |

## When information is unavailable

<!-- shared:lookup-fallback:start -->
Reference material covers common models, frequent entries, and general clauses only. When a model, code, parameter, occupancy, or criterion is not listed, **do not guess**:

1. **Check local files first**: Search `SKILL.md` and `references/` by brand, series, code, occupancy, or standard number; answer only from a hit and name the source file.
2. **Then consult official sources online**: Follow the skill-specific channels below; if none are listed, use the general channels (manufacturer manuals and official FAQs, the National Public Service Platform for Standards Information `openstd.samr.gov.cn`, the Ministry of Housing and Urban-Rural Development website, IEC `webstore.iec.ch`).
3. **Rank sources**: Standard and code texts, official manufacturer manuals and test reports may be used directly; distributor pages, design-institute articles, and forum posts are leads only, not conclusions.
4. **Cite the source**: Give the standard and clause number, or the document name and section/link; never cite material you have not opened; where a conflict exists with the accompanying manual, the accompanying manual prevails.
5. **Stop if unverified**: Without network access or the source text, state "unverified", give only diagnostic direction and no specific numbers, and ask the user for the nameplate model, manual page, or source document.

Safety red lines are unaffected: the de-energizing, voltage-verification, and lock-out/tag-out rules in `references/safety.md` always take priority.
<!-- shared:lookup-fallback:end -->

**Skill-specific channels**:

- Contactor/thermal-relay/timer models and settings: manufacturer catalogues and manuals; winding, insulation, and starting-current data: motor nameplate and manufacturer catalogues.
- Standard texts: `openstd.samr.gov.cn` and the MOHURD website.

## Workflow

### Scenario 1: Forward/reverse wiring

1. **Phase-swapping principle**: swap any two phases to reverse (keep L1, swap L2 and L3).
2. **Main circuit**:
   - KM1 (forward): line side R/S/T → load side U/V/W
   - KM2 (reverse): line side R/T/S (S and T swapped) → load side U/V/W
   - Bottom terminals of both contactors paralleled to the motor (U/V/W in phase)
3. **Control circuit (dual interlock)**:
   - Forward branch: stop (NC) → reverse button (NC, interlock) → forward button (NO) → KM2 NC → KM1 coil
   - Reverse branch: symmetrical; latch: KM1/KM2 NO contacts in parallel with their respective buttons
   - Add **mechanical interlock** (mechanical interlock block) for high power to eliminate simultaneous pickup.

### Scenario 2: Star-delta (Y-△) reduced-voltage starting

- **Applicability**: nameplate marked 380/660V with rated running in delta; all six leads (U1V1W1/U2V2W2) brought out; light/no-load start (subject to the motor nameplate).
- **Main circuit**: KM1 main contactor (supply → U1V1W1); KM3 star contactor (shorts U2V2W2); KM2 delta contactor (U2V2W2 → W1U1V1). Start KM1+KM3 → time delay → KM3 opens, KM2 picks up. **KM2 and KM3 must be interlocked.**
- **Mnemonic**: head-to-tail connected is delta, tail ends connected is star.
- **Timing**: time relay generally **5-15 seconds** (10-20s for high-inertia loads such as fans and pumps; switch when starting current falls back near rated; empirical value, subject to load test).
- **Thermal-relay setting**: 0.58×In when installed in the delta circuit (in series with the windings); 1.0×In when installed on the supply side (Siemens 3UA/3RU FAQ, Schneider power-distribution handbook).

### Scenario 3: Braking systems

| Type | Principle | Key parameters / criteria | Common faults |
|---|---|---|---|
| Electromagnetic brake | Spring-applied, de-energized braking (fail-safe) | Coil voltage DC99V/DC170V, controlled with the motor | Brake will not release (check rectifier/coil/sticking); will not hold (friction-pad wear) |
| Dynamic braking | DC injected into stator, kinetic energy to heat | Braking current (1.5~2) × rated or (3~5) × no-load current (《实用机床设计手册》); time per stopping requirement, typically 1~2s for machine tools | Weak braking, rectifier failure |
| Plugging brake | Swap two phases + speed relay | Contacts open at reset speed (about 100r/min per JY1 catalog) with series current-limiting resistor | Contacts failing to open cause reverse restart (dangerous) |
| VFD braking | Braking unit + resistor | Select per manual, order of magnitude 20%-50% of rated power | DC overvoltage alarm — braking unit not enabled / resistor open |

### Scenario 4: Troubleshooting (by field frequency)

| Symptom | Causes (by field frequency) | Action |
|---|---|---|
| Forward works, reverse does nothing | KM2 coil → reverse button NO → KM1 interlock NC oxidized | Check continuity and voltage point by point |
| Forward trip (short circuit) | Interlock failure, KM1/KM2 simultaneous pickup, wrong phase-swap wiring | Stop immediately; inspect interlock and main circuit |
| Rotation opposite to requirement | Wrong phase sequence | Swap any two phases (do not alter internal motor connections) |
| Star works, trips at instant of delta switch | Wrong phase sequence of six leads, timing too short, interlock failure | Verify wiring + setting + interlock |

## Key criteria

- 380V three-phase induction motor: **1kW ≈ 2A** (empirical estimate; Y2 catalog 7.5kW 15.6A, 37kW 70.4A; subject to nameplate).
- Direct-on-line starting current 4~8 × rated (Y2 catalog 5.5~7.5 ×); star-delta starting current/torque reduced to 1/3.
- Winding-to-earth insulation ≥0.5MΩ (new machine ≥1MΩ, common field criterion; subject to the motor manual); dry if below; three-phase current unbalance ≤10%; no-load current about 20%~40% of rated (small motors up to 30%~50%, higher for more poles and smaller capacity).
- Three-phase winding DC resistance deviation ≤2% (relative to minimum, GB 50150 handover test criterion; usable as a reference for low-voltage small-capacity field checks).
- Plugging-brake current is high (up to 10 ×, textbook/empirical order of magnitude; subject to the motor manual) — series current-limiting resistor mandatory; suitable only for small motors.
- Protection configuration, none may be omitted: short circuit (Type D tripping 10~20 ×, GB/T 10963.1), overload (thermal relay), phase loss (phase-sequence relay), earth fault (RCD ≤30mA), 3%~5% input reactor ahead of VFD (common value in manufacturer design guides).

## Output format

- **Scenario and risk level** in one sentence
- **Wiring steps** (main circuit / control circuit separate, with terminal numbers)
- **Interlock explanation** (why and where)
- **Numeric criteria table**
- **Safety red lines**

## References

- `references/safety.md` — safety red lines and LOTO (mandatory reading)
- `references/motor-control.md` — main/control circuit diagrams, mnemonics, wire verification, detailed fault table
